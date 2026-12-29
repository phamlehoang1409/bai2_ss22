1. Input và Output của từng chức năng

Chức năng 1 Xem danh mục:
- Input: list catalog đã xếp theo giá rồi mã.
- Output: in từng sản phẩm đánh số từ 1 và kết thúc bằng dòng Có <n> sản phẩm.

Chức năng 2 Lọc theo giá:
- Chọn 1 trong khoảng [từ, đến]: nhận hai giá hợp lệ; nếu từ lớn hơn đến thì báo Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>; ngược lại dùng bisect_left lấy lát cắt gồm cả hai đầu.
- Bẫy 1 đúng bằng hai đầu: khoảng 3.990.000 đến 8.990.000 lấy đủ 5 sản phẩm NK1002, NK1005, NK1001, NK1004, NK1008.
- Bẫy 2 khoảng ngược, khoảng rỗng: khoảng ngược báo lỗi; khoảng không có sản phẩm in Có 0 sản phẩm.
- Chọn 2 dưới mức giá: lấy các sản phẩm giá nhỏ hơn hẳn mức nhập.
- Chọn 3 từ mức giá trở lên: lấy các sản phẩm giá lớn hơn hoặc bằng mức nhập.
- Chọn 4: quay lại menu chính; lựa chọn khác báo Lỗi: Lựa chọn lọc phải từ 1 đến 4.

Chức năng 3 Gợi ý theo ngân sách:
- Input: catalog và ngân sách hợp lệ.
- Output thường: in Vừa túi tiền nhất là sản phẩm đắt nhất không quá ngân sách, và Rẻ nhất vượt ngân sách là sản phẩm rẻ nhất lớn hơn ngân sách.
- Bẫy 3 ở hai đầu hoặc rỗng: ngân sách nhỏ hơn mọi giá thì vừa túi tiền là không có; lớn hơn mọi giá thì vượt ngân sách là không có; danh mục rỗng thì cả hai đều không có.

Chức năng 4 Thêm sản phẩm:
- Input: giá, mã NK và 4 chữ số, tên 1 đến 40 ký tự.
- Bẫy 4 nhóm cùng giá và dữ liệu sai: NK1009 giá 3.990.000 chèn vào vị trí 4 đứng sau NK1002 và NK1005; giá, mã hoặc tên sai hoặc mã trùng thì báo lỗi đúng câu chữ và không thêm gì.

Chức năng 5 Thoát:
- Dừng chương trình.

Bẫy 5 danh mục lớn:
- 4.000 truy vấn trên 100.000 sản phẩm mất khoảng 0.047 giây; các hàm lọc và gợi ý chỉ dùng bisect_left và lát cắt, không dùng for hay while.

2. Luồng chương trình

- Khởi tạo catalog bằng make_catalog.
- Lặp vô hạn: in menu chính, đọc lựa chọn.
- Chọn 1: in toàn bộ catalog.
- Chọn 2: in menu phụ lọc, kiểm tra giá và gọi filter_range, filter_below hoặc filter_from.
- Chọn 3: kiểm tra ngân sách, gọi suggest_budget và in hai dòng gợi ý.
- Chọn 4: đọc giá, mã, tên, gọi add_product và in kết quả hoặc lỗi.
- Chọn 5: thoát; chọn sai: báo lỗi và quay lại menu.

3. Mốc tìm cho bisect_left và bảng vị trí

- Vì mỗi phần tử trong catalog có 3 trường giá, mã, tên, còn mốc tìm chỉ có 1 trường là giá, nên trong Python bộ 1 phần tử ngắn hơn sẽ luôn đứng trước bộ 3 phần tử có cùng giá.
- Mốc của từng truy vấn:
  - filter_range: đầu là mốc low_price, cuối là mốc high_price + 1.
  - filter_below: cuối là mốc limit_price.
  - filter_from: đầu là mốc min_price.
  - suggest_budget: tìm idx tại mốc budget + 1; vừa túi tiền là idx - 1 nếu idx > 0; vượt ngân sách là idx nếu idx < n.

Bảng vị trí bisect_left trên 8 sản phẩm mẫu:
- Mốc 3.990.000: vị trí 1
- Mốc 4.000.000: vị trí 3
- Mốc 8.990.000: vị trí 4
- Mốc 9.000.000: vị trí 6

4. Vì sao giá đến dùng mốc giá đến + 1 và lỗi khi dùng bisect_right

- Dùng mốc high_price + 1 buộc bisect_left bỏ qua toàn bộ sản phẩm có giá bằng high_price, nhờ đó lát cắt lấy đủ cả hai đầu.
- Nếu gọi bisect_right trên bộ 1 phần tử chỉ gồm 8.990.000, vì bộ 1 phần tử vẫn nhỏ hơn hẳn bộ 3 phần tử cùng giá 8.990.000 nên bisect_right vẫn trả về vị trí 4, làm mất cả hai sản phẩm NK1004 và NK1008 có giá 8.990.000.

5. Big-O của truy vấn và của thêm sản phẩm

- Các hàm lọc: bisect_left tốn O của log n; cắt lát trả về k sản phẩm tốn O của k nên tổng là O của log n + k.
- Gợi ý ngân sách: bisect_left tốn O của log n, lấy 2 phần tử kề nhau tốn O của 1 nên tổng là O của log n.
- Thêm sản phẩm: kiểm tra trùng mã tốn O của n, tìm vị trí chèn bằng bisect_left tốn O của log n, chèn vào list phải dịch phần tử phía sau tốn O của n nên tổng là O của n.
