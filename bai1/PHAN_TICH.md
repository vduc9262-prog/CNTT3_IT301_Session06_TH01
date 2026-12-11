# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem quầy | không | từng dòng i. mã \| tên \| n hộp; Đang lưu size/capacity ô, đã chép copies lần | (không có bẫy) |
| 2. Nhập thuốc | mã (str), tên (str), số hộp (str) | Đã thêm mới MÃ: còn n hộp. hoặc Đã cộng thêm MÃ: còn n hộp. | Mã thuốc phải có dạng LC và 3 chữ số; Số hộp phải là số nguyên dương; Tên thuốc không được để trống |
| 3. Tra cứu | mã (str) | Vị trí i: tên, còn n hộp (so sánh k mã). | Không có thuốc này (so sánh k mã). |
| 4. Bán thuốc | mã (str), số hộp (str) | Đã bán MÃ: còn n hộp. | Không có thuốc MÃ; Số hộp phải là số nguyên dương; Không đủ hàng: còn n hộp |
| 5. Thoát | không | Đã đóng quầy. Chúc sức khỏe! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo shelf = make_shelf() (3 thuốc mẫu, copies=checks=0)
2. Lặp:
   - In menu 1-5
   - Đọc choice
   - Nếu 1: show_shelf
   - Nếu 2: đọc mã, tên, số hộp → receive → in kết quả hoặc Lỗi
   - Nếu 3: đọc mã → find → in vị trí hoặc không có
   - Nếu 4: đọc mã, số hộp → sell → in kết quả hoặc Lỗi
   - Nếu 5: in lời chào và thoát
   - Khác: in lựa chọn không hợp lệ
3. Kết thúc khi chọn 5

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 1+2=3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 3+4=7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 7+8=15 |

Tổng số lần chép khi thêm n thuốc: khoảng n (chính xác là n-1 khi n là lũy thừa của 2, hoặc nhỏ hơn).
Vì capacity gấp đôi, mỗi phần tử chỉ bị chép khoảng log2(n) lần → tổng copies = O(n). Trung bình mỗi lần append chỉ tốn O(1) thời gian.

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| find mã ở đầu | O(1) so sánh | so sánh 1 lần rồi trả về |
| find mã ở cuối | O(n) | so sánh hết n phần tử |
| find mã không có | O(n) | so sánh hết n phần tử, trả None |
| append (không đổi vùng) | O(1) | chỉ gán 1 ô và tăng size |
| append (đổi vùng) | O(n) | chép toàn bộ n phần tử sang vùng mới |
| append trung bình | O(1) amortized | tổng copies qua n lần append là O(n) |
| items | O(n) | tạo list mới từ size phần tử |
