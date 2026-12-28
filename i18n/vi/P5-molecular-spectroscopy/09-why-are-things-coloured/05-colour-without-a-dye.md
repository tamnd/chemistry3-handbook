---
title: Màu mà không có phẩm màu
source: content/P5-molecular-spectroscopy/09-why-are-things-coloured/05-colour-without-a-dye.md
source_hash: dcaec99f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bầu trời màu xanh. Không khí chẳng lấy gì, hoặc gần như chẳng lấy gì, từ ánh sáng khả kiến. Một lớp váng xà phòng trên nước có đủ mọi màu của một con vẹt, mà nó chỉ là nước và một ít xà phòng. Sữa màu trắng, mà trong sữa không có gì trắng. Những màu này từ đâu ra?

::: figure fig:cfl-three-without {fig=p5-09-three-colours-without-a-dye width=1}
Ba màu, và không photon nào mất đi. Bầu trời: sóng ngắn bị hắt sang bên thường xuyên hơn. Màng: hai tia phản xạ cộng vào nhau với một số sóng và triệt tiêu nhau với những sóng khác. Sữa: các giọt nhỏ hắt mọi sóng đi khắp nơi.
:::

## Bầu trời hắt màu xanh lam {#sec:cfl-the-sky}

Một phân tử của không khí không có bước nhảy nào cho ánh sáng khả kiến. Nhưng nó không thờ ơ. Trường của ánh sáng kéo các electron của nó qua lại, và một điện tích đung đưa thì tự phát ra ánh sáng về mọi phía, với cùng một tần số. Vì vậy một phần nhỏ của ánh sáng đổi hướng. Người ta gọi đó là *sự tán xạ*. Không photon nào bị dùng mất, và sau đó phân tử vẫn như trước.

::: law law:cfl-short-waves-scatter-more (Sóng ngắn bị tán xạ nhiều hơn) {lean="none: một định luật vật lí, so với năm giá trị đo được"}
Một vật nhỏ hơn sóng nhiều lần tán xạ ánh sáng tỉ lệ với luỹ thừa bốn của số sóng:
$$ \sigma_\text{tán xạ} \propto \tilde\nu^4 = \frac{1}{\lambda^4}. $$
:::

Luỹ thừa bốn ở đâu ra? Trường mà một điện tích đung đưa phát ra lớn lên theo gia tốc của nó. Với một độ đung đưa cố định, gia tốc đi theo bình phương của tần số. Năng lượng đi theo bình phương của trường, và bình phương của một bình phương là luỹ thừa bốn.

::: figure fig:cfl-sky {fig=p5-09-sky-is-short-waves width=1}
Một phân tử oxygen tán xạ ánh sáng mạnh đến đâu. Chấm: đo được [@he2021]. Đường: luỹ thừa bốn, vẽ qua chấm ở 532 nm. Các con số tính bằng 10⁻²⁷ cm².
:::

@fig:cfl-sky đem định luật ra thử. Năm 2021, một nhóm đo sự tán xạ của từng chất khí ở năm bước sóng. Từ 404 đến 660 nm, nó giảm 7,6 lần, còn luỹ thừa bốn cho 7,1. Phần nhỏ còn lại cũng có lí do. Các electron mềm hơn một chút với ánh sáng có năng lượng cao hơn, và trong vùng tử ngoại chúng đi theo dễ hơn.

::: example ex:cfl-sky (Ánh sáng từ bên cạnh xanh hơn bao nhiêu?)
*Hãy so ánh sáng 450 nm với ánh sáng 650 nm.* Định luật cho
$$ \left(\frac{650}{450}\right)^4 = \qty{4.35}{}. $$
Từ cùng một ánh nắng, không khí hắt sang bên phần xanh lam nhiều hơn phần đỏ trên bốn lần.

*Nhìn lại.* Vậy sao bầu trời không tím? Mặt trời gửi đến ít màu tím hơn, và mắt ta nhận màu tím kém. Mắt cộng tất cả những gì đi tới và nói: một màu xanh lam nhạt.
:::

Và hãy so độ lớn. Bóng của phẩm màu cà rốt là $5 \times 10^{-16}$ cm². Một phân tử oxygen tán xạ ở 532 nm với $4{,}55 \times 10^{-27}$ cm². Con số này nhỏ hơn một trăm nghìn triệu lần. Bạn chỉ thấy màu xanh của không khí vì có nhiều kilômét không khí.

Định luật chấm dứt khi vật lớn bằng sóng. Một giọt chất béo trong sữa lớn khoảng bằng một sóng ánh sáng, hoặc lớn hơn. Những giọt như thế hắt mọi màu đi khắp nơi, gần như với cùng một mức. Ánh sáng đi vào, gặp hàng trăm giọt, và một phần quay ra. Nó không mất màu nào, nên sữa trắng. Một đám mây và một đống muối cũng trắng theo cách ấy.

## Vì sao muối trắng mà không phải là một cái đèn {#sec:cfl-salt}

Bây giờ chúng ta có thể nói nốt về bức hình đầu tiên của chương này. Muối cần hai điều thì mới trắng, và chiếc lá thiếu cả hai.

::: figure fig:cfl-salt {fig=p5-09-why-salt-is-white width=1}
Bước nhảy đầu tiên của muối và của hai phẩm màu. Vùng có màu là ánh sáng mà chúng ta thấy. Với muối, một photon cần 8,5 eV.
:::

*Thứ nhất, không có gì bị thiếu.* Trong một tinh thể muối, các electron ngoài cùng ngồi trên những ion chloride. Muốn nâng một electron sang phía natri, cần khoảng 8,5 eV [@chen2010], tức là ánh sáng 146 nm. Không photon khả kiến nào làm được việc đó. Vì vậy một tinh thể muối lớn và trong thì giống như thuỷ tinh.

*Thứ hai, mọi thứ bị hắt đi khắp nơi.* Một đống muối có hàng nghìn mặt nhỏ. Ở mỗi mặt, một phần ánh sáng quay lại. Sau nhiều mặt, ánh sáng đi ra theo mọi hướng, vẫn còn đủ mọi màu. Đó là màu trắng.

Bột của thuỷ tinh có màu thì nhạt, vì ánh sáng quay ra trước khi nó kịp đi qua nhiều thuỷ tinh. Một tấm vải ướt tối hơn một tấm vải khô, vì nước lấp các kẽ hở và các mặt trả lại ít ánh sáng hơn.

Và một tinh thể có thể có màu mà không cần phân tử phẩm màu nào. Nếu trong tinh thể muối thiếu một ion chloride, một electron có thể ngồi vào chỗ trống như ngồi trong một cái hộp nhỏ. Bước nhảy đầu tiên của nó lấy ánh sáng 465 nm [@chen2010], và tinh thể trông vàng. Vậy một màu cũng có thể đến từ một *khuyết tật*. Chất rắn có một tập riêng cho chuyện này, tập M2.

## Hai tấm gương trong một màng xà phòng {#sec:cfl-film}

::: figure fig:cfl-film {fig=p5-09-film-two-mirrors width=1}
Hai tấm gương trong một màng. Ánh sáng quay lại ở mặt trên và ở mặt dưới. Hai sóng giúp nhau hay triệt tiêu nhau là tuỳ bề dày, bước sóng và hướng.
:::

Một màng nước xà phòng có hai mặt, và mỗi mặt là một tấm gương yếu. Hai sóng phản xạ chạy theo cùng một hướng, và một sóng đã đi đường dài hơn: xuống rồi lên qua màng. Nếu đỉnh sóng gặp đỉnh sóng thì ánh sáng sáng lên. Nếu đỉnh gặp đáy thì ánh sáng mất.

Trong màng, sóng ngắn đi theo chiết suất $n = 1{,}33$. Và một trong hai sóng bị lật ngược khi phản xạ, đó là sóng ở mặt trên. Vì vậy với ánh sáng rơi thẳng xuống một màng có bề dày $d$,
$$ \text{tối: } \lambda = \frac{2nd}{m}, \qquad \text{sáng: } \lambda = \frac{2nd}{m + \tfrac12}, \qquad m = 1, 2, 3 \ldots $$ {#eq:cfl-film}
Công thức cho chỗ sáng cũng đúng với $m = 0$.

::: example ex:cfl-film (Một màng 300 nm)
*Một màng nước xà phòng dày 300 nm trả lại ánh sáng nào?*

$2nd = 2 \times 1{,}33 \times 300 = 798$ nm. Màng tối ở 798 và ở 399 nm, và sáng ở $798/1{,}5 = 532$ nm. Hai đầu của ánh sáng khả kiến yếu, còn ở giữa thì mạnh. Màng trông màu lục.

*Nhìn lại.* Bây giờ hãy nhìn nó từ bên cạnh, nghiêng 45°. Khi ấy trong công thức, $\sqrt{n^2 - \sin^2\theta}$ thay chỗ cho $n$, và chỗ sáng dời đến 451 nm. Màng trông màu xanh lam. Vẫn nước ấy, vẫn xà phòng ấy, mà một màu khác, chỉ vì bạn đã nghiêng đầu.
:::

Đây là phép thử mà chúng ta cần. *Một phẩm màu không quan tâm bạn nhìn từ đâu. Một cấu trúc thì có.* Một giọt dung dịch phẩm màu cà rốt có màu cam từ mọi phía. Màng xà phòng đổi màu khi bạn di chuyển, hoặc khi nó mỏng đi. Có một phép thử thứ hai. Khi một vật bị nghiền hay bị ép, hoặc khi nước lấp các kẽ hở của nó, các phân tử của một phẩm màu vẫn là chúng. Còn một cấu trúc thì vỡ hoặc thay đổi, và màu của nó mất.

Các phép thử này có giới hạn. Một cấu trúc không có trật tự, như những hạt nhỏ trong bầu trời xanh, có cùng một màu từ nhiều hướng. Và nhiều vật có cả hai, phẩm màu và cấu trúc.

## Một chiếc lá, bốn phẩm màu {#sec:cfl-four-dyes}

::: figure fig:cfl-four-dyes {fig=p5-09-four-dyes-of-a-leaf width=1}
Một dải giấy cho thấy gì khi nó đã tách các phẩm màu của một chiếc lá. Hình vẽ để đọc. Vị trí các vết là do vẽ tay, còn màu của ba trong bốn vết được tính từ các phổ đã đo.
:::

Chúng ta đã nói về màu lục của chiếc lá như thể đó là một thứ duy nhất. Nếu cho các phẩm màu của một chiếc lá đi dần lên một dải giấy, chúng tách khỏi nhau: chlorophyll b, một chlorophyll a màu lục lam, một phẩm vàng, và trên cùng là phẩm màu cam của cà rốt. Cách tách này diễn ra thế nào, F2 kể trong Chương 9, và ở đó có một bài thực hành với bút dạ. Với một chiếc lá thì phải có những chất lỏng cháy được, nên không ai làm việc đó ở nhà cho chương này.

Dải giấy giải thích một điều kì lạ từ xưa. Vào mùa thu, chiếc lá phá huỷ các phẩm lục của nó [@wikipediachlorophyll2026]. Các phẩm vàng đã ở đó suốt mùa hè, và dải của chúng nằm khuất dưới các dải của phẩm lục. Khi màu lục đi, phần còn lại hiện ra. Không ai sơn vàng chiếc lá cả.

Chiếc lá có được làm ra để có màu lục không? Người ta có thể hỏi vì sao nó để ánh sáng lục đi mà không lấy hết. Một chiếc lá đen sẽ bắt được nhiều photon hơn.

::: figure fig:cfl-green-gap {fig=p5-09-green-gap width=1}
Lại chiếc lá mô hình: nó lấy phần nào của các photon, với 1, 2 và 5 lớp. Khoảng trống ở màu lục nhỏ đi với mỗi lớp, và nó không bao giờ khép hẳn. Tính từ các phổ đã đo. Hỗn hợp là do chúng tôi tự nghĩ ra.
:::

@fig:cfl-green-gap cho thấy khoảng trống không rộng như người ta tưởng. Năm lớp của chiếc lá mô hình lấy một nửa số photon lục và tất cả photon xanh lam. Phần còn lại của câu hỏi thuộc về sinh học. Có nhiều lời đáp, và chúng tôi chưa đọc được một sự đồng ý nào để kể lại cho bạn. Chúng tôi để ngỏ câu hỏi này.

::: check chk:cfl-dye-or-structure
@fig:cfl-check-structure có năm vật và kết quả của một phép thử cho mỗi vật.

1. Màu nào đến từ một phẩm màu, và màu nào đến từ một cấu trúc?
2. Vệt dầu trên đường phố ướt có những vòng màu. Mỗi vòng cho biết gì về lớp dầu?
3. Một chiếc lông chim màu xanh lam bị nghiền thành bột, và bột ấy màu nâu. Bạn kết luận gì?
:::

::: figure fig:cfl-check-structure {fig=p5-09-check-dye-or-structure width=1}
Dành cho câu hỏi. Năm vật dưới ánh sáng trắng.
:::
