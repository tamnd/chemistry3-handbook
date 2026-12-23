---
title: Một con số biết quay
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/02-a-number-that-turns.md
source_hash: f0726c1f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nốt có biên độ 1 mV đang chỉ 0,5 mV. Nó đi lên hay đi xuống? @fig:wav-turning-arrow trả lời bằng một mẹo. Hãy nghĩ đến một mũi tên có độ dài 1, quay đều quanh một đầu của nó, ngược chiều kim đồng hồ. Ánh sáng từ trên cao chiếu bóng của nó xuống trục ngang. Đầu của cái bóng chạy qua chạy lại, và vị trí của nó là $\cos\theta$, với $\theta$ là góc của mũi tên. Đó chính là nốt của ta.

::: figure fig:wav-turning-arrow {fig=f1-10-turning-arrow width=1 interactive=arrow-and-shadows}
Một mũi tên đang quay, và hai cái bóng của nó theo góc. Bóng trên trục ngang là cosin, bóng trên trục đứng là sin. Ở 60° và ở 300°, cái bóng thứ nhất như nhau, và cái bóng thứ hai phân biệt hai trường hợp ấy.
:::

Một cái bóng để lại cho bạn hai mũi tên có thể có. Cái bóng thứ hai, trên trục đứng, sẽ quyết định. Vì vậy, muốn nói đủ về một nốt tại một thời điểm thì cần hai con số: hai cái bóng, hoặc chính mũi tên.

Các hạt nhân trong nam châm quay theo kiểu này, và máy ghi lại cả hai cái bóng. Làm sao một cuộn dây cho được hai con số? Máy so điện áp với hai nốt đều đặn của chính nó, lệch nhau một phần tư dao động, và mỗi lần so cho một cái bóng [@wikipediaiq2026]. Mỗi lần đọc tiếng ngân là một cặp số, và @sec:a-tone mới cho bạn thấy con số thứ nhất. Từ Chương 8 bạn đã biết mũi tên là những cặp số. Nhưng mũi tên quay có một cách tính riêng, ngắn hơn nhiều so với sin và cosin. Nó bắt đầu bằng một câu hỏi lạ.

## Một nửa của nửa vòng {#sec:wav-quarter-turn}

Nhân một mũi tên với $-1$ thì nó ra sao? Mũi tên từ 0 đến 3 trở thành mũi tên từ 0 đến $-3$. Nó đã quay nửa vòng. Nhân với $-1$ lần nữa thì nó quay nốt nửa vòng kia và trở về.

Có thứ gì mà nhân với nó hai lần thì được một nửa vòng không? Mỗi lần nó phải quay một phần tư vòng. Đó sẽ là một số có bình phương bằng $-1$. Trên trục số bạn sẽ không tìm thấy nó, vì mỗi số ở đó có bình phương bằng không hoặc lớn hơn. Một phần tư vòng rời khỏi trục số, như bạn thấy trong @fig:wav-quarter-turn. Nó chỉ lên trên.

Vậy hãy đặt tên cho một phần tư vòng là $\mathrm{i}$, và cho các con số cả một mặt phẳng để ở.

::: definition def:wav-complex (Các số trong một mặt phẳng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **số phức** là $z = x + \mathrm{i}\,y$ với hai số thường $x$ và $y$. Nó được vẽ thành mũi tên từ 0 đến điểm $(x; y)$. Số $\mathrm{i}$ là mũi tên $(0; 1)$, và
$$ \mathrm{i}\cdot\mathrm{i} = -1. $$ {#eq:wav-i}
:::

::: figure fig:wav-quarter-turn {fig=f1-10-quarter-turn width=0.8}
Bắt đầu ở 1 và quay từng phần tư vòng ngược chiều kim đồng hồ. Hai lần thì đến $-1$, nên $\mathrm{i}$ nhân $\mathrm{i}$ là $-1$. Bốn lần thì trở về 1.
:::

Hai cái bóng của mũi tên cũng có tên. Số $x$ là *phần thực* và $y$ là *phần ảo*. Cả hai đều là số thường. Độ dài của mũi tên là $|z| = \sqrt{x^2 + y^2}$, như ở Chương 8, và góc $\theta$ của nó được tính từ trục ngang, ngược chiều kim đồng hồ. @fig:wav-complex-plane vẽ $3 + 2\,\mathrm{i}$, với độ dài $\sqrt{13} = 3{,}61$ và góc 33,7°.

::: figure fig:wav-complex-plane {fig=f1-10-complex-plane width=0.75}
Số $3 + 2\,\mathrm{i}$ vẽ thành mũi tên. Bạn có thể nói ngọn của nó ở đâu, hoặc nó dài bao nhiêu và chỉ về đâu. Cả hai cách cho cùng một mũi tên.
:::

Cộng hai số phức thì làm như cộng hai mũi tên: các phần thứ nhất với nhau, các phần thứ hai với nhau. Nhân chúng thì làm như nhân hai dấu ngoặc bất kì, và chỗ nào có $\mathrm{i}\cdot\mathrm{i}$ thì viết $-1$.

::: remark rem:wav-new (Nếu bạn mới gặp điều này)
Hãy vẽ mũi tên $3 + 2\,\mathrm{i}$ trên giấy kẻ ô: ba ô sang phải và hai ô lên trên. Bây giờ nhân nó với $\mathrm{i}$:
$$ \mathrm{i}\,(3 + 2\,\mathrm{i}) = 3\,\mathrm{i} + 2\,\mathrm{i}\cdot\mathrm{i} = -2 + 3\,\mathrm{i}. $$
Vẽ cả mũi tên này: hai ô sang *trái* và ba ô lên trên. Quay tờ giấy một phần tư vòng, và mũi tên thứ hai nằm đúng chỗ của mũi tên thứ nhất trước đó. Bạn vừa quay một phần tư vòng bằng một phép nhân. Số $\mathrm{i}$ chỉ có thế, không còn gì khác.
:::

## Các phép quay cộng lại {#sec:wav-turns-add}

Nếu $\mathrm{i}$ quay 90° thì các số phức khác làm gì? Hãy lấy $z_1 = 2 + \mathrm{i}$. Khi ấy $z_1$ nhân với một số khác $z_2$ là $2z_2 + \mathrm{i}z_2$: hai lần mũi tên $z_2$, cộng với mũi tên $z_2$ sau khi quay một phần tư vòng. Trong @fig:wav-multiply-turns, hai phần ấy làm thành một góc vuông.

::: figure fig:wav-multiply-turns {fig=f1-10-multiply-turns width=1}
(a) Mũi tên $z_1 = 2 + \mathrm{i}$. (b) Tích $z_1 z_2$ với $z_2 = 1 + \mathrm{i}$. Nó được dựng từ $2z_2$ và $\mathrm{i}z_2$, và tam giác ấy có cùng hình dạng với tam giác trong (a). Vì vậy các góc cộng lại, còn các độ dài nhân với nhau.
:::

::: derivation der:wav-product (Một tích làm gì) {lean="none: một tính chất của số phức mà thư viện Mathlib có sẵn"}
Cho $z_1 = x_1 + \mathrm{i}\,y_1$. Tích là
$$ z_1 z_2 = x_1\,z_2 + y_1\,(\mathrm{i}z_2). $$
Phần thứ nhất nằm dọc theo $z_2$ và dài gấp $x_1$ lần $z_2$. Phần thứ hai vuông góc với $z_2$, ở phía bên trái, và dài gấp $y_1$ lần $z_2$. Mũi tên $z_1$ cũng được dựng như thế, với $x_1$ dọc theo trục ngang và $y_1$ vuông góc với trục ấy.

Vậy hai tam giác vuông có cùng hình dạng. Tam giác của tích lớn hơn $|z_2|$ lần, và được quay đi một góc bằng góc của $z_2$. Cạnh huyền của nó là $z_1 z_2$. Mũi tên này có độ dài $|z_1|\,|z_2|$, và góc của nó là góc của $z_1$ cộng với góc của $z_2$.
:::

Độ dài thì nhân, góc thì cộng. Hãy thử với các con số của hình: $(2 + \mathrm{i})(1 + \mathrm{i}) = 2 + 2\,\mathrm{i} + \mathrm{i} - 1 = 1 + 3\,\mathrm{i}$. Các góc của hai thừa số là 26,6° và 45,0°, và góc của $1 + 3\,\mathrm{i}$ là 71,6°. Các độ dài là $\sqrt5$ và $\sqrt2$, và độ dài của tích là $\sqrt{10}$.

Một mũi tên có độ dài 1 và góc $\theta$ có hai cái bóng $\cos\theta$ và $\sin\theta$. Vậy nó là số $\cos\theta + \mathrm{i}\sin\theta$, và nhân với nó tức là quay đi một góc $\theta$ mà không đổi độ dài.

Điều này trả một món nợ của @sec:wav-beats. Trước hết quay $\theta_1$, rồi quay $\theta_2$. Một mặt, đó là một phép quay $\theta_1 + \theta_2$; mặt khác, đó là một tích:
$$ \cos(\theta_1+\theta_2) + \mathrm{i}\sin(\theta_1+\theta_2) = (\cos\theta_1 + \mathrm{i}\sin\theta_1)(\cos\theta_2 + \mathrm{i}\sin\theta_2). $$ {#eq:wav-sum-rule}
Hãy nhân vế phải ra. Phần thực của nó là $\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2$, đúng quy tắc mà ta đã dùng cho phách. Phần ảo tặng thêm quy tắc cho sin. Không ai phải học thuộc lòng hai quy tắc này.

## Độ dốc của một phép quay {#sec:wav-euler}

Hai phép quay nối tiếp nhau là một tích, và các góc của chúng cộng lại. Bạn đã gặp điều này ở đâu? Ở các luỹ thừa: $\mathrm{e}^2\,\mathrm{e}^3 = \mathrm{e}^{2+3}$. Có phải phép quay là luỹ thừa của một thứ gì đó không? Độ dốc sẽ cho ta biết. Hàm $\mathrm{e}^{k\theta}$ là hàm bắt đầu ở 1 và có độ dốc bằng $k$ lần chính nó, như @sec:the-rules đã cho thấy. Độ dốc của một mũi tên đang quay là gì? @fig:wav-slope-is-turned vẽ một bước nhỏ.

::: figure fig:wav-slope-is-turned {fig=f1-10-slope-is-turned width=0.75}
Một mũi tên có độ dài 1 quay một góc nhỏ $\Delta\theta$. Ngọn của nó đi theo hướng vuông góc với nó, một đoạn dài đúng bằng góc tính bằng radian.
:::

::: derivation der:wav-euler (Phép quay là một luỹ thừa của e) {lean="none: một tính chất của số phức mà thư viện Mathlib có sẵn"}
Gọi mũi tên là $z(\theta) = \cos\theta + \mathrm{i}\sin\theta$. Ngọn của nó chạy trên một đường tròn bán kính 1. Khi góc tăng thêm $\Delta\theta$, ngọn chạy theo một cung, và tính bằng radian thì cung dài đúng bằng góc. Với một bước nhỏ, cung coi như thẳng, và nó vuông góc với mũi tên, ở phía bên trái (@fig:wav-slope-is-turned).

Vậy phần thay đổi $\Delta z$ là chính mũi tên $z$, quay đi một phần tư vòng và nhân độ dài với $\Delta\theta$: $\Delta z \approx \mathrm{i}z\,\Delta\theta$. Chia cho $\Delta\theta$ và cho bước nhỏ dần:
$$ \frac{\mathrm{d}z}{\mathrm{d}\theta} = \mathrm{i}\,z, \qquad z(0) = 1. $$
Đây là quy tắc của hàm $\mathrm{e}^{k\theta}$, với $k = \mathrm{i}$. Vì thế ta viết
$$ \mathrm{e}^{\mathrm{i}\theta} = \cos\theta + \mathrm{i}\sin\theta. $$ {#eq:wav-euler}
:::

Hãy đọc là "e mũ i theta", và hình dung một mũi tên có độ dài 1 ở góc $\theta$. Một luỹ thừa thực, $\mathrm{e}^{k\theta}$, lớn lên vì phần thay đổi của nó chỉ dọc theo chính nó. Ở đây phần thay đổi chỉ sang ngang, nên mũi tên quay và không bao giờ dài thêm.

Bạn có thể hỏi liệu ta có được phép viết $\mathrm{i}$ trong một số mũ không. Tập math3:N1, Chương 15, có con đường không cần hình vẽ: một tổng các luỹ thừa dùng được cho cả số thường lẫn số phức, và cho cùng một mũi tên.

Nhân tiện, bạn có luôn độ dốc của hai sóng. Mũi tên $\mathrm{i}z$ là $-\sin\theta + \mathrm{i}\cos\theta$. Vậy độ dốc của $\cos\theta$ là $-\sin\theta$, và độ dốc của $\sin\theta$ là $\cos\theta$. Lấy độ dốc hai lần thì $\cos\theta$ trở lại với một dấu trừ. Với $\theta = \omega_0 t$, mỗi lần lấy độ dốc thêm một thừa số $\omega_0$, nên độ dốc của độ dốc của $\cos\omega_0 t$ là $-\omega_0^2\cos\omega_0 t$. Đó là quy tắc của con lắc trong @sec:eig-sum, dù dao động lớn hay nhỏ.

::: example ex:wav-arrow (Ba mũi tên)
Với $\theta = \pi/3$, tức là 60°:
$$ \mathrm{e}^{\mathrm{i}\pi/3} = \cos 60^\circ + \mathrm{i}\sin 60^\circ = \qty{0.500}{} + \qty{0.866}{}\,\mathrm{i}. $$
Với $\theta = \pi/2$ mũi tên chỉ lên trên, và $\mathrm{e}^{\mathrm{i}\pi/2} = \mathrm{i}$. Với $\theta = \pi$ nó chỉ sang trái: $\mathrm{e}^{\mathrm{i}\pi} = -1$. Nhân mũi tên thứ nhất với chính nó hai lần, và bạn đến $3 \times 60^\circ = 180^\circ$, lại là $-1$. Bạn có thể kiểm tra bằng 0,500 và 0,866.
:::

## Cả một nốt trong một con số {#sec:wav-tone-as-arrow}

Bây giờ hãy cho góc tăng theo thời gian, $\theta = 2\pi\nu t + \varphi$, và cho mũi tên độ dài $s_0$. Khi ấy cái bóng thứ nhất của nó là nốt của @eq:wav-tone, và mũi tên là

$$ s(t) = s_0\,\mathrm{e}^{\mathrm{i}(2\pi\nu t + \varphi)} = \left(s_0\,\mathrm{e}^{\mathrm{i}\varphi}\right)\mathrm{e}^{\mathrm{i}2\pi\nu t}. $$ {#eq:wav-turning-tone}

Dấu ngoặc ở vế phải không phụ thuộc vào thời gian. Nó là một số phức giữ cả biên độ, tức là độ dài của nó, lẫn pha, tức là góc của nó. Nó là mũi tên vào lúc đồng hồ bắt đầu chạy. Thừa số đứng sau nó lo việc quay.

Nhờ vậy, cộng các sóng cùng tần số trở nên dễ. Mọi mũi tên của chúng quay cùng một nhịp, nên cả hình quay như một khối và giữ nguyên hình dạng. Cộng các mũi tên lúc đầu, và bạn có tổng cho mọi thời điểm.

::: example ex:wav-add (Hai sóng lệch pha nhau)
Hai sóng có cùng tần số và có biên độ 3 và 2. Sóng thứ hai đi trước 60°. Tổng của chúng là gì?

Các mũi tên lúc đầu là $3$ và $2\,\mathrm{e}^{\mathrm{i}\pi/3} = 1{,}000 + 1{,}732\,\mathrm{i}$. Tổng của chúng là $4{,}000 + 1{,}732\,\mathrm{i}$. Nó có độ dài
$$ \sqrt{\qty{4.000}{}^2 + \qty{1.732}{}^2} = \qty{4.36}{}, $$
và góc của nó có tang là $1{,}732/4{,}000 = 0{,}433$, nên góc là 23,4°. Tổng là một sóng có biên độ 4,36, và nó đi trước sóng thứ nhất 23,4°. @fig:wav-add-as-arrows vẽ các mũi tên và các sóng.
:::

::: figure fig:wav-add-as-arrows {fig=f1-10-add-as-arrows width=1}
Hai sóng và tổng của chúng. (a) Ba mũi tên lúc đầu. (b) Ba sóng. Tổng cao bằng độ dài của mũi tên dài trong (a), và đỉnh của nó nằm giữa hai đỉnh kia.
:::

Hãy nhìn lại @fig:wav-add-and-cancel. Khi cùng nhịp, hai mũi tên 3 và 2 chỉ về một phía, và tổng là 5. Khi ngược nhau, chúng chỉ về hai phía đối nhau, và tổng là 1. Với mọi góc khác, tổng nằm ở giữa, và bây giờ bạn tính được nó. Một tia X đi ra khỏi tinh thể là một tổng kiểu này, với một mũi tên từ mỗi nguyên tử.

## Nó quay chiều nào? {#sec:wav-which-way}

Một mũi tên cũng có thể quay *cùng chiều* kim đồng hồ. Khi ấy góc của nó giảm dần, và ta cho nó một tần số âm. Trên trục ngang không ai thấy sự khác nhau, vì $\cos(-\theta) = \cos\theta$. Tai cũng không nghe được một dấu trừ. Ở cái bóng thứ hai thì dấu có mặt: $\sin(-\theta) = -\sin\theta$. @fig:wav-which-way vẽ cả hai trường hợp.

::: figure fig:wav-which-way {fig=f1-10-which-way width=1}
Hai nốt, $+422$ Hz và $-422$ Hz. Cái bóng thứ nhất (nét liền) như nhau ở cả hai. Cái bóng thứ hai (nét đứt) lật ngược lại.
:::

Với máy đo phổ của ta, điều này quan trọng. Cuộn dây cho một nốt ở gần 400 MHz, và máy trừ đi một tần số cố định $\nu_\mathrm{r}$. Nói bằng mũi tên thì đó là một phép nhân, với một mũi tên quay theo chiều ngược lại:

$$ \mathrm{e}^{\mathrm{i}2\pi\nu t}\;\mathrm{e}^{-\mathrm{i}2\pi\nu_\mathrm{r} t} = \mathrm{e}^{\mathrm{i}2\pi(\nu-\nu_\mathrm{r})t}. $$ {#eq:wav-carrier}

Hãy tưởng tượng một đứa trẻ trên vòng ngựa gỗ đang quay, và một người bạn chạy bên cạnh với cùng tốc độ. Người bạn thấy đứa trẻ đứng yên. Nếu người bạn chạy nhanh hơn một chút, đứa trẻ có vẻ từ từ lùi lại. Máy chạy theo với tần số $\nu_\mathrm{r}$ và nhìn thấy phần còn lại.

::: example ex:wav-ethanol-offsets (Hai nốt của ethanol)
Cơ sở dữ liệu ghi vị trí của hai nhóm là 3,645 ppm và 1,175 ppm [@bmse000297]. Đơn vị ppm là một phần triệu của tần số của máy đo phổ, ở đây là 400,13 MHz, nên 1 ppm là 400,13 Hz. Với bản ghi này, tần số cố định nằm ở 4,700 ppm. Còn lại bao nhiêu?
$$ (\qty{3.645}{} - \qty{4.700}{}) \times \qty{400.13}{Hz} = \qty{-422}{Hz}, \qquad (\qty{1.175}{} - \qty{4.700}{}) \times \qty{400.13}{Hz} = \qty{-1410}{Hz}. $$
Cả hai mũi tên quay cùng chiều kim đồng hồ. Các hạt nhân chậm hơn cái máy đang chạy theo chúng.
:::

Nếu chỉ có một cái bóng, không ai phân biệt được một nhóm ở 3,645 ppm với một nhóm ở 5,755 ppm, nằm ở phía bên kia của tần số cố định. Có cả hai cái bóng thì không còn gì phải ngờ. Vậy phần ảo của một tín hiệu cũng là một điện áp như phần thực, và nó mang một nửa những gì bạn biết.

::: check chk:a-number-that-turns
1. Nhân $1 - 2\,\mathrm{i}$ với $\mathrm{i}$, và vẽ cả hai mũi tên. Rồi nhân với $\mathrm{i}$ một lần nữa. Bạn đang ở đâu?
2. Tích của $2\,\mathrm{e}^{\mathrm{i}\pi/4}$ và $3\,\mathrm{e}^{\mathrm{i}\pi/2}$ có độ dài nào và góc nào? Bạn không cần cosin cho câu này.
3. Hai sóng có cùng tần số và cùng biên độ $s_0$. Sóng thứ hai đi trước 120°. Biên độ của tổng là bao nhiêu? Trước hết hãy thử với ba mũi tên trên giấy.
4. Một cái máy chỉ ghi cái bóng thứ nhất của một nốt và tìm thấy 300 Hz. Mũi tên có thể có hai tần số nào?
:::

Bây giờ mỗi nốt là một mũi tên, và tổng của nhiều nốt là tổng của những mũi tên quay với nhịp khác nhau. Từ bên ngoài, bạn chỉ thấy ngọn của mũi tên cuối cùng nhảy múa. Nhìn điệu múa ấy, bạn có tìm ra được trong đó có những mũi tên nào không?
