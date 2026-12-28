---
title: Khi chất khí bay đi
source: content/I3-organometallic-chemistry/13-exchange-of-partners/04-when-the-gas-leaves.md
source_hash: 26027338
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao propene lại biến thành ethene và but-2-ene? Hai liên kết đôi đi vào, hai đi ra. Các liên kết đơn vẫn như cũ. Không có gì tốt lên nhiều. Vậy cái gì đẩy?

## Chỉ là phép đếm {#sec:mts-only-counting}

Hầu như không có gì đẩy. Khi các nửa không bận tâm mình ở đâu, hỗn hợp đi đến nơi mà sự ngẫu nhiên đặt nó, và ở yên đó.

::: example ex:mts-half-of-the-propene (Một nửa lượng propene)
*Câu hỏi.* Propene đổi các nửa của mình cho đến khi không còn gì thay đổi. Còn lại bao nhiêu?

*Các nửa.* Mỗi propene mang đến một nửa $\ce{=CH2}$ và một nửa $\ce{=CH-CH3}$. Vậy hai loại có nhiều như nhau. Hãy hình dung chúng như những tấm thẻ trong một cái túi, từ đó người ta rút ra từng đôi. Bốn trường hợp ngang nhau là các trường hợp của @prop:mts-one-two-one:

- hai $\ce{=CH2}$: ethene, $\tfrac14$;
- mỗi loại một: propene, $\tfrac12$;
- hai $\ce{=CH-CH3}$: but-2-ene, $\tfrac14$.

*Còn lại một nửa lượng propene.*

*Hằng số.* Với $\ce{2 C3H6 <=> C2H4 + C4H8}$
$$K = \frac{\tfrac14 \times \tfrac14}{\left(\tfrac12\right)^2} = \frac14.$$

*Chỗ nó dừng lại.* But-2-ene có hai dạng, và một liên kết đôi mang hai bạn ghép thì bền hơn một chút so với liên kết đôi trong propene. Vậy hằng số thật không đúng bằng ¼, và nó phụ thuộc vào nhiệt độ. Con số này là điều mà phép đếm thuần tuý cho.
:::

$K = \tfrac14$ là một điều nhỏ có hệ quả lớn. Năng lượng tự do của sự thay đổi là $RT\ln 4$, khoảng 3,4 kJ/mol ở 25 °C, và tất cả là trật tự và hỗn loạn. Trong đó không có năng lượng của liên kết nào. Một phản ứng dựa vào một thứ ít ỏi như thế thì có thể đẩy theo cả hai chiều bằng một ngón tay.

## Hai alkene trong một cái túi {#sec:mts-two-in-a-bag}

Bây giờ hãy lấy hai alkene, mỗi chất có hai nửa giống nhau, ví dụ ethene và but-2-ene. Sản phẩm lai của chúng là propene. Bạn được bao nhiêu thì tuỳ bạn trộn chúng thế nào.

Gọi phần của $\ce{=CH2}$ trong tất cả các nửa là $f$. Hai nửa rút ra một cách ngẫu nhiên sẽ gồm mỗi loại một nửa với xác suất
$$2f(1-f).$$ {#eq:mts-mixed}

::: figure fig:mts-mixture {fig=i3-13-mixture-of-halves width=1}
Phần của ba alkene khi hai chất trong số đó được trộn với nhau và đổi cho đến cùng. Mọi nửa được coi là như nhau. Sản phẩm lai có cực đại ở giữa, và không bao giờ nhiều hơn một nửa.
:::

Đỉnh của đường cong nằm ở $f = \tfrac12$, và ở đó nó bằng ½. Vậy sự ngẫu nhiên tự nó không bao giờ cho nhiều hơn 50 % sản phẩm lai. Đó là một kết quả nghèo nàn nếu sản phẩm lai là thứ bạn muốn.

Nhưng hãy nhìn từ phía của một bạn ghép. Giả sử but-2-ene thì đắt và ethene thì rẻ. Với ba ethene cho một but-2-ene, $f = \tfrac34$, và một nửa $\ce{=CH-CH3}$ gặp một $\ce{=CH2}$ trong ba phần tư các trường hợp. Vậy 75 % bạn ghép đắt kết thúc trong sản phẩm lai, và phần còn thừa chủ yếu là ethene rẻ. Với chín cho một thì được 90 %.

Người ta làm điều này ở quy mô lớn. Quy trình mà ngành công nghiệp đã tìm ra với propene ngày nay được chạy ngược: ethene và but-2-ene đi vào, propene đi ra, vì propene có giá hơn [@wikipediaolefinconversion2026].

## Để chất khí bay đi {#sec:mts-gas-goes}

Còn một ngón tay thứ hai để đẩy, và bạn đã biết nó từ P2. Có thể lấy đi một trong các sản phẩm.

Ethene là một chất khí. Nếu có một dòng khí trơ thổi qua bình, ethene rời đi ngay khi hình thành. Kim loại vẫn tiếp tục đổi, và lượt nào cần ethene để quay về thì không tìm thấy ethene.

::: figure fig:mts-gas {fig=i3-13-gas-leaves width=1}
Bao nhiêu propene được dùng khi ethene được giữ ở một lượng nhỏ. Trục ngang là lượng ethene so với lượng propene lúc đầu, trên một cái thang có các bậc bằng nhau cho những thừa số bằng nhau. Tính với $K = \tfrac14$.
:::

::: example ex:mts-when-ethene-leaves (Giữ cho ethene ở mức thấp)
*Câu hỏi.* Bắt đầu với 1 mol propene trong một thể tích không đổi. Một dòng khí giữ ethene ở mức $\tfrac{1}{200}$ của lượng này. Cuối cùng, bao nhiêu propene đã được dùng?

*Đặt bài toán.* Gọi $x$ là phần đã dùng. Khi đó còn lại $1 - x$, và but-2-ene là $x/2$. Hằng số nói rằng
$$\frac{\tfrac{1}{200} \times \tfrac{x}{2}}{(1-x)^2} = \frac14, \qquad\text{so}\qquad \frac{x}{(1-x)^2} = 100.$$

*Giải.* Thử $x = 0{,}9$: $0{,}9/0{,}01 = 90$. Cần thêm một chút nữa. $x = 0{,}905$ cho $0{,}905/0{,}00903 = 100$.

*Trả lời.* 90 % đã được dùng, so với 50 % trong một bình kín.

*Nhìn lại.* Để đi từ 50 lên 90 %, ethene phải giảm từ ¼ xuống $\tfrac1{200}$, một thừa số 50. Một phần mười cuối cùng rất đắt. Với $\tfrac{1}{1000}$, ta được 96 %.
:::

Vì vậy mà rất nhiều alkene người ta đem đổi có một $\ce{=CH2}$ ở đầu. $\ce{=CH2}$ là cái tay cầm sẽ bị vứt đi.

## Những vòng khép lại {#sec:mts-ring-or-chain}

Bây giờ hãy để cả hai liên kết đôi nằm trong *một* phân tử, mỗi đầu một cái. Kim loại nắm một đầu, và với nửa ấy trong tay, nó có thể đi hai đường. Nó tìm thấy đầu kia của chính phân tử ấy, và một vòng khép lại. Hoặc nó tìm thấy đầu của một láng giềng, và một mạch lớn lên. Trong cả hai trường hợp, ethene rời đi.

Ai thắng? Với kim loại, đó là câu hỏi ai đang ở gần. Đầu kia của chính phân tử nó đang nắm luôn ở cùng một khoảng cách, dù bình đầy hay vơi. Các láng giềng thì đến gần hơn khi dung dịch đậm đặc. Vậy

$$\frac{\text{rings}}{\text{chains}} = \frac{\text{effective molarity}}{\text{concentration}},$$ {#eq:mts-ring-share}

với nồng độ mol hiệu dụng của O3, tức là nồng độ mà ở đó hai đường nhanh như nhau (@def:nbr-effective-molarity).

::: figure fig:mts-ring-chain {fig=i3-13-ring-or-chain width=1}
Phần các vòng theo nồng độ. Nồng độ được viết dưới dạng bội số của nồng độ mol hiệu dụng, và cái thang có các bậc bằng nhau cho những thừa số bằng nhau. Tính từ @eq:mts-ring-share cho một giai đoạn không quay lại.
:::

Trong một dung dịch loãng hơn nồng độ mol hiệu dụng mười lần, cứ mười một phân tử thì mười khép lại thành vòng. Trong một dung dịch đậm đặc hơn mười lần, cứ mười một phân tử thì chỉ một. Các vòng năm và vòng sáu khép lại dễ dàng, vì hai đầu gặp nhau thường xuyên và vòng ít căng. Với các vòng lớn, người ta làm trong những dung dịch loãng.

Còn đường về? Một vòng bị căng thì mở ra và nối tiếp thành mạch, vì sức căng của nó được trả một lần là xong. M1 đã làm ra các polymer của mình theo cách ấy (@sec:rop-dance). Một vòng không căng, như cyclohexene, thì không mở, và chính điều này đã làm cho phép thử với những đầu nặng sắc bén đến thế.

::: figure fig:mts-three-uses {fig=i3-13-three-uses-one-square width=1}
Ba công dụng của một hình vuông. Khác nhau ở chỗ ai giữ các liên kết đôi và cái gì đẩy hỗn hợp về một phía.
:::

::: figure fig:mts-check-far {fig=i3-13-check-how-far width=1}
Cho @chk:mts-how-far. Ba đường cong của phần đã dùng theo thời gian, không ghi tên.
:::

::: check chk:mts-how-far
Ba đường cong trong @fig:mts-check-far được tính cho cùng một alkene, propene.

1. Đường nào thuộc về một bình kín với một chất xúc tác tốt?
2. Đường nào thuộc về một bình kín với một phần tư lượng xúc tác ấy?
3. Đường nào thuộc về một bình có khí trơ thổi qua?
4. Có người muốn được hơn 50 % và mua một chất xúc tác tốt hơn. Bạn nói gì với chị ấy?
:::
