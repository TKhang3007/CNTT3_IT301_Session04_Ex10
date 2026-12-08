"""Định dạng số tiền hiển thị trên biên lai chuyển tiền ví MoMo."""


def format_money(amount):
    """Chuỗi số tiền nguyên amount có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"; số âm có dấu "-" ở đầu."""
    # Xử lý số âm trước khi thực hiện đệ quy
    if amount < 0:
        return "-" + format_money(-amount)
    # Trường hợp cơ sở: số tiền nhỏ hơn 1000
    if amount < 1000:
        return str(amount)
    # Tách phần đầu và ba chữ số cuối
    first_part = amount // 1000
    last_part = amount % 1000
    # Chuyển ba chữ số cuối thành chuỗi
    last_text = str(last_part)
    # Bổ sung số 0 để nhóm cuối luôn đủ ba chữ số
    if last_part < 10:
        last_text = "00" + last_text
    elif last_part < 100:
        last_text = "0" + last_text
    # Gọi đệ quy với phần đầu rồi ghép nhóm cuối
    return format_money(first_part) + "." + last_text


def receipt_line(name, amount):
    """Dòng biên lai: tên người nhận đã bỏ khoảng trắng thừa và số tiền kèm "đ"; tên trống ghi "Không rõ người nhận"."""
    # Xóa khoảng trắng thừa ở đầu, cuối và giữa tên
    name = " ".join(name.split())
    # Nếu tên trống thì thay bằng tên mặc định
    if name == "":
        name = "Không rõ người nhận"
    # Định dạng số tiền
    money = format_money(amount)
    # Trả về dòng biên lai
    return "Chuyển tiền cho " + name + ": " + money + "đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))
