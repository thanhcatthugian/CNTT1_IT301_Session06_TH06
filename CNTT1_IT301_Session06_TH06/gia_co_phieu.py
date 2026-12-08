"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    try:
        amount = int(text)
        if not(1000 <= amount <= 10000000):
            raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
        prices.append(amount)
        return len(prices)
    except:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if len(prices)==0 or k<= 0:
        return ([],None)
    else:
        lst = prices[-k:]
        average = sum(lst)//len(lst)
        return (lst,average)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices)<2:
        return None
    min_price = prices[0]
    min_day = 1
    max_profit = 0
    pair = None
    for i in range(1,len(prices)):
        day = i+1
        price =prices[i]
        bonus = price-min_price
        if bonus>max_profit and bonus>0:
            max_profit = bonus
            pair = (min_day,day,max_profit)
        if price<min_price:
            min_day = day
            min_price = price
    if pair is None:
        return None
    else:
        return pair
        
        



def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    rows = []
    for i in sizes:
        fat = make_big_prices(i)
        secs = timeit.timeit(
            lambda: best_trade(fat),
            number=number
        )
        milisecs = round(secs*1000/number,3)
        size = sys.getsizeof(fat)
        rows.append((i,milisecs,size))
    return rows
