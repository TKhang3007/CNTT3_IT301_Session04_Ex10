# Phân tích và thiết kế: định dạng số tiền trên biên lai

## 1. Input / Output
| Hàm           | Đầu vào (kiểu dữ liệu) |          Trả về khi hợp lệ                                |              Trả về trong các bẫy                                     |
 format_money          amount (int)        Chuỗi số tiền có dấu chấm mỗi 3 chữ số                       Số dưới 1.000 giữ nguyên; số âm có dấu -; 
                                                                                                        nhóm thiếu chữ số được thêm số 0 ở đầu; số lớn vẫn được chia nhóm đúng
 receipt_line           name (str)          Chuỗi biên lai có tên người nhận và số tiền	                Tên thừa khoảng trắng được loại bỏ; nếu tên trống thì thay bằng "Không rõ người nhận"

## 2. Ba câu hỏi kiểm tra cho format_money
Câu 1: Trường hợp cơ sở là gì?
Trường hợp cơ sở là khi amount < 1000
Lúc này số tiền chỉ còn một nhóm nên trả về trực tiếp bằng str(amount)
Điều kiện này giúp hàm dừng lại và không gọi đệ quy mãi

Câu 2: Phần ghép từ kết quả nhỏ hơn như thế nào?
Chương trình chia số tiền thành hai phần
Phần đầu được lấy bằng amount // 1000, ba chữ số cuối được lấy bằng amount % 1000
Sau đó chương trình gọi đệ quy để định dạng phần đầu rồi nối dấu chấm và ba chữ số cuối

Câu 3: Mỗi lần gọi tiến về trường hợp cơ sở như thế nào?
Mỗi lần gọi, số tiền được chia nguyên cho 1.000
Vì vậy số tiền ngày càng nhỏ và cuối cùng sẽ nhỏ hơn 1.000
Khi đó chương trình gặp trường hợp cơ sở và dừng lại

## 3. Chạy tay format_money(1005000)
| Lời gọi   |    amount    |       Phần đầu          | Ba chữ số cuối        |           Trả về                              |
1	            1005000	         1005	                000	                    Chờ kết quả từ lời gọi 2, sau đó ghép .000
2	            1005	          1	                    005	                    Chờ kết quả từ lời gọi 3, sau đó ghép .005
3	            1	         Không cần chia	            Không cần chia	        "1"

Bước làm cách viết nhanh ra 1.5.0:
Nguyên nhân là do lập trình viên chỉ chuyển phần dư sang chuỗi mà không thêm số 0 ở đầu cho đủ ba chữ số

Ví dụ:
- Số 5 đáng lẽ phải thành "005" nhưng lại chỉ thành "5"
- Số 0 đáng lẽ phải thành "000" nhưng lại chỉ thành "0"

Khi ghép các nhóm lại, kết quả bị sai thành "1.5.0". Vì vậy cần kiểm tra nhóm cuối và bổ sung số 0 để nhóm luôn đủ ba chữ số
## 4. Xử lý số âm ở đâu
Em chọn xử lý số âm trước khi thực hiện đệ quy
Khi amount < 0, chương trình thêm dấu - ở đầu và gọi lại hàm với giá trị dương của số tiền

Ví dụ:
format_money(-1500000)

Chương trình sẽ xử lý thành:
"-" + format_money(1500000)

Kết quả là:
-1.500.000

Em chọn cách này vì phần đệ quy chỉ cần xử lý số dương, giúp việc chia nhóm ba chữ số đơn giản hơn và tránh đặt dấu âm sai vị trí
## 5. Số lời gọi với số có d chữ số
Một số tiền có d chữ số cần khoảng [d/3] lời gọi đệ quy, vì mỗi lần gọi chương trình chia số tiền cho 1000 và giảm khoảng 3 chữ số
Thông thường không cần lo RecursionError vì số lần gọi đệ quy khá ít đối với số tiền thông thường
Tuy nhiên, nếu số tiền có quá nhiều chữ số thì vẫn có thể gặp lỗi do Python giới hạn độ sâu đệ quy
## 6 So sánh cách dùng str(amount)
So sánh cách dùng str(amount) rồi chèn dấu chấm từ phải sang:

Cách này không bắt buộc phải dùng đệ quy
- Ưu điểm: Dễ hiểu, có thể xử lý số tiền bằng cách chuyển thành chuỗi rồi chia các nhóm ba ký tự
- Nhược điểm: Phải xử lý riêng số âm và các nhóm có số 0 ở đầu. Ngoài ra, cách này không thể hiện được kiến thức đệ quy mà bài tập đang yêu cầu
## 6. Độ phức tạp
Độ phức tạp thời gian là O(d) nếu tính theo số chữ số của số tiền, vì mỗi lần gọi đệ quy chương trình chia số tiền cho 1000, làm giảm khoảng 3 chữ số
Nếu tính theo giá trị n của số tiền thì độ phức tạp là O(log n), vì số lần chia cho 1000 tăng theo logarit của n
Hai cách ghi đều đúng vì số chữ số của một số có quan hệ với logarit của giá trị số đó
## 7. Bộ dữ liệu thử
Kết quả mong đợi tính tay trước khi chạy, kết quả chạy thật lấy từ chương trình

#	Đầu vào	                                        Bẫy	                    Mong đợi (tính tay)	                                    Chạy thật
1	format_money(0)	                                1	                        "0"	                                                "0"
2	format_money(1000005)	                        2	                        "1.000.005"	                                        "1.000.005"
3	format_money(-1500000)	                        3	                        "-1.500.000"	                                    "-1.500.000"
4	format_money(2500000000)	                    4	                        "2.500.000.000"	                                    "2.500.000.000"
5	receipt_line("   ", 20000)	                    5	                        Chuyển tiền cho Không rõ người nhận: 20.000đ	    Chuyển tiền cho Không rõ người nhận: 20.000đ
6	receipt_line("  Nguyễn   Văn An ", 1005000)	    tên thừa dấu cách	        Chuyển tiền cho Nguyễn Văn An: 1.005.000đ	        Chuyển tiền cho Nguyễn Văn An: 1.005.000đ