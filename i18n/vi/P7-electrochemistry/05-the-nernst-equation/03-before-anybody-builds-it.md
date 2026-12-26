---
title: Trước khi có ai lắp nó
source: content/P7-electrochemistry/05-the-nernst-equation/03-before-anybody-builds-it.md
source_hash: 605ce9bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái pin nằm trên bàn, và chỉ nằm trên giấy. Bên trái là platinum với hydrogen 1 atm, bên phải là bạc có lớp phủ silver chloride. Cả hai sẽ đứng trong hydrochloric acid 0,01 mol/kg, ở 25 °C. Chưa ai rót gì vào. Bạn có thể viết lên giấy con số của đồng hồ, đủ mọi chữ số, hay không?

## Hai ranh giới, một acid {#sec:nst-two-borders}

Hãy đi từ ranh giới này đến ranh giới khác, như trên cầu thang của Chương 2.

*Bên trái.* Hydrogen cho electron và thành $\ce{H+}$. Thế của điện cực này là $0 + \frac{RT}{F}\ln a(\ce{H+})$. Acid loãng làm nó *âm hơn*.

*Bên phải.* Silver chloride nhận electron và thả chloride ra. Sản phẩm đứng dưới logarit, nên thế là $E^\circ - \frac{RT}{F}\ln a(\ce{Cl-})$. Acid loãng làm nó *dương hơn*.

::: figure fig:nst-two-borders {fig=p7-05-two-borders width=1}
Hai điện cực trong cùng một acid, từ hình trái sang hình phải thì acid loãng đi mười lần. Kim loại bên trái xuống, kim loại bên phải lên. Khoảng cách giữa chúng rộng ra hai lần. Các thế được tính cho 0,1 và 0,01 mol/kg, với một đám mây có cỡ ion 0,50 nm.
:::

Hai điện cực đi ra xa nhau. Vì thế cái pin này tính mỗi hệ số mười hai lần.

::: derivation der:nst-common-cell (Điện áp của cái pin có một acid) {lean="none: dùng hai lần định luật Nernst và một quy tắc của logarit"}
*Lấy hiệu.* Phải trừ trái, theo @law:nst-one-electrode:
$$ E = E^\circ - \frac{RT}{F}\ln a(\ce{Cl-}) - \frac{RT}{F}\ln a(\ce{H+}) = E^\circ - \frac{RT}{F}\ln\bigl[a(\ce{H+})\,a(\ce{Cl-})\bigr]. $$

*Một acid.* Mỗi ion trong hai ion có nồng độ molan $m$. Tích hai hoạt độ của chúng là $(\gamma_\pm m/m^\circ)^2$, và $m^\circ$ là 1 mol/kg.

*Kết quả.*
$$ E = E^\circ - \frac{2RT}{F}\ln\frac{m}{m^\circ} - \frac{2RT}{F}\ln\gamma_\pm. $$ {#eq:nst-common-cell}
:::

Bạn đã gặp dòng này ở @eq:com-cell, nhưng ở đó nó đến mà không có lí do. Hãy nhìn xem phép trừ đã làm gì cho ta. Hoạt độ của riêng ion hydrogen là một số không ai đo được, và của riêng chloride cũng thế. Trong pin chỉ xuất hiện *tích* của chúng. Cái pin này không bao giờ hỏi câu hỏi không có lời đáp ấy.

Nó cũng không có chỗ nào cho hai chất lỏng gặp nhau. Vậy chẳng còn gì mà ta không biết, nếu có ai cho ta $E^\circ$ và $\gamma_\pm$.

Bây giờ bạn trả lời được câu hỏi ở trang mở đầu. Từ 0,1 xuống 0,01 mol/kg, mỗi ranh giới cho ít hơn 59 mV một chút, và chúng cộng lại. Đồng hồ đi từ 0,352 lên 0,464 V. Câu trả lời là D. Nếu bạn chọn C, bạn có đúng hệ số nhưng quên mất một trong hai ranh giới. Nếu bạn chọn B, bạn nghĩ đến một trường hợp có thật: hai điện cực mà nửa phản ứng viết ra *đều* nhận, hoặc đều cho, cùng một loại ion. Khi ấy acid triệt tiêu thật, và trong @fig:nst-check-how-steep có một trường hợp như vậy.

## Viết con số ra giấy {#sec:nst-write-it-down}

Còn thiếu hai số đầu vào. Cho $E^\circ$ ta lấy 222,34 mV [@bates1954], và mục sau sẽ cho thấy nó từ đâu ra. Cho $\gamma_\pm$ ta lấy định luật có cỡ ion, $a = \qty{0.50}{nm}$. Chúng tôi không chỉnh cỡ này cho khớp với cái pin. Đó là cỡ trung bình mà Chương 3 dùng cho mọi muối, trước khi ta nhìn đến một điện áp nào.

::: example ex:nst-predict (Một điện áp trên giấy)
Với 0,0100 mol/kg ở 25 °C, cái pin chỉ bao nhiêu?

*Phần của lượng.* $-2 \times 25{,}693 \times \ln 0{,}0100 = \qty{236.64}{mV}$. Nếu không có đám mây nào, cái pin có $222{,}34 + 236{,}64 = \qty{458.98}{mV}$.

*Phần của đám mây.* $\ln\gamma_\pm = -1{,}175 \times 0{,}1000/(1 + 3{,}28\times0{,}50\times0{,}1000) = -0{,}1009$. Phần này cộng thêm $2\times25{,}693\times0{,}1009 = \qty{5.19}{mV}$.

*Trên giấy.* $\qty{464.17}{mV}$. Hãy viết số này ra trước khi bạn đọc tiếp.

*Trong phòng thí nghiệm.* 464,12 mV [@bates1954].
:::

Năm phần trăm của một milivôn. Phép thử này chưa thật độc lập, vì $E^\circ$ lấy từ chính trang giấy ấy. Cuối mục này ta sẽ làm lại, chỉ với hàng trên cùng.

::: figure fig:nst-prediction-first {fig=p7-05-prediction-first width=1}
Lời dự đoán, trước khi có các điểm. Điện áp của pin ở 25 °C theo nồng độ molan. Ba thuyết: không có đám mây, định luật giới hạn, và một đám mây có cỡ ion 0,50 nm. Hình tính ra.
:::

::: figure fig:nst-then-the-points {fig=p7-05-then-the-points width=1}
Bây giờ đến các điểm. Ở trên: tám điện áp đo được, đặt lên cùng các đường cong ấy. Ở dưới: dự đoán trừ số đo, tính bằng milivôn. Dải xám rộng 1 mV về mỗi phía. Số liệu từ [@bates1954].
:::

Trong hình trên, thuyết nào trông cũng tốt. Một cái thang từ 0,3 đến 0,6 V giấu được chỗ sai 5 mV, như bản đồ một nước giấu một con phố. Vì thế lúc nào cũng hãy vẽ cả phần còn dư.

## Bốn thuyết tính bằng milivôn {#sec:nst-four-theories}

| $m$, mol/kg | đo được, mV | không đám mây | định luật giới hạn | cỡ 0,50 nm | Davies |
| --- | --- | --- | --- | --- | --- |
| 0,001 | 579,09 | −1,79 | 0,11 | 0,02 | 0,03 |
| 0,002 | 544,18 | −2,50 | 0,20 | 0,01 | 0,04 |
| 0,005 | 498,40 | −3,81 | 0,46 | 0,02 | 0,08 |
| 0,01 | 464,12 | −5,14 | 0,89 | 0,04 | 0,15 |
| 0,02 | 430,19 | −6,83 | 1,71 | 0,10 | 0,27 |
| 0,05 | 385,79 | −9,51 | 3,98 | 0,36 | 0,59 |
| 0,07 | 369,57 | −10,58 | 5,38 | 0,55 | 0,75 |
| 0,1 | 352,33 | −11,67 | 7,41 | 0,89 | 0,99 |

Bốn cột cuối là dự đoán trừ số đo, tính bằng milivôn ở 25 °C. Hãy đọc bảng bằng cách đòi hỏi một milivôn. *Không có đám mây* thì bạn không bao giờ đạt được: ngay ở 0,001 mol/kg đã lệch 1,8 mV. *Định luật giới hạn* dùng tốt đến 0,01 mol/kg. *Cỡ ion* và công thức *Davies* dùng được đến 0,1. Những giới hạn này đáng nhớ. Chúng là của một muối có điện tích đơn, còn với ion có hai hay ba điện tích thì chúng đến sớm hơn nhiều.

Có một điều trong bảng đáng nhìn lại lần nữa. Định luật giới hạn sai về phía ngược lại so với khi không có đám mây. Nó bù quá tay. Vì thế chỗ sai của nó ở 0,1 mol/kg, 7,4 mV, chẳng tốt hơn 11,7 mV của trường hợp không có thuyết nào là bao. Một phép hiệu chỉnh đem dùng ngoài vùng của nó có thể làm hại không kém gì khi không hiệu chỉnh.

## Các con số từ đâu ra? {#sec:nst-seventy-seven}

Bây giờ hãy làm trò này cho cả trang giấy. Hàng trên cùng cho một điện áp ở mỗi nhiệt độ. Đặt nó vào @eq:nst-common-cell, và chỉ còn một ẩn là $E^\circ$. Rồi cũng dòng ấy cho ra bảy hàng còn lại. Các hằng số của đám mây đến từ hằng số điện môi và khối lượng riêng của nước sạch ở mỗi nhiệt độ [@iapws2011]. Trong @lab:nst-within-a-millivolt bạn sẽ tự tay làm một phần.

::: figure fig:nst-choose-the-size {fig=p7-05-choose-the-size width=1}
Bao nhiêu trong 77 điện áp bị che nằm trong khoảng 1 mV, với mỗi cỡ của ion. Cỡ 0 là định luật giới hạn. Với 0,50 nm thì là 76. Từ 0,55 đến 0,60 nm thì là tất cả. Tính từ [@bates1954].
:::

Chúng tôi có gian lận ở cỡ ion không? Nếu bạn được chọn $a$ sau khi đã nhìn trang giấy, bạn sẽ lấy 0,55 nm và được đủ 77. Chúng tôi lấy 0,50 nm, như ở Chương 3. Với cỡ của muối ăn, 0,47 nm, kết quả sẽ là 69. Vậy cỡ ion có quan trọng một chút, và phần lớn trang giấy không cần đến nó: *không* có cỡ nào thì 29 số đã nằm trong khoảng một milivôn.

Vậy 88 điện áp chỉ là 11 điện áp, một định luật và vài điều về nước. Một định luật có ích ở chỗ đó. Nó không thêm số vào một trang. Nó cất đi những số mà bạn không cần.

Và lại có một câu cần nói thật: các tác giả đã làm trơn trang số này. Ở mỗi nhiệt độ, họ chỉnh cho khớp với một định luật về đám mây, rồi in ra các giá trị trơn [@bates1954]. Một trang với các số đọc thô sẽ gồ ghề hơn. Những cái pin mà họ đo hai lần lệch nhau trung bình 0,18 mV, và số này nhỏ hơn một milivôn mà chúng ta đòi hỏi.

::: figure fig:nst-check-how-steep {fig=p7-05-check-how-steep width=1}
Cho câu hỏi 1 và 2. Điện áp của bốn cái pin theo logarit nồng độ của một dung dịch. Các chiều cao được dời đi để các đường không cắt nhau. Không có đám mây. Tính từ định luật.
:::

::: check chk:before-anybody-builds-it
1. Ở đường nào của @fig:nst-check-how-steep thì hai điện cực cùng đẩy về một phía, mỗi điện cực một electron? Đường nào là của một cái pin mà chỉ có một điện cực đồng đứng trong dung dịch thay đổi?
2. Một pin nhiên liệu có hydrogen ở một bên và oxygen ở bên kia, trong cùng một acid. Bên này cho $\ce{H+}$, bên kia nhận nó. Đó là đường nào?
3. Bạn rót vào cái pin của mục này acid 0,0101 thay vì 0,0100 mol/kg. Điện áp thay đổi bao nhiêu?
4. Lời dự đoán cho 0,01 mol/kg đúng đến 0,05 mV. Điều này có chứng tỏ rằng các ion giữ khoảng cách 0,50 nm với nhau không?
:::
