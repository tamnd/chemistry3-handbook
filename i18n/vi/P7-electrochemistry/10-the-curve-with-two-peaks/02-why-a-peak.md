---
title: Vì sao có một cái đỉnh
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/02-why-a-peak.md
source_hash: 48285dcc
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta lại lấy chất phản ứng của Chương 9. Nó cho đi một electron, có $c^* = 1$ mmol/L ở xa kim loại, và $D = \qty{7e-10}{m^2/s}$. Nó không phải là chất gì đặc biệt. Ta thêm hai giả định đơn giản. Sản phẩm tự đi nhanh như chất phản ứng. Và electron bước qua nhanh đến mức kim loại và phần chất lỏng chạm vào nó lúc nào cũng cân bằng.

## Điện thế đòi gì {#sec:duk-asks}

Khi cân bằng, phương trình Nernst đúng cho hai dạng ở kim loại. Nó cần một con số: điện thế mà tại đó kim loại đòi hai lượng bằng nhau.

::: definition def:duk-half-wave (Thế nửa sóng) {lean="none: một định nghĩa"}
*Thế nửa sóng* $E_{1/2}$ của một cặp tan là điện thế mà tại đó một nửa chất phản ứng ở kim loại đã phản ứng, nếu electron bước qua nhanh và cả hai dạng tự đi nhanh như nhau. Ở điện thế khác thì
$$ \frac{c_\mathrm{ox}}{c_\mathrm{red}} = \exp\Bigl(\frac{zF(E - E_{1/2})}{RT}\Bigr) \qquad\text{ở kim loại}. $$ {#eq:duk-ask}
:::

Nếu dạng này tự đi nhanh hơn dạng kia 10 phần trăm thì chỗ ấy chỉ dời đi khoảng 1 mV. Ta bỏ qua điều này.

Gọi $s$ là phần chất phản ứng ở kim loại đã phản ứng. Với $c_\mathrm{ox} = sc^*$ và $c_\mathrm{red} = (1 - s)c^*$, phương trình trở thành
$$ s = \frac{1}{1 + \mathrm{e}^{-zF(E - E_{1/2})/RT}}. $$ {#eq:duk-share}
Ở 100 mV dưới điểm giữa, kim loại đòi 2 phần trăm. Ở điểm giữa, nó đòi một nửa, và ở 100 mV trên điểm giữa, nó đòi 98 phần trăm. Toàn bộ sự thay đổi nằm trong khoảng một phần năm vôn. Trước đó, kim loại hầu như chẳng muốn gì. Sau đó, hầu như chẳng còn gì để muốn.

## Con đường cho gì {#sec:duk-gives}

Mỗi chất phản ứng đã phản ứng ở kim loại để lại một chỗ trống, và những hạt mới phải tự đi vào. Dòng hạt bằng $D$ nhân với độ dốc của nồng độ ở kim loại. Như ở Chương 9, ta viết độ dốc thành một phần thiếu chia cho một độ dài:
$$ j = \frac{zFDc^*s}{\delta}. $$ {#eq:duk-lack-over-length}
Phần thiếu là $sc^*$. Độ dài $\delta$ là chỗ tiếp tuyến kẻ ở kim loại chạm đến nồng độ đầy đủ.

Bây giờ cả hai thay đổi cùng một lúc. Khi điện thế leo lên, phần thiếu $s$ tăng, và điều này làm dòng điện lớn hơn. Nhưng vùng vơi cũng ăn sâu thêm vào chất lỏng, $\delta$ tăng, và điều này làm dòng điện nhỏ đi. Bên nào thắng?

::: figure fig:duk-ask-and-give {fig=p7-10-ask-and-give width=1}
Phần thiếu ở kim loại leo từ 0 lên 1 rồi không leo thêm được nữa. Một chia cho độ dài thì giảm suốt. Dòng điện là tích của hai thứ. Đỉnh của nó nằm ở chỗ thứ nhất không còn bù nổi cho thứ hai. Tính ở 0,1 V/s.
:::

Lúc đầu, phần thiếu thắng. Từ −200 đến −150 mV, nó tăng gấp bảy, còn độ dài hầu như không đổi. Rồi kim loại cạn dần. Khi ba phần tư chất phản ứng ở kim loại đã hết, phần thiếu chỉ còn tăng thêm được nhiều nhất là một phần ba, nhưng độ dài thì không có giới hạn. Từ đó độ dài thắng, và dòng điện giảm.

*Đó là cái đỉnh.* Nó không phải là một điện thế đặc biệt mà phản ứng ưa thích. Nó là khoảnh khắc kim loại gần như đã cạn và con đường trở nên dài.

::: figure fig:duk-five-points-five-profiles {fig=p7-10-five-points-five-profiles width=1}
Năm khoảnh khắc của lần quét. Trên: chỗ của chúng trên đường cong. Dưới: chất phản ứng cạnh kim loại vào mỗi lúc ấy, cùng với tiếp tuyến ở kim loại. Điểm 4 và điểm 5 nằm trên lượt về. Tính ở 0,1 V/s.
:::

::: example ex:duk-layer-at-the-peak (Ở đỉnh, lớp dày bao nhiêu?)
Một lần quét bắt đầu trước điểm giữa 200 mV, với 0,1 V/s. Khi nào thì đến đỉnh? Lúc ấy lớp dày bao nhiêu?

*Khi nào.* Với một cặp nhanh có một electron, đỉnh nằm quá điểm giữa 28,5 mV; @sec:duk-two-marks cho biết vì sao. Vậy quãng phải đi là 228,5 mV, và mất 2,3 s.

*Đoán lần đầu.* Trong thời gian ấy, một hạt tự đi được khoảng $\sqrt{Dt} = \sqrt{7\times10^{-10}\times2{,}3} = 4{,}0\times10^{-5}$ m, tức là 40 µm.

*Từ dòng điện.* Đỉnh có 0,225 mA/cm², tức là $\qty{2.25}{A/m^2}$. @eq:duk-share với 28,5 mV cho $s = 0{,}75$. Vậy
$$ \delta = \frac{zFDc^*s}{j} = \frac{\qty{96485}{}\times7\times10^{-10}\times1\times\qty{0.75}{}}{\qty{2.25}{}} = \qty{2.3}{}\times10^{-5}\ \text{m} = 23\ \text{µm}. $$

*So sánh.* Lớp mỏng hơn con số đoán. Phần lớn chỗ thiếu mới hình thành trong nửa giây cuối chứ không phải lúc bắt đầu quét.
:::

Đây là vài khoảnh khắc của cùng lần quét ấy, tính từng bước:

| quá điểm giữa, mV | thời gian, s | phần đã phản ứng ở kim loại | độ dài $\delta$, µm | mật độ dòng điện, µA/cm² |
| ------ | ------ | ------ | ------ | ------ |
| −100 | 1,0 | 0,02 | 14 | 10 |
| −50 | 1,5 | 0,13 | 14 | 60 |
| 0 | 2,0 | 0,50 | 18 | 191 |
| 28,5 | 2,3 | 0,75 | 23 | 225 |
| 50 | 2,5 | 0,88 | 28 | 212 |
| 100 | 3,0 | 0,98 | 42 | 157 |
| 200 | 4,0 | 1,00 | 64 | 105 |

Hãy nhìn ba hàng cuối. Kim loại đã cạn, hoặc gần cạn. Thêm vôn cũng chẳng được gì. Điều vẫn còn diễn ra là định luật của Chương 9: dòng điện giảm vì lớp dày lên. Cái đuôi của con vịt là một đường cong Cottrell.

::: figure fig:duk-walk-the-duck {fig=p7-10-walk-the-duck width=1 interactive=p7-walk-the-duck}
Một điểm trên đường cong, và chất lỏng cạnh kim loại vào cùng lúc ấy. Trong hình động, bạn đưa điểm ấy đi suốt lần quét, cả đi lẫn về.
:::

::: figure fig:duk-three-views-peak {fig=p7-10-three-views-peak width=1}
Khoảnh khắc của đỉnh trong ba cách nhìn. Bạn thấy một cái đĩa nhỏ trong chất lỏng, và dường như chẳng có gì xảy ra. Các hạt: gần kim loại, phần lớn chất phản ứng đã thành sản phẩm, còn ở xa hơn thì chúng vẫn nguyên. Kí hiệu: một vạch dốc từ kim loại lên đến nồng độ đầy đủ. Không đúng tỉ lệ.
:::

## Lượt về có trí nhớ {#sec:duk-way-back}

Lúc quay đầu, kim loại đã cạn, và một đám sản phẩm đứng cạnh nó. Đám ấy sinh ra trong những giây vừa qua và chưa đi xa: chỉ vài chục micrômét.

Bây giờ điện thế giảm. Trong một lúc, kim loại vẫn đòi "tất cả", và dòng điện cứ giảm như chưa có gì xảy ra. Rồi kim loại bắt đầu muốn lấy lại chất phản ứng. Nhưng ở đây dạng chất phản ứng thì hiếm, còn sản phẩm thì nhiều. Vậy là sản phẩm ở kim loại nhận electron, và dòng điện đổi dấu.

::: figure fig:duk-way-back {fig=p7-10-way-back width=1}
Bên trái: lúc quay đầu. Kim loại đã làm ra sản phẩm, và chúng còn ở gần. Bên phải: đỉnh thứ hai. Kim loại đổi sản phẩm trở lại thành chất phản ứng, còn những sản phẩm ở xa hơn chưa biết gì về điều ấy. Số hạt do chúng tôi đặt ra.
:::

Đỉnh thứ hai có cùng lí do với đỉnh thứ nhất. Gần điểm giữa, kim loại đổi những gì đứng cạnh nó. Rồi sản phẩm ở kim loại cạn dần, và sản phẩm mới phải đến từ nơi mỗi lúc một xa. Dòng điện lại nhỏ đi.

Hãy để ý chỗ dòng điện đi qua 0. Trong lần quét của chúng ta, điều này xảy ra ở 42 mV *trên* điểm giữa, 5,6 s sau lúc bắt đầu. Lúc ấy kim loại vẫn còn 84 phần trăm sản phẩm bên cạnh. Dòng điện bằng 0 không có nghĩa là chưa có gì xảy ra, cũng không có nghĩa là kim loại đang nghỉ. Nó có nghĩa là trong một khoảnh khắc, độ dốc ở kim loại bằng 0.

Còn những sản phẩm đã tự đi xa? Lượt về không lấy lại được chúng. Trong lần quét của chúng ta, tính đến lúc cuối, điện tích trở về chỉ bằng khoảng 40 phần trăm tổng điện tích đã ra đi. Phần còn lại vẫn ở trong chất lỏng và đang lan ra.

## Khuấy lên, và con vịt biến mất {#sec:duk-stirred}

Nếu đỉnh sinh ra từ một lớp dày lên, thì một lớp không dày lên được sẽ không cho đỉnh nào. Đó là một dự đoán rõ ràng, và một cái đĩa quay kiểm tra được nó.

::: figure fig:duk-no-peak-when-stirred {fig=p7-10-no-peak-when-stirred width=1}
Cùng một cặp, cùng một lần quét chậm 0,01 V/s. Nét đứt: chất lỏng đứng yên. Nét liền: một cái đĩa quay 900 vòng trong một phút. Động cơ giữ lớp dày 14 µm, và đường cong trở thành một bậc thang, lượt về đi đúng vết cũ. Hình tính ra.
:::

Giữa bậc thang nằm ở $E_{1/2}$, nơi dòng điện bằng một nửa dòng giới hạn. Cái tên "nửa sóng" từ đó mà ra. Lượt về nằm trên lượt đi, vì dòng chảy mang sản phẩm đi mất và lớp không có quá khứ.

Muốn thế, phải quét chậm. Lớp dày 14 µm tự thay mới trong khoảng $\delta^2/D = 0{,}3$ s. Ở 0,01 V/s, điện thế cần 2,6 s để đi hết 26 mV, quãng làm thay đổi nhiều ở kim loại. Nếu bạn quét nhanh gấp mười thì động cơ chỉ vừa kịp theo.

::: figure fig:duk-check-what-is-near {fig=p7-10-check-what-is-near width=1}
Cho câu 1. Bốn chỗ trên đường cong, và bốn hình vẽ chất phản ứng cạnh kim loại.
:::

::: check chk:why-a-peak
1. Trong @fig:duk-check-what-is-near, hình nào đi với chỗ nào?
2. Ở 200 mV quá điểm giữa, có người giữ nguyên điện thế và không quay đầu. Dòng điện đi tiếp thế nào?
3. Trong bảng, độ dài $\delta$ ở −100 và ở −50 mV gần như bằng nhau, nhưng dòng điện tăng gấp sáu. Trong hai thứ của @eq:duk-lack-over-length, thứ nào làm ra điều ấy?
4. Một người bạn nói: "Sau đỉnh, điện thế quá cao cho phản ứng." Hãy trả lời bạn ấy bằng các con số ở ba hàng cuối của bảng.
:::
