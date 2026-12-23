---
title: Ánh sáng làm thước đo
source: content/P2-general-chemistry-reactions-and-energy/02-a-kitchen-of-solutions/06-light-as-a-meter.md
source_hash: c2d8066e
translator: agent:vi-2026-12
reviewed_by: ""
---

Rót nước xanh nhạt vào một cái cốc và nhìn một ngọn đèn đỏ qua nó. Giả sử cốc lấy mất một nửa ánh sáng đỏ. Bây giờ hãy đặt cốc thứ hai, cùng thứ nước ấy, phía sau cốc thứ nhất. Bao nhiêu ánh sáng đỏ đi qua được cả hai?

"Không còn gì" là câu trả lời dễ buột miệng: một nửa đã mất, rồi mất nốt nửa kia. Câu ấy sai, và lí do nó sai biến một cốc nước xanh thành một dụng cụ đo.

## Một nửa của một nửa {#sec:sol-half-of-a-half}

Cốc thứ hai không biết cốc thứ nhất đã làm gì. Nó nhận phần ánh sáng còn lại và lấy đi một nửa phần ấy. Một phần tư đi qua được. Cốc thứ ba để lại một phần tám, như @fig:sol-light-through-glass cho thấy.

::: figure fig:sol-light-through-glass {fig=p2-02-light-through-glass width=1}
Ánh sáng đỏ đi qua bốn cốc nước xanh giống nhau. Cốc nào cũng lấy cùng một tỉ lệ của phần nó nhận được, ở đây là một nửa. Ánh sáng giảm đi một nửa mỗi lần, còn độ hấp thụ tăng những bước bằng nhau.
:::

Bạn đã gặp kiểu này ở dãy pha loãng, nơi mỗi bước chia cho cùng một số. Ở đó, số bước nằm trên số mũ. Ở đây cũng vậy, nên hãy lấy logarit để đưa nó xuống.

::: definition def:sol-absorbance (Độ hấp thụ) {lean="none: logarit của một tỉ số, không có gì để chứng minh"}
Ánh sáng có cường độ $I_0$ đi vào một chất lỏng và đi ra với cường độ $I$. **Độ hấp thụ** là
$$ A = \log_{10} \frac{I_0}{I}. $$ {#eq:sol-absorbance}
:::

Độ hấp thụ 1 nghĩa là một phần mười đi qua được, độ hấp thụ 2 nghĩa là một phần trăm. Mỗi cốc của chúng ta có $\log_{10} 2 = 0{,}30$, và hai cốc có 0,60. Độ hấp thụ thì cộng được với nhau, cường độ thì không.

Vì sao mỗi lớp lại lấy cùng một tỉ lệ? Ánh sáng bị các phân tử phẩm màu lấy đi, từng chút một. Một tia đỏ đi vào chất lỏng có một xác suất nào đó gặp phải phân tử nuốt mất nó, và xác suất ấy như nhau trong mọi lớp dày bằng nhau. Bạn đặt thêm phân tử trên đường đi của nó bằng cốc thứ hai, hay bằng nồng độ gấp đôi trong một cốc, thì cũng vậy thôi.

::: derivation der:sol-absorbance (Độ hấp thụ đếm phân tử) {lean="none: logarit của tích các thừa số bằng nhau"}
Giả sử một lớp chất lỏng cho phần $10^{-a}$ đi qua. Sau $n$ lớp, phần ấy là $10^{-na}$, nên độ hấp thụ là $na$: nó tỉ lệ với quãng đường $l$ trong chất lỏng. Nồng độ $c$ gấp đôi đặt số phân tử gấp đôi vào mỗi lớp, và như thế cũng bằng hai lớp. Vậy độ hấp thụ cũng tỉ lệ với $c$, và
$$ A = \varepsilon c l. $$ {#eq:sol-beer-lambert}
Hệ số $\varepsilon$ tuỳ thuộc loại phân tử và màu của ánh sáng. Nó là [hệ số hấp thụ mol]{.idx}.
:::

Đây là [[beer-lambert-law>|định luật Beer-Lambert]]. Chúng ta đã suy ra nó từ hai giả định: các phân tử không ảnh hưởng đến nhau, và toàn bộ ánh sáng có cùng một màu. Tập A1 kiểm tra nó bằng máy đo.

::: example ex:sol-ink (Vì sao cốc đầu tiên trông như mực)
Cốc đầu tiên ở đầu chương có $c = \qty{6.31e-6}{mol/L}$ phẩm màu xanh. Với ánh sáng đỏ 630 nm, hệ số của phẩm màu là $\varepsilon = \qty{1.30e5}{L/(mol cm)}$ [@vernier2025], và cốc rộng $l = \qty{6.0}{cm}$. Khi đó
$$ A = \varepsilon c l = \qty{4.92}{}, \qquad \frac{I}{I_0} = 10^{-\qty{4.92}{}} = \qty{1.2}{} \times 10^{-5}. $$
Cứ 83 000 phần ánh sáng đỏ thì một phần đi qua được. Cốc thứ ba có một phần trăm lượng phẩm màu, độ hấp thụ cũng bằng một phần trăm, 0,049, và 89 phần trăm ánh sáng đi qua. Ở cốc thứ tư chỉ thiếu 1,1 phần trăm, và không con mắt nào thấy được. Đó chính là đường ranh giới trong @sec:sol-two-ends, nơi màu kết thúc.
:::

## Điện thoại đếm ánh sáng đỏ {#sec:sol-phone}

Mắt giỏi nhận ra "tối hơn" nhưng kém khi hỏi "tối hơn bao nhiêu". Máy ảnh của điện thoại thì cho một con số. Mỗi điểm ảnh có ba con số, cho đỏ, lục và lam, từ 0 đến 255. Phẩm màu của chúng ta lấy ánh sáng đỏ, nên hãy đọc số đỏ. Số lam hầu như không đổi, và vì thế nước trông có màu xanh. @fig:sol-phone-colorimeter cho thấy cách bố trí.

::: figure fig:sol-phone-colorimeter {fig=p2-02-phone-colorimeter width=1}
(a) Bộ dụng cụ nhìn từ trên xuống. (b) Cái mà điện thoại thấy, với các số đỏ cho một cốc có 10 phần trăm lượng mực của cốc một. Tính cho một phẩm màu tuân theo @eq:sol-beer-lambert.
:::

Trong ảnh của điện thoại, số đỏ là 231 với nước thường và 139 với nước xanh. Vậy ánh sáng là $139/231 = 60$ phần trăm phải không? Không, và chỗ này rất dễ nhầm.

::: pitfall pit:sol-pixel-is-not-light (Một nửa con số không phải là một nửa ánh sáng)
Con số trong tệp ảnh được làm ra cho mắt và cho màn hình, không phải để đếm. Trong định dạng thông dụng, gọi là sRGB, một số $v$ từ 0 đến 255 thay cho phần
$$ \left( \frac{v/255 + \qty{0.055}{}}{\qty{1.055}{}} \right)^{\qty{2.4}{}} $$
của ánh sáng mạnh nhất, nếu $v$ lớn hơn 10 [@css2026]. Vậy 128 thay cho 22 phần trăm chứ không phải 50. Với 231, quy tắc cho 0,80, và với 139 nó cho 0,26. Cốc xanh cho $0{,}26/0{,}80 = 32$ phần trăm đi qua, và độ hấp thụ của nó là 0,49.
:::

Ngoài ra, nhiều điện thoại còn chỉnh ảnh cho đẹp hơn, và bạn không thấy được chúng chỉnh ra sao. Hãy cho cả hai cốc vào cùng một bức ảnh, để mọi sự chỉnh sửa tác động lên cả hai. Và đừng tin ngay điện thoại: hãy thử nó với những cốc mà bạn đã biết.

## Bảy cốc bạn đã biết {#sec:sol-known-glasses}

Bạn không biết trong lọ của mình có bao nhiêu phẩm màu, cũng không biết điện thoại xử lí màu đỏ ra sao. Bạn cũng không cần biết hai điều ấy. Hãy gọi cốc đầu tiên là dung dịch gốc, rồi pha các cốc có 0, 2, 4 và cứ thế đến 12 phần trăm của nó, như ở mục pha loãng. Đo độ hấp thụ của từng cốc và vẽ nó theo tỉ lệ phần trăm. Đó là một [[calibration-line>|đường chuẩn]]. @fig:sol-calibration-line có một đường như thế, do máy tính tạo ra.

::: figure fig:sol-calibration-line {fig=p2-02-calibration-line width=1}
Mô phỏng, không phải đo. Phía trên: bảy cốc đã biết, đường thẳng qua chúng, và một cốc chưa biết được đọc nhờ đường ấy. Phía dưới: mỗi điểm nằm cách đường thẳng bao xa. Chương trình đã cho 7,0 phần trăm vào cốc chưa biết.
:::

Bây giờ một người thứ hai pha một cốc và không cho bạn biết trong đó có gì. Độ hấp thụ của nó là 0,347. Từ đó đi ngang sang đường thẳng rồi xuống trục, bạn đọc được 7,2 phần trăm. Các điểm nằm trên hay dưới đường thẳng khoảng 0,007, và trên trục, điều đó thành độ không đảm bảo 0,15 phần trăm. Vậy câu trả lời là $7{,}2 \pm 0{,}2$ phần trăm. Chương trình đã cho vào 7,0. Lệch hơn một độ không đảm bảo một chút thì không phải là lỗi: cứ khoảng năm bộ số liệu thì có một bộ lệch bằng ngần ấy hoặc hơn.

Trước khi tin bất cứ đường thẳng nào, hãy nhìn phần dưới của hình. Khi các khoảng lệch lên xuống không theo trật tự gì, đường thẳng khớp. Nếu chúng uốn thành một vòng cung thì đường thẳng không khớp.

## Tối quá thì không đếm được {#sec:sol-too-dark}

Sao không dùng luôn dung dịch gốc? Nó có nhiều phẩm màu nhất, vậy phải cho con số tốt nhất chứ. @fig:sol-line-bends cho thấy chuyện gì xảy ra.

::: figure fig:sol-line-bends {fig=p2-02-line-bends width=1}
Tính cho một điện thoại nhận 1 phần trăm ánh sáng đỏ từ bên hông. Đường nét đứt là @eq:sol-beer-lambert. Các ô vuông có màu tính được của các cốc.
:::

Một phần ánh sáng đến được điện thoại mà không đi qua phẩm màu. Nó đi vòng quanh cốc hoặc hắt ra từ miệng cốc, và được gọi là [ánh sáng lạc]{.idx}. Giả sử nó là 1 phần trăm. Với một cốc nhạt thì chẳng đáng gì. Nhưng ở dung dịch gốc, trong 83 000 phần chỉ một phần đi qua được, nên điện thoại chỉ thấy 1 phần trăm ánh sáng lạc và không thấy gì khác. Nó báo độ hấp thụ 2,0 cho mọi cốc tối, và cốc 60 phần trăm trông y như cốc 100 phần trăm.

Số đỏ của điện thoại còn một nhược điểm thứ hai. Nó gom cả một dải màu rộng, mà phẩm màu nuốt vài màu trong đó rất tốt và vài màu khác rất kém. Những màu bị nuốt kém cứ đi qua và gây tác dụng như ánh sáng lạc.

Quy tắc làm việc thì ngắn. Giữ độ hấp thụ trong khoảng từ 0,1 đến 1. Khi một cốc quá tối, hãy pha loãng nó một số lần đã biết rồi đo lại. Đổi lại, bạn chỉ phải dùng @eq:sol-dilution thêm một lần.

Và chất lỏng phải trong. Trong một chất lỏng đục, các hạt hắt ánh sáng sang bên, và máy đo tính phần ấy như đã bị nuốt. Đám mây trắng magnesium carbonate sẽ có độ hấp thụ lớn mà chẳng có màu gì.

::: check chk:light-as-a-meter
1. Một cốc có độ hấp thụ 0,70 với ánh sáng đỏ. Bạn đặt hai cốc như thế nối tiếp nhau. Độ hấp thụ của cả hai là bao nhiêu, và bao nhiêu phần ánh sáng đi qua?
2. Bạn nhìn qua một cái cốc từ bên hông, nơi nó rộng 6 cm, rồi nhìn từ trên xuống qua 12 cm của cùng chất lỏng ấy. $A$ thay đổi thế nào?
3. Với một phẩm màu vàng, thứ lấy đi ánh sáng lam, bạn dùng con số nào trong ba con số của điểm ảnh?
4. Đường chuẩn của bạn có các điểm 0; 0,30; 0,58; 0,81; 0,98 cho 0, 6, 12, 18, 24 phần trăm. Bạn thấy gì, và bạn làm gì?
5. Chuẩn độ cần một phản ứng, còn máy đo màu cần một phẩm màu. Bạn chọn cách nào cho giấm, và cách nào cho một thứ nước uống thể thao màu xanh?
:::
