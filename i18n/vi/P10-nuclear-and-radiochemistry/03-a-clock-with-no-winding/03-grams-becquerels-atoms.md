---
title: Gam, becquerel, nguyên tử
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/03-grams-becquerels-atoms.md
source_hash: c6af89e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có hai cái chai. Trong một chai là một gam của một nuclit cần hàng tỉ năm để mất một nửa. Trong chai kia là một phần triệu gam của một nuclit cần tám ngày. Chai nào làm máy đếm kêu lách tách nhanh hơn?

## Ba câu hỏi về một cái chai {#sec:clk-three-questions}

Người ta hỏi "nó phóng xạ đến mức nào?", và họ có thể muốn nói ba điều. Có bao nhiêu nguyên tử? Bao lâu thì một nguyên tử phân rã? Chuyện này kéo dài đến khi nào? @fig:clk-three-questions tách ba điều ấy ra.

::: figure fig:clk-three-questions {fig=p10-03-three-questions width=1}
Ba câu hỏi, ba đại lượng, ba đơn vị. Nếu biết nuclit, hai đại lượng bất kì cho ra đại lượng thứ ba.
:::

Câu hỏi thứ hai có đại lượng riêng. Mỗi nguyên tử trong $N$ nguyên tử có xác suất $\lambda$ cho mỗi giây, nên trong một giây có $\lambda N$ nguyên tử đi.

::: definition def:clk-activity (Độ phóng xạ của một mẫu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ phóng xạ của một mẫu** là số phân rã của nó trong một khoảng thời gian, chia cho khoảng thời gian ấy, tính trung bình:
$$ \mathcal{A} = \lambda N. $$ {#eq:clk-activity}
Đơn vị của nó là becquerel. $\qty{1}{Bq}$ là một phân rã mỗi giây.
:::

Có ba điều nằm ngoài con số này, và bạn nên biết chúng. Nó không nói *cái gì* được phóng ra, một hạt alpha hay một tia gamma, hay với năng lượng nào. Nó không nói máy đếm thấy được bao nhiêu trong số các phân rã. Đó là một tỉ lệ, và Chương 4 bàn về nó. Và nó không nói các tia làm gì với một cơ thể, đó là chủ đề của Chương 6. Một becquerel là một số đếm các sự kiện, không hơn.

Vì $N$ giảm theo định luật phân rã, độ phóng xạ cũng giảm theo đúng định luật ấy với đúng chu kì bán rã ấy:

$$ \mathcal{A} = \mathcal{A}_0\,\mathrm{e}^{-\lambda t}. $$ {#eq:clk-activity-falls}

Vì thế một máy đếm kêu lách tách cũng tốt như được nhìn vào trong lọ. Nó đếm các phân rã, và số phân rã giảm cùng nhịp với số nguyên tử.

## Ít mà nhanh, hay nhiều mà chậm {#sec:clk-few-or-many}

Cùng một độ phóng xạ có thể đến từ một ít nguyên tử vội vàng, hoặc từ rất nhiều nguyên tử thong thả.

::: figure fig:clk-few-or-many {fig=p10-03-few-fast-or-many-slow width=1}
Hai mẫu có cùng độ phóng xạ, hai phân rã trong mỗi giờ. Bên trái là ít nguyên tử với chu kì bán rã ngắn, bên phải là nhiều nguyên tử với chu kì bán rã dài. Ngày mai hai mẫu sẽ không còn bằng nhau nữa. Một mô hình với các con số tự chọn.
:::

Lật @eq:clk-activity lại, và bạn thấy có bao nhiêu nguyên tử đứng sau một phân rã mỗi giây:

$$ N = \frac{\mathcal{A}}{\lambda} = \mathcal{A}\,\tau. $$ {#eq:clk-atoms-behind}

Số nguyên tử là độ phóng xạ nhân với thời gian sống trung bình. Với 1 Bq fluorine-18, đó là 9500 nguyên tử. Với 1 Bq uranium-238 (urani), đó là $2{,}0\times 10^{17}$.

## Từ gam đến becquerel {#sec:clk-grams}

Cái cân cho gam. Định luật cần số nguyên tử. Cây cầu là mol: khối lượng chia cho khối lượng mol, nhân với $N_\mathrm{A}$. Vậy độ phóng xạ của khối lượng $m$ là

$$ \mathcal{A} = \frac{\ln 2}{t_{1/2}}\,\frac{m\,N_\mathrm{A}}{M}. $$ {#eq:clk-grams}

Ở đây $M$ là khối lượng mol của nuclit, như trong P1. Ở các Chương 1, 2 và 10 của tập này, $M$ là số khối. Ở đây có lẫn hai thứ ấy cũng ít hại: với một nuclit nặng, khối lượng mol tính bằng g/mol chính là số khối, sai chưa đến một phần nghìn.

::: example ex:clk-caesium-gram (Một gam caesium-137)
Caesium-137 có chu kì bán rã 30,08 năm [@iaealivechart2026]. Một gam có bao nhiêu phân rã mỗi giây?
$$ \lambda = \frac{\qty{0.6931}{}}{\qty{30.08}{}\times \qty{365.25}{}\times \qty{86400}{s}} = \qty{7.30e-10}{}\ \mathrm{s}^{-1} $$
$$ N = \frac{\qty{1}{g}}{\qty{136.9}{g/mol}}\times \qty{6.022e23}{}\ \mathrm{mol}^{-1} = \qty{4.40e21}{} $$
$$ \mathcal{A} = \lambda N = \qty{3.2e12}{}\ \mathrm{Bq}. $$

*Kiểm tra.* Với 1 Bq của nó, $\tau = 1{,}37\times 10^{9}$ s nên có $1{,}37\times 10^{9}$ nguyên tử, trung bình một phân rã cho mỗi giây của thời gian sống trung bình. Một gam có nhiều hơn thế $3{,}2\times 10^{12}$ lần.

*Điều đó có nghĩa gì.* Khi một tấm bản đồ ghi hàng nghìn becquerel caesium cho một mét vuông đất, khối lượng đứng sau đó là khoảng một phần tỉ gam. Không cái cân nào tìm ra lượng này, còn máy đếm thì làm được dễ dàng.
:::

Đây là mười bảy nuclit mà tập này dùng nhiều nhất.

| Nuclit | Chu kì bán rã | Nó làm gì | Số phân rã mỗi giây trong 1 g | Số nguyên tử đứng sau 1 Bq |
| :--- | ---: | :--- | ---: | ---: |
| carbon-14 | 5700 năm | beta | 1,7 × 10¹¹ | 2,6 × 10¹¹ |
| fluorine-18 | 109,77 phút | positron, hoặc bắt một electron | 3,5 × 10¹⁸ | 9,5 × 10³ |
| kali-40 | 1,248 × 10⁹ năm | beta, hoặc bắt một electron | 2,7 × 10⁵ | 5,7 × 10¹⁶ |
| cobalt-60 | 1925,3 ngày | beta, rồi hai tia gamma | 4,2 × 10¹³ | 2,4 × 10⁸ |
| strontium-90 | 28,91 năm | beta | 5,1 × 10¹² | 1,3 × 10⁹ |
| molybdenum-99 | 65,92 h | beta | 1,8 × 10¹⁶ | 3,4 × 10⁵ |
| technetium-99m | 6,007 h | gamma | 2,0 × 10¹⁷ | 3,1 × 10⁴ |
| technetium-99 | 2,111 × 10⁵ năm | beta | 6,3 × 10⁸ | 9,6 × 10¹² |
| iodine-131 | 8,025 ngày | beta, rồi một tia gamma | 4,6 × 10¹⁵ | 1,0 × 10⁶ |
| caesium-137 | 30,08 năm | beta, rồi một tia gamma | 3,2 × 10¹² | 1,4 × 10⁹ |
| lutetium-177 | 6,644 ngày | beta, rồi một tia gamma | 4,1 × 10¹⁵ | 8,3 × 10⁵ |
| polonium-210 (poloni) | 138,4 ngày | alpha | 1,7 × 10¹⁴ | 1,7 × 10⁷ |
| radon-222 (rađon) | 3,822 ngày | alpha | 5,7 × 10¹⁵ | 4,8 × 10⁵ |
| radium-226 (rađi) | 1600 năm | alpha | 3,7 × 10¹⁰ | 7,3 × 10¹⁰ |
| thorium-232 (thori) | 1,40 × 10¹⁰ năm | alpha | 4,1 × 10³ | 6,4 × 10¹⁷ |
| uranium-238 | 4,468 × 10⁹ năm | alpha | 1,2 × 10⁴ | 2,0 × 10¹⁷ |
| flerovium-289 | khoảng 2,4 s | alpha | chưa bao giờ được cân | 3,5 |

: Mười bảy nuclit. Chu kì bán rã lấy từ dịch vụ số liệu của Cơ quan Năng lượng Nguyên tử Quốc tế [@iaealivechart2026], còn hai cột cuối được tính từ đó với năm dài 365,25 ngày. Bộ số liệu nằm ở `data/P10/nuclides`.

Đặt cột thứ tư cạnh cột thứ hai, như ở @fig:clk-gram, và trật tự hiện ra ngay. *Gam đối gam, nuclit sống ngắn là nuclit phóng xạ mạnh hơn.* Nó có cùng số nguyên tử, chênh nhau chừng mười lần vì nặng nhẹ khác nhau, nhưng mỗi nguyên tử của nó đi sớm hơn. Một gam iodine-131 có số phân rã mỗi giây nhiều gấp 370 tỉ lần một gam uranium-238.

::: figure fig:clk-gram {fig=p10-03-becquerels-in-a-gram width=1}
Mười sáu nuclit của bảng: độ phóng xạ của một gam theo chu kì bán rã. Cả hai trục đều có bước bằng nhau cho hệ số bằng nhau. Các điểm nằm gần một đường thẳng đi xuống, và chúng lệch khỏi nó bao xa là do khối lượng mol. Tính từ các chu kì bán rã [@iaealivechart2026].
:::

Bây giờ hãy trở lại với hai cái chai. Một gam uranium-238 có 12 000 phân rã mỗi giây. Một phần triệu gam iodine-131 có $4{,}6\times 10^{9}$. Hôm nay, lượng bé xíu ấy thắng với hệ số 370 000. Sau một năm, nó đã đi qua 45 chu kì bán rã, và chẳng còn lại gì mà máy đếm có thể tìm ra. Một gam uranium thì vẫn có 12 000 của mình.

Trong hai thứ, thứ nào "nguy hiểm hơn"? Bảng này không nói được. Nó không có dòng nào cho loại tia, cho đường đi vào cơ thể hay cho thời gian một chất ở lại đó. Riêng một chu kì bán rã dài nghĩa là chất ấy *yếu* so với khối lượng của mình, và nó còn đó trong một thời gian dài. Hai mặt này đi cùng nhau (@mis:clk-long-is-dangerous).

## Kali, từ đĩa trái cây {#sec:clk-banana}

::: example ex:clk-banana (Một quả chuối)
Một trăm gam chuối tươi có 358 mg kali, và một quả cỡ vừa, bỏ vỏ, nặng 118 g [@usdafdc2025]. Vậy trong đó có 0,42 g kali. Trong các nguyên tử của kali tự nhiên, 0,0117 phần trăm là kali-40 [@iaealivechart2026]. Trong một giây có bao nhiêu phân rã?

*Số nguyên tử kali:* $0{,}4224/39{,}10 \times 6{,}022\times 10^{23} = 6{,}51\times 10^{21}$.

*Số nguyên tử kali-40:* $1{,}17\times 10^{-4}\times 6{,}51\times 10^{21} = 7{,}6\times 10^{17}$.

*Độ phóng xạ:* $\lambda N = 1{,}76\times 10^{-17}\ \mathrm{s}^{-1}\times 7{,}6\times 10^{17} = 13$ Bq.

*Điều đó có nghĩa gì.* Trong một quả chuối, mỗi giây có mười ba nguyên tử phân rã, và ở mọi quả chuối người ta từng ăn đều như thế. Một người có khoảng 140 g kali, và cùng với nó là chừng 4400 phân rã mỗi giây (S13). Cơ thể giữ lượng kali của mình ở một mức, nên thêm một quả chuối hầu như không làm con số này thay đổi.
:::

::: figure fig:clk-two-bottles {fig=p10-03-check-grams-or-becquerels width=1}
Hai cái chai có cùng độ phóng xạ, dùng cho @chk:clk-bottles. Các nuclit là tự nghĩ ra.
:::

::: check chk:clk-bottles
1. Cả hai chai ở @fig:clk-two-bottles đều có 1000 Bq. Chai nào có nhiều nguyên tử hơn, và gấp bao nhiêu lần?
2. Sau mười ngày, chai nào có độ phóng xạ lớn hơn?
3. Có người hỏi "trong đó có bao nhiêu?" Hãy nêu hai câu trả lời khác nhau mà cả hai đều đúng.
4. Không dùng máy tính: một gam nuclit X có chu kì bán rã 1 giờ, một gam nuclit Y có chu kì bán rã 1000 giờ. Hai số khối gần như nhau. Loại nào phóng xạ mạnh hơn, và gấp bao nhiêu lần?
:::
