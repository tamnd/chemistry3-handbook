---
title: Lần nhìn thứ hai
source: content/B3-molecular-biology-for-chemists/04-replication/04-a-second-look.md
source_hash: 9b8ef8ed
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao một cái túi phân biệt được chữ đúng với chữ sai? Phần lớn mọi người nói: nhờ các liên kết hydrogen. A và T có hai, G và C có ba, còn một cặp sai thì không có hoặc có những liên kết tồi. Ta hãy thử câu trả lời này bằng các con số. Nó không đứng vững.

## Hình dạng quyết định {#sec:rpl-shape}

Trước hết, sự khác nhau phải lớn đến đâu? Cái túi của *E. coli* cứ khoảng 100 000 chữ thì để lọt một chữ sai [@fijalkowska2012]. Nếu điều đó chỉ do năng lượng thì cặp sai phải kém bền hơn cặp đúng

$$ RT \ln 10^5 = \qty{29.7}{kJ/mol} \quad \text{ở 37 °C} . $$

Bây giờ hãy đo trong nước, không có enzyme. Một chuỗi xoắn ngắn có một cặp sai ở đầu thì kém bền hơn một chuỗi có A và T ở đó. Nhưng chênh lệch chỉ là 0,8 đến 1,7 kJ/mol [@petruska1988]. Như thế cứ hai chữ đúng sẽ có một chữ sai! *Vậy 28 kJ/mol kia từ đâu ra?*

Từ cái túi. Hãy nhìn bốn cặp đúng, A với T, T với A, G với C, C với G. Chúng có các chữ khác nhau và các liên kết hydrogen khác nhau. Nhưng chúng có cùng một *đường viền*, chỉ lệch nhau một hai phần mười ångström. Một cặp G và T cũng giữ được nhau bằng hai liên kết hydrogen. Nhưng đường viền của nó khác: hai chữ xê dịch so với nhau. Trong một cốc nước, đường viền chẳng đáng kể mấy. Trong một cái túi ôm khít lấy cặp, nó là tất cả.

::: figure fig:rpl-right-and-wrong {fig=b3-04-right-and-wrong-in-the-pocket width=1}
Một cặp đúng và một cặp G và T, đặt vào cùng một đường viền. G và T cũng tạo hai liên kết hydrogen, nhưng T thò ra ở một phía và để lại một khe ở phía kia. Hình vẽ với các độ dài liên kết thông thường.
:::

Có một phép thử rất hay cho điều này. Các nhà hoá học dựng một chữ có *hình dạng* của T, nhưng không có nguyên tử nào tạo được một liên kết hydrogen tốt. Theo câu trả lời thứ nhất, nó phải thất bại. Nó không thất bại. Một polymerase đặt nó vào đối diện A, chỉ kém T thật 40 lần, và hầu như không đặt nó đối diện các chữ khác [@moran1997]. Vậy hình dạng làm phần lớn công việc. Các liên kết hydrogen giúp thêm, và về sau chúng giữ chuỗi xoắn lại với nhau.

Bạn đã biết ý tưởng này. Một cái túi có hình dạng, chật và có điện tích ở đúng chỗ, là cách mọi enzyme lựa chọn (@sec:enz-one-hand).

## Trở lại đầu mạch {#sec:rpl-back-to-the-end}

Một trong 100 000 là tốt. Với *E. coli*, thế vẫn là 93 chữ sai trong mỗi bản chép. Vậy hãy xem điều gì xảy ra sau khi một chữ sai đã đi vào.

Đầu 3′ của nó không nằm ở chỗ đáng ra phải nằm. Oxygen sắp phải tấn công cách chỗ của nó vài phần mười ångström. Bạn còn nhớ từ @sec:rpl-arrows rằng ba nguyên tử phải đứng trên một đường thẳng. Vì vậy bước kế tiếp chậm: chậm hơn 200 lần sau một G đối diện T, và chậm hơn đến 2500 lần sau các cặp sai khác [@petruska1988]. *Enzyme không nhận ra lỗi. Nó vấp phải lỗi.*

Và trong khi nó đợi, một chuyện khác có thể xảy ra. Một cặp sai ở đầu mạch dễ mở ra. Vài chữ cuối cùng rời khỏi khuôn và ngả sang một chỗ thứ hai trong cùng enzyme ấy, cách khoảng 30 Å [@freemont1988; @pdb1kln]. Ở đó cũng có hai ion kim loại, nhưng ở đây bên kia là *nước*. Nước cắt chữ cuối cùng ra. Đầu mạch ngả trở về, bây giờ ngắn hơn một chữ, và chỗ thứ nhất thử lại.

::: figure fig:rpl-end-changes-place {fig=b3-04-end-changes-place width=1}
Đầu của mạch mới ở chỗ gắn và ở chỗ cắt. Hai chỗ cách nhau 30 Å, xa bằng chín bậc của chuỗi xoắn. Một hình vẽ.
:::

::: definition def:rpl-proofreading (Sự đọc sửa) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự đọc sửa** là việc chính enzyme sao chép lấy đi chữ cuối cùng của một mạch mới, ở một chỗ thứ hai cắt tại đầu 3′, trước khi các chữ kế tiếp đi vào.
:::

Đây là lí do đầu ấy phải là 3′. Cắt một chữ ở đó, và đầu mạch lại tốt như mới (@fig:rpl-why-three-prime).

## Cuộc đua của hai tốc độ {#sec:rpl-race}

Bây giờ là một câu đố. Chỗ thứ hai có nhìn chữ ấy và hỏi xem nó có đúng không? Không! Nó cắt *bất cứ* thứ gì đến. Nó cắt cả những chữ đúng. Vậy làm sao nó làm bản chép tốt hơn được?

Vì đầu mạch nào cũng có hai con đường, và chúng đua với nhau. Nó có thể *đi tiếp*, bằng cách lấy chữ kế tiếp. Hoặc nó có thể *bị cắt*. Một đầu đúng đi tiếp nhanh đến mức hầu như không khi nào bị cắt. Một đầu sai thì vấp, và nó còn tưa ra, vì vậy phần lớn bị cắt.

::: figure fig:rpl-race {fig=b3-04-race-of-two-rates width=1}
Hai đầu mạch và hai con đường. Bề rộng của một mũi tên cho biết phần các đầu mạch đi con đường ấy. Các con số là những số tròn do chúng tôi chọn.
:::

::: example ex:rpl-race (Ai thắng cuộc đua?)
Hãy lấy những số tròn. Một đầu đúng đi tiếp 1000 lần trong một giây và bị cắt 50 lần trong một giây. Một đầu sai đi tiếp một lần trong một giây và bị cắt 99 lần.

Nếu có thể xảy ra hai điều với các tốc độ $a$ và $b$ thì điều thứ nhất xảy ra trong phần $a/(a + b)$ của mọi trường hợp. Vậy trong các đầu sai,
$$ \frac{1}{1 + 99} = \frac{1}{100} $$
đi tiếp và ở lại. Lần nhìn thứ hai làm bản chép tốt hơn 100 lần. Và trong các đầu đúng,
$$ \frac{50}{1000 + 50} = \qty{4.8}{}\ \text{phần trăm} $$
bị cắt một cách vô ích.

*Điều này tốn bao nhiêu?* Cứ khoảng hai mươi chữ thì một chữ đi vào, bị cắt ra rồi lại đi vào. Với mỗi chữ như thế, tế bào trả trọn một bộ ba phosphate.
:::

Vậy lần nhìn thứ hai không miễn phí. Tế bào có thể có một lần nhìn tốt hơn không? Hãy cho chỗ cắt nhanh gấp mười lần. Khi ấy trong 1000 đầu sai chỉ còn một cái ở lại. Nhưng bây giờ một phần ba số chữ đúng cũng bị cắt ra, và bản chép mất nhiều thời gian hơn, tốn kém hơn. *Bạn có thể mua ít lỗi hơn bằng nhiều lãng phí hơn*, và không tế bào nào mua hết mức nó có thể mua.

::: figure fig:rpl-gain-and-loss {fig=b3-04-gain-and-loss width=1}
Các lỗi còn lại và các chữ đúng bị mất, khi chỗ cắt nhanh lên. Cả hai tính từ các tốc độ của @ex:rpl-race. Đường đứt nét là enzyme của ta.
:::

Trong phòng thí nghiệm, làm sao phân biệt một cuộc đua như thế với một cỗ máy biết đúng sai? Hãy lấy chữ kế tiếp đi. Khi ấy đầu đúng cũng không đi tiếp được, và bây giờ nó cũng bị cắt. Một cỗ máy biết đúng sai sẽ để nó yên.

::: check chk:rpl-faster-scissors
::: figure fig:rpl-check-scissors {fig=b3-04-check-a-faster-pair-of-scissors width=1}
Ba enzyme A, B và C với hai con số của mỗi cái. Trục về bên phải là phần chữ đúng bị mất, trục đi lên là các lỗi còn lại sau lần nhìn thứ hai.
:::

1. Enzyme nào trong @fig:rpl-check-scissors có chỗ cắt hoạt động mạnh nhất?
2. Enzyme nào không có chỗ cắt?
3. Một tế bào chép DNA của nó bằng C thay cho B. Hãy kể một điều tốt lên và hai điều xấu đi.
:::
