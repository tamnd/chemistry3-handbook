---
title: Nước ở quanh nó
source: content/Q2-computational-chemistry/08-water-around-it/index.md
source_hash: "3a3bf19a"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:sur-opening {fig=q2-08-opening-one-reaction-two-speeds width=1}
Một phản ứng trong cái hộp trống và trong một cốc nước. Ba hình vẽ các phân tử thì hai hàng giống hệt nhau. Chỉ ngọn đồi ở giữa là khác. Các ngọn đồi được vẽ đơn giản: trong pha khí còn có một thung lũng trước đèo và một thung lũng sau đèo, nơi ion và phân tử giữ lấy nhau.
:::

Một ion chloride gặp một phân tử chloromethane. Nó chen vào từ phía sau, ba nguyên tử hydrogen lật sang bên kia như cái ô bị gió thổi ngược, và nguyên tử chlorine cũ ra đi dưới dạng ion. Bạn đã biết màn này từ O1 với tên SN2 (@def:sub-sn2):
$$ \ce{Cl^- + CH3Cl -> ClCH3 + Cl^-} $$
Thứ đi ra cũng là thứ đi vào. Chỉ một nguyên tử chlorine được đánh dấu mới cho bạn biết là đã có chuyện xảy ra. (Chloromethane là một chất khí độc và cháy được [@njchloromethane2004]. Trong cuốn sách này, nó là một danh sách các vị trí và một con số.)

Bây giờ hãy nhìn hai độ cao. Trong pha khí, đỉnh đèo cao hơn hai chất phản ứng đứng riêng khoảng 12 kJ/mol [@parthiban2001]. Trong nước, nó cao hơn chúng 111 kJ/mol [@tiradorives2019]. Con số đầu là một năng lượng, con số sau là một năng lượng Gibbs, tức là còn trả cả tiền đưa hai chất lại với nhau. @sec:sur-two-curves nói giữa hai con số ấy có gì. Phần đó quá nhỏ, không lấp nổi khoảng chênh. Với chloride 1 mol/L trong nước, hơn một tháng sau vẫn còn một nửa số phân tử đang chờ. Thế mà các chất phản ứng vẫn là chúng, và đường qua đèo vẫn thế. Không một liên kết nào khác đi. **Nước làm gì ở đây?**

::: figure fig:sur-salt-in-a-glass {fig=q2-08-three-views-salt-water width=1}
Một ion trong nước theo ba cách nhìn. Bạn thấy muối biến mất trong một cái cốc. Quanh một ion, các phân tử nước quay phía hydrogen về phía nó. Còn trong công thức chỉ có một điện tích, một bán kính và một con số cho cả khối chất lỏng.
:::

Ý nghĩ đầu tiên là nước cản đường, và hai chất phải chen qua đám đông. Đám đông làm mỗi cuộc gặp muộn hơn. Nó không làm ngọn đồi cao lên. Vậy thì nước phải là một bên tham gia vào chuyện năng lượng. Bạn đã gặp ý này trong O3 với tên Mô hình B (@sec:ipr-two-models), và ở đó bạn đọc ra độ lớn từ những chiếc đồng hồ. Trong chương này bạn tính nó. Chúng ta bắt đầu ở hình bên phải của @fig:sur-salt-in-a-glass, vì nó đơn giản đến mức tính được trên giấy. Nó đi được xa đến đâu, có thể bạn sẽ ngạc nhiên.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính xem một quả cầu mang điện được lợi bao nhiêu khi đi vào chất lỏng;
- nói môi trường trơn trong một chương trình thay cho cái gì, và nó không cho thấy được gì;
- đọc hai phần của một năng lượng hydrat hoá tính ra;
- so một giá trị tính ra với một giá trị đo được, với cùng một trạng thái chuẩn ở cả hai bên;
- nói khi nào cần ba hoặc sáu phân tử nước thật, và vì sao thêm nữa chưa chắc đã tốt hơn;
- cho một thanh sai số với một phân tử trung hoà và với một ion.

## Bạn đã sẵn sàng chưa?

1. Một điện tích dương và một điện tích âm cách nhau 300 pm trong khoảng không. Trong nước, năng lượng của cặp này còn bao nhiêu?
2. Một chất khí ở 1 bar được nén lại đến 1 mol/L. Năng lượng Gibbs của nó tăng hay giảm?
3. Trên ngọn đèo của phản ứng ở trên, điện tích âm nằm ở đâu?
4. Một dung môi giữ điện tích giỏi làm một số phản ứng nhanh lên và một số khác chậm đi. Điều gì quyết định?

Đây là câu trả lời. Năng lượng của cặp ấy trong khoảng không là −463 kJ/mol, và trong nước thì nhỏ hơn 78 lần (@sec:wat-water-weakens). Năng lượng Gibbs tăng, thêm 7,96 kJ/mol ở 25 °C, vì các phân tử mất chỗ. Các bước nằm ở Chương 6, còn cho một ngọn đèo thì ở @sec:pas-standard-state. Điện tích nằm trên cả hai nguyên tử chlorine, mỗi bên khoảng một nửa. Điều quyết định là chuyện gì xảy ra với điện tích trên đường lên: nó hiện ra, trải ra hay biến đi (@law:ipr-charge-types)? Nếu chỉ câu cuối là khó, hãy đọc lại trang ấy của O3. Phần còn lại của chương này đặt các con số vào đó.

## Dự đoán

Lấy một ion chloride ra khỏi pha khí rồi đặt vào một dung môi kém, một chất lỏng giống dầu có hằng số điện môi tương đối $\varepsilon_\mathrm{r} = 2$. Sau đó đặt nó vào nước, nơi $\varepsilon_\mathrm{r}$ là 78. Trong nước, năng lượng giảm vài trăm kJ/mol. Dung môi kém đã cho được bao nhiêu trong phần lợi ấy?

- A: khoảng một phần bốn mươi, vì 2 là một phần bốn mươi của 78;
- B: khoảng một phần tư;
- C: khoảng một nửa.

Hãy viết ra chữ cái của bạn và một lí do. Câu trả lời ở @sec:sur-half.
