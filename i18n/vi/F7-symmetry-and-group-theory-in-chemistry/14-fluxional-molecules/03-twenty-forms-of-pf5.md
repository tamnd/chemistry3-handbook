---
title: Hai mươi dạng của phosphorus pentafluoride
source: content/F7-symmetry-and-group-theory-in-chemistry/14-fluxional-molecules/03-twenty-forms-of-pf5.md
source_hash: c3b1f7a2
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại với năm nguyên tử fluorine. Cộng hưởng từ thấy một loại. Vậy mỗi nguyên tử phải lúc thì ở trên trục, lúc thì ở trong tam giác. Một nguyên tử đi từ chỗ này sang chỗ kia bằng cách nào? Ý nghĩ đầu tiên của phần lớn mọi người là một nguyên tử bỏ đi, rồi trở về ở một chỗ khác. Phổ trong hình đầu tiên của chương này nói ngược lại, và bạn đọc được điều đó từ một chi tiết nhỏ.

Tín hiệu duy nhất của $\ce{PF5}$ không phải là một vạch. Nó tách làm hai, và chính nguyên tử phosphorus làm việc này (@fig:flx-opening). Mỗi nguyên tử phosphorus là một nam châm nhỏ, chỉ cùng chiều hoặc ngược chiều với nam châm lớn, và các nguyên tử fluorine gắn với nó cảm thấy điều ấy. Nếu một nguyên tử rời phosphorus của mình để đến với một nguyên tử phosphorus khác, nó sẽ cảm thấy lúc thế này, lúc thế kia, và hai vạch sẽ thành một, theo quy tắc ở @prop:flx-shutter. Chúng vẫn là hai. **Các nguyên tử fluorine đổi chỗ mà không rời nguyên tử phosphorus của mình.**

## Đường Berry {#sec:flx-berry}

Năm 1960, R. Stephen Berry đề xuất cách làm được việc này [@berry1960]. Không liên kết nào đứt. Hai góc làm hết mọi việc.

Hãy chọn một nguyên tử của tam giác. Nó sẽ ở nguyên chỗ, và ta gọi nó là *nguyên tử trụ*. Để nó chỉ về phía bạn. Còn lại bốn nguyên tử, hai trên trục và hai trong tam giác, và hai cặp ấy nằm chéo chữ thập với nhau.

- Hai nguyên tử trên trục làm với nhau một góc 180°. Hãy bẻ chúng ra xa bạn, cho đến khi góc còn 120°.
- Hai nguyên tử trong tam giác làm với nhau một góc 120°. Cùng lúc ấy, hãy dang chúng ra, cho đến khi góc là 180°.

Nhìn lại xem. Có một trục thẳng, và có một tam giác. Bạn thấy hình dạng cũ, chỉ là nó đang nằm nghiêng. *Hai nguyên tử của trục nay ở trong tam giác, và hai nguyên tử của tam giác nay ở trên trục.*

::: figure fig:flx-two-places {fig=f7-14-two-places-in-pf5 width=1 interactive=two-places-in-pf5}
Hình dạng khi đứng yên. Hai nguyên tử nằm trên trục, và ba nguyên tử nằm trong tam giác.
:::

::: figure fig:flx-berry {fig=f7-14-way-of-berry width=1 interactive=way-of-berry}
Đường Berry. Nguyên tử 3 là trụ. Góc giữa 1 và 2 khép lại từ 180° còn 120°, và góc giữa 4 và 5 mở ra từ 120° thành 180°.
:::

Ở nửa đường, cả hai góc đều là 150°. Lúc ấy không phân biệt được bốn nguyên tử kia nữa, và hình dạng là một hình chóp đáy vuông, với nguyên tử trụ ở đỉnh. Nhóm của nó là $\mathrm{C_{4v}}$. Đây là điểm cao nhất của con đường. Một phép tính đặt nó chỉ cao hơn hình dạng đứng yên khoảng 15 kJ/mol [@cass2005]. Mỗi liên kết trong bốn liên kết làm một góc 105° với liên kết ở đỉnh (@fig:flx-halfway).

::: figure fig:flx-halfway {fig=f7-14-halfway-is-a-pyramid width=1 interactive=halfway-is-a-pyramid}
Nửa đường. Phép quay 90° thuộc về hình dạng này, và không thuộc về các hình dạng ở hai đầu con đường.
:::

Con đường này rẻ là có lí do. Các nguyên tử chỉ chuyển động ít. Mỗi nguyên tử trong bốn nguyên tử chỉ quay 30° quanh nguyên tử phosphorus, và không có hai nguyên tử nào phải đi vượt qua nhau.

## Có bao nhiêu dạng? {#sec:flx-count}

Hãy cho năm nguyên tử các số từ 1 đến 5. Bây giờ bạn phân biệt được những gì mà cộng hưởng từ không phân biệt được. Ở đầu chương, bạn đã viết ra một con số chưa?

::: derivation der:flx-count-of-forms (Đếm các dạng) {lean="none: sẽ nối với Lean sau"}
Một hình dạng có $n$ chỗ, và bạn có $n$ nguyên tử mang số. Có
$$ n! = n \times (n-1) \times \dots \times 2 \times 1 $$
cách đặt các nguyên tử vào các chỗ. Chỗ thứ nhất được chọn trong $n$ nguyên tử, chỗ thứ hai được chọn trong $n-1$ nguyên tử còn lại, và cứ thế tiếp tục.

Đếm như vậy là quá nhiều. Giả sử hình dạng có $t$ phép quay, tính cả $E$. Hãy lấy một cách đặt các số rồi quay nó. Bạn được $t$ hình vẽ của cùng một thứ. Cả $t$ hình đều khác nhau, vì một phép quay để mọi số ở nguyên chỗ thì chính là $E$. Vậy $n!$ cách chia thành những đống $t$ cách, và không cách nào nằm trong hai đống, giống như các hàng theo một nhóm con ở @der:mtb-lagrange. Số dạng là
$$ \frac{n!}{t} . $$ {#eq:flx-forms}
Ở đây chỉ tính các phép *quay*. Bạn không thể làm một phép gương với phân tử cầm trong tay. Nếu hình dạng có gương, một dạng và ảnh của nó trong gương là hai dạng, trừ khi có một phép quay đưa dạng này thành dạng kia.
:::

::: example ex:flx-twenty-forms (Hai mươi dạng)
*Các cách đặt.* Năm nguyên tử và năm chỗ cho $5! = 120$.

*Các phép quay.* Nhóm $\mathrm{D_{3h}}$ có mười hai phép, và sáu trong đó là phép quay: $E$, hai phép quay 120° và ba phép quay nửa vòng.

*Các dạng.* $120/6 = 20$.

*Mỗi dạng một cái tên.* Muốn biết một dạng, chỉ cần biết hai nguyên tử nào nằm trên trục, và ba nguyên tử kia đi vòng theo chiều nào. Có mười cặp: 12, 13, 14, 15, 23, 24, 25, 34, 35 và 45. Hãy nhìn tam giác từ phía số *nhỏ hơn* trên trục, và đọc ba số kia từ nhỏ đến lớn. Nếu chúng tăng ngược chiều kim đồng hồ, viết dấu cộng. Nếu chúng tăng theo chiều kim đồng hồ, viết dấu trừ. Vậy 12+ và 12− là hai dạng có 1 và 2 trên trục. Chúng là ảnh trong gương của nhau. Mười cặp với hai dấu là 20, và phép đếm khớp.
:::

Nếu bạn đoán là mười thì bạn đã ở rất gần. Bạn đã thấy hai nguyên tử trên trục, mà chưa nghĩ đến cái tay của tam giác. Nếu bạn đoán là sáu mươi thì bạn đã chia cho một phép quay nửa vòng, chứ chưa chia cho cả sáu phép quay.

## Đi dạo giữa hai mươi dạng {#sec:flx-walk}

Từ mỗi dạng có ba bước đi, vì nguyên tử nào trong ba nguyên tử của tam giác cũng làm trụ được. Vậy hãy vẽ 20 điểm, và nối hai dạng nếu một bước dẫn từ dạng này sang dạng kia.

::: figure fig:flx-map {fig=f7-14-map-of-twenty-forms width=1}
Hai mươi dạng và 30 bước giữa chúng. Hai ô 12+ và 12− là ảnh trong gương của nhau.
:::

Không có mô hình thì đọc một bước như thế bằng cách nào? Hãy lấy dạng 12+. Các nguyên tử 3, 4 và 5 nằm trong tam giác. Nếu 3 là trụ thì 4 và 5 lên trục. Vậy cặp mới là 45. **Cặp mới trên trục luôn là hai nguyên tử của tam giác cũ không làm trụ.** Còn dấu thì phải cẩn thận hơn, và chúng tôi để một chương trình tìm cho cả 30 bước: ở đây là 45−.

::: example ex:flx-steps-of-berry (Xa bao nhiêu?)
Hãy bắt đầu ở 12+, đếm xem bạn đến được bao nhiêu dạng, và cần ít nhất bao nhiêu bước.

*Một bước.* Trụ 3 dẫn đến 45−, trụ 4 dẫn đến 35+, và trụ 5 dẫn đến 34−. Đó là 3 dạng.

*Hai bước.* Từ mỗi dạng trong ba dạng ấy có ba lối, và một lối dẫn trở về. $3 \times 2 = 6$ dạng mới.

*Ba bước.* Lại 6 dạng mới. Đáng lẽ có $6 \times 2 = 12$ lối, nhưng bây giờ đến mỗi dạng được từ hai phía.

*Bốn bước.* Thêm 3 dạng.

*Năm bước.* Còn lại một dạng. Đó là 12−, ảnh trong gương.

*Kiểm tra lại.* $1 + 3 + 6 + 6 + 3 + 1 = 20$. Không dạng nào là không đến được.
:::

::: figure fig:flx-distance {fig=f7-14-forms-by-distance width=1}
Có bao nhiêu dạng cách dạng 12+ 0, 1, 2, 3, 4 và 5 bước.
:::

Điều đáng ngạc nhiên là ảnh trong gương lại *xa nhất* trong tất cả. Người ta có thể nghĩ: hình dạng này có gương, vậy ảnh trong gương của nó phải ở gần. Nhưng hãy nhìn các cặp trên trục. Cặp sau một bước không có số nào chung với cặp trước bước ấy. Muốn đi từ 12+ đến 12−, bạn phải rời cặp 12 rồi trở lại với nó. Hai bước chỉ đưa bạn về nếu bạn làm ngược lại bước thứ nhất. Ba bước sẽ cần ba cặp, cặp nào cũng không có số chung với hai cặp kia. Như thế là sáu số khác nhau, mà bạn chỉ có năm. Còn bốn bước thì sao? Cặp đầu tiên sau 12 và cặp cuối cùng trước khi về 12 đều lấy từ 3, 4 và 5. Nếu đó là hai cặp khác nhau, chúng dùng hết cả ba số này, và cặp ở giữa chúng lại phải là 12. Vậy bạn cần ít nhất năm bước (@fig:flx-five-steps).

::: figure fig:flx-five-steps {fig=f7-14-five-steps-to-the-mirror width=1}
Một đường ngắn nhất từ 12+ đến ảnh của nó trong gương: các cặp là 12, 45, 13, 24, 35 và 12. Nguyên tử trụ của mỗi bước được ghi trên mũi tên.
:::

Thế các nguyên tử có được trộn đều không? Hãy nhìn theo nguyên tử 1 trên đường này. Nó ở trên trục, trong tam giác, trên trục, trong tam giác, trong tam giác, rồi trên trục. Sau nhiều bước, nguyên tử nào cũng đã ở mỗi chỗ nhiều lần như những nguyên tử khác. Đó là điều cộng hưởng từ thấy: năm nguyên tử như nhau.

::: figure fig:flx-check-step {fig=f7-14-check-one-step width=1 interactive=check-one-step}
Cho phần tự kiểm tra: một dạng trước khi bước. Nguyên tử trụ được đánh dấu bằng một vòng tròn.
:::

## Ánh sáng hồng ngoại vẫn thấy hai {#sec:flx-still-two}

Ở nhiệt độ phòng, cứ khoảng $4\times10^{-11}$ giây một phân tử lại đi một bước như thế, nếu quy tắc đơn giản ở @exr:flx-how-many-steps là tốt. Đây là ước đoán về độ lớn, không phải một phép đo. Trong thời gian ấy, dao động chậm nhất của phân tử đã đi khoảng 200 nhịp. Vậy phổ hồng ngoại có thừa thời gian nó cần. Nó thấy một phân tử đứng yên, với hai loại chỗ.

::: figure fig:flx-infrared {fig=f7-14-infrared-still-sees-two width=1}
Các dao động đo được của $\ce{PF5}$ [@cccbdbfundamentals2022], và mỗi phương pháp được phép thấy những dao động nào trong $\mathrm{D_{3h}}$. Phía dưới là những gì một hình chóp đáy vuông sẽ cho thấy.
:::

Hãy đếm trong @fig:flx-infrared. Hình dạng đứng yên cần năm dải hồng ngoại, và có đúng năm dải. Hình chóp đáy vuông cần sáu dải hồng ngoại, và chín dải trong ánh sáng tán xạ Raman. Vậy cái mà ánh sáng hồng ngoại thấy không phải là hình dạng ở nửa đường. Nó cũng không phải là một phân tử có năm liên kết bằng nhau.

::: figure fig:flx-error-mean {fig=f7-14-error-average-is-a-molecule width=1}
Năm liên kết bằng nhau, liên kết dài và liên kết ngắn đều được đưa về trung bình của chúng. Không phân tử $\ce{PF5}$ nào có hình dạng này vào bất kì lúc nào.
:::

::: misconception mis:flx-mean-structure (Cấu trúc là trung bình)
**Ý nghĩ ấy:** "Cộng hưởng từ thấy năm nguyên tử như nhau, vậy thật ra $\ce{PF5}$ có năm liên kết bằng nhau." **Sự thật:** Trung bình của nhiều bức ảnh không nhất thiết là một trong các bức ảnh ấy. Một gia đình có 1 con và một gia đình có 4 con thì trung bình mỗi nhà có 2,5 con, và chưa ai gặp một gia đình như thế. *Tín hiệu* trung bình là có thật, và dụng cụ đã đo được nó. Nhưng đằng sau nó không có phân tử nào mang *hình dạng* trung bình (@sec:flx-still-two). (Chúng tôi không biết nghiên cứu nào đếm xem người ta hay nghĩ như thế đến đâu. Chúng tôi ghi lại vì đây là một chỗ dễ nhầm.)
:::

Thêm một phân tử nữa cho thấy đây không phải là trò riêng của fluorine. Trong iron pentacarbonyl, $\ce{Fe(CO)5}$, năm nhóm $\ce{CO}$ nằm quanh một nguyên tử sắt, cũng ở hai loại chỗ ấy. (Chất này là một chất lỏng độc, và chỉ các phòng thí nghiệm làm việc với nó.) Cộng hưởng từ của các nguyên tử carbon thấy một vạch, và ở −170 °C nó vẫn chỉ thấy một. Con đường ở đây thấp hơn con đường của $\ce{PF5}$: khoảng 10 kJ/mol. Con số này đến từ ánh sáng hồng ngoại. Các cú nhảy ở đây nhanh đến mức ngay cả các dải hồng ngoại cũng rộng ra một chút và chạy lẫn vào nhau khi nhiệt độ tăng. Từ sự thay đổi hình dáng của các dải, một nhóm nhà hoá học đã tính ra con đường cao bao nhiêu [@portius2019]. Với phân tử này, cộng hưởng từ chậm hơn hẳn, và ánh sáng hồng ngoại cũng suýt là quá chậm.

::: check chk:flx-berry
1. Trong dạng ở @fig:flx-check-step, nguyên tử 1 là trụ. Sau bước này, hai nguyên tử nào nằm trên trục?
2. Cần ít nhất bao nhiêu bước để đi từ dạng 25+ đến dạng 25−?
3. Một mô hình có các số 1, 1, 2, 3 và 4 trên các nguyên tử: hai nguyên tử cùng loại. Bây giờ có bao nhiêu dạng?
4. Có người đo hai vạch ở @fig:flx-opening tại một nhiệt độ cao hơn, và chúng đã thành một. Điều đó có thể có nghĩa gì?
:::
