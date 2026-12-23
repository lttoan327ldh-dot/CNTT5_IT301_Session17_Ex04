"""Thứ tự lên máy bay Vietjet Air: ưu tiên nhóm, hàng ghế cuối trước."""
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]

def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]

def parse_seat(text):
    """Kiểm tra ghế; trả về (hàng, chữ ghế) đã chuẩn hóa."""
    value = str(text).strip().upper()
    match = re.fullmatch(r"([0-9]{1,2})([A-F])", value)
    if not match:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(match.group(1))
    if not 1 <= row <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, match.group(2)

def group_rank(name):
    """Trả hạng nhóm 0, 1, 2; không phân biệt hoa thường."""
    value = str(name).strip().casefold()
    for index, group in enumerate(GROUPS):
        if value == group.casefold():
            return index
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")

def check_in(passengers, ticket, group, seat):
    """Kiểm tra và thêm hành khách, chuẩn hóa dữ liệu."""
    code = str(ticket).strip().upper()
    if not re.fullmatch(r"VJ[0-9]{4}", code):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0].upper() == code:
            raise ValueError(f"Hành khách đã check-in: {code}")
    rank = group_rank(group)
    normalized_group = GROUPS[rank]
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"
    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")
    passengers.append([code, normalized_group, normalized_seat])
    return code

def boarding_order(passengers):
    """Trả bản sao đã xếp bằng Insertion Sort, không sửa danh sách gốc."""
    result = [person[:] for person in passengers]

    def key(person):
        row, letter = parse_seat(person[2])
        return (group_rank(person[1]), -row, letter)

    # Chèn từng khách vào đúng vị trí trong phần bên trái đã có thứ tự.
    for index in range(1, len(result)):
        current = result[index]
        current_key = key(current)
        position = index - 1
        while position >= 0 and key(result[position]) > current_key:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result

def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự ưu tiên và xóa khỏi danh sách chờ."""
    try:
        count = int(str(k_text).strip())
    except (TypeError, ValueError):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    if str(count) != str(k_text).strip() or not 1 <= count <= len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    ordered = boarding_order(passengers)
    invited = [person[0] for person in ordered[:count]]
    invited_set = set(invited)
    passengers[:] = [person for person in passengers if person[0] not in invited_set]
    return invited
