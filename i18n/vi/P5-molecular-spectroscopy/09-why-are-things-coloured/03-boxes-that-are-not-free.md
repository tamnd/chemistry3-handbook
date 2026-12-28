---
title: Những cái hộp không tự do
source: content/P5-molecular-spectroscopy/09-why-are-things-coloured/03-boxes-that-are-not-free.md
source_hash: f84a7e61
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phẩm màu lấy đâu ra bước nhảy từ 2 đến 3 eV? Một liên kết đơn không có gì loại này để đưa ra, và một liên kết đôi đứng riêng cũng không. Phải có một dãy dài.

## Ai có một bước nhảy vừa cỡ? {#sec:cfl-who-has-a-jump}

Hãy lấy một phân tử chỉ có liên kết đơn, như các phân tử trong sáp nến. Tất cả electron của nó ngồi trong liên kết σ. Các chỗ trống kế tiếp nằm cao hơn nhiều, và bước nhảy đầu tiên cần ánh sáng ngắn hơn 200 nm. Một phân tử như thế thì trong suốt hoặc trắng, dù nó lớn đến đâu.

Bây giờ hãy đặt vào một liên kết đôi. Cặp electron thứ hai của nó ngồi trong một đám mây π, cao hơn các liên kết σ và bị giữ lỏng hơn. Phía trên có một chỗ trống, đám mây phản liên kết π*. Với ethene, dải mạnh nằm ở 171 nm, tức là 7,25 eV [@clark2023]. Chỗ đó vẫn còn sâu trong vùng tử ngoại.

Hai liên kết đôi với một liên kết đơn ở giữa thì nhiều hơn hai liên kết đôi. Các đám mây π của chúng chạm nhau phía trên liên kết đơn và làm thành một đám mây chung. Người ta gọi đó là *sự liên hợp*. Mức đầy cao nhất đi lên, mức trống thấp nhất đi xuống, và bước nhảy nhỏ lại. Butadiene có dải ở 217 nm. Cứ thêm một liên kết đôi vào dãy thì bước nhảy lại co ngắn thêm.

Phần của phân tử có bước nhảy làm ra màu gọi là *nhóm mang màu* (chromophore). Trong một phân tử như phẩm màu của cà rốt, đó không phải là một nguyên tử hay một liên kết. Đó là cả dãy.

Vậy đây là cách nhìn đầu tiên vào một cấu trúc: hãy đếm xem có bao nhiêu liên kết đôi đứng trong một dãy không đứt quãng, với đúng một liên kết đơn giữa hai láng giềng. Các liên kết đôi đứng xa nhau hơn thì không được tính chung.

## Dãy dài ra {#sec:cfl-the-row-grows}

::: figure fig:cfl-longer-row {fig=p5-09-longer-row-redder width=1 interactive=longer-row-redder}
Các chuỗi có $q$ liên kết đôi liên tiếp lấy ánh sáng ở đâu. Chấm đặc: đo được, với các chuỗi trong một dung dịch [@kuhn1949]. Đường nét đứt là một cái hộp tự do có cùng số electron. Đường nét liền là một cái hộp có khoảng cách không mất đi, từ @eq:cfl-gap-that-stays. Vùng có màu là ánh sáng mà chúng ta thấy. Trên màn hình, bạn có thể thêm liên kết đôi và xem màu của dung dịch.
:::

@fig:cfl-longer-row có các chuỗi đã đo. Kuhn gom chúng lại năm 1949.

| Số liên kết đôi $q$ | 3 | 4 | 5 | 6 | 11 | 12 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bước sóng, nm | 260 | 302 | 346 | 369 | 451 | 475 | 504 |
| Photon, eV | 4,77 | 4,11 | 3,58 | 3,36 | 2,75 | 2,61 | 2,46 |

Bây giờ bạn có thể trả lời phần dự đoán. Chuỗi có 5 liên kết đôi lấy ánh sáng ở 346 nm. Đó là tia tử ngoại, và chất này *không có màu*. Chuỗi có 11 có dải ở vùng xanh lam, và nó có màu từ vàng đến cam. Chuỗi có 7 không nằm trong bảng. Một đường trơn qua các chuỗi khác đặt dải của nó ở gần 395 nm, ở mép tím của mắt ta. Cái chân của dải lấy một ít tím và xanh lam, và điều đó làm nó *vàng nhạt*.

Trong một cái cốc, màu bắt đầu đâu đó giữa sáu và tám liên kết đôi. Đây là quy tắc cho những chuỗi đơn giản. Những nhóm khác ở hai đầu cũng góp sức, như chúng ta sẽ thấy.

## Củ cà rốt trong một cái hộp {#sec:cfl-carrot-in-a-box}

Tập Q1 coi một số phẩm màu như những cái hộp trong đó electron chạy tự do, và kết quả không tệ. Hãy thử làm như vậy với củ cà rốt.

::: example ex:cfl-box-for-a-carrot (Một cái hộp tự do cho củ cà rốt)
*Beta-carotene có 11 liên kết đôi liên tiếp. Nó sẽ lấy ánh sáng ở đâu, nếu dãy của nó là một cái hộp tự do?*

Trong đám mây có 22 electron, hai từ mỗi liên kết đôi. Dãy có 21 liên kết từ nguyên tử đầu đến nguyên tử cuối. Dọc theo trục của đường gấp khúc, mỗi liên kết góp khoảng 123 pm, nên $L = 21 \times 123 = 2583$ pm. Các electron làm đầy 11 mức. Với @eq:box-gap, bước nhảy đầu tiên là
$$ \Delta E = \frac{h^2}{8m_\mathrm{e}L^2}(22 + 1) = \frac{\qty{0.376}{eV.nm^2}}{(\qty{2.583}{}\ \mathrm{nm})^2} \times 23 = \qty{1.30}{eV}. $$
Đó là ánh sáng 956 nm.

*Nhìn lại.* Dải đo được nằm ở 451 nm, hay 2,75 eV. Nếu cái hộp đúng thì củ cà rốt sẽ lấy tia hồng ngoại và không có màu nào nhờ dải này. Cái hộp sai hơn hai lần. Một cái hộp dài hơn còn làm mọi thứ tệ hơn.
:::

::: figure fig:cfl-carrot-box {fig=p5-09-carrot-in-a-box width=1}
Các mức ở gần ranh giới của phẩm màu cà rốt. Trái, cái hộp tự do. Giữa, một cái hộp có sàn lên xuống theo các liên kết. Phải, bước nhảy đo được. Các mức đầy dời xuống, còn các mức trống dời lên. Ở hình giữa, mỗi phía của cái hộp dài thêm một liên kết, và độ cao của các gợn sóng được chọn sao cho bước nhảy đúng bằng giá trị đo được.
:::

Với các phẩm màu của Q1, cái hộp sai chưa đến một phần ba, và lúc nào nó cũng cho *quá nhiều* năng lượng. Ở đây nó cho quá ít, ít hơn nhiều. Vậy trong củ cà rốt phải có một điều gì mới. Các phẩm màu của Q1 có gì mà củ cà rốt không có?

## Những liên kết thay phiên nhau {#sec:cfl-taking-turns}

::: figure fig:cfl-alternate {fig=p5-09-bonds-that-alternate width=1}
Hai chuỗi với các đám mây của chúng. Trên, một phẩm màu của Q1: có hai cách vẽ tốt như nhau, nên mọi liên kết giống nhau. Dưới, một đoạn của chuỗi cà rốt: chỉ có một cách vẽ tốt, nên liên kết ngắn và liên kết dài thay phiên nhau. Bên dưới là sóng đầy cuối cùng và sóng trống đầu tiên.
:::

Một phẩm màu của Q1 có một nitơ ở mỗi đầu và một điện tích. Bạn có thể vẽ các liên kết đôi theo hai cách, và cả hai cách đều tốt như nhau. Vì vậy mỗi liên kết nằm giữa đơn và đôi. Sàn của cái hộp phẳng.

Chuỗi cà rốt có carbon đến tận hai đầu. Nếu bạn dời tất cả các liên kết đôi đi một chỗ, mỗi đầu còn lại một electron đơn độc. Cách vẽ thứ hai này xấu, và nó không chiếm một nửa phân tử. Các liên kết của phân tử là ngắn, dài, ngắn, dài.

Điều này làm gì với các mức? Hãy nhìn hai sóng trong @fig:cfl-alternate. Chuỗi của củ cà rốt có 11 liên kết ngắn, và sóng đầy cuối cùng có 11 cái bướu, mỗi cái nằm trên một liên kết *ngắn*. Ở đó electron gần hai hạt nhân, và năng lượng của nó đi xuống. Sóng trống đầu tiên có thêm một cái bướu. Vì vậy ở giữa chuỗi, các bướu của nó nằm trên các liên kết *dài*. Ở đó nó bị giữ kém hơn, và năng lượng của nó đi lên. Trong cái hộp tự do, hai mức này ở gần nhau. Bây giờ chúng bị đẩy ra xa nhau.

Cú đẩy này không nhỏ đi khi chuỗi dài ra. Nó đến từ sự khác nhau giữa một liên kết ngắn và một liên kết dài, và đoạn nào của chuỗi cũng có sự khác nhau ấy. Vì vậy Kuhn thêm một số hạng thứ hai [@kuhn1949]. Với $q$ liên kết đôi, chúng ta có thể viết năng lượng của photon thành một đường thẳng theo $1/q$:
$$ E(q) \approx E_\infty + \frac{b}{q}. $$ {#eq:cfl-gap-that-stays}
Đường thẳng tốt nhất qua các chuỗi có từ 3 đến 15 liên kết đôi có $E_\infty = 1{,}9$ eV và $b = 8{,}6$ eV. Số hạng thứ hai là cái hộp, và nó tắt dần. Số hạng thứ nhất là cú đẩy, và nó *ở lại*.

::: proposition prop:cfl-gap-stays (Một chuỗi có liên kết thay phiên nhau giữ lại một khoảng cách) {lean="none: một mô hình có đường thẳng làm khớp, thử với bảy chuỗi đã đo"}
Trong một chuỗi có các liên kết bằng nhau, bước nhảy đầu tiên tiến về 0 khi chuỗi dài ra. Trong một chuỗi có liên kết ngắn và dài thay phiên nhau, nó tiến về một giá trị lớn hơn 0.
:::

Đường thẳng này nói gì về màu? Tại $q = 15$, dải nằm ở 504 nm. Ngay cả một chuỗi không có điểm cuối thì cũng chỉ lấy ánh sáng thấp nhất là gần 650 nm, nếu chúng ta tin đường thẳng đến tận chỗ đó. Chúng ta không nên tin con số chính xác, vì nó là một ước đoán ở xa ngoài dữ liệu. Nhưng chiều thì chắc chắn. Họ hàng của củ cà rốt có màu vàng, cam và đỏ. Bạn sẽ không tìm thấy màu xanh lam trong số các chuỗi đơn giản của họ này.

Vậy một chuỗi làm cách nào để đến được màu xanh lam? Bằng cách làm cho các liên kết bằng nhau. Các phẩm màu của Q1 làm như thế.

::: figure fig:cfl-chain-or-ring {fig=p5-09-chain-or-ring-dye width=1}
Các chuỗi có cùng số electron và hai kiểu liên kết. Bước sóng đo được [@kuhn1949; @lakehead2013]. Các ô vuông có màu tính ra của ánh sáng còn lại, với cùng một bề rộng dải do chúng tôi tự nghĩ ra.
:::

Với 8 electron, một chuỗi có liên kết thay phiên nhau có dải ở 302 nm. Một phẩm màu có liên kết bằng nhau có dải ở 557 nm. Chất thứ nhất trong suốt, còn chất thứ hai màu tím đỏ. Với 10 electron, cặp này là 346 và 650 nm. Số electron như nhau, và độ dài gần như nhau. *Kiểu sắp xếp của các liên kết* làm nên sự khác nhau.

## Tin được đến đâu? {#sec:cfl-how-far-to-trust}

Bạn có thể báo trước điều gì cho một phân tử mà bạn chưa bao giờ thấy?

- *Chiều thì chắc.* Một dãy dài hơn dời dải về phía đỏ. Một nhóm mang một cặp electron riêng đến đầu dãy làm đám mây chung dài ra, và nó cũng làm như thế. Một chỗ xoắn làm đứt dãy, vì các đám mây không còn đứng song song cạnh nhau, và nó dời dải về phía xanh lam.
- *Độ lớn là một ước đoán.* Với các chuỗi đơn giản, đường thẳng đúng đến 0,06 eV, tức là 9 nm ở vùng xanh lam. Với những phân tử khác, hãy tìm một họ hàng đã được đo và bắt đầu từ đó.
- *Năng lượng của một bước nhảy không chỉ là khoảng cách giữa hai mức.* Electron đã đi lên và chỗ mà nó để lại hút nhau, và các electron khác cũng dời chỗ. Một cái hộp không biết gì về điều ấy. Q1 đi xa hơn.

::: check chk:cfl-order-the-chains
@fig:cfl-check-chains cho thấy bốn phân tử dưới dạng những dãy liên kết đôi và liên kết đơn.

1. Phân tử nào lấy ánh sáng khả kiến? Hãy dùng bảng.
2. Hai phân tử có cùng số liên kết đôi, mà chỉ một có màu. Vì sao?
3. Xếp hai phân tử có màu theo năng lượng photon của chúng.
:::

::: figure fig:cfl-check-chains {fig=p5-09-check-order-the-chains width=1}
Dành cho câu hỏi. Nét ngắn và đậm là liên kết đôi, nét mảnh là liên kết đơn. Mỗi phân tử được vẽ thành một dãy thẳng.
:::
