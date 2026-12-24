---
title: Bạc đếm chloride
source: content/A1-quantitative-analysis/09-precipitates-and-gravimetry/04-silver-counts-chloride.md
source_hash: 1df5efa0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái lọc, một cái tủ sấy và ba lần cân mất cả một ngày. Nhưng bản thân phản ứng thì xong trong chốc lát. Bạn không thể đếm các ion bạc đi vào, và để chất rắn nằm yên ở chỗ của nó hay sao?

## Đừng cân, hãy đếm {#sec:grv-count}

Bạn có thể. Đó là một phép chuẩn độ, như trong các chương trước. Dung dịch trong burette là silver nitrate, và nồng độ của nó đã biết. Mỗi ion bạc lấy một ion chloride. Khi mọi chloride đều có bạn cặp, thể tích trên burette nói đã có bao nhiêu.

Trang này kể một phòng thí nghiệm làm việc ra sao. Silver nitrate gây bỏng da và mắt, và nó nguy hiểm cho sinh vật dưới nước [@pubchem2026]. Vì vậy những người làm việc này đeo kính và găng tay, và không một chút nào của nó đi xuống bồn rửa.

Một đường cong ở Chương 5 đi dọc theo trục pH, vì câu hỏi là còn lại bao nhiêu $\ce{H+}$. Ở đây câu hỏi là còn lại bao nhiêu bạc và bao nhiêu chloride, nên chúng ta lấy cùng loại con số ấy cho chúng:
$$ \mathrm{pAg} = -\lg \frac{[\ce{Ag+}]}{\unit{mol/L}}, \qquad \mathrm{pCl} = -\lg \frac{[\ce{Cl-}]}{\unit{mol/L}} . $$
Chừng nào còn silver chloride rắn, hai con số này có một tổng không đổi. Từ $K_\mathrm{sp} = 1{,}8 \times 10^{-10}$ (@law:sto-ksp) suy ra
$$ \mathrm{pAg} + \mathrm{pCl} = \qty{9.74}{} . $$ {#eq:grv-sum}
Nếu một con số đi lên thì con số kia đi xuống đúng chừng ấy.

::: example ex:grv-silver-curve (Bốn điểm của một đường cong bạc)
Một bình chứa 50,0 mL dung dịch có 0,0500 mol/L chloride. Silver nitrate 0,100 mol/L đi vào. Hãy tìm pCl lúc đầu, ngay trước điểm cuối, ở điểm cuối, và ngay sau đó.

*Điểm cuối.* Bình chứa $50{,}0 \times 0{,}0500 = 2{,}50$ mmol chloride. Chừng ấy cần 25,0 mL.

*Lúc đầu* $[\ce{Cl-}] = 0{,}0500$ mol/L, và pCl là 1,30.

*Ở 24,9 mL* trong bình có 2,49 mmol bạc, và 0,010 mmol chloride không có bạn cặp. Thể tích là 74,9 mL. Vậy $[\ce{Cl-}] = 0{,}010/74{,}9 = 1{,}34 \times 10^{-4}$ mol/L, và pCl là 3,87.

*Ở 25,0 mL* không thừa bên nào cả. Cả hai nồng độ là $\sqrt{K_\mathrm{sp}} = 1{,}34 \times 10^{-5}$ mol/L, và pCl là 4,87.

*Ở 25,1 mL* thừa 0,010 mmol bạc, trong 75,1 mL. Vậy $[\ce{Ag+}] = 0{,}010/75{,}1 = 1{,}33 \times 10^{-4}$ mol/L, và pAg là 3,88. Lấy thêm một chữ số trong @eq:grv-sum, pCl là $9{,}745 - 3{,}876 = 5{,}87$.

*Nhìn lại.* Từ 24,9 đến 25,1 mL, pCl leo lên 2,00. Trong cả nửa đầu của phép chuẩn độ, từ 0 đến 12,5 mL, nó leo lên 0,40.
:::

@fig:grv-pag-curve cho thấy cả hai con số. Hai đường cong là ảnh gương của nhau, và chúng cắt nhau ở điểm cuối.

::: figure fig:grv-pag-curve {fig=a1-09-pag-curve interactive=silver-step width=1}
Phép chuẩn độ của @ex:grv-silver-curve. pCl đi lên, pAg đi xuống, và chúng cắt nhau ở 25,0 mL, nơi cả hai là 4,87. Trong bản web, bạn có thể cho silver nitrate vào theo từng bước 0,1 mL.
:::

Trong lúc ấy bạn thấy gì trong bình (@fig:grv-silver-step)? Màu trắng, rồi thêm màu trắng. Chất rắn tăng cùng nhịp với thể tích, đều đặn, và nó không báo hiệu gì ở 25 mL. Mọi chuyện xảy ra ở điểm cuối đều xảy ra trong phần trong của chất lỏng, với vài ion còn sót lại.

::: figure fig:grv-silver-step {fig=a1-09-silver-step width=1}
Cái bình ở bốn thời điểm của phép chuẩn độ. Chất rắn tăng đều cho đến 25 mL rồi dừng. Chloride còn lại trong nước giảm càng lúc càng nhanh. Các số nhỏ đếm ion trong hình vẽ, không phải trong một cái bình thật.
:::

Cú nhảy cao bao nhiêu thì tuỳ vào tích số tan. Tích số tan càng nhỏ thì cú nhảy càng cao. Với iodide thay cho chloride, pAg giảm từ 12,20 xuống 3,88 trong khoảng từ 24,9 đến 25,1 mL.

## Ba thứ trong một bình {#sec:grv-order}

Bây giờ hãy lấy một bình có iodide, bromide *và* chloride, mỗi thứ 0,0500 mol/L. Cả ba đều tạo chất rắn với bạc. Chúng có rơi xuống cùng nhau không?

Mỗi chất rắn bắt đầu khi tích của hai nồng độ đạt đến $K_\mathrm{sp}$ của riêng nó. Ba con số cách nhau rất xa: $8{,}5 \times 10^{-17}$ cho silver iodide, $5{,}4 \times 10^{-13}$ cho silver bromide, $1{,}8 \times 10^{-10}$ cho silver chloride. Vậy silver iodide cần ít bạc nhất và rơi xuống trước.

::: example ex:grv-two-halides (Còn lại bao nhiêu thứ thứ nhất?)
Một dung dịch chứa 0,0500 mol/L iodide và 0,0500 mol/L chloride. Bạc đi vào chậm. Mỗi chất rắn bắt đầu ở nồng độ bạc nào? Khi chloride bắt đầu rơi xuống thì còn bao nhiêu iodide ở dạng tan? Hãy bỏ qua việc thể tích tăng lên một chút.

Silver iodide bắt đầu ở
$$ [\ce{Ag+}] = \frac{\qty{8.5}{} \times 10^{-17}}{\qty{0.0500}{}} = \qty{1.7e-15}{mol/L} $$
và silver chloride ở
$$ [\ce{Ag+}] = \frac{\qty{1.8}{} \times 10^{-10}}{\qty{0.0500}{}} = \qty{3.6e-9}{mol/L} . $$
Ở thời điểm thứ hai này, trong bình vẫn còn silver iodide rắn, nên tích của nó cũng đúng:
$$ [\ce{I-}] = \frac{\qty{8.5}{} \times 10^{-17}}{\qty{3.6}{} \times 10^{-9}} = \qty{2.4e-8}{mol/L} . $$
*Nhìn lại.* Trong hai triệu ion iodide còn lại một. Chloride chờ cho đến khi gần như toàn bộ iodide đã đi.
:::

Vì vậy đường cong của hỗn hợp có dạng bậc thang (@fig:grv-halides). Mỗi halide có một bậc, và khoảng cách giữa hai bậc là thể tích dành cho một trong số chúng.

::: figure fig:grv-halides {fig=a1-09-halides-in-order width=1}
50 mL có iodide, bromide và chloride, mỗi thứ 0,0500 mol/L, chuẩn độ bằng dung dịch bạc 0,100 mol/L. Đường này được tính với ba tích số tan, như thể mỗi chất rắn đều tinh khiết.
:::

::: figure fig:grv-second-begins {fig=a1-09-when-the-second-begins width=1}
Thời điểm chất rắn thứ hai bắt đầu. Trong hình vẽ, không còn ion iodide nào trong nước, còn trong một cái cốc thật thì còn một trong hai triệu.
:::

Ba bậc không sắc như nhau. Giữa bromide và chloride, hai tích số tan chỉ khác nhau khoảng 330 lần. Khi chloride bắt đầu thì 0,3 phần trăm bromide vẫn còn ở dạng tan. Với nhiều câu hỏi, thế là đủ tốt.

Nhưng hãy nhìn những chữ cuối dưới @fig:grv-halides: *như thể mỗi chất rắn đều tinh khiết*. Từ @fig:grv-crystal-guest, bạn đã biết rõ hơn thế. Bromide và chloride ngồi trong cùng một tinh thể, ở cùng những chỗ như nhau. Vì vậy trong một bình thật, chloride đi vào silver bromide trước lượt của nó, như một người khách, và bậc thứ hai đến hơi muộn. Phép tính không biết gì về chuyện này. Nó chỉ biết những gì bạn đã nói với nó.

## Ai nhìn thấy điểm cuối? {#sec:grv-ends}

Chất rắn không báo hiệu gì, nên phải có ai khác làm việc đó. Có ba cách (@fig:grv-three-ends).

*Một màu thứ hai.* Ngay từ đầu, trong bình đã có một ít chromate màu vàng. Silver chromate tan tốt hơn silver chloride, nên nó phải chờ. Khi chloride đã hết, các ion bạc tiếp theo gặp chromate, và một chất rắn màu nâu đỏ hiện ra. Đây là cách của Mohr. Nó hơi muộn, lần nào cũng thế, vì phải thêm một ít bạc nữa thì người ta mới nhìn thấy màu. Vì vậy nhà hoá học chuẩn độ cả nước không có chloride, rồi trừ thể tích ấy đi [@harveyac21grav, Section 9.5]. Các chromate có thể gây ung thư [@pubchem2026], và đó là một lí do tốt để chọn một trong hai cách kia.

*Một chất màu trên bề mặt.* Đây là cách của Fajans, và nó dùng điều bạn đã biết về bề mặt. Trước điểm cuối, các hạt có thừa chloride trên bề mặt. Chúng âm, và chất màu cũng âm, nên nó đứng ngoài. Sau điểm cuối, các ion bạc ngồi trên hạt, chất màu đến với chúng, và trên bề mặt nó có một màu khác. Thứ gây phiền ở @sec:grv-three-places thì ở đây lại là tín hiệu.

*Một điện cực.* Một sợi dây bạc có một điện thế đi theo pAg. Nó đọc được cả đường cong, kể cả khi có ba bậc trong đó, và nó làm việc được trong nước nâu hay nước đục. Chương 12 nói về nó.

::: figure fig:grv-three-ends {fig=a1-09-three-ends width=1}
Ba cách nhìn thấy điểm cuối của một phép chuẩn độ bằng bạc, trước và sau điểm ấy.
:::

::: check chk:grv-order-of-falling
@fig:grv-check-order cho thấy ba phép chuẩn độ bằng dung dịch bạc 0,100 mol/L. Mỗi bình chứa 25,0 mL.

1. Trong mỗi bình có bao nhiêu halide?
2. Những bình nào có iodide? Làm sao bạn biết?
3. Có một bình chứa hai halide. Tỉ số giữa hai lượng chất của chúng là bao nhiêu?
4. Một bình có bromide và chloride cho thể tích của bậc *thứ nhất* hơi quá lớn. Loại khách nào là lí do?
:::

::: figure fig:grv-check-order {fig=a1-09-check-order-of-falling width=1}
Dùng cho phần kiểm tra. Ba đường cong, tính với các tích số tan của mục này.
:::
