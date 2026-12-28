---
title: Kích thước từ một sự nhấp nháy
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/06-size-from-a-flicker.md
source_hash: c09ee946
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn biết kích thước của các hạt 100 nm. Kính hiển vi quang học không cho thấy chúng là những quả cầu. Cái đồng hồ của @sec:stl-clock cần bốn tháng cho thạch anh. Nhưng có một cách chỉ mất một phút. Bạn không nhìn các hạt. Bạn nhìn xem ánh sáng từ chúng *run rẩy* thế nào.

## Những đốm sáng sôi lên {#sec:stl-speckles}

Một chùm laser đi qua một cái cốc có các hạt. Trên màn đặt bên cạnh cốc không có một vệt sáng đều. Ở đó có một mẫu hình gồm những điểm sáng và điểm tối, gọi là các *đốm*. Mỗi điểm của màn nhận ánh sáng từ hàng nghìn hạt. Chỗ nào các sóng đến cùng nhịp thì sáng, chỗ nào chúng triệt tiêu nhau thì tối.

::: figure fig:stl-speckles {fig=p8-10-speckles width=1 interactive=stl-speckles}
Mẫu hình trên màn lúc đầu và một lúc sau, cho hạt nhỏ và cho hạt lớn. Với hạt nhỏ, mẫu hình đã thành một mẫu mới, còn với hạt lớn bạn vẫn tìm lại được các điểm cũ. Mô phỏng. Trên trang web, bạn có thể chọn kích thước và thời gian.
:::

Bây giờ các hạt nhảy múa. Một bước dài bằng một phần của bước sóng là đủ để sóng của một hạt chuyển từ "cùng nhịp" sang "ngược nhịp". Vậy các điểm sáng tối đi và những điểm mới sinh ra. Mẫu hình sôi lên. Hạt nhỏ nhảy múa nhanh, và mẫu hình sôi nhanh. Hạt lớn thì chậm. *Nhịp của ánh sáng cho biết kích thước.*

## Ánh sáng nhớ được bao lâu? {#sec:stl-memory}

Ta cần một con số cho sự sôi ấy. Hãy chọn một điểm trên màn và ghi độ sáng của nó hết lần này đến lần khác. Rồi hỏi: độ sáng bây giờ giống độ sáng sau đó một thời gian $\tau$ đến mức nào? Sau một thời gian ngắn, hai độ sáng gần như bằng nhau. Sau một thời gian dài, chúng không còn liên quan gì đến nhau. Con số cho độ giống này bắt đầu ở 1 và giảm đến 0. Khoảng thời gian để nó phai đi là trí nhớ của ánh sáng.

::: figure fig:stl-memory {fig=p8-10-memory-of-light width=1}
Độ giống của ánh sáng với chính nó sau thời gian $\tau$, cho các hạt 10, 100 và 1000 nm trong nước. Đường nào cũng có cùng một hình dạng, và trên trục thời gian mỗi bước là mười lần. Tính cho ánh sáng laser đỏ ở góc 90°.
:::

::: theorem thm:stl-dls (Sự nhấp nháy và kích thước) {lean="none: từ bước đi ngẫu nhiên và pha của một sóng; bước cuối dựa vào một hệ thức lấy từ một nguồn"}
Ánh sáng có bước sóng $\lambda$ chiếu vào những hạt nhỏ như nhau trong một chất lỏng có chiết suất $n$. Người ta nhìn dưới góc $\theta$ so với chùm sáng (ở đây là một góc, không phải phần chỗ ngồi có khách). Khi ấy độ giống của ánh sáng sau thời gian $\tau$ là
$$ g(\tau) = \mathrm{e}^{-2Dq^2\tau} , \qquad q = \frac{4\pi n}{\lambda}\,\sin\frac{\theta}{2} . $$ {#eq:stl-flicker}
Ở đây $D$ là hệ số khuếch tán của các hạt (@eq:stl-stokes-einstein).
:::

::: derivation der:stl-dls (Vì sao trí nhớ phai đi như thế)
1. Một hạt dời đi một quãng $x$ theo hướng có tác dụng. Khi ấy đường đi của ánh sáng qua hạt này thay đổi, và sóng của nó bị xoay một góc $qx$. Độ dài $1/q$ là quãng đường làm nó xoay một radian.
2. Hạt đi một bước đi ngẫu nhiên. Trung bình trên nhiều hạt của cosin góc xoay là $\langle\cos qx\rangle = \mathrm{e}^{-q^2\langle x^2\rangle/2}$, vì các quãng $x$ phân bố theo đường cong hình chuông.
3. Đặt vào $\langle x^2\rangle = 2D\tau$. Độ giống của các *sóng* là $\mathrm{e}^{-Dq^2\tau}$.
4. Mắt và máy đo thấy độ sáng, và độ sáng đi theo bình phương của sóng. Với ánh sáng từ nhiều hạt, độ giống của độ sáng là bình phương độ giống của các sóng [@wishard2019]. Bình phương ấy đem số 2 vào @eq:stl-flicker.
:::

Phương pháp này gọi là **tán xạ ánh sáng động**, viết tắt là DLS (dynamic light scattering). Thời gian
$$ \tau_\mathrm{c} = \frac{1}{Dq^2} $$ {#eq:stl-time}
là thời gian để một hạt nhảy múa đi xa khoảng $1/q$. Độ sáng thì quên trong một nửa thời gian ấy.

::: example ex:stl-flicker (Một kích thước từ nửa mili giây)
Ánh sáng laser đỏ 633 nm chiếu vào các hạt trong nước ở 25 °C, với $n = 1{,}332$. Máy đo đặt ở 90°. *(a)* $1/q$ dài bao nhiêu? *(b)* Độ giống của độ sáng giảm còn $1/\mathrm{e}$ sau 0,29 ms. Các hạt to bao nhiêu?

*(a)* $q = \frac{4\pi \times 1{,}332}{633\times10^{-9}} \times 0{,}707 = 1{,}87\times10^{7}$ 1/m, nên $1/q = 53$ nm.

*(b)* Theo @eq:stl-flicker, $2Dq^2\tau = 1$. Vậy
$$ D = \frac{1}{2 \times (\qty{1.87}{}\times10^{7})^2 \times \qty{2.9}{}\times10^{-4}} = \qty{4.9}{}\times10^{-12}\ \mathrm{m^2/s} . $$
Lật ngược @eq:stl-stokes-einstein:
$$ d = \frac{k_\mathrm{B}T}{3\pi\eta D} = \frac{\qty{4.12}{}\times10^{-21}}{3\pi \times \qty{8.90}{}\times10^{-4} \times \qty{4.9}{}\times10^{-12}} = \qty{1.0}{}\times10^{-7}\ \mathrm{m} . $$
Các hạt rộng 100 nm.

*Nhìn lại.* Khi ấy $\tau_\mathrm{c} = 0{,}58$ ms. Trong thời gian này một hạt 100 nm dời đi khoảng 75 nm về một phía. Ánh sáng 633 nm thấy được bước ấy, dù ánh sáng trong một kính hiển vi thì không. Với hạt 10 nm nó sẽ là 0,058 ms, và với 1 µm nó sẽ là 5,8 ms.
:::

::: figure fig:stl-from-time {fig=p8-10-from-time-to-size width=1}
Ba bước từ một điểm sáng run rẩy đến một đường kính. Đằng sau mỗi bước có một điều kiện.
:::

## Những gì sự nhấp nháy không thấy {#sec:stl-flicker-does-not-see}

Hãy nhìn ba bước trong @fig:stl-from-time và hỏi xem cái gì được đưa vào.

*Độ nhớt và nhiệt độ.* Sai một độ thì kích thước sai khoảng 2 phần trăm, vì độ nhớt của nước thay đổi rất nhanh [@wishard2019].

*Từng hạt một mình.* Định luật về điệu nhảy đúng cho một quả cầu ở xa các quả cầu khác. Trong một đám đông, các hạt cản đường nhau.

*Một quả cầu.* Sự nhấp nháy đo xem một mảnh *nhảy múa* thế nào. Nếu một cái que nhảy múa như một quả cầu 80 nm thì máy ghi 80 nm. Và một hạt có lớp áo bằng phân tử hay nước thì to bằng cả lớp áo của nó. Kích thước này có tên riêng, *đường kính thuỷ động*.

*Tất cả như nhau.* Nếu các hạt có nhiều kích thước, các đường cong cộng lại, mỗi đường với trọng số là lượng ánh sáng của nó. Mà ánh sáng thì đi theo luỹ thừa bậc sáu. Điều gì sinh ra từ đó là chuyện của mục sau.

::: check chk:stl-flicker (Tự kiểm tra)
1. Mẫu hình của một cốc sôi chậm hơn mười lần so với của một cốc khác. Bạn nói gì về các hạt?
2. Người ta cho cùng những hạt ấy vào một dung dịch đường có độ nhớt gấp đôi. Máy đo không biết điều đó. Nó cho kích thước nào?
3. Một máy đo nhìn ở 173° thay cho 90°. Độ giống phai nhanh hơn hay chậm hơn?
4. Vì sao không cần biết khối lượng riêng của các hạt?
:::
