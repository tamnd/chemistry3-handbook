---
title: Phân tử là một danh sách
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/01-a-molecule-as-a-list.md
source_hash: 6903fbf5
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy thử tả ethanol mà không dùng tên và không vẽ hình. Bạn có thể viết một mẩu giấy như thế này: *Có ba nguyên tử. Nguyên tử 1 là carbon, nguyên tử 2 là carbon, nguyên tử 3 là oxygen. Nguyên tử 1 và 2 nối với nhau bằng một liên kết đơn. Nguyên tử 2 và 3 nối với nhau bằng một liên kết đơn.*

Ai cầm mẩu giấy ấy cũng vẽ được ethanol. Trên giấy không có hydrogen, và chẳng ai thấy thiếu. Carbon có bốn liên kết, oxygen có hai, nên người đọc tự thêm ba hydrogen vào nguyên tử 1, hai vào nguyên tử 2 và một vào nguyên tử 3. Ở Chương 5, bạn đã làm đúng như vậy với khung phân tử.

Hãy để ý những điều mẩu giấy không nói. Nó không nói gì về trái hay phải, cũng không nói gì về đường gấp khúc. Nó có hai danh sách, một của các nguyên tử và một của các liên kết, và thế là đủ.

## Điểm và vạch {#sec:smi-graph}

@fig:smi-dots vẽ aspirin trước hết theo cách bạn đã quen, rồi theo cách của mẩu giấy. Mỗi nguyên tử, trừ hydrogen, thành một đĩa tròn có số, và mỗi liên kết là một vạch nối hai đĩa.

::: figure fig:smi-dots {fig=f4-12-drawing-to-dots width=1}
Aspirin vẽ bằng khung phân tử, và vẽ bằng các điểm có số với vạch nối giữa chúng. Liên kết đôi vẫn giữ vạch thứ hai.
:::

::: definition def:smi-graph (Đồ thị phân tử) {lean="none: một cách viết phân tử, không có mệnh đề nào để chứng minh"}
**Đồ thị phân tử** của một phân tử là danh sách các nguyên tử của nó, mỗi nguyên tử có một số, cùng với danh sách các liên kết. Mỗi liên kết nêu tên hai nguyên tử mà nó nối, và cho biết nó là đơn, đôi hay ba. Các nguyên tử hydrogen được bỏ đi khi số liên kết thường gặp đủ để tìm lại chúng.
:::

Từ *đồ thị* ở đây lấy từ toán học. Trong toán, một đồ thị là một tập hợp điểm, trong đó một số điểm được nối với nhau bằng vạch. Nó không liên quan gì đến đường cong mà bạn vẽ trên giấy kẻ ô.

Một chương trình có thể giữ nguyên hai danh sách, hoặc gộp chúng vào một bảng vuông. @fig:smi-tables có cả hai cách cho ethanol. Trong bảng vuông, chỗ hàng 2 gặp cột 3 ghi số 1, vì nguyên tử 2 và 3 nối với nhau bằng một liên kết đơn. Liên kết đôi thì ghi 2, còn hai nguyên tử không nối với nhau thì ghi 0. Mỗi liên kết có mặt trong bảng hai lần, vì chỗ hàng 3 gặp cột 2 cũng ghi số 1.

::: figure fig:smi-tables {fig=f4-12-two-tables width=1}
Một phân tử, ethanol, ghi theo bốn cách. Các khung đánh dấu cùng một liên kết.
:::

::: example ex:smi-tables (Từ hai danh sách đến một cái tên)
Có người gửi cho bạn hai danh sách này. Đó là phân tử nào?

| Số | Nguyên tử |
| --- | --- |
| 1 | N |
| 2 | C |
| 3 | O |
| 4 | N |

| Nguyên tử | Liên kết |
| --- | --- |
| 1 và 2 | đơn |
| 2 và 3 | đôi |
| 2 và 4 | đơn |

*Tìm tâm.* Nguyên tử 2 có mặt ở mọi hàng của danh sách thứ hai. Vậy carbon ở giữa, và ba nguyên tử kia ở xung quanh.

*Vẽ các liên kết.* Từ carbon có vạch đôi đến oxygen và vạch đơn đến mỗi nitơ.

*Trả lại hydrogen.* Carbon có $2 + 1 + 1 = 4$ liên kết, nên không mang hydrogen nào. Mỗi nitơ cần ba liên kết mà mới có một, nên mang hai. Oxygen đã đủ hai liên kết.

Phân tử ấy là $\ce{H2N-CO-NH2}$, urea (urê), có công thức $\ce{CH4N2O}$.
:::

## Các số chỉ là tên gọi {#sec:smi-numbers}

Ai định rằng carbon ở đầu ethanol là nguyên tử 1? Chính bạn, và bạn cũng có thể bắt đầu từ oxygen. Số thứ nhất có thể trao cho bất kì nguyên tử nào trong ba nguyên tử, số thứ hai cho một trong hai nguyên tử còn lại, và nguyên tử cuối nhận số còn thừa. Vậy có $3 \times 2 \times 1 = 6$ cách đánh số ethanol, tức là sáu cặp danh sách cùng tả một phân tử.

Với 13 nguyên tử, đếm như thế thì aspirin có $13 \times 12 \times 11 \cdots 2 \times 1 = 6\,227\,020\,800$ cặp danh sách. Hình vẽ cũng tự do như vậy, mà bạn còn gập được nó nữa. @fig:smi-same-graph vẽ ibuprofen hai lần. Hãy lấy một số bất kì và nhìn các láng giềng của nó ở cả hai hình: chúng y như nhau.

::: figure fig:smi-same-graph {fig=f4-12-same-graph width=1}
Hai hình vẽ ibuprofen có chung một đồ thị. Ở cả hai hình, nguyên tử 9 có các láng giềng 8, 10 và 11, còn nguyên tử 4 có các láng giềng 2 và 5.
:::

Vậy hai hình vẽ có thể trông khác nhau mà là cùng một danh sách, và hai danh sách có thể trông khác nhau mà là cùng một phân tử. Hãy nhớ nửa sau của câu này. Với ba nguyên tử, nhìn qua là biết hai danh sách khớp nhau. Với 13 nguyên tử thì làm sao biết? Mục 12.5 có câu trả lời, và đó không phải là nhìn lâu hơn.

## Điều mà danh sách bỏ quên {#sec:smi-forgets}

Một danh sách nguyên tử và liên kết nói ít hơn nhiều so với một phân tử thật. @fig:smi-forgets có ba điều đã bị mất.

::: figure fig:smi-forgets {fig=f4-12-what-a-graph-forgets width=1}
Không có trong danh sách: liên kết dài bao nhiêu và góc rộng bao nhiêu; mạch xoay thế nào; và là ảnh nào trong hai ảnh trong gương.
:::

Hai điều đầu không gây hại gì ở đây. Độ dài và góc thì chương trình tính được, còn mạch thì tự nó lúc nào cũng xoay. Butane gập và butane duỗi ở chung một bình.

Điều thứ ba thì khác. L-alanine và D-alanine có cùng nguyên tử và cùng liên kết, nên chúng có cùng một đồ thị. Nhưng chúng là hai chất. Một mã muốn gọi đúng một trong hai chất thì cần thêm một dấu, và Mục 12.4 có dấu ấy.

Còn một chỗ khó thứ tư, và bạn thấy nó ngay trong @fig:smi-dots. Trong vòng của aspirin, liên kết giữa nguyên tử 5 và 6 là liên kết đôi. Ở Chương 5 bạn đã học rằng vẽ ba liên kết kia thành liên kết đôi cũng được. Đó lại là một danh sách khác cho cùng một phân tử. Mục 12.3 chỉ cách viết một vòng như thế mà không ai phải chọn.

::: check chk:lists
1. Một phân tử có các nguyên tử 1 C, 2 O và 3 C, với liên kết đơn giữa 1 và 2 và giữa 2 và 3. Đó có phải là ethanol không?
2. Danh sách liên kết của cyclohexane có mấy hàng? Còn của hexane?
3. Trong bảng vuông của một phân tử, hàng 4 có các số 0, 2, 0, 0, 1 và không có gì khác. Nguyên tử 4 là carbon. Nó mang mấy hydrogen?
:::
