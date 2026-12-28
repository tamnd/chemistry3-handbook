---
title: Đuôi dài hơn, muối nhiều hơn
source: content/P8-surface-and-colloid-chemistry/08-heads-and-tails/05-longer-tail-more-salt.md
source_hash: c341b5f8
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có hai loại xà phòng. Đầu của chúng giống nhau, còn đuôi của loại này dài hơn đuôi của loại kia hai carbon. Để những quả cầu đầu tiên hình thành, loại đuôi dài chỉ cần một phần tư lượng của loại kia. Bốn lần, vì hai carbon. Bạn có đoán được carbon thứ ba làm gì không?

## Mỗi mắt xích làm giảm một nửa {#sec:mcl-chain}

::: figure fig:mcl-half-for-each-link {fig=p8-08-half-for-each-link width=1}
Nơi các quả cầu bắt đầu, theo số carbon trong đuôi. Trên thang bên trái, mỗi bậc đi lên là nhân với mười.
:::

Năm điểm tròn trong @fig:mcl-half-for-each-link là các sulfate có 8, 10, 12, 14 và 16 carbon, tất cả ở 40 °C [@mukerjee1971]. Chúng có cùng một cái đầu và cùng ion natri. Từ điểm đầu đến điểm cuối, cmc giảm từ 136 xuống 0,52 mmol/L, tức 260 lần. Vậy mà các điểm đứng thành một hàng, thẳng đến mức bạn đặt được cái thước lên chúng.

::: law law:mcl-chain (Đường thẳng của những cái đuôi) {evidence=lab:mcl-one-link-more lean="none: một định luật tự nhiên, tìm ra qua đo đạc"}
Trong một họ chất hoạt động bề mặt có cùng đầu và đuôi thẳng, logarit của cmc giảm theo một đường thẳng khi đuôi dài ra:
$$ \log_{10}\frac{c_\mathrm{cmc}}{\qty{1}{mol/L}} = L_0 - B\,n_\mathrm C . $$ {#eq:mcl-chain}
$n_\mathrm C$ là số carbon trong đuôi. $L_0$ thuộc về cái đầu: nó là logarit ứng với một cái đuôi không có carbon nào, thứ chỉ có trên giấy. $B$ cho biết thêm một carbon thì có tác dụng gì. Đường thẳng đúng với những cái đuôi từ khoảng 8 đến 16 carbon.
:::

::: example ex:mcl-chain (Từ năm điểm đến một lời đoán)
*Câu hỏi.* Với các sulfate ở 40 °C, đường thẳng tốt nhất có $L_0 = 1{,}54$ và $B = 0{,}301$. Thêm một carbon thì có tác dụng gì? Bạn dự đoán cmc bằng bao nhiêu với cái đuôi 13 carbon?

*Một carbon.* $10^{-0{,}301} = 0{,}500$. Mỗi carbon làm cmc giảm một nửa. Điều này dễ nhớ, và nó giải thích hệ số bốn cho hai carbon.

*Mười ba.* $1{,}54 - 0{,}301 \times 13 = -2{,}37$, và $10^{-2{,}37} = \qty{4.3e-3}{mol/L}$, tức 4,3 mmol/L.

*Kiểm tra bằng những điểm mà đường thẳng chưa thấy.* Cùng bảng ấy có cái đuôi 9 carbon với 64,6 mmol/L và cái đuôi 11 carbon với 16,0, cả hai ở 21 °C. Đường thẳng cho 68 và 17. Nó cao hơn 5 hay 6 phần trăm, và nó được lập ở 40 °C.

*Nhìn lại.* 4,3 phải nằm giữa các giá trị cho 12 và 14, tức là 8,6 và 2,2. Đúng như vậy, và nó bằng một nửa giá trị thứ nhất, gấp đôi giá trị thứ hai.
:::

Vì sao lại là một đường thẳng của *logarit*? Ở @sec:mcl-price bạn đã thấy rằng logarit của cmc là một năng lượng, phần được của một phân tử khi nó đi từ nước vào quả cầu. Vậy đường thẳng nói một điều đơn giản: *mỗi nhóm CH₂ mang lại cùng một phần được, dù nó ngồi ở đâu trong đuôi.* Mười hai mắt xích mang lại mười hai lần phần được của một mắt xích.

::: example ex:mcl-per-link (Một mắt xích đáng giá bao nhiêu)
*Câu hỏi.* Một nhóm CH₂ mang lại bao nhiêu kilôjun?

*Thử lần đầu.* Hệ số 2 ứng với một năng lượng $RT\ln 2$. Ở 40 °C, với $RT = \qty{2.60}{kJ/mol}$, đó là 1,8 kJ/mol.

*Nhưng một cái đầu có điện tích kéo theo bạn đi kèm.* Khi nó vào quả cầu, 0,69 ion natri đi cùng (@sec:mcl-price), và chúng cũng bỏ sự tự do của mình. Theo @thm:mcl-energy, cả bước này đáng giá gấp $(1 + 0{,}69)$ lần:
$$ \qty{1.69}{} \times \qty{1.80}{kJ/mol} = \qty{3.0}{kJ/mol} . $$

*Nhìn lại.* Mỗi mắt xích đáng giá 1,2 lần $RT$, không hơn sự xô đẩy của nước là mấy. Một mắt xích không giữ được ai trong quả cầu. Mười hai mắt xích mang lại khoảng 36 kJ/mol, và vì thế một cái đuôi phải dài thì chất hoạt động bề mặt mới thành xà phòng. (Chúng tôi dùng phần 0,69 của 25 °C cho 40 °C. Nó thay đổi ít.)
:::

## Một cái đầu không có điện tích {#sec:mcl-no-charge}

Bây giờ bạn có thể đem điều này ra thử. Hãy lấy một cái đầu không có điện tích, ví dụ một loại đường. Nó không có natri đi cùng, nên hệ số $1 + \beta$ bằng 1. Nếu một nhóm CH₂ đáng giá 3,0 kJ/mol thì bây giờ, ở 25 °C, nó phải làm cmc đổi theo hệ số $e^{3{,}0/2{,}48} = 3{,}4$, không còn là 2 nữa.

::: figure fig:mcl-two-slopes {fig=p8-08-two-slopes width=1}
Ba họ. Với các đầu có điện tích, mỗi mắt xích chia cmc cho 2; với hai họ không có điện tích, chia cho 3,4 và 3,3.
:::

| Số carbon trong đuôi | đầu là đường, mmol/L | đầu là ether, mmol/L |
| ---: | ---: | ---: |
| 8 | 25 | 9,9 |
| 10 | 2,2 | 0,90 |
| 12 | 0,19 | 0,087 |

Table: Nơi các quả cầu bắt đầu, với hai họ có đầu không mang điện tích, ở 25 °C [@mukerjee1971].

Hãy lấy họ đường trong bảng. Từ 8 đến 12 carbon, cmc giảm từ 25 xuống 0,19, tức 132 lần cho bốn mắt xích. Căn bậc bốn của 132 là 3,39. Ta đã đòi 3,4. Họ kia, có đầu là một mạch ngắn chứa sáu nguyên tử oxygen, cho 3,27 (@fig:mcl-two-slopes).

Vậy một con số duy nhất, 3 kJ/mol cho mỗi CH₂, giải thích được hai độ dốc trông khác nhau. Đó là dấu hiệu tốt nhất rằng ý này đúng: *trong họ nào cái đuôi cũng làm cùng một việc. Cái đầu và các ion của nó quyết định bạn thấy được bao nhiêu phần của việc ấy.*

Hãy nhìn cả độ lớn nữa. Đuôi 12 carbon với đầu là đường cần 0,19 mmol/L, còn chính cái đuôi ấy với một sulfate cần 8,2, gấp 43 lần. Các đầu có điện tích đẩy nhau ra, và phải trả giá cho điều đó khi sáu mươi cái đầu ngồi trên một quả cầu nhỏ.

::: remark rem:mcl-area-of-a-link (Vẫn cái giá ấy, nhìn từ Tập B1)
Trong @rem:wat-buried-area, một nanômét vuông đuôi được giấu khỏi nước mang lại khoảng 10 kJ/mol. Khi ấy 3 kJ/mol là khoảng 0,3 nm² cho một mắt xích. Một mắt xích có nhiều diện tích thế không? Một mạch thẳng có 0,126 nm cho mỗi carbon (@ex:soa-size). Bán kính của nó khoảng 0,2 nm, và tâm của một phân tử nước còn ở cách thêm 0,14 nm nữa, nên chu vi là $2\pi \times 0{,}34 = \qty{2.1}{nm}$. Như thế mỗi mắt xích có 0,27 nm². Hai tập sách khớp nhau. Cả hai con số đều thô, nên đừng đòi chữ số thứ hai.
:::

## Muối che các đầu {#sec:mcl-salt}

Cái núm vặn thứ hai không nằm trong phân tử. Nó có trên mọi bàn bếp.

::: figure fig:mcl-salt-hides-heads {fig=p8-08-salt-hides-heads width=1}
Trái: nước không có muối. Các ion che điện tích ở xa, và các đầu giữ khoảng cách với nhau. Phải: khi có muối, đám mây ion mỏng, và các đầu ngồi gần nhau hơn.
:::

Mỗi cái đầu có điện tích có một đám mây ion quanh nó, và bề dày của đám mây là độ dài Debye (@def:com-debye-length). Trong nước không có muối, tại cmc, nó là 3,4 nm. Như thế là lớn hơn bán kính của quả cầu, nên mỗi đầu cảm thấy mọi đầu khác. Với 100 mmol/L muối ăn, nó là 0,96 nm. Các đầu không còn thấy nhau rõ nữa, một quả cầu tốn ít hơn, và nó hình thành sớm hơn (@fig:mcl-salt-hides-heads).

::: figure fig:mcl-cmc-with-salt {fig=p8-08-cmc-with-salt width=1}
Giá trị đo được cho natri dodecyl sulfate ở 25 °C với muối ăn, và đường của @eq:mcl-salt. Điểm đặc là từ dòng điện, điểm rỗng là từ một chất màu tan vào các quả cầu.
:::

Sớm hơn bao nhiêu? Bạn đã có công cụ. Trong @thm:mcl-energy, xà phòng tự do và natri tự do đứng trong cùng một tích, và tại cmc tích này cố định:
$$ c_\mathrm{cmc}\,\bigl(c_\mathrm{cmc} + c_\mathrm s\bigr)^{\beta} = \text{hằng số} . $$ {#eq:mcl-salt}
$c_\mathrm s$ là lượng muối bạn thêm vào. Natri của muối được tính chung với natri của xà phòng. Đây lại là sự tác dụng khối lượng của @law:far-mass-action: có nhiều bạn này hơn thì cần ít bạn kia hơn. Các điểm đo trong @fig:mcl-cmc-with-salt cho biết phần natri đi cùng quả cầu, và con số $\beta = 0{,}69$ của chúng ta từ đó mà ra.

::: example ex:mcl-salt (Một nhúm muối)
*Câu hỏi.* Natri dodecyl sulfate có cmc ở 8,2 mmol/L. Với 100 mmol/L muối ăn, nó thành bao nhiêu?

*Hằng số.* Khi không có muối, nó là $8{,}2 \times 8{,}2^{0{,}69} = 8{,}2^{1{,}69} = 35$, với các con số tính bằng mmol/L.

*Khi có muối.* Ta tìm $c\,(c + 100)^{0{,}69} = 35$. Thử lần đầu, bỏ $c$ nhỏ trong ngoặc: $100^{0{,}69} = 24$, nên $c = 35/24 = 1{,}46$. Với 101,46 trong ngoặc, con số chỉ đổi ở chữ số thứ ba.

*Nhìn lại.* Các giá trị đo được là từ 1,42 đến 1,49 mmol/L, bằng một chất màu và bằng dòng điện [@mukerjee1971]. Chưa đến sáu gam muối trong một lít nước, mà xà phòng đã bắt đầu tạo quả cầu ở một phần sáu của lượng cũ.
:::

::: derivation der:mcl-salt (Từ tích đến một đường thẳng) {lean="none: hai dòng đại số với logarit"}
Lấy logarit của @eq:mcl-salt:
$$ \log c_\mathrm{cmc} = \text{hằng số} - \beta\,\log\bigl(c_\mathrm{cmc} + c_\mathrm s\bigr) . $$
Vậy hãy vẽ $\log c_\mathrm{cmc}$ theo logarit của *toàn bộ* natri trong nước. Các điểm phải nằm trên một đường thẳng, và độ dốc của nó là $-\beta$. Bốn giá trị từ dòng điện cho $\beta = 0{,}69$, còn các giá trị từ một chất màu cho 0,65 đến 0,68. Với một cái đầu không có điện tích, $\beta$ bằng 0, và tích ấy nói rằng muối không làm gì cả. Gần đúng là như thế: loại xà phòng đầu đường có 8 carbon chỉ đi từ 25 xuống 17 mmol/L khi mỗi lít nước có nửa mol muối.
:::

Có hai điều cần cẩn thận. Nhiều muối hơn cũng làm các quả cầu lớn hơn, và cuối cùng chúng không còn là quả cầu nữa: Chương 9 của tập này đi theo chúng. Và một ion có hai điện tích, như calcium trong nước cứng, có tác dụng mạnh hơn natri nhiều. Nó thậm chí còn lấy được xà phòng ra khỏi nước (@sec:soa-one-takes-two).

## Xà phòng bị quá lạnh {#sec:mcl-cold}

Nhiệt độ là một cái núm vặn yếu. Với natri dodecyl sulfate, cmc có một thung lũng phẳng ở 25 °C, bằng 8,67 mmol/L ở 10 °C và 9,18 ở 50 °C. Bạn đã thấy lí do ở @sec:mcl-warm-and-cold: ở 25 °C bước này không nhận nhiệt, mà chính nhiệt mới làm một cân bằng dịch chuyển theo nhiệt độ.

Nhưng dưới một nhiệt độ nhất định, một chuyện khác xảy ra, và nó xảy ra đột ngột.

::: figure fig:mcl-cold-soap {fig=p8-08-cold-soap width=1}
Hai đường cắt nhau. Các điểm của cmc là số đo. Đường cho biết tan được bao nhiêu thì vẽ để nêu ý, sao cho nó cắt ở khoảng 10 °C.
:::

Xà phòng cũng có thể ở dạng tinh thể. Trong nước lạnh, một ít tan ra thành các phân tử đơn lẻ, phần còn lại vẫn là chất rắn. Nước ấm lên thì tan nhiều hơn. Ở một nhiệt độ, lượng tan được vừa bằng cmc (@fig:mcl-cold-soap). Từ đó trở đi, chất rắn có một lối thoát: nó đi vào các quả cầu, và nước nhận được gần như bao nhiêu cũng được. Nhiệt độ này gọi là *điểm Krafft* [@wikipediakraffttemperature2026]. Với natri dodecyl sulfate, nó ở gần 10 °C [@hammouda2013].

Bây giờ bạn thấy vì sao không ai làm cái đuôi dài hết mức có thể. Một cái đuôi dài hạ cmc, và như thế đỡ tốn xà phòng. Nhưng nó cũng bám nhau tốt hơn trong tinh thể, và điều đó nâng điểm Krafft lên [@wikipediakraffttemperature2026]. Một chất hoạt động bề mặt dùng cho nước lạnh phải có điểm Krafft thấp hơn nhiệt độ của nước, nếu không nó nằm dưới đáy và không làm gì cả. Những cái đuôi trong đời thường có 10 đến 18 carbon (@def:soa-surfactant), và hai quy tắc này giữ chúng ở đó từ hai phía.

## Cách đoán một cmc {#sec:mcl-guess}

Ba câu hỏi, theo thứ tự này, đưa bạn đến đủ gần cho phần lớn mục đích.

1. *Cái đầu có điện tích không?* Với đuôi 12 carbon, đầu có điện tích cần khoảng 8 mmol/L, đầu không có điện tích cần khoảng 0,1 hoặc 0,2.
2. *Đuôi dài bao nhiêu?* Với mỗi carbon nhiều hơn hay ít hơn 12, hãy chia hay nhân với 2 cho đầu có điện tích, và với một số lớn hơn 3 một chút cho đầu không có điện tích.
3. *Có muối không?* Chỉ hỏi với các đầu có điện tích: dùng @eq:mcl-salt.

Sau đó hãy tra giá trị đo được, nếu có. Đoán lệch 20 phần trăm là đoán tốt. Đoán lệch năm lần thì cho bạn biết rằng trong nước, hay trong chai, có thứ gì đó bạn chưa nghĩ đến.

::: check chk:mcl-chain
1. Một sulfate có 10 carbon có cmc ở 33 mmol/L. Bạn dự đoán bao nhiêu cho 13 carbon, tính nhẩm với không quá ba phép chia?
2. Một loại xà phòng đầu đường và một sulfate đều được thêm hai carbon. Với loại nào thì cmc giảm nhiều lần hơn, và vì sao?
3. Có người khuấy một thìa trà muối vào nước xà phòng có lượng xà phòng bằng một nửa cmc. Các quả cầu có thể xuất hiện không, dù không ai thêm xà phòng?
4. Một loại xà phòng có điểm Krafft ở 35 °C. Bạn thấy gì khi cho nó vào nước 20 °C, và trong nước ấy thiếu thứ gì?
:::
