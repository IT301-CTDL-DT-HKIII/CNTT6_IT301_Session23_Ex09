# Phân tích và thiết kế: bảng test cho hàm lọc hàng sắp hết

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| groups_of | Một dòng ((stock, threshold), expected) | List tên nhóm theo thứ tự GROUPS | Một dòng có thể thuộc nhiều nhóm hoặc không nhóm nào |
| missing_groups | List dòng test | List nhóm chưa xuất hiện | Bảng rỗng thiếu cả năm nhóm |
| first_kill | List dòng test, hàm cần thử | Số dòng đầu tiên cho kết quả sai | Hàm báo lỗi cũng tính là bị bắt; không sai thì trả None; dùng bản sao stock |
| table_report | List dòng test, hàm đúng, list hàm lỗi | List dòng báo cáo bản đúng, nhóm thiếu và từng bản lỗi | Bảng có expected sai thì báo dòng sai đầu tiên; bản lỗi không bị bắt thì ghi LỌT |

## 2. Bốn bản lỗi

| Bản lỗi | Dòng lệnh sai | Nhóm biên | Dữ liệu nhỏ nhất làm lộ lỗi | Kết quả sai và đúng |
|---|---|---|---|---|
| 1 | quantity <= threshold | Một phần tử, đúng bằng ngưỡng | [("A", 5)], ngưỡng 5 | Sai ["A"], đúng [] |
| 2 | Trả list theo thứ tự đầu vào, thiếu xếp mã | Đảo ngược | [("B", 1), ("A", 2)], ngưỡng 3 | Sai ["B", "A"], đúng ["A", "B"] |
| 3 | min(quantity for code, quantity in stock) | Rỗng | [], ngưỡng 5 | Sai ValueError, đúng [] |
| 4 | 0 < quantity < threshold | Một phần tử, tồn 0 | [("A", 0)], ngưỡng 1 | Sai [], đúng ["A"] |

## 3. Thiết kế bảng CASES

| Dòng | stock, threshold | Kết quả mong đợi (tính tay) | Nhóm biên | Bắt bản lỗi |
|---:|---|---|---|---|
| 1 | [], 5 | [] | Rỗng | 3 |
| 2 | [("A", 1)], 5 | ["A"] | Một phần tử | Không |
| 3 | [("A", 5)], 5 | [] | Một phần tử, không tồn tại | 1 |
| 4 | [("B", 0), ("A", 1)], 5 | ["A", "B"] | Đảo ngược | 2, 4 |
| 5 | [("A", 6), ("B", 6)], 5 | [] | Có trùng, đã xếp, không tồn tại | Không |

Bảng có đủ năm nhóm. Dòng 3 kiểm tra đúng bằng ngưỡng, dòng 4 kiểm tra thứ tự mã và hàng tồn 0. Chạy báo cáo cho thấy bản lỗi 1 bị bắt ở dòng 3, bản 2 ở dòng 4, bản 3 ở dòng 1 và bản 4 ở dòng 4.

## 4. Giải thuật first_kill và lưu đồ

B1. Bắt đầu ở dòng 1.

B2. Nếu hết bảng thì trả None và kết thúc.

B3. Lấy stock, threshold và expected của dòng hiện tại. Tạo bản sao stock.

B4. Gọi hàm cần thử với bản sao. Nếu hàm báo lỗi thì trả số dòng hiện tại và kết thúc.

B5. Nếu kết quả khác expected thì trả số dòng hiện tại và kết thúc.

B6. Nếu giống expected, chuyển sang dòng tiếp theo rồi quay về B2.
