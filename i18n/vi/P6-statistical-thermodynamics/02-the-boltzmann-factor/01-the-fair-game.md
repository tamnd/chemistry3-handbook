---
title: Trò chơi công bằng
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/01-the-fair-game.md
source_hash: b212e41d
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là luật chơi, nhắc lại lần nữa, cho một bàn mười người chơi mang số từ 0 đến 9. Rút một số: người này cho. Bỏ lá thăm lại vào túi rồi rút lần nữa: người này nhận. Nếu người cho không có mảnh nào thì không có gì xảy ra. Nếu cả hai lần đều ra một số thì cũng không có gì xảy ra.

::: figure fig:bol-one-trade {fig=p6-02-one-trade width=1}
Một lượt rút của trò chơi. Có hai lá thăm, một cho người cho và một cho người nhận. Ở hai trường hợp bên dưới, không có gì chuyển đi.
:::

Hãy tìm chỗ gian lận trong @fig:bol-one-trade. Bạn sẽ không tìm thấy đâu. Luật chơi không biết ai giàu, và không thể giúp ai. Trong @fig:bol-game-in-frames, bạn xem được cái luật công bằng ấy làm gì.

::: figure fig:bol-game-in-frames {fig=p6-02-game-in-frames width=1 interactive=game-in-frames}
Trò chơi với mười người và 30 mảnh giấy sau 0, 10, 50 và 200 lượt rút. Các lượt rút lấy từ số ngẫu nhiên của một chương trình.
:::

Sau mười lượt, một người đã trắng tay. Sau 50 lượt, các chồng có từ 0 đến 8 mảnh. Sau 200 lượt là từ 0 đến 9, và cứ tiếp tục như thế. Có điều gì đó trong luật chơi thiên về những vòng tròn chênh lệch. Điều gì vậy?

## Ba người chơi, mười cách {#sec:bol-three-players}

Hãy thu trò chơi nhỏ lại đến mức viết ra được tất cả. Ba người chơi chia nhau ba mảnh giấy. Một *cách* nói mỗi người có bao nhiêu mảnh. Bản thân các mảnh giấy không có tên. Chỉ người chơi mới có đánh dấu. @fig:bol-three-players có cả danh sách.

::: figure fig:bol-three-players {fig=p6-02-three-players-ten-ways width=1}
Mọi cách để ba người chơi chia nhau ba mảnh giấy. Mỗi hàng ba chồng nhỏ là một cách. Các cách được xếp theo số mảnh của người thứ nhất.
:::

::: example ex:bol-three-players (Ba người chơi và ba mảnh giấy)
Hãy hỏi người thứ nhất có gì, rồi đếm xem còn lại gì cho hai người kia.

- *Không có gì.* Hai người kia chia nhau ba mảnh: 3 và 0, 2 và 1, 1 và 2, 0 và 3. Đó là 4 cách.
- *Một mảnh.* Hai người kia chia nhau hai mảnh: 3 cách.
- *Hai mảnh.* Hai người kia chia nhau một mảnh: 2 cách.
- *Cả ba.* Hai người kia không có gì, và chỉ có 1 cách.

Tổng là $4 + 3 + 2 + 1 = 10$. Vậy người thứ nhất trắng tay trong 40 % số cách, còn vòng tròn chia đều là một cách trong mười.

*Nhìn lại.* Ở đây cả ba người chơi như nhau. Điều bạn đếm cho người thứ nhất cũng đúng cho từng người kia.
:::

Đấy, câu trả lời ở đó. Người thứ nhất hay trắng tay hơn mọi khả năng khác, mà không ai cố ý lấy gì của người ấy. *Cái gì một người có thì những người khác không có, và khi ấy họ còn ít thứ hơn để sắp xếp.* Bạn đã thấy đúng điều này ở F1, với năm gói trên năm chỗ (@sec:cha-five-packets).

Với bàn đông hơn, hãy dùng lại mẹo dấu chấm và vạch ở đó. Viết $M$ mảnh giấy và $N-1$ cái vạch thành một hàng, bạn được
$$ W = \frac{(N+M-1)!}{M!\,(N-1)!} $$
cách. Với ba người và ba mảnh, đó là $5!/(3!\,2!) = 10$. Với mười người và 30 mảnh, đó là 211 915 132. Vòng tròn chia đều là một trong số ấy.

## Vì sao cách nào cũng có cùng xác suất {#sec:bol-doors}

Còn thiếu một mắt xích. Ta đếm các cách, nhưng trò chơi lại đi theo các lượt rút. Trò chơi có ghé qua mọi cách thường xuyên như nhau không? Chương 1 đã coi điều này là một giả thiết cho chất khí (@law:thr-equal-ways). Với trò chơi thì ta *chứng minh* được, và chứng minh ấy chỉ là nhìn vào những cánh cửa.

Hãy coi mỗi cách là một căn phòng. Một lượt rút làm chuyển một mảnh giấy là một cánh cửa sang phòng khác. @fig:bol-doors vẽ ngôi nhà của ba người chơi. Chỉ cần hai điều.

- *Cửa nào cũng mở được cả hai chiều.* Nếu 4 đưa cho 7, thì lượt sau có thể là "7 đưa cho 4", và bạn về lại chỗ cũ. Hai lượt rút ấy có cùng một xác suất, 1 trên 100.
- *Vậy phòng nào cũng có số cửa vào bằng số cửa ra,* và mọi cửa được dùng thường xuyên như nhau.

::: figure fig:bol-doors {fig=p6-02-doors-between-ways width=1}
Mười cách của ba người chơi là mười căn phòng, còn những lượt rút dẫn từ cách này sang cách kia là cửa. Cửa nào cũng được đi theo cả hai chiều với cùng một xác suất.
:::

Bây giờ đặt thật nhiều vòng tròn người chơi cạnh nhau, và để cách nào cũng có mặt nhiều như nhau. Sau một lượt rút, vài vòng tròn đã rời mỗi phòng và vài vòng khác đi vào, số ra bằng số vào. Không có gì thay đổi. Vậy "mọi cách nhiều như nhau" là một trạng thái đứng yên, còn mọi trạng thái khác cứ bị trộn cho đến khi về đó. Trong @fig:bol-doors, từ phòng nào bạn cũng đi được đến mọi phòng khác, nên không phần nào của ngôi nhà bị bỏ trống.

Luật chơi công bằng với các *cách*. Nó chưa bao giờ hứa sẽ công bằng với từng người chơi ở từng lúc.

## Những cột thấp dần {#sec:bol-bars}

::: example ex:bol-ten-players (Mười người chơi)
Trong 211 915 132 cách, bao nhiêu cách để một người chơi chọn trước trắng tay? Khi ấy chín người kia chia nhau cả 30 mảnh, cho $38!/(30!\,8!) = 48\,903\,492$ cách. Tỉ lệ là
$$ \frac{\qty{48903492}{}}{\qty{211915132}{}} = \qty{0.231}{}, $$
và với mười người chơi, điều đó nghĩa là trung bình có 2,31 người không có mảnh nào. Cũng phép đếm ấy cho một, hai và nhiều mảnh hơn cho kết quả

| Số mảnh trong tay | 0 | 1 | 2 | 3 | 4 | 5 trở lên |
| ----------------------------- | ------ | ------ | ------ | ------ | ------ | ------ |
| 10 mảnh trong trò chơi | 4,74 | 2,63 | 1,39 | 0,70 | 0,33 | 0,22 |
| 20 mảnh trong trò chơi | 3,10 | 2,22 | 1,56 | 1,08 | 0,73 | 1,31 |
| 30 mảnh trong trò chơi | 2,31 | 1,82 | 1,43 | 1,11 | 0,86 | 2,48 |

*Nhìn lại.* Mỗi hàng cộng lại được mười người chơi, không kể phần làm tròn. Ở hàng nào con số đầu tiên cũng lớn nhất.
:::

Vậy đây là câu trả lời cho câu hỏi trước mục này. Với hai mảnh cho mỗi người, phần lớn người chơi giữ *không mảnh nào*. Không phải hai, là số trung bình.

::: figure fig:bol-bars {fig=p6-02-bars-of-the-game width=1}
Số người chơi trung bình có 0, 1, 2 mảnh hoặc nhiều hơn, đếm qua mọi cách. Mười người chia nhau 10, 20 hoặc 30 mảnh giấy.
:::

Hãy nhìn các bậc giữa những cột trong @fig:bol-bars. Với 30 mảnh, mỗi cột cao chừng 0,79 cột trước nó: 0,789; 0,784; 0,778. Với mười mảnh, các cột thấp đi nhanh hơn: 0,556; 0,529; 0,500. Bàn nghèo thì giảm dốc, bàn giàu thì giảm thoai thoải. Từ bậc này sang bậc kia, thừa số gần như không đổi, chỉ nhỏ đi một chút vì mười người chơi thì chưa phải là đông.

Nhìn từ phía một người chơi, thừa số ấy từ đâu ra? Muốn *xuống* một mảnh, số của bạn phải được rút lần thứ nhất. Chỉ cần bạn có mảnh nào đó và người khác nhận. Muốn *lên* một mảnh, số của bạn phải được rút lần thứ hai, và người cho phải có gì để cho. Nếu người cho đang trắng tay thì bậc lên ấy hỏng. Vì vậy bậc lên hiếm hơn bậc xuống, đúng bằng tỉ lệ những người kia có gì để cho. Với 30 mảnh, chín người kia không trắng tay trong 0,789 số trường hợp. Đó chính là thừa số đầu tiên.

## Người thì đổi mà hình thì còn {#sec:bol-shape-stays}

Bạn có thể nghĩ người nghèo cứ nghèo mãi. @fig:bol-shape-stays theo dõi một người chơi qua 2000 lượt rút. Rồi trong một thời gian dài hơn nhiều, hình ấy hỏi người này đã có từng số mảnh bao nhiêu lần.

::: figure fig:bol-shape-stays {fig=p6-02-people-change-shape-stays width=1}
Trái: số mảnh giấy của một người chơi trong 2000 lượt rút. Phải, các cột: trong 200 000 lượt rút, cũng người ấy có 0, 1, 2 mảnh hoặc nhiều hơn thường xuyên đến đâu. Phải, các chấm: phép đếm qua mọi cách. Một chương trình đã rút các số.
:::

Người chơi này giàu, rồi trắng tay, rồi còn giàu hơn với 13 mảnh, rồi lại trắng tay hết lần này đến lần khác. Không có tầng lớp người chơi nghèo nào cả. Nhưng các cột của một người chơi này trong một thời gian dài chính là các cột của cả bàn ở một thời điểm. Vì thế nhà hoá học nói được về "những phân tử nhiều năng lượng" như thể chúng là một nhóm. Đúng là một nhóm, nhưng thành viên thì lúc nào cũng thay đổi.

::: pitfall pit:bol-fair-share (Cơ hội bằng nhau, phần bằng nhau?)
"Luật chơi công bằng, vậy mọi người phải có như nhau." Trong câu này, hai điều khác nhau mang cùng một tên. *Cơ hội* bằng nhau ở mỗi lượt rút là điều có trong luật. *Phần* bằng nhau là một kết quả, và là một kết quả hiếm: một cách trong 212 triệu cách. Người trắng tay không phải vì chơi kém.
:::

::: check chk:bol-next-bar
Trong @fig:bol-check-next-bar có ba cột đầu của một bàn rất đông, còn cột thứ tư thì thiếu. Cột ấy phải cao bao nhiêu? Và ở bàn này, trung bình mỗi người có nhiều hơn hay ít hơn một mảnh?
:::

::: figure fig:bol-check-next-bar {fig=p6-02-check-next-bar width=1}
Một bàn đông với 1000 người chơi. Có các cột cho 0, 1 và 2 mảnh. Cột cho 3 mảnh thì thiếu.
:::
