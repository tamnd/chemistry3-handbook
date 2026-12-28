---
title: Bài tập
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/exercises.md
source_hash: 7918a364
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một ý trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và dữ liệu. Với ba sao, bạn tự tìm đường, và có một gợi ý trong phần lời giải. Hãy viết ra một ước đoán trước khi tính. Con số nào không có nguồn là do chúng tôi tự nghĩ ra. Lúc nào bạn cũng có thể dùng: $\delta$ là hiệu của hai đường đi, *gấp đôi* quãng đường của gương; cây thước đỏ có 15 798 sóng trong một xentimét; 1 cm có 10 000 µm. Các chất khí trong những bài này chỉ là những con số.

## Những bước đầu

::: exercise exr:ftr-one-millimetre {level=1 kind=computation}
Gương dời 1 mm.

- *(a)* Tín hiệu lên xuống bao nhiêu lần với ánh sáng 667 cm⁻¹, 2143 cm⁻¹ và 2886 cm⁻¹?
- *(b)* Gương cần 2 s cho milimét này. Hãy cho biết ba nốt, tính bằng héc.
- *(c)* Màu nào có đúng 500 sóng trên quãng đường này?
:::

::: exercise exr:ftr-three-jobs {level=1 kind=computation}
Ba người muốn dùng cùng một cái máy.

- Ana muốn nhận ra một chất lỏng. Các dải của cô rộng, và 4 cm⁻¹ là đủ tốt.
- Bình muốn đếm các răng của một chất khí, cách nhau 20 cm⁻¹.
- Chi muốn tách hai vạch của một chất khí loãng, cách nhau 0,10 cm⁻¹.

*(a)* Với mỗi người, hãy tính $\delta_\text{max}$ và quãng đường của gương. *(b)* Mỗi tín hiệu có bao nhiêu số đo, nếu mỗi sóng của cây thước cho một số đo? *(c)* Câu hỏi của ai quá khó cho một cái máy có gương dời được nhiều nhất 2 cm?
:::

::: exercise exr:ftr-a-third-of-the-noise {level=1 kind=computation}
Một lượt quét mất 3 s, và nhiễu của nó là 0,006.

- *(a)* Bao nhiêu lượt quét đưa nhiễu xuống 0,002? Việc ấy mất bao lâu?
- *(b)* Còn xuống 0,0006?
- *(c)* Bạn đã định làm 64 lượt quét, và sau 16 lượt thì có người cần đến máy. Phổ của bạn nhiều nhiễu hơn dự định mấy lần?
:::

::: exercise exr:ftr-every-second-wave {level=1 kind=computation}
Một cái máy có thể đọc ở *mỗi* sóng của cây thước đỏ, cứ *hai* sóng đọc một lần, hoặc đọc hai lần trong mỗi sóng.

- *(a)* Trong ba trường hợp, phổ của nó dùng được đến số sóng nào?
- *(b)* Trong ba cách ấy, cách nào đủ cho dao động của một nhóm OH ở gần 3650 cm⁻¹?
- *(c)* Mỗi cách cần bao nhiêu số đo cho $\delta_\text{max}$ = 1 cm?
- *(d)* Sao người ta không cứ chọn cách có nhiều số đo nhất?
:::

## Hai ý

::: exercise exr:ftr-where-it-rests {level=2 kind=computation}
Hai vạch mảnh sáng như nhau đứng ở 2100 và 2125 cm⁻¹.

- *(a)* Ở $\delta$ nào tín hiệu chung của chúng nằm yên lần đầu tiên, và ở đâu nó lại cao trọn vẹn?
- *(b)* Gương quay đầu ở $\delta$ = 0,10 mm. Phổ có cho thấy hai vạch được không?
- *(c)* Bây giờ một vạch sáng gấp ba lần vạch kia. Hãy phác xem cái dải của @fig:ftr-gain rộng bao nhiêu ở chỗ hẹp nhất của nó, so với lúc đầu.
- *(d)* Hãy chỉ ra rằng chính @fig:ftr-gain có hoạ tiết này. (Độ cao của cặp sinh đôi khoảng 3 trên 1.)
:::

::: exercise exr:ftr-one-line-gone {level=2 kind=data views=true}
**Một màu bị thiếu, theo ba cách nhìn.** Một chất khí lấy đúng một vạch ra khỏi ánh sáng của một ngọn đèn. Vạch có bề rộng toàn phần $\Gamma$ và hình dạng do các cuộc gặp làm ra. Sóng của nó trong tín hiệu thô nhỏ dần theo quãng đường, như $\mathrm e^{-\pi\Gamma\delta}$.

- *(a)* Hãy vẽ ba hình cạnh nhau: phổ với vết cắt của nó, tín hiệu thô khi không có chất khí, và *hiệu* của hai tín hiệu thô. Hiệu ấy bắt đầu về phía nào, lên hay xuống?
- *(b)* Với một vạch của chất khí có $\Gamma$ = 0,15 cm⁻¹, ở $\delta$ nào sóng còn cao bằng một nửa lúc đầu?
- *(c)* Cũng câu hỏi ấy cho một dải của chất lỏng có $\Gamma$ = 10 cm⁻¹. Hãy so nó với @fig:ftr-gas-or-not.
- *(d)* Ở 4,15 cm, sóng của câu (b) còn lại bao nhiêu? Phép cộng làm gì với nó, nếu tín hiệu cứ thế dừng lại ở đó?
:::

::: exercise exr:ftr-time-of-a-scan {level=2 kind=computation}
Gương dời 1 mm trong một giây. Bạn muốn có 0,5 cm⁻¹.

- *(a)* Gương đi bao xa, và một lượt quét mất bao lâu?
- *(b)* Máy phải đọc bao nhiêu lần trong một giây?
- *(c)* Bạn muốn 16 lượt quét, và bạn có nửa phút. Gương phải đi nhanh bao nhiêu?
- *(d)* Khi ấy ánh sáng 4000 cm⁻¹ cho nốt nào? Đầu dò yếu đi khi quá 2000 Hz. Phần nào của phổ bị thiệt?
:::

::: exercise exr:ftr-the-ghost {level=2 kind=computation}
Để đỡ tốn chỗ, có người chỉ giữ một trong *ba* số đo của một tín hiệu thô, tức là cứ ba sóng của cây thước đỏ mới giữ một số đo.

- *(a)* Phổ mới dùng được đến số sóng nào?
- *(b)* Mẫu có một dải mạnh ở 2950 cm⁻¹. Nó hiện ra ở đâu? (Một sóng được đọc $\tilde\nu_\text{s}$ lần trong một xentimét trông như nhau ở $\tilde\nu$ và ở $\tilde\nu_\text{s} - \tilde\nu$.)
- *(c)* Một người bạn thấy bóng ma ấy và nói: "Đây là carbon dioxide của căn phòng, gần 2349." Bạn nói gì với bạn ấy?
- *(d)* Cái máy nên có gì ở trước đầu dò, trước khi người ta bỏ bớt số đo?
:::

::: exercise exr:ftr-weaker-lamp {level=2 kind=data}
Buổi sáng có người ghi chùm sáng trống. Đến chiều, đèn chỉ còn 90 phần trăm độ sáng, ở mọi màu như nhau. Một dải có độ hấp thụ đúng là 0,300, và một dải thứ hai là 0,100.

- *(a)* Máy cho thấy gì ở đỉnh của hai dải, và cho thấy gì ở bên cạnh chúng?
- *(b)* Có người chia hai con số ở đỉnh cho nhau và được tỉ số của hai dải. Tỉ số ấy là bao nhiêu, và đáng lẽ phải là bao nhiêu?
- *(c)* Đọc các độ cao thế nào để cái đèn không còn quan trọng?
- *(d)* Một thanh nóng đỏ *nguội* đi thì không mất cùng một phần ở mọi màu. Nó mất nhiều hơn ở các số sóng cao. Khi ấy mặt đất của phổ trông thế nào?
:::

::: exercise exr:ftr-size-of-a-file {level=2 kind=estimation}
Hãy ước lượng trước rồi mới tính. Một số đo chiếm 4 byte trên đĩa.

- *(a)* Tệp chứa hai tín hiệu thô ở đầu chương lớn bao nhiêu?
- *(b)* Một cái máy canh một chất khí suốt cả ngày. Cứ 10 s nó làm một lượt quét, với độ phân giải 0,5 cm⁻¹, và lưu một tín hiệu cho mỗi lượt. Như thế là bao nhiêu?
- *(c)* Một đồng nghiệp đề nghị chỉ lưu các phổ đã làm xong, từ 600 đến 4000 cm⁻¹, với bốn điểm cho mỗi cm⁻¹. Anh ấy đỡ được bao nhiêu chỗ? Hãy nêu một việc mà sau đó không ai làm được nữa.
:::

::: exercise exr:ftr-there-and-back {level=2 kind=computation}
Ánh sáng có hai màu: 1250 cm⁻¹ với độ cao 4 và 2500 cm⁻¹ với độ cao 2. Tín hiệu được đọc ở tám chỗ, mỗi µm một chỗ, bắt đầu ở $\delta$ = 0.

- *(a)* Hãy tính tám con số của tín hiệu, với một chữ số sau dấu phẩy.
- *(b)* Hãy đi ngược lại: từ tám con số của bạn, tìm các độ cao ở 1250, 2500 và 3750 cm⁻¹.
- *(c)* Một đầu dò thật còn có một phần không đổi. Hãy cộng 10 vào cả tám con số. Câu (b) thay đổi gì?
- *(d)* Bây giờ hãy hỏi 6250 cm⁻¹, và so sóng thử của nó với sóng thử của 3750. Bạn nhận thấy gì?
:::

::: exercise exr:ftr-caption-without-care {level=2 kind=context}
Một bản báo cáo viết dưới một phổ: "Carbon monoxide trong một ống kín, 256 lượt quét, nhiễu 0,0002. Gương dời 1,25 mm. Tệp được nối thêm các số 0 cho đến mười điểm mỗi cm⁻¹, nên độ phân giải là 0,1 cm⁻¹. Vạch ở 2169 cm⁻¹ rộng 4 cm⁻¹, điều đó cho thấy thời gian giữa hai cuộc gặp ngắn đến đâu. Chùm sáng trống là của tuần trước."

- *(a)* Độ phân giải đúng là bao nhiêu?
- *(b)* Bề rộng 4 cm⁻¹ thuộc về cái gì? Ở áp suất thường, một vạch như thế rộng khoảng bao nhiêu? (Chương 10)
- *(c)* 256 lượt quét giúp được gì, và không giúp được gì?
- *(d)* Bạn nghĩ sẽ thấy gì ở gần 1600 cm⁻¹, và vì sao?
- *(e)* Hãy viết một chú thích trung thực.
:::

## Tìm đường

::: exercise exr:ftr-shape-of-the-cut {level=3 kind=derivation}
Một ánh sáng có đúng một màu $\tilde\nu_0$. Tín hiệu của nó được ghi từ $-\delta_\text{max}$ đến $\delta_\text{max}$ rồi cứ thế dừng lại.

- *(a)* Hãy chứng tỏ rằng phổ có hình dạng $\dfrac{\sin z}{z}$ với $z = 2\pi u\,\delta_\text{max}$, trong đó $u$ là khoảng cách đến $\tilde\nu_0$. Bạn có thể bỏ qua sóng ở $-\tilde\nu_0$.
- *(b)* Hình dạng này bằng 0 lần đầu tiên ở đâu?
- *(c)* Nó tụt xuống còn một nửa ở $z$ = 1,896. Vạch rộng bao nhiêu, tính theo đơn vị $1/\delta_\text{max}$?
- *(d)* Chỗ sâu nhất ở $z$ = 4,493. Nó sâu bao nhiêu, so với đỉnh?
:::

::: exercise exr:ftr-price-of-the-soft-end {level=3 kind=derivation}
Bây giờ cho chính tín hiệu ấy một kết thúc êm $\tfrac12 + \tfrac12\cos(\pi\delta/\delta_\text{max})$.

- *(a)* Hãy chứng tỏ rằng phổ mới là một phép trộn của ba phổ có kết thúc cụt: một nửa của phổ cũ, cộng với hai phổ đã dời đi $1/(2\delta_\text{max})$, một sang trái và một sang phải, mỗi phổ lấy một phần tư.
- *(b)* Hãy tính độ cao của nó ở $u = 0$ và ở $u = 1/(2\delta_\text{max})$.
- *(c)* Vậy ở nửa độ cao vạch rộng bao nhiêu? Hãy so nó với kết thúc cụt.
- *(d)* Vì sao những cái tai nhỏ đi nhiều đến thế? Hãy nhìn vào dấu của ba phần.
:::

::: exercise exr:ftr-when-all-at-once-wins {level=3 kind=derivation}
Một phổ có $m$ mảnh, sáng như nhau. Trong thời gian $T$, một mảnh sẽ gửi $R$ photon vào đầu dò. Một cái máy dùng khe nhìn lần lượt từng mảnh, mỗi mảnh trong thời gian $T/m$. Một cái máy có gương để mọi mảnh trên đầu dò trong suốt thời gian. Hãy bỏ qua mọi thừa số gần bằng một.

- *(a)* Nhiễu đến từ đầu dò và bằng $e\sqrt t$ sau thời gian $t$. Hãy tính tín hiệu chia cho nhiễu của một mảnh, trong cả hai máy. Tấm gương được lợi bao nhiêu?
- *(b)* Bây giờ đầu dò là hoàn hảo, và nhiễu là căn bậc hai của số photon mà nó đã đếm. Hãy làm như vậy.
- *(c)* Trong trường hợp (a), cái lợi là bao nhiêu với một phổ từ 400 đến 4000 cm⁻¹ có độ phân giải 1 cm⁻¹?
- *(d)* Một ngọn lửa có một vạch sáng và nhiều vạch mờ. Nhiễu đến từ ánh sáng. Bạn chọn cái máy nào cho các vạch mờ, và vì sao?
:::

::: exercise exr:ftr-askew-mirror {level=3 kind=derivation}
Một tấm gương đứng hơi lệch. Khi ấy hiệu đường đi không như nhau ở mọi chỗ trong chùm sáng. Nó đi đều từ $\delta - a$ ở bên này đến $\delta + a$ ở bên kia.

- *(a)* Hãy chứng tỏ rằng sóng của màu $\tilde\nu$ nhỏ đi theo thừa số $\dfrac{\sin z}{z}$ với $z = 2\pi\tilde\nu a$.
- *(b)* Hãy tính thừa số ấy với $a$ = 0,5 µm ở 1000, ở 2886 và ở 7000 cm⁻¹.
- *(c)* Ở $a$ nào thì ánh sáng 2886 cm⁻¹ không làm ra sóng nào cả?
- *(d)* Trong tỉ số với chùm sáng trống, lỗi này có biến mất không? Dù vậy nó vẫn bắt ta trả giá gì?
- *(e)* Vì sao một cái máy loại này khó dựng hơn nhiều cho ánh sáng xanh lục, ở gần 19 000 cm⁻¹?
:::
