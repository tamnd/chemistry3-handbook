---
title: Bảng thành phần độ không đảm bảo đo
source: content/A1-quantitative-analysis/13-the-uncertainty-budget/index.md
source_hash: 1aca0987
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ubg-opening {fig=a1-13-opening-salesman width=1}
Một cái cân có thêm một chữ số, giá của nó, và bốn nỗi ngờ của phòng thí nghiệm. Chiều dài mỗi thanh là một độ không đảm bảo đo chuẩn, tính bằng phần trăm. Các con số do chúng tôi đặt ra.
:::

Một phòng thí nghiệm nhỏ đo vitamin C trong các viên thuốc. Kết quả của họ tốt đến khoảng 0,8 phần trăm, và khách hàng muốn nó tốt hơn. Trong két có 1000 đô la cho năm nay.

Một người bán hàng đến, mang theo một cái cân. Nó có cửa kính và màn hình xanh lục, và nó hiện nhiều hơn cái cân cũ một chữ số. "Thêm một chữ số", anh ta nói, "là tốt gấp mười lần." Giá của nó là 1000 đô la. Cái cân cũ đã mười hai tuổi, và ai đó đã làm nó xước. Có ai lại không gật đầu?

Trong một phiên bản của câu chuyện này, phòng thí nghiệm gật đầu. Cái cân được đưa đến, ai cũng trầm trồ, và các viên thuốc được đo lại. Bây giờ kết quả có nỗi ngờ 0,78 phần trăm. Trước đó là 0,79.

Tiền đã hết, và thanh của kết quả không ngắn đi được đến một nét bút chì. Không ai nói dối. Cái cân *đúng là* tốt gấp mười lần. Vậy chuyện gì đã sai?

Người bán hàng trả lời câu hỏi "dụng cụ nào có thể làm cho tốt hơn?" Lẽ ra phòng thí nghiệm phải hỏi một câu khác: "bước nào gây ra nỗi ngờ?" Qua mười hai chương, bạn đã làm cho hết bước này đến bước khác tốt hơn. Bây giờ mọi bước cùng đi vào một trang giấy, và ở đó chúng trông khác hẳn. @fig:ubg-look-here cho thấy điều duy nhất bạn không được quên: hãy đếm *diện tích*, đừng đếm chiều dài.

::: figure fig:ubg-look-here {fig=a1-13-look-here-first width=1}
Hãy nhìn vào đây trước. Bốn nỗi ngờ của phần mở đầu, một lần vẽ thành chiều dài và một lần vẽ thành hình vuông. Khi là thanh, nỗi ngờ thứ ba ngắn. Khi là hình vuông, nó gần như không còn gì.
:::

Động từ của chương này là *trả lời* (@fig:ubg-field). Nhưng trước khi trả lời được mình chắc đến đâu, bạn phải đi ngược lại qua tất cả các động từ khác.

::: figure fig:ubg-field {fig=a1-13-field-tell width=1}
Bảy động từ của một phép phân tích. Chương này và chương sau nói về động từ cuối cùng.
:::

## Mục tiêu

Sau chương này bạn có thể:

- đi dọc dải bảy động từ và ghi ra từng nguồn nghi ngờ một, kể cả những nguồn mà không dụng cụ nào cho thấy;
- cho mỗi nguồn một con số, từ các lần lặp lại, từ một giấy chứng nhận hoặc từ một giới hạn, và chỉ cho một lần;
- gộp các con số lại, viết kết quả kèm $U$ và $k$, và gọi tên nguồn lớn nhất;
- quyết định bước nào đáng tiền của bạn, và nói trước một bước tốt hơn sẽ đem lại gì, trước khi trả tiền;
- nói được khi nào một nguồn có mặt trong cả hai kết quả và biến mất khỏi tỉ số của chúng;
- lấy các số chỉ của cả một phép phân tích và làm ra một kết quả mà người khác dùng được.

## Bạn đã sẵn sàng chưa?

Bạn cần bảng thành phần từ Tập F3, gói trong ba câu. Mỗi đại lượng đầu vào có một độ không đảm bảo đo chuẩn $u_i$. Khi kết quả là một tích hoặc một thương thì bình phương của các độ không đảm bảo *tương đối* cộng lại, và phần của mỗi cái trong tổng là phần đóng góp của nó (@eq:bud-shares). Khi viết cho người đọc, bạn nhân tổng với một hệ số $k$, thường là 2, và gọi kết quả là độ không đảm bảo đo mở rộng $U$ (@def:rep-coverage).

Bạn còn cần hai chuỗi của tập này: chất chuẩn với giấy chứng nhận của nó (@sec:std-budget), và iodine làm người trung gian giữa hai dung dịch (@sec:rdx-triiodide).

1. Hai nguồn độc lập có 3 và 4 phần trăm. Tổng là bao nhiêu? Phần đóng góp của nguồn lớn hơn là bao nhiêu?
2. Một giấy chứng nhận ghi: 99,9954 phần trăm, $U = 0{,}0044$ phần trăm, $k = 2{,}00$. $u$ là bao nhiêu?
3. Nhà sản xuất một bình định mức 100 mL cho phép lệch 0,08 mL. Độ không đảm bảo đo chuẩn là bao nhiêu phần trăm, nếu mọi giá trị bên trong đều dễ xảy ra như nhau?
4. Một phân tử vitamin C cần một phân tử iodine, và một phân tử iodine cần hai thiosulfate. Bao nhiêu milimol thiosulfate ứng với 1 mmol vitamin C?

Các câu trả lời là: 5 phần trăm, và 64 phần trăm diện tích; 0,0022 phần trăm; $0{,}08/\sqrt{3} = 0{,}046$ mL, tức là 0,046 phần trăm; 2 mmol.

## Dự đoán

Bốn nguồn có 0,30; 0,60; 0,10 và 0,40 phần trăm. Bạn tìm ra cách giảm nguồn lớn nhất đi một nửa, và nó còn 0,30. Tổng thay đổi thế nào?

- Nó giảm một nửa.
- Nó giảm khoảng một phần tư.
- Bạn không thấy khác gì.

Hãy viết lựa chọn của bạn ra, kèm lí do. @sec:ubg-salesman có câu trả lời. Rồi viết thêm một con số nữa bên cạnh: tổng giảm bao nhiêu nếu bạn làm cho nguồn nhỏ nhất tốt gấp mười lần?
