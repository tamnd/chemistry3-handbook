---
title: Ghi chú
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/notes.md
source_hash: f73ecf40
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chứng minh mức sàn {#sec:col-proof-of-floor}

Đây là năm dòng mà Mục 5 đã hứa. Chương 2 và Chương 5 giải thích các kí hiệu, và đọc xong hai chương ấy, bạn có thể quay lại đây. Ta lấy một sóng chỉ phụ thuộc khoảng cách đến hạt nhân. Xác suất gặp electron ở khoảng giữa $r$ và $r + \mathrm{d}r$ là $u(r)^2\,\mathrm{d}r$, và mọi xác suất cộng lại bằng 1. Khi đó năng lượng chuyển động là $A\int u'^2\,\mathrm{d}r$, trong đó $u'$ là độ dốc của $u$.

::: derivation der:col-floor (Mỗi phần của sóng trả ít nhất một phần tư) {lean="none: một tích phân trên một tập mở các hàm số; chưa có kế hoạch cho một chứng minh hình thức"}
Bình phương không bao giờ âm:
$$ 0 \le \int_0^\infty \left(u' - \frac{u}{2r}\right)^2 \mathrm{d}r = \int_0^\infty u'^2\,\mathrm{d}r - \int_0^\infty \frac{u u'}{r}\,\mathrm{d}r + \frac14\int_0^\infty \frac{u^2}{r^2}\,\mathrm{d}r. $$
Trong số hạng ở giữa, $uu'$ bằng một nửa độ dốc của $u^2$. Hãy lấy tích phân từng phần. Hai đầu không góp gì. Ở gần hạt nhân, $u$ tiến về không ít nhất cũng nhanh như $r$, và ở rất xa nó cũng tiến về không. Còn lại là $\tfrac12\int u^2/r^2\,\mathrm{d}r$. Vậy
$$ \int_0^\infty u'^2\,\mathrm{d}r \ge \frac14\int_0^\infty \frac{u^2}{r^2}\,\mathrm{d}r. $$ {#eq:col-hardy}
Mỗi mẩu của sóng trả ít nhất $\tfrac14 A/r^2$ cho $r$ của riêng nó. Khi đó năng lượng toàn phần là
$$ E \ge \int_0^\infty u^2\left(\frac{A}{4r^2} - \frac{B}{r}\right)\mathrm{d}r \ge -\frac{B^2}{A} = -\qty{54.4}{eV}, $$
vì dấu ngoặc không bao giờ thấp hơn giá trị thấp nhất của chính nó, là @eq:col-best-energy với $\tfrac14A$ thay cho $A$.
:::

Với cùng $r$, sóng nào còn thay đổi theo hướng thì trả nhiều hơn, nên mức sàn cũng đúng cho nó.

## Lịch sử

::: note {for=history}
Niels Bohr biết rằng nguyên tử năm 1913 của ông đáng lẽ phải phát sáng rồi rơi vào. Ông đặt ra một quy tắc nói rằng nó không làm thế. Trong bài diễn từ Nobel năm 1922, ông tự kể lại chuyện này [@bohr1922]. Thời gian rơi là một bài toán được các thầy cô ưa thích. Kirk McDonald và James Olsen có một bản trình bày rõ ràng trên mạng, và chúng tôi đã so công thức của mình với bản ấy [@olsen2017]. Chứng minh tổng quát rằng một mẩu vật chất lớn không co lại thì đến muộn hơn cơ học lượng tử rất nhiều. Elliott Lieb kể lại nó trong một bài tổng quan [@lieb1976]. Chúng tôi chỉ đọc phần tóm tắt, chưa đọc cả bài.
:::

## Một câu hỏi còn bỏ ngỏ

Bảng tuần hoàn đi được bao xa? Ước lượng của ta nói rằng ở gần $Z$ = 137 có gì đó hỏng. Hạt nhân thật có kích thước, và điều này đẩy giới hạn lên cao hơn. Giới hạn ấy nằm chính xác ở đâu, và ở đó hoá học còn có nghĩa gì không, là câu hỏi cho lí thuyết về các nguyên tố nặng. Chưa ai có một hạt nhân mang điện tích như thế để nhìn.

## Chương này dẫn đến đâu

Chương 2 cho sóng một phương trình. Chương 5 đặt một hàm số vào chỗ của con số $r$ duy nhất, và tìm ra −13,6 eV mà không phải đoán gì. Chương 6 hỏi hai electron làm gì với nhau, và vì sao viên sỏi không co lại. Ở Chương 10, quy tắc $+1$, $-2$, $-1$ trở lại, và nói một điều về liên kết hoá học mà nhiều sách viết sai. Còn khối lượng rút gọn sẽ trở lại ở Chương 4 và Chương 5.

## Các sách khác

Muốn nghe một giọng kể khác về sóng và căn phòng nhỏ, hãy đọc các chương về electron trong P1 của bộ sách này, hoặc chương đầu của bất cứ giáo trình hoá học lượng tử nào. Chương này không lấy con số nào từ một sách giáo khoa khác.

## Hãy trò chuyện

1. Một người bạn nói: "Nguyên tử bền vì Heisenberg cấm nó sụp vào trong." Câu ấy đúng ở chỗ nào, và còn thiếu gì?
2. Ta đã lấy "đúng một vòng" vì ta biết trước câu trả lời. Khi nào thì dùng một hệ số biết từ chỗ khác là trung thực, và khi ấy bạn phải nói gì?
3. Một công thức khớp với thí nghiệm đến một phần hai nghìn. Đó có phải là chứng minh rằng ý tưởng đằng sau nó đúng không?

Và một điều để rủ người khác làm: hãy làm @lab:col-two-curves với một người chưa từng nghe đến cơ học lượng tử. Chỉ nói rằng một khoản đi lên và một khoản đi xuống. Để người ấy tự tìm ra điểm thấp nhất, rồi sau đó mới nói rằng đấy là một nguyên tử.
