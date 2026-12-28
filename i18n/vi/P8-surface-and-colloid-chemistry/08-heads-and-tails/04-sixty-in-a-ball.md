---
title: Sáu mươi trong một quả cầu
source: content/P8-surface-and-colloid-chemistry/08-heads-and-tails/04-sixty-in-a-ball.md
source_hash: 0fe2b5d7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tưởng tượng một căn phòng đầy người thích nhảy múa, nhưng chỉ chịu nhảy thành những vòng sáu mươi người. Có bốn mươi người thì chẳng có gì xảy ra. Có bảy mươi thì có một vòng, và mười người đứng cạnh tường. Có hai trăm thì có ba vòng. Lúc này có bao nhiêu người đứng cạnh tường? Gần như lúc nào cũng vài chục, dù có bao nhiêu người vào phòng. Xà phòng cũng làm như thế, và trong mục này bạn sẽ tính ra điều đó.

## Chúng có bao nhiêu? {#sec:mcl-how-many}

::: definition def:mcl-aggregation-number (Số tập hợp) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Số tập hợp** $N_\mathrm{agg}$ của một micelle là số phân tử chất hoạt động bề mặt trong nó. Với một dung dịch, đó là một giá trị trung bình, vì các micelle không hoàn toàn giống nhau.
:::

Không ai đếm được chúng bằng mắt. Nhưng sóng thì đếm được. Hãy cho tia X hay neutron đi qua dung dịch. Mỗi phân tử trong quả cầu tán xạ một chút, và tất cả làm việc ấy cùng nhịp, nên quả cầu sáng về phía trước mạnh hơn nhiều so với khi các thành viên của nó tán xạ riêng từng cái (@fig:mcl-number-from-scattering). Độ sáng cho biết số phân tử. Độ sáng giảm nhanh hay chậm khi đi sang bên cho biết kích thước.

::: figure fig:mcl-number-from-scattering {fig=p8-08-number-from-scattering width=1}
Một quả cầu làm gì với tia X, tính cho một quả cầu tròn đơn giản có bán kính 1,7 nm. Độ sáng về phía trước tăng theo số phân tử trong một quả cầu, còn bề rộng của ngọn đồi cho biết kích thước.
:::

Với natri dodecyl sulfate, một nghiên cứu bằng neutron tìm thấy khoảng 59 phân tử trong một quả cầu ở nửa phần trăm xà phòng, 65 ở một phần trăm và 84 ở hai phần trăm, tất cả ở 21 °C [@hammouda2013]. Trong nước nóng, con số giảm: ở một phần trăm và 87 °C, nó là khoảng 34. Vậy "sáu mươi" không phải là một hằng số của tự nhiên. Nó là một con số tròn tốt cho dung dịch loãng ở nhiệt độ phòng, và từ đây chúng ta dùng nó.

Các phân tử khác có những con số khác. Trong một nghiên cứu với mười một chất hoạt động bề mặt, mỗi carbon thêm vào đuôi mang lại khoảng 16 phân tử nữa [@oliver2013].

## Một cân bằng lớn {#sec:mcl-big-equilibrium}

Bạn biết cách viết cân bằng giữa một cặp và hai phân tử đơn lẻ. Ở đây cũng vậy, chỉ có các con số là lớn:
$$ N\ \text{phân tử đơn lẻ} \rightleftharpoons \text{một quả cầu} . $$

Tạm thời ta lấy một cái đầu không có điện tích, để không có gì khác tham gia. Ta đo xà phòng trong các quả cầu bằng mmol *xà phòng*, không phải bằng mmol quả cầu.

::: theorem thm:mcl-mass-action (Xà phòng tự do và xà phòng trong quả cầu) {lean="none: tác dụng khối lượng với một cỡ quả cầu duy nhất, một sự lí tưởng hoá"}
Cho các phân tử đơn lẻ với nồng độ $c_1$ ở cân bằng với những quả cầu gồm $N$ phân tử, và cho $c_\mathrm b$ là lượng xà phòng ở trong các quả cầu. Khi đó có một nồng độ $c_0$ sao cho
$$ c_\mathrm b = c_0\left(\frac{c_1}{c_0}\right)^{N}, \qquad c = c_1 + c_\mathrm b , $$ {#eq:mcl-mass-action}
trong đó $c$ là toàn bộ xà phòng trong nước. Tại $c_1 = c_0$, một nửa số xà phòng ở trong các quả cầu.
:::

::: derivation der:mcl-mass-action (Hai dòng) {lean="none: đại số với một định nghĩa"}
Định luật tác dụng khối lượng (@law:far-mass-action) nói rằng nồng độ của các quả cầu là $K c_1^{\,N}$, với một hằng số $K$. Mỗi quả cầu có $N$ phân tử, nên $c_\mathrm b = N K c_1^{\,N}$. Bây giờ hãy đặt cho hằng số một cái tên khác. Chọn $c_0$ sao cho $N K c_0^{\,N} = c_0$. Chia hai dòng cho nhau, và @eq:mcl-mass-action hiện ra. Với $c_1 = c_0$, nó cho $c_\mathrm b = c_0$, tức là $c = 2c_0$.
:::

Một hằng số có đơn vị (L/mol)⁵⁹ thì không nói gì với ai cả. Còn $c_0$ là một nồng độ, và bạn sẽ thấy nó gần bằng cmc.

::: example ex:mcl-switch (Mỗi phần thêm vào đi đâu?)
*Câu hỏi.* Lấy $N = 60$ và $c_0 = \qty{8.0}{mmol/L}$. Có bao nhiêu xà phòng ở dạng đơn lẻ khi tổng cộng có 4, 7, 8, 9, 10, 16 và 40 mmol/L?

*Tính tay một trường hợp.* Lấy tổng bằng 10, và đoán rằng 7,8 là tự do. Khi đó trong các quả cầu có $8{,}0 \times (7{,}8/8{,}0)^{60} = 8{,}0 \times 0{,}219 = 1{,}75$. Cộng lại được 9,55, hơi thấp. Với 7,83 tự do thì được $8{,}0 \times 0{,}276 = 2{,}2$, và cộng lại là 10,0. Đúng rồi.

*Tất cả các trường hợp,* bằng một chương trình nhỏ:

| Tổng lượng xà phòng, mmol/L | 4 | 7 | 8 | 9 | 10 | 16 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| đơn lẻ | 4,0 | 7,0 | 7,6 | 7,8 | 7,8 | 8,0 | 8,2 |
| trong quả cầu | 0,0 | 0,0 | 0,4 | 1,2 | 2,2 | 8,0 | 31,8 |

*Nhìn lại.* Từ 10 đến 40, ta đã thêm 30 mmol/L, và phần đơn lẻ tăng thêm 0,4. Đây là lời giải cho dự đoán của bạn ở đầu chương: trong 10 mmol/L có khoảng 8 vẫn đơn lẻ. Không phải 10, cũng không phải 2.
:::

::: figure fig:mcl-free-stays-flat {fig=p8-08-free-stays-flat width=1}
Phân tử đơn lẻ và xà phòng trong quả cầu theo tổng lượng xà phòng, tính bằng @eq:mcl-mass-action. Đường nét đứt cho thấy một cái đầu có điện tích làm gì.
:::

## Vì sao nó gần như một công tắc? {#sec:mcl-switch}

Hãy nhìn số mũ. Tăng xà phòng tự do lên một phần trăm, và xà phòng trong các quả cầu tăng theo hệ số $1{,}01^{60} = 1{,}8$. Tăng năm phần trăm thì nó gấp 19 lần. Giảm mười phần trăm thì chỉ còn lại hai phần nghìn. *Vậy xà phòng tự do không tăng lên được.* Nó vừa nhích lên một sợi tóc, các quả cầu đã lấy hết phần thừa.

::: figure fig:mcl-sixty-or-none {fig=p8-08-sixty-or-none interactive=mcl-sixty-or-none width=1}
Phần xà phòng ở trong các quả cầu, với những nhóm 5, 20 và 60 phân tử. Nhóm càng lớn thì chỗ gãy càng gắt. Trên trang web, bạn chọn số phân tử và lượng xà phòng.
:::

Với những nhóm năm phân tử thì hoàn toàn không có chỗ gãy (@fig:mcl-sixty-or-none). Các quả cầu bắt đầu sớm và tăng chậm, và sẽ không ai nói đến một nồng độ tới hạn. *Cmc là con đẻ của con số lớn.*

Nhưng vì sao lại sáu mươi ngay một lúc? Vì sao không có các cặp, không có nhóm mười? Hãy nghĩ đến hai cái đuôi đầu tiên gặp nhau (@fig:mcl-why-a-switch). Nằm cạnh nhau, chúng giấu được khỏi nước một phần nhỏ chiều dài của mình, đồng thời kéo hai cái đầu mang dấu trừ lại gần nhau. Đó là một cuộc đổi chác lỗ vốn. Với mười đuôi vẫn chưa tốt: phần lớn mỗi đuôi còn ướt. Chỉ khi đám đông đủ lớn để có một *bên trong*, mỗi thành viên mới mới tìm được chỗ khô. Vì thế có những phân tử đơn lẻ và có những quả cầu đầy đủ, còn ở giữa thì gần như không có gì.

::: figure fig:mcl-why-a-switch {fig=p8-08-why-a-switch width=1}
Hai, mười và sáu mươi. Màu xanh lam đánh dấu phần đuôi còn chạm nước. Chỉ nhóm lớn có bên trong khô.
:::

## Vì sao không phải sáu trăm? {#sec:mcl-why-not-larger}

Nếu nhiều hơn là tốt hơn, vì sao quả cầu dừng ở khoảng sáu mươi? Có hai điều giữ nó lại (@fig:mcl-why-not-larger).

::: figure fig:mcl-why-not-larger {fig=p8-08-why-not-larger width=1}
Hai lí do để dừng lại. Trái: các đầu đẩy nhau. Phải: một quả cầu tròn không thể dày hơn hai cái đuôi, nếu không thì nó có một lỗ ở giữa.
:::

*Các đầu đẩy nhau.* Trong một quả cầu lớn hơn, diện tích dành cho mỗi đầu nhỏ hơn. Các dấu trừ lại gần nhau hơn, và điều này tốn nhiều hơn phần các đuôi được.

*Các đuôi quá ngắn.* Một cái đuôi 12 carbon với tới 1,67 nm, không hơn: 0,126 nm cho mỗi carbon (@ex:soa-size), và 0,15 nm cho đầu mút. Một quả cầu tròn có bán kính lớn hơn sẽ rỗng ở giữa, mà không có thứ gì như thế. Bao nhiêu cái đuôi vào được một quả cầu có bán kính này? Một cái đuôi chiếm 0,350 nm³, gần như trong một thứ dầu lỏng, nên
$$ N_\text{max} = \frac{\tfrac{4}{3}\pi\,(\qty{1.67}{nm})^3}{\qty{0.350}{nm^3}} = 56 . $$
Sáu mươi đã là quá nhiều cho một quả cầu tròn! Vậy các quả cầu phải hơi dẹt, và đó là điều neutron nhìn thấy: ở một phần trăm và 40 °C, hai bán trục của phần bên trong là 1,4 và 2,1 nm [@hammouda2013]. Nếu các đầu cho phép một đám đông lớn hơn nữa, hình dạng phải đổi. Chương 9 của tập này bắt đầu từ đó.

## Bên trong trông thế nào {#sec:mcl-real-ball}

Sách vở vẽ một ngôi sao: sáu mươi tia thẳng, tất cả từ một điểm. Bạn đã thấy nó cả trăm lần, và chúng tôi cũng đã vẽ như thế. Nó là một kí hiệu, như hình người que là kí hiệu cho một con người.

::: figure fig:mcl-real-ball {fig=p8-08-real-ball interactive=mcl-real-ball width=0.95}
Mô hình một quả cầu có sáu mươi phân tử, mỗi cái đuôi cong theo cách riêng. Chúng tôi tạo ra nó bằng các số ngẫu nhiên. Nó không phải là số đo. Trên trang web, bạn xoay được nó.
:::

::: figure fig:mcl-drawing-against-ball {fig=p8-08-drawing-against-ball width=1}
Bên trái là ngôi sao trong sách, bên phải là một quả cầu gần với quả cầu thật hơn. Ngôi sao sai ở ba điểm.
:::

Quả cầu thật khác ở chỗ nào?

- *Bên trong là chất lỏng.* Các đuôi cong lại và chuyển động, như trong một giọt dầu. Trong một nghiên cứu bằng tia X, phần bên trong dày bằng 80 đến 90 phần trăm chiều dài của một cái đuôi duỗi thẳng, nên nó "mềm dẻo" mà vẫn xếp khít [@oliver2013].
- *Không có điểm nào ở chính giữa.* Sáu mươi cái đuôi không thể cùng kết thúc ở đó. Một số kết thúc gần mặt ngoài.
- *Mặt ngoài gồ ghề.* Các đầu chỉ phủ một phần của nó. Một quả cầu có 60 đầu dành khoảng 0,6 nm² cho mỗi đầu, gấp khoảng ba lần tiết diện của một cái đuôi. Giữa các đầu, nước chạm vào đuôi. Còn phần bên trong thì khô: neutron không tìm thấy nước ở đó [@hammouda2013].

Vậy các đuôi không rời nước hoàn toàn. Chúng rời phần lớn, và thế là đủ.

## Còn khi có điện tích? {#sec:mcl-free-falls}

Người dẫn đường của chúng ta có điện tích, và natri của nó đi cùng (@sec:mcl-price). Trong @thm:mcl-energy, cái cố định là *tích* của xà phòng tự do và natri tự do. Quá cmc, mỗi phần xà phòng mới mang theo natri, và một phần natri ấy vẫn tự do. Vậy natri tự do ngày càng nhiều, và xà phòng tự do phải *ít đi*.

::: remark rem:mcl-even-falls (Nhiều xà phòng hơn, ít phân tử đơn lẻ hơn)
Với $c_1\,c_\mathrm{Na}^{\,0{,}69} = 8{,}2^{1{,}69}$ và với 31 phần trăm natri của các quả cầu là tự do, chúng tôi tính được 8,2 mmol/L phân tử đơn lẻ tại cmc, 7,2 khi tổng là 16 mmol/L, và 5,2 khi tổng là 40. Đó là đường nét đứt trong @fig:mcl-free-stays-flat. Đây là một mô hình với các ion lí tưởng, nên hãy tin vào chiều thay đổi nhiều hơn là vào chữ số thứ hai.
:::

Vậy "xà phòng tự do ở nguyên chỗ cũ" là một câu đầu tiên tốt, và với xà phòng có điện tích thì câu thứ hai là "hoặc nó giảm một chút". Nó không bao giờ tăng nhiều. Sự thật đơn giản này trở lại hai lần nữa trong tập này, ở Chương 12.

::: figure fig:mcl-check-count {fig=p8-08-check-count width=0.95}
Cho câu 1. Một cốc có 16 mmol/L xà phòng. Lấy phần đơn lẻ là 8 mmol/L và mỗi quả cầu có sáu mươi thành viên.
:::

::: check chk:mcl-sixty
1. Hãy nhìn @fig:mcl-check-count. Trong một lít có bao nhiêu mmol *quả cầu*, và ứng với mỗi quả cầu có bao nhiêu phân tử đơn lẻ?
2. Hãy tính $0{,}95^{60}$ và $0{,}95^{5}$. Hai con số này nói gì về chỗ gãy của đường cong?
3. Có người pha loãng một dung dịch 16 mmol/L đến thể tích gấp đôi. Điều gì xảy ra với các quả cầu?
4. Vì sao một quả cầu tròn gồm các đuôi 12 carbon không thể dày 5 nm?
:::
