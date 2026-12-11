# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                        | Thông báo trong các bẫy                             |
| ----------- | ----------------------- | --------------------------------------------------- | ------------------------------------------------------- |
| 1           | list                    | In danh sách đơn theo thứ tự hiện tại        | Danh sách hiện tại đang rỗng                       |
| 2           | str                     | Đã thêm đơn thành công vào cuối danh sách | Mã đơn đã tồn tại<br />Số tiền không hợp lệ |
| 3           | str                     | Đã hủy đơn hàng thành công                  | Không tìm thấy đơn để hủy                       |
| 4           |                         | Dọn danh sách thành công                        | Danh sách hiện đang rỗng                            |
| 5           |                         | Kết thúc chương trình                          |                                                         |

## 2. Luồng chương trình

2.1. Luồng chương trình chính

1. Gọi make_orders() để tạo danh sách 9 đơn mẫu.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn:
   - 1: Gọi chức năng xem danh sách.
   - 2: Nhập mã đơn và số tiền, kiểm tra dữ liệu rồi thêm đơn.
   - 3: Nhập mã đơn, tìm và hủy các đơn còn trạng thái "MOI".
   - 4: Hiển thị menu phụ để dọn danh sách.
   - 5: Kết thúc chương trình.
   - Khác: In thông báo lỗi và quay lại menu chính.
5. Sau khi thực hiện xong một chức năng, quay lại menu chính.
   2.2. Luồng chức năng dọn danh sách
   Thao tác 1: Bỏ đơn hủy – drop_cancelled(orders)
6. Tạo biến write_index = 0 để đánh dấu vị trí ghi.
7. Duyệt danh sách bằng read_index từ trái sang phải.
8. Nếu đơn hiện tại có trạng thái "MOI":
   - Nếu write_index khác read_index, gán đơn hiện tại vào orders[write_index].
   - Tăng write_index lên 1.
9. Nếu đơn có trạng thái "HUY", bỏ qua, không ghi lại.
10. Sau khi duyệt hết danh sách, dùng del orders[write_index:] để xóa phần đuôi không còn sử dụng.
11. Tính số đơn đã bỏ bằng số lượng ban đầu trừ số lượng còn lại.
12. In thông báo kết quả.
    Thao tác 2: Gộp đơn trùng liền nhau – merge_duplicates(orders)
13. Nếu danh sách có ít hơn 2 đơn, trả về số đơn đã gộp bằng 0.
14. Đặt write_index = 1 vì luôn giữ lại đơn đầu tiên.
15. Duyệt các đơn từ vị trí 1 bằng read_index.
16. So sánh mã đơn hiện tại với mã đơn ngay trước đó trong danh sách gốc.
17. Nếu mã khác nhau, giữ lại đơn hiện tại bằng cách ghi vào orders[write_index], sau đó tăng write_index.
18. Nếu mã giống nhau, bỏ qua đơn hiện tại vì đó là đơn trùng liền nhau.
19. Sau khi duyệt hết, dùng del orders[write_index:] để xóa phần đuôi.
20. Tính số đơn trùng đã gộp và in thông báo.
    Thao tác 3: Đảo thứ tự – reverse_in_place(orders)
21. Đặt left = 0 và right = len(orders) - 1.
22. Trong khi left < right:
    - Hoán đổi orders[left] và orders[right] bằng biến tạm.
    - Tăng left lên 1.
    - Giảm right đi 1.
23. Kết thúc khi hai chỉ số gặp nhau hoặc vượt qua nhau.
24. In thông báo hoàn thành.

## 3. Chạy tay compact



| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước                                              | Số lần gán |
| -------------- | ------------ | ---------------------------------------------------------------------- | ------------- |
| 0              | 0            | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 0             |
| 1              | 1            | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 0             |
| 2              | 1            | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 1             |
| 3              | 2            | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 2             |
| 4              | 3            | PC1001, PC1003, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1007 | 3             |
| 5              | 3            | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1007, PC1007 | 4             |
| 6              | 4            | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1007, PC1007 | 5             |
| 7              | 5            | PC1001, PC1003, PC1003, PC1005, PC1005, PC1007, PC1006, PC1007, PC1007 | 6             |
| 8              | 5            | PC1001, PC1003, PC1003, PC1005, PC1005, PC1007, PC1006, PC1007, PC1007 | 6             |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách                   | Số phần tử bị dịch                                                                      | Big-O  |
| ----------------------- | -------------------------------------------------------------------------------------------- | ------ |
| remove trong vòng lặp | Có thể phải dịch hàng triệu phần tử khi xóa nhiều đơn                            | O(n^2) |
| Dồn tại chỗ          | Mỗi đơn chỉ được đọc một lần, mỗi đơn còn lại được ghi tối đa một lần | O(n)   |
