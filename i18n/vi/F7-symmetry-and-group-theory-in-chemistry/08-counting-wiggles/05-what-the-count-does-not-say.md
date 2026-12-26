---
title: Phép đếm không nói điều gì
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/05-what-the-count-does-not-say.md
source_hash: b24203be
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đưa cho chương này một hình vẽ và một cái bảng, và nó trả lại cho bạn số dao động, hàng của từng kiểu rung và những cặp chung nhau một chỗ. Bỏ ra ít thế mà được nhiều. Ta dễ muốn hỏi thêm: dải nằm ở chỗ nào? Nó mạnh đến đâu? Các nguyên tử làm chính xác những gì? Đến đây phép đếm im lặng, và ta nên biết rõ nó dừng ở đâu.

## Không có chỗ, không có độ mạnh {#sec:wig-no-place}

Nước và hydrogen sulfide, $\ce{H2S}$, có cùng hình dạng và cùng nhóm. Phép đếm cho $2\mathrm{A_1} + \mathrm{B_2}$ ở cả hai chất, và nó không thể cho gì khác, vì khối lượng và lò xo chưa hề có mặt trong đó. Nhưng các dải nằm ở những chỗ khác nhau. Vậy từ phép đếm không suy ra được chỗ của dải nào cả. Độ mạnh của dải cũng thế. Muốn biết *mạnh bao nhiêu*, bạn phải biết các điện tích dời đi bao nhiêu, mà đối xứng thì không biết điều đó.

Đôi khi đối xứng nói được rằng độ mạnh bằng 0. Đó là chủ đề của chương sau. Một câu cai quản cả chương ấy, và nghe nó sớm cũng tốt. **Tích phân bằng 0, trừ khi tích dưới dấu tích phân có chứa cái hàng mà không phép nào làm thay đổi.** **Nếu tích có chứa hàng ấy, đối xứng không nói gì về độ lớn.** Bạn chưa cần hiểu câu này. Chỉ cần nhớ dáng của nó: một chữ "không" dứt khoát, và không bao giờ là "bao nhiêu".

::: figure fig:wig-what-it-says {fig=f7-08-what-the-count-says width=1}
Những gì bạn hỏi được phép đếm, và những gì bạn phải hỏi nơi khác.
:::

## Hai kiểu cùng một hàng có thể trộn với nhau {#sec:wig-may-mix}

Nếu một hàng chỉ có mặt một lần, thì hàng ấy gần như định hẳn kiểu rung. Kiểu $\mathrm{B_2}$ của nước không được chọn gì cả: hai nguyên tử hydrogen đi dọc theo liên kết của mình, một ra một vào, còn nguyên tử oxygen đi sao cho cả phân tử không dời chỗ và không quay. Bạn vẽ được nó mà không cần biết gì về lò xo. (Nhìn kĩ @fig:wig-patterns, bạn sẽ thấy hai nguyên tử hydrogen đi hơi lệch khỏi liên kết. Lí do cũng chính là điều kiện ấy: nếu không lệch thì phân tử sẽ quay.)

Hai kiểu $\mathrm{A_1}$ thì khác. "Cả hai liên kết dài ra" không thay đổi với phép nào. "Góc mở ra" không thay đổi với phép nào. Một hỗn hợp của hai thứ ấy cũng không thay đổi. Đối xứng nói rằng có hai kiểu trong hàng này và chúng không dính gì đến $\mathrm{B_2}$. Nó không nói trong dao động kéo dãn có lẫn bao nhiêu phần uốn (@fig:wig-may-mix).

::: figure fig:wig-may-mix {fig=f7-08-same-row-may-mix width=1}
Ba đôi kiểu rung, tất cả thuộc hàng $\mathrm{A_1}$. Đối xứng cho phép cả ba đôi. Chỉ các lò xo và các khối lượng mới chọn lấy một đôi.
:::

Ở nước, phân tử chọn rất dễ. Hai nhịp cách nhau xa, 1595 và 3657, và những kiểu có nhịp cách xa nhau như thế thì trộn với nhau rất ít. Vậy một kiểu gần như thuần uốn và kiểu kia gần như thuần kéo dãn. Ở một phân tử như $\ce{SF6}$, nơi hai $\mathrm{T_{1u}}$ nằm ở 616 và 948 cm⁻¹, "kéo dãn" và "uốn" chỉ là tên gọi cho phần nào nhiều hơn.

## Hai dao động kéo dãn ở gần nhau {#sec:wig-close-pair}

Nước có hai dao động kéo dãn ở 3657 và 3756 cm⁻¹. Ít nhất ta có nói được vì sao chúng gần nhau như vậy, và cái nào thấp hơn không? Được, nhưng không phải nhờ đối xứng. Ta cần các lò xo của Tập F1.

::: example ex:wig-two-close-stretches (Dao động kéo dãn nào của nước cao hơn?)
*Một mô hình đơn giản.* Hai lò xo bằng nhau cho hai liên kết, ngoài ra không có gì. Cho $a$ là góc ở nguyên tử oxygen. Tập F1 đã làm bài này cho một phân tử thẳng (@sec:eig-co2). Với một phân tử gấp khúc, cũng cách làm ấy cho tỉ số của hai tần số:
$$ \frac{\nu(\mathrm{B_2})}{\nu(\mathrm{A_1})} = \sqrt{\frac{1/m_\mathrm{H} + (1 - \cos a)/m_\mathrm{O}}{1/m_\mathrm{H} + (1 + \cos a)/m_\mathrm{O}}} . $$
*Thử lại.* Khi $a = 180°$, cosin bằng −1, và tỉ số là $\sqrt{1 + 2m_\mathrm{H}/m_\mathrm{O}}$. Đó là công thức của F1 cho ba nguyên tử trên một đường thẳng.

*Nước.* Với $a = 104{,}48°$, $m_\mathrm{H} = 1{,}008$ và $m_\mathrm{O} = 15{,}995$, tỉ số là 1,015.

*Phép đo:* $3756/3657 = 1{,}027$.

*Ta học được gì?* Thứ tự thì đúng: $\mathrm{B_2}$ cao hơn. Lí do nằm ở cái góc. Nó lớn hơn 90°, nên khi một nguyên tử hydrogen đi ra và nguyên tử kia đi vào, nguyên tử oxygen di chuyển dọc theo các liên kết nhiều hơn là khi cả hai cùng đi ra. Nó giúp kéo một tay. Độ lớn thì chỉ đúng một nửa. Vậy hai liên kết có cảm thấy nhau, theo một cách mà hai lò xo của ta không biết.

*Đối xứng đã làm gì?* Nó cho biết có hai kiểu và hai kiểu ấy không trộn với nhau được. Nó không nói kiểu nào cao hơn.
:::

Nguyên tử oxygen nặng và hầu như không nhúc nhích, nên hai liên kết ít nghe thấy nhau. Vì vậy hai dao động kéo dãn của nước ở gần nhau, còn của carbon dioxide thì cách xa nhau: ở đó nguyên tử ở giữa là nguyên tử *nhẹ hơn*. Điều này cũng cho biết khi nào nói "dải O-H" là hợp lẽ. Một nguyên tử nhẹ gắn vào một nguyên tử nặng thì rung gần như một mình, và dải của nó nằm gần như cùng một chỗ trong nhiều phân tử. Ngày nào các nhà hoá học cũng dùng điều đó để nhận ra các phần của một phân tử chưa biết.

## Nhiều dải hơn phép đếm {#sec:wig-more-bands}

Còn một lời cảnh báo nữa, cho ngày bạn cầm trong tay một phổ thật. Phép đếm cho số nhịp *đơn*. Một phổ có thể cho thấy nhiều chỗ hơn thế. Một dao động có thể nhận hai phần cùng một lúc, hoặc cùng một ánh sáng lay hai dao động, và khi đó hiện ra những dải yếu ở khoảng gấp đôi hay ở khoảng bằng tổng. Tập F1 đã cho thấy một trường hợp mà vị khách như thế chẳng yếu chút nào (@sec:eig-fermi). Và một phổ cũng có thể cho thấy ít chỗ hơn, vì có những dao động không lấy ánh sáng. Vậy khi dùng chương này, hãy theo quy tắc sau: phép đếm cho bạn biết *có* bao nhiêu dao động. Nó không cho bạn biết bạn sẽ *thấy* bao nhiêu vạch.

| Bạn muốn biết | Ai cho bạn biết |
| ---------------------------- | ------------------------------------ |
| có bao nhiêu dao động, ở những hàng nào, những dao động nào chung nhau một chỗ | chương này |
| dao động nào lấy ánh sáng hồng ngoại, dao động nào hiện ra trong ánh sáng Raman | Chương 9 |
| ở chỗ nào, với ba khối lượng và hai lò xo | Tập F1, Chương 9 |
| ở chỗ nào, với một phân tử thật; các vạch bên cạnh dải có nghĩa gì | Tập P5 |
| ở chỗ nào, tính ra mà không cần đo | Tập Q2 |

: Tìm các câu trả lời tiếp theo ở đâu.

::: check chk:wig-not-said
1. Hydrogen sulfide có cùng nhóm với nước. Không tra cứu gì, bạn biết được gì về phổ của nó, và không biết gì?
2. Với sulfur dioxide, $\ce{SO2}$, có người tìm thấy hai dao động kéo dãn và nói: "Đối xứng cho ta biết $\mathrm{B_2}$ cao hơn." Câu ấy sai ở đâu?
3. Giả sử một phổ của hơi nước cho thấy một dải yếu gần 5350 cm⁻¹. Có phải sửa lại phép đếm không? Trước hết hãy nhìn ba con số của nước.
:::
