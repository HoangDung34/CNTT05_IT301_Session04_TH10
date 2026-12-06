# Phân tích và thiết kế: tách chuỗi tìm kiếm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tách chuỗi | `s` (str) | `Có <k> cách tách. Gợi ý: <từ1> <từ2> ...` | `Không tách được: có đoạn chưa có trong từ điển.` (k=0 hoặc s chứa ký tự lạ ngoài a-z) |
| 2. Thêm từ khóa | `word` (str) | Thêm thành công vào từ điển | Từ khóa sai độ dài (2-20 ký tự), chứa ký tự ngoài a-z hoặc đã tồn tại trong từ điển |
| 3. Xem từ điển | Không | In danh sách các từ khóa sắp xếp theo thứ tự bảng chữ cái | Không có bẫy |
| 4. Đo bản cũ & mới | Không | In bảng so sánh thời gian chạy bản cũ và bản mới với `sacduphong` lặp 6, 8, 10 lần | Không có bẫy |
| 5. Thoát | Không | Thoát chương trình | Không có bẫy |
| Menu chính | `choice` (str) | Chuyển đến chức năng tương ứng (1-5) | Thông báo chọn sai nếu nhập ngoài 1-5 |

## 2. Phân tích count_slow

Cây lời gọi `count_slow("sacduphong", ...)` (từ gốc `sacduphong` rẽ thành 3 nhánh tương ứng các từ đầu khớp: `"sac"`, `"sacdu"`, `"sacduphong"`):

sacduphong
|-- "sac" -> duphong
│   |-- "duphong" -> "" (1 cách)
|-- "sacdu" -> phong (không khớp)
|__ "sacduphong" -> "" (1 cách)

| Số lần lặp k | Số lời gọi bản cũ |
|---|---|
| 1 | 3|
| 2 | 7|
| k | 2^(k+1) -1 |

## 3. Thiết kế count_fast, best_split và số đo

- Thiết kế: Đệ quy ghi nhớ (`@lru_cache`) hoặc Quy hoạch động theo chỉ số `i` (từ `0` đến `n`). Mỗi vị trí `i` chỉ tính đúng **1 lần**.
- Độ phức tạp: O(n . m) (n: độ dài chuỗi, m: số từ khóa).

Phiên bản Python: 3.14

| Số lần lặp | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 6 | 1.00 | 0.03 |
| 8 | 8.70 | 0.04 |
| 10 | 78.20 | 0.06 |

