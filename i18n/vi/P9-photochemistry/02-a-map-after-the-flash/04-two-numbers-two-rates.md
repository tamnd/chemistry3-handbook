---
title: Hai con số, hai tốc độ
source: content/P9-photochemistry/02-a-map-after-the-flash/04-two-numbers-two-rates.md
source_hash: 9d99e0a6
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mục trước ta biết các tốc độ và tính ra hiệu suất. Phòng thí nghiệm đi theo chiều ngược lại. Nó đo được một hiệu suất và đo được một thời gian sống. Không ai nhìn vào một phân tử mà đọc ra được một hằng số tốc độ.

May thay, hai con số là đủ cho hai hằng số tốc độ. Hãy bỏ mọi lối không có ánh sáng vào một giỏ và gọi hằng số tốc độ của nó là $k_\mathrm{nr}$, viết tắt từ tiếng Anh "not radiative", không bức xạ. Với chất màu của chúng ta, đó là $k_\mathrm{nr} = k_\mathrm{ic} + k_\mathrm{isc}$.

::: derivation der:jab-natural (Hai tốc độ từ một hiệu suất và một thời gian sống) {lean="none: một tích và một hiệu"}
**Ta muốn gì.** $k_\mathrm{f}$ và $k_\mathrm{nr}$ từ $\Phi_\mathrm{f}$ và $\tau$ đã đo.

**Bước 1.** Theo @eq:jab-shares, hiệu suất là $\Phi_\mathrm{f} = k_\mathrm{f}/(k_\mathrm{f} + k_\mathrm{nr})$. Theo @eq:jab-decay, mẫu số là $1/\tau$. Vậy $\Phi_\mathrm{f} = k_\mathrm{f}\,\tau$, và
$$ k_\mathrm{f} = \frac{\Phi_\mathrm{f}}{\tau} . $$ {#eq:jab-natural}

**Bước 2.** Các phần cộng lại bằng 1. Vậy phần tối là $1 - \Phi_\mathrm{f}$, và cũng theo cách ấy
$$ k_\mathrm{nr} = \frac{1 - \Phi_\mathrm{f}}{\tau} . $$ {#eq:jab-dark}

**Kiểm tra.** Cộng hai số lại. Hiệu suất mất đi, và $k_\mathrm{f} + k_\mathrm{nr} = 1/\tau$.
:::

::: figure fig:jab-two-to-two {fig=p9-02-from-two-to-two width=1}
Hai con số đo được đi vào, và hai hằng số tốc độ đi ra.
:::

::: example ex:jab-quinine (Ánh sáng của nước tonic)
*Câu hỏi.* Quinine là chất đắng của nước tonic. Trong acid loãng, với ánh sáng 347,5 nm, hiệu suất của nó là 0,546 và thời gian sống là 19,2 ns [@velapoldi1980]. Nó phát sáng nhanh đến đâu, và mất năng lượng nhanh đến đâu?

*Tính.*

$$ k_\mathrm{f} = \frac{\qty{0.546}{}}{\qty{19.2}{} \times 10^{-9}\ \mathrm{s}} = \qty{2.84}{} \times 10^{7}\ \mathrm{s^{-1}}, \qquad k_\mathrm{nr} = \frac{\qty{0.454}{}}{\qty{19.2}{} \times 10^{-9}\ \mathrm{s}} = \qty{2.36}{} \times 10^{7}\ \mathrm{s^{-1}} . $$

*Kiểm tra.* Hai số gần như bằng nhau, vậy khoảng một nửa số phân tử phải phát sáng. Đúng là thế. Còn nếu quinine chỉ có thể phát sáng thì nó sống bao lâu? Khi ấy $\tau$ sẽ là $1/k_\mathrm{f} = 35{,}2$ ns.
:::

Thời gian cuối cùng này có tên. Đó là *thời gian sống tự nhiên*, $\tau_\mathrm{n} = 1/k_\mathrm{f}$. Trong cốc, trung bình không phân tử nào sống lâu đến thế, vì các lối khác cũng mở. Đó là thời gian thuộc về ánh sáng. Thời gian đo được luôn ngắn hơn: $\tau = \Phi_\mathrm{f}\,\tau_\mathrm{n}$.

## Năm phân tử {#sec:jab-five-molecules}

Bảng dưới đây có năm chất phát sáng. Mọi thứ cho đến thời gian sống đều được đo. Hai cột cuối được tính từ hiệu suất và thời gian sống.

| Phân tử | Nhận nhiều nhất ở, phát nhiều nhất ở, nm | $\varepsilon$, L/(mol cm) | $\Phi_\mathrm{f}$ | $\tau$, ns | $k_\mathrm{f}$, s⁻¹ | $k_\mathrm{nr}$, s⁻¹ |
| --- | --- | --- | --- | --- | --- | --- |
| Quinine trong acid | 347,5; 450 | không dùng ở đây | 0,546 | 19,2 | 2,84 × 10⁷ | 2,36 × 10⁷ |
| EGFP | 488; 507 | 55 900 | 0,60 | 2,6 | 2,3 × 10⁸ | 1,5 × 10⁸ |
| mTurquoise2 | 434; 474 | 30 000 | 0,93 | 4,0 | 2,3 × 10⁸ | 1,8 × 10⁷ |
| mVenus | 515; 527 | 104 000 | 0,64 | 2,7 | 2,4 × 10⁸ | 1,3 × 10⁸ |
| [Ru(bpy)₃]²⁺ trong nước | 452; 620 | 14 600 | 0,028 | 650 | 4,3 × 10⁴ | 1,5 × 10⁶ |

(Quinine lấy từ bản báo cáo về một chất chuẩn [@velapoldi1980], ba protein lấy từ một cơ sở dữ liệu mở về các protein phát sáng [@fpbaseegfp2026; @fpbasemturquoise2026; @fpbasemvenus2026], và phức chất ruthenium lấy từ [@wikipediarubpy2026]. Ở những chỗ ấy, hiệu suất của các protein và của phức chất không ghi kèm bước sóng.)

EGFP, mTurquoise2 và mVenus là các protein. Tổ tiên của chúng đến từ một con sứa, và các nhà sinh học gắn chúng vào những protein khác để xem những protein ấy đi đâu trong tế bào. Chất cuối cùng là một ion kim loại với ba phân tử hữu cơ phẳng quanh nó.

::: example ex:jab-two-proteins (Trong hai protein, cái nào phát sáng nhanh hơn?)
*Câu hỏi.* mTurquoise2 có hiệu suất 0,93, còn EGFP có 0,60. mTurquoise2 có phát sáng nhanh hơn không?

*Đoán trước đã.* Nó cho nhiều ánh sáng hơn, nên người ta sẽ nói là có.

*Tính.* Dùng @eq:jab-natural hai lần: $0{,}93/(4{,}0\ \mathrm{ns}) = 2{,}3 \times 10^{8}\ \mathrm{s^{-1}}$ và $0{,}60/(2{,}6\ \mathrm{ns}) = 2{,}3 \times 10^{8}\ \mathrm{s^{-1}}$. Hai bên nhanh *bằng nhau*. Bây giờ đến phía tối: $0{,}07/(4{,}0\ \mathrm{ns}) = 1{,}8 \times 10^{7}$ và $0{,}40/(2{,}6\ \mathrm{ns}) = 1{,}5 \times 10^{8}\ \mathrm{s^{-1}}$.

*Kiểm tra.* mTurquoise2 không phát sáng giỏi hơn. Nó *mất* ít hơn khoảng chín lần. Một nhà hoá học muốn có một protein sáng hơn học được từ đây phải làm việc ở chỗ nào: không phải ở ánh sáng, mà ở cái lỗ trong xô. (Con số 9 chỉ là gần đúng. Phần tối 0,07 chỉ có một chữ số, và nếu nó là 0,08 thì hệ số sẽ là 8.)
:::

::: figure fig:jab-same-speed {fig=p9-02-same-speed-other-loss width=1}
Hai protein cạnh nhau, theo các con số của bảng. Các thanh cho ánh sáng bằng nhau. Các thanh cho sự mất thì không.
:::

::: example ex:jab-ruthenium (Một thứ ánh sáng đỏ chậm chạp)
*Câu hỏi.* Phức chất ruthenium phát sáng trong 650 ns, lâu gấp 250 lần EGFP. Nó có phải là một ngọn đèn mạnh không?

*Tính.* $k_\mathrm{f} = 0{,}028/(650 \times 10^{-9}\ \mathrm{s}) = 4{,}3 \times 10^{4}\ \mathrm{s^{-1}}$. Như thế là chậm hơn EGFP khoảng 5000 lần. Sự mất là $0{,}972/(650 \times 10^{-9}\ \mathrm{s}) = 1{,}5 \times 10^{6}\ \mathrm{s^{-1}}$, nhanh gấp 35 lần ánh sáng.

*Kiểm tra.* Đó là một ngọn đèn yếu. Nó sống lâu vì *cả hai* lối đều chậm, và ánh sáng là lối chậm hơn. Sự phát sáng của nó phải lật một spin, và Chương 4 nói điều này tốn bao nhiêu. Với hoá học, đời sống dài ấy là một món quà: trong 650 ns, một phân tử kích thích gặp nhiều phân tử khác, và Chương 8 sống nhờ điều đó.
:::

## Sáng và lâu là hai chuyện {#sec:jab-bright-and-long}

::: figure fig:jab-plane {fig=p9-02-table-b-as-a-plane width=1}
Năm chất trên một mặt phẳng. Càng sang phải, ánh sáng càng nhanh, và càng lên cao, sự mất càng nhanh. Cả hai trục chia theo luỹ thừa của mười. Trên một đường xiên, hiệu suất như nhau.
:::

@fig:jab-plane là cách tốt nhất để nhìn một cái bảng như thế. Hãy đi dọc theo một đường xiên: hiệu suất giữ nguyên, nhưng thời gian sống thay đổi nhiều luỹ thừa của mười. Hãy đi ngang qua các đường: hiệu suất thay đổi. Về hiệu suất, quinine nằm gần EGFP, 0,55 và 0,60, còn cả hai lối của nó đều chậm hơn khoảng bảy lần.

::: misconception mis:jab-long-is-bright (Phân tử có thời gian sống dài hơn thì phát sáng mạnh hơn)
*Vì sao người ta nghĩ vậy.* Với *một* chất thì điều đó thường đúng. Hãy bỏ đi một lối mất năng lượng: thời gian sống và hiệu suất cùng tăng, $\Phi_\mathrm{f} = k_\mathrm{f}\,\tau$. Cái sai là so sánh hai chất khác nhau.

*Sai ở đâu* (@sec:jab-bright-and-long). Phức chất ruthenium sống lâu gấp 160 lần mTurquoise2, thế mà trong một trăm phân tử kích thích chỉ có 3 phân tử cho ánh sáng, so với 93.

*Một phép thử.* Hãy hỏi cả $k_\mathrm{f}$. Chỉ khi nó như nhau ở cả hai chất thì đời sống dài hơn mới có nghĩa là hiệu suất cao hơn. EGFP, mVenus và mTurquoise2 là một trường hợp như thế.
:::

Trước khi bạn dùng @eq:jab-natural, có một điều phải đúng, và người ta dễ quên nó. Mỗi photon được nhận phải đưa phân tử của nó đến trạng thái phát sáng. Nếu một nửa số phân tử rời đi từ S₂ theo một lối khác, hiệu suất còn một nửa, nhưng thời gian sống của S₁ không nhận ra điều đó. Khi ấy $\Phi_\mathrm{f}/\tau$ quá nhỏ.

Có một cái bẫy thứ hai. Hiệu suất và thời gian sống thường đến từ hai bài báo khác nhau, với hai dung dịch khác nhau. Khi ấy bạn chia một con số của cốc này cho một con số của cốc khác. Hàng của ruthenium có thể là một trường hợp như thế. Hiệu suất của nó thuộc về nước có không khí bên trong, còn trang ấy không nói lúc đo thời gian sống thì trong nước có không khí hay không. Quinine cũng là một trường hợp. Bản báo cáo ghi hiệu suất của nó cho sulfuric acid 0,5 mol/L, còn một trong các bảng của báo cáo ghi thời gian sống cho một acid loãng hơn mười lần. Ở đây điều đó ít tai hại. Một bảng khác của chính báo cáo ấy có cả hai con số cho cùng một acid với 1 mol/L H⁺, 0,55 và 20,2 ns, và hai hằng số tốc độ chỉ nhỏ đi khoảng một phần hai mươi [@velapoldi1980]. Cách đây hai mục nữa, bạn sẽ thấy hai thời gian sống của quinine hoàn toàn không khớp với nhau.

::: check chk:jab-which-dye
@fig:jab-check-dyes có hai chất màu, A và B, với các thanh cho ánh sáng và cho sự mất.

1. Chất nào có hiệu suất cao hơn?
2. Chất nào phát sáng nhanh hơn?
3. Chất nào sống lâu hơn?
:::

::: figure fig:jab-check-dyes {fig=p9-02-check-which-dye width=0.95}
Cho @chk:jab-which-dye. Hai chất màu tự nghĩ ra. Các hằng số tốc độ ghi trên trục.
:::
