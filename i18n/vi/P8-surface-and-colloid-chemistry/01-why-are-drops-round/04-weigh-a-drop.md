---
title: Cân một giọt nước
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/04-weigh-a-drop.md
source_hash: 05f727cf
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đo lực kéo của một bề mặt mà không cần khung, không cần màng? Hãy để một cái vòi làm việc đó. Nước lớn dần ở đầu ống, treo ở đấy, rồi bất ngờ rơi. Bề mặt giữ giọt nước cho đến khi trọng lượng thắng. Vậy khối lượng của giọt phải nói cho ta điều gì đó về sức căng. Quả có thế, nhưng không giống điều người ta nghĩ lúc đầu.

## Giọt nước buông ra {#sec:dro-the-drop-lets-go}

::: figure fig:dro-drop-lets-go {fig=p8-01-drop-lets-go width=1}
Năm thời điểm ở đầu một cái ống. Giọt lớn dần, có một cái cổ, rồi cổ đứt. Một giọt nhỏ rơi theo giọt lớn. Vẽ tay.
:::

@fig:dro-drop-lets-go có hai phần, một phần chậm và một phần nhanh. Trong ba hình đầu, giọt nước treo yên. Bạn có khoá nước lại thì cũng không có gì xảy ra. Rồi đến một thể tích hơi quá lớn. Từ đó trở đi không ai cần cho thêm nước nữa. Giọt tự kéo dài cái cổ của mình, và bề mặt quanh cổ thắt nó lại.

Ý nghĩ đầu tiên rất đơn giản. Bề mặt của nước bám thành một vòng quanh đầu ống. Vòng ấy dài $2\pi r$, trong đó $r$ là bán kính ngoài nếu nước làm ướt đầu ống. Lực kéo lớn nhất mà vòng ấy có thể cho là $2\pi r\gamma$. Khi trọng lượng lớn bằng lực kéo ấy thì giọt rơi:

$$ m_\text{ideal}\,g = 2\pi r\gamma. $$ {#eq:dro-ideal-drop}

(Chỉ số ideal nghĩa là lí tưởng.) Tập P1, Chương 14 đã dùng công thức này cho một cái ống 2 mm và được 0,092 g. Bây giờ hãy đặt một giọt thật lên cân. Nó nặng khoảng 0,06 g. Thiếu mất một phần ba. Phần ấy ở đâu?

## Nhiều nước ở lại {#sec:dro-half-stays-behind}

::: figure fig:dro-half-stays-behind {fig=p8-01-half-stays-behind width=1}
Khoảnh khắc cuối trước khi rơi. Đường nét đứt là chỗ cái cổ sẽ đứt. Phần nước phía trên đường ấy ở lại với ống.
:::

Ý nghĩ đầu tiên sai ở hai chỗ, và @fig:dro-half-stays-behind cho thấy chỗ sai lớn hơn. Giọt không đứt ở đầu ống. Nó đứt ở cổ, mà cổ thì nằm thấp hơn. Toàn bộ nước giữa ống và cổ ở lại. Cái cân không bao giờ thấy phần nước ấy.

Chỗ sai kia nằm bên trong. Nước trong giọt chịu một áp suất nhỏ, vì bề mặt của nó cong và ép nó lại (Chương 2). Ở đầu ống, áp suất này đẩy phần nước phía dưới xuống. Vì thế nó giúp cho trọng lượng, và giọt rơi sớm hơn điều @eq:dro-ideal-drop nói. Huân tước Rayleigh viết rằng công thức đơn giản ấy "ít có căn cứ" [@maxwell1911]. Giả sử giọt là một cột thẳng đứng ngay dưới ống, thì chỉ riêng áp suất ấy đã lấy mất một nửa lực kéo.

Không ai tính được con số đúng bằng bút chì, vì đoạn cuối câu chuyện là một chuyển động nhanh. Vì vậy Rayleigh đem cân các giọt rơi từ những ống đủ cỡ. Dưới đây là các con số của ông, viết thành phần $f$ của khối lượng lí tưởng thật sự rơi xuống.

| $\gamma/(\rho g r^2)$ | bán kính với nước, mm | phần $f$ |
| ---------------------- | ---------------------- | ---------------------- |
| 2,58 | 1,7 | 0,66 |
| 1,16 | 2,5 | 0,63 |
| 0,708 | 3,2 | 0,60 |
| 0,441 | 4,1 | 0,59 |
| 0,277 | 5,2 | 0,60 |
| 0,220 | 5,8 | 0,62 |
| 0,169 | 6,6 | 0,65 |

Table: Phần của khối lượng lí tưởng thật sự rơi xuống. Tính từ bảng của Rayleigh trong [@maxwell1911]. Cột thứ nhất là $(l_\mathrm{c}/r)^2$. Cột thứ hai dành cho nước ở 25 °C.

Cột thứ nhất lại chứa độ dài mao dẫn. Một cái ống chỉ là hẹp hay rộng khi bạn so nó với $l_\mathrm{c}$. Và hãy nhìn cột cuối. Ống rộng ra gấp bốn lần mà phần $f$ vẫn ở giữa 0,59 và 0,66. Đó là một điều may, và có một định luật sống nhờ nó.

::: law law:dro-tate (Các giọt từ cùng một ống)
Những giọt rơi chậm từ đầu một cái ống bán kính $r$ có trọng lượng
$$ m\,g = 2\pi r\gamma\,f. $$ {#eq:dro-tate}
Với các ống từ khoảng $0{,}6\,l_\mathrm{c}$ đến $2{,}4\,l_\mathrm{c}$, phần $f$ nằm giữa 0,59 và 0,66. Vì vậy, với cùng một ống, khối lượng giọt của hai chất lỏng tỉ lệ gần đúng như sức căng của chúng:
$$ \frac{m_1}{m_2} \approx \frac{\gamma_1}{\gamma_2}. $$ {#eq:dro-tate-ratio}
:::

Năm 1864, Thomas Tate tìm ra rằng trọng lượng giọt đi theo bề rộng của ống. Ông để cho mỗi giọt ít nhất 40 giây để hình thành [@maxwell1911]. Sự kiên nhẫn ấy là một phần của định luật. Một giọt được bơm nhanh thì vẫn nhận thêm nước trong lúc cổ của nó đang đứt, nên nó quá nặng.

::: example ex:dro-tate (Một giọt từ một cái ống rộng)
Nước ở 25 °C nhỏ chậm từ một cái ống có bán kính ngoài 2,00 mm. Một giọt nặng bao nhiêu?

*Lí tưởng.* $m = 2\pi r\gamma/g = 2\pi\times\qty{2.00e-3}{m}\times\qty{0.0720}{N/m}/(\qty{9.81}{m/s^2}) = \qty{9.22e-5}{kg} = \qty{92}{mg}$.

*Phần rơi xuống.* $\gamma/(\rho g r^2) = (2{,}71/2{,}00)^2 = 1{,}84$. Số này nằm giữa hai hàng đầu của bảng, vào khoảng chính giữa, nên $f\approx0{,}64$.

*Thực tế.* $0{,}64\times\qty{92}{mg} = \qty{59}{mg}$. Đó là 0,059 mL, và mười bảy giọt như thế làm thành một mililít.
:::

## Cân hai lần tốt hơn cân một lần {#sec:dro-two-weights}

Giả sử bạn muốn biết sức căng của một chất lỏng lạ. Nếu cân một lần, bạn cần bán kính của ống, phần $f$ và một cái cân tốt. Mỗi thứ trong ba thứ ấy mang theo sai số riêng. Nếu cân hai lần với cùng một ống, một lần chất lỏng ấy và một lần nước, thì @eq:dro-tate-ratio không cần độ dài nào cả. Bán kính biến mất. Phần $f$ cũng biến mất, gần như vậy. Ngay cả một sai số của cân, nếu nó là một thừa số không đổi, cũng biến mất.

::: figure fig:dro-weight-gives-tension {fig=p8-01-weight-gives-tension width=1}
Khối lượng của một giọt rơi chậm theo sức căng của chất lỏng, với ba cái ống. Các đường được tính với phần $f$ của Rayleigh, cho những chất lỏng có khối lượng riêng bằng nước. Đường nào cũng gần như thẳng và hướng về 0.
:::

Các đường trong @fig:dro-weight-gives-tension cho thấy cả cái mẹo lẫn cái giá của nó. Đường nào cũng gần như thẳng, nên tỉ số của hai khối lượng gần bằng tỉ số của hai sức căng. "Gần" ở đây nghĩa là lệch vài phần trăm, vì $f$ thay đổi chút ít khi $\gamma$ và $\rho$ thay đổi. Nếu cần chính xác hơn, bạn tra $f$ và chỉnh lại.

Đây là một thói quen đáng học: *hãy đo một tỉ số khi có một thừa số chưa biết giống nhau ở cả hai lần đo*. Bài thực hành với năm mươi giọt nước sống nhờ nó (@sec:dro-fifty-drops).

## Một bức ảnh thay cho cái cân {#sec:dro-a-picture}

Ngày nay phần lớn các phòng thí nghiệm không đợi giọt rơi. Họ chụp ảnh giọt trong lúc nó còn treo. Đường viền của nó là một cuộc giằng co giữa bề mặt và trọng lượng, giống như trong @fig:dro-round-to-flat, nhưng lần này trọng lượng kéo giọt dài ra. Bề mặt mạnh thì giọt treo như một quả cầu. Bề mặt yếu thì nó treo như một quả lê. Một chương trình vẽ đường viền cho nhiều giá trị của $l_\mathrm{c}$ và giữ lại giá trị khớp nhất. Từ $l_\mathrm{c}$ và các khối lượng riêng, nó tính ra $\gamma$.

Cách này có hai điều lợi. Cùng một giọt có thể đo đi đo lại nhiều lần, nên ta theo dõi được sức căng thay đổi ra sao khi có chất nào đó từ trong chất lỏng đi ra bề mặt. Và cái cổ bị đứt cùng phần $f$ chưa biết của nó không còn nữa. Cũng có một điều thiệt. Chương trình cần biết kích thước thật của bức ảnh. Sai 1 phần trăm về độ dài thì sai 2 phần trăm về sức căng, vì $\gamma = \rho g l_\mathrm{c}^2$ chứa bình phương của độ dài. Bạn sẽ gặp cả hai điều trong số liệu của @sec:dro-hanging-drops.

::: check chk:weigh-a-drop
1. Hãy nêu hai lí do khiến một giọt thật nặng ít hơn $2\pi r\gamma/g$.
2. Những giọt nước xà phòng rơi từ một cái ống nặng 26 mg. Những giọt nước sạch từ chính cái ống ấy nặng 74 mg. Sức căng của nước là 72 mN/m. Sức căng của nước xà phòng vào khoảng bao nhiêu?
3. Một người nấu ăn đếm 20 giọt nước cho một mililít. Từ chính cái ống ấy, 20 giọt dầu ăn có làm thành một mililít không?
4. Bạn để các giọt rơi nhanh gấp năm lần. Khối lượng bạn cân được lệch về phía nào?
:::
