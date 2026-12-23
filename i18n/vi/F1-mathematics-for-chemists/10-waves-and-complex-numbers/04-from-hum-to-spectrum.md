---
title: Từ tiếng ngân đến phổ
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/04-from-hum-to-spectrum.md
source_hash: 6d68fc16
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:wav-tube-in-magnet trở lại với cái ống trong nam châm. Sau xung, các nam châm nhỏ của mẫu cùng quay với nhau, và cuộn dây cảm nhận tổng của chúng. Nhưng chúng không ở bên nhau mãi. Mỗi lúc, mỗi nam châm nhỏ chịu một trường hơi khác, có cái nhanh lên một chút, có cái chậm đi một chút, và sau một hai giây chúng chỉ về mọi hướng [@wikipediarelaxation2026]. Khi ấy tổng các mũi tên bằng không, dù mũi tên nào cũng vẫn quay.

::: figure fig:wav-tube-in-magnet {fig=f1-10-tube-in-magnet width=1}
Ba cách nhìn tín hiệu. Điều bạn thấy: một cái ống trong một cuộn dây, bên trong một nam châm. Điều các hạt nhân làm: lúc đầu chúng quay cùng nhau, về sau chúng chỉ về mọi hướng. Điều kí hiệu nói: một nốt có biên độ giảm dần.
:::

## Một nốt tắt dần {#sec:wav-fading}

Với một mẫu trong chất lỏng, biên độ giảm theo hàm mũ, và với hydrogen thì việc này mất vài giây [@wikipediafid2026]. Ta biết đường cong ấy từ tốc độ của phản ứng bậc một. Với hằng số thời gian $\tau$, một nốt có tần số $\nu_0$ cho đường cong trong @fig:wav-fading-tone:

$$ s(t) = s_0\,\mathrm{e}^{-t/\tau}\,\mathrm{e}^{\mathrm{i}2\pi\nu_0 t}. $$ {#eq:wav-fading}

::: figure fig:wav-fading-tone {fig=f1-10-fading-tone width=0.85}
Một nốt 10 Hz tắt dần với $\tau = \qty{0.5}{s}$ (cái bóng thứ nhất). Đường nét đứt là $s_0\,\mathrm{e}^{-t/\tau}$. Sau một $\tau$, độ cao còn 37 phần trăm, sau ba $\tau$ còn 5 phần trăm.
:::

Trong các sách về cộng hưởng từ, hằng số thời gian này được viết là $T_2^*$. Ta giữ $\tau$, như ở Chương 7.

Bây giờ hãy dùng cái sàng. Trung bình trên một thời gian dài không còn giúp được nữa: sau một lúc thì nốt đã hết, và bạn chờ càng lâu thì trung bình càng gần không. Vậy hãy bỏ phép chia cho thời gian, và lấy cả diện tích dưới tích ấy. Không mất gì cả, vì sau khi tiếng ngân đã tắt thì diện tích không tăng nữa.

::: definition def:wav-fourier (Phổ của một tiếng ngân) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một tín hiệu $s(t)$ bắt đầu ở $t = 0$ và tắt dần. **Biến đổi Fourier** của nó tại tần số $\nu$ là
$$ S(\nu) = \int_0^\infty s(t)\,\mathrm{e}^{-\mathrm{i}2\pi\nu t}\,\mathrm{d}t. $$ {#eq:wav-fourier}
:::

Hãy đọc nó từ trong ra. Tín hiệu thì đã cho. Thừa số thứ hai chạy theo với tần số $\nu$. Tích phân cộng những gì còn lại. Với mỗi $\nu$, kết quả là một số phức, một mũi tên. Điện áp nhân thời gian là $\mathrm{V\,s}$, hay vôn trên hertz: $S$ cho biết có bao nhiêu tín hiệu ứng với mỗi hertz của trục. (Ở các chương khác, chữ $S$ là entropy. Hai thứ ấy không liên quan gì với nhau.)

## Vạch của một nốt tắt dần {#sec:wav-line}

Với một nốt thì ta đoán được gì? Nếu bạn chạy đúng $\nu_0$, mũi tên đứng yên và ngắn dần. Diện tích là $s_0\tau$, đúng con số từ câu hỏi thứ tư của phần mở đầu. Nếu bạn chạy sai nhịp một chút, mũi tên có thời gian quay đi một ít trước khi tắt, và các mảnh triệt tiêu nhau một phần. Nếu nhịp của bạn sai nhiều, mũi tên quay nhiều vòng và gần như mọi thứ triệt tiêu. Vậy phổ của một nốt là một ngọn đồi quanh $\nu_0$, và nó rộng nếu nốt tắt nhanh.

::: derivation der:wav-lorentz (Vạch của một nốt tắt dần) {lean="none: một tích phân suy rộng của hàm mũ phức; thư viện Mathlib có sẵn"}
Đặt @eq:wav-fading vào @eq:wav-fourier. Mọi luỹ thừa của $\mathrm{e}$ nhập làm một:
$$ S(\nu) = s_0\int_0^\infty \mathrm{e}^{-(1/\tau + \mathrm{i}2\pi(\nu-\nu_0))\,t}\,\mathrm{d}t. $$
Diện tích dưới $\mathrm{e}^{-kt}$ từ không đến vô tận là $1/k$. Lí do của nó là độ dốc của $\mathrm{e}^{-kt}$ bằng $-k$ lần chính nó, và lí do ấy cũng đúng với một $k$ phức, chừng nào mũi tên còn ngắn dần. Vì thế
$$ S(\nu) = \frac{s_0}{1/\tau + \mathrm{i}2\pi(\nu-\nu_0)} = \frac{s_0\tau}{1 + \mathrm{i}x}, \qquad x = 2\pi(\nu-\nu_0)\tau. $$ {#eq:wav-line}
Số $x$ không có đơn vị. Nó là góc mà nhịp của bạn lệch đi trong một $\tau$. Để thấy hai phần, hãy nhân cả tử và mẫu với $1 - \mathrm{i}x$:
$$ S(\nu) = s_0\tau\,\frac{1}{1+x^2} - \mathrm{i}\,s_0\tau\,\frac{x}{1+x^2}. $$ {#eq:wav-two-parts}
Phần thực, vẽ trong @fig:wav-line-shape, có đỉnh tại $x = 0$, với độ cao $s_0\tau$. Nó còn một nửa độ cao ấy tại $x = \pm 1$, tức là $\nu - \nu_0 = \pm 1/(2\pi\tau)$. Bề rộng đầy đủ ở nửa độ cao là gấp đôi số này:
$$ \Delta\nu_{1/2} = \frac{1}{\pi\tau}. $$ {#eq:wav-width}
:::

::: figure fig:wav-line-shape {fig=f1-10-line-shape width=0.85}
Phần thực của vạch với $\tau = \qty{0.5}{s}$. Độ cao của nó là $s_0\tau$, và bề rộng của nó ở nửa độ cao là $1/(\pi\tau) = \qty{0.64}{Hz}$. Hai chân của nó rộng: cách tâm mười nửa bề rộng, vạch vẫn còn 1 phần trăm độ cao.
:::

Đường cong của @fig:wav-line-shape có tên là [vạch Lorentz]{.idx}. Bạn gặp nó ở mọi nơi có một dao động tắt dần theo hàm mũ, từ một hạt nhân trong nam châm đến một phân tử phát ra ánh sáng.

::: example ex:wav-width (Từ giây sang hertz)
Một tiếng ngân tắt dần với $\tau = \qty{0.5}{s}$. Các vạch của nó rộng bao nhiêu? Có gì thay đổi nếu nó tắt nhanh gấp năm lần?
$$ \frac{1}{\pi \times \qty{0.5}{s}} = \qty{0.64}{Hz}, \qquad \frac{1}{\pi \times \qty{0.1}{s}} = \qty{3.2}{Hz}. $$
Trong một máy đo phổ 400 MHz, bề rộng thứ hai là 0,008 ppm. Các vạch của ethanol cách nhau 7,1 Hz, nên trong cả hai trường hợp bạn vẫn thấy bốn vạch và ba vạch. Với $\tau = \qty{0.02}{s}$ thì bề rộng là 16 Hz, và mỗi nhóm nhoè thành một cái bướu.
:::

Hãy nhớ điều này bằng một câu không có công thức: cái gì lâu thì sắc nét, cái gì ngắn thì rộng. Nó trở lại trong mọi loại quang phổ.

## Hai phần và một pha {#sec:wav-phasing}

Phổ là một số phức cho mỗi tần số. Hai phần của nó dùng để làm gì? @fig:wav-real-and-imaginary vẽ cả hai. Phần thực là một đỉnh gọn gàng. Phần ảo lên ở một bên và xuống ở bên kia. Nó không phải là một đỉnh, và nó có hai cánh tay dài.

::: figure fig:wav-real-and-imaginary {fig=f1-10-real-and-imaginary width=1}
(a) Phần thực (nét liền) và phần ảo (nét đứt) của một vạch. (b) Phần thực, nếu nốt bắt đầu với pha 60°. Nó là một hỗn hợp của hai đường cong trong (a), và nó bị nghiêng.
:::

Ta đã giả thiết rằng nốt bắt đầu ở góc không. Nếu nó bắt đầu với pha $\varphi$, mỗi giá trị đọc được nhân với $\mathrm{e}^{\mathrm{i}\varphi}$, và cả phổ cũng vậy. Hai phần trộn vào nhau. Khi ấy phần thực không còn là một đỉnh gọn gàng nữa, như trong @fig:wav-real-and-imaginary (b), và với 180° thì nó còn lộn ngược xuống.

Điều này xảy ra trong mọi phép đo thật, vì một lí do đơn giản. Máy không thể nghe trong lúc nó đang phát xung. Giả sử nó bắt đầu nghe muộn 10 µs. Trong thời gian này một mũi tên 1410 Hz đã quay $360^\circ \times 1410 \times 0{,}000010 = 5{,}1^\circ$, và một mũi tên 422 Hz đã quay 1,5°. Mỗi vạch bắt đầu với một pha riêng. Dù vậy không có gì mất đi. Cả số phức vẫn còn đó, nên nhà hoá học, hoặc chương trình, nhân phổ với $\mathrm{e}^{-\mathrm{i}\varphi}$ và dựng các vạch đứng thẳng trở lại. Khi bắt đầu muộn, pha tăng đều dọc theo trục, 0,0036° cho mỗi hertz, nên mỗi tần số có $\varphi$ riêng của mình. Nếu mọi nốt bắt đầu với cùng một pha, một thừa số là đủ cho cả phổ. Nếu trong tệp chỉ có phần thực thì bạn không làm được phép nhân này. Phần ảo không phải là đồ thừa. Nhờ nó mà ta sửa được đỉnh.

## Đếm các nguyên tử {#sec:wav-area}

Có thể bạn nghĩ rằng độ cao của một vạch cho biết trong nó có bao nhiêu hạt nhân. Nhưng độ cao là $s_0\tau$, và nó phụ thuộc vào việc nốt tắt nhanh đến đâu. Diện tích thì làm tốt hơn.

::: derivation der:wav-area (Diện tích dưới một vạch) {lean="none: diện tích dưới 1/(1+x^2), thư viện Mathlib có sẵn"}
Ta muốn tìm diện tích dưới $s_0\tau/(1+x^2)$. Với $x = 2\pi(\nu-\nu_0)\tau$, một bước $\mathrm{d}\nu$ trên trục là $\mathrm{d}x/(2\pi\tau)$. Vậy
$$ \int S_\mathrm{real}\,\mathrm{d}\nu = \frac{s_0\tau}{2\pi\tau}\int_{-\infty}^{\infty}\frac{\mathrm{d}x}{1+x^2}. $$
Hằng số thời gian đã triệt tiêu ngay ở đây. Để tìm diện tích cuối cùng, hãy nhìn mũi tên $1 + \mathrm{i}x$. Ngọn của nó chạy lên theo đường thẳng cách số không một khoảng 1. Khi $x$ tăng thêm $\mathrm{d}x$, mũi tên quay một góc $\mathrm{d}x/(1+x^2)$: chỉ một phần của bước chỉ sang ngang, còn mũi tên thì dài hơn 1, và mỗi điều ấy cho một thừa số $1/\sqrt{1+x^2}$. Vậy diện tích là toàn bộ góc mà mũi tên quay được, từ chỉ thẳng xuống đến chỉ thẳng lên. Đó là nửa vòng, $\pi$. Vì thế
$$ \int S_\mathrm{real}\,\mathrm{d}\nu = \frac{s_0\tau}{2\pi\tau}\cdot\pi = \frac{s_0}{2}. $$ {#eq:wav-area}
:::

Diện tích không biết đến $\tau$. Trong @fig:wav-area-is-start, ba nốt bắt đầu ở cùng độ cao và tắt với tốc độ khác nhau. Vạch của chúng thấp và rộng hoặc cao và hẹp, còn các diện tích thì bằng nhau. Diện tích thuộc về *lúc đầu* của tiếng ngân, khi mọi mũi tên còn đi cùng nhau. Lúc ấy mỗi hạt nhân đẩy một cái như nhau, nên các diện tích đếm số hạt nhân.

::: figure fig:wav-area-is-start {fig=f1-10-area-is-start width=1}
Trái: ba nốt bắt đầu ở cùng độ cao và tắt dần với 0,2, 0,4 và 0,8 s (chỉ vẽ biên độ). Phải: các vạch của chúng. Các độ cao theo tỉ lệ 1 : 2 : 4, và ba diện tích bằng nhau.
:::

## Đọc phổ của ethanol {#sec:wav-read}

@fig:wav-ethanol-spectrum là toàn bộ phổ của tiếng ngân của ta. Dưới nó có hai trục. Trục dưới ghi tần số bằng hertz, đúng như phép tính cho ra. Trục kia ghi độ chuyển dịch bằng ppm, và đó là trục mà các nhà hoá học in ra. Nó chạy ngược: theo quy ước, 0 ở bên phải, và các con số tăng về bên trái. Đơn vị của nó có một lí do hay. Tính bằng ppm, một vạch ở cùng một chỗ trong nam châm mạnh hay yếu bất kì.

::: figure fig:wav-ethanol-spectrum {fig=f1-10-ethanol-spectrum width=1}
Phổ tính ra của ethanol. Thang trên: độ chuyển dịch bằng ppm, tăng về bên trái. Thang dưới: tần số sau khi đã trừ tần số cố định.
:::

Phần lớn hình là trống. @fig:wav-ethanol-groups phóng to hai chỗ có vạch, và bạn đọc được ba điều từ đó.

*Các nhóm đứng ở đâu* cho biết quanh các nguyên tử hydrogen có gì. Hai nguyên tử ở carbon mang oxygen nằm tại 3,645 ppm, và ba nguyên tử ở carbon kia nằm tại 1,175 ppm.

*Các diện tích* đếm số nguyên tử. Chúng theo tỉ lệ 2 : 3.

*Hoa văn* kể về những hạt nhân bên cạnh. Một hạt nhân hydrogen là một nam châm nhỏ có hai vị trí, và nó dịch tần số của các hạt nhân ở carbon kế bên lên một chút hoặc xuống một chút. Ba hạt nhân của một nhóm có thể cùng hướng lên theo một cách, hai lên theo ba cách, một lên theo ba cách, và cùng hướng xuống theo một cách. Vì vậy nhóm bên cạnh bị tách thành bốn vạch với các diện tích 1 : 3 : 3 : 1. Theo chiều ngược lại, hai hạt nhân bên cạnh tạo ra ba vạch, 1 : 2 : 1 [@wikipediahnmr2026]. Chương 11 đếm những cách như thế cho một số bất kì.

::: figure fig:wav-ethanol-groups {fig=f1-10-ethanol-groups width=1}
Hai nhóm, với cùng thang đo trong cả hai hình. Các vạch kề nhau cách nhau 7,1 Hz, hay 0,018 ppm.
:::

Trong hình thiếu gì? Nguyên tử hydrogen thứ sáu, nguyên tử ở oxygen, đã đổi chỗ với hydrogen nặng của nước, như phần mở đầu đã nói. Chúng tôi còn bỏ đi nhiều thứ khác. Một phổ đo được có vạch của nước, vì trong nước nặng vẫn còn một ít hydrogen thường, nó có nhiễu, và các vạch của nó không đều hoàn toàn.

Trong bản ghi đo được của cơ sở dữ liệu, độ cao các vạch của hai nhóm, cộng riêng từng nhóm, có tỉ số 1,45, trong khi các diện tích phải cho 1,50 [@bmse000297]. Đó không phải là mâu thuẫn. Độ cao còn phụ thuộc vào sự tắt dần nữa, và vạch của hai nhóm không nhất thiết tắt nhanh như nhau.

::: check chk:from-hum-to-spectrum
1. Một vạch rộng 1,6 Hz ở nửa độ cao. Nốt của nó tắt dần với $\tau$ nào?
2. Một nốt tắt nhanh gấp đôi trước và bắt đầu ở cùng độ cao. Độ cao, bề rộng và diện tích của vạch thay đổi thế nào?
3. Một người bạn in ra một phổ, và mọi vạch của nó chỉ xuống dưới. Cô định đo lại. Bạn đề nghị gì?
4. Phổ của một hỗn hợp có hai vạch. Một vạch có diện tích 6,0 và đến từ ba nguyên tử hydrogen của hợp chất thứ nhất. Vạch kia có diện tích 1,0 và đến từ một nguyên tử hydrogen duy nhất của hợp chất thứ hai. Trong ống, hai hợp chất có tỉ lệ nào?
5. Cùng cái ống ấy được đo trong một máy đo phổ 800 MHz. Hai nhóm của ethanol cách nhau bao nhiêu ppm, và bao nhiêu Hz?
:::

Mọi diện tích trong mục này đều chính xác, tính từ các công thức. Máy tính không có đường cong. Nó có một cái bảng: 16 384 lần đọc, cách nhau 208 µs, rồi cái bảng hết. Nó mất gì?
