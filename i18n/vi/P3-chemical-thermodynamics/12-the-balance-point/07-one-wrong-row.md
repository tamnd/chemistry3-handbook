---
title: Một hàng sai
source: content/P3-chemical-thermodynamics/12-the-balance-point/07-one-wrong-row.md
source_hash: 51515276
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần hai bảng dưới đây và một máy tính bỏ túi, tốt hơn nữa là một bảng tính. Một chương trình đã lấy các con số mới từ các tệp văn bản của bảng JANAF. Các con số năm 1945 được gõ lại hai lần từ ảnh chụp trang báo, cả hai lần đều do một chương trình. Chưa có người nào so chúng với tờ báo.

## Câu hỏi

Hai nhóm tính cùng một hằng số, cách nhau 53 năm. Họ có khớp nhau không? Bạn đã đọc câu trả lời của chúng tôi ở @sec:ext-two-tables. Ở đây bạn có những con số đứng sau câu trả lời ấy, và bạn có thể đi xa hơn chúng tôi đã đi. Bài báo năm 1945 có *hai* chỗ in sai dính đến phản ứng này. Làm sao tìm ra một chỗ in sai trong một cột số mà bạn không thể đo lại?

::: lab lab:ext-water-gas (Hai bảng và hai chỗ sai) {kind=data data=water-gas}

Phản ứng là $\ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}$. Ba cột đầu có $\Delta_\mathrm{f}G^\circ$ tính bằng kJ/mol [@janaf1998]. Cột cuối có hằng số như Bảng 11 của bài báo cũ in ra [@wagman1945]. Hàng đầu của cột ấy thuộc về 298,16 K, và bạn không cần bận tâm chuyện đó.

| $T$ tính bằng K | $\ce{CO}$ | $\ce{H2O}$ | $\ce{CO2}$ | $K$ năm 1945 |
| ------ | -------- | -------- | -------- | -------- |
| 298,15 | −137,163 | −228,582 | −394,389 | 9,926 × 10⁴ |
| 400 | −146,338 | −223,901 | −394,675 | 1479 |
| 500 | −155,414 | −219,051 | −394,939 | 126,0 |
| 600 | −164,486 | −214,007 | −395,182 | 27,08 |
| 800 | −182,497 | −203,496 | −395,586 | 4,038 |
| 1000 | −200,275 | −192,590 | −395,886 | 1,374 |
| 1200 | −217,819 | −181,425 | −396,098 | 0,6966 |
| 1400 | −235,149 | −170,089 | −396,240 | 0,4406 |

1. **Hằng số mới.** Tính $\Delta G^\circ$ và $K$ cho tám hàng, với $R = \qty{8.3145}{J/(K mol)}$. @fig:ext-lab-water-gas-rows có một hàng làm mẫu.
2. **$K$ bằng 1 ở đâu?** $\Delta G^\circ$ của bạn đổi dấu ở giữa hai hàng. Hãy tìm nhiệt độ ấy bằng một vạch thẳng nối hai hàng.
3. **Nhìn trước đã.** Vẽ $\log_{10}K$ của cả hai bảng theo $T$ trong một hình. Bạn có thấy khác nhau không?
4. **Bây giờ đến tỉ số.** Chia $K$ mới cho $K$ cũ, từng hàng một, rồi vẽ tỉ số ấy. Hàng nào không khớp?
5. **Một nhân chứng nữa.** Bảng 8 của cùng bài báo có logarit của các hằng số tạo thành. Từ đó, tính $\log_{10}K$ của phản ứng cho mỗi hàng, rồi so với logarit của cột cuối ở trên.

| $T$ tính bằng K | $\ce{H2O}$ | $\ce{CO}$ | $\ce{CO2}$ |
| ------ | -------- | -------- | -------- |
| 400 | 29,23972 | 19,12672 | 51,53648 |
| 500 | 22,88551 | 16,25283 | 41,25820 |
| 600 | 18,63228 | 14,33621 | 34,40107 |
| 800 | 13,22846 | 11,93193 | 25,82664 |
| 1000 | 10,06104 | 10,47772 | 20,67675 |

6. **Phán xử.** Ở hai hàng, các nhân chứng nói khác nhau. Với mỗi hàng, hãy nói bảng nào sai. Bạn có nhân chứng thứ ba: các bảng JANAF cho $\log_{10}K_\mathrm{f}$ của hơi nước là 22,884 ở 500 K và 13,287 ở 800 K.
:::

::: figure fig:ext-lab-water-gas-rows {fig=p3-12-lab-water-gas-rows width=1}
Một hàng của bài thực hành, 600 K, từ ba con số trong bảng đến hằng số và tỉ số.
:::

## So sánh

Hãy tự làm phần của bạn trước.

| $T$ tính bằng K | $\Delta G^\circ$, kJ/mol | $K$ | tỉ số | $\log_{10}K$ từ Bảng 8 | $\log_{10}K$ của cột cuối |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 298,15 | −28,644 | 1,043 × 10⁵ | 1,051 | | |
| 400 | −24,436 | 1552 | 1,049 | 3,1700 | 3,1700 |
| 500 | −20,474 | 137,7 | 1,093 | 2,1199 | 2,1004 |
| 600 | −16,689 | 28,37 | 1,048 | 1,4326 | 1,4326 |
| 800 | −9,593 | 4,230 | 1,048 | 0,6662 | 0,6062 |
| 1000 | −3,021 | 1,438 | 1,047 | 0,1380 | 0,1380 |
| 1200 | +3,146 | 0,7296 | 1,047 | | |
| 1400 | +8,998 | 0,4616 | 1,048 | | |

**$K = 1$.** Giữa 1000 và 1200 K, đường thẳng cho $1000 + 200 \times 3{,}021/6{,}167 = \qty{1098}{K}$. Với hàng của 1100 K, có +0,107 kJ/mol, bạn được 1097 K.

**Nhìn trước đã.** Trong hình vẽ $\log_{10}K$, hai đường cong nằm chồng lên nhau. Chênh 5 phần trăm là 0,02 ở logarit, trên một trục dài 5 đơn vị. Không ai thấy được nó, và cũng không ai thấy hàng lạ kia. Tỉ số cho thấy cả hai cùng lúc.

**Phán xử.** Ở 500 K, tỉ số lệch ra, còn Bảng 8 khớp cả với các hàng bên cạnh lẫn với giá trị mới của hơi nước. Vậy chỗ sai nằm ở Bảng 11. Ở 800 K thì ngược lại. Tỉ số ở đó là 1,048 như mọi hàng khác, nên Bảng 11 đúng, và 13,22846 trong Bảng 8 phải là 13,28846, một số 2 nằm ở chỗ của một số 8. Chính bài báo xác nhận điều này. Ít dòng bên dưới, nó in hằng số của hơi nước ở 800 K là $1{,}943 \times 10^{13}$, và logarit của số ấy là 13,2885.

**Việc kiểm tra tốn gì?** Không tốn gì ngoài một dạng thứ hai của cùng những con số. Một bảng in kết quả của nó hai lần, theo hai cách, trao cho bạn một công cụ để tìm chỗ sai trong nó. Chúng tôi không biết có bản đính chính nào của các tác giả, và hai cách hiểu này là của chúng tôi.

## Thay đổi một điều

- Cũng có thể so logarit mới và cũ của một chất. Lấy $\ce{CO}$: các bảng JANAF có 19,110 ở 400 K, 14,320 ở 600 K và 10,461 ở 1000 K. Chúng khác Bảng 8 bao nhiêu, và chỗ khác ấy có phụ thuộc vào nhiệt độ không?
- Cho mỗi $\Delta G^\circ$ trong bảng của bạn một sai số 0,22 kJ/mol. Ở những nhiệt độ nào hằng số cũ nằm ngoài khoảng sai số?

**Đáp số của chúng tôi.** Với $\ce{CO}$, các logarit cũ lớn hơn 0,017; 0,016 và 0,017, vậy chỗ khác nhau không đổi theo nhiệt độ. (Bài báo cũ lấy các khí ở 1 atm chứ không phải 1 bar, và điều đó làm các số của nó cho $\ce{CO}$ nhỏ đi 0,003. Ở cùng một áp suất, chỗ khác nhau là 0,020.) Sai số 0,22 kJ/mol là hệ số 1,09 ở 298 K, 1,045 ở 600 K và 1,027 ở 1000 K. Ở đâu tỉ số cũng gần 1,05. Vậy hằng số cũ nằm trong khoảng sai số ở 298, 400 và 500 K, nếu bạn lấy số 131,8 đã sửa. Từ 600 K trở lên, nó nằm ngoài.
