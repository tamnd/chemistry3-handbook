---
title: Bài tập
source: content/Q1-quantum-chemistry/07-the-variational-principle/exercises.md
source_hash: 80fdaf89
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể tốn cả một buổi tối, và phần lời giải có gợi ý cho mỗi bài ba sao. Hãy đoán đáp án trước khi tính, và viết phỏng đoán ra. Nếu không nói gì khác, năng lượng trong một cái hộp tính theo đơn vị là mức thấp nhất $E_1$. Các con số không ghi nguồn là tự đặt ra.

## Những bước đầu tiên

::: exercise exr:gue-impossible {level=1 kind=estimation views=true}
Một cái hộp có sàn phẳng có mức thấp nhất ở 0,376 eV. Một lớp học tính bảy hàm thử và ghi lên bảng: 0,38; 0,52; 0,33; 1,50; 0,376; 12 và 0,75 eV.

- *(a)* Số nào chắc chắn sai? Số nào thuộc về chính hàm đúng?
- *(b)* Hãy vẽ các số trên bảng thành những thanh đứng trên một vạch. Bên cạnh các thanh 0,38; 1,50 và 12 eV, hãy vẽ một đường cong có thể thuộc về chúng, và đám mây của mỗi đường cong.
- *(c)* Một bạn học sinh muốn lấy trung bình của bảy con số làm giá trị tốt nhất. Bạn sẽ nói gì với bạn ấy?
:::

::: exercise exr:gue-flat-table {level=1 kind=computation}
*Trước khi tính.* Một hàm thử đi từ 0 lên theo một đường thẳng trên bề rộng $a$, chạy ngang, rồi đi xuống theo một đường thẳng trên cùng bề rộng ấy (@fig:gue-problem-table). Dốc đứng thì ngắn, còn dốc thoải thì rẻ. Bạn nghĩ $a$ tốt nhất ở gần 0,1, gần 0,25 hay gần 0,4 chiều dài cái hộp?

- *(a)* Hãy chỉ ra rằng $\frac{E}{E_1} = \frac{2}{\pi^2a\left(1 - \frac43a\right)}$, với $a$ tính theo chiều dài cái hộp.
- *(b)* Hãy tìm $a$ tốt nhất và năng lượng của nó.
- *(c)* Với $a = \tfrac12$ thì được gì, và đó là đường cong nào?
:::

::: figure fig:gue-problem-table {fig=q1-07-problem-flat-table width=0.95}
Cho @exr:gue-flat-table. Ba cái bàn có dốc rộng 0,1; 0,25 và 0,4 chiều dài cái hộp.
:::

::: exercise exr:gue-two-rooms {level=1 kind=computation}
Một electron ở trạng thái thấp nhất của một cái hộp phẳng có chiều dài 1. Đột nhiên bức tường phải lùi ra xa, và cái hộp có chiều dài 2 (@fig:gue-problem-two-rooms). Vào đúng lúc ấy, hàm của electron vẫn là hàm cũ.

- *(a)* Độ xen phủ của hàm cũ với trạng thái thấp nhất của cái hộp dài là $\frac{8}{3\pi\sqrt2}$. Hãy tính nó. Bạn sẽ tìm thấy electron ở trạng thái thấp nhất của cái hộp dài trong bao nhiêu phần của số lần đo?
- *(b)* Độ xen phủ với trạng thái *thứ hai* của cái hộp dài là $\frac{1}{\sqrt2}$. Vì sao số này lớn hơn? Hãy nhìn hình.
- *(c)* Tính trung bình, năng lượng của electron cao hơn hay thấp hơn mức thấp nhất của cái hộp dài? Hãy trả lời mà không tính.
:::

::: figure fig:gue-problem-two-rooms {fig=q1-07-problem-two-rooms width=0.95}
Cho @exr:gue-two-rooms. Hàm cũ, và hai trạng thái đầu tiên của cái hộp dài gấp đôi.
:::

::: exercise exr:gue-mixture-from-graph {level=1 kind=data}
Bạn trộn hai hàm không xen phủ nhau. @fig:gue-problem-angle cho thấy năng lượng theo góc $\theta$, với $c_1 = \cos\theta$ và $c_2 = \sin\theta$.

- *(a)* Đọc $H_{11}$ và $H_{22}$ từ đường cong. Bạn tìm chúng ở những góc nào?
- *(b)* Đọc góc tốt nhất và năng lượng tốt nhất, rồi năng lượng cao nhất. Tổng của hai năng lượng này phải bằng bao nhiêu?
- *(c)* Độ ghép $H_{12}$ mang dấu gì? Hãy tính nó từ giá trị ở 45°.
:::

::: figure fig:gue-problem-angle {fig=q1-07-problem-energy-by-angle width=0.95}
Cho @exr:gue-mixture-from-graph. Năng lượng của một hàm trộn từ hai hàm tự đặt ra, theo góc của hàm trộn.
:::

::: exercise exr:gue-below-hydrogen {level=1 kind=context}
Một người bạn tính hydrogen với hai hình chuông của @ex:gue-two-bells. Bạn ấy tìm được ma trận có các hàng (−0,4136; −0,4832) và (−0,4832; 0,1305), giải nó và được −0,696 $E_\mathrm{h}$. "Tớ đã thắng sách giáo khoa", bạn ấy viết.

- *(a)* Làm sao bạn biết có lỗi, trước cả khi đi tìm nó?
- *(b)* Hãy tìm lỗi ấy. Cả bốn con số trong ma trận của bạn ấy đều đúng.
- *(c)* Bạn ấy nói: "Hình chuông kia có năng lượng lớn hơn 0, nên nó chẳng quan trọng bao nhiêu." Bạn trả lời thế nào?
:::

## Hai ý cùng một lúc

::: exercise exr:gue-fin {level=2 kind=derivation}
Đường cong $\phi = x^2(1 - x)$ trong một cái hộp có chiều dài 1 nghiêng về một bên.

- *(a)* Đỉnh của nó ở đâu?
- *(b)* Hãy chỉ ra rằng năng lượng của nó là $14/\pi^2$, và cho biết sai số tính bằng phần trăm.
- *(c)* Xác suất của hai trạng thái đầu là $c_1^2 = 0{,}874$ và $c_2^2 = 0{,}123$. Hai trạng thái này cho năng lượng bao nhiêu? Phần còn lại ở đâu?
- *(d)* Hãy thêm một hàm thứ hai để chữa chỗ hỏng, không dùng tích phân nào. Bạn sẽ chọn hàm nào?
:::

::: exercise exr:gue-bell-for-a-spring {level=2 kind=derivation}
Một hạt trên một đường thẳng có $\hat H = -\frac12\frac{\mathrm{d}^2}{\mathrm{d}x^2} + V(x)$, trong những đơn vị làm cho mọi hằng số bằng một. Hãy lấy hình chuông $\phi = \mathrm{e}^{-gx^2}$. Trong các đơn vị này, chuyển động của nó tốn $\tfrac g2$. Trung bình của $x^2$ là $\tfrac1{4g}$, và trung bình của $x^4$ là $\tfrac{3}{16g^2}$.

- *(a)* Với một cái lò xo, $V = \tfrac12x^2$, hãy tìm $g$ tốt nhất và năng lượng. Chương 4 có giá trị đúng là $\tfrac12$. Bạn kết luận gì về hình chuông này?
- *(b)* Với một bức tường cứng hơn, $V = x^4$, hãy tìm $g$ tốt nhất và năng lượng.
- *(c)* Một phép tính cho 0,6680 ở câu (b). Sai số lớn bao nhiêu phần trăm? Hàm đúng phải khác hình chuông ở chỗ nào?
:::

::: exercise exr:gue-helium-ion {level=2 kind=computation}
Ion He⁺ có một electron và một hạt nhân có điện tích $Z = 2$. Mức thấp nhất của nó là $-\tfrac12Z^2 = -2$, tính bằng hartree.

- *(a)* @eq:gue-bell-energy thay đổi thế nào nếu lực hút mạnh gấp $Z$ lần?
- *(b)* Hãy tìm $g$ tốt nhất và năng lượng cho $Z$ bất kì.
- *(c)* Một hình chuông đạt được bao nhiêu phần của năng lượng đúng ở hydrogen, và bao nhiêu phần ở He⁺? Vì sao hai số ấy bằng nhau?
:::

::: exercise exr:gue-two-wells {level=2 kind=computation}
Một electron có thể ngồi trong hai cái giếng bằng nhau đặt cạnh nhau, mỗi giếng có một hàm (@fig:gue-problem-double-well). Các con số tự đặt ra là $H_{11} = H_{22} = -1{,}0$ eV, $H_{12} = -0{,}8$ eV và $S_{12} = 0{,}5$.

- *(a)* Hãy tìm cả hai năng lượng, có kể sự xen phủ.
- *(b)* Hãy tìm lại chúng với độ xen phủ đặt bằng 0. Sự xen phủ làm gì với mức dưới, và làm gì với mức trên?
- *(c)* Trong câu (a), mức nào đã dời xa −1,0 eV hơn?
:::

::: figure fig:gue-problem-double-well {fig=q1-07-problem-double-well width=0.95}
Cho @exr:gue-two-wells. Hai cái giếng, mỗi giếng có một hàm riêng. Phần diện tích màu xám là chỗ hai hàm xen phủ nhau.
:::

::: exercise exr:gue-bump {level=2 kind=computation views=true}
Sàn của một cái hộp có một cái bướu ở một phần ba chính giữa, cao $4E_1$ (@fig:gue-problem-bump).

- *(a)* Ba người bạn vẽ đám mây của trạng thái thấp nhất. A vẽ một ngọn đồi ở giữa, B vẽ hai ngọn đồi với một chỗ trũng nông, còn C vẽ hai ngọn đồi mà ở giữa không có gì. Bạn tin ai? Hãy viết ra trước đã.
- *(b)* Lấy trạng thái 1 và trạng thái 3 của cái hộp đơn giản. Các diện tích trên phần ba chính giữa là 0,6090 cho $\psi_1^2$, 0,3333 cho $\psi_3^2$ và −0,4135 cho $\psi_1\psi_3$. Hãy lập ma trận và tìm năng lượng thấp nhất. Vì sao ta bỏ trạng thái 2 ra ngoài?
- *(c)* Hãy tìm hàm trộn, rồi tính độ cao của hàm ở chính giữa và ở 0,29. Ai đã đúng?
- *(d)* Hãy vẽ hàm trộn, đám mây của nó, và năng lượng của nó giữa hai mức 2 và 4.
:::

::: figure fig:gue-problem-bump {fig=q1-07-problem-well-with-a-bump width=1}
Cho @exr:gue-bump. Bên trái: cái hộp có bướu. Bên phải: những đám mây mà A, B và C vẽ.
:::

::: exercise exr:gue-energy-against-density {level=2 kind=data}
Đây lại là những tổng tốt nhất của các hình chuông cho hydrogen, mỗi tổng có hai sai số: của năng lượng, và của mật độ ở hạt nhân.

| Số hình chuông | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sai số của năng lượng, $10^{-3}E_\mathrm{h}$ | 75,6 | 14,2 | 3,02 | 0,722 | 0,190 | 0,054 |
| Sai số của mật độ, phần trăm | 76,0 | 45,0 | 26,0 | 15,6 | 9,7 | 6,2 |

- *(a)* Hãy vẽ logarit của hàng thứ hai theo logarit của hàng thứ nhất. Bạn thấy gì?
- *(b)* Hãy tìm độ dốc. Nếu sai số của năng lượng giảm 1000 lần thì sai số của mật độ giảm bao nhiêu lần?
- *(c)* Bạn cần mật độ này đúng đến một phần trăm. Bạn sẽ cần sai số nào của năng lượng, nếu đường ấy cứ đi tiếp như vậy?
- *(d)* *Con số này không nói điều gì?* Một bài báo cho một năng lượng có sai số $10^{-5}E_\mathrm{h}$. Hãy viết một câu cho người đọc bài ấy.
:::

## Cho một buổi tối dài

::: exercise exr:gue-how-much-is-right {level=3 kind=derivation}
Rốt cuộc, từ năng lượng bạn vẫn biết được một điều gì đó về hàm.

- *(a)* Hãy chỉ ra rằng xác suất của mọi trạng thái sai gộp lại nhiều nhất là
$$ 1 - c_1^2 \le \frac{E[\phi] - E_1}{E_2 - E_1}. $$
- *(b)* Điều này hứa gì cho parabol trong cái hộp? Xác suất tính được là $c_1^2 = 960/\pi^6$. Hãy so sánh.
- *(c)* Parabol đối xứng. Làm sao để lời hứa tốt hơn nhiều?
- *(d)* Công thức hứa gì cho một hình chuông ở hydrogen, với $E_2 = -\tfrac18E_\mathrm{h}$? Xác suất tính được của trạng thái thấp nhất là 0,957.
:::

::: exercise exr:gue-odd-state {level=3 kind=derivation}
Bạn muốn biết mức thứ hai của cái hộp phẳng mà không biết hàm của nó. Bạn chỉ biết rằng nó là hàm lẻ: nửa phải là nửa trái lấy ngược dấu.

- *(a)* Vì sao năng lượng của mọi phỏng đoán lẻ đều nằm ở mức thứ hai hoặc cao hơn?
- *(b)* Hãy tính năng lượng của $\phi = x(1 - x)(1 - 2x)$ theo đơn vị $E_1$. Sai số lớn bao nhiêu?
- *(c)* Trong một cái hộp có bậc trên sàn, mẹo này không dùng được. Vì sao?
:::

::: exercise exr:gue-your-own-bells {level=3 kind=computation}
Hãy tự chọn hai số mũ cho hydrogen, một số giữa 0,15 và 0,25, một số giữa 1 và 2. Đừng lấy 0,2 và 1,3.

- *(a)* Tính độ xen phủ và ba phần tử bằng @eq:gue-bell-integrals.
- *(b)* Tìm năng lượng thấp hơn bằng @eq:gue-determinant, hoặc bằng các trục vuông góc.
- *(c)* Tìm tỉ số của hai hệ số.
- *(d)* Bạn kém −0,48581 $E_\mathrm{h}$ bao nhiêu? Điều này nói gì về việc phải cẩn thận đến đâu khi chọn các số mũ?
:::

::: exercise exr:gue-no-use {level=3 kind=context}
Một chương trình cho các phân tử có thể thêm từng hàm một. Mỗi hàm mới đều tốn thời gian. Chương trình chỉ nên thêm những hàm có ích.

- *(a)* Bạn có hàm trộn tốt nhất $\phi$ với năng lượng $E$, và một hàm mới $\chi$ không xen phủ với $\phi$. Năng lượng của nó là $H_{\chi\chi}$, và độ ghép là $H_{\phi\chi}$. Khi nào thì $\chi$ không đem lại gì cả?
- *(b)* Hãy chỉ ra rằng với một độ ghép nhỏ, phần được lợi vào khoảng $H_{\phi\chi}^2/(H_{\chi\chi} - E)$.
- *(c)* Hãy thử điều này với viên gạch thứ ba trong cái hộp có bậc: $E = 1{,}7765$, $H_{33} = 10$, và độ ghép là −0,130. Ma trận đã cho 1,7744.
- *(d)* Hãy kể ba loại hàm không có ích, mỗi loại kèm một ví dụ từ chương này.
:::

::: exercise exr:gue-learning-machine {level=3 kind=context}
Một máy tính có thể giữ một hàm thử có một trăm nghìn cái núm, dưới dạng một cái mạng biết học. Nó học theo một quy tắc: vặn các núm sao cho năng lượng trung bình giảm [@pfau2020]. Các năng lượng là trung bình trên những mẫu lấy ngẫu nhiên, nên số nào cũng có một sai số thống kê. Với nguyên tử helium (heli), một cái mạng tự đặt ra in ra danh sách này, tính bằng hartree (@fig:gue-problem-machine).

| Vòng | 1 | 10 | 100 | 1000 | 3000 | 10 000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Năng lượng | −2,710 | −2,852 | −2,889 | −2,9012 | −2,9044 | −2,9035 |
| Sai số thống kê | 0,010 | 0,005 | 0,002 | 0,0010 | 0,0006 | 0,0002 |

Năng lượng chính xác của nguyên tử này khi hạt nhân đứng yên là −2,9037 $E_\mathrm{h}$ (Chương 8).

- *(a)* Chưa ai từng cho cái mạng xem một đáp án nào. Vì sao nó vẫn học được?
- *(b)* Vòng 3000 nằm thấp hơn năng lượng chính xác. Cái mạng có phá vỡ nguyên lí không?
- *(c)* Ở vòng 10 000, năng lượng đúng đến 0,0002. Bây giờ bạn biết gì về hàm, và không biết gì? Bạn sẽ đòi phép thử nào?
- *(d)* Với một phân tử mới, không ai biết năng lượng chính xác. Hai cái mạng cho −40,512 ± 0,001 và −40,498 ± 0,001. Bạn tin mạng nào hơn, và vì sao chỉ lập luận được như thế khi có nguyên lí biến phân?
:::

::: figure fig:gue-problem-machine {fig=q1-07-problem-learning-machine width=1}
Cho @exr:gue-learning-machine. Các núm, các mẫu và năng lượng chạy thành một vòng. Bên phải là các năng lượng trong danh sách với sai số thống kê của chúng, và vạch của năng lượng chính xác.
:::
