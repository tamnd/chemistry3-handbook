---
title: Chuỗi tự biết
source: content/B1-biochemistry/05-folding/02-the-chain-knows.md
source_hash: 0af64eb6
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1956, Christian Anfinsen và nhóm của ông ở Hoa Kỳ hỏi: ai cho protein hình dạng của nó? Có hai ý kiến. Có thể tế bào có một cái khuôn, hoặc một dụng cụ nào đó uốn từng chuỗi, như thợ làm bánh nặn một chiếc bánh. Hoặc có thể hình dạng suy ra từ các chữ cái của chuỗi và nước quanh nó, và không cần gì khác. Làm sao tìm ra được? Bạn lấy đi hình dạng, lấy đi tế bào, rồi nhìn.

## Một protein có bốn cầu nối {#sec:fld-ribonuclease}

*Ribonuclease* cắt RNA thành từng mảnh. Con bò làm ra nó để tiêu hoá thức ăn. Với câu hỏi này, đó là một protein tốt vì ba lí do. Nó nhỏ, có 124 gốc. Nó sống sót qua những cách xử lí làm hỏng các protein khác. Và việc của nó đo được: trộn nó với RNA rồi xem RNA bị cắt nhanh đến đâu. Protein sai hình thì không cắt. Vậy việc nó làm được cho bạn biết về hình của nó.

Nó có tám cysteine, và trong protein tự nhiên chúng tạo thành bốn cầu S-S: 26 với 84, 40 với 95, 58 với 110, và 65 với 72 (@fig:fld-ribonuclease). Hai phần của chuỗi làm việc cắt. Một là histidine 12, và hai là histidine 119. Trên chuỗi, chúng cách nhau 107 vị trí. Trong protein cuộn gấp, hai nguyên tử nitơ của chúng cách nhau 6,3 Å [@wlodawer1988]. Mất hình thì hai gốc ấy lạc nhau, và việc cắt dừng lại.

::: figure fig:fld-ribonuclease {fig=b1-05-ribonuclease-in-space width=0.97 interactive=ribonuclease-in-space}
Ribonuclease vẽ từ tệp 7RSA. Hình cho thấy chuỗi đi theo lối nào, bốn cầu nối màu vàng, và hai histidine làm việc cắt.
:::

## Mở nó ra, rồi để nó khép lại {#sec:fld-anfinsen}

Nhóm đã làm như sau. Chúng tôi kể chuyện này như lịch sử, đây không phải công thức để làm theo. Hãy theo dõi trên @fig:fld-anfinsen.

*Trước hết, họ mở protein ra.* Nhiều urea trong nước làm yếu các chỗ giữ ở bên trong viên. Chất thứ hai, một *thiol*, mang electron đến và biến mỗi S-S thành hai SH. Còn lại là một chuỗi lỏng lẻo với tám nhóm SH tự do. Nó không làm được chút việc nào.

*Rồi họ lấy cả hai chất đi.* Giờ chuỗi có thể đi từ trạng thái mở trở về trạng thái tự nhiên, và đường đi ấy gọi là **sự cuộn gấp**. Trong không khí, các nhóm SH từ từ khép lại thành cầu nối. Sau vài giờ, protein lại làm được việc, và không phép thử nào phân biệt được nó với protein tự nhiên [@anfinsen1972].

Trong cốc không có tế bào, cũng không có khuôn. Vậy hình dạng đến từ chính chuỗi.

Nhưng một người nghe cẩn thận có thể phản đối: có khi chuỗi chưa bao giờ mở hẳn. Có thể một chút hình cũ còn sót lại, và chính nó đã chỉ đường. Vậy hãy xem thêm một thí nghiệm nữa, thí nghiệm hay nhất. *Họ để các cầu nối khép lại trong khi urea vẫn còn đó.* Bây giờ các cầu nối hình thành, nhưng chuỗi thì lỏng lẻo, và SH nào cũng gặp được SH nào.

::: figure fig:fld-anfinsen {fig=b1-05-anfinsen-in-four width=1}
Bốn trạng thái của ribonuclease. Tự nhiên. Đã mở, có tám nhóm SH. Khép lại trong urea, cầu nối ở những chỗ ngẫu nhiên. Khép lại trong nước, cầu nối đúng chỗ.
:::

::: example ex:fld-pairs (Khả năng ngẫu nhiên được đúng bộ cầu nối là bao nhiêu?)
Tám nhóm SH khép lại thành bốn cầu nối, và mỗi SH chọn bạn nào cũng với khả năng như nhau. Bao nhiêu phần số chuỗi có đúng bộ?

*Lời giải.* Lấy cysteine đầu tiên. Nó có 7 bạn có thể chọn. Cysteine kế tiếp còn tự do có 5 bạn, cysteine sau đó có 3, và hai cysteine cuối cùng không còn gì để chọn. Vậy có
$$ 7 \times 5 \times 3 \times 1 = 105 $$
cách. Một cách trong đó là đúng, tức $1/105 = 0{,}95$ phần trăm.

*Kiểm tra.* Hãy đếm từ phía kia. Có $8! = 40\,320$ thứ tự để tám cysteine đứng thành một hàng. Đọc mỗi hàng thành bốn cặp. Thứ tự của bốn cặp không quan trọng ($4! = 24$), thứ tự bên trong mỗi cặp cũng không ($2^4 = 16$). Vậy $40\,320/(24 \times 16) = 105$.
:::

Họ đo được gì? Protein đã khép lại trong urea chỉ làm được khoảng 1 phần trăm công việc của protein tự nhiên [@anfinsen1972]. Đó đúng là con số của ngẫu nhiên thuần tuý (@fig:fld-pairs, @fig:fld-activity). Vậy chuỗi đã mở hẳn, và các cầu nối đã hình thành một cách mù quáng. Nhóm gọi protein này là protein *xáo trộn*.

::: figure fig:fld-pairs {fig=b1-05-hundred-and-five width=1}
Tám cysteine, bốn cầu nối. Cysteine đầu tiên có bảy bạn để chọn, cysteine kế tiếp có năm, rồi ba, rồi một. Trong 105 lối đi có một lối là tự nhiên, vẽ bằng nét đậm.
:::

Rồi đến bước cuối cùng. Họ lấy urea đi và thêm một chút thiol. Thiol không chọn ra các cặp đúng. Nó chỉ thỉnh thoảng mở một cầu nối, để hai nhóm SH được chọn lại. Trong vài giờ, protein xáo trộn biến thành protein tự nhiên và làm được đủ công việc [@anfinsen1972]. Từ 104 cách sai và một cách đúng, *mọi chuỗi đều đi đến cùng một cách*. Một cầu nối sai có thể mở ra và khép lại lần nữa. Một cầu nối đúng thì nằm bên trong một hình chắc, nơi thiol khó với tới. Vậy các cầu nối không dẫn đường. Chúng đi theo.

::: figure fig:fld-activity {fig=b1-05-activity-that-returns width=0.97}
Công việc ribonuclease làm được sau bốn cách xử lí, so với protein tự nhiên. Các giá trị là những giá trị Anfinsen nêu trong bài giảng của ông. Nét đứt là ngẫu nhiên thuần tuý, 1 trên 105.
:::

## Điều gì suy ra được, và điều gì không {#sec:fld-hypothesis}

Anfinsen rút ra một kết luận mà từ đó cả ngành dựa vào. Hình tự nhiên là hình mà ở đó *cả hệ*, gồm chuỗi, nước và các ion, có năng lượng Gibbs thấp nhất. Các chữ cái quyết định đó là hình nào. Ông gọi điều này là *giả thuyết nhiệt động lực học* [@anfinsen1972], và năm 1972 ông nhận một phần giải Nobel Hoá học cho công trình này.

::: law law:fld-sequence-decides (Trình tự quyết định hình dạng) {lean="none: một quy tắc rút ra từ thí nghiệm"}
Với nhiều protein nhỏ, trình tự cùng với môi trường xung quanh (nước, nhiệt độ, pH, ion) là đủ để định ra hình tự nhiên. Đưa một chuỗi trở lại môi trường ấy, nó tự cuộn gấp thành hình ấy.
:::

Hãy đọc lại mấy chữ đầu: *với nhiều protein nhỏ*. Thí nghiệm có những giới hạn, và chúng dạy ta không kém gì kết quả.

- Nó thành công với các dung dịch loãng. Trong đám đông, các chuỗi mở gặp nhau trước, như trong chảo.
- Nó cho biết chuỗi đến đâu, chứ không cho biết mất bao lâu. Trong cốc, việc này mất nhiều giờ. Bước chậm là tìm ra các cầu nối đúng. Tế bào có một enzyme đổi chỗ các cầu nối. Có enzyme này trong cốc thì chưa đến hai phút là xong [@anfinsen1972].
- Có những protein không làm được, vì chúng không còn là chuỗi đã từng cuộn gấp nữa. *Insulin* được làm ra dưới dạng một chuỗi dài. Chuỗi cuộn gấp, các cầu nối khép lại, rồi một đoạn ở giữa bị cắt bỏ. Nếu cho insulin đã hoàn thành cơ hội đổi các cầu nối, nó bị xáo trộn [@anfinsen1972]. Đoạn bị mất kia đã từng cần đến.
- Các protein lớn thường cần những kẻ giúp việc để giữ đám đông ở xa. Chúng sẽ đến ở @sec:fld-helpers.

Không điều nào trong bốn điều trên nói rằng các chữ cái sai. Điều nào cũng nói rằng các chữ cái cần có cơ hội.

::: figure fig:fld-check-shows {fig=b1-05-check-what-it-shows width=0.95}
Cho câu kiểm tra 1. Bốn câu nói về thí nghiệm với ribonuclease.
:::

::: check chk:the-chain-knows
1. Trong bốn câu ở @fig:fld-check-shows, những câu nào suy ra được từ thí nghiệm? Với mỗi câu không suy ra được, hãy nêu một lí do.
2. Một protein có sáu cysteine và ba cầu nối. Có bao nhiêu cách ghép cặp chúng, và bạn chờ đợi nó làm được bao nhiêu công việc sau khi khép lại trong urea?
3. Chút thiol làm gì, và không làm gì?
4. Giả sử protein khép lại trong urea làm được 40 phần trăm công việc. Khi đó bạn sẽ nói gì về chuỗi mở?
:::
