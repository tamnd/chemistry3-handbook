---
title: Một dãy hộp
source: content/P7-electrochemistry/09-the-way-to-the-electrode/02-a-row-of-boxes.md
source_hash: 6f343557
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai nói được một hạt sẽ ở đâu sau một giây. Nó bị va từ mọi phía và nhảy lung tung. Vậy làm sao lại có một định luật cho cả đám? Hãy lấy một cây bút chì và một tờ giấy kẻ ô, và bạn sẽ tự tìm ra nó.

## Một quy tắc {#sec:way-one-rule}

Cắt chất lỏng cạnh kim loại thành những hộp mỏng, hộp nào cũng rộng như nhau. Thời gian cũng cho đi từng bước. Trong mỗi bước, hạt nào cũng nhảy sang hộp bên cạnh, và một đồng xu quyết định nó sang trái hay sang phải.

Sau một bước, trong hộp có gì? Những hạt ở đó lúc trước không còn hạt nào. Từ hộp bên trái, một nửa số hạt đã sang, và từ hộp bên phải cũng một nửa. Vậy
$$ \text{lượng mới} = \tfrac12\,(\text{hộp bên trái} + \text{hộp bên phải}). $$ {#eq:way-mean}
*Mỗi hộp trở thành trung bình của hai hộp bên cạnh.* Cả quy tắc chỉ có thế.

::: figure fig:way-three-boxes-one-rule {fig=p7-09-three-boxes-one-rule width=1}
Quy tắc trung bình. Một nửa của mỗi hộp bên cạnh nhảy vào hộp ở giữa. Khi mỗi hộp có nhiều hạt, sự may rủi của các đồng xu không đáng kể.
:::

Bây giờ đặt một kim loại ở đầu bên trái. Nó ăn mọi hạt chạm vào nó, nên hộp của nó mãi mãi là 0. Lúc đầu, mọi hộp khác đều đầy, và ta gọi lượng ấy là 1.

::: example ex:way-pencil-grid (Sáu bước với một cây bút chì)
Hộp của kim loại có 0 và mọi hộp khác có 1. Hãy đưa dãy hộp đi tới sáu bước. Chỗ dốc cạnh kim loại dốc bao nhiêu?

| bước | kim loại | hộp 1 | hộp 2 | hộp 3 | hộp 4 | hộp 5 | hộp 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0,5 | 1 | 1 | 1 | 1 | 1 |
| 2 | 0 | 0,5 | 0,75 | 1 | 1 | 1 | 1 |
| 3 | 0 | 0,375 | 0,75 | 0,875 | 1 | 1 | 1 |
| 4 | 0 | 0,375 | 0,625 | 0,875 | 0,938 | 1 | 1 |
| 5 | 0 | 0,313 | 0,625 | 0,781 | 0,938 | 0,969 | 1 |
| 6 | 0 | 0,313 | 0,547 | 0,781 | 0,875 | 0,969 | 0,984 |

*Xem một ô.* Ở bước 3, hộp 1 có hai hộp bên cạnh là 0 và 0,75, nên nó thành 0,375.

*Độ dốc.* Từ kim loại đến hộp 1, lượng tăng 0,313 sau sáu bước. Sau một bước, nó tăng 0,5. Vùng vơi rộng ra, và bờ của nó thoải dần.

*So sánh.* Định luật chính xác của mục sau cho độ tăng 0,326 ở lúc này. Bút chì được 0,959 của con số ấy, tức là thấp hơn 4 phần trăm.
:::

::: figure fig:way-walk-the-row {fig=p7-09-walk-the-row width=1 interactive=p7-walk-the-row}
Dãy hộp sau 0, 1, 4 và 16 bước. Trong hình động, bạn đi tới từng bước. Đường cong ở đó là định luật chính xác của mục sau. Kim loại ở bên trái thì ăn, và vùng vơi lan vào chất lỏng.
:::

Trong trò này, không hạt nào biết kim loại ở đâu. Không hạt nào cố ý đi đến đó. Vậy mà cả đám vẫn lấp chỗ trống, và lí do nằm ở một phép đếm: *từ một hộp đầy thì nhiều hạt nhảy ra hơn từ một hộp vơi.*

## Từ một phép đếm đến một định luật {#sec:way-count-to-law}

Hộp thì hợp với bút chì. Muốn có công thức, ta cần độ dốc. Từ cái này sang cái kia chỉ một quãng ngắn.

::: derivation der:way-two-laws (Hai định luật từ một phép đếm) {lean="none: một phép đếm ngắn trên các hộp, đã thử lại bằng bảng bút chì"}
*Đặt bài.* Một hộp rộng $h$, và một bước mất thời gian $\tau$. Nồng độ trong hộp là $c$, nên một hộp có mặt 1 m² chứa lượng $ch$.

*Một ranh giới.* Trong một bước, một nửa hộp bên trái nhảy sang phải qua ranh giới, và một nửa hộp bên phải nhảy sang trái. Lượng tổng cộng qua 1 m² trong một giây là
$$ J = \frac{h}{2\tau}\,(c_\mathrm{left} - c_\mathrm{right}). $$

*Đổi thành độ dốc.* Hai hộp cách nhau $h$, nên $c_\mathrm{right} - c_\mathrm{left} = h\,\frac{\partial c}{\partial x}$; ở đây "left" là trái và "right" là phải. Từ đó
$$ J = -\frac{h^2}{2\tau}\,\frac{\partial c}{\partial x}, \qquad D = \frac{h^2}{2\tau}. $$

*Hai ranh giới.* Một hộp đầy lên khi lượng vào ở ranh giới trái nhiều hơn lượng ra ở ranh giới phải. Với bề rộng $h$, điều đó là $h\,\frac{\partial c}{\partial t} = J_\mathrm{left} - J_\mathrm{right}$, nên
$$ \frac{\partial c}{\partial t} = -\frac{\partial J}{\partial x}. $$

*Gộp lại.* Đặt cái thứ nhất vào cái thứ hai:
$$ \frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2}. $$

*Thử lại.* Quy tắc trung bình cũng nói thế: mới trừ cũ là $\tfrac12(c_\mathrm{left} - 2c + c_\mathrm{right})$, và đó là một nửa của $h^2$ nhân đạo hàm bậc hai.
:::

Chữ ∂ tròn nói: chỉ thay đổi đại lượng này, còn đại lượng kia giữ yên. Khi đi dọc dãy hộp, ta nhìn ở một lúc; khi đi theo thời gian, ta nhìn ở một chỗ.

::: law law:way-fick-one (Định luật Fick thứ nhất) {lean="none: một định luật của tự nhiên, cho dung dịch loãng"}
Nơi nào nồng độ có độ dốc, nơi ấy có một dòng hạt đi xuống dốc:
$$ J = -D\,\frac{\partial c}{\partial x}. $$ {#eq:way-fick-one}
$D$ là hệ số khuếch tán, tính bằng m²/s. Định luật đúng cho một chất lỏng đứng yên, không có điện trường, và khi các hạt không quấy rầy nhau.
:::

::: law law:way-fick-two (Định luật Fick thứ hai) {lean="none: suy ra từ định luật thứ nhất và từ việc không có gì mất đi"}
Trong cùng những điều kiện ấy, và khi $D$ ở đâu cũng như nhau, mỗi chỗ thay đổi theo độ cong của đường nồng độ:
$$ \frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2}. $$ {#eq:way-fick-two}
:::

::: figure fig:way-count-to-derivative {fig=p7-09-count-to-derivative width=1}
Từ một phép đếm đến hai định luật. Đếm ở một ranh giới thì được dòng hạt. Đếm ở hai ranh giới thì được sự thay đổi của một hộp. Không cần thêm gì khác.
:::

Các hộp cũng cho một kích thước thật. Với $D = \qty{7e-10}{m^2/s}$ và mỗi bước một giây, bề rộng của một hộp là $h = \sqrt{2D\tau} = 37$ µm. Khi ấy, sáu bước bút chì là sáu giây ở cạnh một kim loại thật.

## Độ cong quyết định {#sec:way-bend}

Định luật thứ hai trông uyên bác, nhưng nó chỉ là quy tắc trung bình mặc áo khác. Ở mỗi chỗ, hãy hỏi: chỗ này cao hơn hay thấp hơn trung bình của hai bên?

- *Một chỗ lõm*, nơi đường cong uốn lên, nằm dưới mức trung bình. Nó đầy lên.
- *Một chỗ lồi*, nơi đường cong uốn xuống, nằm trên mức trung bình. Nó vơi đi.
- *Một đoạn dốc thẳng* thì đúng bằng trung bình. Ở đó không có gì thay đổi, dù lúc nào cũng có hạt chảy qua.

::: figure fig:way-curve-says-fill-or-empty {fig=p7-09-curve-says-fill-or-empty width=1}
Một đường nồng độ có chỗ lồi, đoạn thẳng và chỗ lõm. Các mũi tên cho biết nồng độ thay đổi ra sao, không phải các hạt đi về đâu.
:::

Hãy nhớ trường hợp thứ ba. Một dòng hạt không thay đổi theo thời gian thì cần một đường nồng độ thẳng. Ở @sec:way-ceiling, điều này cho ta giới hạn của một dòng điện.

::: figure fig:way-check-next-step {fig=p7-09-check-next-step width=1}
Cho câu 1. Một dãy hộp giữa hai kim loại. Cả hai đều ăn. Bạn điền hai hàng tiếp theo.
:::

::: check chk:a-row-of-boxes
1. Điền hai hàng trống của @fig:way-check-next-step.
2. Trong hàng 0; 0,2; 0,4; 0,6; 0,8, không hộp nào ở giữa còn thay đổi. Dãy hộp ấy có đang nghỉ không?
3. Dòng hạt trong @eq:way-fick-one có dấu trừ. Nói bằng lời thì dấu ấy có nghĩa gì?
4. Bạn làm các hộp hẹp đi một nửa. Với cùng chất lỏng ấy, một bước bây giờ dài bao lâu?
:::
