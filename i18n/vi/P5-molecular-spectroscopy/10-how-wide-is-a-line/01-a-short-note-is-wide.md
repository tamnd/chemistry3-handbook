---
title: Một nốt ngắn thì rộng
source: content/P5-molecular-spectroscopy/10-how-wide-is-a-line/01-a-short-note-is-wide.md
source_hash: c0ac2ea4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đếm sóng {#sec:wid-counting-waves}

Người ta đo nốt của một âm bằng cách nào? Rốt cuộc là đếm. Bạn đếm số lượt rung trong một giây, và con số ấy là tần số. Nếu âm kéo dài mười giây, bạn đếm mười giây rồi chia cho mười.

Bây giờ một âm chỉ kéo dài một phần mười giây. Bạn đếm được 100 lượt. Hay là 100 lượt rưỡi? Âm đã dứt, và không ai nói được lượt tiếp theo sẽ kết thúc ở đâu. Vậy nốt ấy là 1000 Hz, hay 1005, hay 995. Tất cả đều khớp với âm ngắn này. Nó không có nốt chính xác, và đó không phải lỗi của bạn. Nó không đủ dài.

Hãy biến điều này thành một quy tắc. Nếu trong thời gian $t$ bạn có thể đếm lệch khoảng nửa lượt, thì tần số không chắc chắn vào khoảng $1/(2t)$ về mỗi phía. *Dài gấp mười thì sắc nét gấp mười.*

::: figure fig:wid-cut {fig=p5-10-cut-the-wave width=1 interactive=cut-the-wave}
Một sóng tắt dần, và các nốt trong nó. Sóng có 10 lượt trong mỗi đơn vị thời gian của chúng ta. Hãy đọc thời gian sống của độ rung bên cạnh sóng, và bề rộng bên cạnh ngọn đồi. Tính ra.
:::

Bạn đã gặp dạng chính xác của quy tắc trong F1, Chương 10. Một độ rung giảm theo $\mathrm{e}^{-t/\tau}$ có một đỉnh với bề rộng $1/(\pi\tau)$ (@eq:wav-width). Trong @fig:wid-cut, bạn có thể đổi thời gian sống và xem đỉnh. Nó không bao giờ dời chỗ. Nó chỉ rộng ra và thấp xuống.

Trước khi dùng điều này cho các phân tử, có một từ cần một nghĩa chung cho mọi người.

::: definition def:wid-line-width (Bề rộng vạch)
**Bề rộng vạch** $\Gamma$ là toàn bộ bề rộng của một vạch ở nửa độ cao của nó, từ bên trái sang bên phải. Độ cao là độ cao của [[absorbance|độ hấp thụ]], tính từ mặt đất dưới chân vạch.
:::

Có những sách đo từ giữa ra một bên rồi gọi đó là bề rộng, hay nửa bề rộng. Khi ấy mọi con số nhỏ đi một thừa số hai. Vì vậy, khi lấy một bề rộng từ một bảng, trước hết hãy xem đó là loại nào. Trong sách này, đó luôn luôn là toàn bộ bề rộng.

## Một phân tử cũng ngân {#sec:wid-molecule-rings}

Một phân tử thì liên quan gì đến một cái cốc đang ngân? Trong Chương 2, ánh sáng lắc một trạng thái trộn của hai trạng thái, và điện tích của phân tử đung đưa qua lại. Trong lúc đung đưa, nó lấy ánh sáng hoặc cho ánh sáng, và sóng của ánh sáng này kéo dài đúng bằng sự đung đưa.

Trong khoảng không, xa mọi phân tử khác, một phân tử ở trạng thái trên sẽ tự rơi xuống sau một thời gian (@fig:wid-life-scale). Không ai biết là khi nào. Chỉ đám đông mới có quy tắc: sau thời gian $\tau$, một phần 1/e, tức là 37 phần trăm, vẫn còn ở trên. Con số $\tau$ này là *thời gian sống* của trạng thái. Nó đếm phân tử, và như thế nó đếm năng lượng.

Sự đung đưa có một thời gian sống khác. Năng lượng của một sự đung đưa đi theo *bình phương* của độ lớn của nó. Với cái cốc, với một lò xo và với một sóng đều như vậy. Nếu năng lượng đã giảm còn một phần tư thì độ đung đưa vẫn còn một nửa. Vậy sự đung đưa tắt chậm hơn năng lượng.

::: law law:wid-swing-lives-twice (Sự đung đưa sống lâu gấp đôi) {evidence=lab:wid-ring-and-touch lean="none: bình phương của một hàm mũ, một dòng đại số"}
Khi không có gì ngoài sự mất năng lượng làm phiền nó, độ đung đưa giảm còn 1/e trong thời gian
$$ \tau_\mathrm{s} = 2\tau, $$ {#eq:wid-twice}
trong đó $\tau$ là thời gian sống của năng lượng.
:::

Lí do chỉ cần một dòng. Độ đung đưa đi theo $\mathrm{e}^{-t/\tau_\mathrm{s}}$, bình phương của nó đi theo $\mathrm{e}^{-2t/\tau_\mathrm{s}}$, và bình phương này phải là $\mathrm{e}^{-t/\tau}$.

F1 gọi thời gian sống của sự đung đưa là $\tau$, vì ở đó chỉ có mình nó. Ở đây chúng ta có cả hai, nên mỗi công thức phải nói rõ nó dùng cái nào. Thừa số hai này là chỗ sẩy tay hay gặp nhất của cả đề tài. Nó đáng được khoanh tròn trong vở của bạn.

::: law law:wid-life-and-width (Thời gian sống và bề rộng) {evidence=lab:wid-ring-and-touch lean="none: một tích phân suy rộng của một hàm mũ phức; thư viện Mathlib có nó"}
Một trạng thái mà năng lượng của nó sống trong thời gian $\tau$, và không có gì khác làm phiền, cho một vạch có bề rộng
$$ \Gamma = \frac{1}{\pi c\,\tau_\mathrm{s}} = \frac{1}{2\pi c\,\tau} $$ {#eq:wid-life}
tính bằng số sóng trong một xentimét, nếu $c$ tính bằng xentimét trên giây. Tính bằng héc thì đó là $1/(\pi\tau_\mathrm{s}) = 1/(2\pi\tau)$. Việc một vạch rộng ra vì một thời gian sống ngắn gọi là **sự mở rộng vạch do thời gian sống**.
:::

::: figure fig:wid-life-scale {fig=p5-10-life-and-width-on-one-scale width=1}
Thời gian sống của năng lượng và bề rộng đi với nó, từ 10 fs đến 10 ms. Cả hai thang đều là thang lôgarit, nên định luật là một đường thẳng. Ba trường hợp của chương này được đánh dấu. Tính từ định luật.
:::

::: example ex:wid-one-picosecond (Ba thời gian sống)
Một phân tử vỡ ra khoảng 1 ps sau khi ánh sáng nâng nó lên. Một phân tử bị kích thích trong một dung dịch phát sáng và sống 1 ns. Một phân tử hydrogen chloride dao động trong khoảng không giữ năng lượng của mình khoảng 26 ms, như bạn có thể tính từ các con số của Chương 2. Các vạch rộng bao nhiêu?

**Lời giải.** Với $c = 2{,}998\times10^{10}$ cm/s và $\tau = 10^{-12}$ s:
$$ \Gamma = \frac{1}{2\pi\times \qty{2.998e10}{}\ \mathrm{cm/s}\times 10^{-12}\ \mathrm s} = \qty{5.3}{}\ \mathrm{cm^{-1}}. $$
Bạn chỉ cần tính một lần. Thời gian sống gấp một nghìn lần thì bề rộng còn một phần nghìn: 0,0053 cm⁻¹ với 1 ns. Còn 26 ms bằng $2{,}6\times10^{10}$ lần 1 ps, nên bề rộng là $2\times10^{-10}$ cm⁻¹.

*Hãy nhìn con số cuối cùng.* Vạch đứng ở 2886 cm⁻¹. Nó sắc nét như thể bạn biết quãng đường vòng quanh Trái Đất chính xác đến vài micrômét. Không vạch nào trong sách này từng được thấy sắc nét đến thế. Vậy phải có cái gì khác làm chúng rộng ra, và chúng ta còn ba nghi phạm nữa.
:::

Định luật này có một lí do sâu hơn không? Bạn biết lí do ấy từ Q1. Một trạng thái sống mãi mãi có đúng một năng lượng. Một trạng thái biết chết thì không phải là một trạng thái như thế. Nó là một hỗn hợp các năng lượng, và nó sống càng ngắn thì hỗn hợp phải càng rộng. Nếu bạn đặt $E = hc\tilde\nu$ vào định luật, bạn được $\Delta E\cdot\tau = h/(2\pi)$. Nhiều sách gọi đó là sự bất định của năng lượng và thời gian. Với chúng ta, nói như lúc đầu là đủ: *không có đủ sóng để biết màu của nó.*

## Đọc một thời gian sống từ một vạch {#sec:wid-read-a-life}

Định luật dùng được theo cả hai chiều, và theo chiều ngược, nó là một đồng hồ bấm giờ cho những thứ không đồng hồ nào theo kịp. Một vạch có bề rộng 53 cm⁻¹. Nếu thời gian sống là lí do duy nhất, trạng thái ấy sống 0,1 ps, tức khoảng thời gian để một liên kết của hydrogen chloride dao động chín lần.

Mấy chữ *nếu thời gian sống là lí do duy nhất* mang cả sức nặng. Mỗi lí do khác đều làm bề rộng tăng thêm. Vậy một bề rộng luôn luôn cho bạn một thời gian sống *ngắn nhất*: trạng thái ấy sống ít nhất là chừng đó. Từ một vạch rộng, bạn không bao giờ đọc được rằng một trạng thái phải sống ngắn, trước khi bạn đã xét ba lí do kia.

::: check chk:wid-which-lives-longer
Hai vạch của cùng một chất khí được vẽ theo cùng một tỉ lệ (@fig:wid-check-lives). Không có gì ngoài thời gian sống làm chúng rộng ra. Trạng thái nào sống lâu hơn, và lâu hơn bao nhiêu lần?
:::

::: figure fig:wid-check-lives {fig=p5-10-check-which-lives-longer width=0.85}
Hai vạch theo cùng một tỉ lệ, cả hai được vẽ cùng độ cao. Các con số là do chúng tôi tự nghĩ ra.
:::

Nếu bạn đã dựng phổ của một sự phân rã trong F5, Chương 7, thì bạn đã gặp định luật này từ phía bên kia. Ở đó một tệp giữ một tín hiệu tắt dần, và chương trình làm ra một vạch từ tín hiệu ấy. Trong Chương 12, một tấm gương trong một cái máy sẽ làm cùng việc đó, và ở đó người cắt sóng là người tắt máy.
