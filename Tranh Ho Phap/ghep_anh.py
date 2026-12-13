import os
import re
import sys
import math
import random
from PIL import Image, ImageDraw, ImageOps

# Hỗ trợ thêm định dạng HEIC/HEIF của iPhone nếu máy có cài pillow-heif
try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

SUPPORTED_EXTS = {'.png', '.jpg', '.jpeg', '.webp', '.bmp', '.tif', '.tiff', '.heic', '.heif'}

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


def load_images(folder: str):
    files = sorted(os.listdir(folder), key=natural_sort_key)
    items = []
    for fname in files:
        ext = os.path.splitext(fname)[1].lower()
        if ext not in SUPPORTED_EXTS:
            continue
        fpath = os.path.join(folder, fname)
        if not os.path.isfile(fpath):
            continue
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

    # Nếu tổng chiều cao vượt max_h, toàn bộ khối sẽ cần thu nhỏ theo scale = max_h / total_h
    if total_h > max_h:
        scale = max_h / total_h
        used_w = inner_w * scale
        used_h = max_h
    else:
        scale = 1.0
        used_w = inner_w
        used_h = total_h

    # Tỷ lệ lấp đầy diện tích vùng khả dụng (0..1)
    area_fill = (used_w * used_h) / (inner_w * max_h)

    # Độ đồng đều chiều cao giữa các hàng (càng gần 0 càng đều)
    mean_h = sum(heights) / len(heights)
    variance = sum(((h - mean_h) / mean_h) ** 2 for h in heights) / len(heights)
    std_rel = math.sqrt(variance)
    max_min_ratio = max(heights) / min(heights)

    # Phạt nhẹ nếu bất kỳ hàng nào bị cao/thấp quá chênh lệch hoặc tổng chiều cao bị scale nhỏ ngang
    # Ưu tiên mạnh việc full chiều ngang (scale == 1.0) và lấp đầy chiều dọc cao nhất
    horizontal_penalty = (1.0 - scale) * 0.45
    uniformity_penalty = min(0.25, std_rel * 0.35 + min(0.15, max(0.0, max_min_ratio - 1.25) * 0.12))

    score = area_fill - horizontal_penalty - uniformity_penalty
    return score, heights, total_h, scale, area_fill, max_min_ratio


def optimize_rows_for_r(ratios, r_count, inner_w, max_h, gap):
    n = len(ratios)
    # Khởi tạo bằng thuật toán LPT (xếp ảnh theo tỷ lệ giảm dần vào hàng có tổng tỷ lệ nhỏ nhất)
    order = sorted(range(n), key=lambda i: ratios[i], reverse=True)
    rows = [[] for _ in range(r_count)]
    row_sums = [0.0] * r_count

    for idx in order:
        best_r = min(range(r_count), key=lambda r: row_sums[r])
        rows[best_r].append(idx)
        row_sums[best_r] += ratios[idx]

    # Đảm bảo không có hàng rỗng
    if any(len(r) == 0 for r in rows):
        return None

    best_score, _, _, _, _, _ = evaluate_partition(rows, ratios, inner_w, max_h, gap)

    # Tối ưu cục bộ: thử đổi chỗ 2 ảnh giữa 2 hàng hoặc chuyển 1 ảnh sang hàng khác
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

    # Sắp xếp thứ tự các hàng nhẹ nhàng để nhìn tự nhiên hơn (không dồn toàn hàng 3 ảnh về 1 chỗ)
    # Xen kẽ hàng cao / thấp nhẹ nếu có chênh lệch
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

    # Trong mỗi hàng, sắp xếp xen kẽ ảnh ngang/dọc một cách tự nhiên theo tên gốc để giữ trật tự dễ nhìn
    for r in reordered:
        r.sort()

    info = evaluate_partition(reordered, ratios, inner_w, max_h, gap)
    return reordered, info


def make_rounded_mask(w: int, h: int, radius: int):
    # Supersampling 4x để bo góc mịn tuyệt đối không răng cưa
    scale = 4
    mask = Image.new('L', (w * scale, h * scale), 0)
    draw = ImageDraw.Draw(mask)
    r = min(radius, w // 2, h // 2) * scale
    draw.rounded_rectangle([0, 0, w * scale - 1, h * scale - 1], radius=r, fill=255)
    return mask.resize((w, h), Image.Resampling.LANCZOS)


def create_collage(folder: str, output_path: str):
    items = load_images(folder)
    if not items:
        print(f"[Bo qua] Khong co anh nao trong: {folder}")
        return False

    ratios = [it['ratio'] for it in items]
    n = len(items)
    inner_w = CANVAS_W - 2 * PAD_X
    max_h = CANVAS_H - 2 * PAD_Y

    # Tìm số hàng R tối ưu nhất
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

    # Tính kích thước thực tế sau khi áp dụng scale (nếu total_h > max_h)
    eff_gap = max(4, round(GAP * scale))
    eff_inner_w = round(inner_w * scale)

    # Tính lại chiều cao nguyên cho từng hàng để đảm bảo không lệch pixel
    row_dims = []
    for r in rows:
        k = len(r)
        s = sum(ratios[i] for i in r)
        h_float = (eff_inner_w - (k - 1) * eff_gap) / s
        h_int = max(1, round(h_float))

        # Tính bề rộng từng ảnh theo đúng tỷ lệ gốc (không cắt, không méo)
        widths = [max(1, round(h_int * ratios[i])) for i in r]
        # Tổng bề rộng thực tế của hàng
        row_w = sum(widths) + (k - 1) * eff_gap
        row_dims.append((r, h_int, widths, row_w))

    actual_total_h = sum(h_int for _, h_int, _, _ in row_dims) + (len(row_dims) - 1) * eff_gap

    # Tạo canvas iPhone 1290 x 2796
    canvas = Image.new('RGB', (CANVAS_W, CANVAS_H), BG_COLOR)

    # Căn giữa toàn khối ảnh trên khung iPhone
    start_y = (CANVAS_H - actual_total_h) // 2
    cur_y = start_y

    for r_idx, (r, h_int, widths, row_w) in enumerate(row_dims):
        # Căn giữa hàng ngang (chỉ lệch tối đa 1-2px do làm tròn số nguyên, vẫn giữ 100% tỷ lệ gốc!)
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

    # Lưu ảnh PNG chất lượng cao nhất (và JPG chất lượng 95 nếu cần)
    canvas.save(output_path, quality=96, subsampling=0)
    print(f"==> Da luu thanh cong: {output_path} ({CANVAS_W}x{CANVAS_H})")
    return True


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    targets = sys.argv[1:] if len(sys.argv) > 1 else ['Nhom_01']

    for target in targets:
        folder = target if os.path.isabs(target) else os.path.join(base_dir, target)
        if not os.path.isdir(folder):
            print(f"[Loi] Khong tim thay thu muc: {folder}")
            continue
        folder_name = os.path.basename(os.path.normpath(folder))
        out_name = folder_name.replace(' ', '_')
        if out_name.isdigit():
            out_name = f"Nhom_{int(out_name):02d}"
        out_path = os.path.join(base_dir, f"{out_name}_iPhone.jpg")
        print(f"\n=== Dang xu ly: {folder_name} ===")
        create_collage(folder, out_path)


if __name__ == '__main__':
    main()
