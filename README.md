# 🪷 Thực Hành Thiền Tuệ Online (Chùa Online 3D Việt Nam)
**Tài liệu Kiến trúc Kỹ thuật, Thiết kế Hệ thống & Hướng dẫn Bàn giao (AI Handover Guide)**
*(Cập nhật gần nhất: 16/12/2026 — Đồng bộ hoàn toàn với `index.html` ~17.843 dòng)*

---

## 1. Tổng Quan Dự Án, Triển Khai (Deployment) & Cách Chạy

- **Mô tả:** Không gian Thiền Viện 3D trực tuyến xây dựng bằng **Three.js (WebGL)** kết hợp 14 mô hình 3D `.glb` và hệ thống kiến trúc cổ truyền – hiện đại Việt Nam dựng bằng hình học thủ tục (procedural geometry).
- **Tên miền chính thức (Custom Domain):** **https://thienvienonline.com** *(tên miền phụ Cloudflare Pages: https://thien-tue-online.pages.dev)*
- **Kho chứa mã nguồn (GitHub):** **https://github.com/nguyenchilinhedu-create/thien-tue-online.git**
  - **Nhánh `main` (Production — ĐANG KHÓA):** Kết nối Auto-Deploy trực tiếp tới `https://thienvienonline.com`, khóa cố định ở phiên bản `1ce46f3` (26/11/2026). **TUYỆT ĐỐI CẤM `git push origin main`** nếu không có lệnh phát hành trực tiếp từ chủ dự án (xem chi tiết tại [`QUY_DINH_GIT_DEPLOY.md`](./QUY_DINH_GIT_DEPLOY.md)).
  - **Nhánh `dev` (Development — Nhánh làm việc mặc định):** Chứa toàn bộ mã nguồn mới nhất trên máy.
- **Quy trình Commit & Sao lưu hằng ngày (CHỈ ĐẨY LÊN `dev`, KHÔNG CẬP NHẬT WEB CHỦ):**
  Kiểm tra đang ở nhánh `dev` (`git branch`) rồi chạy:
  ```powershell
  git add -A
  git commit -m "Mô tả thay đổi"
  git push origin dev
  ```
  *(Lưu ý: nếu thay đổi file `.glb` trong `models_3d/`, cần tăng tên cache `MODEL_CACHE_NAME` trong `fetchGLBBufferCached()` để trình duyệt tự tải bản mới).*
- **Kiến trúc Single-File + Config:** Toàn bộ HTML, CSS, UI và logic 3D/AI/Audio nằm trong [`index.html`](./index.html) (`~17.843` dòng), kết hợp [`gallery_config.js`](./gallery_config.js) cho danh sách ảnh dự phòng khi chạy trên static host.
- **Cách chạy Local Server để kiểm thử:**
  ```powershell
  python -m http.server 8080 --directory "d:\Thien Vipassana\ChuaOnline"
  ```
  Sau đó mở trình duyệt tại `http://localhost:8080` (nhấn `Ctrl + F5` sau mỗi lần sửa để xóa cache).

---

## 2. Cấu Trúc Thư Mục & Tài Nguyên Quan Trọng

```text
d:\Thien Vipassana\ChuaOnline\
├── index.html                        # File mã nguồn chính (~17.843 dòng: HTML + CSS + Three.js + AI + ZoneManager)
├── gallery_config.js                 # Cấu hình danh sách tranh triển lãm & fallback cho static host
├── Ambient ThienNCL.MP3              # Âm thanh nền hành thiền (tự động phát lặp liên tục)
├── data\
│   └── PhapDanhThuanViet.json        # Danh sách pháp danh thuần Việt (đã lọc bỏ CL, C, Thiện Tuệ)
├── models_3d\                        # 14 mô hình 3D (.glb) tải song song + lưu CacheStorage
│   ├── chanh_dien_chua_viet.glb      # Chánh Điện Đại Thiền Đường (~2.454 tris)
│   ├── su_phu.glb                    # Chư Tăng ngồi thiền kiết già (~22.896 tris)
│   ├── be_nam_ao_lam.glb             # Nhân vật Nam áo tràng lam (~22.896 tris)
│   ├── be_nu_ao_hong.glb             # Nhân vật Nữ áo tràng hồng (~22.896 tris)
│   ├── tuong_phat_hoang.glb          # Đại tượng Phật Hoàng Trần Nhân Tông (~35.376 tris)
│   ├── tuong_bac_ho.glb              # Đại tượng Chủ tịch Hồ Chí Minh (~33.824 tris)
│   ├── tuong_quan_am.glb             # Tượng Bồ Tát Quán Thế Âm (~15.880 tris)
│   ├── tuong_phat_gac_chuong.glb     # Tượng Phật Thích Ca ngồi thiền (~34.744 tris)
│   ├── tuong_phat_ngoc_thai_lan.glb  # Tượng Phật Ngọc Thái Lan (~11.702 tris)
│   ├── tuong_phat_cho.glb            # Tượng Phật Che Chở / Phật Chó (~34.112 tris)
│   ├── safe_guard.glb                # Biểu tượng 3D SafeGuard Hộ Pháp 2 mặt (~10.204 tris)
│   └── (tuong_phat_duoc_su / tuong_phat_tinh_yeu / tuong_me_bong_con.glb)
├── AnhTrienLam\                      # Tranh dãy Tây — Triển lãm Pháp Bảo Tranh Nghệ Thuật (34 khung)
├── AnhTrienLamTonGiao\               # Tranh dãy Tây — Triển lãm Pháp Bảo Tranh Tôn Giáo (34 khung)
├── AnhTrienLamDoanThe\               # Tranh dãy Tây — Triển lãm Pháp Bảo Các Ban Ngành Đoàn Thể (34 khung)
├── AnhPhapChu\                       # 4 thư mục con dãy Đông (ThuVienPhapChu + 3 phòng triển lãm 144 khung/phòng)
├── Tranh Ho Phap\                    # Nguồn tranh cho Nhà Thờ Gia Tiên (3 gian) & 2 Tòa Pháp Bảo (87 khung)
│   ├── ghep_anh.py                   # Script ghép ảnh & tự động báo số khung trống Nhóm 2 (đồng bộ từ index.html)
│   └── Tranh Chan The\TranhChanThe.JPG # Tranh duy nhất treo chính tâm gian TÂM LINH PHÁP BẢO (1363×2048)
├── AnhTrongWC\                       # 12 ảnh treo trong Block WC chuẩn (tải lười nén 270×480)
├── Safe Guard\                       # Ảnh gốc SafeGuard Status.png
├── ThietKeKhongGian\                 # Tranh ốp tường Thư Viện Pháp Bảo & Phòng Coaching
├── QUY_DINH_GIT_DEPLOY.md            # Quy tắc khóa nhánh main & làm việc trên dev
├── MAT_BANG_THIET_KE_CHUA_ONLINE_3D.md
└── README.md                         # Tài liệu kiến trúc kỹ thuật này
```

---

## 3. Hệ Trục Tọa Độ 3D & Bản Đồ Các Công Trình Đã Xây Dựng

Hệ trục tọa độ Three.js quy ước:
- **Trục X:** Tây (`-X`) ↔ Đông (`+X`).
- **Trục Z:** Bắc (`-Z`, Hậu chùa / Núi Chí Linh) ↔ Nam (`+Z`, Cổng Tam Quan / Đại Hồ Minh Đường).
- **Trục Y:** Độ cao mặt sàn (`0.0m` ngoài sân; `HALL_FLOOR_Y = 0.45m` nền Thượng Điện; `0.40m` đường dạo quanh Đại Hồ; `4.48m` khu 3 Phòng sườn núi; `21.00m` Lầu Sơn Đài Núi Chí Linh).

### 3.1. Ba Phân Vùng Tường Bao Chính (`getZoneCompartment(x, z)`)
1. **`'hall'` — Chánh Điện Đại Thiền Đường:** `|x| <= 8.05`, `z ∈ [-6.95, 9.05]`, sàn `HALL_FLOOR_Y = 0.45m`.
   - **Sư Phụ (`SU_PHU_POS`):** `{ x: 0.0, z: -4.85 }`, hướng Nam (`rotY = 0`), vòng bảo vệ `r = 1.10m`.
   - **36 Bồ đoàn trong Chánh Điện:** 6 hàng `rz ∈ [-3.2, -1.6, 0.0, 1.6, 3.2, 4.8]` × 6 cột `cx ∈ [-5.0, -3.6, -2.2, 2.2, 3.6, 5.0]`, Đại lộ trung tâm `x = 0.0` rộng `4.4m`.
   - **Tượng Phật nóc Chánh Điện:** `statueChanhDien` trên chóp mái (`y ≈ 11.01m`).
2. **`'inner'` — Sân Nội Tự:** `|x| < 13.5`, `z ∈ [-7.0, 22.5]` (ngoài Chánh Điện).
   - Lư hương chính `(0, 15.2)`, 12 bồ đoàn sân thiền vườn, Gác Chuông 2 tầng `(10.2, 17.0)` (2 tượng Phật tầng 1 & tầng 2), 5 Cổng Vòm Nội Tự (Cổng Nam *"CHÁNH NIỆM & BUÔNG BỎ"* tại `(0, 22.5)` có tượng Phật đỉnh mái và đôi **Tượng Phật Chó** hai bên tại `(±2.15, 23.35)`).
3. **`'outer'` — Khuôn Viên Ngoại Vi & Các Khu Mở Rộng:**
   - **2 Quảng trường Đại Tượng:** Phật Hoàng Trần Nhân Tông `(-22.0, -5.2)` và Chủ tịch Hồ Chí Minh `(22.0, -5.2)` (mỗi nơi 16 bồ đoàn).
   - **Đài Tượng Bồ Tát Quán Thế Âm sân chùa:** `(6.5, 25.8)` + **Thùng Công Đức 3D** `(8.6, 25.3)` (click mở hộp thoại Công Đức).
   - **Hồ Sen Tịnh Tâm `(-15.5, 27.0)`** & **Giếng Cổ Đá Ong `(14.5, 27.0)`**.
   - **Dãy 4 phòng phía Tây (`x ∈ [-36.8, -30.2]`):**
     - `Thư Viện Pháp Bảo` (`cz = 36.31`, Sư Hộ Pháp + tượng Phật Ngọc & Phật Gác Chuông).
     - 3 Phòng Triển Lãm Pháp Bảo Tranh (`cz = 26.04 / 15.77 / 5.50`, mỗi phòng 34 khung `9:16` = `102` khung, đặt Sư Hộ Tông, Hòa Thượng Thanh Vân, Thích Bình Tâm).
   - **Dãy 4 phòng Pháp Chủ phía Đông (`x ∈ [30.2, 36.8]`, không đặt Sư):**
     - `Thư Viện Pháp Chủ` (`cz = 5.50`): 3 bức tranh tường chủ đề Tre Việt Nam + Kệ tượng 9 tầng kim tự tháp (Tầng 9: 1 tượng Bác Hồ có đài ngồi 3 cấp; Tầng 8→1: 2..9 = `44` tượng Phật Gác Chuông, tự ẩn khi `> 23m`).
     - 3 Phòng Triển Lãm Pháp Chủ (`cz = 15.77 / 26.04 / 36.31`): `144` khung/phòng = `432` khung nén `270×480` tải lười.
   - **Nhà Thờ Gia Tiên — 3 Gian (`x ∈ [64.39, 70.99], z ∈ [-5.39, 24.61]`):**
     - Gian Trái `Tri Ân` (`cz = -0.39`, 12 khung lớn), Gian Giữa `NHÀ THỜ GIA TIÊN` (`cz = 9.61`, 12 khung lớn), Gian Phải `Hộ Pháp` (`cz = 19.88`, 12 khung tường + 3 khung nằm phẳng trên sàn = `15` khung; Án bàn thờ đặt tượng 3D `safe_guard.glb`; Sư **Thích Hộ Quốc** quay về Đài Bác Hồ; Hộp đèn LED Đỏ–Vàng 2 mặt *"⚠ NOTICE ⚠ / HO PHAP AREA — UNDER CONSTRUCTION"* tại `(63.60, 14.88)`).
   - **2 Tòa Pháp Bảo (`x ∈ [57.57, 64.17], z ∈ [26.00, 46.27]`):**
     - `PHÁP BẢO VÔ NGÃ` (`cz = 31.00`) & `PHÁP BẢO CHÁNH PHÁP` (`cz = 41.27`), mỗi Tòa có 12 khung tường + 12 khung áp trần nhà úp mặt xuống đất (`-Y`) = `48` khung.
   - **Gian `TÂM LINH PHÁP BẢO` (`x ∈ [-11.62, -5.02], z ∈ [57.65, 67.65]`):** 1 gian đơn mở mặt Đông, lòng sàn trống, treo duy nhất 1 bức tranh `TranhChanThe.JPG` chuẩn tỷ lệ `1363×2048` (`2.13m × 3.20m`, `0%` cắt, `0%` kéo giãn).
   - **8 Tượng Bồ Tát Quán Thế Âm trang trí/chiêm bái tỷ lệ `0.55`** (`buildOrnamentalQuanAmTamQuan`, KHÔNG nằm trong `BUDDHA_STATUES`): đặt ngoài Đại Cổng Tam Quan tại `(-6.08, 48.38)`, `(5.93, 47.69)`, `(-10.20, 49.35)`, `(-13.26, 49.89)`, `(-17.12, 59.95)`, `(-23.54, 65.19)`, `(-25.71, 61.88)` và `(7.91, 63.16)`.
   - **9 Tòa Tháp Bát Giác 9 tầng + 3 tầng hầm (`OCT_TOWER_CONFIGS`):** Xây theo kiến trúc prefab, chỉ khởi tạo & hiển thị khi người chơi lại gần `< 13.5m` (ẩn `> 15.5m` + bật nắp cỏ che miệng hầm).
   - **Phòng Nghỉ Lữ Khách (`TÙY NGHI SỬ DỤNG`, `cx = 9.8, cz = 57.5`):** 2 bộ nệm futon, máy lạnh, Block WC chuẩn khép kín (`createStandardWCBlock`).
   - **Núi Chí Linh & Khu 3 Phòng Sườn Núi:** Đường bậc thang vòng quanh núi, Khu 3 Phòng (`Phòng Coaching`, `Phòng Đào Tạo`, `Phòng Thư Giãn` + WC tại `y = 4.48m`), đỉnh Lầu Sơn Đài (`y = 21.00m`, Đại Tượng Phật Thích Ca scale `5.0` + 6 bồ đoàn).
   - **Đại Hồ Minh Đường & Vọng Cảnh Đài:** Đường dạo elip nâng cao `0.40m`, Cầu Đông dẫn ra đảo giữa hồ đặt **Đại Tượng Bồ Tát Quán Thế Âm (scale `6.5`, cao ~23.5m)** tại `(0, 106.0)`, và **Vọng Cảnh Đài 3 tầng** bờ Nam `(0, 158.0)`.

---

## 4. Kiến Trúc Tối Ưu Hiệu Năng Nền Tảng (Sẵn Sàng Mở Rộng 10×)

Để hệ thống vận hành mượt mà ở hiện tại và chịu tải tốt khi mở rộng gấp **10 lần** (thêm nhiều chùa, khu nhà, đường đi, tượng mới), `index.html` đã được chuẩn hóa 5 lớp tối ưu cốt lõi:

### 4.1. Lưới Sàn Không Gian `SpatialFloorGrid` (`20m × 20m`)
- Thay vì mỗi khung hình bắn `5` tia `feetRay` quét toàn bộ mảng `sceneFloorMeshes` (`300` lượt quét toàn bản đồ/giây), `SpatialFloorGrid.getNearby(x, z)` tự động lập chỉ mục mọi mặt sàn vào lưới ô vuông `20m × 20m` (nới biên `±0.60m` để bao trọn `_FOOT_OFFSETS`, sàn rộng `> 70m` đưa vào `globalFloors`, tự động cập nhật khi có sàn mới được thêm trễ như Tháp Bát Giác).
- Chi phí tính độ cao bước chân luôn giữ nguyên **`O(1)`** dù bản đồ mở rộng tới hàng nghìn mặt sàn.

### 4.2. Kiến Trúc Phân Tầng Hiển Thị `ZoneManager` (3 Tầng + Bóng Đổ Động)
Bộ `window.ZoneManager` chạy chu kỳ `0.16s` trong `loop()` và gọi tức thì `ZoneManager.update(true)` ngay khi dịch chuyển (`spawnPlayer`, `goToDestination`, `teleportToOctTower`, đổi Ngày/Đêm):
- **Tầng 1 — Đường chân trời luôn hiện (`alwaysVisible: true`):** Nền đất, Núi Chí Linh, Đại Hồ, đường chính, vỏ Chánh Điện, Tam Quan, Tường Bao, Gác Chuông, vỏ ngoài 3 Phòng sườn núi, Vọng Cảnh Đài và các Đại Tượng lớn (Phật Núi Chí Linh, Quán Thế Âm giữa Hồ, Phật Hoàng, Bác Hồ, Quán Thế Âm sân chùa). Vẫn được đăng ký `shadowDist` (`26–34m`) để **tự tắt `castShadow` khi ở ngoài tầm hộp bóng nắng**.
- **Tầng 2 — Vỏ công trình tầm trung (`< 88m / > 100m`) & Nội thất/Tranh chỉ hiện khi lại gần (`< 28–40m`):**
  - Toàn bộ khung tranh, kệ tượng, bàn ghế, futon, máy lạnh, Block WC bên trong Thư Viện Pháp Bảo, 3 Phòng Triển Lãm Tây, 4 Phòng Pháp Chủ Đông, Nhà Thờ Gia Tiên, 2 Tòa Pháp Bảo, Tâm Linh Pháp Bảo, Phòng Nghỉ Lữ Khách và 3 Phòng sườn núi đều tự ẩn khi đứng xa và chỉ tải ảnh/hiện khi tiến tới gần.
- **Tầng 3 — Tượng nhỏ, vật dụng, Ghost & chư Tăng (`< 32–56m`):**
  - 6 tượng Quán Thế Âm `0.55`, đôi Phật Chó, tượng Phật nhỏ Gác Chuông/Cổng Nội Tự, bồ đoàn ngoài trời, đèn đá, lư hương, chi tiết Hồ Sen, Thùng Công Đức.
  - **9 Tòa Tháp Bát Giác:** giữ cơ chế lazy build & streaming `< 13.5m` hiện / `> 15.5m` ẩn qua `updateOctTowerProximityStreaming(force)` (đã tiết lưu chu kỳ `0.16s`).
  - **Đồng tu ảo (`ghostObjs`), 9 Ghost Hành Hương & 6 chư Tăng (`22.896` tris/người):** `applyCharLOD()` ẩn lưới 3D + vạt áo con + nhãn tên và bỏ qua kiểm tra tường chắn `SOLID_WALL_SEGMENTS` khi ở xa `>= 45m` (`<= 41m` bật lại; `<= 18m` mới bật `castShadow`), trong khi **100% trí tuệ nhân tạo, lộ trình Quy Y – Đảnh Lễ và `BD_OCCUPIED` vẫn chạy ngầm liên tục**.
  - **Chim chùa (`templeBirds`):** ẩn và bỏ qua tính toán vỗ cánh khi ở xa `> 38m`.
  - **Thùng Công Đức (`pointermove` / `pointerup`):** dùng chung 1 `Raycaster` và bỏ qua 100% khi ở xa `> 22m` hoặc đang ẩn.

### 4.3. Hộp Bóng Nắng `±24m` Bám Theo Bước Chân & Tự Tắt Đèn Ở Xa
- `updateDynamicLightingAndShadows()` thu gọn hộp bóng `sunLight` từ `±55m` cố định ở gốc tọa độ thành **`±24m` (`48m × 48m` trên `2048×2048`) bám theo vị trí người chơi**, khóa bước lưới `0.5m` chống rung viền bóng: sắc nét gấp ~2.3×, giảm ~80% diện tích render bóng, và có bóng đổ đầy đủ ở mọi tọa độ xa hàng trăm mét.
- Tự động tắt toàn bộ **8 đèn `PointLight` trong Chánh Điện** (`interiorLights`) khi người chơi & camera ra xa `> 24.5m` (`<= 21.5m` bật lại), tắt `statueLights` khi `> 26m`, và chỉ bật `nightArchLights` ban đêm trong bán kính gần người chơi.

### 4.4. Tối Ưu VRAM Phòng Tranh & Cơ Chế Xáo Trộn `Tranh Ho Phap`
- **Dãy Đông (`432` khung) & Dãy Tây (`102` khung) & `AnhTrongWC` (`12` ảnh):** Dùng chung Geometry, `castShadow = false`, `MeshBasicMaterial`, tải lười qua hàng đợi giới hạn luồng (`_eastProbeState`, `_westProbeState`), tự nén xuống Canvas `270×480` (`generateMipmaps = false`, giảm ~21× VRAM).
- **Bể tranh 2 nhóm `window._tranhHoPhapPool` (`87` khung tổng cộng):**
  - **Nhóm 1 (`/^safeguardstatus\d+\./i`):** khóa chặt cho riêng gian **HỘ PHÁP** (`15` khung = 12 tường + 3 sàn), xáo trộn ngẫu nhiên mỗi lần mở trang.
  - **Nhóm 2 (mọi file ảnh tên/định dạng bất kỳ còn lại trong `Tranh Ho Phap/`):** xáo trộn ngẫu nhiên cả danh sách ảnh lẫn **`GROUP2_TOTAL_FRAME_SLOTS = 72`** khung (Nhà Thờ Gia Tiên 12 + Tri Ân 12 + Pháp Bảo Vô Ngã 24 + Pháp Bảo Chánh Pháp 24) mỗi lần tải trang.
  - Script [`Tranh Ho Phap/ghep_anh.py`](./Tranh%20Ho%20Phap/ghep_anh.py) tự đọc `GROUP2_TOTAL_FRAME_SLOTS` từ `index.html` và luôn báo số khung còn trống của Nhóm 2 mỗi lần ghép ảnh (hoặc chạy `python ghep_anh.py --status`).

### 4.5. Quy Chuẩn Bắt Buộc Khi Xây Thêm Công Trình Mới (Mở Rộng 10×)
Mọi công trình, nhà mới, phòng tranh hoặc tượng mới thêm vào về sau **phải tuân thủ đúng 3 quy tắc**:
1. Tách riêng **vỏ kiến trúc ngoài** và **nội thất bên trong** (`interiorGrp`), rồi đăng ký vào `ZoneManager`:
   ```js
   ZoneManager.register({ group: shellGrp, cx, cz, tier: 2, showDist: 88, hideDist: 100, shadowDist: 26, initShadowOff: true });
   ZoneManager.register({ group: interiorGrp, cx, cz, tier: 2, showDist: 32, hideDist: 38, shadowDist: 16 });
   ```
2. Không tải ảnh độ phân giải gốc hàng loạt lúc khởi động; luôn tải lười qua `onFirstShow` và nén xuống Canvas phù hợp + `generateMipmaps = false` + `MeshBasicMaterial`.
3. Mọi `PointLight` mới thêm phải đẩy vào `lightingSystem.statueLights` để tự động tắt khi camera ở xa `> 26m`.

---

## 5. Bản Đồ Mã Nguồn Trong `index.html` (Codebase Index)

| Khu vực chức năng | Dòng (xấp xỉ) | Các hàm / biến quan trọng |
| :--- | :--- | :--- |
| **CSS & Giao diện HUD / Modal** | `1 – 560` | `#modal-overlay`, `#hud-temple-wrap`, `#dest-menu`, `#hud-actions` |
| **Cấu hình 5 Tôn Tượng & Bồ Đoàn** | `585 – 975` | `BUDDHA_STATUES` (5 Tôn Tượng), `BD_POS`, `BD_OCCUPIED`, `GHOSTS` |
| **Lưới Sàn & Quản Lý Tầng 10×** | `976 – 1235` | `SpatialFloorGrid`, `ZoneManager`, `updateFloorY` |
| **Ánh Sáng Ngày/Đêm & Bóng Động** | `1340 – 1560` | `lightingSystem`, `setupLights`, `updateDynamicLightingAndShadows`, `applyNightVisuals` |
| **Dựng Cảnh Chùa & Công Trình 3D** | `1863 – 9950` | `buildWallsAndExterior`, `buildDharmaLibrary`, `buildPictureGallery`, `buildPhapChuLibrary`, `buildEastPictureGallery`, `buildNhaThoGiaTien`, `buildPhapBao2Gian`, `buildTamLinhPhapBao`, `createStandardWCBlock`, `buildGuestRestRoom`, `OCT_TOWER_CONFIGS`, `updateOctTowerProximityStreaming` |
| **Tải 14 GLB & Khởi Tạo Nhân Vật** | `9958 – 10680` | `loadModels`, `createSitRobeSkirt`, `spawnPlayer`, `spawnGhosts` |
| **Lạy Phật, Va Chạm & Đồ Thị Đường** | `10787 – 12815` | `updateBowSequence`, `canMoveTo`, `NAV_NODES`, `NAV_EDGES`, `buildPathToVongCanhDai`, `buildPathToNuiChiLinh` |
| **Dịch Chuyển Điểm Đến & Di Chuyển** | `12816 – 13350` | `goToDestination`, `handleMove`, `SOLID_WALL_SEGMENTS` |
| **AI Đồng Tu, LOD Nhân Vật & Chim** | `13890 – 14750` | `applyCharLOD`, `animGhosts`, `templeBirds`, `updateTempleBirds` |
| **Smart Camera & Vòng Lặp Render** | `15100 – 15950` | `updateSmartCamera`, `loop`, `initThree`, `boot`, `autoEnterRandomAdmin` |
| **Quy Y 9 Tháp, Đảnh Lễ 5 Tượng & 9 Ghost Hành Hương** | `16100 – 17843` | `startQuyY9Thap`, `buildOctTowerToHallPath`, `startDanhLe5Tuong`, `buildNuiChiLinhToOctTowerPath`, `updatePilgrimGhost9` |

---

## 6. Các Hệ Thống Nghiệp Vụ & Cải Tiến Gần Đây

1. **Vào thẳng không gian Thiền Viện (`autoEnterRandomAdmin`):**
   - Mở web không cần màn hình đăng nhập: tự động chọn ngẫu nhiên Admin **`CL`** hoặc **`C`**, ngẫu nhiên giới tính Nam/Nữ, tự động bật nhạc nền `Ambient ThienNCL.MP3`, và xuất hiện ngay tại **`🚧 Công trường đang thi công`** (`cong_truong`).
   - Bấm bất kỳ địa điểm nào trong menu `#dest-menu` sẽ **dịch chuyển tức thì** (`goToDestination`) tới vị trí trống không va chạm, đồng thời gọi `ZoneManager.update(true)` để bật cảnh vật tại điểm đến trong `0ms`.
2. **Quy trình Quy Y 9 Tháp (`#b-quyy`):**
   - Xuất phát từ vị trí đảnh lễ trước bất kỳ Tháp Bát Giác `k` nào (`1..9`), tại mỗi tháp đảnh lễ **3 lần** (mỗi lần nghỉ ngẫu nhiên `1–3s`, đổi vị trí nhẹ trong bán kính điểm đảnh lễ rồi quay mặt vào tháp), đi lần lượt `k → k+1 → ...` và dừng hoàn tất tại tháp `k-1`.
3. **Quy trình Đảnh Lễ 5 Tôn Tượng (`#b-danhle`):**
   - Bắt đầu từ trong Chánh Điện: tự vào bồ đoàn trống → Lạy Phật → Xả Tọa Thiền → lần lượt di chuyển theo đường `0.5m` (có tránh va chạm/không đè nhau) tới **Tượng Phật Hoàng → Tượng Bác Hồ → Tượng Quán Thế Âm sân chùa → Tượng Phật Trên Núi Chí Linh**, hoàn tất đảnh lễ tại cả 5 Tôn Tượng (`BUDDHA_STATUES`).
4. **9 Nhân Vật Ghost Hành Hương Độc Lập (`updatePilgrimGhost9`):**
   - 9 nhân vật mang pháp danh: **`NCL`**, **`Linh`**, **`Chí Linh`**, **`Vô Thủ`**, **`Ottama Nhana`**, **`Mặt Trăng`**, **`DhammaSara`**, **`Minh Chí`**, **`Thiện Tuệ`** (Admin trước đây đổi sang `CL`).
   - Mỗi lần mở web, 9 Ghost phân bổ ngẫu nhiên vào 9 Tháp Bát Giác khác nhau, chạy tốc độ thực như người chơi theo chu trình vô tận: **Quy Y 9 Tháp (`k → k-1`) → Về Chánh Điện → Đảnh Lễ 5 Tôn Tượng → Từ Núi Chí Linh theo đường `0.5m` về lại Tháp `k` → Lặp lại**.
5. **Hệ thống dẫn đường Đại Hồ & Lệch làn ngẫu nhiên (`applySmoothLaneOffset`):**
   - Tự động chọn cung Tây/Đông quanh Đại Hồ Minh Đường lên Vọng Cảnh Đài không rớt xuống cỏ; áp dụng lệch làn `±0.45m` quanh tim đường và triệt tiêu về `0` tại điểm xuất phát, bồ đoàn và khe cửa (`DOORWAY_NODES`).

---

## 7. Quy Tắc Vàng Khi Chỉnh Sửa (Golden Rules Cho AI)

1. **Khóa nhánh `main`:** Chỉ chỉnh sửa và sao lưu trên nhánh `dev`; tuyệt đối không push `main` nếu chưa có lệnh phát hành chính thức.
2. **ASCII chuẩn trong JS:** Không dùng ký tự tiếng Việt / Unicode làm tên biến hoặc tên hàm trong `<script>`.
3. **Tính toàn vẹn đồ thị đường đi (`NAV_NODES` / `NAV_EDGES`):** Không thêm cạnh cắt qua `SOLID_WALL_SEGMENTS` hoặc vùng `!canMoveTo`; không `waypoints.shift()` bỏ qua điểm căn trước cửa (`DOORWAY_NODES`).
4. **Giữ nguyên 5 Tôn Tượng trong `BUDDHA_STATUES`:** Các tượng trang trí/chiêm bái đặt thêm (như 6 tượng Quán Thế Âm `0.55` ngoài Tam Quan) không thêm vào `BUDDHA_STATUES` trừ khi Thầy yêu cầu mở rộng vòng Đảnh Lễ.
5. **Luôn giữ vùng bảo vệ quanh chư Tăng & tuân thủ `ZoneManager`:** Bảo toàn vùng va chạm quanh Sư Phụ (`SU_PHU_POS`, `r = 1.10m`), Sư Hộ Pháp, Sư Hộ Tông, Hòa Thượng Thanh Vân, Thích Bình Tâm, Thích Hộ Quốc; và đăng ký mọi công trình/nội thất mới vào `ZoneManager` để giữ hiệu năng mượt mà khi mở rộng 10×.
