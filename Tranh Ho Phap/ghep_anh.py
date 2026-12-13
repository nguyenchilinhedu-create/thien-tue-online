import os
import re
import sys
import math
import random
import argparse
from PIL import Image, ImageDraw, ImageOps

# Hỗ trợ thêm định dạng HEIC/HEIF của iPhone nếu máy có cài pillow-heif
try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

SUPPORTED_EXTS = {'.png', '.jpg', '.jpeg', '.webp', '.bmp', '.tif', '.tiff', '.heic', '.heif'}
GAME_WEB_IMG_EXTS = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.bmp', '.avif'}
DEFAULT_GROUP2_SLOTS = 72  # 12 Nha Tho Gia Tien + 12 Tri An + 24 Toa Phap Bao Vo Nga + 24 Toa Phap Bao Chanh Phap

# Kích thước chuẩn full màn hình iPhone (tỷ lệ 9:19.5 - iPhone Pro Max)
CANVAS_W = 1290
CANVAS_H = 2796

# Tham số thẩm mỹ
BG_COLOR = (18, 18, 20)      # Nền tối sang trọng, dịu mắt trên màn hình OLED iPhone
GAP = 10                     # Khoảng cách giữa các ảnh (px)
PAD_X = 16                   # Lề trái / phải tối thiểu (px)
PAD_Y = 24                   # Lề trên / dưới tối thiểu (px)
CORNER_RADIUS = 12           # Bo góc nhẹ cho từng ảnh (px)


def natural_sort_key(s: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]


def list_image_files(folder: str):
    if not os.path.isdir(folder):
        return []
    result = []
    for fname in sorted(os.listdir(folder), key=natural_sort_key):
        ext = os.path.splitext(fname)[1].lower()
        fpath = os.path.join(folder, fname)
        if ext in SUPPORTED_EXTS and os.path.isfile(fpath):
            result.append(fpath)
    return result


def load_images(folder: str):
    items = []
    for fpath in list_image_files(folder):
        fname = os.path.basename(fpath)
        with Image.open(fpath) as im:
            im = ImageOps.exif_transpose(im)
            if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
                rgba = im.convert('RGBA')
                bg = Image.new('RGBA', rgba.size, (255, 255, 255, 255))
                bg.paste(rgba, (0, 0), rgba)
                im = bg.convert('RGB')
            else:
                im = im.convert('RGB')
            w, h = im.size
            items.append({
                'name': fname,
                'path': fpath,
                'img': im.copy(),
                'w': w,
                'h': h,
                'ratio': w / h,
            })
    return items


def row_height(row_indices, ratios, inner_w, gap):
    k = len(row_indices)
    s = sum(ratios[i] for i in row_indices)
    avail_w = inner_w - (k - 1) * gap
    if avail_w <= 0 or s <= 0:
        return 1e9
    return avail_w / s


def evaluate_partition(rows, ratios, inner_w, max_h, gap):
    """Đánh giá chất lượng bố cục:
    - 100% không cắt, không méo
    - Tối đa hóa diện tích lấp đầy khung iPhone (canvas)
    - Chiều cao các hàng đồng đều nhất có thể
    """
    heights = [row_height(r, ratios, inner_w, gap) for r in rows]
    total_h = sum(heights) + (len(rows) - 1) * gap

    if total_h > max_h:
        scale = max_h / total_h
        used_w = inner_w * scale
        used_h = max_h
    else:
        scale = 1.0
        used_w = inner_w
        used_h = total_h

    area_fill = (used_w * used_h) / (inner_w * max_h)

    mean_h = sum(heights) / len(heights)
    variance = sum(((h - mean_h) / mean_h) ** 2 for h in heights) / len(heights)
    std_rel = math.sqrt(variance)
    max_min_ratio = max(heights) / min(heights)

    horizontal_penalty = (1.0 - scale) * 0.45
    uniformity_penalty = min(0.25, std_rel * 0.35 + min(0.15, max(0.0, max_min_ratio - 1.25) * 0.12))

    score = area_fill - horizontal_penalty - uniformity_penalty
    return score, heights, total_h, scale, area_fill, max_min_ratio


def optimize_rows_for_r(ratios, r_count, inner_w, max_h, gap):
    n = len(ratios)
    order = sorted(range(n), key=lambda i: ratios[i], reverse=True)
    rows = [[] for _ in range(r_count)]
    row_sums = [0.0] * r_count

    for idx in order:
        best_r = min(range(r_count), key=lambda r: row_sums[r])
        rows[best_r].append(idx)
        row_sums[best_r] += ratios[idx]

    if any(len(r) == 0 for r in rows):
        return None

    best_score, _, _, _, _, _ = evaluate_partition(rows, ratios, inner_w, max_h, gap)

    improved = True
    iters = 0
    while improved and iters < 300:
        improved = False
        iters += 1

        # 1) Thử hoán đổi 2 ảnh giữa 2 hàng khác nhau
        for r1 in range(r_count):
            for r2 in range(r1 + 1, r_count):
                for p1 in range(len(rows[r1])):
                    for p2 in range(len(rows[r2])):
                        rows[r1][p1], rows[r2][p2] = rows[r2][p2], rows[r1][p1]
                        sc, _, _, _, _, _ = evaluate_partition(rows, ratios, inner_w, max_h, gap)
                        if sc > best_score + 1e-9:
                            best_score = sc
                            improved = True
                        else:
                            rows[r1][p1], rows[r2][p2] = rows[r2][p2], rows[r1][p1]

        # 2) Thử chuyển 1 ảnh từ hàng có >1 ảnh sang hàng khác
        for r1 in range(r_count):
            if len(rows[r1]) <= 1:
                continue
            for p1 in range(len(rows[r1])):
                item = rows[r1].pop(p1)
                best_target = None
                for r2 in range(r_count):
                    if r2 == r1:
                        continue
                    rows[r2].append(item)
                    sc, _, _, _, _, _ = evaluate_partition(rows, ratios, inner_w, max_h, gap)
                    if sc > best_score + 1e-9:
                        best_score = sc
                        best_target = r2
                    rows[r2].pop()
                if best_target is not None:
                    rows[best_target].append(item)
                    improved = True
                    break
                else:
                    rows[r1].insert(p1, item)

    rows_with_h = [(row_height(r, ratios, inner_w, gap), r) for r in rows]
    rows_with_h.sort(key=lambda x: x[0])
    reordered = []
    lo, hi = 0, len(rows_with_h) - 1
    toggle = True
    while lo <= hi:
        if toggle:
            reordered.append(rows_with_h[hi][1])
            hi -= 1
        else:
            reordered.append(rows_with_h[lo][1])
            lo += 1
        toggle = not toggle

    for r in reordered:
        r.sort()

    info = evaluate_partition(reordered, ratios, inner_w, max_h, gap)
    return reordered, info


def make_rounded_mask(w: int, h: int, radius: int):
    scale = 4
    mask = Image.new('L', (w * scale, h * scale), 0)
    draw = ImageDraw.Draw(mask)
    r = min(radius, w // 2, h // 2) * scale
    draw.rounded_rectangle([0, 0, w * scale - 1, h * scale - 1], radius=r, fill=255)
    return mask.resize((w, h), Image.Resampling.LANCZOS)


def resolve_output_path(base_dir: str, custom_name: str = None, overwrite: bool = False):
    """Xác định đường dẫn file ảnh đầu ra:
    - Nếu có custom_name: kiểm tra trùng không phân biệt hoa/thường; nếu trùng (và không overwrite) thì báo lỗi & dừng.
    - Nếu không có custom_name: chọn ngẫu nhiên 1 số chưa tồn tại từ 100 đến 1000 theo mẫu Nhom_<so>_iPhone.jpg.
    """
    existing_map = {f.lower(): f for f in os.listdir(base_dir)}

    if custom_name:
        clean_name = custom_name.strip()
        _, ext = os.path.splitext(clean_name)
        if ext.lower() not in {'.jpg', '.jpeg', '.png', '.webp'}:
            clean_name = f"{clean_name}.jpg"

        lower_target = clean_name.lower()
        if lower_target in existing_map and not overwrite:
            existing_actual = existing_map[lower_target]
            print(
                f"[TRUNG TEN] File '{existing_actual}' da ton tai trong thu muc! "
                f"Da dung xuat va GIU NGUYEN 100% anh trong folder."
            )
            return None

        return os.path.join(base_dir, clean_name)

    # Tự chọn ngẫu nhiên số từ 100 đến 1000 chưa từng bị trùng
    available_nums = [
        num for num in range(100, 1001)
        if f"nhom_{num}_iphone.jpg" not in existing_map
    ]
    if not available_nums:
        print("[LOI] Toan bo cac so ngau nhien tu 100 den 1000 deu da duoc su dung!")
        return None

    chosen = random.choice(available_nums)
    return os.path.join(base_dir, f"Nhom_{chosen}_iPhone.jpg")


def create_collage(folder: str, output_path: str, delete_after: bool = True):
    items = load_images(folder)
    if not items:
        print(f"[Bo qua] Khong co anh nao trong: {folder}")
        return False

    ratios = [it['ratio'] for it in items]
    n = len(items)
    inner_w = CANVAS_W - 2 * PAD_X
    max_h = CANVAS_H - 2 * PAD_Y

    min_r = max(1, int(math.sqrt(n)))
    max_r = min(n, max(min_r + 5, int(n / 2) + 2))

    best_candidate = None
    for r_count in range(min_r, max_r + 1):
        res = optimize_rows_for_r(ratios, r_count, inner_w, max_h, GAP)
        if res is None:
            continue
        rows, info = res
        score, heights, total_h, scale, area_fill, mm_ratio = info
        print(
            f"  Thu R={r_count:2d} hang | Tong cao={total_h:6.1f}px (scale={scale:.3f}) | "
            f"Lap day={area_fill*100:5.1f}% | Chenh lech hang={mm_ratio:.2f}x | Score={score:.4f}"
        )
        if best_candidate is None or score > best_candidate[1][0]:
            best_candidate = (rows, info)

    rows, info = best_candidate
    score, heights, total_h, scale, area_fill, mm_ratio = info
    print(f"--> CHON bo cuc: {len(rows)} hang, lap day {area_fill*100:.1f}%, chenh lech hang {mm_ratio:.2f}x")

    eff_gap = max(4, round(GAP * scale))
    eff_inner_w = round(inner_w * scale)

    row_dims = []
    for r in rows:
        k = len(r)
        s = sum(ratios[i] for i in r)
        h_float = (eff_inner_w - (k - 1) * eff_gap) / s
        h_int = max(1, round(h_float))
        widths = [max(1, round(h_int * ratios[i])) for i in r]
        row_w = sum(widths) + (k - 1) * eff_gap
        row_dims.append((r, h_int, widths, row_w))

    actual_total_h = sum(h_int for _, h_int, _, _ in row_dims) + (len(row_dims) - 1) * eff_gap

    canvas = Image.new('RGB', (CANVAS_W, CANVAS_H), BG_COLOR)
    start_y = (CANVAS_H - actual_total_h) // 2
    cur_y = start_y

    for r_idx, (r, h_int, widths, row_w) in enumerate(row_dims):
        cur_x = (CANVAS_W - row_w) // 2
        row_names = [items[i]['name'] for i in r]
        print(f"    Hang {r_idx+1} ({len(r)} anh, cao={h_int}px, rong={row_w}px): {', '.join(row_names)}")

        for img_i, w_int in zip(r, widths):
            src = items[img_i]['img']
            resized = src.resize((w_int, h_int), Image.Resampling.LANCZOS)
            if CORNER_RADIUS > 0:
                mask = make_rounded_mask(w_int, h_int, CORNER_RADIUS)
                canvas.paste(resized, (cur_x, cur_y), mask)
            else:
                canvas.paste(resized, (cur_x, cur_y))
            cur_x += w_int + eff_gap

        cur_y += h_int + eff_gap

    canvas.save(output_path, quality=96, subsampling=0)

    # Chốt chặn an toàn: chỉ xóa ảnh con sau khi file đích chắc chắn tồn tại và > 0 byte
    if os.path.isfile(output_path) and os.path.getsize(output_path) > 0:
        print(f"==> Da luu thanh cong: {output_path} ({CANVAS_W}x{CANVAS_H})")
        if delete_after:
            deleted = 0
            for it in items:
                os.remove(it['path'])
                deleted += 1
            folder_label = os.path.basename(os.path.normpath(folder))
            print(f"==> Da xoa sach {deleted} anh trong thu muc '{folder_label}' (giu nguyen thu muc rong).")
        return True

    print(f"[LOI] Khong xac nhan duoc file dau ra: {output_path}. Giu nguyen anh goc!")
    return False


def find_non_empty_subfolders(base_dir: str):
    found = []
    for entry in sorted(os.listdir(base_dir), key=natural_sort_key):
        sub = os.path.join(base_dir, entry)
        if os.path.isdir(sub) and list_image_files(sub):
            found.append(sub)
    return found


def get_group2_total_slots(base_dir: str) -> int:
    """Đọc tự động tổng số khung Nhóm 2 từ ../index.html để luôn đồng bộ 100% với Game."""
    index_path = os.path.join(os.path.dirname(base_dir), 'index.html')
    if os.path.isfile(index_path):
        try:
            with open(index_path, 'r', encoding='utf-8') as f:
                content = f.read()
            m = re.search(r'GROUP2_TOTAL_FRAME_SLOTS\s*=\s*(\d+)', content)
            if m:
                return int(m.group(1))
        except Exception:
            pass
    return DEFAULT_GROUP2_SLOTS


def count_group2_images(base_dir: str) -> int:
    """Đếm số ảnh thuộc Nhóm 2 hiện có ở thư mục gốc 'Tranh Ho Phap/' (loại trừ safeguardstatusXY.* của Hộ Pháp)."""
    if not os.path.isdir(base_dir):
        return 0
    count = 0
    for fname in os.listdir(base_dir):
        fpath = os.path.join(base_dir, fname)
        if not os.path.isfile(fpath):
            continue
        ext = os.path.splitext(fname)[1].lower()
        if ext not in GAME_WEB_IMG_EXTS:
            continue
        if re.match(r'^safeguardstatus\d+\.', fname, re.IGNORECASE):
            continue
        count += 1
    return count


def report_group2_frame_status(base_dir: str, stage_label: str = "THONG KE KHUNG TRANH NHOM 2 TRONG GAME"):
    total_slots = get_group2_total_slots(base_dir)
    used_imgs = count_group2_images(base_dir)
    empty_slots = max(0, total_slots - used_imgs)
    extra_imgs = max(0, used_imgs - total_slots)

    print("-" * 66)
    print(f"[{stage_label}]")
    print(f"  - Tong so khung Nhom 2 trong Game : {total_slots} khung")
    print(f"  - So anh Nhom 2 hien co           : {used_imgs} anh")
    if extra_imgs > 0:
        print(f"  => SO KHUNG CON TRONG CUA NHOM 2  : 0 khung (da kin {total_slots}/{total_slots}, du {extra_imgs} anh xoay vong ngau nhien)")
    else:
        print(f"  => SO KHUNG CON TRONG CUA NHOM 2  : {empty_slots} khung con trong")
    print("-" * 66)


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    parser = argparse.ArgumentParser(description="Ghep anh full man hinh iPhone 9:19.5 khong cat, khong meo.")
    parser.add_argument('folder', nargs='?', default=None, help="Thu muc chua anh (neu bo trong se tu tim thu muc dang co anh)")
    parser.add_argument('-n', '--name', default=None, help="Ten file anh muon dat (neu trung se bao va dung)")
    parser.add_argument('--overwrite', action='store_true', help="Cho phep ghi de neu trung ten")
    parser.add_argument('--keep', action='store_true', help="Giu lai anh trong folder (khong xoa sau khi xuat)")
    parser.add_argument('--status', action='store_true', help="Chi kiem tra va bao so khung con trong cua Nhom 2")
    args = parser.parse_args()

    if args.status:
        report_group2_frame_status(base_dir)
        sys.exit(0)

    if args.folder:
        folder = args.folder if os.path.isabs(args.folder) else os.path.join(base_dir, args.folder)
        if not os.path.isdir(folder):
            print(f"[LOI] Khong tim thay thu muc: {folder}")
            report_group2_frame_status(base_dir)
            sys.exit(1)
        if not list_image_files(folder):
            print(f"[BO QUA] Thu muc '{os.path.basename(folder)}' hien dang rong (khong co anh).")
            report_group2_frame_status(base_dir)
            sys.exit(1)
    else:
        non_empty = find_non_empty_subfolders(base_dir)
        if not non_empty:
            print("[BO QUA] Khong co thu muc con nao dang chua anh.")
            report_group2_frame_status(base_dir)
            sys.exit(1)
        if len(non_empty) > 1:
            names = ', '.join(os.path.basename(p) for p in non_empty)
            print(f"[CHU Y] Co {len(non_empty)} thu muc dang chua anh ({names}). Vui long chi dinh ro thu muc can xuat.")
            report_group2_frame_status(base_dir)
            sys.exit(1)
        folder = non_empty[0]

    out_path = resolve_output_path(base_dir, custom_name=args.name, overwrite=args.overwrite)
    if out_path is None:
        report_group2_frame_status(base_dir)
        sys.exit(2)

    folder_name = os.path.basename(os.path.normpath(folder))
    print(f"\n=== Dang xu ly thu muc: {folder_name} -> {os.path.basename(out_path)} ===")
    ok = create_collage(folder, out_path, delete_after=not args.keep)
    if not ok:
        report_group2_frame_status(base_dir)
        sys.exit(1)

    report_group2_frame_status(base_dir, stage_label="CAP NHAT SAU KHI XUAT ANH — KHUNG TRANH NHOM 2")


if __name__ == '__main__':
    main()
