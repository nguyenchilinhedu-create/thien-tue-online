// ═════════════════════════════════════════════════════════════════════════
//  CẤU HÌNH TRANH 3 PHÒNG TRIỂN LÃM PHÁP BẢO (TỶ LỆ ĐỨNG 9:16)
// ═════════════════════════════════════════════════════════════════════════
//  HƯỚNG DẪN DÀNH CHO THẦY:
//
//  ★ CÁCH 1 (DỄ NHẤT & TIỆN LỢI NHẤT - KHÔNG CẦN SỬA CODE):
//    Thầy chỉ cần copy ảnh tỉ lệ đứng 9:16 vào thư mục tương ứng:
//      1. Phòng Tranh Nghệ Thuật:             thư mục "AnhTrienLam"
//      2. Phòng Tranh Tôn Giáo:               thư mục "AnhTrienLamTonGiao"
//      3. Phòng Tranh Ban Ngành Đoàn Thể:     thư mục "AnhTrienLamDoanThe"
//
//    Rồi đổi tên ảnh thành số từ 1 đến 34 trong mỗi thư mục:
//      - Vách Lưng  (Tây): từ 1.jpg đến 14.jpg  (Tầng trên: 1..7, Tầng dưới: 8..14)
//      - Vách Trái  (Bắc): từ 15.jpg đến 24.jpg (Tầng trên: 15..19, Tầng dưới: 20..24)
//      - Vách Phải  (Nam): từ 25.jpg đến 34.jpg (Tầng trên: 25..29, Tầng dưới: 30..34)
//    (Hệ thống tự nhận diện các đuôi .jpg, .jpeg, .png, .webp)
//    -> Khung nào CÓ ảnh thì tự động hiện, KHÔNG CÓ thì để khung lụa mộc thanh tịnh!
//
//  ★ CÁCH 2 (ĐẶT TÊN ẢNH TÙY Ý):
//    Nếu Thầy muốn chỉ định đường dẫn file cụ thể cho từng khung,
//    Thầy chỉ cần điền đường dẫn ảnh vào giữa 2 dấu nháy '' tương ứng bên dưới:
// ═════════════════════════════════════════════════════════════════════════

// ─────────────────────────────────────────────────────────────
// 1. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH NGHỆ THUẬT (Thư mục: AnhTrienLam)
// ─────────────────────────────────────────────────────────────
window.GALLERY_ARTWORKS = {
  // Vách Lưng (Tây - 14 khung)
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  // Vách Trái (Bắc - 10 khung)
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  // Vách Phải (Nam - 10 khung)
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 2. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH TÔN GIÁO (Thư mục: AnhTrienLamTonGiao)
// ─────────────────────────────────────────────────────────────
window.GALLERY_RELIGIOUS_ARTWORKS = {
  // Vách Lưng (Tây - 14 khung)
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  // Vách Trái (Bắc - 10 khung)
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  // Vách Phải (Nam - 10 khung)
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};

// ─────────────────────────────────────────────────────────────
// 3. PHÒNG TRIỂN LÃM PHÁP BẢO TRANH CÁC BAN NGÀNH ĐOÀN THỂ (Thư mục: AnhTrienLamDoanThe)
// ─────────────────────────────────────────────────────────────
window.GALLERY_CIVIC_ARTWORKS = {
  // Vách Lưng (Tây - 14 khung)
  lung_top_1: '', lung_top_2: '', lung_top_3: '', lung_top_4: '', lung_top_5: '', lung_top_6: '', lung_top_7: '',
  lung_bot_1: '', lung_bot_2: '', lung_bot_3: '', lung_bot_4: '', lung_bot_5: '', lung_bot_6: '', lung_bot_7: '',
  // Vách Trái (Bắc - 10 khung)
  trai_top_1: '', trai_top_2: '', trai_top_3: '', trai_top_4: '', trai_top_5: '',
  trai_bot_1: '', trai_bot_2: '', trai_bot_3: '', trai_bot_4: '', trai_bot_5: '',
  // Vách Phải (Nam - 10 khung)
  phai_top_1: '', phai_top_2: '', phai_top_3: '', phai_top_4: '', phai_top_5: '',
  phai_bot_1: '', phai_bot_2: '', phai_bot_3: '', phai_bot_4: '', phai_bot_5: ''
};
