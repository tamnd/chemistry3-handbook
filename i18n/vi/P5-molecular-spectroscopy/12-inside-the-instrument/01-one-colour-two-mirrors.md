---
title: Một màu, hai tấm gương
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/01-one-colour-two-mirrors.md
source_hash: bd6bbd68
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ánh sáng gặp chính mình {#sec:ftr-meets-itself}

Trái tim của cái máy là một tấm cho một nửa ánh sáng đi qua và hắt nửa kia sang bên, gọi là *tấm tách chùm* (@fig:ftr-inside). Mỗi nửa đi đến một tấm gương rồi quay về. Ở tấm tách chùm chúng gặp lại nhau, rồi cùng nhau đi tiếp, qua chất khí và vào đầu dò. Albert Michelson đã dựng một cách bố trí như thế từ rất lâu trước khi có máy tính, và nó mang tên ông [@wikipediamichelson2026].

::: figure fig:ftr-inside {fig=p5-12-half-silver-plate width=1}
Cái máy nhìn từ trên xuống. Ánh sáng của thanh nóng đỏ bị chia ra ở tấm tách chùm. Một nửa đi đến tấm gương đứng yên, nửa kia đến tấm gương di chuyển. Chúng nhập lại, đi qua chất khí và kết thúc ở đầu dò. Hình vẽ phỏng, không đúng tỉ lệ.
:::

Nếu hai đường dài bằng nhau, hai nửa trở về cùng nhịp. Bây giờ có người lùi một tấm gương đi một khoảng $d$. Ánh sáng vừa đi *vừa* về, nên đường của nó dài thêm $2d$. Cái quan trọng là hiệu của hai đường này, và ta gọi hiệu ấy là $\delta$. (F5 viết $x$ cho nó. Trong tập này $x$ đã có việc khác.)

Đầu dò thấy gì? Điều đó tuỳ vào $\delta$ so với một sóng của ánh sáng. Nếu $\delta$ là một sóng trọn, hay hai, hay mười, hai nửa lại cùng nhịp: đỉnh chồng lên đỉnh, và sáng. Nếu $\delta$ là nửa sóng, đỉnh rơi vào đáy, và tối (@fig:ftr-in-step).

::: figure fig:ftr-in-step {fig=p5-12-in-step-out-of-step width=1}
Hai nửa của một ánh sáng với ba hiệu đường đi: không có, một phần tư sóng và nửa sóng. Dưới mỗi cặp là tổng của chúng. Tính ra.
:::

Bạn có thể hỏi ánh sáng đi đâu khi ở đầu dò tối. Nó không mất đi. Nó quay về thanh nóng, nơi nó đã ra đi, vì tấm tách chùm có hai lối ra. Khi lối này tối thì lối kia sáng.

::: remark rem:ftr-photon (Từng photon một)
Bạn cũng có thể hỏi *ai* gặp ai. Trong một cái máy cho ánh sáng yếu, nhiều khi không có quá một [[photon]] đang trên đường. Hoạ tiết vẫn thế. Vậy ở đây một photon không gặp một photon khác. Mỗi photon có hai đường mở ra trước mặt, và điều quan trọng là hiệu của hai đường, như với các electron của Q1.
:::

## Một màu trở thành một sóng chậm {#sec:ftr-slow-wave}

Bây giờ hãy cho gương trượt, chậm và đều, và cho ánh sáng chỉ có một màu. Sáng, tối, sáng, tối. Đầu dò viết ra một sóng (@fig:ftr-mirror-wave).

::: figure fig:ftr-mirror-wave {fig=p5-12-mirror-makes-a-wave width=1 interactive=mirror-makes-a-wave}
Một màu theo ba cách nhìn: tấm gương di chuyển, hai nửa của ánh sáng ở đầu dò, và tín hiệu mà đầu dò viết ra. Trên trang web, bạn dời gương và chọn màu.
:::

::: law law:ftr-one-colour (Một màu cho một sóng) {evidence=xp:ftr-gas-library lean="none: bình phương của tổng hai cosin, lấy trung bình trên một dao động, điều mà thư viện Mathlib có"}
Ánh sáng một màu, với số sóng $\tilde\nu$, cho đầu dò, ở hiệu đường đi $\delta$, độ sáng
$$ I(\delta) = \tfrac12 I_0\,\bigl(1 + \cos 2\pi\tilde\nu\delta\bigr). $$ {#eq:ftr-one-colour}
$I_0$ là độ sáng khi hai đường bằng nhau. Tín hiệu có $\tilde\nu$ sóng trọn cho mỗi xentimét của $\delta$.
:::

::: derivation der:ftr-one-colour (Vì sao có một phần hai, số một và một cosin) {lean="none: bình phương của tổng hai cosin, lấy trung bình trên một dao động"}
Mỗi nửa mang đến một dao động lớn như nhau. Ở đầu dò, một trong hai đến muộn $\tilde\nu\delta$ sóng, tức là muộn một góc $\varphi = 2\pi\tilde\nu\delta$. Hãy xem hai dao động là hai mũi tên có độ dài $a$, như ở @sec:wav-tone-as-arrow. Tổng của hai mũi tên tạo với nhau góc $\varphi$ có độ dài
$$ \sqrt{(a + a\cos\varphi)^2 + (a\sin\varphi)^2} = a\sqrt{2 + 2\cos\varphi}. $$
Đầu dò cảm thấy *bình phương* của dao động, nên nó đọc ra một thứ tỉ lệ với $2a^2(1+\cos\varphi)$. Với $\varphi = 0$, đó là $4a^2$, và ta đã gọi giá trị này là $I_0$. Vậy $2a^2 = \tfrac12I_0$.
:::

Hãy đọc công thức thêm một lần, vì nó là toàn bộ mẹo của cái máy. Bản thân ánh sáng dao động khoảng $10^{14}$ lần trong một giây, và không đầu dò nào theo kịp. Nhưng *tín hiệu* chỉ dao động khi gương di chuyển. Tấm gương đã biến một sóng ánh sáng thành một sóng trên giấy, và dọc đường không có gì về màu bị mất. Màu nằm đó dưới dạng một con số mà bạn đếm được: *số sóng trong mỗi xentimét.* Đó đúng là định nghĩa của số sóng.

::: example ex:ftr-mirror-for-one-line (Đi bao xa cho một lần lên xuống?)
Một ánh sáng có số sóng 2886 cm⁻¹, đúng chỗ của dao động của hydrogen chloride. *Tấm gương* đi bao xa trong khi tín hiệu lên xuống một lần? Và nếu gương dời 1 mm trong một giây, tín hiệu lên bao nhiêu lần trong giây ấy?

**Lời giải.** Một sóng của tín hiệu là một sóng ánh sáng trong $\delta$:
$$ \frac{1}{2886\ \mathrm{cm^{-1}}} = \qty{3.465e-4}{}\ \mathrm{cm} = \qty{3.465}{}\ \text{µm}. $$
Ánh sáng đi đến gương rồi quay về, nên bản thân tấm gương chỉ dời một nửa chừng ấy, 1,73 µm.

Trong một giây gương dời 0,1 cm, và $\delta$ tăng 0,2 cm. Tín hiệu có $2886\times0{,}2 = 577$ sóng.

*Đó là 577 Hz, một nốt mà bạn hát được.* Ánh sáng dao động $8{,}65\times10^{13}$ lần trong một giây. Tấm gương đã làm nó chậm đi 150 tỉ lần.
:::

Vậy cái máy là một thứ ống nghe dành cho ánh sáng. Mỗi màu trở thành một nốt riêng. Dao động uốn của carbon dioxide ở 667 cm⁻¹ trở thành một tiếng ù trầm 133 Hz với tấm gương này, và ở gần 4000 cm⁻¹ là 800 Hz. Nếu bạn nối một cái loa vào sau đầu dò, bạn sẽ nghe thanh nóng như một tiếng rào rào, và nghe một màu bị thiếu như một nốt bị thiếu.

::: check chk:ftr-which-colour-is-faster
@fig:ftr-check-faster cho thấy hai tín hiệu. Gương đi cùng một quãng cho cả hai. Một ánh sáng có 2143 cm⁻¹ và ánh sáng kia có 2886 cm⁻¹.

1. Tín hiệu nào thuộc về ánh sáng nào?
2. Giữa hai vạch nét đứt, mỗi tín hiệu có bao nhiêu sóng trọn? Hãy so tỉ số của chúng với tỉ số của hai số sóng.
3. Có người cho gương đi nhanh gấp đôi. Cái gì thay đổi trong hình này, nơi trục ngang là $\delta$?
:::

::: figure fig:ftr-check-faster {fig=p5-12-check-which-colour-is-faster width=1}
Hai tín hiệu, mỗi tín hiệu của một màu, theo hiệu đường đi. Tính ra.
:::
