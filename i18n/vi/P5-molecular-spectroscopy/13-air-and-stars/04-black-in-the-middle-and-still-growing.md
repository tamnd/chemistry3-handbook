---
title: Đen ở giữa mà vẫn lớn thêm
source: content/P5-molecular-spectroscopy/13-air-and-stars/04-black-in-the-middle-and-still-growing.md
source_hash: 37132f62
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một lời phản đối đáng nghe {#sec:sky-good-objection}

"Ở giữa dải, không ánh sáng nào của mặt đất đi qua được. Một ô cửa sổ đã đen thì sơn thêm lớp nữa cũng không đen hơn. Vậy thêm carbon dioxide chẳng làm được gì."

Hãy coi trọng lời phản đối này, vì câu đầu tiên của nó là đúng. Trong mô hình của chúng tôi, ở giữa dải độ sâu quang học của toàn bộ không khí là khoảng 1100. Không chút ánh sáng nào của mặt đất đến nơi. Và ở Chương 10 bạn đã thấy một vạch đen ở giữa, thêm khí cũng không sâu hơn.

Nhưng bạn cũng đã thấy vạch ấy làm gì thay vào đó. Nó rộng ra.

## Đôi cánh dốc đều {#sec:sky-wings}

Ở cách điểm giữa một quãng, dải mạnh đến đâu? Muốn có câu trả lời, người ta làm trơn hàng nghìn vạch của dao động uốn. Độ mạnh giảm về cả hai phía, và nó giảm theo một cách đơn giản: *cứ mỗi bước 8 cm⁻¹ nó còn một nửa* [@jeevanjee2020]. Ở tám bước, tức là cách điểm giữa 64 cm⁻¹, nó yếu hơn 256 lần. Trên một thang chia theo những thừa số đều nhau, đó là một cái lều có hai mái thẳng (@fig:sky-wings).

::: figure fig:sky-wings {fig=p5-13-wings-that-fall-evenly width=1}
Độ sâu quang học của toàn bộ không khí cho dao động uốn của carbon dioxide, đã làm trơn, với 420 ppm. Một vạch chia của thang đứng là một thừa số mười. Ở chỗ cái lều cao hơn vạch số một, mặt đất bị che. Tính ra với các con số của mô hình nhỏ của chúng tôi [@jeevanjee2020].
:::

Vì sao lại đều? Một vạch nằm xa điểm giữa thuộc về một phân tử quay nhanh, hoặc một phân tử đã uốn sẵn trước khi ánh sáng đến. Những phân tử như vậy hiếm trong không khí lạnh, và thừa số Boltzmann làm chúng hiếm đi theo những thừa số đều nhau cho những bậc năng lượng đều nhau. Dải thật gồ ghề hơn một cái lều. Nó có các dải phụ và các chỗ trống giữa các vạch, nhưng tính trung bình thì hai mái là thẳng.

Bây giờ hãy tăng chất khí lên gấp đôi. Mọi độ sâu quang học đều lớn gấp đôi. Trên một thang chia theo thừa số, cả cái lều dời lên cùng một mẩu nhỏ, và *chân của nó dời ra ngoài, mỗi bên 8 cm⁻¹*. Gấp đôi lần nữa, và chúng lại dời thêm 8 (@fig:sky-each-doubling).

::: law law:sky-wings-and-logarithm (Đôi cánh và logarit) {evidence=lab:sky-last-stop lean="none: phần dẫn ra nằm trong bài"}
Khi độ mạnh của một dải giảm theo những thừa số đều nhau cho những bước đều nhau tính từ điểm giữa, thì phần đen của nó lớn thêm cùng một mẩu cho mỗi lần chất khí tăng gấp đôi. Nếu độ mạnh giảm còn $1/\mathrm{e}$ trong khoảng $\ell$, thì mép nằm ở
$$ \Delta_\text{mép} = \ell\,\ln\tau_0 , $$ {#eq:sky-edge}
trong đó $\tau_0$ là độ sâu quang học của toàn bộ không khí ở giữa dải.
:::

::: derivation der:sky-logarithm (Từ đôi cánh đều đến một logarit) {lean="none: giải một phương trình có một hàm mũ"}
Ở cách điểm giữa $\Delta$, toàn bộ không khí có độ sâu quang học $\tau_0\,\mathrm{e}^{-\Delta/\ell}$. Mép là chỗ số này bằng một:
$$ \tau_0\,\mathrm{e}^{-\Delta/\ell} = 1, \quad\text{vậy}\quad \Delta = \ell\ln\tau_0 . $$
$\tau_0$ tăng cùng nhịp với lượng chất khí. Hãy đặt $2\tau_0$ vào chỗ của nó:
$$ \ell\ln(2\tau_0) = \ell\ln\tau_0 + \ell\ln2 . $$ {#eq:sky-doubling}
Mẩu mới là $\ell\ln2$, và trong đó không còn lượng khí cũ nữa. Với dao động uốn của carbon dioxide, $\ell$ là 11,5 cm⁻¹, và $\ell\ln2$ là 8,0.
:::

::: figure fig:sky-each-doubling {fig=p5-13-each-doubling-one-step width=1}
Mép của phần đen theo lượng carbon dioxide. Ở dưới, thang thường: đường cong thoải dần. Ở trên, thang chia theo số lần gấp đôi: đó là một đường thẳng. Tính ra từ @eq:sky-edge.
:::

Logarit này từ đâu đến? Không phải từ khí hậu và cũng không phải từ một phép làm khớp. Nó đến từ hình dạng của đôi cánh. Một chất khí có đôi cánh khác thì có định luật khác. Còn một chất khí ít đến mức $\tau_0$ nhỏ hơn một nhiều thì chẳng có phần đen nào. Ở đó khí gấp đôi thì lấy ánh sáng gấp đôi. Đây là một lí do vì sao một chất khí hiếm có dải nằm trong cửa sổ lại đáng kể đến thế tính cho mỗi phân tử.

## Phần giữa cũng dời {#sec:sky-middle-moves}

Cho đến giờ chúng ta chỉ hỏi: có thấy mặt đất hay không? Nhưng bên trong phần đen, trạm cuối cũng dời. Hãy lấy mô hình nhỏ của chúng tôi và xem $\tau$ = 1 nằm ở đâu trong một ngày trung bình.

| Cách điểm giữa, tính bằng cm⁻¹ | 280 ppm | 420 ppm | 560 ppm |
| ---: | --- | --- | --- |
| 0 | 22,4 km; 219 K | 23,7 km; 220 K | 24,7 km; 221 K |
| 40 | 11,4 km; 217 K | 12,7 km; 217 K | 13,6 km; 217 K |
| 60 | 5,5 km; 253 K | 6,9 km; 243 K | 7,9 km; 237 K |
| 70 | 2,1 km; 274 K | 3,7 km; 264 K | 4,8 km; 257 K |
| 80 | mặt đất, 288 K | 0,2 km; 287 K | 1,4 km; 279 K |

Hãy đọc từng dòng từ trái sang phải. Ở *mọi nơi* trạm cuối đều leo lên. Trên hai sườn, từ 60 đến 80, nó leo vào không khí lạnh hơn, và ít ánh sáng rời đi hơn. Ở 40 nó leo qua không khí chỉ có một nhiệt độ, và không có gì thay đổi. Ở giữa nó leo trong không khí trên cao, nơi càng lên càng ấm, và có thêm *một chút* ánh sáng rời đi.

Vậy người có ô cửa sổ đen đã nói đúng về một mẩu của dải, từ khoảng 20 đến 40 cm⁻¹ ở mỗi bên. Ở đúng điểm giữa, tác dụng còn đi theo chiều ngược lại. Mọi điều đáng kể xảy ra trên hai sườn, và hai sườn thì tiếp tục dời (@fig:sky-change-amount).

::: figure fig:sky-change-amount {fig=p5-13-change-the-amount width=1 interactive=change-the-amount}
Nhiệt độ của trạm cuối quanh 667 cm⁻¹ trong một ngày trung bình, với 420 ppm. Trong hình động bạn chọn lượng khí: vết cắn không sâu thêm, nó rộng ra. Tính ra bằng một mô hình nhỏ chỉ có carbon dioxide, không có nước, không có ozone và không có mây.
:::

::: figure fig:sky-saturated {fig=p5-13-saturated-is-not-finished width=1}
Bên phải của vết cắn cho 280 và cho 560 ppm. Mẩu tô màu giữa hai đường cong là điều mà việc tăng gấp đôi làm thay đổi. Ở phần đáy phẳng thì không có mẩu nào. Tính ra bằng cùng mô hình ấy.
:::

Lời phản đối này hay gặp. Jean-Louis Dufresne và ba đồng nghiệp nói như vậy trong phần tóm tắt của một bài báo năm 2020, và họ gọi nó là sai. Họ cũng đã tính các phần: khoảng chín phần mười điều mà carbon dioxide tăng thêm gây ra ngày nay đến từ *độ cao* mà ánh sáng rời đi, và chỉ phần nhỏ còn lại đến từ ánh sáng trước kia còn được cho đi qua [@dufresne2020].

## Những điều chương này không nói {#sec:sky-belongs-to-e2}

Bây giờ bạn có một bề rộng tính bằng cm⁻¹, các độ cao và các nhiệt độ. Một mét vuông mất đi ít hơn bao nhiêu oát, mặt đất khi đó làm gì, nước và mây đáp lại ra sao, và con người có liên quan gì đến 420 ppm kia: đó là những câu hỏi khác, với dữ liệu khác và những chỗ không chắc chắn khác. Chương 6 của E2 đi qua từng câu một. Từ phân tử bạn có mắt xích đầu tiên của cả chuỗi, và đó là một mắt xích chắc. *Mỗi lần gấp đôi có tác dụng gần như nhau.* Bài báo của Romps và hai người khác đưa ra chính lí do này, trong tên bài và trong bài [@romps2022].

::: check chk:sky-half-or-double
@fig:sky-check-amount cho thấy vết cắn với ba lượng carbon dioxide, tính ra bằng cùng mô hình ấy. Đường cong B thuộc về 280 ppm.

1. Đường cong nào thuộc về lượng lớn nhất?
2. Mép của A và B cách nhau 8 cm⁻¹. A có bao nhiêu khí?
3. Mép của B và C cách nhau 16 cm⁻¹. C có bao nhiêu khí?
4. Có người nói: "Cả ba đều lạnh như nhau ở đáy, nên cả ba lượng khí đều làm như nhau." Bạn trả lời thế nào?
:::

::: figure fig:sky-check-amount {fig=p5-13-check-half-or-double width=1}
Cho @chk:sky-half-or-double. Nhiệt độ của trạm cuối ở bên phải của dải, với ba lượng khí.
:::
