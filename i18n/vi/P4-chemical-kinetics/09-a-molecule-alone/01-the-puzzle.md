---
title: Câu đố
source: content/P4-chemical-kinetics/09-a-molecule-alone/01-the-puzzle.md
source_hash: 0bb4332d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một giai đoạn duy nhất của một phân tử: đó là việc đơn giản nhất mà một phân tử có thể làm. Nó mở ra, hoặc nó vỡ ra, hoặc nó biến thành thứ khác. Tại sao đây lại là một câu đố?

::: definition def:alo-unimolecular (Phản ứng đơn phân tử) {lean="none: một định nghĩa"}
Trong một **phản ứng đơn phân tử**, một phân tử tự nó biến đổi, qua con đèo của riêng nó. Nó vỡ ra, hoặc các nguyên tử của nó sắp xếp lại. Không phân tử nào khác thuộc về cái đi qua đèo.
:::

Từ này nói về một *sự việc*, còn "bậc một" nói về một *phép đo* (@def:fas-order ở P2). Hai thứ thường đi cùng nhau, và chương này hỏi khi nào chúng không đi cùng nhau.

## Bậc một nói điều gì {#sec:alo-order-one}

Bậc một nghĩa là hằng số không phụ thuộc vào việc có bao nhiêu khí. Năm 1921, Daniels và Johnston để $\ce{N2O5}$ vỡ ra trong một bình, lúc thì có ít, lúc thì có nhiều [@daniels1921]. Đây là sáu lần chạy của họ.

| nhiệt độ | áp suất ban đầu, kPa | $k$, 1/s |
| --- | --- | --- |
| 65 °C | 4,3 | $5{,}75 \times 10^{-3}$ |
| 65 °C | 42,6 | $4{,}83 \times 10^{-3}$ |
| 65 °C | 92,8 | $4{,}88 \times 10^{-3}$ |
| 45 °C | 12,6 | $4{,}88 \times 10^{-4}$ |
| 45 °C | 45,4 | $5{,}15 \times 10^{-4}$ |
| 45 °C | 46,4 | $4{,}90 \times 10^{-4}$ |

Ở 65 °C, áp suất tăng lên hơn 20 lần. Một giai đoạn của hai hạt sẽ làm hằng số này lớn gấp hơn 20 lần. Vậy mà nó *nhỏ đi* một chút, 15 phần trăm, và chất khí loãng nhất là khó đo nhất. Vậy chất khí này có bậc một, trong chừng mực mà các lần chạy này nói được (@fig:alo-order-one-over-a-range).

::: figure fig:alo-order-one-over-a-range {fig=p4-09-order-one-over-a-range width=0.97}
Các hằng số của năm 1921 theo áp suất ban đầu, mỗi hằng số được chia cho trung bình ở nhiệt độ của nó. Chấm: đo được [@daniels1921]. Đường màu xám cho thấy một giai đoạn của hai hạt sẽ làm gì.
:::

(Bạn đã biết từ Chương 6 rằng đằng sau sự phân huỷ này có ba giai đoạn. Năm 1921 không ai biết điều đó, và mọi người coi nó là một giai đoạn duy nhất. Ta hãy cùng nghĩ như họ một lúc. Với giai đoạn đầu tiên, sự mở ra, câu đố vẫn như thế, và @sec:alo-why-so-late trở lại với sự khác nhau này.)

Bậc một cho bạn biết mỗi phân tử dùng thời gian của mình thế nào. Trong mỗi giây, mỗi phân tử có cùng một khả năng nhỏ để ra đi, và nó đã đợi bao lâu cũng không quan trọng. Thời gian đợi trung bình là $1/k$ (@eq:req-mean-time ở F1). Ở 25 °C, đó là 8 giờ.

## Một hạt nhân và một phân tử {#sec:alo-nucleus-molecule}

Một hạt nhân cư xử cũng như thế: cùng một khả năng trong mỗi giây, và không có trí nhớ. Vậy sao không nói rằng một phân tử "phân rã"? Vì @fig:alo-nucleus-and-molecule.

::: figure fig:alo-nucleus-and-molecule {fig=p4-09-nucleus-and-molecule width=0.95}
Nhanh gấp bao nhiêu lần so với ở 25 °C? Hằng số của một hạt nhân đứng yên, còn hằng số của $\ce{N2O5}$ tăng 144 lần khi lên đến 65 °C. Chấm: các giá trị trung bình của năm 1921 [@daniels1921]. Đường: tính ra.
:::

Từ 25 đến 65 °C, hằng số của $\ce{N2O5}$ tăng 144 lần. Năng lượng hoạt hoá là 103,6 kJ/mol, và đó là một cái giá mà một phân tử phải *trả*. Một phân tử có năng lượng bình thường của căn phòng không trả nổi. Trong khoảng $10^{18}$ phân tử chỉ có một phân tử trả được.

Bây giờ câu đố đã rõ nét. Hãy viết ra ba câu:

1. *Một phân tử phải có nhiều năng lượng thì mới vỡ ra được.* Nhiệt độ nói thế.
2. *Nó nhận năng lượng này từ một ai khác.* Nó không tạo ra năng lượng được.
3. *Không có ai khác tham gia.* Bậc nói thế.

Nếu "một ai khác" ấy là một phân tử thứ hai, thì khí nhiều gấp đôi nghĩa là số cú va chạm nhiều gấp đôi. Số phân tử nhận được năng lượng phải gấp đôi, và hằng số phải gấp đôi. Nhưng không phải thế. Vậy năng lượng đến từ đâu?

## Ánh sáng từ thành bình? {#sec:alo-light}

Năm 1919, nhà vật lí Jean Perrin viết một bài báo dài với tên "Matière et lumière", vật chất và ánh sáng [@perrin1919]. Ý nghĩ gắn với tên ông là thế này. Một bức tường ấm phát sáng. Trong phòng ta không thấy ánh sáng ấy, vì nó là hồng ngoại, nhưng nó có ở đó. Nó tràn đầy mọi cái bình, và nó không để ý bên trong có bao nhiêu khí. Nếu một phân tử lấy năng lượng từ *ánh sáng* này, thì ba câu trên hợp với nhau. Nhiệt độ có tác dụng, vì tường ấm hơn thì phát sáng mạnh hơn. Năng lượng đến từ bên ngoài. Và bậc là một, vì ánh sáng là như nhau cho mỗi phân tử, trong khí loãng cũng như trong khí đặc.

Đó là một ý nghĩ hay, vì nó giải thích mọi điều đã biết, và vì bạn có thể thử nó. Ta hãy làm việc đó.

::: example ex:alo-light-test (Có đủ ánh sáng không?)
*Cần gì.* Một gói ánh sáng phải mang theo cả cái giá ấy. Với 103,6 kJ/mol, đó là bước sóng 1155 nm hoặc ngắn hơn.

*Có gì.* Định luật của vật phát sáng ở 25 °C cho số gói như thế. Mỗi mét vuông bị $2{,}2 \times 10^{7}$ gói đập vào trong một giây. Cũng trong thời gian ấy, $3 \times 10^{27}$ phân tử không khí đập vào nó.

*Một phân tử bắt được gì.* Giả sử một phân tử bắt được mọi gói đến gần nó, trên một diện tích 0,35 nm², từ mọi phía. Thế là rộng rãi rồi. Nó bắt được $4 \times 2{,}2\times10^{7} \times 0{,}35\times10^{-18} = 3 \times 10^{-11}$ gói trong một giây. Vậy nó phải đợi 1000 năm.

*Chất khí của năm 1921* đợi 8 giờ. Ánh sáng yếu hơn mức cần một triệu lần.
:::

Còn một phép thử thứ hai, và bạn không cần phòng thí nghiệm cho nó. Hãy đặt cái bình ra nắng. Mỗi giây Mặt Trời gửi $3{,}5 \times 10^{21}$ gói loại này tới mỗi mét vuông. Đó là gấp $1{,}6 \times 10^{14}$ lần số mà thành bình gửi tới cùng mét vuông ấy. Thành bình chiếu từ mọi phía còn Mặt Trời chỉ từ một phía, nên với một phân tử thì vẫn là gấp $4 \times 10^{13}$ lần. Nếu ánh sáng từ thành bình cần 8 giờ, thì ánh nắng phải làm xong trong chưa đến một nanô giây (@fig:alo-light-from-the-walls). Không ai thấy chuyện gì như thế.

::: figure fig:alo-light-from-the-walls {fig=p4-09-light-from-the-walls width=1}
Ý nghĩ của năm 1919 và hai phép thử. Các con số là số gói ánh sáng dưới 1155 nm, trên một mét vuông trong một giây. Tính cho một vật phát sáng ở 25 °C và cho Mặt Trời ở phía trên không khí.
:::

Vậy là ý nghĩ ấy đã chết. Nó cho đúng bậc và đúng cách thay đổi theo nhiệt độ, thế mà vẫn sai một triệu lần. Hãy nhớ trường hợp này khi có ai nói rằng một cơ chế "giải thích được số liệu". Cơ chế này giải thích *hình dạng*. *Độ lớn* là một câu hỏi riêng, và lúc nào bạn cũng nên hỏi câu ấy.

Đó không phải là một ý nghĩ ngớ ngẩn. Nó được bàn trong các tạp chí nghiêm túc suốt gần mười năm [@zambelli2012]. Nó chỉ đúng chỗ: năng lượng phải đến từ đâu đó. Câu trả lời đứng vững được thì đến từ một người đã giữ lại các cú va chạm.

## Có một chữ đi quá nhanh {#sec:alo-one-word}

Hãy trở lại với ba câu ấy và câu đứng sau chúng. "Số cú va chạm nhiều gấp đôi, nên hằng số phải gấp đôi." Có một chữ nấp trong đó. Bạn có tìm ra không?

Đó là chữ *nên*. Nhiều cú va chạm hơn thì cho năng lượng đến nhiều phân tử hơn, điều này đúng. Nhưng các cú va chạm còn làm gì nữa? Hãy nghĩ về điều đó trước khi đọc tiếp.

::: check chk:the-puzzle
1. Một chất khí vỡ ra với bậc một. Hằng số của nó là 0,002 mỗi giây. Thời gian đợi trung bình là bao nhiêu? Nó là bao nhiêu khi đã hút ra một nửa lượng khí?
2. Trong ba điều quan sát được ở @fig:alo-check-puzzle, điều nào cùng với bậc một là nguyên nhân của cả câu đố? Hai điều kia nói gì?
3. Một giai đoạn cần 200 kJ/mol. Ánh sáng nào sẽ phải làm việc này? Từ một bức tường ở 25 °C, ánh sáng ấy nhiều hơn hay ít hơn so với trường hợp 103,6 kJ/mol?
4. Tại sao Mặt Trời là một phép thử khắc nghiệt đến thế cho ý nghĩ về thành bình?
:::

::: figure fig:alo-check-puzzle {fig=p4-09-check-puzzle width=1}
Dành cho câu hỏi 2 của phần tự kiểm tra. Ba điều quan sát được ở một chất khí đang vỡ ra.
:::
