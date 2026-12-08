# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá phiên mới (`add_price`) | Giá đóng cửa mới (`str`, ép kiểu sang `int` từ `1.000` đến `10.000.000`) | Xác nhận đã thêm giá (định dạng `money`) và tổng số phiên hiện có (`len(prices)`) | `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` (khi nhập chữ, rỗng, số thực hoặc ngoài khoảng `1.000..10.000.000`) |
| 2. Trung bình `k` phiên gần nhất (`recent_average`) | Số phiên `k` (`str`, ép kiểu sang `int > 0`) | Danh sách `k` giá gần nhất theo thứ tự phiên và giá trung bình làm tròn xuống (`money(average)`) | Thông báo lỗi khi `k <= 0`, nhập không phải số nguyên (`ValueError`), hoặc danh sách phiên đang rỗng (`None`) |
| 3. Tìm giao dịch lãi nhất (`best_trade`) | Không yêu cầu nhập thêm (dùng trực tiếp danh sách `prices`) | Bộ `(phiên mua, phiên bán, lãi)` với lãi cao nhất (định dạng `money`) | Thông báo không có phiên nào giao dịch có lãi nếu `best_trade` trả về `None` (dưới 2 phiên hoặc giá giảm liên tục) |
| 4. Đo hiệu năng (`benchmark`) | Các mốc kích thước `sizes` có sẵn (`50.000`, `100.000`, `200.000`) | Bảng gồm kích thước `n`, thời gian chạy trung bình `best_trade` (`ms`) và dung lượng bộ nhớ `list` (`byte`) | Không có (dữ liệu giả lập tự sinh từ `make_big_prices(n)`) |
| 5. Thoát chương trình | Lựa chọn số `5` ở menu chính (`str` $\rightarrow$ `int`) | `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` | Khi nhập lựa chọn menu ngoài `1..5` hoặc nhập chữ: `Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
1. **Khởi tạo dữ liệu:** Gọi `prices = make_prices()` một lần duy nhất trước vòng lặp để lấy bản sao 10 phiên mẫu của mã FPT, giúp giữ nguyên dữ liệu cập nhật qua các lần chọn chức năng.
2. **Vòng lặp menu (`while True`):** In danh sách 5 chức năng và đọc lựa chọn của người dùng bằng `input()`.
3. **Điều hướng và xử lý ngoại lệ:**
   - Ép kiểu lựa chọn sang `int` và dùng cấu trúc rẽ nhánh (`match` / `if-elif`) gọi hàm nghiệp vụ tương ứng (`add_price`, `recent_average`, `best_trade`, `benchmark`).
   - Toàn bộ thao tác ép kiểu và kiểm tra miền giá trị được bọc trong `try...except ValueError` để in thông báo bắt đầu bằng `"Lỗi: ..."` mà không làm dừng đột ngột chương trình.
4. **Kết thúc:** Khi người dùng chọn `5`, in câu lưu ý miễn trừ trách nhiệm đầu tư và dùng `break` để thoát vòng lặp.
## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | $\frac{n(n - 1)}{2}$ cặp mua – bán | $O(n^2)$ | $\approx 1,25 \times 10^{11}$ phép so sánh (mất khoảng vài chục phút đến hơn 1 giờ trên Python thuần) |
| Một lượt | $2(n - 1)$ phép so sánh (`bonus > max_profit` và `price < min_price`) | $O(n)$ | $999.998$ phép so sánh ($\approx 10^6$ phép, chạy xong chỉ trong khoảng $30 - 60\text{ ms}$) |

Chạy tay trên 10 phiên mẫu (`SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500đ | Phiên 1 (97.500đ) | 0đ (`None`) |
| 2 | 98.200đ | Phiên 1 (97.500đ) | 700đ (mua phiên 1, bán phiên 2) |
| 3 | 96.800đ | Phiên 3 (96.800đ) | 700đ (mua phiên 1, bán phiên 2) |
| 4 | 95.400đ | Phiên 4 (95.400đ) | 700đ (mua phiên 1, bán phiên 2) |
| 5 | 99.100đ | Phiên 4 (95.400đ) | 3.700đ (mua phiên 4, bán phiên 5) |
| 6 | 101.300đ | Phiên 4 (95.400đ) | 5.900đ (mua phiên 4, bán phiên 6) |
| 7 | 100.200đ | Phiên 4 (95.400đ) | 5.900đ (mua phiên 4, bán phiên 6) |
| 8 | 102.800đ | Phiên 4 (95.400đ) | 7.400đ (mua phiên 4, bán phiên 8) |
| 9 | 101.900đ | Phiên 4 (95.400đ) | 7.400đ (mua phiên 4, bán phiên 8) |
| 10 | 103.500đ | Phiên 4 (95.400đ) | 8.100đ (mua phiên 4, bán phiên 10) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.11, win 10

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 24.568| 444376|
| 100.000 | 43.204| 800984|
| 200.000 | 91.601| 1624056|
