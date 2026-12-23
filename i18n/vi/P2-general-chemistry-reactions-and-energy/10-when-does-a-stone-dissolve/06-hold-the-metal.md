---
title: Giữ lấy ion kim loại
source: content/P2-general-chemistry-reactions-and-energy/10-when-does-a-stone-dissolve/06-hold-the-metal.md
source_hash: 21e14c8a
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ @sec:sto-common còn lại một câu đố. Trong nước muối đặc, silver chloride tan nhiều hơn trong nước tinh khiết. Cả hai ion của tích số đều có mặt, chloride lại còn dư rất nhiều, nên theo định luật thì gần như toàn bộ bạc phải rơi xuống. Hơn 99,99 phần trăm lượng bạc tan trong thứ nước ấy phạm luật. Hay là không phạm?

Định luật nói về $[\ce{Ag+}]$, tức các ion bạc tự do, quanh chúng chỉ có nước. Nó không nói tổng cộng có bao nhiêu bạc. Nếu trong nước có gì đó bắt lấy các ion bạc tự do rồi giữ chúng, tích số giảm. Số ion về chất rắn ít hơn số ion rời nó, và nó cứ tan tiếp. Chúng ta đã biết kiểu rò rỉ này. Trong @sec:sto-leak, proton bắt lấy carbonate. Bây giờ có thứ bắt lấy *kim loại*.

## Hai chloride trên một ion bạc {#sec:sto-chloride}

Thứ giữ ion bạc trong nước muối chính là chloride. Sau ion chloride thứ nhất, một ion bạc có thể nhận thêm ion chloride thứ hai:
$$ \ce{AgCl(s) + Cl-(aq) <=> AgCl2-(aq)}. $$
Một ion có các ion hay phân tử khác liên kết vào nó gọi là một [phức chất]{.idx}, và thứ liên kết vào đó là một [phối tử]{.idx}. Phối tử có một cặp electron để cho, còn ion kim loại có chỗ để nhận. Có một phối tử bạn biết rất rõ. Trong nước thường, quanh mỗi ion bạc là các phân tử nước.

Vậy chloride làm hai việc với silver chloride. Khi vào tinh thể cùng với bạc, nó đuổi bạc ra khỏi nước. Khi làm phối tử, nó kéo bạc vào nước. @fig:sto-chloride-forms tách đường cong của @fig:sto-common-ion-curve ra từng phần. Ion tự do giảm, như định luật đòi hỏi. Phân tử nguyên vẹn $\ce{AgCl(aq)}$ thì không đổi. Các phức chất tăng. Dạng nào cao nhất thì quyết định tổng.

::: figure fig:sto-chloride-forms {fig=p2-10-chloride-forms width=1}
Lượng bạc tan nằm trên silver chloride, mỗi dạng một đường. Đường đậm là tổng. Tính với các hằng số của Cục Khảo sát Địa chất Mỹ [@ball1991, Table 2].
:::

Định luật chưa bao giờ bị phạm. Trong nước biển, tích của các ion *tự do* vẫn là $1{,}8 \times 10^{-10}$ như ở mọi nơi.

## Ammonia {#sec:sto-ammonia}

Với bạc, ammonia là một phối tử tốt hơn. Một ion bạc liên kết với hai phân tử ammonia, mỗi bên một phân tử, trên một đường thẳng:

$$
\ce{Ag+(aq) + 2NH3(aq) <=> Ag(NH3)2+(aq)}
$$ {#eq:sto-silver-ammonia}

Đây là cảnh để xem trong phòng thí nghiệm, không phải trong bếp. Silver nitrate làm bỏng da, và nước ammonia làm hại mắt. Bản thân hỗn hợp cũng có những mối nguy riêng, vì vậy phòng thí nghiệm chỉ pha vài giọt, xử lí ngay theo quy tắc an toàn của mình, và không bao giờ cất giữ.

Các năng lượng Gibbs của Cục Tiêu chuẩn Quốc gia Mỹ cho phản ứng này $K = 10^{7{,}24} = 1{,}7 \times 10^7$ ở 25 °C [@wagman1969]. Nguyên tử nitơ có một cặp electron riêng, và cặp ấy hướng về phía bạc (@fig:sto-silver-ammonia).

::: figure fig:sto-silver-ammonia {fig=p2-10-silver-ammonia width=1}
Silver chloride trong nước có ammonia. Một ion bạc rời tinh thể và gặp hai phân tử ammonia. Chúng giữ nó ở giữa, và nó không đậu lại trên tinh thể được nữa. Ion chloride ở lại trong nước, tự do.
:::

Còn lại bao nhiêu bạc tự do? Điều đó tuỳ vào ammonia. @fig:sto-shares có cả ba dạng. Khi một lít có một phần nghìn mol ammonia tự do, cứ hai mươi ion bạc có một ion tự do. Khi có một phần mười mol thì 170 000 ion mới có một.

::: figure fig:sto-shares {fig=p2-10-complex-ladder width=1}
Phần bạc không có ammonia, có một phân tử và có hai phân tử, theo lượng ammonia tự do trong nước. Tính từ các năng lượng Gibbs của Cục Tiêu chuẩn Quốc gia Mỹ [@wagman1969].
:::

::: example ex:sto-ammonia (Silver chloride trong ammonia)
Bao nhiêu silver chloride tan trong nước có \qty{1.0}{mol/L} ammonia? Cộng hai bước lại:
$$ \ce{AgCl(s) + 2NH3(aq) <=> Ag(NH3)2+(aq) + Cl-(aq)}, $$
$$ K = \qty{1.8}{} \times 10^{-10} \times \qty{1.7}{} \times 10^{7} = \qty{3.1}{} \times 10^{-3}. $$
Nếu $s$ tan thì có $s$ phức chất, $s$ chloride, và còn lại $1{,}0 - 2s$ ammonia:
$$ \frac{s \times s}{(\qty{1.0}{} - 2s)^2} = \qty{3.1}{} \times 10^{-3}. $$
Cả hai vế đều là bình phương. Lấy căn bậc hai được $s/(1{,}0 - 2s) = 0{,}0557$, nên $s = 0{,}0557/1{,}111 = 0{,}050$.

Đó là \qty{0.050}{mol/L}, tức 7,2 g trong một lít. Trong nước tinh khiết là 1,9 mg. Một chất rắn trắng mà không ai gọi là tan được đã đi vào nước trong, nhiều hơn gần bốn nghìn lần.
:::

Chỗ rò rỉ có phải lúc nào cũng đủ lớn không? Nó phải thắng được chất rắn. Ba muối bạc của @fig:sto-halides có cùng một chỗ rò rỉ, mà tích số tan thì cách nhau rất xa. Chloride tan tốt trong ammonia, bromide tan một ít, còn iodide thì hầu như không. Các nhà hoá học từ lâu đã dùng điều này để phân biệt ba muối ấy. Trong phim chụp ảnh, các hạt nhạy sáng là silver bromide, và ammonia quá yếu với chúng. Ở đó một phối tử khác, thiosulfate, lấy đi những gì ánh sáng chưa chạm tới.

::: figure fig:sto-halides {fig=p2-10-halides-in-ammonia width=1}
Ba muối bạc trong nước tinh khiết và trong nước có ammonia 1,0 mol/L, tính bằng gam trong mỗi lít, trên trục logarit. Ammonia giúp cả ba nhiều lên gần cùng một số lần. Iodide bắt đầu từ chỗ quá thấp nên giúp thế vẫn chưa đủ. Tính từ các hằng số của chương này.
:::

## Một định luật, hai chỗ rò rỉ {#sec:sto-two-leaks}

Từ đây hãy nhìn lại cả chương. Hòn đá tuân theo một câu duy nhất: tích các ion tự do của nó đứng yên. Mọi điều chúng ta đã làm với một hòn đá là một trong bốn cách sau.

| Bạn làm gì | Điều gì thay đổi | Ví dụ |
| --- | --- | --- |
| thêm một ion của nó | tích số tăng, chất rắn rơi xuống | muối ăn vào nước trên silver chloride |
| lấy ion âm đi | tích số giảm, chất rắn tan | acid trên vỏ trứng, carbon dioxide trên quả đồi |
| lấy ion kim loại đi | tích số giảm, chất rắn tan | ammonia trên silver chloride |
| đổi nhiệt độ | chính con số $K_\mathrm{sp}$ | lớp cặn trong ấm |

Ba cách đầu không đụng đến hằng số. Vậy khi có ai bảo bạn rằng một thứ gì đó "làm tăng tích số tan", hãy hỏi xem nhiệt kế chỉ bao nhiêu.

::: check chk:hold-the-metal
1. Silver chloride nằm trong nước ammonia và đã tan hết. Một nhà hoá học thêm nitric acid. Chất rắn trắng rơi xuống. Vì sao? Acid bắt lấy phân tử hay ion nào?
2. Trong nước biển có \qty{0.55}{mol/L} chloride, nồng độ $\ce{Ag+}$ tự do nằm trên silver chloride rắn là bao nhiêu?
3. Vì sao ammonia không giúp barium sulfate tan vào nước?
4. "Làm mềm nước bằng một thứ bột bắt lấy calcium" là cách nào trong bốn cách trên?
:::
