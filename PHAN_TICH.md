# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | Lựa chọn chức năng `1` (chuỗi); lựa chọn thuật toán `1`, `2` hoặc `3` (chuỗi) | Các dòng sản phẩm dạng `DMX101 \| Quạt đứng \| 690 nghìn`, sau đó `Số phép so sánh: <k>` | Chọn ngoài `1`–`3`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`; cùng giá thì mã nhỏ hơn đứng trước; danh sách gốc `products` không bị thay đổi |
| 2. Thêm sản phẩm | Mã sản phẩm, tên sản phẩm, giá (nghìn đồng) — đều là chuỗi | `Đã thêm DMX115` | `Lỗi: Mã phải có dạng DMX và 3 chữ số`; `Lỗi: Mã đã có: DMX101`; `Lỗi: Tên sản phẩm không được để trống`; `Lỗi: Giá phải là số nguyên từ 10 đến 100000`; khi lỗi, danh sách không đổi |
| 3. Đo thời gian | Không nhập; chương trình dùng `n = 500, 1000, 2000` | Dòng tiêu đề `n \| selection (ms) \| bubble (ms) \| insertion (ms)` và 3 dòng số đo tương ứng | Dữ liệu tạo bằng `random.Random(5)` trước khi bấm giờ; mỗi thuật toán xếp trên bản sao nên cùng đầu vào |
| 4. Thoát | Lựa chọn `4` | `Tạm biệt!` và kết thúc chương trình | — |
| Menu chính | Lựa chọn khác `1`–`4` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

### Chi tiết kiểm tra dữ liệu khi thêm sản phẩm

- Mã được `strip()` và chuyển thành chữ hoa: ví dụ `" dmx115 "` → `"DMX115"`.
- Mã hợp lệ phải có đúng 6 ký tự, bắt đầu bằng `DMX` và 3 ký tự còn lại đều là chữ số.
- Nếu mã đã tồn tại (so không phân biệt hoa thường), báo `Mã đã có: <mã đã chuẩn hóa>`.
- Tên được `strip()`; nếu rỗng thì báo `Tên sản phẩm không được để trống`.
- Giá phải chuyển được sang số nguyên bằng `int()` và nằm trong khoảng `10 ≤ giá ≤ 100000`; các trường hợp `"9"`, `"100001"`, `"1.5"`, `"-5"`, `"x"` đều báo `Giá phải là số nguyên từ 10 đến 100000`.
- Chỉ sau khi tất cả kiểm tra hợp lệ mới thêm `[mã, tên, giá]` vào `products`.

### Thứ tự sắp xếp

Sản phẩm được xếp theo giá tăng dần; nếu hai sản phẩm cùng giá thì mã nhỏ hơn đứng trước. Ví dụ `DMX101` (690) đứng trước `DMX102` (690).

## 2. Luồng chương trình (cả menu phụ)

### `main.py`

1. Gọi `make_products()` để tạo danh sách 5 sản phẩm mẫu.
2. Lặp vô hạn:
   - In menu chính bằng `show_menu()`.
   - Nhập `choice = input("Chọn chức năng (1-4): ")`.
   - Rẽ nhánh `match(choice)`:
     - `"1"`: in menu phụ 3 thuật toán, nhập lựa chọn thuật toán:
       - `"1"` → `selection`, `"2"` → `bubble`, `"3"` → `insertion`.
       - Lựa chọn khác → in thông báo lỗi menu phụ và quay lại menu chính.
       - Gọi `sort_products(products, algorithm)`, in từng dòng sản phẩm dạng `mã | tên | giá nghìn`, rồi in `Số phép so sánh: <k>`.
     - `"2"`: nhập mã, tên, giá; gọi `add_product(...)`:
       - Nếu `ValueError` → in `Lỗi: <thông báo>` và quay lại menu chính.
       - Thành công → in `Đã thêm <mã>`.
     - `"3"`: gọi `bench([500, 1000, 2000])`, in tiêu đề bảng và từng dòng kết quả.
     - `"4"`: in `Tạm biệt!` và thoát vòng lặp.
     - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

### `sort_products(products, algorithm)`

1. Kiểm tra `algorithm` thuộc `selection`, `bubble`, `insertion`; nếu không, báo `ValueError("Thuật toán phải là selection, bubble hoặc insertion")`.
2. Tạo bản sao danh sách `arr = products[:]` để không sửa danh sách gốc; khởi tạo `count = 0`.
3. Thực hiện thuật toán tương ứng, mỗi lần so sánh hai sản phẩm tăng `count` thêm 1 (kể cả lần so làm vòng lặp dừng).
4. Trả về `(arr, count)`.

- **Selection sort**: với mỗi `i`, tìm vị trí sản phẩm nhỏ nhất trong đoạn `i..n-1` rồi đổi chỗ với `arr[i]`. Số phép so sánh luôn là `n(n-1)/2`.
- **Bubble sort**: các lượt so sánh cặp kề nhau, đổi chỗ nếu đứng sai thứ tự; dùng cờ `swapped` để dừng sớm khi một lượt không có đổi chỗ.
- **Insertion sort**: duyệt `i` từ 1 đến `n-1`, chèn `key = arr[i]` vào đúng vị trí trong đoạn đã xếp bên trái; vòng `while` dừng khi gặp vị trí không còn lớn hơn `key` (lần so sánh này vẫn được đếm).

### `bench(sizes)`

1. Với mỗi `n` trong `sizes`:
   - Tạo `rng = random.Random(5)`.
   - Tạo danh sách `n` sản phẩm ngẫu nhiên (mã, tên, giá trong `10..100000`) trước khi đo.
   - Đo lần lượt `sort_products(products, "selection")`, `"bubble"`, `"insertion"` bằng `timeit.timeit(..., number=1)`, nhân 1000 để ra mili giây.
   - Thêm dòng `(n, ms_selection, ms_bubble, ms_insertion)` vào kết quả.
2. Trả về danh sách các dòng kết quả.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu ban đầu:

| Vị trí | Mã | Tên | Giá (nghìn đồng) |
|---|---|---|---|
| 0 | DMX104 | Nồi cơm điện | 1290 |
| 1 | DMX101 | Quạt đứng | 690 |
| 2 | DMX107 | Máy xay sinh tố | 890 |
| 3 | DMX102 | Bàn ủi hơi nước | 690 |
| 4 | DMX110 | Lò vi sóng | 2190 |

Thứ tự đúng: `DMX101 (690)`, `DMX102 (690)`, `DMX107 (890)`, `DMX104 (1290)`, `DMX110 (2190)`.

### Selection sort — 10 phép so sánh

- `i = 0`: so `min` với `j = 1, 2, 3, 4` → 4 phép; min là `DMX101`; đổi chỗ vị trí 0 và 1.
  - Dãy: `101, 104, 107, 102, 110`.
- `i = 1`: so `j = 2, 3, 4` → 3 phép; min là `DMX102`; đổi chỗ vị trí 1 và 3.
  - Dãy: `101, 102, 107, 104, 110`.
- `i = 2`: so `j = 3, 4` → 2 phép; min là `DMX107`; không đổi chỗ.
- `i = 3`: so `j = 4` → 1 phép; min là `DMX104`; không đổi chỗ.
- Tổng: `4 + 3 + 2 + 1 = 10` phép so sánh.

### Bubble sort — 9 phép so sánh

- Lượt `i = 0`: so các cặp `(0,1), (1,2), (2,3), (3,4)` → 4 phép.
  - `1290` đổi chỗ với `690`; `1290` đổi chỗ với `890`; `1290` đổi chỗ với `690`; `1290` không đổi với `2190`.
  - Dãy: `101, 107, 102, 104, 110`. Có đổi chỗ.
- Lượt `i = 1`: so các cặp `(0,1), (1,2), (2,3)` → 3 phép.
  - `107 (890)` đổi chỗ với `102 (690)`.
  - Dãy: `101, 102, 107, 104, 110`. Có đổi chỗ.
- Lượt `i = 2`: so các cặp `(0,1), (1,2)` → 2 phép.
  - `101` và `102` cùng giá `690`, mã `101 < 102` nên không đổi chỗ.
  - Không có đổi chỗ → dừng sớm.
- Tổng: `4 + 3 + 2 = 9` phép so sánh.

### Insertion sort — 7 phép so sánh

- `i = 1`, `key = DMX101 (690)`: so với `1290` → nhỏ hơn, dời `1290` sang phải → **1 phép**.
  - Dãy: `101, 104, 107, 102, 110`.
- `i = 2`, `key = DMX107 (890)`: so với `1290` → nhỏ hơn; so với `690` → không nhỏ hơn, dừng → **2 phép**.
  - Dãy: `101, 107, 104, 102, 110`.
- `i = 3`, `key = DMX102 (690)`: so với `1290` → nhỏ hơn; so với `890` → nhỏ hơn; so với `DMX101 (690)` cùng giá nhưng mã `102 > 101` → không nhỏ hơn, dừng → **3 phép**.
  - Dãy: `101, 102, 107, 104, 110`.
- `i = 4`, `key = DMX110 (2190)`: so với `1290` → không nhỏ hơn, dừng → **1 phép**.
- Tổng: `1 + 2 + 3 + 1 = 7` phép so sánh.

Kết quả: cả ba thuật toán đều cho danh sách đã xếp đúng; số phép so sánh lần lượt là **10 / 9 / 7**.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 6.1 | 7.5 | 2.6 |
| 1000 | 26.0 | 32.6 | 10.5 |
| 2000 | 101.6 | 128.6 | 43.4 |

Phiên bản Python, máy đo: **Python 3.15.2 (64-bit, MSC v.1951)**, **Windows 11 (10.0.26300)**.

Tỉ lệ thời gian khi `n` gấp đôi:

| Chuyển | selection | bubble | insertion |
|---|---|---|---|
| 500 → 1000 | 4.30 lần | 4.37 lần | 4.08 lần |
| 1000 → 2000 | 3.90 lần | 3.95 lần | 4.13 lần |

Khi `n` tăng gấp đôi, thời gian mỗi thuật toán tăng khoảng **4 lần** (xấp xỉ `2²`), phù hợp với độ phức tạp `O(n²)` của cả ba thuật toán.

## 5. Nhận xét

- **Vì sao số phép so sánh là thước đo tốt hơn thời gian:** số phép so sánh chỉ phụ thuộc vào thuật toán, kích thước `n` và thứ tự dữ liệu đầu vào, không phụ thuộc vào máy, hệ điều hành hay phiên bản Python nên có thể so sánh công bằng giữa các máy và giữa các lần chạy.
- Thời gian chạy phụ thuộc vào tốc độ CPU, bộ nhớ đệm, phiên bản Python, độ nhiễu của hệ điều hành và dữ liệu ngẫu nhiên; cùng một thuật toán chạy lại có thể ra số khác nhau. Tuy nhiên số đo thời gian vẫn cho thấy xu hướng tăng khoảng 4 lần khi `n` gấp đôi, củng cố kết luận về `O(n²)`.
- Trên dữ liệu ngẫu nhiên, **insertion sort** nhanh nhất vì số phép so sánh trung bình khoảng `n²/4`, ít hơn **selection sort** (luôn `n(n-1)/2`) và **bubble sort** (khoảng `n²/2` khi dữ liệu chưa xếp). Bubble sort có lợi thế dừng sớm khi dữ liệu đã gần xếp (dữ liệu đã xếp chỉ cần `n - 1` phép so sánh).
- Về bộ nhớ, cả ba thuật toán đều làm việc trên bản sao danh sách (`arr = products[:]`), không sửa dữ liệu gốc; không dùng `sort()` hay `sorted()`.
