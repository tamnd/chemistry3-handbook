---
title: Ba cách để có một khoảng cách
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/03-three-ways-to-a-gap.md
source_hash: 50fdac75
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai pic chạm vào nhau. Sếp muốn chúng tách ra trước ngày mai. Ta làm được gì?

## Một con số cho khoảng cách {#sec:clm-gap-number}

Trước hết ta phải nói được một khoảng cách tốt đến đâu. Một phút có nhiều không? Còn tuỳ vào các pic. Giữa hai cây kim, đó là một thung lũng rộng. Giữa hai ngọn đồi rộng ba phút, nó chẳng là gì cả.

::: definition def:clm-resolution (Độ phân giải của hai pic) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ phân giải của hai pic** là khoảng cách giữa hai thời gian của chúng, chia cho trung bình của hai bề rộng ở chân:
$$ R_\mathrm{s} = \frac{2\,(t_2 - t_1)}{w_1 + w_2} . $$ {#eq:clm-gap}
:::

::: figure fig:clm-gap {fig=a3-09-gap-and-resolution width=1}
Hai ngọn đồi bằng nhau với độ phân giải 0,75; 1,0 và 1,5.
:::

Các con số trong @fig:clm-gap có nghĩa gì với công việc của bạn? Hãy cắt thung lũng giữa hai ngọn đồi bằng nhau ở chính giữa. Với $R_\mathrm{s} = 1{,}0$, mỗi nửa mất 2,3 phần trăm sang láng giềng. Với 1,5 thì chỉ còn 0,13 phần trăm, và phần lớn mọi người hài lòng. Với 0,75 thì mất gần 7 phần trăm, và thung lũng giữa hai ngọn đồi không còn sâu nữa. Những con số này đúng cho hai ngọn đồi cùng cỡ. Một pic nhỏ đứng cạnh một pic lớn cần nhiều chỗ hơn.

::: figure fig:clm-gap-machine {fig=a3-09-three-ways-to-a-gap width=1 interactive=gap-machine}
Một cặp pic và kết quả của ba cách chữa, theo một mô hình. Trong bản trên mạng, bạn tự chọn số đĩa và thời gian của pic thứ hai.
:::

Cặp pic ở hàng trên cùng của @fig:clm-gap-machine ra ở 2,5 và 2,6 phút, còn cái gợn của $t_0$ đứng ở 1,5. Với 10 000 đĩa, mỗi pic rộng khoảng 0,10 phút ở chân, nên $R_\mathrm{s} = 0{,}98$. Bây giờ bạn có ba cách để chọn.

## Cách thứ nhất: ống dài hơn {#sec:clm-longer}

Ống dài hơn thì có nhiều đĩa hơn. Đó chẳng phải là điều ta muốn sao?

::: law law:clm-root-of-length (Căn bậc hai của chiều dài) {evidence=lab:clm-coins-down-plates lean="none: suy ra từ các bước bằng nhau và độc lập, xem phần suy dẫn bên dưới"}
Trong một cột dài hơn cùng loại, với cùng một dòng chảy, khoảng cách giữa hai pic tỉ lệ với chiều dài $L$, còn bề rộng của chúng tỉ lệ với $\sqrt{L}$. Vậy
$$ R_\mathrm{s} \propto \sqrt{L} . $$ {#eq:clm-root}
:::

::: derivation der:clm-root-of-length (Vì sao là căn bậc hai) {lean="none: tổng của các bước bằng nhau và độc lập"}
Hãy coi một ống dài $2L$ là hai ống dài $L$ nối đuôi nhau. Một chất cần $t_\mathrm{R}$ cho ống thứ nhất và lại $t_\mathrm{R}$ cho ống thứ hai. Vậy mọi thời gian đều tăng gấp đôi, và khoảng cách $t_2 - t_1$ cũng thế.

May rủi của một phân tử trong ống thứ nhất không cho biết gì về may rủi của nó trong ống thứ hai. Với những phần độc lập, *bình phương* của các độ phân tán cộng lại. Vậy $\sigma^2$ tăng gấp đôi, và $\sigma$ tăng $\sqrt{2}$ lần. Bề rộng $w = 4\sigma$ cũng tăng như thế. Trong @eq:clm-gap, phần trên có hệ số 2 và phần dưới có hệ số $\sqrt{2}$, nên $R_\mathrm{s}$ tăng $2/\sqrt{2} = \sqrt{2}$ lần. Với $m$ ống, các hệ số là $m$, $\sqrt{m}$ và $m/\sqrt{m} = \sqrt{m}$.
:::

::: figure fig:clm-twice {fig=a3-09-twice-as-long width=1 interactive=stretch-the-tube}
Khoảng cách và bề rộng theo chiều dài của cột. Khoảng cách tăng theo một đường thẳng, còn bề rộng tăng theo căn bậc hai. Trong bản trên mạng, bạn kéo dài cái ống và xem phải trả giá thế nào.
:::

::: example ex:clm-twice-as-long (Câu trả lời cho phần dự đoán)
*Hai pic có $R_\mathrm{s} = 1{,}0$ trong một ống dài 150 mm. Áp suất là 120 bar, và pic thứ hai ra ở phút thứ 6. Bạn nối thêm một ống cùng loại vào sau ống thứ nhất và giữ nguyên dòng chảy. Bạn được gì, và phải trả giá gì?*

*Lời giải.* $R_\mathrm{s}$ thành $\sqrt{2} \times 1{,}0 = 1{,}41$. Pic thứ hai ra ở phút thứ 12. Chất lỏng phải bị đẩy qua lớp bột dài gấp đôi, nên bơm cần 240 bar.

*Kiểm tra.* Khoảng cách tăng gấp đôi, còn bề rộng gấp 1,41 lần: $2/1{,}41 = 1{,}41$.
:::

Vậy trong phần dự đoán, câu A là đúng. Hai pic quả có xa nhau hơn, và trong lúc đó chúng cũng rộng ra. Bạn còn phải trả giá hai lần, bằng thời gian và bằng áp suất. Muốn khoảng cách tốt gấp đôi, bạn cần *bốn* ống.

Với chất khí thì ống dài rẻ hơn, vì thổi qua một ống mảnh và rỗng rất dễ. Vì thế cột cho chất khí dài hàng chục mét, còn cột cho chất lỏng chỉ dài bằng bàn tay (@sec:clm-who-flies).

## Cách thứ hai: hoá học khác {#sec:clm-another-chemistry}

Trong Chương 8, muối trong nước và loại chất lỏng đều có tiếng nói về từng vết. Ở đây cũng vậy. Một chất nhồi khác hoặc một hỗn hợp chất lỏng khác giữ một trong hai chất tốt hơn trước, còn chất kia thì hầu như không. *Khoảng cách* tăng, và các bề rộng vẫn như cũ.

::: example ex:clm-choice-pays (Một phút đáng giá bao nhiêu)
*Một cột có 10 000 đĩa. Hai pic ra ở 10,0 và 10,5 phút. Chúng tách nhau tốt đến đâu? Với một chất nhồi khác, pic thứ hai ra ở 11,0 phút, còn số đĩa vẫn thế. Điều đó đem lại gì? Nếu giữ hai thời gian cũ, bạn cần bao nhiêu đĩa để được như vậy?*

*Lời giải.* Theo @eq:clm-plates, bề rộng ở chân là $4\,t_\mathrm{R}/\sqrt{N}$, tức là 0,04 của thời gian. Các bề rộng là 0,40 và 0,42 phút, và $R_\mathrm{s} = 2 \times 0{,}5/0{,}82 = 1{,}22$. Với chất nhồi mới, chúng là 0,40 và 0,44, và $R_\mathrm{s} = 2 \times 1{,}0/0{,}84 = 2{,}38$.

Với hai thời gian cũ, độ phân giải phải tăng $2{,}38/1{,}22 = 1{,}95$ lần. Số đĩa tăng theo bình phương của hệ số ấy, nên cần $1{,}95^2 \times 10\,000$, tức là khoảng 38 000.

*Kiểm tra.* Một ống có 38 000 đĩa thì dài gấp 3,8 lần. Lượt chạy mất 40 phút thay vì 11.
:::

Một thay đổi nhỏ về việc chất nào bám chặt hơn đã đáng giá bằng một ống dài gần gấp bốn. Cái khó là không ai tính trước được điều ấy cho tốt khi chưa làm thí nghiệm. Ống dài hơn là món lời chắc chắn nhưng nhỏ. Hoá học khác là một lần đánh cược, và nó còn có thể làm hai pic đổi chỗ cho nhau.

## Cách thứ ba: kiên nhẫn hơn {#sec:clm-patience}

Ta cũng có thể khiến *mọi* chất ngồi lại lâu hơn, chẳng hạn bằng một dung môi rửa giải ít hợp với chúng hơn. Hãy nhớ lại hàng cốc. Hai màu tách nhau rất kém khi cả hai cùng chạy với mép trước. Khi chúng ngồi khoảng một nửa thời gian, sự khác nhau giữa chúng mới lộ ra.

Ở hàng cuối của @fig:clm-gap-machine, cả hai chất bị giữ lâu gấp ba so với hàng đầu. Cái gợn vẫn ở 1,5, còn hai pic dời đến 4,5 và 4,8 phút. Bây giờ các bề rộng là 0,180 và 0,192, và $R_\mathrm{s}$ đã đi từ 0,98 lên 1,61. Như thế là rẻ. Nhưng nếu giữ chúng lâu gấp tám, hai pic ra ở 9,5 và 10,3 phút với $R_\mathrm{s} = 2{,}02$. Thời gian đã hơn gấp đôi mà chỉ mua thêm được một phần tư. Kiên nhẫn lúc đầu thì lời, về sau thì lỗ.

| Cách | Điều gì thay đổi | Phải trả giá gì | Được gì trong mô hình của chúng tôi |
| ------------ | --------------- | --------------- | ------------ |
| ống dài gấp 4 | nhiều đĩa hơn | thời gian và áp suất gấp 4 | 0,98 thành 1,96 |
| hoá học khác | khoảng cách | phải thử nhiều lần, không có gì hứa trước | 0,98 thành 1,92 |
| kiên nhẫn hơn | cả hai chất bị giữ lâu hơn | thời gian gấp 1,8 | 0,98 thành 1,61 |

Bạn sẽ chọn cách nào? Phần lớn mọi người thử kiên nhẫn trước, nếu cặp pic đứng sát sau $t_0$. Rồi họ thử hoá học khác. Ống dài để sau cùng.

::: figure fig:clm-check-change {fig=a3-09-check-what-to-change width=1}
Một cặp pic tách kém trong hai cột, theo một mô hình. Dùng cho @chk:clm-change.
:::

::: check chk:clm-change
1. Trong cột A của @fig:clm-check-change, cặp pic đứng sát sau $t_0$. Trong cột B, nó ra muộn. Với mỗi cột, hãy chọn cách chữa mà bạn sẽ thử đầu tiên.
2. Hai pic ở 6,0 và 6,6 phút rộng 0,30 và 0,34 phút ở chân. Tính $R_\mathrm{s}$.
3. Bạn có $R_\mathrm{s} = 0{,}75$ và muốn có 1,5 bằng một ống dài hơn cùng loại. Ống phải dài bao nhiêu, và lượt chạy mất bao lâu?
4. Một người bạn nói: "Ống dài gấp đôi thì chúng phải xa nhau gấp đôi." Bạn ấy đúng theo nghĩa nào?
:::
