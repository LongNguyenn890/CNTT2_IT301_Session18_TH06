# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Không nhập (chọn 1: str) | Các dòng "<stt>. <mã> <tên> \| <hạng> \| <điểm> điểm \| <giờ>" theo đúng thứ tự ưu tiên (không sửa danh sách gốc) | Danh sách chờ rỗng -> "Danh sách chờ đang trống" |
| 2. Thêm hành khách chờ | Mã (str), Tên (str), Hạng thẻ (str), Điểm (str), Giờ check-in HH:MM (str) | "Đã thêm <MÃ>" (lưu vào cuối danh sách chờ với mã và tên hạng đã chuẩn hóa) | Kiểm tra đúng thứ tự: mã sai -> "Lỗi: Mã hành khách phải có dạng VN và 4 chữ số"; trùng mã -> "Lỗi: Hành khách đã trong danh sách chờ: <MÃ>"; tên rỗng -> "Lỗi: Tên hành khách không được để trống"; hạng sai -> "Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường"; điểm sai/ngoài 0..10000000 -> "Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000"; giờ sai -> "Lỗi: Giờ check-in phải có dạng HH:MM" |
| 3. Cấp ghế Thương gia | Số ghế trống k (str) | In danh sách k hành khách được cấp ghế, xóa họ khỏi waitlist (người còn lại giữ thứ tự đăng ký), in "Còn <n> hành khách chờ" | Danh sách rỗng -> "Lỗi: Danh sách chờ đang trống"; k không phải số nguyên hoặc ngoài 1..len(waitlist) -> "Lỗi: Số ghế phải từ 1 đến <n>" |
| 4. Thoát | Chọn 4 (str) | In lời chào tạm biệt và kết thúc vòng lặp | Nhập khác 1-4 -> "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4." |

## 2. Luồng chương trình

```text
1. Khởi tạo danh sách chờ mẫu: waitlist = make_waitlist() (7 hành khách theo thứ tự đăng ký)
2. Lặp vô hạn:
   a. In menu chính (show_menu) và đọc lựa chọn (1-4)
   b. Nếu chọn 4 -> in lời chào tạm biệt và thoát vòng lặp
   c. Trong khối try ... except ValueError as err:
      - Chọn 1: nếu waitlist rỗng in "Danh sách chờ đang trống"; ngược lại gọi show_rows(priority_list(waitlist))
      - Chọn 2: đọc lần lượt mã, tên, hạng thẻ, điểm, giờ -> gọi code = add_passenger(...) -> in "Đã thêm <code>"
      - Chọn 3: nếu waitlist rỗng báo lỗi trống; ngược lại đọc số ghế k -> gọi granted = upgrade(waitlist, k) -> in danh sách được cấp và "Còn <len(waitlist)> hành khách chờ"
      - Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
   d. Nếu phát sinh ValueError -> in "Lỗi: <err>" và quay lại menu (không dừng chương trình)
```

## 3. Khóa tuple, chạy tay

- **Khóa tuple của priority_list**: với mỗi hành khách p = (mã, tên, hạng, điểm, giờ), dùng một lần sorted(waitlist, key=...) với khóa:
  **(TIER_RANK[hạng], -điểm, giờ, mã)**
- **Cách Python so từng phần của tuple**: Python so sánh theo thứ tự từ điển từ trái sang phải:
  1. TIER_RANK[hạng] tăng dần (0 = Bạch kim -> 4 = Thường) nên hạng cao đứng trước.
  2. Nếu cùng hạng, so -điểm tăng dần -> điểm càng cao thì -điểm càng nhỏ nên đứng trước.
  3. Nếu cùng điểm, so giờ "HH:MM" tăng dần -> check-in sớm đứng trước.
  4. Nếu cùng cả giờ, so mã "VNxxxx" tăng dần -> mã nhỏ đứng trước.

- **Chạy tay trên 7 hành khách mẫu**:
  - VN1001 An: (3, -52000, "06:40", "VN1001")
  - VN1002 Bình: (1, -88000, "06:55", "VN1002")
  - VN1003 Chi: (0, -150000, "07:20", "VN1003")
  - VN1004 Dũng: (1, -88000, "06:30", "VN1004")
  - VN1005 Giang: (2, -61000, "06:10", "VN1005")
  - VN1006 Hà: (4, 0, "06:05", "VN1006")
  - VN1007 Khánh: (1, -120000, "07:05", "VN1007")

- **Thứ tự kết quả sau sorted**:
  1. VN1003 Chi (0, -150000) -> Bạch kim
  2. VN1007 Khánh (1, -120000) -> Vàng, điểm cao nhất nhóm Vàng
  3. VN1004 Dũng (1, -88000, 06:30) -> Vàng, cùng 88.000 nhưng check-in sớm hơn Bình
  4. VN1002 Bình (1, -88000, 06:55) -> Vàng
  5. VN1005 Giang (2, -61000) -> Titan
  6. VN1001 An (3, -52000) -> Bạc
  7. VN1006 Hà (4, 0) -> Thường

## 4. Hai cách làm sai và kết quả sai

- **Cách sai 1 — So sánh tên hạng thẻ như chuỗi**:
  Theo thứ tự chữ cái Unicode: "Bạc" < "Bạch kim" < "Thường" < "Titan" < "Vàng". Kết quả xếp tăng sẽ đưa **Bạc (VN1001) đứng trước Bạch kim (VN1003)** và **Thường (VN1006) đứng trước Titan (VN1005) và Vàng (VN1007, VN1004, VN1002)** — sai hoàn toàn thứ tự ưu tiên.
- **Cách sai 2 — Dùng khóa (hạng, điểm, giờ) kèm reverse=True**:
  - Với TIER_RANK (Bạch kim = 0 .. Thường = 4), reverse=True đảo ngược cả hạng thẻ khiến **Thường (VN1006) đứng đầu, Bạch kim (VN1003) xuống cuối**.
  - Ngay cả khi đánh số hạng ngược (Bạch kim = 4 .. Thường = 0) rồi dùng reverse=True, tiêu chí **giờ check-in cũng bị đảo ngược**: giữa VN1004 (Vàng, 88000, 06:30) và VN1002 (Vàng, 88000, 06:55), **VN1002 (06:55) bị xếp trước VN1004 (06:30)** — sai quy định check-in sớm đứng trước.

## 5. Big-O

Gọi n là số hành khách trong waitlist.

- **priority_list(waitlist)**:
  - Thời gian: **O(n log n)** (Timsort của sorted() gọi hàm khóa 1 lần cho mỗi phần tử tốn O(n), rồi xếp trong O(n log n)).
  - Bộ nhớ phụ: **O(n)** để tạo list kết quả mới và mảng khóa tạm.
- **upgrade(waitlist, seats_text)**:
  - Thời gian: **O(n log n)** (gọi priority_list tốn O(n log n), lấy k người đầu và tạo set mã k người được cấp tốn O(k), rồi lọc giữ lại người còn lại trong waitlist bằng 1 lượt duyệt giữ thứ tự đăng ký tốn O(n) -> tổng O(n log n)).
  - Bộ nhớ phụ: **O(n)** cho danh sách ưu tiên, tập mã được cấp và danh sách lọc lại.
- **Vì sao tra TIER_RANK là O(1)**: TIER_RANK là một dict (bảng băm) có kích thước cố định 5 phần tử; khi tra TIER_RANK[tier], Python tính mã băm của chuỗi và truy cập trực tiếp ô tương ứng trong **O(1)** trung bình, không phụ thuộc n.
