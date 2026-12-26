---
title: Bài tập
source: content/B1-biochemistry/09-inhibitors/exercises.md
source_hash: 69326ded
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần một bảng số. Ba sao có thể mất cả một buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính. Trong một phép ước lượng, hơn kém ba lần đã là kết quả tốt. Những số ghi là tự đặt ra thì được đặt ra cho trang này. Tất cả đều là việc làm trên giấy.

Đây là lịch sử và hoá học. Những câu hỏi về thuốc là để hỏi bác sĩ hoặc dược sĩ.

## Những bước đầu tiên

::: exercise exr:inh-apparent-km {level=1 kind=computation}
Một enzyme có $K_\mathrm{M}$ = 2,0 mmol/L và $r_\mathrm{max}$ = 90 µmol/(L min). Trong ống còn có 1,5 mmol/L chất ức chế "I". Nó ngồi cùng chỗ với cơ chất và có $K_\mathrm{I}$ = 0,5 mmol/L. (Tự đặt ra.)

- *(a)* $K_\mathrm{M}$ biểu kiến lớn bao nhiêu?
- *(b)* Ở 8 mmol/L cơ chất, enzyme nhanh bao nhiêu khi không có I và khi có I?
- *(c)* Bao nhiêu cơ chất thì đưa tốc độ trở lại giá trị khi không có I?
- *(d)* Giả sử I ngồi ở một chỗ khác, với cùng $K_\mathrm{I}$ ấy. Bây giờ ở 8 mmol/L enzyme nhanh bao nhiêu?
:::

::: figure fig:inh-problem-unknown {fig=b1-09-problem-unknown-brake width=0.97}
*Bên trái,* cho @exr:inh-kind-from-curves: một enzyme không có phanh (màu xám) và có ba cái phanh *P*, *Q* và *R*. *Bên phải,* cho @exr:inh-unknown-brake: năm tốc độ khi không có phanh (vòng tròn rỗng) và năm tốc độ khi có phanh (chấm đặc). Mọi con số đều tự đặt ra.
:::

::: exercise exr:inh-kind-from-curves {level=1 kind=data}
Hãy nhìn bên trái của @fig:inh-problem-unknown.

- *(a)* Với mỗi đường trong bốn đường cong, đọc tốc độ cao nhất và lượng cơ chất ở một nửa tốc độ ấy. Một bảng hai cột là đủ.
- *(b)* Mỗi cái phanh trong ba cái ngồi ở đâu? Hai cái thì dễ. Với cái thứ ba, hãy nhìn @fig:inh-other-place.
- *(c)* Khi có ít cơ chất, enzyme hầu như không nhận ra cái phanh nào trong ba cái?
:::

::: exercise exr:inh-arrows {level=1 kind=context views=true}
Nhóm acetyl nằm trên oxygen của serine. Bây giờ giả sử có một phân tử nước đến được chỗ nó. Ở một enzyme khác, chymotrypsin, chuyện này xảy ra suốt.

- *(a)* Che @fig:inh-acetyl lại và vẽ bước đầu tiên theo trí nhớ, có các mũi tên. Ở hình giữa, carbon của nhóm C=O có mấy bạn cặp?
- *(b)* Vẽ cũng hai bước ấy với nước ở chỗ của serine. Phân tử nào rời đi, và sau đó serine là gì?
- *(c)* Có người đã đặt một cái dấu lên CH₃ của nhóm acetyl. Cái dấu ở đâu trước khi nước đến, và bây giờ nó ở đâu?
- *(d)* Sau khi aspirin tự do đã được rửa đi, một người có ống nghiệm và đồng hồ sẽ thấy gì?
:::

::: exercise exr:inh-at-km {level=1 kind=computation}
Cơ chất ở mức $K_\mathrm{M}$. Với 3 mmol/L một chất ức chế, tốc độ giảm còn một nửa so với trước. (Tự đặt ra.)

- *(a)* $K_\mathrm{I}$ là bao nhiêu nếu cái phanh ngồi ở chỗ của cơ chất?
- *(b)* Nó là bao nhiêu nếu cái phanh ngồi ở một chỗ khác?
- *(c)* Bạn được làm thêm một ống, với cơ chất nhiều gấp mười lần và cùng lượng phanh ấy. Theo bạn, trong mỗi trường hợp tốc độ là bao nhiêu phần của tốc độ cao nhất?
:::

## Hai ý cùng một lúc

::: exercise exr:inh-ki-four-curves {level=2 kind=data}
Một enzyme, một chất ức chế với bốn lượng, năm lượng cơ chất. Các tốc độ tính bằng µmol/(L min) (tính ra từ những số tự đặt ra).

| Cơ chất, mmol/L | 1 | 3 | 6 | 12 | 30 |
| ------------------ | ---- | ---- | ---- | ---- | ---- |
| không có chất ức chế | 12,5 | 25,0 | 33,3 | 40,0 | 45,5 |
| có 2 mmol/L | 9,6 | 20,8 | 29,4 | 37,0 | 43,9 |
| có 5 mmol/L | 7,1 | 16,7 | 25,0 | 33,3 | 41,7 |
| có 10 mmol/L | 5,0 | 12,5 | 20,0 | 28,6 | 38,5 |

- *(a)* Ở dòng đầu, tốc độ cao nhất là 50. Hãy tìm $K_\mathrm{M}$ ở đó.
- *(b)* Đây có phải là cái phanh ngồi cùng chỗ không? Hãy thử điều đó ở đầu bên phải, và bằng một tốc độ ở mỗi dòng.
- *(c)* Tìm $K_\mathrm{M}$ biểu kiến cho mỗi lượng chất ức chế, rồi vẽ đường thẳng của @fig:inh-line.
- *(d)* Đọc $K_\mathrm{I}$ trên đường thẳng của bạn.
:::

::: exercise exr:inh-unknown-brake {level=2 kind=data}
Hãy nhìn bên phải của @fig:inh-problem-unknown. Đây là các con số. Ở dòng thứ hai có 3,0 mmol/L cái phanh (tự đặt ra, mỗi tốc độ có một sai số nhỏ).

| Cơ chất, mmol/L | 1 | 2 | 5 | 10 | 20 |
| ------------------------------ | ---- | ---- | ---- | ---- | ---- |
| Tốc độ khi không có phanh, µmol/(L min) | 4,1 | 6,6 | 11,0 | 14,4 | 16,6 |
| Tốc độ khi có phanh, µmol/(L min) | 1,6 | 2,7 | 4,5 | 5,6 | 6,7 |

- *(a)* Chia mỗi tốc độ khi không có phanh cho tốc độ khi có phanh. Năm con số ấy có trật tự nào không?
- *(b)* Cái phanh ngồi ở đâu? Nêu lí do bằng một câu, rồi tính $K_\mathrm{I}$.
- *(c)* Mọi tốc độ đều được đo năm phút sau khi thêm cái phanh. Có thể nào đây là cái phanh tạo liên kết không? Hai ống nào làm thêm sẽ cho bạn biết?
:::

::: exercise exr:inh-ripe-fruit {level=2 kind=computation}
Quả chín cũng có invertase. Trong dịch của một tế bào có 100 mmol/L sucrose, 300 mmol/L glucose và 300 mmol/L fructose. (Tự đặt ra. Hãy lấy các hằng số của nấm men: $K_\mathrm{M}$ = 16,7, và $K_\mathrm{I}$ = 91 cho glucose và 58,8 cho fructose, tất cả tính bằng mmol/L. Enzyme của quả thì có các hằng số khác.)

- *(a)* Viết định luật cho cùng một chỗ khi có *hai* chất ức chế cùng lúc. Trong ngoặc có gì?
- *(b)* Enzyme đạt bao nhiêu phần của tốc độ cao nhất? Nếu không có hai sản phẩm thì là bao nhiêu?
- *(c)* Trong ba loại đường, loại nào giữ nhiều túi nhất? Hãy cho bốn phần, kể cả các túi trống.
:::

::: exercise exr:inh-after-a-week {level=2 kind=computation}
Mọi tế bào của một loại đã mất một enzyme vì một chất ức chế tạo liên kết. Chất ức chế không còn nữa. Các tế bào này không có nhân. (Tự đặt ra.)

- *(a)* Mỗi ngày 12 phần trăm của tất cả tế bào được thay, rút ngẫu nhiên. Sau 7 ngày, bao nhiêu phần tế bào có enzyme? Sau bao nhiêu ngày thì là một nửa?
- *(b)* Bây giờ mỗi tế bào sống đúng 9 ngày, và tế bào già nhất đi trước. Sau 7 ngày, bao nhiêu phần có enzyme?
- *(c)* Bạn chỉ đo được phần ấy vào một ngày duy nhất. Ngày nào phân biệt hai hình ảnh rõ nhất?
- *(d)* Ở loại tế bào thứ ba thì có nhân, và tế bào làm mới một nửa số enzyme của nó trong 6 giờ. Bây giờ tuổi của các tế bào có quan trọng không?
:::

::: exercise exr:inh-copied-part {level=2 kind=context views=true}
Sucrose là một glucose và một fructose, nối với nhau bằng một oxygen. Túi của invertase có chỗ cho cả hai nửa.

- *(a)* Vẽ cái túi như hai chỗ lõm cạnh nhau. Đặt sucrose vào hình thứ nhất, một glucose vào hình thứ hai và một fructose vào hình thứ ba. Mỗi sản phẩm bắt chước phần nào của cơ chất?
- *(b)* Mỗi hình vẽ có nghĩa gì đối với một sucrose đến trước cửa?
- *(c)* Định luật của chương này nói rằng trong túi có glucose *hoặc* fructose. Hình vẽ của bạn thì có chỗ cho cả hai cùng lúc. Hãy viết tổng của mọi trạng thái, có thêm trạng thái này, nếu hai chất không làm phiền nhau.
- *(d)* Lấy ít cơ chất, để các túi trống được đếm như trong $1 + [\mathrm{G}]/K_\mathrm{I} + [\mathrm{F}]/K_\mathrm{I}'$. Mỗi chất 83,3 mmol/L thì làm enzyme chậm đi bao nhiêu lần, khi có trạng thái thêm ấy và khi không có? Bạn sẽ làm ống nào?
:::

::: exercise exr:inh-one-atom {level=2 kind=context views=true}
**Đổi một nguyên tử.** Serine và alanine khác nhau một nguyên tử oxygen: CH₂OH và CH₃. Hãy nghĩ đến một cyclooxygenase có alanine ở vị trí 530. (Đây là một thay đổi trên giấy.)

- *(a)* Vẽ đầu của cả hai mạch bên cạnh một phân tử aspirin. Mũi tên đầu tiên thiếu gì?
- *(b)* Aspirin có còn ngồi xuống trong kênh được không? Bây giờ nó thuộc loại nào trong ba loại của @fig:inh-three-kinds?
- *(c)* Vẽ phác tốc độ theo thời gian cho cả hai enzyme. Aspirin đến lúc bắt đầu và được rửa đi sau 20 phút.
- *(d)* Có người làm cùng thay đổi ấy ở chymotrypsin, tại serine nhận mảnh của cơ chất. Vì sao ở đó kết quả tệ hơn nhiều cho chính enzyme?
:::

::: exercise exr:inh-two-reasons {level=2 kind=computation}
Một lần đo chậm dần vì cơ chất ít đi *và* vì sản phẩm là một cái phanh. Lấy $[\mathrm{S}]_0$ = 40 mmol/L, $K_\mathrm{M}$ = 10 mmol/L, $r_\mathrm{max}$ = 2,0 mmol/(L min) và $a$ = 0,1 L/mmol cho một sản phẩm ngồi cùng chỗ. (Tự đặt ra.)

- *(a)* Tính tốc độ khi đã sinh ra 0, 10, 20 và 30 mmol/L sản phẩm, trước hết như thể sản phẩm không làm gì, rồi với cái phanh.
- *(b)* Từ 0 đến 30 mmol/L, tốc độ giảm bao nhiêu lần? Hãy tách nó thành hai thừa số, mỗi lí do một thừa số.
- *(c)* Làm như thế cho một sản phẩm ngồi ở một chỗ khác, với cùng $a$. Loại nào trong hai loại cho tốc độ thấp hơn, và ở đâu trong lần đo thì chỗ khác nhau, tính bằng số lần, là lớn nhất?
- *(d)* Bạn chỉ thấy lần đo. Bạn làm cách nào để biết mỗi lí do góp bao nhiêu?
:::

## Việc của cả một buổi tối

::: exercise exr:inh-general {level=3 kind=derivation}
Một cái phanh có thể ngồi cạnh một túi đầy và cạnh một túi trống, mà không dễ như nhau. Gọi $K_\mathrm{I}$ là hằng số của nó trên enzyme có túi trống, và $K_\mathrm{I}'$ trên enzyme đang giữ cơ chất. Enzyme nào mang phanh thì không làm việc.

- *(a)* Vẽ bốn trạng thái. Đếm các phần, rồi suy ra
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{K_\mathrm{M}\left(1 + [\mathrm{I}]/K_\mathrm{I}\right) + [\mathrm{S}]\left(1 + [\mathrm{I}]/K_\mathrm{I}'\right)}. $$
- *(b)* Những giá trị nào của hai hằng số cho ba trường hợp của chương này?
- *(c)* Chứng tỏ rằng $K_\mathrm{M}$ biểu kiến chỉ giữ nguyên khi hai hằng số bằng nhau.
- *(d)* Với cái phanh chỉ vừa khi ở cạnh một cơ chất, chứng tỏ rằng cả hai con số của định luật giảm cùng một số lần. Khi có ít cơ chất, bạn thấy gì?
- *(e)* Lấy $K_\mathrm{I}$ = 2, $K_\mathrm{I}'$ = 6 và $[\mathrm{I}]$ = 6 mmol/L. Hai con số của định luật thay đổi ra sao?
:::

::: exercise exr:inh-shield {level=3 kind=derivation}
Một chất ức chế tự đặt ra "I" tạo liên kết, và nó chỉ làm được thế trong một túi *trống*. Ở đó hằng số tốc độ của việc mất enzyme là $k$ = 0,1 mỗi phút.

- *(a)* Cơ chất ở mức $s$ lần $K_\mathrm{M}$. Chứng tỏ rằng enzyme mất đi với hằng số $k/(1 + s)$.
- *(b)* Chu kì bán huỷ của việc mất enzyme là bao nhiêu khi không có cơ chất, và khi $s = 4$?
- *(c)* Sau 20 phút, trong mỗi trường hợp còn bao nhiêu phần enzyme làm việc?
- *(d)* Một người bạn chỉ thêm cơ chất sau 20 phút. Khi đó enzyme nhanh bao nhiêu, tính theo phần của $r_\mathrm{max}$? So với ống có cơ chất ngay từ đầu.
- *(e)* Những người của năm 1975 học được gì khi cơ chất tự nhiên làm chậm việc nhận cái dấu (@sec:inh-washing)?
:::

::: exercise exr:inh-jam-pot {level=3 kind=estimation}
**Có bao nhiêu?** Một cái lọ đựng 240 g sucrose và nước vừa đủ để thể tích là 0,3 L. Có người thêm một chút invertase. Hãy lấy các con số của năm 1913 cho nó: $K_\mathrm{M}$ = 16,4 mmol/L và $a$ = 0,028 L/mmol.

- *(a)* Trước hết hãy đoán. Enzyme chậm dần trong lúc glucose và fructose chất đống lên. Khi nó đã giảm xuống một nửa tốc độ cao nhất, cứ mỗi phân tử sucrose còn lại thì có bao nhiêu phân tử của hai sản phẩm? Một, năm, hay năm mươi?
- *(b)* Lúc bắt đầu có bao nhiêu mmol/L sucrose? Gấp bao nhiêu lần $K_\mathrm{M}$?
- *(c)* Khi tốc độ bằng một nửa $r_\mathrm{max}$, bao nhiêu sucrose đã bị cắt? Hãy tính con số của câu *(a)*.
- *(d)* Trong nước đường đơn giản không có phanh, còn lại bao nhiêu sucrose khi tốc độ đã giảm còn một nửa?
- *(e)* Hai tác giả tin định luật của mình đến khoảng 0,4 mol/L sucrose. Điều đó làm gì với câu trả lời của bạn?
:::

::: exercise exr:inh-ring-opener {level=3 kind=estimation}
Một số vi khuẩn có một enzyme coi penicillin là *cơ chất* của nó. Nó mở vòng bốn cạnh, và nước mang sản phẩm đi. Giả sử một lượng penicillin tác động lên bức tường chừng nào còn hơn một phần tám của lúc đầu. Không có enzyme này, chu kì bán huỷ của penicillin trong nước là 60 phút; có enzyme thì là 10 phút. (Mọi con số đều tự đặt ra.)

- *(a)* Vẽ phác cả hai đường cong. Trong mỗi trường hợp, tác động lên bức tường chấm dứt khi nào?
- *(b)* Sau một giờ, trong mỗi trường hợp còn lại bao nhiêu phần?
- *(c)* Enzyme này cũng tạo liên kết với penicillin bằng một serine, giống như enzyme của bức tường. Sau đó thì có gì khác? Hãy dùng những từ của @sec:inh-ring.
- *(d)* Nói cho đúng, khi nào ta được phép nói đến *chu kì bán huỷ* của một cơ chất của enzyme? Hãy dùng @eq:mmk-law.

Có ai cần dùng kháng sinh hay không, và dùng bao lâu, là câu hỏi dành cho bác sĩ. Không đường cong nào trên trang này trả lời được câu ấy.
:::
