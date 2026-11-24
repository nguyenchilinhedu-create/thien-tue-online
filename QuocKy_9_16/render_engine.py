import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"
FONT_REGULAR = r"C:\Windows\Fonts\arial.ttf"

def create_gradient_bg(width, height, top_color, bottom_color):
    """Tạo nền gradient mượt mà"""
    base = Image.new("RGBA", (width, height), top_color)
    top_r, top_g, top_b = top_color[:3]
    bot_r, bot_g, bot_b = bottom_color[:3]
    
    draw = ImageDraw.Draw(base)
    for y in range(height):
        ratio = y / height
        r = int(top_r + (bot_r - top_r) * ratio)
        g = int(top_g + (bot_g - top_g) * ratio)
        b = int(top_b + (bot_b - top_b) * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
    return base

def draw_rounded_card(draw, box, radius, fill, outline, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def render_continent_poster(data, continent_key, out_path, cache_dir):
    c_info = data[continent_key]
    title = c_info["title"]
    subtitle = c_info["subtitle"]
    cols = c_info["cols"]
    rows = c_info["rows"]
    countries = c_info["countries"]
    
    W, H = 1080, 1920
    # Nền gradient xanh đen hiện đại (Luxury Dark Slate)
    img = create_gradient_bg(W, H, (15, 23, 42), (8, 12, 22))
    draw = ImageDraw.Draw(img)
    
    # Header Fonts
    font_badge = ImageFont.truetype(FONT_BOLD, 20)
    font_title = ImageFont.truetype(FONT_BOLD, 46)
    font_sub = ImageFont.truetype(FONT_REGULAR, 22)
    font_footer = ImageFont.truetype(FONT_REGULAR, 18)
    
    # 1. Header
    badge_text = "BỘ SƯU TẬP QUỐC KỲ THẾ GIỚI"
    badge_bbox = font_badge.getbbox(badge_text)
    badge_w = badge_bbox[2] - badge_bbox[0]
    draw.rounded_rectangle([(W/2 - badge_w/2 - 18, 55), (W/2 + badge_w/2 + 18, 92)], radius=18, 
                           fill=(30, 41, 59, 230), outline=(56, 189, 248, 180), width=1)
    draw.text((W/2 - badge_w/2, 62), badge_text, fill=(56, 189, 248), font=font_badge)
    
    title_bbox = font_title.getbbox(title)
    title_w = title_bbox[2] - title_bbox[0]
    draw.text((W/2 - title_w/2, 108), title, fill=(255, 255, 255), font=font_title)
    
    sub_bbox = font_sub.getbbox(subtitle)
    sub_w = sub_bbox[2] - sub_bbox[0]
    draw.text((W/2 - sub_w/2, 172), subtitle, fill=(148, 163, 184), font=font_sub)
    
    # Đường phân cách dạ quang
    draw.line([(80, 215), (W - 80, 215)], fill=(51, 65, 85), width=2)
    draw.line([(W/2 - 120, 215), (W/2 + 120, 215)], fill=(56, 189, 248), width=3)
    
    # 2. Grid Vùng chứa lá cờ
    grid_top = 235
    grid_bottom = 1840
    avail_h = grid_bottom - grid_top
    cell_h = avail_h / rows
    
    grid_left = 30
    grid_right = W - 30
    avail_w = grid_right - grid_left
    cell_w = avail_w / cols
    
    # Tính kích thước lá cờ phù hợp theo tỷ lệ 3:2
    card_pad_x = 4
    card_pad_y = 4
    
    # Kích thước tối đa cho flag
    max_flag_w = cell_w - 20
    max_flag_h = (cell_h - 45)  # dành 35-40px cho tên nước
    
    # Tỷ lệ 3:2
    if max_flag_w / 1.5 <= max_flag_h:
        flag_w = int(max_flag_w)
        flag_h = int(flag_w / 1.5)
    else:
        flag_h = int(max_flag_h)
        flag_w = int(flag_h * 1.5)
        
    font_name_size = 15 if cols >= 6 else (16 if rows >= 10 else (18 if rows >= 7 else 22))
    font_name = ImageFont.truetype(FONT_BOLD, font_name_size)
    
    # Vẽ từng quốc kỳ
    for idx, (code, name) in enumerate(countries):
        r = idx // cols
        c = idx % cols
        
        # Tâm của ô
        center_x = grid_left + c * cell_w + cell_w / 2
        center_y = grid_top + r * cell_h + cell_h / 2
        
        # Hộp thẻ Card bao quanh
        card_w = cell_w - card_pad_x * 2
        card_h = cell_h - card_pad_y * 2
        card_box = [
            center_x - card_w/2,
            center_y - card_h/2,
            center_x + card_w/2,
            center_y + card_h/2
        ]
        
        # Vẽ thẻ mờ nhẹ tạo chiều sâu
        draw.rounded_rectangle(card_box, radius=10, fill=(24, 34, 53, 160), outline=(51, 65, 85, 120), width=1)
        
        # Vị trí cờ
        flag_x = int(center_x - flag_w / 2)
        flag_y = int(center_y - card_h/2 + 8)
        
        # Load cờ từ cache
        flag_file = os.path.join(cache_dir, f"{code.lower()}.png")
        if os.path.exists(flag_file):
            try:
                flag_img = Image.open(flag_file).convert("RGBA")
                flag_resized = flag_img.resize((flag_w, flag_h), Image.Resampling.LANCZOS)
                
                # Tạo viền nhẹ bo góc cho cờ
                mask = Image.new("L", (flag_w, flag_h), 0)
                mask_draw = ImageDraw.Draw(mask)
                mask_draw.rounded_rectangle([(0, 0), (flag_w - 1, flag_h - 1)], radius=5, fill=255)
                
                # Dán cờ lên ảnh chính
                img.paste(flag_resized, (flag_x, flag_y), mask)
                
                # Vẽ viền ngoài cho cờ để nổi bật các cờ có màu trắng
                draw.rounded_rectangle([(flag_x, flag_y), (flag_x + flag_w - 1, flag_y + flag_h - 1)], 
                                       radius=5, outline=(148, 163, 184, 140), width=1)
            except Exception as e:
                print(f"Lỗi vẽ cờ {code}: {e}")
        
        # Tên quốc gia
        text_bbox = font_name.getbbox(name)
        text_w = text_bbox[2] - text_bbox[0]
        # Nếu tên quá dài vượt cell, cắt ngắn bớt hoặc co chữ
        if text_w > card_w - 6:
            curr_font = ImageFont.truetype(FONT_BOLD, font_name_size - 2)
            text_bbox = curr_font.getbbox(name)
            text_w = text_bbox[2] - text_bbox[0]
        else:
            curr_font = font_name
            
        text_y = flag_y + flag_h + (card_h - (flag_h + 8) - (text_bbox[3] - text_bbox[1])) / 2 - 2
        draw.text((center_x - text_w / 2, text_y), name, fill=(241, 245, 249), font=curr_font)
        
    # 3. Footer
    footer_text = "Bộ Sưu Tập Quốc Kỳ Chuẩn 9:16 (1080 × 1920) • Thiết Kế Đồ Họa Chi Tiết"
    foot_bbox = font_footer.getbbox(footer_text)
    foot_w = foot_bbox[2] - foot_bbox[0]
    draw.text((W/2 - foot_w/2, 1868), footer_text, fill=(100, 116, 139), font=font_footer)
    
    # Lưu file
    img.convert("RGB").save(out_path, "PNG", quality=95)
    print(f"Đã lưu thành công: {out_path}")

print("Module rendering sẵn sàng!")
