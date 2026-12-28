---
title: Một mẻ nóng chảy
source: content/E4-geochemistry/05-trace-elements/03-one-batch.md
source_hash: bde5ac3d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở độ sâu chừng bốn mươi kilômét, một khối đá của lớp manti bắt đầu nóng chảy. Một ít chất lỏng nằm giữa các hạt. Nó nằm đó một thời gian, rồi tất cả cùng đi lên một lượt. Nó mang theo những gì?

## Một phép cân bằng là đủ {#sec:ppm-one-balance}

Lấy một kilôgam đá. Hàm lượng nguyên tố vết trong đá là $C_0$. Phần $F$ nóng chảy, còn phần $1-F$ vẫn là tinh thể. Không có gì mất đi, nên nguyên tố vết của đá bằng phần trong khối nóng chảy cộng với phần trong tinh thể:
$$ C_0 = F\,C + (1-F)\,C_\mathrm{s} . $$ {#eq:ppm-balance}
Tinh thể luôn chạm vào khối nóng chảy, nên $C_\mathrm{s} = D\,C$. Thay vào, và chỉ còn một ẩn số.

::: law law:ppm-batch (Một mẻ nóng chảy) {concept=batch-melting evidence=lab:ppm-fit-the-basalt lean="none: hai dòng đại số từ phép cân bằng, đã làm trong bài"}
Khi **nóng chảy theo mẻ**, khối nóng chảy ở lại với các tinh thể của nó cho đến khi phần $F$ đã lỏng, rồi rời đi một lượt. Khi ấy khối nóng chảy có
$$ C = \frac{C_0}{D + F\,(1-D)} , $$ {#eq:ppm-batch}
và tinh thể giữ lại
$$ C_\mathrm{s} = D\,C . $$ {#eq:ppm-residue}
Ở đây $D$ là hệ số tính cho cả hòn đá, với những tinh thể vẫn còn lại.
:::

Ở hai đầu, công thức nói gì? Khi cả hòn đá đã lỏng, $F = 1$ và khối nóng chảy có $C_0$. Phải thế thôi, vì nó *chính là* hòn đá. Khi mới có giọt đầu tiên, $F = 0$ và khối nóng chảy có $C_0/D$. Đó là mức cao nhất mà khối nóng chảy đạt được. Không nguyên tố vết nào giàu lên quá $1/D$ lần.

::: example ex:ppm-first-drop (Giọt đầu tiên)
*Câu hỏi.* Một nguyên tố vết có $D = 0{,}01$. Khối nóng chảy giàu nó gấp bao nhiêu lần hòn đá khi $F$ bằng 0, 1, 5 và 20 phần trăm?

*Tính.* Chia cho $C_0$ rồi thay số. Với một phần trăm:
$$ \frac{C}{C_0} = \frac{1}{\qty{0.01}{} + \qty{0.01}{}\times\qty{0.99}{}} = \frac{1}{\qty{0.0199}{}} = 50 . $$
Tương tự, bạn được 100 cho giọt đầu tiên, 17 ở năm phần trăm và 4,8 ở hai mươi phần trăm.

*Kiểm tra.* Ở 20 phần trăm, với $D$ gần bằng không, một phần năm hòn đá giữ toàn bộ nguyên tố vết. Vậy khối nóng chảy phải giàu gần gấp năm lần. Kết quả là 4,8, và phần còn thiếu vẫn ở trong tinh thể.

*Điều này có nghĩa gì?* Từ giọt đầu tiên đến một phần trăm, một nửa sự giàu có đã mất rồi. Phần nóng chảy nhỏ để lại dấu vết mạnh, phần nóng chảy lớn để lại dấu vết yếu.
:::

Bây giờ hãy xem lời dự đoán của bạn ở đầu chương. Nguyên tố ấy không tìm được chỗ nào cả, vậy $D = 0$, và @eq:ppm-batch trở thành $C/C_0 = 1/F$. Khi một phần trăm đã lỏng, khối nóng chảy giàu gấp *một trăm lần*. Nếu bạn đã đoán hai lần hoặc mười lần, hãy nghĩ thế này: tất cả những người đang ở trong một trăm căn phòng phải dọn vào một phòng.

::: figure fig:ppm-one-element-one-batch {fig=e4-05-one-element-one-batch width=1 interactive=one-element-one-batch}
Hai trăm nguyên tử của một nguyên tố vết trong một kilôgam đá. Với $D = 0{,}1$ và một phần mười hòn đá đã nóng chảy, 105 nguyên tử nằm trong khối nóng chảy. Đó là một phần mười khối lượng mà giữ hơn một nửa nguyên tố vết. Tính bằng @eq:ppm-batch.
:::

Hãy kéo phần nóng chảy trong @fig:ppm-one-element-one-batch, hoặc hình dung trong đầu. Càng nhiều đá nóng chảy thì càng nhiều nguyên tử sang chất lỏng, nhưng chất lỏng lớn lên nhanh hơn số hàng nó chở. Vì thế số nguyên tử trong khối nóng chảy tăng, còn *hàm lượng* của nó giảm. Đó là hai câu hỏi khác nhau, và người ta hay lẫn chúng.

::: figure fig:ppm-enrichment-against-share {fig=e4-05-enrichment-against-share width=1 interactive=enrichment-against-share}
Một mẻ giàu đến đâu? Mỗi đường ứng với một $D$. Ở đầu bên trái, đường đứng tại $1/D$, còn ở đầu bên phải, mọi đường gặp nhau tại 1. Tính bằng @eq:ppm-batch.
:::

@fig:ppm-enrichment-against-share còn nói một điều nữa. Hãy tìm chỗ mỗi đường bắt đầu quay xuống. Khi $F$ còn nhỏ hơn $D$ rất nhiều, đường nằm ngang, và tinh thể quyết định. Khi $F$ lớn hơn $D$ rất nhiều, đường đi theo $1/F$, và phần nóng chảy quyết định. Vậy một nguyên tố chỉ cho bạn biết $F$ khi $D$ của nó nhỏ hơn $F$. Cerium với 0,021 lên tiếng từ vài phần trăm. Ytterbium với 0,127 im lặng cho đến khi phần nóng chảy vượt mười phần trăm.

::: misconception mis:ppm-melt-is-the-rock (Khối nóng chảy có thành phần của hòn đá)
*"Dung nham là đá nóng chảy, vậy nó có thành phần của đá."* Điều này đúng với nước đá và với kim loại tinh khiết, còn với đá thì gần như không bao giờ. Đá nóng chảy từng phần, và phần ấy không phải là một mẫu công bằng. Ở @sec:ppm-one-balance, giọt đầu tiên giàu nguyên tố vết gấp một trăm lần hòn đá. Các nguyên tố chính lệch ít hơn, nhưng cũng lệch (@sec:fdr-which-way). Khối nóng chảy chỉ có thành phần của hòn đá khi tất cả đã lỏng.
:::

## Đá manti và khối nóng chảy của nó {#sec:ppm-seven-percent}

Bây giờ ta cần một $C_0$. Trước đó lớp manti có hàm lượng bao nhiêu? Không ai lấy được một mẩu đá ở nơi basalt sinh ra. Ta bắt đầu từ chondrite và nghĩ xem Trái Đất đã mất những gì. Nước, carbon và phần lớn lưu huỳnh của chondrite không có trong đá của Trái Đất, còn sắt của nó đã vào lõi (@def:wtc-bulk-silicate-earth). Không thứ nào trong số đó mang đất hiếm theo. Vậy phần còn lại giàu đất hiếm hơn. Ta lấy 2,7 lần chondrite cho tất cả các nguyên tố đất hiếm. *Con số này là do chúng tôi chọn.* Ở @sec:ppm-one-that-fits, ta sẽ thử xem kết quả phụ thuộc vào nó đến đâu.

Đếm theo đơn vị chondrite thì dễ. Hòn đá có 2,7 nghĩa là có gấp 2,7 lần chondrite.

::: example ex:ppm-seven-percent (Bảy phần trăm lớp manti nóng chảy)
*Câu hỏi.* Hòn đá ở @ex:ppm-bulk-d có cerium và ytterbium gấp 2,7 lần chondrite. Bảy phần trăm của nó nóng chảy trong một mẻ. Khối nóng chảy và tinh thể có bao nhiêu?

*Tính.* Với cerium, $D = 0{,}0212$ và
$$ C = \frac{\qty{2.7}{}}{\qty{0.0212}{} + \qty{0.07}{}\times\qty{0.9788}{}} = \frac{\qty{2.7}{}}{\qty{0.0897}{}} = \qty{30.1}{} , $$
$$ C_\mathrm{s} = \qty{0.0212}{}\times\qty{30.1}{} = \qty{0.64}{} . $$
Với ytterbium, $D = 0{,}1272$, và cũng các bước ấy cho 14,3 trong khối nóng chảy và 1,82 trong tinh thể.

*Kiểm tra.* Sổ phải khớp: $0{,}07\times30{,}1 + 0{,}93\times0{,}64 = 2{,}11 + 0{,}60 = 2{,}7$. Khớp.

*Điều này có nghĩa gì?* Mẩu basalt ở đầu chương có 36 và 14. Ta đã đến gần, mà chỉ cần hai giả định: một loại đá và một phần nóng chảy. So với chondrite, khối nóng chảy giàu cerium gấp đôi ytterbium, dù hòn đá có hai thứ bằng nhau.
:::

Còn phần đá ở lại thì sao? Nó đã mất hơn ba phần tư lượng cerium và hơn một phần ba lượng ytterbium một chút. Trông nó vẫn như trước, một hòn đá màu lục gồm olivine và pyroxene. Nhưng các nguyên tố vết của nó mang dấu ngược với khối nóng chảy. Nếu gặp một hòn đá như thế, bạn biết rằng đã có một khối nóng chảy rời khỏi nó.

::: figure fig:ppm-what-the-crystals-keep {fig=e4-05-what-the-crystals-keep width=1}
Một hòn đá thành hai. Khối nóng chảy nằm trên mức ban đầu, tinh thể nằm dưới, và cả hai kể cùng một câu chuyện từ hai phía. Mô hình với 7 phần trăm nóng chảy, tính bằng @eq:ppm-batch và @eq:ppm-residue.
:::

## Từng giọt một {#sec:ppm-drop-by-drop}

Bức tranh một mẻ có một giả định: khối nóng chảy chịu đợi. Nếu giọt nào vừa có đã chạy đi ngay thì sao? Khi ấy giọt thứ hai gặp những tinh thể đã nghèo đi, và giọt thứ ba gặp tinh thể còn nghèo hơn nữa.

::: figure fig:ppm-drop-by-drop {fig=e4-05-drop-by-drop width=1}
Hai cách ra đi. Bên trái, khối nóng chảy đợi rồi đi thành một mẻ. Bên phải, mỗi giọt đi một mình, và giọt sau tìm được ít hơn giọt trước. Các con số ứng với $D = 0{,}1$, tính bằng @eq:ppm-batch và @eq:ppm-fractional.
:::

> **Dành cho bạn đọc biết giải tích.** Một lượng đá nhỏ $\mathrm{d}F$ nóng chảy và lấy đi $C\,\mathrm{d}F$ nguyên tố vết từ những tinh thể có $C_\mathrm{s} = DC$. Phép cân bằng là $\mathrm{d}\big[(1-F)\,C_\mathrm{s}\big] = -C\,\mathrm{d}F$. Nghiệm của nó là công thức dưới đây. Bạn vẫn dùng được công thức mà không cần dòng này.

$$ C = \frac{C_0}{D}\,(1-F)^{\,1/D-1} . $$ {#eq:ppm-fractional}

Đó là hàm lượng của giọt *đang* rời đi. Với $D = 0{,}1$, giọt đầu tiên có gấp 10 lần hòn đá, như trước. Khi 10 phần trăm đã đi, giọt kế tiếp có 3,9, và ở 20 phần trăm nó có 1,3. Nếu gom mọi giọt vào một chỗ rồi khuấy lên, bạn được
$$ \bar C = \frac{C_0}{F}\,\Big[1-(1-F)^{1/D}\Big] . $$ {#eq:ppm-collected}

::: figure fig:ppm-first-drop-last-drop {fig=e4-05-first-drop-last-drop width=1}
Cùng một nguyên tố vết, $D = 0{,}1$, trong ba chất lỏng: một mẻ, giọt đang rời đi, và mọi giọt gộp lại. Đường thứ nhất và đường cuối luôn ở gần nhau. Riêng từng giọt thì tụt về không. Số tính ra.
:::

::: example ex:ppm-batch-or-drop (Với basalt của ta thì có khác không?)
*Câu hỏi.* Ở 7 phần trăm, hòn đá của ta cho bao nhiêu cerium, một lần tính theo mẻ và một lần gộp mọi giọt?

*Tính.* Một mẻ có 30,1. Với các giọt, $1/D = 1/0{,}0212 = 47{,}2$ và $0{,}93^{47{,}2} = 0{,}033$, vậy
$$ \bar C = \frac{\qty{2.7}{}}{\qty{0.07}{}}\,(1-\qty{0.033}{}) = \qty{37.3}{} . $$

*Kiểm tra.* Nếu toàn bộ cerium ở trong khối nóng chảy, nó sẽ có $2{,}7/0{,}07 = 38{,}6$. Cả hai số đều thấp hơn, và phải như thế.

*Điều này có nghĩa gì?* Hai bức tranh chênh nhau một phần tư. Với ytterbium, chúng cho 14,3 và 16,8, chênh nhau một phần sáu. Với chất lỏng gom lại, chọn bức tranh nào cũng không khác mấy. Với *phần đá còn lại* thì khác nhiều: nếu từng giọt ra đi, tinh thể chỉ giữ cerium bằng 0,09 lần chondrite, chứ không phải 0,64.
:::

Trong Trái Đất, bức tranh nào đúng? Không bức nào đúng hẳn. Chỉ cần vài phần trăm là chất nóng chảy đã len được giữa các hạt, nên nó không đợi lâu. Nhưng trên đường đi lên, các giọt lại chạm vào những tinh thể mới và lập lại cân bằng với chúng. Arth viết rằng nhiều người coi việc những giọt tí hon lần lượt rời đi từng giọt một là khó xảy ra về mặt vật lí [@arth1976]. Những người đã đo hai mẩu basalt của ta mô tả loại đá như 556-2-1 bằng các mẻ, với 8 đến 18 phần trăm nóng chảy [@hertogen1985]. Ta dùng một mẻ, và nói rõ rằng đó là một mô hình.

Thêm một điều cần nói thẳng. $D$ của ta đứng yên trong khi đá nóng chảy. Điều đó chỉ đúng khi các khoáng vật nóng chảy đúng theo tỉ lệ của chúng trong đá. Trong đá thật, diopside đi trước, và mang theo những chỗ dành cho đất hiếm. Với vài phần trăm nóng chảy, sai số nhỏ. Trên 20 phần trăm thì phải dùng công thức cẩn thận hơn.

::: figure fig:ppm-check-which-curve {fig=e4-05-check-which-curve width=1}
Ba đường cong, $A$, $B$ và $C$. Chúng thuộc về kali, ytterbium và strontium trong một loại đá nhiều plagioclase, nhưng không theo thứ tự đó. Đường nào của ai?
:::

::: check chk:ppm-one-batch
1. Ghi tên cho các đường cong của @fig:ppm-check-which-curve. Trong đá manti của ta, kali có $D = 0{,}009$. Trong loại đá có plagioclase, strontium có $D = 1{,}1$.
2. Một nguyên tố vết có $D = 1$. Với mỗi $F$, @eq:ppm-batch cho gì, và vì sao phải như thế?
3. Một khối nóng chảy có hàm lượng gấp 40 lần hòn đá, với một nguyên tố có $D = 0{,}005$. Phần nào đã nóng chảy, nếu tính theo một mẻ?
4. Có người nói: "Ở 20 phần trăm, trong khối nóng chảy có nhiều cerium hơn ở 2 phần trăm." Đúng hay sai? Câu trả lời tuỳ vào một từ.
:::
