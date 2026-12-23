---
title: Một vòng trong đường tròn
source: content/Q1-quantum-chemistry/12-huckel-theory/07-a-ring-in-a-circle.md
source_hash: 7f4e6c70
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số ở phần so sánh lấy từ @eq:huc-ring. Chưa ai vẽ tờ giấy này cho chúng tôi.

## Câu hỏi

Tính cho mỗi electron trong đám mây, vòng carbon nào được lợi nhiều nhất nhờ là một vòng? Trước hết là một phỏng đoán, một con số từ 3 đến 8: ______.

::: lab lab:huc-ring-in-a-circle (Các mức vẽ bằng compa) {kind=activity materials=none}

Bạn cần hai tờ giấy, một cây bút chì, một cái thước, một thước đo góc và một cái compa. Công việc mất khoảng một giờ. Mũi compa rất nhọn. Hãy lót một miếng bìa cứng dưới tờ giấy, và khép compa lại mỗi khi đặt nó xuống, để nó không đâm vào tay hay vào mặt bàn.

::: figure fig:huc-lab-compass-sheet {fig=q1-12-lab-compass-sheet width=1}
Tờ giấy với vòng năm. Bán kính là 10 cm, nên 5 cm trên thước là một $\beta$. Mọi góc đều đo từ đường đi thẳng xuống dưới.
:::

**Vẽ hình.**

1. Vẽ một đường tròn có bán kính 10 cm. Vẽ đường thẳng ngang từ trái sang phải đi qua tâm. Đường này là $\alpha$.
2. Vẽ đường thẳng từ tâm đi thẳng xuống dưới. Chỗ nó gặp đường tròn là đỉnh thứ nhất.
3. Với một vòng $N$ nguyên tử, góc từ đỉnh này đến đỉnh kế tiếp là 360°/$N$. Hãy đo các góc ở tâm bằng thước đo góc, và đánh dấu các đỉnh trên đường tròn.
4. Đo độ cao của mỗi đỉnh ở trên hay ở dưới đường $\alpha$. Chia cho 5 cm. Đỉnh nằm *dưới* đường ấy có $x$ dương.
5. Làm như thế với $N$ = 3, 4, 5, 6, 7 và 8. Nếu bạn dùng ba màu thì một đường tròn đủ chỗ cho ba vòng.

**Lập bảng.** Với mỗi vòng, hãy viết các giá trị $x$, từ lớn nhất đến nhỏ nhất.

**Xếp electron.**

6. Xếp vào mỗi vòng một electron cho mỗi nguyên tử, rồi cộng $x$ trên mọi electron.
7. Bây giờ hãy tìm số electron tốt nhất, từ 2 đến 10, cho mỗi vòng. Những vòng nào phải cho đi hay nhận vào?
8. Chia mỗi tổng tốt nhất cho số electron của nó. So với phỏng đoán của bạn.

:::

## So sánh

Hãy làm phần của bạn trước. Đây là những gì công thức cho.

| Vòng | Các giá trị $x$ | Tổng khi mỗi nguyên tử góp một electron | Số tốt nhất, và tổng của nó |
| ---- | ---------------------------- | --------- | --------------- |
| 3 | 2; −1; −1 | 3,00 | 2 với 4,00 |
| 4 | 2; 0; 0; −2 | 4,00 | 2 đến 6 với 4,00 |
| 5 | 2; 0,62; 0,62; −1,62; −1,62 | 5,85 | 6 với 6,47 |
| 6 | 2; 1; 1; −1; −1; −2 | 8,00 | 6 với 8,00 |
| 7 | 2; 1,25; 1,25; −0,45; −0,45; −1,80; −1,80 | 8,54 | 6 với 8,99 |
| 8 | 2; 1,41; 1,41; 0; 0; −1,41; −1,41; −2 | 9,66 | 6 đến 10 với 9,66 |

Với một cây bút chì nhọn, độ cao đo được chính xác đến khoảng 1 mm, tức 0,02 trong $x$. Vậy các tổng phải khớp nhau đến khoảng 0,1.

Tính cho mỗi electron thì vòng nào chỉ có hai electron cũng thắng. Cả hai ngồi ở $x = 2$, và không gì vượt được trung bình bằng 2, vì không có mức nào nằm thấp hơn. Bạn có ngờ là hoà không? Trong các số tốt nhất ở bảng, số của vòng ba và của vòng bốn đạt được giá trị ấy. Nhưng các vòng nhỏ phải trả giá cho điều đó ở cái khung: các góc của một vòng ba là 60 độ. Cái compa không biết điều này. Nó biết đám mây và không biết gì khác.

**Bài thực hành này bỏ qua điều gì.** Bạn đã vẽ mô hình chứ không vẽ một phân tử. Tờ giấy không thể cho bạn biết một vòng có phẳng hay không, và cũng không thể cho bạn biết $\beta$ lớn bao nhiêu. Muốn biết điều ấy, bạn cần những con số mà ai đó đã đo. Chúng đến ngay bây giờ.
