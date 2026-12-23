---
title: Bài tập
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/exercises.md
source_hash: c16aefde
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Giấy kẻ ô và một cái thước rất có ích, vì nhiều bài ở đây làm bằng mũi tên thì dễ hơn làm bằng cosin. Trước khi tính, hãy nói xem câu trả lời phải lớn chừng nào.

## Những bước đầu

::: exercise exr:wav-read-tone {level=1 kind=data}
Đọc biên độ, chu kì và tần số của nốt trong @fig:wav-prob-tone. Pha của nó là bao nhiêu, tính bằng độ và bằng radian? Hãy thử lại pha của bạn: từ đó tính giá trị ở $t = 0$, rồi so với đường cong.
:::

::: figure fig:wav-prob-tone {fig=f1-10-prob-tone width=0.85}
Cho @exr:wav-read-tone. Một nốt trên giấy kẻ ô.
:::

::: exercise exr:wav-i-three-times {level=1 kind=computation}
Bắt đầu với $z = 2 + \mathrm{i}$. Nhân nó với $\mathrm{i}$, rồi lại với $\mathrm{i}$, rồi thêm một lần nữa. Vẽ cả bốn mũi tên. Một số duy nhất nào làm được đúng việc của cả ba phép nhân? Hãy chỉ ra rằng số ấy cũng là $1/\mathrm{i}$.
:::

::: exercise exr:wav-four-arrows {level=1 kind=data}
Bốn sóng có cùng tần số. @fig:wav-prob-arrows vẽ mũi tên của chúng lúc đầu. Biên độ và pha của tổng là bao nhiêu? Một sóng thứ năm cùng tần số phải làm cho tất cả im lặng. Mũi tên của nó phải là mũi tên nào?
:::

::: exercise exr:wav-match {level=1 kind=data views=true}
Mỗi tiếng ngân ở bên trái của @fig:wav-prob-hums có phổ của nó ở bên phải, nhưng thứ tự đã bị xáo. Phổ nào thuộc về A, về B và về C? Hãy nêu lí do cho từng trường hợp.

Bây giờ hãy đi từ đường cong đến các hạt nhân. Tiếng ngân C đến từ hai loại hạt nhân, số lượng bằng nhau. Vẽ hai mũi tên lúc đầu, sau 1/8 s và sau 1/4 s. Ở thời điểm nào trong ba thời điểm ấy cuộn dây im lặng, dù mọi hạt nhân vẫn quay?
:::

::: figure fig:wav-prob-arrows {fig=f1-10-prob-arrows width=0.8}
Cho @exr:wav-four-arrows. Mũi tên của bốn sóng ở $t = 0$. Một ô là 1 mV.
:::

::: figure fig:wav-prob-hums {fig=f1-10-prob-hums width=1}
Cho @exr:wav-match. Ba tiếng ngân và ba phổ. Các phổ vẽ phần thực.
:::

::: exercise exr:wav-ppm-hz {level=1 kind=computation}
Các vạch kề nhau của ethanol cách nhau 7,1 Hz. Đó là bao nhiêu ppm, ở 400,13 MHz và ở 800 MHz? Nhóm bốn vạch rộng bao nhiêu, từ vạch đầu đến vạch cuối, tính bằng cả hai đơn vị và ở cả hai tần số? Một trong hai đơn vị hợp với chỗ của các nhóm, đơn vị kia hợp với các bước trong một nhóm. Đơn vị nào cho việc nào, và vì sao?
:::

::: exercise exr:wav-co2-bend {level=1 kind=computation}
Carbon dioxide có một dao động khác, trong đó phân tử bị uốn. Nó được ghi ở \qty{667}{cm^{-1}} [@nistco2vib2026]. Tần số của nó là bao nhiêu, và một lần dao động mất bao lâu? Một dao động mà mỗi lần mất 10 fs thì có số sóng nào?
:::

::: exercise exr:wav-end-of-hum {level=1 kind=context}
Một bản ghi 3,4 s chứa một tiếng ngân tắt dần với $\tau$ = 0,50 s. Nhiễu của máy mạnh như nhau trong mọi lần đọc. Sau 2,5 s, biên độ còn lớn bao nhiêu so với lúc đầu? Một nhà hoá học bỏ đi mọi lần đọc sau 2,5 s, và phổ tốt lên. Một người khác bỏ đi tất cả sau 0,5 s, và phổ xấu đi. Hãy giải thích cả hai.
:::

## Hai ý cùng lúc

::: exercise exr:wav-forks {level=2 kind=data}
Một âm thoa cho 440 Hz [@wikipediatuningfork2026]. Một cái thứ hai đã mất nhãn. @fig:wav-prob-beats vẽ âm thanh của cả hai cùng ngân. Hai biên độ là bao nhiêu? Hai âm thoa khác nhau bao nhiêu hertz?

Rồi có người gắn một chút đất sét lên âm thoa thứ hai, làm nó rung chậm hơn. Bây giờ âm thanh chỉ to lên một lần trong 0,50 s. Trước đó tần số của âm thoa thứ hai là bao nhiêu, và bây giờ là bao nhiêu?
:::

::: figure fig:wav-prob-beats {fig=f1-10-prob-beats width=1}
Cho @exr:wav-forks. Âm thanh của hai âm thoa. Từng lần dao động nằm quá sát nhau nên không nhìn thấy.
:::

::: exercise exr:wav-width-back {level=2 kind=computation}
Một vạch trong phổ 400,13 MHz rộng 0,50 Hz ở nửa độ cao.

1. Nốt của nó tắt dần với $\tau$ nào? Vạch rộng bao nhiêu ppm?
2. Sau bao lâu thì chỉ còn 5 phần trăm biên độ?
3. Trong một chất lỏng đặc và dính, cùng tiếng ngân ấy tắt dần với $\tau$ = 0,020 s. Bây giờ vạch rộng bao nhiêu? Bạn còn thấy được một sự tách 7,1 Hz không?
:::

::: exercise exr:wav-outside {level=2 kind=computation views=true}
Bản ghi ethanol của ta cứ 208,0 µs có một lần đọc, và tần số cố định của nó nằm ở 4,700 ppm. Một chất khác có một hạt nhân hydrogen mà nốt của nó ở $+3000$ Hz.

1. Vạch hiện ra ở tần số nào? Nhà hoá học đọc được bao nhiêu ppm, và đúng ra phải là bao nhiêu? Hãy dùng cái vòng của @fig:wav-one-turn.
2. Vẽ mũi tên của nốt này ở ba lần đọc đầu. Giữa hai lần đọc, hạt nhân đã làm gì, và cái bảng khiến bạn tin điều gì?
3. $\Delta t$ phải ngắn đến đâu để vạch hiện ra đúng chỗ của nó?
:::

::: exercise exr:wav-upside-down {level=2 kind=data}
@fig:wav-prob-phase vẽ phần thực của ba phổ. Trong mỗi phổ có một vạch, và chỗ thật của nó là đường nét đứt. Một người mới học ghi ba dòng. A: "Chất này có một lượng âm." B: "Vạch đã dời sang phải." C: "Có hai vạch, một vạch lên và một vạch xuống."

Cả ba dòng ghi cùng phạm một lỗi. Lỗi nào? Phải nhân mỗi phổ với số nào để được một đỉnh đứng thẳng?
:::

::: figure fig:wav-prob-phase {fig=f1-10-prob-phase width=1}
Cho @exr:wav-upside-down. Phần thực của ba phổ quanh một vạch.
:::

::: exercise exr:wav-triangle {level=2 kind=derivation}
Một sóng tam giác bắt đầu ở $-1$, đi lên theo đường thẳng đến $+1$ tại nửa chu kì, rồi đi xuống cũng như thế. Chu kì của nó là 1 s.

1. Độ dốc của nó trông thế nào? Hãy so với sóng vuông của @eq:wav-square.
2. Tìm các nốt của sóng tam giác từ các nốt của sóng vuông. Bạn biết rằng độ dốc của $\cos\theta$ là $-\sin\theta$.
3. Tại đỉnh của tam giác, tổng của ba nốt đầu tiên cao bao nhiêu?
4. Với sóng vuông thì cần nhiều nốt, và các góc không bao giờ ra đúng. Vì sao sóng tam giác lại dễ hơn nhiều đến thế?
:::

::: exercise exr:wav-tenth {level=2 kind=estimation}
Trong một phổ 400,13 MHz, hai vạch cách nhau 0,10 Hz. Bạn phải ghi bao lâu để thấy chúng là hai? Tiếng ngân phải tắt chậm đến đâu, nếu mỗi vạch được phép rộng bằng khoảng cách giữa hai vạch? Khoảng cách ấy là bao nhiêu ppm? Trong suốt thời gian này, từ trường phải giữ nguyên. Nó được phép thay đổi nhiều nhất khoảng một phần bao nhiêu của chính nó?
:::

::: exercise exr:wav-cos-square {level=2 kind=derivation}
Viết $\cos\theta$ thành nửa tổng của hai mũi tên quay ngược chiều nhau. Bình phương tổng ấy, và chỉ ra rằng
$$ \cos^2\theta = \tfrac{1}{2} + \tfrac{1}{2}\cos 2\theta. $$
Một dây dẫn mang dòng điện dao động 50 lần trong một giây, và nhiệt nó toả ra theo bình phương của dòng điện. Nhiệt ấy mạnh lên bao nhiêu lần trong một giây? Trung bình của công suất là bao nhiêu so với giá trị cao nhất của nó?
:::

## Những bài dài hơn

::: exercise exr:wav-pascal {level=3 kind=derivation}
Một hạt nhân hydrogen ở bên cạnh dịch nốt của một hạt nhân lên $J/2$ hoặc xuống $J/2$, và hai trường hợp xảy ra thường xuyên như nhau.

1. Hãy chỉ ra rằng một hạt nhân bên cạnh nhân tiếng ngân với $\cos(\pi J t)$.
2. Ba hạt nhân bên cạnh giống nhau nhân nó với $\cos^3(\pi J t)$. Viết cosin bằng hai mũi tên, nhân ra, rồi tìm chỗ và diện tích của các vạch.
3. Một tiếng ngân với $J$ = 7,1 Hz im lặng lần đầu tiên khi nào? Hãy so với @fig:wav-beads.
4. Sáu hạt nhân bên cạnh giống nhau cho bao nhiêu vạch, và với những diện tích nào?
5. Một hạt nhân có hai hạt nhân bên cạnh không giống nhau, với $J$ = 7,1 Hz và 14,2 Hz. Có bao nhiêu vạch, và ở đâu? Làm sao bạn phân biệt nhóm này với nhóm của câu 2?
:::

::: exercise exr:wav-cut {level=3 kind=derivation}
Một nốt bắt đầu với biên độ $s_0$ và tắt dần với $\tau$. Bản ghi dừng ở thời điểm $t_\mathrm{r}$, khi nốt vẫn còn ngân.

1. Tìm phổ. Hãy lấy tích phân của @eq:wav-line, nhưng chỉ đến $t_\mathrm{r}$.
2. Tại $\nu = \nu_0$, vạch cao bao nhiêu so với vạch của cả tiếng ngân? Đặt $t_\mathrm{r} = \tau$, và so với @fig:wav-cut-off.
3. Công thức của bạn còn lại gì khi nốt không tắt chút nào? Số không đầu tiên bên cạnh vạch nằm ở đâu?
4. Trước khi tính, một nhà hoá học nhân các lần đọc với $\mathrm{e}^{-t/\tau_2}$, trong đó $\tau_2 = \tau$ = 0,50 s. Bản ghi có $t_\mathrm{r}$ = 0,50 s. Bây giờ cái mép ở cuối cao bao nhiêu? Vạch của cả tiếng ngân sẽ rộng bao nhiêu? Nhà hoá học được gì, và phải trả giá gì?
:::

::: exercise exr:wav-pulse {level=3 kind=estimation}
Một chớp sáng kéo dài 100 fs. Ánh sáng của nó có bước sóng 620 nm, nên nó trông có màu đỏ cam.

1. Trong chớp ấy, ánh sáng dao động bao nhiêu lần?
2. Một nốt được ghi trong thời gian $t_\mathrm{r}$ có trong phổ một cái bướu rộng khoảng $1/t_\mathrm{r}$. Hãy dùng điều này cho chớp sáng. Ánh sáng của nó rộng bao nhiêu, tính bằng THz, bằng cm⁻¹ và bằng nanômét?
3. Trong một dao động của @ex:wav-co2, mỗi lần dao động mất 14,2 fs. Có người muốn dùng các chớp sáng để nhìn dao động ấy, nên một chớp không được dài hơn một lần dao động. Ánh sáng của một chớp như thế rộng bao nhiêu, tính bằng cm⁻¹? Bạn gặp lại con số nào của ví dụ ấy, và vì sao?
:::

::: exercise exr:wav-same-size {level=3 kind=derivation}
Ở cuối @lab:wav-ethanol, hai tổng đã ra bằng nhau. Ở đây bạn tìm xem vì sao.

1. Lấy tám độ dài trong bảng của bài thí nghiệm, bình phương chúng, rồi lấy trung bình. Sau đó bình phương tám trung bình của @fig:wav-lab-runners và cộng lại. Hai cái lớn là 2,01 và 2,94, và cái lớn nhất trong những cái còn lại là 0,06.
2. Hai mũi tên có độ dài $a$ và $b$ tạo với nhau góc $\alpha$. Hãy chỉ ra rằng bình phương độ dài tổng của chúng là $a^2 + b^2 + 2ab\cos\alpha$.
3. Tín hiệu là một tổng của hai nốt, và mỗi nốt quay trọn các vòng trong bản ghi, với số vòng khác nhau. Trung bình của bình phương tín hiệu là bao nhiêu?
4. Bây giờ lấy $N$ nốt. Vì sao hai tổng ấy phải bằng nhau với mọi bản ghi có $N$ lần đọc?
:::
