"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def new_trade(prices):
    try:
        amount = input("Nhap vao gia phien moi: ").strip()
        total = add_price(prices,amount)
        print(f"Đã thêm phiên {total}.")
    except ValueError as a:
        print(f"Lỗi: {a}")

def show_near(prices):
    try:
        k = int(input("Nhap vao so phien: "))
        data = recent_average(prices,k)
        if k<=0:
            print("Lỗi: Số phiên phải là số nguyên dương.")
        if len(data[0]) == 0 and data[1] is None:
            print("Không có dữ liệu để tính trung bình.")
        else:
            print(f"Số phiên: {len(data[0])}")
            print(", ".join(money(i) for i in data[0]))
            print(f"Trung bình {len(data[0])} phiên: {money(data[1])}")
        
    except ValueError:
        print("Lỗi: Số phiên phải là số nguyên dương.")

def best_time(prices):
    result = best_trade(prices)
    if result is None:
        print("Không có lãi")
    else:
        buy,sell,bonus = result
        print(f"Mua phiên {buy}, bán phiên {sell}: lãi {money(bonus)} mỗi cổ phiếu.")
def calc():
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    n =benchmark(SIZES)
    for i in n:
        print(f"{i[0]} | {i[1]} | {i[2]}")
def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        try:
            decision = int(input("Nhap lua chon: "))
            match decision:
                case 1:
                    new_trade(prices)
                case 2:
                    show_near(prices)
                case 3:
                    best_time(prices)
                case 4:
                    calc()
                case 5:
                    print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                    break
                case _:
                    print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
