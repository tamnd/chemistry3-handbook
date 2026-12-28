---
title: Bao nhiêu mạch đang sống?
source: content/M1-polymer-chemistry/07-joining-by-chains/02-how-many-are-alive.md
source_hash: 3dab4bfa
translator: agent:vi-2026-12
reviewed_by: ""
---

Các gốc tự do ra đời liên tục, và chúng chết liên tục. Lúc này có bao nhiêu gốc? Bạn không thấy được chúng, và không cân được chúng. Nhưng bạn đếm được chúng, bằng một ý và một căn bậc hai.

## Một bồn tắm có vòi {#sec:rdc-bath}

::: figure fig:rdc-bath {fig=m1-07-bath-with-a-tap width=1}
Các gốc đang sống như nước trong bồn. Vòi là chất khơi mào. Khi mực nước cao gấp đôi, lỗ thoát chảy mạnh gấp bốn, vì các gốc tự do ra đi từng đôi.
:::

Hãy mở vòi trên một cái bồn không (@fig:rdc-bath). Lúc đầu mực nước dâng lên. Mực nước càng cao thì lỗ thoát chảy càng mạnh. Chẳng bao lâu, nước ra nhiều bằng nước vào, và từ đó mực nước đứng yên, dù lúc nào cũng có nước chảy qua. Đó là [[steady-state-approximation|phép gần đúng trạng thái dừng]] của @def:nev-steady-state.

Lỗ thoát của chúng ta hơi lạ. Một gốc tự do chỉ chết cùng với một gốc thứ hai. Vậy nếu số gốc tăng gấp đôi thì mỗi gốc gặp bạn thường xuyên gấp đôi, mà số gốc có thể gặp nhau cũng gấp đôi. Dòng ở lỗ thoát tỉ lệ với *bình phương* của mực nước.

::: derivation der:rdc-living-radicals (Các mạch đang sống) {lean="none: trạng thái dừng là một phép gần đúng, và phần đại số chỉ có hai dòng"}
*Chúng ta giả sử.* Số mạch đang sống không thay đổi. Một hằng số của bước kết thúc dùng được cho các mạch có mọi độ dài.

*Số lần ra đời bằng số cái chết:*
$$ 2 e k_\mathrm{d} [\mathrm{I}] = 2 k_\mathrm{t} [\mathrm{M}\bullet]^2 . $$

*Giải ra mực nước:*
$$ [\mathrm{M}\bullet] = \sqrt{\frac{e k_\mathrm{d} [\mathrm{I}]}{k_\mathrm{t}}} . $$ {#eq:rdc-living}
:::

Trong đó không có monomer. Một bình nhiều monomer và một bình ít monomer có cùng số mạch đang sống, nếu mọi thứ khác như nhau.

## Các con số cho một cái bình ấm {#sec:rdc-numbers}

Bây giờ đến các hằng số. Năm 2024, Alghamdi và Russell đo xem bốn monomer nối nhanh chừng nào trong một dung dịch loãng [@alghamdi2024]. Ba trong số đó đi cùng chúng ta qua cả chương.

| Ở 60 °C | $k_\mathrm{p}$, L/(mol s) | $k_\mathrm{t}$, L/(mol s) |
| --- | --- | --- |
| styrene | 341 | $3{,}95 \times 10^{8}$ |
| methyl methacrylate | 834 | $9{,}64 \times 10^{7}$ |
| dodecyl methacrylate | 1281 | $1{,}98 \times 10^{7}$ |

Chất thứ ba là một methacrylate có cái đuôi mười hai nguyên tử carbon. (Nó gây kích ứng da và mắt, và rất độc cho sinh vật dưới nước [@pubchem2026].) Trong mọi lần chạy, dung dịch có 0,67 mol/L monomer và 0,05 mol/L AIBN. Hai con số này thuộc về phép đo, và chúng ta đưa chúng nguyên như thế vào các phép tính. Với AIBN ở 60 °C, ta có $k_\mathrm{d} = \qty{1.10e-5}{1/s}$ và $e = 0{,}64$.

Có một lời cảnh báo đi kèm bảng này. Bài báo *đo* xem monomer mất đi nhanh chừng nào. Nó lấy $k_\mathrm{p}$ và $k_\mathrm{d}$ từ các phép đo của người khác, rồi *tính* $k_\mathrm{t}$ từ cả ba. Vậy nếu bạn ghép các hằng số lại và được đúng tốc độ đo được thì bạn đã kiểm tra phép tính của mình chứ không phải kiểm tra lí thuyết.

::: example ex:rdc-living-radicals (Các mạch đang sống trong một giọt)
*Chúng ta muốn biết.* Trong bình đựng styrene có bao nhiêu mạch đang sống?

*Số lần ra đời.* $2ek_\mathrm{d}[\mathrm{I}] = 2 \times 0{,}64 \times 1{,}10 \times 10^{-5} \times 0{,}05 = \qty{7.0e-7}{mol/(L s)}$.

*Mực nước.*
$$ [\mathrm{M}\bullet] = \sqrt{\frac{\qty{0.64}{} \times \qty{1.10e-5}{} \times \qty{0.05}{}}{\qty{3.95e8}{}}} = \qty{3.0e-8}{mol/L} . $$

*Trong một mililít*, đó là $3{,}0 \times 10^{-11}$ mol, tức là $1{,}8 \times 10^{13}$ mạch đang sống. Mười tám triệu triệu nghe như một đám đông.

*Nhìn lại.* Cũng mililít ấy có $4{,}0 \times 10^{20}$ phân tử styrene. Vậy cứ 22 triệu monomer mới có một mạch đang sống. Với methyl methacrylate, mực nước là $6{,}0 \times 10^{-8}$ mol/L, cao gấp đôi, vì $k_\mathrm{t}$ của nó nhỏ hơn bốn lần.
:::

::: figure fig:rdc-few {fig=m1-07-a-few-among-many width=1}
Những gì có trong một microlít của bình đựng styrene, một khối lập phương cạnh 1 mm. Trên trục, mỗi vạch gấp vạch trước mười lần. Tính từ các hằng số của bài báo.
:::

Một trong hai mươi hai triệu. Nếu mỗi monomer là một người thì trong một nước hai mươi hai triệu dân chỉ có *một* cái máy đang chạy, và mọi người đều chờ trước cái máy ấy. Đó là câu trả lời cho nửa sau của câu hỏi. Chất lỏng biến đổi chậm vì hầu như không ai làm việc.

## Bao lâu thì mực nước đứng yên? {#sec:rdc-how-soon}

Trạng thái dừng là một giả thiết, và ta nên hỏi khi nào nó đúng. Cái bồn đầy lên mất bao lâu?

::: figure fig:rdc-level {fig=m1-07-growth-to-the-level width=1}
Các mạch đang sống trong nửa giây đầu sau khi chất khơi mào ấm lên, tính bằng phần của mực cuối cùng. Kết quả tính cho ba monomer.
:::

@fig:rdc-level có câu trả lời. Sau 0,11 s, bình đựng styrene đã đạt 99 phần trăm mực của nó. Với dodecyl methacrylate thì mất nửa giây. So với số giờ mà phản ứng cần, như thế chẳng là gì. Vậy ta được phép quên giây đầu tiên.

Phía cuối thì khác. AIBN bị dùng hết dần, một nửa trong 17,5 giờ, và mực nước hạ theo nó. Trong một giờ chỉ mất 4 phần trăm AIBN. Với những phép tính cho một giờ, chúng ta coi nó không đổi. Với những phép tính cho một ngày thì không được phép.

::: derivation der:rdc-rate (Tốc độ) {lean="none: tích của hai kết quả ở trên"}
Gần như toàn bộ monomer đi vào sự lớn lên, và chỉ một phần nhỏ đi vào bước khởi đầu. Vậy monomer mất đi với tốc độ
$$ r = k_\mathrm{p} [\mathrm{M}] [\mathrm{M}\bullet] = k_\mathrm{p} [\mathrm{M}] \sqrt{\frac{e k_\mathrm{d} [\mathrm{I}]}{k_\mathrm{t}}} . $$ {#eq:rdc-rate}
:::

Khi mực nước không đổi, monomer giảm như trong một phản ứng bậc nhất (P4, Chương 2). Hằng số của nó là $k_\mathrm{p}[\mathrm{M}\bullet]$.

::: example ex:rdc-half-of-the-monomer (Một nửa monomer)
*Styrene.* $k_\mathrm{p}[\mathrm{M}\bullet] = 341 \times 2{,}98 \times 10^{-8} = \qty{1.02e-5}{1/s}$. Vậy một nửa mất đi sau $0{,}693/(1{,}02 \times 10^{-5})$ s, tức là 18,9 h, nếu lượng AIBN vẫn như lúc đầu.

*Methyl methacrylate.* $834 \times 6{,}04 \times 10^{-8} = \qty{5.04e-5}{1/s}$, và 3,8 h.

*Sau một giờ*, 3,6 phần trăm styrene và 17 phần trăm methyl methacrylate đã nối vào mạch.

*Nhìn lại.* 18,9 h dài hơn 17,5 h, là thời gian để mất một nửa AIBN. Vậy con số thứ nhất đẹp quá mức. Với lượng AIBN giảm dần, một nửa styrene cần khoảng 24 h.
:::

::: check chk:rdc-how-many-alive (Ai đang sống ở đây?)
::: figure fig:rdc-check-alive {fig=m1-07-check-how-many-alive width=0.8}
Mực của các mạch đang sống trong ba bình có cùng một monomer. Các con số do chúng tôi đặt ra.
:::

1. @fig:rdc-check-alive cho thấy ba bình A, B và C. A và B có cùng mực cuối cùng. Giữa chúng có gì khác nhau, và cái gì phải như nhau?
2. C chỉ có một nửa mực của A. Nó có bao nhiêu chất khơi mào, nếu mọi thứ khác đều như ở A?
3. Có người cho thêm dung môi, nên mọi nồng độ giảm còn một nửa. Điều gì xảy ra với *nồng độ* của các mạch đang sống?
:::
