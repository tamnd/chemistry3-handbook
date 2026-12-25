---
title: Phỏng đoán nào cũng quá cao
source: content/Q1-quantum-chemistry/07-the-variational-principle/01-any-guess-is-too-high.md
source_hash: a5170414
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước hết hãy lấy cái hộp đơn giản, có tường cứng và sàn phẳng. Từ Chương 2 ta đã biết các mức của nó, nên bước nào ta cũng kiểm tra được. Sau này ta rời cái hộp, còn phương pháp thì ở lại.

## Một đường cong giá bao nhiêu? {#sec:gue-cost-of-a-curve}

Đường cong của người bạn là một hàm sóng chưa ai kiểm chứng. Ta gọi một đường cong như thế là **hàm thử**, và viết là $\phi$. Nó chỉ phải theo vài quy tắc. Nó bằng 0 ở hai bức tường, nó không có chỗ nhảy, và nó không bằng 0 ở khắp nơi. Nó không cần là nghiệm của phương trình nào cả.

Chương 3 đã cho biết cách lấy trung bình từ một hàm: để toán tử tác dụng, nhân với hàm ấy, rồi lấy diện tích. Với năng lượng, đó là
$$ E[\phi] = \frac{\int \phi\,\hat H\phi\,\mathrm{d}\tau}{\int \phi^2\,\mathrm{d}\tau}. $$ {#eq:gue-average}
Dấu ngoặc trong $E[\phi]$ nói rằng bạn đưa vào cả một đường cong và nhận ra một con số. Diện tích ở mẫu số đỡ việc cho bạn. Nếu nó bằng một thì đường cong đã chuẩn hoá, và bạn quên nó đi được. Nếu không, bạn chia cho nó, và hình vẽ cao hay thấp không còn quan trọng. (Mọi hàm trong chương này đều là hàm thực, nên không cần dấu sao.)

Trong một cái hộp có sàn phẳng, $\hat H$ chỉ có phần chuyển động, và phần này hỏi *độ cong* của đường cong. Một đường vẽ tay có những góc gãy, và ở góc gãy thì không có độ cong nào viết ra được. Có một dạng tốt hơn.

::: derivation der:gue-slope-form (Từ độ cong sang độ dốc)
*Bước 1. Một tích.* Hãy nhìn tích của đường cong và độ dốc của nó, $\phi\phi'$. Theo quy tắc tích, độ dốc của chính tích này là
$$ (\phi\,\phi')' = \phi'\phi' + \phi\,\phi''. $$

*Bước 2. Lấy diện tích từ tường này sang tường kia.* Diện tích dưới một độ dốc là giá trị ở cuối trừ giá trị ở đầu (@eq:are-ends). Nhưng $\phi$ bằng 0 ở cả hai bức tường, nên $\phi\phi'$ ở đó cũng bằng 0. Vế trái không cho gì cả:
$$ 0 = \int \phi'^2\,\mathrm{d}x + \int \phi\,\phi''\,\mathrm{d}x. $$

*Bước 3. Đọc kết quả.* Vậy $-\int\phi\,\phi''\,\mathrm{d}x = \int\phi'^2\,\mathrm{d}x$. Vế trái là thứ mà toán tử của chuyển động cần. Vế phải là diện tích dưới bình phương của độ dốc.
:::

Đường cong dốc là đường cong đắt. Đó là bức tranh của Chương 1 dưới một dạng mới: căn phòng nhỏ thì sườn sóng dốc, và sườn dốc thì tốn năng lượng. Vì vậy một hàm thử không được dựng đứng ngay ở chân tường như nửa hình tròn. Với nó, diện tích dưới bình phương của độ dốc lớn không có giới hạn. Bây giờ hãy chia cho mức thấp nhất của cái hộp, $E_1 = h^2/(8mL^2)$. Mọi hằng số biến mất, và còn lại một con số mà bạn đọc được từ hình vẽ:
$$ \frac{E}{E_1} = \frac{L^2}{\pi^2}\,\frac{\int \phi'^2\,\mathrm{d}x}{\int \phi^2\,\mathrm{d}x}. $$ {#eq:gue-steepness}

::: figure fig:gue-energy-of-a-curve {fig=q1-07-energy-of-a-curve width=1}
Hai diện tích đứng sau năng lượng của một đường cong, ở đây là cái lều. Dưới cái lều: bình phương độ cao của nó. Bên phải: bình phương độ dốc của nó, ở đâu cũng như nhau. Một cái lều cao gấp đôi thì cả hai diện tích đều lớn gấp bốn, và năng lượng giữ nguyên.
:::

@fig:gue-energy-of-a-curve có hai diện tích của cái lều. Ta hãy làm với một đường trơn hơn, đường đơn giản nhất bằng 0 ở cả hai bức tường.

::: example ex:gue-parabola (Một parabol trong hộp)
*$\phi = x(L - x)$ tốt đến đâu?* Hãy đo độ dài bằng chiều dài cái hộp, khi đó $L$ là 1 và $\phi = x - x^2$.

*Độ dốc.* Nó là $1 - 2x$, và bình phương của nó là $1 - 4x + 4x^2$. Diện tích từ 0 đến 1 là $1 - 2 + \tfrac43 = \tfrac13$.

*Độ cao.* Bình phương của $\phi$ là $x^2 - 2x^3 + x^4$. Diện tích là $\tfrac13 - \tfrac12 + \tfrac15 = \tfrac1{30}$.

*Năng lượng.* Theo @eq:gue-steepness,
$$ \frac{E}{E_1} = \frac{1}{\pi^2}\cdot\frac{1/3}{1/30} = \frac{10}{\pi^2} = \qty{1.0132}{}. $$

Năng lượng cao hơn mức đúng 1,3 phần trăm. Với một cái hộp 1 nm, giá trị đúng là 0,3760 eV, còn parabol cho 0,3810 eV.
:::

@fig:gue-parabola-sine đặt parabol lên đường cong đúng. Bạn phải nhìn hai lần mới thấy có hai đường. Với cái lều thì dễ hơn. Độ dốc của nó là $\pm2$, và diện tích dưới bình phương của độ dốc là 4. Diện tích dưới bình phương của độ cao là $\tfrac13$. Vậy năng lượng gấp $12/\pi^2 = 1{,}216$ lần năng lượng đúng. Tức là cao hơn 22 phần trăm.

::: figure fig:gue-parabola-sine {fig=q1-07-parabola-against-sine width=1}
Parabol và hàm đúng, cả hai có diện tích dưới bình phương bằng một, và bên dưới là hiệu của chúng, phóng to mười lần. Parabol hơi quá thấp ở giữa và quá cao ở gần hai bức tường.
:::

::: figure fig:gue-draw-your-own {fig=q1-07-draw-your-own width=0.95 interactive=draw-your-own}
Một đường cong đi qua năm điểm giữa hai bức tường, nối bằng những đoạn thẳng, và năng lượng của nó tính từ hai diện tích. Mỗi lần hãy dời một điểm. Bạn có đưa được thanh xuống dưới vạch không?
:::

Hãy chơi với @fig:gue-draw-your-own một phút, hoặc vẽ vài đường cong trên giấy. Với năm điểm, bạn xuống được đến 1,023, rồi dừng ở đó. Vì sao?

## Trung bình không bao giờ thấp hơn số thấp nhất {#sec:gue-average}

Một lớp làm bài kiểm tra, và điểm kém nhất là 40. Điểm trung bình của lớp có thể là 38 không? Bạn không cần giấy bút để trả lời. Nếu số nào cũng từ 40 trở lên thì trung bình cũng từ 40 trở lên. Cả phép chứng minh chỉ là câu ấy. Ta chỉ còn phải thấy rằng năng lượng của một hàm thử là một trung bình thuộc loại này.

Chương 3 cho lí do. Các trạng thái đúng $\psi_1, \psi_2, \ldots$ của cái hộp là một bộ đầy đủ. Mọi đường cong bằng 0 ở hai bức tường đều là tổng của chúng, với các phần góp $c_1, c_2, \ldots$ (@fig:gue-average-of-levels). Một phép đo năng lượng cho một trong các mức, cho $E_j$ với xác suất $c_j^2$, và không cho gì ở giữa các mức.

::: derivation der:gue-variational (Vì sao phỏng đoán nằm quá cao)
*Bước 1. Tháo phỏng đoán ra.* Giả sử $\phi$ đã chuẩn hoá, và viết $\phi = c_1\psi_1 + c_2\psi_2 + \cdots$. Tất cả các xác suất cộng lại bằng một: $c_1^2 + c_2^2 + \cdots = 1$.

*Bước 2. Năng lượng là một trung bình của các mức,* $E[\phi] = c_1^2E_1 + c_2^2E_2 + \cdots$. Mọi số hạng chéo đều biến mất, vì tích của hai trạng thái khác nhau của cái hộp có diện tích bằng 0.

*Bước 3. Lấy mức thấp nhất ra.* Trừ $E_1 = (c_1^2 + c_2^2 + \cdots)\,E_1$ ở cả hai vế:
$$ E[\phi] - E_1 = c_2^2\,(E_2 - E_1) + c_3^2\,(E_3 - E_1) + \cdots $$ {#eq:gue-excess}

*Bước 4. Nhìn các dấu.* Mỗi bình phương bằng 0 hoặc dương. Mỗi dấu ngoặc bằng 0 hoặc dương, vì $E_1$ là mức thấp nhất. Vậy tổng không thể âm.
:::

::: figure fig:gue-average-of-levels {fig=q1-07-average-of-levels width=1}
Cái lều là tổng của các trạng thái của cái hộp. Bên trái: xác suất của từng mức. Bên phải: mỗi mức góp bao nhiêu vào trung bình. Mức 3 chỉ có xác suất 1,2 phần trăm, nhưng nó nằm cao gấp chín lần và góp 11 phần trăm của $E_1$. Các mức chẵn không có phần góp nào, vì cái lều đối xứng.
:::

Hãy để ý xem bốn bước ấy đã *không* dùng gì. Chúng không hề dùng đến việc có một cái hộp. Chúng chỉ cần một toán tử của năng lượng có một mức thấp nhất và một bộ trạng thái đầy đủ. Vì vậy kết quả đúng cho người bạn với cái sàn không phẳng, cho hydrogen, cho helium (heli) và cho một phân tử.

Với nguyên tử còn một thứ nữa phải đếm. Hydrogen còn có những trạng thái tự do ở phía trên mức 0, và chúng thuộc về bộ đầy đủ của nó. Ở đó, tổng của bước 2 chuyển thành một diện tích. Mọi trạng thái tự do cũng nằm phía trên mức thấp nhất, nên các dấu ở bước 4 vẫn như cũ.

::: law law:gue-variational (Nguyên lí biến phân) {evidence=lab:gue-bells-for-hydrogen lean="none: bốn bước của der:gue-variational cho một bộ hữu hạn các trạng thái; dự định làm trong giai đoạn Lean của tập"}
Năng lượng trung bình của mọi hàm thử đều bằng hoặc cao hơn mức thấp nhất của hệ:
$$ E[\phi] = \frac{\int \phi\,\hat H\phi\,\mathrm{d}\tau}{\int \phi^2\,\mathrm{d}\tau} \ge E_1. $$ {#eq:gue-variational}
Hai bên chỉ bằng nhau khi $\phi$ là một trạng thái có năng lượng thấp nhất.
:::

Đây là **nguyên lí biến phân**. *Biến* nghĩa là thay đổi, và bạn sẽ thay đổi phỏng đoán để đưa năng lượng xuống. Câu trả lời cho câu hỏi ở đầu chương là câu thứ ba. Năng lượng thấp nhất của cái hộp sàn không phẳng là 0,40 eV hoặc thấp hơn.

Hãy đọc cả những dòng chữ nhỏ, vì dòng nào cũng đã có người vấp phải.

- *Đây là lời hứa về mức thấp nhất.* Một phỏng đoán mà bạn định dành cho trạng thái thứ hai có thể nằm thấp hơn mức thứ hai.
- *Nó chỉ nói về một phía.* Nó nói "không cao hơn 0,40 eV". Giá trị đúng là 0,39 hay 0,12 thì nó không nói.
- *Năng lượng phải là trung bình với đúng toán tử, và các diện tích phải đúng.* Nếu bạn quên một phần của năng lượng, bạn có thể rơi xuống bất cứ đâu.

::: check chk:gue-below
1. Bốn học sinh tính năng lượng của bốn hàm thử cho một cái hộp có $E_1$ = 0,376 eV. Họ được 0,41; 0,377; 0,36 và 3,4 eV. Số nào chắc chắn sai? Số nào có thể đúng, dù trông vô lí?
2. Một đường cong là hàm đúng cộng thêm một trạng thái khác, với các xác suất $c_1^2$ = 0,90 và $c_4^2$ = 0,10. Năng lượng của nó là bao nhiêu, tính theo đơn vị $E_1$?
3. Trong @fig:gue-under-the-line có ba đường cong và ba thanh. Thanh nào không thể thuộc về đường cong nào cả?
4. Vì sao nguyên lí không nói gì về đường cong $\phi = 1$ từ tường này sang tường kia, vốn nhảy xuống 0 ở hai bức tường?
:::

::: figure fig:gue-under-the-line {fig=q1-07-check-under-the-line width=1}
Cho câu 3 của phần tự kiểm tra. Ba hàm thử trong một cái hộp và ba năng lượng, tính theo mức thấp nhất. Các thanh không xếp theo thứ tự của các đường cong.
:::

## Vì sao một đường cong sai có thể cho năng lượng tốt {#sec:gue-square}

Parabol không phải là hàm đúng. Ở một phần tư cái hộp, độ cao của nó lệch 3 phần trăm, vậy mà năng lượng chỉ lệch 1,3 phần trăm. Đó không phải là may mắn. Hãy nhìn lại @eq:gue-excess. Trong sai số của năng lượng có *bình phương* của các phần góp sai. Phần góp 0,1 đi vào thành 0,01.

::: derivation der:gue-square-of-the-error (Bình phương của sai số)
*Bước 1. Một phần sai.* Lấy hàm đúng và thêm một mẩu nhỏ của một trạng thái khác, $\phi = \psi_1 + \epsilon\,\psi_j$. Con số $\epsilon$ là sai số của đường cong.

*Bước 2. Chuẩn hoá.* Hai xác suất có tỉ số 1 so với $\epsilon^2$. Vậy trạng thái $j$ có xác suất $\epsilon^2/(1 + \epsilon^2)$.

*Bước 3. Thay vào* @eq:gue-excess:
$$ E[\phi] - E_1 = \frac{\epsilon^2}{1 + \epsilon^2}\,(E_j - E_1). $$ {#eq:gue-square}
Khi $\epsilon$ nhỏ, phân số ấy là $\epsilon^2$.
:::

Vậy năng lượng đúng là đáy của một thung lũng (@fig:gue-valley). Ở đáy thì mặt đất bằng phẳng. Một bước nhỏ sang bên gần như chẳng tốn gì, và sang trái hay sang phải cũng tốn như nhau. Phương pháp này dùng được chính là nhờ thế. Bạn có thể sai về đường cong, và năng lượng tha cho bạn phần lớn cái sai ấy.

::: figure fig:gue-valley {fig=q1-07-flat-at-the-bottom width=0.9}
Năng lượng theo phần góp $\epsilon$ của một trạng thái sai, với các trạng thái 2, 3 và 10 của cái hộp. Cả ba thung lũng đều có đáy phẳng ở năng lượng đúng. Trạng thái sai nằm càng cao thì thung lũng càng hẹp.
:::

::: example ex:gue-tenth (Sai mười phần trăm)
*Một phần góp sai bằng 0,1 tốn bao nhiêu?* Phân số là $0{,}01/1{,}01 = 0{,}0099$. Theo đơn vị $E_1$, các mức là $j^2$.

*Trộn trạng thái thứ hai vào.* Sai số là $0{,}0099 \times 3 = 0{,}030$, tức là 3 phần trăm.

*Trạng thái thứ ba.* Sai số là $0{,}0099 \times 8 = 0{,}079$, tức là 8 phần trăm.

*Trạng thái thứ mười.* Sai số là $0{,}0099 \times 99 = 0{,}98$. Năng lượng gần gấp đôi năng lượng đúng.
:::

Đây là câu trả lời cho phần dự đoán. Bạn chưa thể nói được, vì còn tuỳ trạng thái nào đã trộn vào. @fig:gue-error-square vẽ ba đường cong ấy. Đường thứ ba gần đường đúng chẳng kém hai đường kia, nhưng trên nó có những gợn sóng nhỏ và nhanh. Sóng nhanh thì dốc, mà dốc thì đắt. Vậy năng lượng là một giám khảo nghiêm khắc với những gợn sóng, và dễ tính với những chỗ sai thoai thoải. Hãy nhớ điều này cho đến mục cuối.

::: figure fig:gue-error-square {fig=q1-07-error-and-its-square width=1}
Bên trái: hàm đúng có thêm một phần mười của trạng thái 2, 3 hoặc 10. Bên phải: sai số của năng lượng theo sai số của đường cong, trên các thang logarit. Cả ba đường thẳng đều có độ dốc 2. Đường cong tốt lên mười lần thì năng lượng tốt lên một trăm lần.
:::

::: pitfall pit:gue-square-only (Bình phương chỉ dùng được đúng chỗ)
Quy tắc bình phương đúng cho năng lượng và cho các trạng thái của năng lượng. Nó không đúng cho những trung bình khác. Khi trộn vào một ít trạng thái 2, *vị trí* trung bình của electron dời đi theo $\epsilon$, chứ không theo bình phương của nó. @sec:gue-what-energy-hides cho thấy điều này gây ra chuyện gì.
:::

::: check chk:gue-square
1. Một phỏng đoán sai vì có phần góp 0,03 của trạng thái 2. Sai số của năng lượng là bao nhiêu phần trăm của $E_1$?
2. Bạn sửa một đường cong cho đến khi sai số của nó chỉ còn một phần ba lúc đầu, và thứ trộn vào vẫn là trạng thái ấy. Sai số của năng lượng thay đổi thế nào?
3. Một đường cong trơn có năng lượng 1,02 theo đơn vị $E_1$. Trong nó, trạng thái 2 có thể có xác suất lớn nhất là bao nhiêu?
:::

Một đường cong cho một giới hạn trên. Nếu bạn không ưng, bạn có thể vẽ đường khác và hi vọng. Có cách nào không cần đến hi vọng không?
