---
title: Những điểm trong thời gian
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/05-points-in-time.md
source_hash: 02aaad73
translator: agent:vi-2026-12
reviewed_by: ""
---

Các công thức của @sec:from-hum-to-spectrum cần tín hiệu ở mọi thời điểm, và cần nó không có điểm cuối. Máy thì có một cái bảng. Cứ 208 µs có một lần đọc, và sau 3,4 s thì bảng hết. Thiếu hai điều: điều gì đã xảy ra giữa các lần đọc, và điều gì đến sau lần đọc cuối. Mỗi điều gây một thứ hại riêng.

## Giữa hai lần đọc {#sec:wav-points}

Một nốt cần bao nhiêu lần đọc? Trong @fig:wav-points, cùng một nốt được đọc 20 lần trong một giây và 4 lần trong một giây. Ở bên trái, các điểm vẽ sẵn đường cong cho bạn. Ở bên phải chúng cũng nằm trên một đường cong, nhưng đó là một sóng chậm mà không ai đã phát ra.

::: figure fig:wav-points {fig=f1-10-points width=1 interactive=too-few-readings}
Một nốt 3 Hz và các lần đọc của nó. (a) 20 lần đọc trong một giây. (b) 4 lần đọc trong một giây. Các điểm của (b) cũng nằm đúng trên một nốt 1 Hz (nét đứt).
:::

Bạn đã thấy điều này trên phim. Bánh của một cỗ xe ngựa quay nhanh, mà trên màn ảnh nó bò chậm, thậm chí quay ngược [@wikipediawagonwheel2026]. Phim là một dãy hình. Hãy nghĩ đến một bánh xe có một nan hoa màu trắng. Nếu từ hình này đến hình sau nó quay gần trọn một vòng, thì trông như nó đã quay lùi một chút.

Mũi tên của một nốt cũng thế. Từ lần đọc này đến lần đọc sau, nó quay một góc $2\pi\nu\,\Delta t$, với $\Delta t$ là thời gian giữa hai lần. Cái bảng cho biết mỗi lần mũi tên ở đâu. Nó không cho biết giữa hai lần ấy mũi tên đã quay bao nhiêu vòng đầy.

::: derivation der:wav-nyquist (Hai nốt có cùng các lần đọc) {lean="none: một vòng đầy là 1, điều mà thư viện Mathlib có sẵn"}
Các lần đọc được làm vào các thời điểm $0, \Delta t, 2\Delta t$ và cứ thế, tức là ở $n\,\Delta t$ với $n$ nguyên. Hãy so một nốt $\nu$ với một nốt nhanh hơn $1/\Delta t$:
$$ \mathrm{e}^{\mathrm{i}2\pi(\nu + 1/\Delta t)\,n\,\Delta t} = \mathrm{e}^{\mathrm{i}2\pi\nu\,n\,\Delta t}\;\mathrm{e}^{\mathrm{i}2\pi n} = \mathrm{e}^{\mathrm{i}2\pi\nu\,n\,\Delta t}. $$ {#eq:wav-same-points}
Bước cuối đúng vì $\mathrm{e}^{\mathrm{i}2\pi n}$ là $n$ vòng đầy, và đó là 1. Cả hai nốt cho cùng một cái bảng, trong cả hai cái bóng. Điều này cũng đúng khi bước là 2, 3 hay nhiều lần $1/\Delta t$, lên hoặc xuống.
:::

@fig:wav-same-points vẽ một cặp như thế. Không phép tính nào phân biệt được hai nốt ấy, vì nó nhận cùng những con số từ cả hai. Đây không phải là điểm yếu của biến đổi Fourier. Thông tin ấy chưa bao giờ được ghi lại.

::: figure fig:wav-same-points {fig=f1-10-same-points width=1}
Hai nốt, 2 Hz và 12 Hz, đọc mỗi 0,1 s một lần. (a) Cái bóng thứ nhất. (b) Cái bóng thứ hai. Trong cả hai hình, các đường cong gặp nhau ở mỗi lần đọc.
:::

Vậy một cái bảng không thể cho bạn biết tần số. Nó chỉ cho biết tần số sai kém những bước $1/\Delta t$. Để có một câu trả lời, ta thoả thuận một cửa sổ rộng đúng một bước, với số không ở giữa. Nó đi từ $-1/(2\Delta t)$ đến $+1/(2\Delta t)$. Một nốt trong cửa sổ hiện ra đúng chỗ của nó. Một nốt ở ngoài cũng hiện ra ở trong, nhưng sai chỗ. Hiện tượng này được gọi là [sự chồng phổ]{.idx}. Tên tiếng Anh là *aliasing*, từ chữ *alias*, nghĩa là một tên khác. Nửa bước $1/(2\Delta t)$ được gọi là tần số Nyquist.

@fig:wav-one-turn cho thấy lí do trong một hình. Hãy cuộn trục tần số lại cho đến khi hai đầu của cửa sổ gặp nhau. Một vòng là $1/\Delta t$. Khi ấy góc trên vòng là góc mà mũi tên quay từ lần đọc này đến lần đọc sau. Những nốt nằm cùng một chỗ trên vòng cho cùng một cái bảng.

::: figure fig:wav-one-turn {fig=f1-10-one-turn width=0.8}
Trục tần số của bản ghi của ta, cuộn lại. Một vòng là 4808 Hz. Hai nhóm của ethanol nằm trong cửa sổ. Một nốt 5000 Hz đi trọn một vòng và dừng ở 192 Hz.
:::

::: example ex:wav-record (Bản ghi của ta cho phép điều gì)
Tiếng ngân của ethanol có 16 384 lần đọc, mỗi 208,0 µs một lần. Nó cho thấy được gì?

*Cửa sổ.* Một vòng là $1/\Delta t = 1/\qty{208.0e-6}{s} = \qty{4808}{Hz}$, nên cửa sổ đi từ $-2404$ đến $+2404$ Hz. Tính bằng ppm thì nửa cửa sổ là $2404/400{,}13 = 6{,}01$. Quanh tần số cố định ở 4,70 ppm, đó là khoảng từ $-1{,}3$ đến 10,7 ppm. Cả hai nhóm nằm hẳn bên trong.

*Một nốt ở ngoài.* Một nốt 5000 Hz sẽ hiện ra ở $5000 - 4808 = \qty{192}{Hz}$, và một nốt 3000 Hz ở $3000 - 4808 = \qty{-1808}{Hz}$. Trong phổ không có gì cảnh báo bạn.

*Độ dài.* Bản ghi kéo dài $16\,384 \times \qty{208.0}{µs} = \qty{3.408}{s}$. Độ dài ấy dùng để làm gì thì ta xem ngay sau đây.
:::

Bạn làm được gì để chống những tên giả? Một cách là bỏ các nốt nhanh đi trước khi đọc, bằng một bộ lọc đặt trước máy ghi [@wikipediaaliasing2026]. Một cách khác là ghi lần thứ hai với một $\Delta t$ khác. Cỡ của vòng thay đổi, nên một vạch giả dời chỗ còn một vạch thật thì ở yên. Trong @lab:wav-ethanol, bạn có thể bắt một vạch bằng cách này.

## Sau lần đọc cuối {#sec:wav-length}

Bây giờ đến đoạn cuối của cái bảng. Hãy nhớ lại cái sàng của @sec:a-sum-of-tones. Với một nốt dao động trọn vẹn trong bản ghi thì nó hoàn hảo, còn với các nốt khác thì sót lại một phần. Với @eq:wav-mean, bạn thấy được hình mà nó vẽ ra. Một nốt đều kéo dài trong thời gian $t_\mathrm{r}$ cho một trung bình có độ dài đầy đủ tại tần số của chính nó. Khi nhịp của bạn sai $1/t_\mathrm{r}$, trung bình đã giảm đến không, vì lúc đó mũi tên quay thừa đúng một vòng. Vậy nốt ấy không cho một vạch sắc nét mà cho một cái bướu, và từ đỉnh đến số không đầu tiên của nó là $1/t_\mathrm{r}$. @fig:wav-long-and-short vẽ điều này cho bốn bản ghi.

::: figure fig:wav-long-and-short {fig=f1-10-long-and-short width=1}
Một nốt đều 8 Hz, ghi trong 0,25, 0,5, 1 và 2 s. Phải: độ dài của mũi tên trung bình ở mỗi tần số. Ghi lâu gấp đôi thì cái bướu hẹp đi một nửa.
:::

Hai nốt gần nhau hơn thế thì nhoè thành một cái bướu. Một quy tắc ước chừng: muốn thấy hai nốt khác nhau $\delta$ là hai, bạn cần một bản ghi dài khoảng $1/\delta$. Với các vạch trong một nhóm của ethanol, $1/\qty{7.1}{Hz}$ là 0,141 s. Bạn đã gặp con số này chưa? Đó là thời gian từ hạt cườm này đến hạt cườm sau trong @fig:wav-beads. Bản ghi phải kéo dài cho đến khi hai nốt đã trở lại cùng nhịp một lần. Trước lúc ấy, không ai có thể biết rằng chúng là hai.

Không phép tính khéo léo nào tránh được quy tắc này mà không phải trả giá. Nếu bạn biết trước rằng có hai nốt và không có nhiễu, bạn có thể làm tốt hơn bằng cách cho một công thức khớp với các con số. Nhưng phổ thường của một bản ghi ngắn là một phổ nhoè.

## Lời dự đoán {#sec:wav-prediction}

Ở đầu chương, bạn đã viết ra trong phổ nào của ethanol các vạch hẹp hơn, phổ từ 1 s hay phổ từ 0,1 s. @fig:wav-ethanol-short có câu trả lời. Bản ghi 1 s cho thấy cả bảy vạch. Trong bản ghi 0,1 s, mỗi nhóm là một cái bướu rộng. Một phần mười giây ngắn hơn 0,141 s, nên các vạch kề nhau chưa kịp cùng nhịp trở lại.

::: figure fig:wav-ethanol-short {fig=f1-10-ethanol-short width=1}
Hai nhóm của ethanol từ 1 s đầu (nét liền) và từ 0,1 s đầu (nét đứt) của cùng một tiếng ngân. Phần thực, trên cùng một thang.
:::

Nếu bạn viết "bằng nhau, vì các nốt là một", thì lí do của bạn rất đáng nể. Đúng là các nốt *là* một. Nhưng một phổ không cho thấy các nốt. Nó cho thấy một bản ghi có độ dài nhất định cho phép bạn nói gì về chúng.

Bây giờ có hai điều làm một vạch rộng ra: sự tắt dần, với $1/(\pi\tau)$, và chỗ kết thúc của bản ghi, với khoảng $1/t_\mathrm{r}$. Cái lớn hơn thắng. Chừng nào bản ghi còn ngắn so với $\tau$, ghi thêm làm các vạch sắc nét hơn. Khi nó đã dài vài $\tau$, tiếng ngân đã tắt, và ghi thêm chỉ thêm nhiễu. Với $\tau = \qty{0.5}{s}$, 3,4 s của ta là gần bảy hằng số thời gian, và như thế là quá đủ.

Còn ở giữa thì sao? Nếu bản ghi dừng khi tiếng ngân còn to, chỗ kết thúc của nó là một cái mép, như mép của sóng vuông. Bạn biết một cái mép gây ra gì. @fig:wav-cut-off vẽ một vạch có gợn sóng ở chân, và các gợn xuống dưới số không. Chúng không phải là tín hiệu của bất cứ thứ gì trong ống.

::: figure fig:wav-cut-off {fig=f1-10-cut-off width=1}
(a) Một tiếng ngân với $\tau = \qty{0.5}{s}$ bị cắt sau 0,5 s. (b) Vạch của nó (nét liền), bên cạnh vạch của cả tiếng ngân (nét đứt). Vạch bị cắt thấp hơn và rộng hơn, và nó có gợn sóng.
:::

## Không mất gì, không được thêm gì {#sec:wav-in-and-out}

Máy tính làm phép cộng của cái sàng với $N$ lần đọc $s(n\,\Delta t)$ và cho $N$ tần số, cách nhau $1/t_\mathrm{r}$ và lấp đầy cửa sổ:

$$ S_k = \Delta t \sum_{n=0}^{N-1} s(n\,\Delta t)\,\mathrm{e}^{-\mathrm{i}2\pi kn/N}. $$ {#eq:wav-sum}

Ở đây $k$ đếm các tần số: $\nu = k/(N\,\Delta t)$. Hãy so với @eq:wav-fourier. Tích phân đã trở thành một tổng của những dải có bề rộng $\Delta t$, như trong @sec:strips.

Trong cửa sổ có chỗ cho bao nhiêu tần số? Nó rộng $1/\Delta t$, và các bước là $1/(N\,\Delta t)$. Thế là $N$. Vậy $N$ con số đi vào và $N$ con số đi ra. Mỗi nốt trong $N$ nốt này quay trọn các vòng trong bản ghi, nên cái sàng tách chúng hoàn hảo. Từ $N$ tổng ấy, bạn dựng lại được $N$ lần đọc mà không mất gì.

Đến đây ta biết phép tính của chương này là gì. Nó không thêm gì và không giấu gì. Bảy vạch đã có trong tiếng ngân ngay từ đầu. Tiếng ngân cho bạn biết *khi nào*, và phổ cho bạn biết *nhanh đến đâu*. Đó là cùng một cái bảng, nhìn từ một phía khác.

::: check chk:points-in-time
1. Một máy ghi đọc 1000 lần trong một giây và ghi cả hai cái bóng. Các nốt 300 Hz, 700 Hz và 1200 Hz hiện ra ở những tần số nào?
2. Máy ghi của câu 1 chỉ ghi cái bóng thứ nhất. Một vạch đứng ở 300 Hz. Hãy nêu hai tần số từ 0 đến 1000 Hz mà nốt ấy có thể có, và một tần số cao hơn.
3. Hai vạch cách nhau 0,5 Hz. Bản ghi phải dài khoảng bao nhiêu? Các nốt tắt dần với $\tau = \qty{0.3}{s}$. Một bản ghi dài có giúp được không?
4. Bạn giữ nguyên độ dài của bản ghi và đọc dày gấp đôi. Phổ thay đổi thế nào? Còn nếu bạn giữ $\Delta t$ và ghi lâu gấp đôi thì sao?
:::
