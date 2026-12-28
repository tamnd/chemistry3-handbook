---
title: Chất mang ở lại một chỗ
source: content/B2-metabolism-and-bioenergetics/04-electron-carriers/03-the-carrier-that-stays.md
source_hash: b3d8fa8d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một vòng màu vàng nhận một hoặc hai {#sec:nad-flavin}

NAD⁺ có một mặt yếu. Nó nhận một hydride, tức là hai electron trong một lần, hoặc không nhận gì. Và nó đứng cao trên thang, nên một nhiên liệu khởi đầu thấp không làm đầy được nó. Succinate là một nhiên liệu như thế (@ex:nad-succinate). Cho những việc này, tế bào có một vòng khác.

::: definition def:nad-flavin (Flavin) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Flavin** là một chất mang có hệ ba vòng nằm thành một hàng. Nó nhận được một electron hoặc hai. *FAD* và *FMN* là hai flavin của tập này. Chúng có các vòng giống nhau và tay cầm khác nhau, và $\ce{FADH2}$ là dạng đầy của FAD.
:::

Cái tên đến từ một từ Latin có nghĩa là màu vàng. Flavin rỗng có màu vàng, và người ta đã thấy nó trong sữa từ năm 1879, rất lâu trước khi có ai biết nó là gì [@wikipediafad2026]. Flavin đầy thì không màu. Cơ thể bạn làm ra các flavin của mình từ riboflavin, một vitamin màu vàng [@wikipediaflavin2026].

::: figure fig:nad-flavin-states {fig=b2-04-flavin-one-or-two width=1}
Ba trạng thái của flavin. Mỗi mũi tên là một electron và một H⁺. Trạng thái ở giữa có một electron không có bạn, và nó màu đỏ hoặc xanh lam, tuỳ điện tích của nó [@wikipediaflavin2026].
:::

Trạng thái ở giữa trong @fig:nad-flavin-states là thứ mà NADH không có. Một phân tử có một electron lẻ là một gốc tự do, và phần lớn các gốc tự do vồ lấy thứ đầu tiên chúng gặp. Trong flavin, electron lẻ loi ấy trải ra trên cả ba vòng. Nhờ vậy nó đủ yên để đợi một lát.

*Điều ấy có đáng gì không?* Đáng nhiều lắm. Hãy nghĩ đến một cái máy đổi tiền xu. Một bên nhận đồng hai euro, và bên kia nhả ra các đồng một euro. Flavin nhận một hydride từ NADH, hai electron cùng lúc. Rồi nó trao tiếp từng electron một cho những chất mang chỉ giữ được một. Không có cái máy này, hai nửa của chuỗi hô hấp không nói chuyện được với nhau.

## Nó không bao giờ xuống xe {#sec:nad-never-gets-off}

Còn một chỗ khác nữa. NADH là một chất mang biết bơi. Nó được làm đầy ở một enzyme, rời ra, rồi được làm rỗng ở một enzyme khác. Flavin thì ngồi luôn trong enzyme của mình, và ở một số enzyme còn có cả một liên kết giữ nó [@wikipediafad2026]. Electron đến với nó, rồi rời đi cũng từ chỗ ấy.

::: figure fig:nad-two-become-one {fig=b2-04-where-two-become-one width=1 interactive=one-by-one}
Một flavin nằm giữa một chất mang hai electron và một chuỗi những chất mang một electron. Hai electron cùng đến từ NADH. Chúng đi tiếp lần lượt, qua một hàng cụm sắt-lưu huỳnh.
:::

Điều này có một hệ quả cho cái thang. Bậc của NAD⁺ là như nhau với mọi enzyme, vì chất mang này tự do. Flavin thì cảm thấy protein ở quanh nó. Một điện tích dương ở gần vòng làm cho electron được đón mừng hơn, và thế tăng lên. Vậy không có cái gọi là "thế của FAD". Bảng của chúng tôi có −0,22 V, và đó là một ví dụ [@wikipediahalfreactions2026]. Mỗi enzyme có flavin có một bậc riêng, và bậc ấy ở đúng chỗ mà enzyme cần.

::: example ex:nad-which-flavin (Bậc ấy phải ở đâu?)
Một enzyme nhận hai electron từ succinate (+0,03 V) và trao chúng cho ubiquinone (+0,07 V). Flavin của enzyme này đứng được ở đâu trên thang, nếu không bước nào ở giữa được tốn quá 25 kJ/mol?

*Lời giải.* Leo 25 kJ/mol với hai electron là $25/(2 \times 96{,}485) = 0{,}13$ V. Từ succinate, ta được leo chừng ấy, lên đến $0{,}03 - 0{,}13 = -0{,}10$ V. Từ flavin đến ubiquinone, ta lại được leo chừng ấy nữa, nên flavin đứng được xuống thấp đến $0{,}07 + 0{,}13 = +0{,}20$ V. Bậc của nó nằm giữa −0,10 V và +0,20 V.

*Kiểm tra.* Số −0,22 V của bảng nằm hẳn ra ngoài. Một flavin có con số ấy sẽ cần 48 kJ/mol để succinate làm đầy nó. Vậy enzyme này phải giữ flavin của mình sao cho nó nhận electron hăng hái hơn. Có đúng thế không? Một bài báo tính toán với enzyme này dùng −0,079 V cho flavin của nó [@markevich2023]. Con số ấy ở trong khoảng của ta, gần đầu trên. Lần leo từ succinate tốn 21 kJ/mol, và các bước sau trả cho nó. Bạn sẽ gặp enzyme này ở Chương 7 và Chương 10, dưới tên Phức hệ II.
:::

Nhân đây, ubiquinone cũng là một chất mang. Nó là một cái vòng nhỏ gắn ở một cái đuôi dài kị nước, và nó bơi trong màng chứ không bơi trong nước. Giống như flavin, nó nhận được một electron hoặc hai. Chương 10 cho thấy một cỗ máy khôn khéo làm được gì từ điều đó.

::: check chk:nad-flavin
@fig:nad-check-flavin có ba enzyme. Ở mỗi enzyme, electron đến từ bên trái và đi ra bên phải.

1. Enzyme nào trong ba enzyme cần một chất mang nhận được cả một *và* hai electron?
2. Vì sao NAD⁺ không làm được việc ở đó?
3. FAD nhận hai electron và hai H⁺ rồi trở thành $\ce{FADH2}$. Điện tích của flavin thay đổi bao nhiêu?
:::

::: figure fig:nad-check-flavin {fig=b2-04-check-flavin width=1}
Dành cho @chk:nad-flavin. Số chấm cho biết mỗi lần một bên cho hoặc nhận bao nhiêu electron.
:::
