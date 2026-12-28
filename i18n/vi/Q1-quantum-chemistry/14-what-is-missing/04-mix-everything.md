---
title: Trộn tất cả
source: content/Q1-quantum-chemistry/14-what-is-missing/04-mix-everything.md
source_hash: 104bb35d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một định thức là chưa đủ. Vậy hãy lấy thêm. Đó là cách chữa thẳng nhất, và với hai định thức thì nó gọn trong một trang giấy. Với tất cả, nó chính xác, đối với các hàm đã chọn. Rắc rối nằm ở hai chữ *tất cả*.

## Bảng hai nhân hai cho hydrogen {#sec:mis-two-by-two}

Hãy trở lại tấm thẻ của $\ce{H2}$ ở Chương 13. Nó có hai hàm, A và B, và chúng cho hai orbital: tổng $\psi_1$, giữ cả hai electron, và hiệu $\psi_2$, đang trống. Bây giờ bạn cần đến orbital thứ hai.

Có hai cấu hình đi với nhau: cả hai electron ở trong $\psi_1$, và cả hai ở trong $\psi_2$. Cấu hình đầu có năng lượng $E_1$, cấu hình sau có năng lượng cao hơn nhiều, $E_2$. Cái gì ghép chúng lại?

Chỉ có lực đẩy giữa các electron làm được. Động năng và lực hút tác động lên từng electron một, mà hai cấu hình này khác nhau ở chỗ của *cả hai* electron. Vậy một số hạng chỉ có một electron chẳng tìm thấy gì để nối. Lực đẩy tác động lên một cặp, và nó nâng được cả cặp.

::: proposition prop:mis-two-by-two (Hai cấu hình của một cặp) {concept=configuration-interaction lean="none: der:pic-one-mixing có cái bảng này; tích phân là một định nghĩa"}
Gọi $E_1$ và $E_2$ là năng lượng của một cặp trong orbital $\psi_1$ và của một cặp trong $\psi_2$. Hai cấu hình ghép với nhau qua tích phân trao đổi của hai orbital,
$$ K_{12} = \iint \psi_1(1)\,\psi_2(1)\,\frac{1}{r_{12}}\,\psi_1(2)\,\psi_2(2)\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2 , $$ {#eq:mis-k12}
và năng lượng thấp hơn của hàm trộn là
$$ E = \frac{E_1 + E_2}{2} - \sqrt{\Bigl(\frac{E_2 - E_1}{2}\Bigr)^2 + K_{12}^2} . $$ {#eq:mis-two-by-two}
:::

Đó chính là tích phân bạn đã biết từ trạng thái triplet của helium, @eq:spi-exchange-integral. Ở đó nó là khoảng cách giữa hai mức. Ở đây nó cho một cặp nhảy lên. *Một tích phân, hai công việc.*

::: example ex:mis-h2-with-two (Một phần của năng lượng còn thiếu, tính bằng tay)
*Câu hỏi.* Ở 1,4 bohr, với các con số của tấm thẻ, cấu hình thứ hai mang lại bao nhiêu?

*Bạn có gì.* $S = 0{,}6593$; $H_{11} = -1{,}1204$; $H_{12} = -0{,}9584$, và các lực đẩy $(11|11) = 0{,}7746$; $(11|22) = 0{,}5697$; $(11|12) = 0{,}4441$; $(12|12) = 0{,}2970$ (@sec:scf-h2-one-step). Chúng tôi in bốn chữ số và tính với nhiều chữ số hơn, nên chữ số cuối của bạn có thể lệch một hay hai đơn vị. Một định thức có $E_1 = -1{,}1167\ E_\mathrm{h}$.

*Bước 1. Cấu hình thứ hai.* Trong $\psi_2 = (\mathrm{A} - \mathrm{B})/\sqrt{2(1 - S)}$, một electron khi chưa kể lực đẩy có năng lượng
$$ \frac{H_{11} - H_{12}}{1 - S} = \frac{-\qty{0.1620}{}}{\qty{0.3407}{}} = -\qty{0.4756}{} . $$
Hai electron ở trong đó đẩy nhau với
$$ \frac{(11|11) + (11|22) - 4\,(11|12) + 2\,(12|12)}{2\,(1 - S)^2} = \frac{\qty{0.1619}{}}{\qty{0.2322}{}} = \qty{0.6975}{} . $$
Cùng với lực đẩy của hai hạt nhân, $1/1{,}4 = 0{,}7143$, ta có
$$ E_2 = 2 \times (-\qty{0.4756}{}) + \qty{0.6975}{} + \qty{0.7143}{} = \qty{0.4606}{}\ E_\mathrm{h} . $$

*Bước 2. Sự ghép.* Đưa $\psi_1$ và $\psi_2$ vào @eq:mis-k12 rồi nhân ra. Phần lớn số hạng triệt tiêu nhau, và
$$ K_{12} = \frac{(11|11) - (11|22)}{2\,(1 - S^2)} = \frac{\qty{0.2049}{}}{\qty{1.1306}{}} = \qty{0.1813}{} . $$

*Bước 3. Cái bảng.* Một nửa khoảng cách là $(0{,}4606 + 1{,}1167)/2 = 0{,}7886$, và trung bình là $-0{,}3281$. Vậy
$$ E = -\qty{0.3281}{} - \sqrt{\qty{0.7886}{}^2 + \qty{0.1813}{}^2} = -\qty{0.3281}{} - \qty{0.8092}{} = -\qty{1.1373}{}\ E_\mathrm{h} . $$

*Đọc kết quả.* Năng lượng hạ xuống $0{,}0206\ E_\mathrm{h}$, tức 0,56 eV. Giá trị chính xác ở khoảng cách này là $-1{,}1745$. Vậy vẫn còn thiếu $0{,}037\ E_\mathrm{h}$, tức 1,0 eV. Đó là lỗi của một bộ chỉ có hai hàm.
:::

::: figure fig:mis-two-by-two-for-h2 {fig=q1-14-two-by-two-for-h2 width=1}
Bảng hai nhân hai cho $\ce{H2}$ ở 1,4 bohr. Hai mức, một sự ghép, và kết quả, thấp hơn mức dưới 0,0206 $E_\mathrm{h}$.
:::

Còn các phần đóng góp? Cấu hình thứ hai đi vào với hệ số $(E - E_1)/K_{12} = -0{,}02056/0{,}1813 = -0{,}113$. Dấu trừ lấy bớt đi ở những chỗ mà cả hai electron cùng ở một nguyên tử, như trong @sec:pic-second-function. Bình phương của nó là 0,013, vậy cấu hình ấy góp 1,3 phần trăm. Một phần trăm đóng góp đã mang lại nửa electronvolt.

Bây giờ hãy để hai nguyên tử đi xa nhau. Hai orbital trở nên tốt ngang nhau, $E_2 - E_1$ tiến về không, và chỉ còn lại sự ghép: $E = E_1 - K_{12}$. Mỗi cấu hình góp một nửa. @exr:mis-one-half yêu cầu bạn chứng minh điều này.

## Tất cả {#sec:mis-all-of-them}

Với hai hàm và hai electron thì chẳng còn gì nhiều để trộn. Có nhiều hàm hơn thì có nhiều orbital trống hơn, và mỗi cách đặt các electron vào các orbital là một cấu hình. Khi trộn hết tất cả, bạn được năng lượng tốt nhất mà các hàm này có thể cho. Người ta gọi đó là tương tác cấu hình *đầy đủ*, và nó chính xác đối với bộ hàm.

Có bao nhiêu cách? Hãy đếm riêng từng chiều của spin (@fig:mis-ways-to-place).

::: figure fig:mis-ways-to-place {fig=q1-14-ways-to-place width=1}
Hai electron trong hai orbital, một lên và một xuống: 2 × 2 = 4 cách. Bốn electron trong bốn orbital: 6 cách cho hai electron lên, 6 cách cho hai electron xuống, tất cả là 36.
:::

::: proposition prop:mis-growth (Số cách) {lean="none: một phép đếm bằng hệ số nhị thức"}
Một phân tử có $N$ electron, một nửa lên và một nửa xuống, và $M$ orbital. Số định thức là
$$ D = \binom{M}{N/2}^2, \qquad \binom{M}{k} = \frac{M\,(M - 1)\cdots(M - k + 1)}{k\,(k - 1)\cdots 1} . $$ {#eq:mis-growth}
Khi phân tử và bộ hàm cùng lớn lên, cứ thêm một mảnh thì $D$ được *nhân* với gần như cùng một thừa số. Nó không chỉ cộng dồn.
:::

::: example ex:mis-count-for-water (Một phân tử nước)
*Câu hỏi.* Một phân tử nước có bao nhiêu định thức trong bộ cc-pVDZ, có 24 hàm? Còn hai phân tử?

*Phép tính.* Có 10 electron, vậy
$$ \binom{24}{5} = \frac{24 \times 23 \times 22 \times 21 \times 20}{5 \times 4 \times 3 \times 2 \times 1} = \qty{42504}{}, \qquad D = \qty{42504}{}^2 = \qty{1.8}{} \times 10^{9} . $$
Với hai phân tử, có 20 electron và 48 hàm,
$$ D = \binom{48}{10}^2 = (\qty{6.54}{} \times 10^{9})^2 = \qty{4.3}{} \times 10^{19} . $$

*Điều đó nghĩa là gì?* Mỗi định thức cần chỗ cho hệ số của mình trong bộ nhớ, 8 byte. Một phân tử nước chiếm 14 gigabyte, và một máy tính tốt có chừng ấy. Hai phân tử nước chiếm $3{,}4 \times 10^{20}$ byte. Đó là 340 triệu ổ đĩa một terabyte. Mà cc-pVDZ là một bộ nhỏ.
:::

::: figure fig:mis-explosion {fig=q1-14-explosion width=1}
Số định thức cho một đến sáu phân tử nước, với hai bộ hàm. Mỗi nấc của thang bên trái là một thừa số $10^{10}$. Đường nét đứt đánh dấu phép tính lớn nhất mà chúng tôi tìm thấy.
:::

Với những máy lớn nhất, người ta đi được bao xa? Một bài báo năm 2025 kể về một phép tính với hơn $10^{15}$ định thức, cho một phân tử có ba nguyên tử. Phép tính ấy mất một ngày rưỡi trên một nghìn máy tính [@shayit2025]. Hai phân tử nước trong một bộ nhỏ cần nhiều gấp bốn mươi nghìn lần. *Con đường chính xác đã đóng*, và máy nhanh hơn cũng không mở nó ra. Một cái máy nhanh gấp một nghìn lần còn chưa đưa bạn đến được phân tử nước tiếp theo.

## Phần lớn thì tí hon {#sec:mis-most-are-tiny}

Nhưng hãy xem trong đống lớn ấy có gì. Với nước trong bộ nhỏ 6-31G có 1 656 369 định thức, và máy tính của chúng tôi lấy hết được. @fig:mis-most-are-tiny có trọng số của chúng, xếp từ lớn đến nhỏ.

::: figure fig:mis-most-are-tiny {fig=q1-14-most-are-tiny width=1}
Trọng số của mọi định thức của $\ce{H2O}$ trong bộ 6-31G, theo thứ tự giảm dần. Cả hai thang đi theo thừa số mười.
:::

Định thức đầu tiên, định thức của Chương 13, một mình có 95,5 phần trăm. Định thức tiếp theo có 0,3 phần trăm. Với 106 định thức, bạn có 99 phần trăm của hàm sóng, và với 463 định thức thì có 99,9 phần trăm. Trong hơn một triệu định thức còn lại, nhiều cái đúng bằng không, vì sự đối xứng của phân tử cấm chúng, và những cái khác thì tí hon.

Vậy ta có thể bỏ đi phần lớn. Đúng thế, và mọi phương pháp dùng trong thực tế đều sống nhờ điều ấy. Nhưng có hai lời cảnh báo đi kèm.

- *Bỏ cái nào?* Bạn chỉ biết các trọng số sau khi đã tính. Một phương pháp tốt phải đoán trước cái nào sẽ đáng kể.
- *Tí hon không phải là không có gì.* Một nghìn trọng số nhỏ cộng lại có thể giữ cả một electronvolt. Và cái gì bạn bỏ thì phải bỏ cho *công bằng*, với phân tử cũng như với các mảnh của nó. @exr:mis-two-far-molecules cho thấy một cách trộn quên mất điều này.

::: check chk:mis-growth
1. Có bao nhiêu định thức cho hai electron, một lên và một xuống, trong 10 orbital? Còn trong 100 orbital?
2. @fig:mis-check-growth có một bảng với một ô trống. Con số nào nằm ở đó, tính gần đúng?
3. Vì sao $K_{12}$ ghép hai cấu hình của $\ce{H2}$, còn động năng thì không?
4. Có người nói: "Mười năm nữa máy tính sẽ nhanh gấp một trăm lần, khi ấy ta sẽ lấy tất cả các cấu hình cho benzene." Bạn trả lời thế nào?
:::

::: figure fig:mis-check-growth {fig=q1-14-check-growth width=0.85}
Dành cho câu 2. Các phân tử nước trong bộ cc-pVDZ và số định thức của chúng.
:::
