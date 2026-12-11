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
// 7. NHÀ THỜ GIA TIÊN — 3 GIAN (Thư mục chung: "Tranh Ho Phap/" — 39 khung tranh lớn)
//    - Gian Giữa (NHÀ THỜ GIA TIÊN): #1  .. #12  -> nhận Nhom_01_iPhone.* .. Nhom_12_iPhone.* (hoặc 1.* .. 12.*)
//    - Gian Trái (TRI ÂN):           #13 .. #24  -> nhận Nhom_13_iPhone.* .. Nhom_24_iPhone.* (hoặc 13.* .. 24.*)
//    - Gian Phải (HỘ PHÁP):          01  .. 15   -> CHỈ nhận file có tên safeguardstatus01.* .. safeguardstatus15.*
//                                                   (.jpg, .png, .webp, .jpeg)
//                                                   + Trên 3 vách tường (12 khung): Vách Lưng 01..06 | Bắc 07..09 | Nam 10..12
//                                                   + Trải phẳng dưới sàn gỗ (3 khung): Trái 13 | Giữa 14 | Phải 15
// ─────────────────────────────────────────────────────────────
window.GALLERY_GIATIEN_ARTWORKS = {};
window.GALLERY_HOPHAP_SAFEGUARD_ARTWORKS = {};
