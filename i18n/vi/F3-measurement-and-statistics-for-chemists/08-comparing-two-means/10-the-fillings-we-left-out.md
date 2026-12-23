---
title: Những lần nạp đã bỏ ra
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/10-the-fillings-we-left-out.md
source_hash: 1b03d1e1
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính và 24 khối lượng. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" do một chương trình của chúng tôi tính.

## Câu hỏi

Ở đầu chương này, chúng tôi đã bỏ ra chín trong 24 lần nạp của Rayleigh, và làm việc đó trước khi tính bất cứ thứ gì. Thứ tự như vậy là đúng. Nhưng người đọc vẫn có thể hỏi: nếu lấy tất cả thì chênh lệch có khác đi không? Ở đây bạn đưa chúng trở lại, hết nhóm này đến nhóm khác. Trên đường đi, bạn làm vài phép thử nhỏ, và bạn học được phải cẩn thận đến mức nào với giá trị $P$ nhỏ nhất trong một nhúm.

Hãy viết một phỏng đoán trước khi mở tệp. Chênh lệch 10,6 mg sẽ dời đi nhiều nhất ______ mg, dù tôi lấy những lần nạp nào.

::: lab lab:two-rayleigh (Những lần nạp đã bỏ ra) {kind=data data=rayleigh-1894}

**Lấy các con số.** Chúng có trong bài báo của Rayleigh [@rayleigh1894] và trong sách này ở tệp `data/F3/rayleigh-1894/extract/weighings.csv`. Mỗi hàng có ngày, nitơ lấy từ đâu, thứ gì đã lấy oxygen đi, và khối lượng tính bằng gam. Cột `electrified` ghi "yes" khi khí đã cho tia lửa điện đi qua. Nếu máy tính của bạn viết số thập phân bằng dấu phẩy, hãy đổi các dấu chấm thành dấu phẩy trước.

**Trước khi tính.** Có một lần nạp trông sẽ lạ đối với bạn, là lần của ngày 1 tháng 1 năm 1894. Chính Rayleigh gọi nó là "hơi bất thường", và một lí do là quả cầu rỗng đã không được cân lần thứ hai [@rayleigh1894]. Hãy viết ra ngay bây giờ bạn sẽ làm gì với nó: giữ lại, bỏ ra, hay báo cáo cả hai. @sec:odd-rule-first nói vì sao việc này phải đi trước.

**Việc của bạn.**

1. **Mười lăm lần.** Làm lại phép thử của @ex:two-globe-test. Trong bảng tính, `T.TEST` với hai phía và kiểu 3 cho $P$. Bạn tự tính $u$, $t$ và $\nu$ theo @eq:two-gap-uncertainty, @eq:two-t và @eq:two-welch.
2. **Thêm không khí.** Thêm năm lần nạp của mùa hè năm 1892 vào bảy lần kia, rồi thử lại.
3. **Bốn câu hỏi nhỏ.** @fig:two-data-who-is-where cho thấy mỗi câu hỏi lấy những lần nạp nào. Hãy thử từng câu:
   - (a) không khí của năm 1892 so với bảy lần của năm 1893 và 1894
   - (b) đồng nóng so với sắt nóng, chỉ lấy không khí không qua tia lửa điện
   - (c) sắt nóng so với iron(II) hydroxide, một hợp chất của sắt, vẫn với không khí ấy
   - (d) dinitrogen monoxide không qua tia lửa điện so với chính khí ấy đã qua tia lửa điện

::: figure fig:two-data-who-is-where {fig=f3-08-data-who-is-where width=1}
Mỗi lá bài là một trong 24 lần nạp. Các hàng cho biết nitơ từ đâu đến, và các cột cho biết thứ gì đã lấy oxygen đi. Hai vạch đậm của mỗi câu hỏi nằm dưới hai nhóm mà nó so sánh. Dữ liệu: [@rayleigh1894].
:::

4. **Nhỏ nhất trong bốn.** Câu nào trong bốn câu có $P$ nhỏ nhất? Bạn sẽ đòi giới hạn nào, khi đã làm bốn phép thử?
5. **Ngày 1 tháng 1.** Tính trung bình và $s$ của toàn bộ không khí, có lần nạp này và không có nó. Nó cách trung bình của bảy lần bao nhiêu lần $s$ của chúng?
6. **Tất cả.** Dồn mọi lần nạp từ hợp chất vào một nhóm và mọi lần từ không khí vào nhóm kia. Thử theo cách bạn đã quyết định trước khi bắt đầu, rồi thử theo cách ngược lại.
7. **Các lá bài, bằng máy tính.** Dùng `RAND()` cho mỗi khối lượng trong mười lăm khối lượng một số ngẫu nhiên, gọi bảy khối lượng có số nhỏ nhất là "không khí", rồi tính chênh lệch. Làm như thế một nghìn lần. Bạn gặp 10,6 mg trở lên bao nhiêu lần?

:::

## So sánh

Hãy làm xong phần của bạn trước.

- **Mười lăm lần.** Chênh lệch là 10,64 mg, $u = 0{,}49$ mg, $t = 21{,}7$ và $\nu = 7{,}2$. Khoảng là từ 9,5 đến 11,8 mg.
- **Thêm không khí.** Với mười hai lần nạp từ không khí, chênh lệch là 10,69 mg và $u$ vẫn là 0,49 mg. Thêm năm số đọc không làm nó nhỏ đi, vì điều chưa chắc nằm ở tám lần nạp từ hợp chất. Có thêm những lần như thế mới có ích.
- **Bốn câu hỏi nhỏ.** Mọi chênh lệch tính bằng miligam, nhóm thứ hai trừ nhóm thứ nhất.

| Câu hỏi | $N$ | Chênh lệch | $u$ | $t$ | $\nu$ | $P$ |
| ------------------------------------ | ------ | ------ | ------ | ------ | ------ | ------ |
| (a) 1892 so với 1893 và 1894 | 5; 7 | $-0{,}14$ | 0,065 | $-2{,}1$ | 9,7 | 0,06 |
| (b) đồng nóng so với sắt nóng | 5; 4 | $-0{,}21$ | 0,076 | $-2{,}8$ | 4,8 | 0,04 |
| (c) sắt nóng so với iron(II) hydroxide | 4; 3 | $0{,}17$ | 0,086 | $2{,}0$ | 5,0 | 0,10 |
| (d) dinitrogen monoxide, không qua và đã qua tia lửa điện | 2; 2 | $1{,}6$ | 0,37 | $4{,}3$ | 1,2 | 0,12 |

Chỉ cái bảng này đã là một bài học. Giá trị $t$ lớn nhất, ở (d), lại có $P$ lớn nhất, vì hai số đọc trong mỗi nhóm hầu như không để lại bậc tự do nào. Khoảng của nó đi từ $-3$ đến $+6$ mg, nên (d) không cho ta biết gì. Còn (b) thì dưới 0,05. Bạn có đem in nó không?

- **Nhỏ nhất trong bốn.** Nếu không có gì cả và bốn phép thử không liên quan đến nhau, ít nhất một phép thử sẽ xuống dưới 0,05 với khả năng $1 - 0{,}95^4 = 0{,}19$, tức 19 trên 100 trường hợp (@sec:two-twenty-tests). Một giới hạn an toàn hơn cho mỗi phép thử là $0{,}05/4 = 0{,}0125$, và 0,04 không đạt đến đó. Vậy (b) là một gợi ý. Nó cũng là chuyện nhỏ: 0,2 mg bên cạnh 10,6.
- **Hai tên cho một câu hỏi.** Cả năm lần nạp dùng đồng nóng chính là năm lần của năm 1892, và cả bốn lần dùng sắt nóng đều từ mùa đông năm 1893. Vậy (b) không tách được kim loại với năm, và (a) với (b) có chung năm số đọc. Tính theo cách khác cũng không giúp gì ở đây. Phải có những lần nạp mới, với cả hai kim loại trong cùng một mùa đông.
- **Ngày 1 tháng 1.** Lần nạp này có 2,31163 g. Nó nằm cao hơn trung bình của bảy lần 1,5 mg, tức 11 lần $s$ của chúng. @fig:two-data-doubtful-filling cho thấy nó. Khi bạn đưa nó vào, trung bình của toàn bộ không khí chỉ dời từ 2,31012 đến 2,31023 g, nhưng $s$ đi từ 0,21 đến 0,45 mg.

::: figure fig:two-data-doubtful-filling {fig=f3-08-data-doubtful-filling width=1}
Tất cả mười bốn lần nạp với nitơ từ không khí. Vòng tròn rỗng là lần nạp ngày 1 tháng 1, mà chính Rayleigh không tin. Ở dưới là hai trung bình, không có nó và có nó. Dữ liệu: [@rayleigh1894].
:::

- **Tất cả.** Với cả 24 lần, chênh lệch là 10,52 mg, $u = 0{,}43$ mg và $t = 24{,}3$. Không có ngày 1 tháng 1 thì là 10,41 mg, $u = 0{,}42$ mg và $t = 24{,}8$.
- **Các lá bài.** Chỉ một trong 6435 cách chia đạt đến chênh lệch ấy, và đó là cách của chính Rayleigh. Vậy trong một trăm người đọc cùng chia một nghìn lần, khoảng 14 người thấy một lần trúng, và những người khác không thấy lần nào. Một nghìn lần chia mà không trúng lần nào không nói rằng $P$ bằng không. Nó nói rằng $P$ nằm dưới khoảng 0,003.

Qua mọi cách chọn ấy, chênh lệch vẫn ở giữa 10,4 và 10,7 mg (@fig:two-data-gap-of-each-choice). Trả lời người đọc như thế thì tốt hơn bất cứ giá trị $P$ riêng lẻ nào. Một kết quả sống sót qua mọi cách chọn hợp lí thì không treo vào một cách chọn nào.

::: figure fig:two-data-gap-of-each-choice {fig=f3-08-data-gap-of-each-choice width=1}
Chênh lệch cho bốn cách chọn các lần nạp. Các thanh vươn ra một lần $u$ về mỗi phía. Cách chọn làm chênh lệch dời đi ít hơn độ không đảm bảo của nó, và số không ở rất xa. Dữ liệu: [@rayleigh1894].
:::

## Đi tiếp

1. Mỗi lần hãy bỏ ra một trong tám lần nạp từ hợp chất. Chênh lệch di chuyển giữa hai giới hạn nào, và lần nạp nào làm nó dời nhiều nhất?
2. Rayleigh cho một ít hydrogen vào một phần khí lấy từ không khí, để xem copper(II) oxide của ông có lấy hydrogen ra lại không. Cột `hydrogen_added` đánh dấu bốn lần ấy. Hydrogen là khí nhẹ nhất. Nếu một ít hydrogen còn lại thì chênh lệch sẽ lớn lên hay nhỏ đi? Hãy xem bốn lần ấy có nhẹ hơn các lần khác không.
3. Lấy bốn lần nạp từ nitrogen monoxide so với bốn lần từ hai hợp chất kia, và so *độ phân tán* của chúng bằng @eq:two-f. Bạn đã có lí do để nhìn vào đó trước khi tính. Bạn dùng giới hạn nào của $F$?
