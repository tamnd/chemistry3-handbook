---
title: Hai con số nói gì
source: content/B1-biochemistry/08-michaelis-menten-kinetics/03-what-the-two-numbers-say.md
source_hash: 88900a09
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có hai con số, 16,4 mmol/L và 0,764 mmol/(L min). Chúng có lớn không? Invertase có phải là một enzyme nhanh không? Bảng số năm 1913 không trả lời được, và lí do của điều ấy đáng để xem.

## Bao nhiêu lượt trong một giây {#sec:mmk-acts}

Tốc độ cao nhất tuỳ thuộc vào việc trong ống có bao nhiêu enzyme. Lấy gấp đôi thì $r_\mathrm{max}$ lớn gấp đôi. Vậy đó là con số về cái *ống*. Muốn có một con số về *enzyme*, bạn phải chia cho lượng enzyme.

::: definition def:mmk-turnover-number (Số vòng xúc tác) {lean="none: một định nghĩa"}
**Số vòng xúc tác** $k_\mathrm{cat}$ là số phân tử cơ chất mà một cái túi biến thành sản phẩm trong một giây khi nó luôn đầy:
$$ k_\mathrm{cat} = \frac{r_\mathrm{max}}{[\mathrm{E}]_0}. $$ {#eq:mmk-turnover}
:::

Đơn vị của nó là 1/s, và $1/k_\mathrm{cat}$ là thời gian của một lượt. Năm 1913, không ai biết trong nhúm men ấy có bao nhiêu phân tử enzyme. Vì vậy bảng số cũ cho $K_\mathrm{M}$ mà không cho $k_\mathrm{cat}$.

::: example ex:mmk-turnover (Từ một tốc độ đến một thời gian)
Một dung dịch chứa 0,50 µmol/L của một enzyme có một túi. Tốc độ cao nhất của nó là 0,30 mmol/(L min). (Cả hai số đều tự đặt ra.) Một lượt mất bao lâu?

*Lời giải.* Trước hết là đơn vị: 0,30 mmol/(L min) là 300 µmol/L trong 60 s, tức 5,0 µmol/(L s). Khi đó
$$ k_\mathrm{cat} = \frac{\qty{5.0}{\micro mol/(L s)}}{\qty{0.50}{\micro mol/L}} = \qty{10}{1/s}, $$
và một lượt mất 0,1 s.

*Kiểm tra.* Trong một giây, một lít làm ra 5 µmol sản phẩm và có 0,5 µmol túi. Mười lượt cho mỗi túi. Khớp.
:::

Bây giờ thì so sánh được. @fig:mmk-acts cho thấy các enzyme cách nhau xa đến đâu. Một lượt của chymotrypsin trên một chất thử nào đó mất bảy giây. Carbonic anhydrase, thứ biến CO₂ trong máu bạn thành hydrogencarbonate rồi biến ngược lại, làm 400 000 lượt trong *một* giây [@wikipediamichaelismenten2026]. Còn enzyme bình thường? Trong một bộ sưu tập lớn, một nửa số enzyme làm chưa đến khoảng mười lượt trong một giây, một nửa kia làm nhiều hơn [@milo2015e]. Những enzyme nổi tiếng trong sách là những kẻ giữ kỉ lục.

::: figure fig:mmk-acts {fig=b1-08-acts-in-a-second width=0.97}
Số lượt trong một giây khi túi luôn đầy, trên thang luỹ thừa của mười. Một thanh là một khoảng giá trị, và một chấm đen là giá trị ở giữa của một bộ sưu tập lớn. Các giá trị tuỳ thuộc vào cơ chất, pH và nhiệt độ [@wikipediamichaelismenten2026; @milo2015e; @switala2002].
:::

## Bao nhiêu cuộc gặp có kết quả? {#sec:mmk-meeting}

Thế còn ở đầu loãng, nơi các túi trống và enzyme làm việc với độ dốc $r_\mathrm{max}/K_\mathrm{M}$? Hãy đưa @eq:mmk-turnover vào @eq:mmk-low-end:
$$ r = \frac{k_\mathrm{cat}}{K_\mathrm{M}}\,[\mathrm{E}]_0\,[\mathrm{S}] \qquad \text{khi } [\mathrm{S}] \ll K_\mathrm{M}. $$ {#eq:mmk-thin}

Cái này trông như tốc độ của một cuộc gặp giữa hai phân tử, E và S, với $k_\mathrm{cat}/K_\mathrm{M}$ là hằng số tốc độ. Và đúng là như thế. Hãy thay $K_\mathrm{M}$ bằng những gì tạo ra nó:
$$ \frac{k_\mathrm{cat}}{K_\mathrm{M}} = k_1 \times \frac{k_\mathrm{cat}}{k_{-1} + k_\mathrm{cat}}. $$ {#eq:mmk-share-of-meetings}
Thừa số thứ nhất cho biết cơ chất tìm được túi thường xuyên đến đâu. Thừa số thứ hai cho biết phần khách nào đi ra dưới dạng sản phẩm. Những khách khác đến sao thì đi vậy.

Vậy là có một cái trần. Dù *mọi* vị khách đều thành sản phẩm, $k_\mathrm{cat}/K_\mathrm{M}$ cũng không thể lớn hơn $k_1$, và $k_1$ không thể lớn hơn số cuộc gặp trong nước. Với một phân tử nhỏ và một protein, đó là khoảng $10^9$ L/(mol s) [@milo2015e]. @fig:mmk-speed-limit cho thấy sáu enzyme với đường giới hạn ấy ở phía trên.

::: figure fig:mmk-speed-limit {fig=b1-08-speed-limit width=0.97}
Hai hằng số của sáu enzyme, $K_\mathrm{M}$ sang phải và $k_\mathrm{cat}$ lên trên, cả hai theo luỹ thừa của mười [@wikipediamichaelismenten2026]. Dọc theo một đường xiên thì $k_\mathrm{cat}/K_\mathrm{M}$ như nhau. Ở góc tô màu, một enzyme sẽ phải làm nhiều lượt hơn số lần nó gặp cơ chất.
:::

| Enzyme (cơ chất khác nhau) | $K_\mathrm{M}$, mol/L | $k_\mathrm{cat}$, 1/s | $k_\mathrm{cat}/K_\mathrm{M}$, L/(mol s) |
| ------------------- | ------------ | ------------ | ------------ |
| chymotrypsin | $1{,}5 \times 10^{-2}$ | 0,14 | 9,3 |
| pepsin | $3{,}0 \times 10^{-4}$ | 0,50 | $1{,}7 \times 10^3$ |
| một enzyme gắn hàng lên tRNA | $9{,}0 \times 10^{-4}$ | 7,6 | $8{,}4 \times 10^3$ |
| ribonuclease | $7{,}9 \times 10^{-3}$ | 790 | $1{,}0 \times 10^5$ |
| carbonic anhydrase | $2{,}6 \times 10^{-2}$ | 400 000 | $1{,}5 \times 10^7$ |
| fumarase | $5{,}0 \times 10^{-6}$ | 800 | $1{,}6 \times 10^8$ |

Table: Hai hằng số và tỉ số của chúng cho sáu enzyme, lấy từ một bộ sưu tập [@wikipediamichaelismenten2026]. Chúng tôi chưa mở các bài báo đứng sau nó.

Hãy so hai dòng cuối. Khi cả hai đều đầy, trong một giây carbonic anhydrase làm nhiều lượt gấp 500 lần fumarase. Trong một dung dịch loãng thì fumarase lại hơn, gấp mười lần, vì túi của nó giữ được gần như mọi vị khách. *Trong hai enzyme, enzyme nào nhanh hơn? Câu hỏi ấy chưa có câu trả lời, chừng nào bạn chưa nói có bao nhiêu cơ chất.*

## Hai cơ chất trong một ống {#sec:mmk-two-substrates}

Một enzyme thường có nhiều lựa chọn. Hai phân tử giống nhau A và B cùng ở trong một thứ nước, và cả hai đều vừa với cái túi. Thứ nào đi trước? Có thể bạn sẽ nhìn $k_\mathrm{cat}$, hoặc nhìn $K_\mathrm{M}$. Cả hai đều không phải.

::: theorem thm:mmk-two-substrates (Lựa chọn giữa hai cơ chất) {lean="none: một phép chia, làm ngay tại đây"}
Một enzyme làm việc trên hai cơ chất A và B tranh nhau cùng một cái túi. Khi đó ở mọi thời điểm
$$ \frac{r_\mathrm{A}}{r_\mathrm{B}} = \frac{(k_\mathrm{cat}/K_\mathrm{M})_\mathrm{A}}{(k_\mathrm{cat}/K_\mathrm{M})_\mathrm{B}} \cdot \frac{[\mathrm{A}]}{[\mathrm{B}]}, $$ {#eq:mmk-choice}
dù các túi gần như trống hay gần như đầy.
:::

::: derivation der:mmk-two-substrates (Vì sao các túi trống triệt tiêu) {lean="none: một phép chia"}
Phép cân bằng của @der:mmk-law đúng cho riêng từng cơ chất. Với A, nó nói rằng số túi đầy là $[\mathrm{E}][\mathrm{A}]/K_\mathrm{M,A}$, trong đó $[\mathrm{E}]$ là số túi trống. Vậy $r_\mathrm{A} = (k_\mathrm{cat}/K_\mathrm{M})_\mathrm{A}[\mathrm{E}][\mathrm{A}]$, và với B cũng thế. Cả hai cơ chất đều lấy từ *cùng những* túi trống ấy. Chia hai tốc độ cho nhau thì $[\mathrm{E}]$ mất đi.
:::

::: example ex:mmk-two-substrates (Thứ nào đi trước?)
Với cơ chất A, tỉ số $k_\mathrm{cat}/K_\mathrm{M}$ là $10^6$ L/(mol s), với B là $10^4$. (Tự đặt ra.) Cả hai đều có 1 mmol/L. Hai tốc độ so với nhau thế nào? Nếu B nhiều gấp 100 lần thì sao?

*Lời giải.* Khi lượng bằng nhau, A đi nhanh gấp 100 lần. Khi B nhiều gấp 100 lần, hai tốc độ bằng nhau.

*Kiểm tra.* Không cần đến riêng một $K_\mathrm{M}$ nào. Trong một dung dịch đặc, B sẽ chiếm một số túi, nhưng nó lấy chúng của A cũng như của B.
:::

::: figure fig:mmk-two-in-one {fig=b1-08-two-substrates-one-seat width=0.97}
Hai cơ chất trong một ống, như trong ví dụ (tính với $K_\mathrm{M}$ = 1 mmol/L và 1000 lượt trong một giây cho A, 0,1 mmol/L và 1 lượt cho B). *Bên trái:* các túi ở một thời điểm. *Bên phải:* phần còn lại của mỗi thứ. Khi A chỉ còn một phần trăm, B mất chưa đến năm phần trăm.
:::

Hãy nhìn các túi trong hình. Ở thời điểm ấy, B ngồi trong mười trên mười hai túi, còn A trong một túi. Ai chỉ đếm chỗ ngồi sẽ đặt cược vào B. Nhưng cái A duy nhất ấy đi ra sau một phần nghìn giây và cái tiếp theo đến, còn mỗi B ở lại cả giây.

Một enzyme "chọn" như thế đấy, dù nó chẳng chọn gì cả. Chỗ ngồi được chiếm một cách ngẫu nhiên, và mỗi lần gặp một túi trống, loại khách này thành sản phẩm thường xuyên hơn loại khách kia. Một tế bào có hàng nghìn chất trong cùng một thứ nước, và tỉ số này giữ cho các phản ứng của chúng khỏi lẫn vào nhau.

::: figure fig:mmk-check-better {fig=b1-08-check-better-enzyme width=0.97}
Cho câu kiểm tra dưới đây. Hai enzyme có lượng bằng nhau và làm việc trên cùng một cơ chất (tự đặt ra).
:::

::: check chk:what-the-two-numbers-say
1. Trong @fig:mmk-check-better, bạn lấy enzyme nào cho một dung dịch loãng, 0,1 mmol/L, và enzyme nào cho 20 mmol/L? Hãy đọc cả hai hằng số từ đồ thị.
2. Một enzyme có $k_\mathrm{cat}$ = 500 1/s. Một lượt mất bao lâu? 1 nmol của nó làm ra được bao nhiêu sản phẩm trong một phút?
3. Một enzyme có $k_\mathrm{cat}/K_\mathrm{M} = 3 \times 10^8$ L/(mol s). Một thay đổi ở cái túi làm $k_\mathrm{cat}$ lớn gấp một trăm lần có giúp gì nó trong một dung dịch loãng không?
4. Vì sao ta không có $k_\mathrm{cat}$ cho invertase của năm 1913?
:::
