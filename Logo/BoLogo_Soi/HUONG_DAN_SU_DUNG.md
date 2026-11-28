# Hướng Dẫn Sử Dụng Bộ Logo Đầu Sói Đính Đá

Toàn bộ tệp trong bộ này được xuất trực tiếp từ bản phục dựng chuẩn nét cao (`34_redrawn.jpg`), tách nền trong suốt sạch viền và căn chỉnh đúng tỷ lệ an toàn cho từng nền tảng.

---

## 0. Xem nhanh tổng thể
- `00_XemNhanh_Preview.png` — Bảng trưng bày trực quan toàn bộ các phiên bản trong bộ logo.

---

## 1. `01_Master/` — File gốc chất lượng cao (dùng đa mục đích)
| Tệp | Kích thước | Khi nào nên dùng |
| :--- | :--- | :--- |
| `logo-wolf-transparent.png` | Nền trong suốt (cạnh dài ~2048px) | **Dùng nhiều nhất:** chèn vào Canva, CapCut, PowerPoint, Photoshop, poster, áo, banner... |
| `logo-wolf-transparent-square-2048.png` | `2048 × 2048 px` (trong suốt) | Bản trong suốt căn sẵn khung vuông, tiện thả vào các ô thiết kế vuông. |
| `logo-wolf-original-cosmic-hd.png` | `1792 × 2400 px` | Bản tranh gốc nền vũ trụ độ nét cao (in tranh, làm ảnh nền dọc, lưu trữ). |
| `logo-wolf-dark-2048.png` | `2048 × 2048 px` | Bản nền tối xanh đêm sang trọng (dùng trực tiếp khi không cần tách nền). |
| `logo-wolf-white-2048.png` | `2048 × 2048 px` | Bản nền trắng tinh có đổ bóng mềm phía sau giúp viền đá xanh ngọc nổi rõ trên giấy in / Word. |

---

## 2. `02_Badge_HuyHieu/` — Huy hiệu tròn (nổi bật trên nền trắng & giấy in)
| Tệp | Kích thước | Khi nào nên dùng |
| :--- | :--- | :--- |
| `badge-circle-gold-2048.png` | `2048 × 2048 px` (ngoài vòng trong suốt) | Huy hiệu tròn viền đôi **vàng kim** sang trọng — đặt lên nền trắng, tiêu đề tài liệu, hồ sơ, slide, tem nhãn. |
| `badge-circle-cyan-gold-2048.png` | `2048 × 2048 px` (ngoài vòng trong suốt) | Huy hiệu tròn viền **ngọc lam ánh kim** đồng điệu màu đá trên logo. |
| `badge-circle-gold-1024.png` | `1024 × 1024 px` | Bản gọn nhẹ dùng nhanh cho Word, PowerPoint, website. |

---

## 3. `03_Social_Media/` — Mạng xã hội (đã canh vùng an toàn hình tròn)
| Tệp | Kích thước | Nền tảng khuyên dùng |
| :--- | :--- | :--- |
| `avatar-cosmic-1080x1080.png` | `1080 × 1080 px` | Ảnh đại diện Facebook, YouTube, TikTok, Instagram, Zalo (cắt tròn không bị mất tai hay chóp cằm). |
| `avatar-dark-1080x1080.png` | `1080 × 1080 px` | Ảnh đại diện nền tối tối giản, nổi bật tối đa phần đá lấp lánh. |
| `avatar-badge-gold-1080x1080.png` | `1080 × 1080 px` | Ảnh đại diện có sẵn vòng viền vàng kim khớp viền tròn Facebook/YouTube/Zalo. |
| `avatar-512x512.png` | `512 × 512 px` | Bản dung lượng nhẹ cho Telegram, Discord, diễn đàn, hồ sơ cá nhân. |
| `og-share-1200x630.png` | `1200 × 630 px` | Ảnh đại diện hiển thị khi gửi link website qua Zalo, Facebook, Messenger (`og:image`). |
| `cover-facebook-1640x624.png` | `1640 × 624 px` | Ảnh bìa trang cá nhân / Fanpage Facebook chuẩn sắc nét 2x. |
| `banner-youtube-2560x1440.png` | `2560 × 1440 px` | Ảnh bìa kênh YouTube (đầu sói nằm gọn trong vùng an toàn hiển thị đẹp trên cả TV, máy tính và điện thoại). |

---

## 4. `04_Web_Favicon/` — Biểu tượng Website & App
Gồm đầy đủ bộ biểu tượng cho trình duyệt và điện thoại:
- `favicon.ico` (gộp sẵn `16×16`, `32×32`, `48×48`, `64×64`)
- `favicon-16x16.png`, `favicon-32x32.png`, `favicon-48x48.png`
- `apple-touch-icon-180x180.png` (màn hình chính iPhone/iPad)
- `android-chrome-192x192.png`, `android-chrome-512x512.png` (Android / PWA)

**Đoạn mã HTML mẫu đặt trong thẻ `<head>` của website:**
```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon-180x180.png">
```

---

## 5. `05_Watermark/` — Đóng dấu ảnh & video (CapCut / YouTube)
| Tệp | Kích thước | Công dụng |
| :--- | :--- | :--- |
| `watermark-color-512.png` | `512 × 512 px` (trong suốt) | Logo góc video đầy màu sắc rõ nét. |
| `watermark-subtle-512.png` | `512 × 512 px` (trong suốt mờ 45%) | Đóng dấu bản quyền tinh tế, không che mất nội dung hình ảnh/video. |
| `watermark-badge-512.png` | `512 × 512 px` (huy hiệu tròn) | Đóng góc video có nhiều cảnh sáng/tối thay đổi liên tục mà logo vẫn luôn rõ. |
