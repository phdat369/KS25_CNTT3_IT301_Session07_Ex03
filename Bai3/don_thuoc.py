"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    code = code.strip().upper()
    if len(code) != 6 or not code.startswith("PC") or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    orders.append([code, "MOI", amount])

def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    code = code.strip().upper()
    cancelled_count = 0
    for order in orders:
        if order[0].upper() == code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")
    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    write_index = 0
    moi_count = 0
    assignments = 0
    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            moi_count += 1
            if write_index != read_index:
                temp = orders[write_index]
                orders[write_index] = orders[read_index]
                orders[read_index] = temp
                assignments += 2
            write_index += 1
    return moi_count, assignments



def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    old_size = len(orders)
    moi_count, _ = compact(orders)
    del orders[moi_count:]
    return old_size - moi_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if len(orders) <= 1:
        return 0
    write_index = 1
    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[read_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1
    removed_count = len(orders) - write_index
    del orders[write_index:]
    return removed_count

def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left = 0
    right = len(orders) - 1
    while left < right:
        temp = orders[left]
        orders[left] = orders[right]
        orders[right] = temp
        left += 1
        right -= 1
