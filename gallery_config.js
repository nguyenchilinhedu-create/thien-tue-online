// ═════════════════════════════════════════════════════════════════════════
//  CẤU HÌNH TRANH CÁC PHÒNG TRIỂN LÃM PHÁP BẢO & PHÁP CHỦ (TỶ LỆ ĐỨNG 9:16)
// ═════════════════════════════════════════════════════════════════════════
//  HƯỚNG DẪN DÀNH CHO THẦY:
//
//  ★ CÁCH 1 (DỄ NHẤT & TIỆN LỢI NHẤT - KHÔNG CẦN SỬA CODE):
//    Thầy chỉ cần copy ảnh tỉ lệ đứng 9:16 vào thư mục tương ứng:
//      [Dãy Tây — bên phía Phật Hoàng Trần Nhân Tông]
//        1. Phòng Tranh Nghệ Thuật:                 "AnhTrienLam"
//        2. Phòng Tranh Tôn Giáo:                   "AnhTrienLamTonGiao"
//        3. Phòng Tranh Ban Ngành Đoàn Thể:         "AnhTrienLamDoanThe"
//      [Dãy Đông — bên phía Chủ Tịch Hồ Chí Minh (trong AnhPhapChu/)]
//        4. Thư Viện Pháp Chủ (3 bức Tre Việt Nam): "AnhPhapChu/ThuVienPhapChu"
//        5. Tranh Nghệ Thuật Tâm Linh Pháp Chủ:     "AnhPhapChu/TamLinhPhapChu"
//        6. Tranh Nghệ Thuật Tâm Linh Kinh Doanh:   "AnhPhapChu/TamLinhKinhDoanh"
//        7. Tranh Nghệ Thuật Tâm Linh Chính Trị:    "AnhPhapChu/TamLinhChinhTri"
//
//    Rồi đổi tên ảnh thành số từ 1 đến 34 trong mỗi thư mục phòng tranh:
//      - Vách Lưng:  từ 1.jpg đến 14.jpg  (Tầng trên: 1..7, Tầng dưới: 8..14)
//      - Vách Bắc:   từ 15.jpg đến 24.jpg (Tầng trên: 15..19, Tầng dưới: 20..24)
//      - Vách Nam:   từ 25.jpg đến 34.jpg (Tầng trên: 25..29, Tầng dưới: 30..34)
//    (Hệ thống tự nhận diện các đuôi .jpg, .jpeg, .png, .webp)
//    -> Khung nào CÓ ảnh thì tự động hiện, KHÔNG CÓ thì để khung lụa mộc thanh tịnh!
//
//  ★ CÁCH 2 (ĐẶT TÊN ẢNH TÙY Ý):
//    Điền đường dẫn ảnh cụ thể vào giữa 2 dấu nháy '' tương ứng bên dưới.
// ═════════════════════════════════════════════════════════════════════════

// ─────────────────────────────────────────────────────────────
// 1. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH NGHỆ THUẬT (AnhTrienLam)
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
// 2. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH TÔN GIÁO (AnhTrienLamTonGiao)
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
// 3. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH CÁC BAN NGÀNH ĐOÀN THỂ (AnhTrienLamDoanThe)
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
// 4. TRIỂN LÃM TRANH NGHỆ THUẬT TÂM LINH PHÁP CHỦ (AnhPhapChu/TamLinhPhapChu)
// ─────────────────────────────────────────────────────────────
window.GALLERY_PHAPCHU_ARTWORKS = {
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 5. TRIỂN LÃM TRANH NGHỆ THUẬT TÂM LINH KINH DOANH (AnhPhapChu/TamLinhKinhDoanh)
// ─────────────────────────────────────────────────────────────
window.GALLERY_KINHDOANH_ARTWORKS = {
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 6. TRIỂN LÃM TRANH NGHỆ THUẬT TÂM LINH CHÍNH TRỊ (AnhPhapChu/TamLinhChinhTri)
// ─────────────────────────────────────────────────────────────
window.GALLERY_CHINHTRI_ARTWORKS = {
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};
