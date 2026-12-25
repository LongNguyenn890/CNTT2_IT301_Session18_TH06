"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    cleaned = " ".join(text.split()).lower()
    for tier in TIERS:
        if tier.lower() == cleaned:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")

def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    cleaned_code = code.strip().upper()
    if not (len(cleaned_code) == 6 and cleaned_code[:2] == "VN" and cleaned_code[2:].isdigit()):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    if any(passenger[0] == cleaned_code for passenger in waitlist):
        raise ValueError(f"Hành khách đã trong danh sách chờ: {cleaned_code}")
    
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Tên hành khách không được để trống")
    
    tier = check_tier(tier_text)
    
    point_raw = str(points_text).strip()
    
    if not point_raw.isdigit() or not (0 <= int(point_raw) <= 10000000):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    
    point = int(point_raw)
    
    cleaned_time = time_text.strip()
    
    if not (len(cleaned_time) == 5 and cleaned_time[2] == ":" and cleaned_time[:2].isdigit() and cleaned_time[3:].isdigit() and 0 <= int(cleaned_time[:2]) <= 23 and 0 <= int(cleaned_time[3:]) <= 59):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((cleaned_code, cleaned_name, tier, point, cleaned_time))
    return cleaned_code
        


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(waitlist, key=lambda p: (TIER_RANK[p[2]], -p[3], p[4], p[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")

    raw = str(seats_text).strip()
    if not raw.isdigit() or not (1 <= int(raw) <= len(waitlist)):
        raise ValueError(f"Số ghế phải từ 1 đến {len(waitlist)}")

    k = int(raw)
    granted = priority_list(waitlist)[:k]
    granted_codes = {p[0] for p in granted}
    waitlist[:] = [p for p in waitlist if p[0] not in granted_codes]
    return granted
