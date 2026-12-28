---
title: Một đường thẳng
source: content/P9-photochemistry/06-putting-out-the-light/02-a-straight-line.md
source_hash: e2cbeee1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta đã biết các phần. Nhưng một đầu dò không đếm phân tử. Nó cho một con số ứng với ánh sáng chiếu tới nó, và con số này phụ thuộc vào đèn, vào thấu kính và vào chỗ đặt cốc. Làm sao bạn thoát khỏi tất cả những thứ này?

Bạn đo hai lần rồi chia.

## Một phép chia {#sec:qch-one-division}

Gọi số chỉ của đầu dò là $F$, và gọi nó là $F_0$ trong cốc không có đối tác. Mọi thứ khác giữ nguyên: cùng một ngọn đèn, cùng một chỗ, cùng một lượng quinine.

::: derivation der:qch-one-division (Từ các phần đến một đường thẳng) {lean="none: một phép chia hai phần cho nhau"}
**Ta muốn gì.** Ta muốn biết sự phát sáng $F$ giảm thế nào khi nồng độ $[\mathrm{Q}]$ của đối tác tăng.

**Bước 1. Hai phần.** Gọi $k_\mathrm{f}$ là ánh sáng và $k_\mathrm{nr}$ là tất cả các sự mất cũ cộng lại. Theo @eq:jab-shares, phần phát sáng là
$$ \Phi_0 = \frac{k_\mathrm{f}}{k_\mathrm{f} + k_\mathrm{nr}} \quad\text{khi không có đối tác,}\qquad \Phi = \frac{k_\mathrm{f}}{k_\mathrm{f} + k_\mathrm{nr} + k_\mathrm{q}[\mathrm{Q}]} \quad\text{khi có đối tác.} $$

**Bước 2. Chia.** Số chỉ bằng phần ấy nhân với số photon bị hấp thụ, nhân với một hệ số của máy. Hai thứ sau giống nhau trong hai cốc. Vậy
$$ \frac{F_0}{F} = \frac{\Phi_0}{\Phi} = \frac{k_\mathrm{f} + k_\mathrm{nr} + k_\mathrm{q}[\mathrm{Q}]}{k_\mathrm{f} + k_\mathrm{nr}} = 1 + \frac{k_\mathrm{q}[\mathrm{Q}]}{k_\mathrm{f} + k_\mathrm{nr}} . $$

**Bước 3. Đặt tên cho cái tổng.** Một chia cho $k_\mathrm{f} + k_\mathrm{nr}$ là thời gian sống khi không có đối tác. Ta gọi nó là $\tau_0$. Khi đó
$$ \frac{F_0}{F} = 1 + k_\mathrm{q}\tau_0[\mathrm{Q}] . $$

**Kiểm tra.** Khi không có đối tác, $[\mathrm{Q}]$ bằng 0 và $F_0/F$ bằng 1. Khi có nhiều đối tác đến mức lối mới nhanh bằng mọi lối cũ cộng lại, $k_\mathrm{q}[\mathrm{Q}] = 1/\tau_0$, thì tỉ số bằng 2, và còn lại một nửa ánh sáng.
:::

Cái máy đã biến mất, và $k_\mathrm{f}$ cũng biến mất. Còn lại là một đường thẳng.

::: law law:qch-stern-volmer (Định luật Stern-Volmer) {lean="none: suy ra ở trên từ các phần của một cuộc đua"}
Khi một đối tác lấy năng lượng của một phân tử kích thích trong một cuộc gặp, sự phát sáng giảm sao cho
$$ \frac{F_0}{F} = 1 + K_\mathrm{SV}[\mathrm{Q}], \qquad K_\mathrm{SV} = k_\mathrm{q}\tau_0 . $$ {#eq:qch-stern-volmer}
Đây là **định luật Stern-Volmer**. Nó đúng khi mọi phân tử kích thích đều có thể bị gặp theo cùng một cách, khi đối tác không hấp thụ ánh sáng của đèn hay ánh sáng phát ra, và khi trong cốc không có gì khác thay đổi.
:::

Otto Stern và Max Volmer tìm ra nó ở Berlin, và bài báo của họ ra năm 1919 [@wikipediasternvolmer2026]. Bạn sẽ đọc tên bài ấy trong phần ghi chú, vì nó cho biết họ đã đi tìm điều gì.

Hãy để ý phân số đứng theo chiều nào. Đó là sự phát sáng *cũ* chia cho sự phát sáng *mới*. Vậy con số tăng khi ánh sáng yếu đi. Nhiều bạn đọc vấp ở đây một lần.

::: figure fig:qch-glow-falls {fig=p9-06-glow-falls-line-rises width=1}
Cùng sáu cốc ấy trong hai đồ thị, một mô hình với các con số của quinine và chloride. Bên trái, phần phát sáng còn lại giảm theo một đường cong không bao giờ chạm số 0. Bên phải, sự phát sáng cũ chia cho sự phát sáng mới tăng theo một đường thẳng.
:::

Vì sao người ta lại lật ngược đồ thị? Hãy nhìn bên trái của @fig:qch-glow-falls. Bạn thấy sự phát sáng giảm. Nhưng nó giảm theo *đường cong này* hay theo một đường hơi khác? Mắt không phân biệt được một đường cong với một đường cong khác. Mắt chỉ giỏi một việc, đó là đường thẳng. Vì vậy ta chọn các trục sao cho ý tưởng của ta dự đoán một đường thẳng. Khi đó chỗ lệch nào cũng nhìn thấy được.

::: example ex:qch-table-of-salt (Một cái bảng cho cốc có muối)
*Câu hỏi.* Quinine có $\tau_0 = 19{,}3$ ns, và với chloride, $k_\mathrm{q}$ là $5{,}2 \times 10^{9}$ L/(mol s). Còn lại bao nhiêu sự phát sáng ở 2, 5, 10, 20 và 50 mmol/L chloride? Các phân tử sống bao lâu?

*Đoán trước đã.* Ở 10 mmol/L ta đã tìm được một nửa. Với lượng nhiều gấp năm lần, sẽ còn một phần mười, hay nhiều hơn?

*Tính.* Độ dốc là

$$ K_\mathrm{SV} = (\qty{5.2}{} \times 10^{9}\ \mathrm{L/(mol\,s)})(\qty{19.3}{} \times 10^{-9}\ \mathrm{s}) = 100\ \mathrm{L/mol} . $$

Ở 2 mmol/L, tỉ số là $1 + 100 \times 0{,}002 = 1{,}2$, và còn lại $1/1{,}2 = 0{,}83$ sự phát sáng. Thời gian sống giảm theo cùng một tỉ số, như bạn đã thấy trong @ex:qch-with-salt.

| Chloride, mmol/L | $F_0/F$ | phần phát sáng còn lại | thời gian sống, ns |
| ---: | ---: | ---: | ---: |
| 0 | 1,0 | 100 % | 19,3 |
| 2 | 1,2 | 83 % | 16,1 |
| 5 | 1,5 | 67 % | 12,9 |
| 10 | 2,0 | 50 % | 9,6 |
| 20 | 3,0 | 33 % | 6,4 |
| 50 | 6,0 | 17 % | 3,2 |

*Nhìn lại.* Lượng muối nhiều gấp năm lần lượng làm mất một nửa để lại một phần sáu chứ không phải một phần mười. Mỗi phần muối thêm vào có ít ánh sáng hơn để lấy đi.
:::

Một con số mô tả cả cái bảng. Khi $K_\mathrm{SV}$ là 100 L/mol, còn lại một nửa sự phát sáng ở $1/K_\mathrm{SV} = 0{,}010$ mol/L. *Nồng độ lấy đi một nửa bằng một chia cho độ dốc.*

## Mười ba điểm từ một kho dữ liệu mở {#sec:qch-thirteen-points}

Cái bảng ấy là do tính ra, nên đường thẳng thật hoàn hảo. Khi có người đo thật thì nó trông thế nào?

Ở chương trước bạn đã gặp hơi acetone trong ánh sáng nhiều màu, có helium ở bên trong (@sec:qyd-what-was-measured). Ở đó sự kiện không phải là phát sáng. Đó là một phân tử vỡ ra. Nhưng một phân tử acetone kích thích gặp một nguyên tử helium có thể mất năng lượng trước khi nó vỡ. Đây là thêm một lối ra, và phép tính thì như nhau. Chỉ có sự kiện mang tên khác.

Với mỗi lượng helium, kho dữ liệu cho biết ánh sáng 248 nm tốt hơn ánh sáng màu kia bao nhiêu lần [@link2025]. Con số này là một chia cho một hiệu suất. Vì vậy nó phải tăng theo một đường thẳng, giống như $F_0/F$.

::: figure fig:qch-line-of-acetone {fig=p9-06-line-of-acetone width=1 interactive=line-of-acetone}
Acetone ở 302 nm và 295 K, mười ba điểm đo được với độ không đảm bảo của chúng [@link2025]. Đường thẳng do chính chúng tôi khớp. Nó không bắt đầu ở 1, vì chưa ai chia cho giá trị không có helium. Trên trang web, bạn dời đường thẳng và đọc xem nó khớp tốt đến đâu.
:::

Có một chỗ khác nhỏ. Ta không có điểm nào hoàn toàn không có helium, nên ta không biết giá trị ở số 0. Ta không thể chia cho nó. Nhưng đường thẳng cho ta biết. Ở chỗ nó gặp trục bên trái, không có helium.

::: example ex:qch-acetone-line (Một độ dốc với độ không đảm bảo của nó)
*Câu hỏi.* Đường thẳng tốt nhất qua mười ba điểm có độ cao $0{,}3458 \pm 0{,}0066$ ở số 0 và độ dốc $0{,}0814 \pm 0{,}0024$ cho mỗi $10^{18}$ nguyên tử helium trong một xentimét khối. $K_\mathrm{SV}$ lớn bao nhiêu tính bằng L/mol, và bao nhiêu helium lấy đi một nửa hiệu suất?

*Đoán trước đã.* Ở đầu bên phải, với $8 \times 10^{18}$ nguyên tử, giá trị cao gấp khoảng ba lần giá trị ở số 0. Vậy một nửa phải mất đi ở gần $4 \times 10^{18}$.

*Tính.* Chia cả đường thẳng cho độ cao của nó ở số 0. Khi đó nó bắt đầu ở 1, và độ dốc của nó là $K_\mathrm{SV}$:

$$ K_\mathrm{SV} = \frac{\qty{0.0814}{} \times 10^{-18}\ \mathrm{cm^3}}{\qty{0.3458}{}} = \qty{2.35}{} \times 10^{-19}\ \mathrm{cm^3}\ \text{cho một nguyên tử.} $$

Một mol có $6{,}022 \times 10^{23}$ nguyên tử, và một lít có 1000 cm³. Vậy

$$ K_\mathrm{SV} = \frac{(\qty{2.35}{} \times 10^{-19})(\qty{6.022}{} \times 10^{23})}{1000}\ \mathrm{L/mol} = 142\ \mathrm{L/mol} . $$

Một nửa mất đi ở $1/K_\mathrm{SV} = 7{,}0$ mmol/L. Ở 295 K, đó là áp suất $(7{,}0\ \mathrm{mol/m^3})(8{,}314\ \mathrm{J/(mol\,K)})(295\ \mathrm{K}) = 1{,}7 \times 10^{4}$ Pa, hay 0,17 bar.

*Nhìn lại.* 7,0 mmol/L là $4{,}2 \times 10^{18}$ nguyên tử trong một xentimét khối, đúng như ta đã đoán.
:::

Con số 142 chắc đến đâu? Ở đây người ta dễ tự lừa mình. Độ dốc có độ không đảm bảo 2,9 phần trăm và độ cao có 1,9 phần trăm. Gộp lại như thể chúng không biết gì về nhau, chúng cho 3,5 phần trăm, tức là 5 L/mol. Nhưng chúng có biết về nhau. Một đường thẳng bắt đầu hơi quá cao thì phải đi lên hơi quá chậm để trúng cùng các điểm ấy. (Bạn đã thấy điều này trong @sec:fit-constant-error.) Khi đó hai sai số không bù nhau trong tỉ số mà cộng vào nhau, và độ không đảm bảo trở thành 6 L/mol.

Và còn nữa. Hãy nhìn các điểm ở 1,7 và 4,2 trong @fig:qch-line-of-acetone. Chúng nằm cách đường thẳng khoảng ba lần thanh sai số của chính chúng. Tính trên mọi điểm, độ tản mát lớn gấp khoảng 1,6 lần mức mà các thanh sai số cho phép. Ai coi trọng điều này thì viết $142 \pm 10$ L/mol. Chúng tôi viết như vậy.

## Đọc hai đầu {#sec:qch-two-ends}

::: figure fig:qch-what-the-ends-mean {fig=p9-06-what-the-ends-mean width=1}
Một đường thẳng loại này cho biết điều gì. Độ cao ở số 0 là giá trị của phân tử khi không ai quấy rầy. Độ dốc chia cho độ cao này là $K_\mathrm{SV}$. Ở chỗ đường thẳng đạt gấp đôi độ cao ban đầu, một nửa đã mất. Hình vẽ phác.
:::

@fig:qch-what-the-ends-mean đúng cho mọi đường thẳng loại này, dù trên trục đứng là gì. *Đầu bên trái nói về riêng phân tử. Độ dốc nói về đối tác.* Vì thế các nhà hoá học thêm helium vào rồi lại lùi về chỗ không có helium. Họ muốn biết đầu bên trái, mà họ không đo được ở đó, vì khi ấy sẽ thấy quá ít phân tử hoặc chất khí sẽ cư xử không tốt. Vậy nên họ đi từng bước đến sát bức tường rồi vẽ nốt đoạn cuối.

Một màu khác làm gì với đường thẳng?

::: figure fig:qch-four-colours {fig=p9-06-line-at-four-colours width=1}
Các điểm cho bốn màu ánh sáng, mỗi màu có đường thẳng tốt nhất của nó [@link2025]. Ở 302 và 305,5 nm, helium là kẻ trộm giỏi như nhau, với $K_\mathrm{SV}$ là 142 và 140 L/mol. Ở 308 và 310,5 nm nó giỏi hơn, với 242 và 230 L/mol.
:::

Một photon có bước sóng dài hơn mang ít năng lượng hơn. Khi đó phân tử ở lại lâu hơn trước khi vỡ, và helium có nhiều thời gian hơn. Điều này khớp với @law:qch-stern-volmer, vì trong độ dốc có $\tau_0$. Nhưng nó không *chứng minh* định luật, vì trong độ dốc còn có $k_\mathrm{q}$. Chúng ta sẽ trở lại chuyện này ở mục sau.

## Khi không có đường thẳng {#sec:qch-no-line}

Bây giờ đến phép thử làm cho đồ thị này có giá trị. Cùng một kho dữ liệu, cùng một công trình, 320 và 325 nm.

::: figure fig:qch-where-it-bends {fig=p9-06-where-the-line-bends width=1}
Các điểm cho 320 và 325 nm với đường thẳng tốt nhất [@link2025]. Các điểm đầu nằm dưới đường thẳng, các điểm kế tiếp nằm trên, và các điểm cuối lại nằm dưới. Trong các dữ liệu này không có đường thẳng nào.
:::

Với những điểm này, máy tính vẫn cho bạn một đường thẳng tốt nhất. Nó còn cho cả một độ không đảm bảo. Nhưng hãy nhìn xem các điểm nằm ra sao. Ở 320 nm, sáu điểm đầu nằm dưới đường thẳng, rồi mười một điểm nằm trên, và ba điểm cuối lại ở dưới. Đây không phải là sự tản mát. Sự tản mát không có thứ tự. *Các điểm nói rằng chúng không muốn là một đường thẳng.*

Con số đo điều này là tổng các bình phương, mỗi khoảng cách chia cho độ không đảm bảo của chính nó, tính cho mỗi bậc tự do (@sec:fit-line-or-none). Với một đường thẳng khớp tốt thì nó gần 1. Với 302 nm nó là 2,5, và với 320 nm nó là 10,3. Và hãy nhìn lại 308 nm trong @fig:qch-four-colours. Ở đó nó là 16,8, và điểm đầu tiên nằm thấp hơn hẳn đường thẳng của nó. Vậy 308 nm cũng không phải là một đường thẳng sạch, dù nhìn từ xa thì trông tốt.

Một đường uốn *xuống*, sao cho thêm helium thì càng lúc càng ít tác dụng, có nghĩa là gì? Một trong các điều kiện của định luật phải đã bị vi phạm. Không phải mọi phân tử kích thích đều bị gặp theo cùng một cách. Có lẽ có hai loại, một loại chậm mà helium dễ bắt và một loại nhanh mà helium hầu như không bao giờ bắt được. Các điểm không nói hai loại ấy là ai. Chúng tôi cũng không nói.

Bạn nên làm gì với những dữ liệu như thế? Đừng ép một đường thẳng lên chúng rồi in độ dốc ra. Hãy nói rằng chúng cong, cho người khác xem, và đi tìm lí do.

::: check chk:qch-read-the-slope
@fig:qch-check-slope cho thấy sự phát sáng của một chất màu tự nghĩ ra với một đối tác.

1. $K_\mathrm{SV}$ lớn bao nhiêu?
2. Ở nồng độ nào còn lại một nửa sự phát sáng?
3. Ở 12 mmol/L còn lại phần nào của sự phát sáng?
4. Một học sinh vẽ $F/F_0$ chứ không vẽ $F_0/F$, rồi thử một đường thẳng. Học sinh ấy sẽ thấy gì?
:::

::: figure fig:qch-check-slope {fig=p9-06-check-read-the-slope width=0.9}
Cho @chk:qch-read-the-slope. Các điểm là tự nghĩ ra.
:::
