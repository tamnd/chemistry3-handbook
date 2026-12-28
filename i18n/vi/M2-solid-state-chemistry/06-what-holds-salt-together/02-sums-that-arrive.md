---
title: Những tổng đi đến nơi
source: content/M2-solid-state-chemistry/06-what-holds-salt-together/02-sums-that-arrive.md
source_hash: f2eb6069
translator: agent:vi-2026-12
reviewed_by: ""
---

## Thứ tự là một phần của tổng {#sec:hld-order}

Với ba con số thì cộng theo thứ tự nào cũng được. Với những dãy số vô tận, thứ tự có thể làm thay đổi kết quả. Hãy lấy dãy

$$ 1 - \tfrac12 + \tfrac13 - \tfrac14 + \tfrac15 - \cdots $$

và cộng từ trái sang phải. Nó dừng ở 0,693. Bây giờ dùng vẫn những số ấy, mỗi số một lần, nhưng theo thứ tự khác: sau mỗi số cộng, lấy hai số trừ. Tổng này dừng ở 0,347. Đó là một nửa của tổng thứ nhất.

::: figure fig:hld-order {fig=m2-06-order-of-a-sum width=1}
Một bộ số, hai thứ tự, hai kết quả. Các chấm là tổng sau 1, 2, 3 số hạng và nhiều hơn nữa.
:::

Không ai ăn gian cả. Trong thứ tự thứ hai, các số trừ đến sớm, còn những số cộng đáng lẽ bù lại cho chúng thì lúc nào cũng vẫn ở phía trước. Chuyện này xảy ra khi các số hạng nhỏ đi chậm đến mức riêng các số cộng đã tăng mãi không dừng, và riêng các số trừ cũng thế.

Tổng trên các ion của một tinh thể thuộc loại này. Số hạng của một ion ở khoảng cách $d$ là $r_0/d$, và nó nhỏ đi chậm. Số ion trong một lớp cầu thì tăng nhanh hơn. Vì vậy ở đây phải nói cả thứ tự cùng với các con số.

::: definition def:hld-lattice-sum (Tổng mạng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **tổng mạng** có một số hạng cho mỗi ion của một tinh thể vô tận, và một quy tắc về thứ tự cộng các số hạng. Với lực hút lên một ion dương của muối, các số hạng là $\pm r_0/d$: dấu cộng cho mỗi ion âm ở khoảng cách $d$, dấu trừ cho mỗi ion dương.
:::

Thứ tự nào là đúng? Toán học không trả lời câu này. Tinh thể thì có. Hạt muối thật nào cũng có một mặt ngoài. Nếu bạn cộng theo những quả cầu lớn dần, mỗi quả cầu có một lớp vỏ mang điện, khi thì dương, khi thì âm, và điện tích ấy lớn lên cùng quả cầu. Với muối, tổng theo các quả cầu không bao giờ dừng lại, và đó là một định lí [@borwein1985]. Nhưng không hạt muối nào đi quanh với một lớp vỏ như thế. Vậy chúng ta chỉ được dùng những thứ tự mà bước nào cũng ứng với một mẩu chất không mang điện. Mẩu ấy cũng không được có một mặt dương đối diện với một mặt âm. Mọi thứ tự tốt thuộc loại này đều cho 1,7476.

Vậy tinh thể đúng, và câu hỏi đã được đặt sai.

## Hết lớp này đến lớp khác {#sec:hld-layer-by-layer}

Có một thứ tự tốt rất dễ thấy: từng lớp phẳng trọn vẹn. Một lớp $(100)$ của muối có số ion dương bằng số ion âm, nên nó không mang điện.

Hãy giữ một ion dương phía trên một lớp như thế, ngay trên đầu một ion âm. Ở gần lớp, nó cảm thấy ion âm bên dưới. Hãy đi lên. Bây giờ bốn ion dương quanh ion âm ấy cũng gần như vậy, và chúng đẩy. Nhìn từ xa, lớp có màu xám, không dương cũng không âm. Vì vậy lực hút phải tắt dần. Điều bất ngờ là nó tắt nhanh đến đâu.

::: figure fig:hld-field {fig=m2-06-field-over-a-layer width=1 interactive=field-over-a-layer}
Một ion dương ở độ cao $h$ trên một lớp muối phẳng. Đường cong là lực hút của cả lớp, còn đường nét đứt là của riêng một ion âm. Lên một bước thì chỉ còn 0,067. Hãy dời ion.
:::

Ngay từ độ cao chừng một bước, một quy tắc đơn giản đã tả đường cong rất sát:

$$ \text{lực hút} \approx 4\sqrt2\;\mathrm{e}^{-\pi\sqrt2\,h/r_0}. $$ {#eq:hld-layer-rule}

Mỗi bước $r_0$ tiếp theo nhân lực hút với $\mathrm{e}^{-\pi\sqrt2} = 0{,}0118$. Vậy sau mỗi bước, 99 phần trong 100 phần đã mất. Một lực hút $1/r$ bình thường thì ở hai bước vẫn còn một nửa. Lớp tự xoá mình, và nó xoá theo hàm mũ.

::: example ex:hld-layers (Bao nhiêu phần đến từ các lớp khác?)
Một ion của muối nằm trong lớp phẳng của chính nó. Chương trình của chúng tôi cộng lớp này theo những hình vuông không mang điện: ion được 1,6155 từ đó. Các lớp khác đem lại bao nhiêu?

Hai lớp kế bên cách một bước, và ở đó ion dương của chúng ta đứng trên một ion âm. Chương trình cho 0,0668 với mỗi lớp. @eq:hld-layer-rule cho $4\sqrt2 \times 0{,}01176 = 0{,}0665$, rất gần.

Hai lớp sau đó cách hai bước, và ở đó nó đứng trên một ion dương. Chúng đẩy, mỗi lớp 0,0008. Cặp lớp thứ ba đem lại 0,00001 mỗi lớp.

$$ M_\mathrm{A} = \qty{1.6155}{} + 2 \times \qty{0.0668}{} - 2 \times \qty{0.0008}{} + \cdots = \qty{1.7475}{} $$

Với các chữ số đã làm tròn thì ra 1,7475, và với nhiều chữ số hơn thì ra 1,7476. Lớp của chính ion có 92 % lực hút. Tất cả các lớp khác gộp lại có 8 %.
:::

Vậy câu trả lời cho câu hỏi ở đầu chương là *chưa đến một phần mười*. Bạn có đoán một phần ba không? Phần lớn chúng ta có cảm giác rằng hàng nghìn lớp thì phải đáng kể chứ.

::: figure fig:hld-layers {fig=m2-06-layers-pull-weakly width=1}
Năm lớp muối góp được bao nhiêu vào lực hút lên ion có vòng tròn. Các thanh có cùng một thang. Cách hai bước thì không còn gì nhìn thấy được.
:::

Điều này có một hệ quả mà bạn cầm được trong tay. Nếu các lớp gần như không cảm thấy nhau, thì kéo rời hai lớp hẳn không tốn bao nhiêu. Chúng ta trở lại điều này ở @sec:hld-two-halves.

## Bốn chữ số với ba số hạng {#sec:hld-three-terms}

Nếu lực hút của các lớp tắt nhanh như thế, thì phải có một phép cộng biết tận dụng điều đó. Năm 1956, G. C. Benson công bố một công thức đơn giản cho hằng số của muối [@benson1956]. Ở dạng ngày nay người ta dùng, nó là [@mathworldbenson2026]

$$ M_\mathrm{A} = 12\pi \sum_{i,\,j\ \text{lẻ}} \operatorname{sech}^2\!\left(\frac{\pi}{2}\sqrt{i^2+j^2}\right). $$ {#eq:hld-benson}

Ở đây $i$ và $j$ chạy qua các số lẻ 1, 3, 5 và cứ thế, mỗi chữ chạy riêng. Hàm sech là một chia cho cosin hyperbolic:

$$ \operatorname{sech} x = \frac{2}{\mathrm{e}^{x}+\mathrm{e}^{-x}}. $$

Ở đây chúng ta không chứng minh công thức mà chỉ thử nó. Nhưng bạn có thể thấy các lớp ở trong đó: khi $x$ lớn, số hạng thay đổi theo $\mathrm{e}^{-\pi\sqrt{i^2+j^2}}$, và với $i = j = 1$ thì đó chính là hệ số $\mathrm{e}^{-\pi\sqrt2}$ của @eq:hld-layer-rule.

::: example ex:hld-three-terms (Hằng số của muối bằng máy tính bỏ túi)
*Số hạng thứ nhất, $i = j = 1$.* Ở đây $x = \frac{\pi}{2}\sqrt2 = 2{,}2214$. Máy tính cho $\mathrm{e}^{x} = 9{,}2206$ và $\mathrm{e}^{-x} = 0{,}1085$. Vậy $\operatorname{sech} x = 2/9{,}3291 = 0{,}21438$, và bình phương của nó là 0,045960. Nhân với $12\pi = 37{,}699$ thì được 1,7327.

*Số hạng thứ hai và thứ ba, 1 với 3 và 3 với 1.* Ở đây $x = \frac{\pi}{2}\sqrt{10} = 4{,}9673$. Mỗi số hạng là 0,0073.

*Số hạng thứ tư, 3 với 3.* Ở đây $x = \frac{\pi}{2}\sqrt{18} = 6{,}6643$, và số hạng là 0,0002.

$$ \qty{1.7327}{} + 2 \times \qty{0.0073}{} + \qty{0.0002}{} = \qty{1.7475}{} $$

Thêm hai chữ số cho mỗi số hạng thì được $1{,}732666 + 0{,}014616 + 0{,}000245 = 1{,}747527$. Giá trị có nhiều chữ số là 1,74756. Bạn chỉ phải tính ba con số khác nhau.
:::

::: figure fig:hld-three-terms {fig=m2-06-three-terms width=1}
Càng bỏ công thì sai số càng giảm thế nào. Với các khối lập phương trung hoà, mỗi số hạng là một khoảng cách mới. Ba khoảng cách còn để lại sai số 0,3. Trong phép cộng nhanh, ba số hạng để lại bốn phần trong 100 000.
:::

Hai phương pháp cộng cùng một tinh thể. Chỗ khác nhau không nằm trong tinh thể. Nó nằm ở cách hai phép cộng xử lí các ion ở xa: các khối lập phương phải xoá chúng từng ion một, còn phép cộng nhanh đã xoá xong trước khi bắt đầu.

::: figure fig:hld-check-add {fig=m2-06-check-add-two-terms width=1}
Các số hạng của phép cộng nhanh. Thiếu hai số.
:::

## Những đám mây thêm vào rồi lấy ra {#sec:hld-ewald}

Công thức của Benson chỉ dành cho muối. Còn với thạch anh, hay với một protein trong một hộp nước, thì làm thế nào? Năm 1921, P. P. Ewald tìm ra một cách dùng được cho mọi hình mẫu lặp lại [@ewald1921], và ngày nay các chương trình khắp thế giới dùng nó hằng ngày. Ý ấy nằm gọn trong một hình.

::: figure fig:hld-ewald {fig=m2-06-ewald-in-pictures width=1}
Ý của Ewald, vẽ dọc theo một đường thẳng. Các mũi tên là những điện tích điểm. Hãy cho mỗi điện tích một đám mây mềm trái dấu, rồi lại thêm chính những đám mây ấy với dấu của điện tích. Chẳng có gì thay đổi, nhưng bây giờ cả hai phần đều dễ.
:::

1. Bọc mỗi điện tích điểm trong một đám mây mềm mang điện tích trái dấu. Chỉ cần đứng xa một chút, điểm và đám mây của nó xoá nhau. Vì vậy tổng trên các điểm đã bọc chỉ cần những hàng xóm gần.
2. Bạn vừa thêm những đám mây vốn không có. Hãy đưa vào chính những đám mây ấy với dấu ngược lại. Chúng chồng lên nhau thành một làn sóng trơn, và một làn sóng trơn lặp lại thì chỉ cần vài con số là tả được.
3. Cộng hai phần. Rồi bớt đi phần mà mỗi đám mây tác dụng lên chính điểm của nó.

Các đám mây rộng bao nhiêu? Tuỳ bạn chọn. Mây hẹp thì phần thứ nhất ngắn và phần thứ hai dài, mây rộng thì ngược lại. Tổng của hai phần không thay đổi, và đó là một cách kiểm tra tốt cho một chương trình.

::: check chk:sums-that-arrive
1. Hãy tính một trong hai số hạng còn thiếu ở @fig:hld-check-add. Cả hai làm hằng số thay đổi bao nhiêu?
2. Một người bạn nói: "Riêng sáu ion gần nhất đã cho 6, vậy hằng số phải lớn hơn 6." Người bạn ấy quên điều gì?
:::
