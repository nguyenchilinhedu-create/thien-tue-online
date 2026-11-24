import os
import urllib.request
import json

DATA = {
    "chau_a": {
        "title": "QUỐC KỲ CÁC NƯỚC CHÂU Á",
        "subtitle": "49 Quốc Gia & Vùng Lãnh Thổ • Bộ Sưu Tập Chuẩn 9:16",
        "cols": 5,
        "rows": 10,
        "countries": [
            ("vn", "Việt Nam"), ("jp", "Nhật Bản"), ("kr", "Hàn Quốc"), ("kp", "Triều Tiên"), ("cn", "Trung Quốc"),
            ("mn", "Mông Cổ"), ("th", "Thái Lan"), ("la", "Lào"), ("kh", "Campuchia"), ("mm", "Myanmar"),
            ("my", "Malaysia"), ("sg", "Singapore"), ("id", "Indonesia"), ("ph", "Philippines"), ("bn", "Brunei"),
            ("tl", "Đông Timor"), ("in", "Ấn Độ"), ("pk", "Pakistan"), ("bd", "Bangladesh"), ("lk", "Sri Lanka"),
            ("np", "Nepal"), ("bt", "Bhutan"), ("mv", "Maldives"), ("af", "Afghanistan"), ("kz", "Kazakhstan"),
            ("uz", "Uzbekistan"), ("tm", "Turkmenistan"), ("tj", "Tajikistan"), ("kg", "Kyrgyzstan"), ("sa", "Ả Rập Xê Út"),
            ("ae", "UAE"), ("qa", "Qatar"), ("kw", "Kuwait"), ("bh", "Bahrain"), ("om", "Oman"),
            ("ye", "Yemen"), ("iq", "Iraq"), ("ir", "Iran"), ("sy", "Syria"), ("jo", "Jordan"),
            ("lb", "Lebanon"), ("il", "Israel"), ("ps", "Palestine"), ("tr", "Thổ Nhĩ Kỳ"), ("cy", "Síp"),
            ("ge", "Gruzia"), ("am", "Armenia"), ("az", "Azerbaijan"), ("tw", "Đài Loan")
        ]
    },
    "chau_au": {
        "title": "QUỐC KỲ CÁC NƯỚC CHÂU ÂU",
        "subtitle": "45 Quốc Gia & Vùng Lãnh Thổ • Bộ Sưu Tập Chuẩn 9:16",
        "cols": 5,
        "rows": 9,
        "countries": [
            ("ru", "Nga"), ("gb", "Vương Quốc Anh"), ("fr", "Pháp"), ("de", "Đức"), ("it", "Ý"),
            ("es", "Tây Ban Nha"), ("pt", "Bồ Đào Nha"), ("nl", "Hà Lan"), ("be", "Bỉ"), ("ch", "Thụy Sĩ"),
            ("at", "Áo"), ("pl", "Ba Lan"), ("se", "Thụy Điển"), ("no", "Na Uy"), ("dk", "Đan Mạch"),
            ("fi", "Phần Lan"), ("ie", "Ireland"), ("gr", "Hy Lạp"), ("cz", "Séc"), ("sk", "Slovakia"),
            ("hu", "Hungary"), ("ro", "Romania"), ("bg", "Bulgaria"), ("ua", "Ukraine"), ("by", "Belarus"),
            ("rs", "Serbia"), ("hr", "Croatia"), ("ba", "Bosnia & H."), ("si", "Slovenia"), ("mk", "Bắc Macedonia"),
            ("al", "Albania"), ("me", "Montenegro"), ("xk", "Kosovo"), ("ee", "Estonia"), ("lv", "Latvia"),
            ("lt", "Litva"), ("md", "Moldova"), ("mt", "Malta"), ("lu", "Luxembourg"), ("is", "Iceland"),
            ("ad", "Andorra"), ("mc", "Monaco"), ("li", "Liechtenstein"), ("sm", "San Marino"), ("va", "Vatican")
        ]
    },
    "chau_phi": {
        "title": "QUỐC KỲ CÁC NƯỚC CHÂU PHI",
        "subtitle": "54 Quốc Gia • Bộ Sưu Tập Chuẩn 9:16",
        "cols": 6,
        "rows": 9,
        "countries": [
            ("eg", "Ai Cập"), ("za", "Nam Phi"), ("ng", "Nigeria"), ("ke", "Kenya"), ("et", "Ethiopia"), ("ma", "Maroc"),
            ("dz", "Algeria"), ("tn", "Tunisia"), ("gh", "Ghana"), ("ci", "Bờ Biển Ngà"), ("sn", "Senegal"), ("ug", "Uganda"),
            ("tz", "Tanzania"), ("mg", "Madagascar"), ("ao", "Angola"), ("mz", "Mozambique"), ("cm", "Cameroon"), ("sd", "Sudan"),
            ("ss", "Nam Sudan"), ("cd", "CHDC Congo"), ("cg", "Congo"), ("zm", "Zambia"), ("zw", "Zimbabwe"), ("bw", "Botswana"),
            ("na", "Namibia"), ("rw", "Rwanda"), ("bi", "Burundi"), ("ml", "Mali"), ("ne", "Niger"), ("td", "Chad"),
            ("bf", "Burkina Faso"), ("gn", "Guinea"), ("bj", "Benin"), ("tg", "Togo"), ("sl", "Sierra Leone"), ("lr", "Liberia"),
            ("mr", "Mauritania"), ("ly", "Libya"), ("so", "Somalia"), ("er", "Eritrea"), ("dj", "Djibouti"), ("cf", "Trung Phi"),
            ("ga", "Gabon"), ("gq", "Guinea X.Đạo"), ("mw", "Malawi"), ("ls", "Lesotho"), ("sz", "Eswatini"), ("mu", "Mauritius"),
            ("sc", "Seychelles"), ("km", "Comoros"), ("cv", "Cape Verde"), ("st", "São Tomé"), ("gm", "Gambia"), ("gw", "Guinea-Bissau")
        ]
    },
    "chau_my": {
        "title": "QUỐC KỲ CÁC NƯỚC CHÂU MỸ",
        "subtitle": "35 Quốc Gia • Bộ Sưu Tập Chuẩn 9:16",
        "cols": 5,
        "rows": 7,
        "countries": [
            ("us", "Hoa Kỳ"), ("ca", "Canada"), ("mx", "Mexico"), ("cu", "Cuba"), ("jm", "Jamaica"),
            ("ht", "Haiti"), ("do", "CH Dominica"), ("gt", "Guatemala"), ("hn", "Honduras"), ("sv", "El Salvador"),
            ("ni", "Nicaragua"), ("cr", "Costa Rica"), ("pa", "Panama"), ("bz", "Belize"), ("bs", "Bahamas"),
            ("bb", "Barbados"), ("tt", "Trinidad & T."), ("lc", "Saint Lucia"), ("gd", "Grenada"), ("vc", "St. Vincent"),
            ("ag", "Antigua & B."), ("dm", "Dominica"), ("kn", "St. Kitts"), ("br", "Brazil"), ("ar", "Argentina"),
            ("co", "Colombia"), ("cl", "Chile"), ("pe", "Peru"), ("ve", "Venezuela"), ("ec", "Ecuador"),
            ("bo", "Bolivia"), ("py", "Paraguay"), ("uy", "Uruguay"), ("gy", "Guyana"), ("sr", "Suriname")
        ]
    },
    "chau_dai_duong": {
        "title": "QUỐC KỲ CHÂU ĐẠI DƯƠNG",
        "subtitle": "16 Quốc Gia & Vùng Lãnh Thổ • Bộ Sưu Tập Chuẩn 9:16",
        "cols": 4,
        "rows": 4,
        "countries": [
            ("au", "Úc (Australia)"), ("nz", "New Zealand"), ("pg", "Papua New Guinea"), ("fj", "Fiji"),
            ("sb", "Quần đảo Solomon"), ("vu", "Vanuatu"), ("ws", "Samoa"), ("ki", "Kiribati"),
            ("fm", "Micronesia"), ("to", "Tonga"), ("pw", "Palau"), ("mh", "Quần đảo Marshall"),
            ("tv", "Tuvalu"), ("nr", "Nauru"), ("ck", "Quần đảo Cook"), ("nu", "Niue")
        ]
    }
}

CACHE_DIR = r"d:\Thien Vipassana\ChuaOnline\QuocKy_9_16\flags_cache"
os.makedirs(CACHE_DIR, exist_ok=True)

all_codes = set()
for c_data in DATA.values():
    for code, _ in c_data["countries"]:
        all_codes.add(code.lower())

print(f"Tổng số cờ cần tải: {len(all_codes)}")

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
failed = []

for idx, code in enumerate(sorted(all_codes), 1):
    file_path = os.path.join(CACHE_DIR, f"{code}.png")
    if not os.path.exists(file_path) or os.path.getsize(file_path) == 0:
        url = f"https://flagcdn.com/w320/{code}.png"
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()
                with open(file_path, "wb") as f:
                    f.write(data)
        except Exception as e:
            failed.append((code, str(e)))

print(f"Đã tải xong. Lỗi: {len(failed)}")
if failed:
    print("Các mã lỗi:", failed)
