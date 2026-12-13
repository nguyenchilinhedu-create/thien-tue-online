// ═════════════════════════════════════════════════════════════════════════
//  CẤU HÌNH TRANH CÁC PHÒNG TRIỂN LÃM PHÁP BẢO & PHÁP CHỦ (TỶ LỆ ĐỨNG 9:16)
// ═════════════════════════════════════════════════════════════════════════
//  HƯỚNG DẪN DÀNH CHO THẦY:
//
//  ★ CÁCH 1 (DỄ NHẤT & TIỆN LỢI NHẤT - KHÔNG CẦN SỬA CODE):
//    Thầy chỉ cần copy ảnh tỉ lệ đứng 9:16 vào thư mục tương ứng:
//      [Dãy Tây — bên phía Phật Hoàng Trần Nhân Tông: 34 khung / phòng (1.jpg .. 34.jpg)]
//        1. Phòng Tranh Nghệ Thuật:                 "AnhTrienLam"
//        2. Phòng Tranh Tôn Giáo:                   "AnhTrienLamTonGiao"
//        3. Phòng Tranh Ban Ngành Đoàn Thể:         "AnhTrienLamDoanThe"
//           - Vách Lưng (Tây): 1..14   | Vách Bắc: 15..24   | Vách Nam: 25..34
//
//      [Dãy Đông — bên phía Chủ Tịch Hồ Chí Minh (trong AnhPhapChu/): 144 khung / phòng (1.jpg .. 144.jpg)]
//        4. Thư Viện Pháp Chủ (3 bức Tre Việt Nam): "AnhPhapChu/ThuVienPhapChu"
//        5. Tranh Nghệ Thuật Tâm Linh Pháp Chủ:     "AnhPhapChu/TamLinhPhapChu"
//        6. Tranh Nghệ Thuật Tâm Linh Kinh Doanh:   "AnhPhapChu/TamLinhKinhDoanh"
//        7. Tranh Nghệ Thuật Tâm Linh Chính Trị:    "AnhPhapChu/TamLinhChinhTri"
//           - Vách Lưng (Đông, 16 cột × 4 tầng): 1 .. 64    (Hàng 1: 1..16 | Hàng 2: 17..32 | Hàng 3: 33..48 | Hàng 4: 49..64)
//           - Vách Bắc (10 cột × 4 tầng):        65 .. 104  (Hàng 1: 65..74 | Hàng 2: 75..84 | Hàng 3: 85..94 | Hàng 4: 95..104)
//           - Vách Nam (10 cột × 4 tầng):        105 .. 144 (Hàng 1: 105..114 | Hàng 2: 115..124 | Hàng 3: 125..134 | Hàng 4: 135..144)
//
//    (Hệ thống tự nhận diện các đuôi .jpg, .png, .webp, .jpeg)
//    -> Khung nào CÓ ảnh thì tự động hiện, KHÔNG CÓ thì để khung lụa mộc thanh tịnh!
//
//  ★ CÁCH 2 (CHỈ ĐỊNH ĐƯỜNG DẪN TÙY Ý):
//    Điền đường dẫn ảnh theo số khung (VD: 1: 'AnhPhapChu/TamLinhPhapChu/ten_anh.jpg') vào đối tượng tương ứng bên dưới.
// ═════════════════════════════════════════════════════════════════════════

// ─────────────────────────────────────────────────────────────
// 1. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH NGHỆ THUẬT (AnhTrienLam — 34 khung)
// ─────────────────────────────────────────────────────────────
window.GALLERY_ARTWORKS = {
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 2. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH TÔN GIÁO (AnhTrienLamTonGiao — 34 khung)
// ─────────────────────────────────────────────────────────────
window.GALLERY_RELIGIOUS_ARTWORKS = {
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 3. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH CÁC BAN NGÀNH ĐOÀN THỂ (AnhTrienLamDoanThe — 34 khung)
// ─────────────────────────────────────────────────────────────
window.GALLERY_CIVIC_ARTWORKS = {
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 4. TRIỂN LÃM TRANH NGHỆ THUẬT TÂM LINH PHÁP CHỦ (AnhPhapChu/TamLinhPhapChu — 144 khung: 1..144)
//    Chỉ cần thả ảnh 1.jpg .. 144.jpg (.png/.webp/.jpeg) vào thư mục, hoặc ghi đè theo số khung ở đây:
// ─────────────────────────────────────────────────────────────
window.GALLERY_PHAPCHU_ARTWORKS = {};

// ─────────────────────────────────────────────────────────────
// 5. TRIỂN LÃM TRANH NGHỆ THUẬT TÂM LINH KINH DOANH (AnhPhapChu/TamLinhKinhDoanh — 144 khung: 1..144)
// ─────────────────────────────────────────────────────────────
window.GALLERY_KINHDOANH_ARTWORKS = {};

// ─────────────────────────────────────────────────────────────
// 6. TRIỂN LÃM TRANH NGHỆ THUẬT TÂM LINH CHÍNH TRỊ (AnhPhapChu/TamLinhChinhTri — 144 khung: 1..144)
// ─────────────────────────────────────────────────────────────
window.GALLERY_CHINHTRI_ARTWORKS = {};

// ─────────────────────────────────────────────────────────────
// 7 & 8. NGUỒN ẢNH CHUNG "Tranh Ho Phap/" — CƠ CHẾ 2 NHÓM XÁO TRỘN NGẪU NHIÊN MỖI LẦN MỞ WEB
//    - Nhóm 1 (tên dạng safeguardstatusXY.*):
//        + Khóa riêng vào khu vực HỘ PHÁP (15 vị trí: 12 khung tường + 3 khung trải dưới sàn gỗ).
//        + Mỗi lần mở web sẽ xáo trộn ngẫu nhiên vị trí các ảnh safeguardstatusXY.* trong 15 khung của HỘ PHÁP.
//    - Nhóm 2 (tất cả file ảnh có tên & định dạng bất kỳ còn lại trong "Tranh Ho Phap/"):
//        + Xáo trộn ngẫu nhiên cả danh sách ảnh lẫn danh sách 72 vị trí khung trống của 4 nơi còn lại:
//            1. NHÀ THỜ GIA TIÊN (12 khung tường)
//            2. TRI ÂN (12 khung tường)
//            3. Tòa PHÁP BẢO VÔ NGÃ (12 khung tường + 12 khung áp trần nhà = 24 vị trí)
//            4. Tòa PHÁP BẢO CHÁNH PHÁP (12 khung tường + 12 khung áp trần nhà = 24 vị trí)
//        + Mỗi lần truy cập / tải lại trang sẽ tự động tạo một phương án sắp xếp (arrange) mới không trùng lặp!
// ─────────────────────────────────────────────────────────────
window.GALLERY_GIATIEN_ARTWORKS = {};
window.GALLERY_HOPHAP_SAFEGUARD_ARTWORKS = {};
window.GALLERY_HOPHAP_SAFEGUARD_LIST = [];
window.GALLERY_PHAPBAO_EXTRA_LIST = [];
