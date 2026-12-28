---
title: Từ những mẩu đến một cuốn sách
source: content/B3-molecular-biology-for-chemists/13-sequencing/05-from-snips-to-a-book.md
source_hash: 3aa65a96
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tỉ mẩu nằm trên bàn. Không mẩu nào nói nó đến từ đâu. Làm sao chúng thành một văn bản?

## Những đầu khớp nhau {#sec:sqc-ends-that-fit}

Hai mẩu từ những chỗ gần nhau có chung một khúc. Đoạn cuối của mẩu này là đoạn đầu của mẩu kia. Hãy đặt chúng chồng lên nhau ở đó, và bạn có một mẩu dài hơn. Cứ tiếp tục như thế, và các hàng dài ra.

::: figure fig:sqc-snips-to-text {fig=b3-13-snips-to-text width=1}
Bảy đoạn đọc của gen insulin, được xếp thứ tự nhờ các chỗ chồng nhau. Ở một cột, có một đoạn đọc mang chữ khác. Cột ấy bỏ phiếu, và văn bản thắng.
:::

Một chỗ chồng nhau như thế phải dài bao nhiêu? Bạn đã biết phép tính này từ các đoạn mồi (@sec:pcr-how-long). Một từ $k$ chữ có $4^k$ dạng. Nếu hai mẩu chung nhau bốn chữ thì điều đó chẳng nói lên gì, vì nó tình cờ xảy ra khắp nơi. Nếu chúng chung nhau ba mươi chữ thì không thể là tình cờ được: $4^{30}$ là $10^{18}$, và không văn bản nào có nhiều chỗ đến thế.

Những khoảng trống còn lại ở nơi không có hai đoạn đọc nào chồng lên nhau. Có bao nhiêu khoảng? Một hàng kết thúc ở một đoạn đọc khi không có đoạn đọc nào khác bắt đầu bên trong nó. Điều này có xác suất $\mathrm{e}^{-c}$, nên trong $N$ đoạn đọc có khoảng
$$ N\,\mathrm{e}^{-c} $$ {#eq:sqc-gaps}
đoạn là đoạn cuối cùng của hàng mình. Eric Lander và Michael Waterman đã làm những phép tính kiểu này năm 1988, cho những tấm bản đồ ghép từ các mảnh ngẫu nhiên [@lander1988]. Bạn sẽ dùng nó trong @exr:sqc-number-of-gaps.

Nhiều khi không ai phải bắt đầu từ con số không. Nếu đã biết một văn bản cùng loại, người ta tra từng đoạn đọc trong đó và đặt nó vào chỗ của mình. Làm thế nhanh hơn hẳn. Nhưng cách này có một điểm mù: *cái gì không có trong văn bản đã biết thì không tìm được chỗ, và dễ bị vứt đi.*

## Cùng những từ ấy hai lần {#sec:sqc-repeats}

Độ phủ lấp các khoảng trống. Có một kẻ thù mà nó không thắng được. Giả sử một đoạn dài R xuất hiện trong văn bản ba lần:

A R B R C R D

Các đoạn đọc nằm bên trong R trông giống nhau, dù chúng đến từ đâu. Các đoạn đọc đi ngang một ranh giới cho bạn biết R đứng sau A, sau B và sau C, và B, C và D đứng sau R. Bây giờ hãy đi qua văn bản. Bạn rời A, bạn đi qua R, và bạn đứng ở một ngã rẽ: B hay C? *Cả hai thứ tự, A R B R C R D và A R C R B R D, đều cho cùng những đoạn đọc.*

::: figure fig:sqc-repeat {fig=b3-13-repeat-longer-than-a-read width=1}
Hai văn bản và một đống mẩu. Không đoạn đọc ngắn nào vươn từ bên này sang bên kia của R. Một đoạn đọc dài thì vươn được, và nó quyết định.
:::

Thêm một nghìn lần số đoạn đọc cùng loại cũng không giúp được, vì tất cả đều nói cùng một điều. Chỉ một đoạn đọc *dài hơn R* mới giúp được: nó thấy cả hai bên cùng một lúc. Vậy với các đoạn lặp, điều quan trọng là độ dài, không phải số lượng.

Chuyện này có thường gặp không? Trong văn bản người thì thường gặp. Các đoạn đọc ngắn 150 chữ quá ngắn đối với nhiều đoạn lặp của nó, và một số đoạn lặp dài hơn mọi đoạn đọc của năm 2001.

::: figure fig:sqc-check-orders {fig=b3-13-check-two-orders width=1}
Hai văn bản có một đoạn R xuất hiện hơn một lần. Mọi bản của R đều giống nhau, từng chữ một, và cùng chỉ về một hướng.
:::

::: check chk:sqc-two-orders
Hãy nhìn @fig:sqc-check-orders. Các đoạn đọc ngắn hơn R.

1. Trong văn bản 1, đoạn R xuất hiện hai lần, với B ở giữa. Có thứ tự thứ hai nào cho cùng những đoạn đọc ấy không?
2. Trong văn bản 2 đã có thêm một R thứ ba. Giờ có bao nhiêu thứ tự?
3. Một đoạn đọc duy nhất dài hơn cả R và B cộng lại. Nó cho biết điều gì trong mỗi văn bản?
4. Trong một văn bản thứ ba, R đứng mười lần liền nhau, không có gì ở giữa. Các đoạn đọc ngắn còn nói được điều gì, và điều gì thì không?
:::

## Tám phần trăm cuối cùng {#sec:sqc-last-eight}

Năm 2001, bản nháp của văn bản người có mặt trên mọi tờ báo [@ihgsc2001]. Năm 2003, dự án được tuyên bố là hoàn thành. Khoảng 92 phần trăm của văn bản đã có [@wikipediahumangenomeproject2026]. Phần còn lại không phải là chuyện tiền bạc hay kiên nhẫn. Nó gồm những đoạn lặp, và không ai có những đoạn đọc đủ dài.

Phải đến năm 2022 mới xong. Khi đó một nhóm lớn gồm người từ nhiều phòng thí nghiệm công bố một văn bản không có khoảng trống cho mọi nhiễm sắc thể trừ Y [@nurk2022]. Nó có 3 054 815 472 cặp, và khoảng 200 triệu cặp trong đó chưa từng được thấy theo đúng thứ tự. Phần lớn những gì mới nằm ở giữa các nhiễm sắc thể, nơi những đoạn ngắn đứng nối nhau hàng nghìn lần.

Hai loại đoạn đọc đã làm được điều này. Một loại dài khoảng 20 000 chữ với một lỗi trong một nghìn chữ. Loại kia dài hơn 100 000 chữ với nhiều lỗi hơn hẳn. Loại thứ nhất cho các chữ, loại thứ hai cho thứ tự. Văn bản của một nhiễm sắc thể Y ra đời sau đó, năm 2023 [@wikipediahumangenomeproject2026].

::: figure fig:sqc-price-and-years {fig=b3-13-price-and-years width=1}
Năm văn bản và năm của chúng: hai phage [@sanger1977phix; @sanger1982], *E. coli* [@blattner1997] và văn bản người, lúc là bản nháp [@ihgsc2001] và lúc không còn khoảng trống [@nurk2022]. Các thanh nằm trên thang logarit.
:::

Vậy "bộ gen đã được đọc" là một câu có ghi ngày tháng. Văn bản lớn nào cũng đã được đọc, rồi người ta thấy nó có khoảng trống và lỗi, rồi đọc lại. Văn bản đầu tiên cũng không phải là ngoại lệ. Năm 1977, phage ΦX174 có xấp xỉ 5375 chữ [@sanger1977phix], còn ngày nay nó có 5386 [@wikipediaphix2026].

## Văn bản này của ai? {#sec:sqc-whose-text}

::: remark rem:sqc-whose-text (Một văn bản thuộc về một người)
Các đoạn đọc trong chương này đến từ một phage, và không phải xin phép ai. Với DNA của một con người thì khác. Văn bản của một người cũng nói điều gì đó về cha mẹ, anh chị em và con cái, mà họ thì chưa được hỏi. Có thể bỏ cái tên ra khỏi một văn bản, nhưng chính văn bản ấy thì giữ nguyên suốt đời. Vì thế có những câu hỏi đến trước mọi cái máy. Ai đã đồng ý, và đồng ý điều gì? Ai giữ văn bản, trong bao lâu, và ai được xem? Điều gì xảy ra khi có người đổi ý? Người ấy sẽ được cho biết điều gì, và điều gì thì không, nếu tìm thấy một thứ mà không ai tìm?

Cuốn sách này không có câu trả lời cho những câu hỏi ấy, và nó không đưa ra lời khuyên nào. Ở đây chỉ cần biết rằng chúng có đó, và có những người được đào tạo để trò chuyện về chúng.
:::
