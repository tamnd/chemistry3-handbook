---
title: Để làm việc gì?
source: content/T3-green-chemistry/10-life-cycle-assessment/01-for-what-service.md
source_hash: abb53d1e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi tính bất cứ thứ gì, bạn phải nói mình tính cho *việc gì*. Nghe như một thủ tục. Thật ra đó là lựa chọn lật ngược nhiều kết quả nhất.

## Một lượt máy sấy {#sec:lca-one-turn}

Hãy bắt đầu từ chuyện nhỏ, với chiếc áo trong máy sấy. Ở đó có gì để nhìn?

::: figure fig:lca-three-views {fig=t3-10-three-views-a-kilowatt-hour width=1}
Một lượt máy sấy trong ba cách nhìn. Cách thứ ba là một phép tính, và không có gì trong đó được nhìn thấy hay cân ở chỗ cái máy.
:::

Bạn thấy một cái lồng ấm và không khí ẩm. Các hạt làm một việc mà bạn cũng biết từ dây phơi: các phân tử nước rời sợi vải và đi vào không khí. Nhiệt chỉ làm việc ấy nhanh hơn. Còn bảng cân đối thì nói 0,013 kg carbon dioxide. Khí này ở đâu? Không ở trong phòng. Nó thoát ra từ ống khói của những nhà máy điện ở nơi nào đó, trong lúc cái lồng quay.

Vậy ô thứ ba có bản chất khác với hai ô đầu. Bạn có thể nhìn vào trong lồng. Bạn có thể nhìn các sợi vải bằng một dụng cụ tốt. Nhưng 0,013 kg là tích của ba con số, và con số nào cũng do ai đó đưa ra. 0,15 kg là từ một cái cân nhà bếp. 0,5 kWh cho một kilôgam quần áo là số tròn của chúng tôi. 0,177 kg cho một kilôoát giờ là con số mà một chính phủ in ra cho nước mình và cho một năm [@ukfactors2025].

Một bảng cân đối như thế xoay quanh bốn từ, và chương này đi qua từng từ một.

::: figure fig:lca-look-here {fig=t3-10-look-here-first width=1}
Hãy nhìn vào đây trước. Công việc, đường ranh giới, bảng, hệ số, rồi mới đến kết quả. Các con số là của chiếc áo.
:::

## Bốn cánh cửa {#sec:lca-four-doors}

Một cái cân có một màn hình. Một bảng cân đối có bốn cánh cửa, và phải có người đi qua từng cánh cửa trước khi con số đầu tiên hiện ra.

::: figure fig:lca-four-choices {fig=t3-10-four-choices width=1}
Bốn câu hỏi, và dưới mỗi câu là hai câu trả lời mà một người cẩn thận có thể đưa ra.
:::

Hai người thành thật có thể đi qua những cánh cửa khác nhau và ra ngoài với những kết quả khác nhau. Không ai trong họ đã làm sai. Vì thế một kết quả không kèm bốn lựa chọn của nó thì chẳng nói lên điều gì, và vì thế trang có ích nhất của một bản báo cáo như vậy là trang đầu chứ không phải trang cuối.

Chúng ta bắt đầu ở cánh cửa thứ nhất.

## Hai loại sơn {#sec:lca-two-paints}

Hai loại sơn, A và B, đứng trong một cửa hàng. Với một kilôgam A, 2,0 kg carbon dioxide đi vào không khí; với một kilôgam B là 3,0 kg. (Hai loại sơn và các con số của chúng do chúng tôi đặt ra.) Loại nào thải ra ít hơn?

::: example ex:lca-two-paints (Một bức tường trong mười năm)
Một bức tường cần 3,0 kg sơn A hoặc 2,0 kg sơn B, vì B phủ kín hơn. Sơn A đẹp trong 5 năm, còn sơn B đẹp trong 10 năm. Hãy so sánh chúng theo ba cách.

*Theo kilôgam.* 2,0 so với 3,0. Sơn A thắng.

*Theo bức tường, sơn một lần.* $3{,}0 \times 2{,}0 = 6{,}0$ kg cho A, và $2{,}0 \times 3{,}0 = 6{,}0$ kg cho B. Không ai thắng.

*Theo bức tường, đẹp trong mười năm.* A phải sơn hai lần, thành 12,0 kg. B sơn một lần, 6,0 kg. Sơn B thắng gấp hai lần.

*Nhìn lại.* Không loại sơn nào thay đổi, và không con số nào sai. *Câu hỏi* đã thay đổi. Người mua sơn không muốn một kilôgam. Họ muốn một bức tường đẹp.
:::

::: figure fig:lca-one-kilogram {fig=t3-10-one-kilogram-is-not-fair width=1}
Hai loại sơn dưới ba đơn vị. Một kilôgam là đơn vị dễ nhất, và ở đây đó là đơn vị không ai cần.
:::

::: definition def:lca-functional-unit (Đơn vị chức năng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đơn vị chức năng** của một bảng cân đối là công việc mà nó nói đến, kèm một con số, một chất lượng và một thời gian: *bao nhiêu* của *cái gì*, *tốt đến đâu* và *trong bao lâu*. Mọi thứ đem so sánh phải làm được cùng một đơn vị chức năng.
:::

"Một lít sơn" không phải là một công việc. "Một mét vuông tường, phủ kín đến mức không thấy màu cũ, trong mười năm" thì phải. Bạn có thể thử đơn vị của mình bằng một câu hỏi ngắn: một thứ *thuộc loại khác* có làm được việc ấy không? Với bức tường, đó có thể là giấy dán tường, hoặc một bức tường chẳng cần sơn. Nếu một đơn vị chỉ cho sản phẩm của chính bạn đi vào, thì nó không phải là đơn vị mà là quảng cáo.

## Một đôi tay khô {#sec:lca-towel}

Cái gì cho bạn đôi tay khô? Một tờ khăn giấy, một luồng không khí ấm, một chiếc khăn vải. Một kilôgam giấy, một giờ thổi và một chiếc khăn chẳng có gì chung. Nhưng cả ba làm cùng một việc: một đôi tay được khô.

::: figure fig:lca-towel {fig=t3-10-unit-for-a-towel width=1}
Một công việc và ba cách để làm. Các con số dưới những cái ô phụ thuộc vào thói quen của chúng ta: hai tờ giấy, hai mươi giây, mười đôi tay cho mỗi lần giặt.
:::

Ba con số ấy từ đâu ra? Hai tờ giấy nặng 4 g, và giấy mới được tính 1,35 kg cho một kilôgam, vậy là 5,4 g. Không khí ấm dùng 1,5 kW trong 20 s, tức 0,0083 kWh, vậy là 1,5 g. Chiếc khăn vải mới là thứ đáng chú ý. Nó nặng 100 g, chúng ta giặt nó sau mười đôi tay rồi phơi lên dây, và nó dùng được cho một nghìn đôi tay. Vậy mỗi đôi tay gánh một phần nghìn của việc *làm ra* khăn và một phần mười của một *lần giặt*. Thành 2,2 g và 0,2 g.

Không khí thắng chăng? Với thói quen của chúng ta thì đúng. Ai chỉ lấy một tờ giấy thì có 2,7 g cho giấy. Ai đứng dưới luồng khí 40 s thì có gần 3 g. Khi ấy giấy đã thắng không khí, và chiếc khăn vải với 2,4 g đứng trước cả hai. Con số nào cũng nhỏ, và thói quen quyết định.

Còn một điều nữa nấp trong từ "công việc". Có người nói rằng chiếc khăn còn phải không để lại vi trùng, người khác nói nó không được gây ồn. Đó là những phần của chất lượng. Nếu bạn bỏ chúng ra ngoài, hãy ghi rõ điều đó.

## Lối đi ngắn: hệ số E trong một cái khung {#sec:lca-e-in-a-box}

Bạn chưa đọc Chương 3? Đây là những gì bạn cần từ đó. Hệ số E là khối lượng chất thải cho một kilôgam sản phẩm (@def:cta-e-factor). PMI là toàn bộ khối lượng đi vào cho một kilôgam, và nó bằng $E + 1$ (@thm:cta-pmi-is-e-plus-one). *Mức tiết kiệm nguyên tử* là phần của các chất phản ứng có chỗ trong sản phẩm, trên giấy (@def:cta-atom-economy). Nó được tính ra từ phương trình, còn hiệu suất thì đo.

Những con số này cũng là bảng cân đối. Đơn vị của chúng luôn là "một kilôgam sản phẩm", và đường ranh giới của chúng là hàng rào của nhà máy. Chương này cho phép thay đổi cả hai: một đơn vị khác, một đường ranh giới khác, và không chỉ khối lượng.

::: figure fig:lca-check-unit {fig=t3-10-check-write-the-unit width=1}
Bốn cặp mà có người muốn so sánh. Cột bên phải là của bạn.
:::

::: check chk:lca-unit (Tự kiểm tra)
1. Viết một đơn vị chức năng cho mỗi cặp trong @fig:lca-check-unit. Nó cần một con số, một chất lượng và một thời gian, hoặc một lí do vì sao không cần một trong ba thứ ấy.
2. Với cặp nào trong bốn cặp thì "một chiếc" là một cái bẫy?
3. Trong ví dụ về sơn, B đắt hơn một chút, và có người cứ ba năm lại sơn phòng mình một màu mới. Đơn vị chức năng của người ấy là gì, và loại sơn nào thắng?
:::
