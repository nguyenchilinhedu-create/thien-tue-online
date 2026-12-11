# 🛑 QUY ĐỊNH BẮT BUỘC VỀ GIT & DEPLOY (KHÓA TRANG WEB CHỦ)

> **CẢNH BÁO TỐI QUAN TRỌNG CHO MỌI PHIÊN AI VÀ NGƯỜI PHÁT TRIỂN:**
> Trang web công khai **https://thienvienonline.com** (Cloudflare Pages) được kết nối Auto-Deploy trực tiếp với nhánh **`main`** trên GitHub.
> Hiện tại trang web chủ đang được **khóa cố định ở phiên bản ổn định `1ce46f3`** *(2026-11-26 — Tap-to-Move trên Mobile)*.

---

## 1. Điều Cấm Tuyệt Đối (Red Lines)

1. **TUYỆT ĐỐI CẤM** chạy `git push origin main` (hoặc bất kỳ lệnh nào đẩy code, merge, cherry-pick vào nhánh `main`).
2. **TUYỆT ĐỐI CẤM** tự ý chuyển sang nhánh `main` để commit hoặc phát hành lên `thienvienonline.com` nếu **không có lệnh yêu cầu trực tiếp, rõ ràng bằng lời** từ chủ dự án (Nguyễn Chí Linh / Thiện Tuệ).

---

## 2. Quy Trình Làm Việc & Commit Hằng Ngày (Chỉ Dùng Nhánh `dev`)

Toàn bộ mã nguồn mới nhất trên máy tính đang nằm ở nhánh **`dev`**. Mọi thao tác chỉnh sửa, lưu trữ và sao lưu Git đều thực hiện **duy nhất trên nhánh `dev`**:

```powershell
# 1. Luôn kiểm tra trước để chắc chắn đang đứng ở nhánh dev (có dấu * dev)
git branch

# 2. Commit và đẩy lên nhánh dev (KHÔNG ảnh hưởng tới thienvienonline.com)
git add -A
git commit -m "Mô tả thay đổi"
git push origin dev
```

- Khi đẩy lên nhánh `dev`, lịch sử code được sao lưu an toàn trên GitHub (`origin/dev`) và Cloudflare Pages chỉ tạo bản xem trước (preview), **không làm thay đổi** trang web chủ `thienvienonline.com`.

---

## 3. Quy Trình Mở Khóa & Phát Hành Bản Mới Lên Trang Web Chủ (Chỉ Khi Chủ Dự Án Yêu Cầu)

Chỉ khi nào chủ dự án ra lệnh dứt khoát muốn đưa phiên bản mới từ `dev` lên `thienvienonline.com`, mới được chạy lệnh phát hành:

```powershell
# Đưa nhánh main tiến lên bằng nhánh dev và đẩy lên GitHub
git branch -f main dev
git push origin main
```

---

## 4. Mốc Tham Chiếu Hiện Tại

| Nhánh | Mục đích | Mốc khởi điểm | Ảnh hưởng `thienvienonline.com` |
| :--- | :--- | :--- | :--- |
| **`main`** | Bản công khai (Production) | Khóa tại `1ce46f3` (26/11/2026) | **CÓ** (Auto-Deploy) — **CẤM ĐẨY** |
| **`dev`** | Nhánh phát triển & sao lưu hằng ngày | Tách từ `38e07ad` (11/12/2026) | **KHÔNG** — Làm việc tại đây |
