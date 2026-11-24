import os
from download_flags import DATA, CACHE_DIR
from render_engine import render_continent_poster

OUTPUT_DIR = r"d:\Thien Vipassana\ChuaOnline\QuocKy_9_16"
os.makedirs(OUTPUT_DIR, exist_ok=True)

mapping = [
    ("chau_a", "01_Quoc_Ky_Chau_A_9x16.png"),
    ("chau_au", "02_Quoc_Ky_Chau_Au_9x16.png"),
    ("chau_phi", "03_Quoc_Ky_Chau_Phi_9x16.png"),
    ("chau_my", "04_Quoc_Ky_Chau_My_9x16.png"),
    ("chau_dai_duong", "05_Quoc_Ky_Chau_Dai_Duong_9x16.png")
]

for key, fname in mapping:
    out_path = os.path.join(OUTPUT_DIR, fname)
    print(f"Đang tạo: {fname}...")
    render_continent_poster(DATA, key, out_path, CACHE_DIR)

print("\n--- HOÀN TẤT TẤT CẢ 5 BỨC ẢNH 9:16 ---")
