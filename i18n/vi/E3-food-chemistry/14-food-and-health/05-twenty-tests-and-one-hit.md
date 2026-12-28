---
title: Hai mươi phép thử và một lần trúng
source: content/E3-food-chemistry/14-food-and-health/05-twenty-tests-and-one-hit.md
source_hash: a9d46ae7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nhóm không bao giờ bằng nhau đến từng người, kể cả khi lá thăm chia chúng ra và không ai nhận được gì. Vì vậy một nghiên cứu cần một quy tắc nói từ chênh lệch nào trở đi thì ta thôi tin vào may rủi. Quy tắc quen thuộc là một giá trị $p$ dưới 0,05 (@def:two-p-value). Nghe thì nghiêm. Mục này cho thấy chuyện gì xảy ra với nó khi có người hỏi nhiều câu.

## Một quy tắc có lỗ hổng {#sec:trl-five-percent}

Hãy đọc quy tắc ấy theo chiều ngược lại. Khi chẳng có gì xảy ra, một chênh lệch được coi là thật vẫn xuất hiện trong 5 của 100 nghiên cứu. Đó chính là *nghĩa* của 0,05. Đó là phần báo động giả mà ta chấp nhận từ trước.

Một báo động giả trong hai mươi lần là cái giá phải chăng cho một câu hỏi. Nhưng ai lại chỉ hỏi một câu? Một nghiên cứu thuần tập đã hỏi người ta về 100 thức ăn và đã đếm 10 bệnh thì có trong tay một nghìn cặp. Nếu thức ăn chẳng có tác động nào lên bất cứ thứ gì, vẫn sẽ có khoảng năm mươi lần trúng. Lần nào cũng có một $p$ nhỏ, và lần nào cũng có thể thành một dòng tít.

## Hai mươi lần không có gì {#sec:trl-twenty-times}

Xác suất có ít nhất một lần trúng giả là bao nhiêu?

::: law law:trl-many-tests (Nhiều phép thử) {lean="none: quy tắc nhân cho các biến cố độc lập" evidence=lab:trl-twenty-foods}
Giả sử $n$ phép thử độc lập với nhau, và khi không có gì để tìm thì mỗi phép thử cho một lần trúng giả với xác suất $\alpha$. Khi ấy xác suất có ít nhất một lần trúng giả là
$$P = 1 - (1-\alpha)^n .$$ {#eq:trl-many}
:::

Lí do thì ngắn. Một phép thử im lặng với xác suất $1-\alpha$. Cả $n$ phép thử im lặng với xác suất $(1-\alpha)^n$, vì xác suất của các biến cố độc lập nhân với nhau. "Ít nhất một lần trúng" là toàn bộ phần còn lại.

::: example ex:trl-twenty-tests (Hai mươi thức ăn và không tác động nào)
*Câu hỏi.* Hai mươi thức ăn chẳng gây ra gì cả. Mỗi thứ được thử một lần, với giới hạn 0,05. Xác suất có ít nhất một lần trúng là bao nhiêu? Trung bình có mấy lần trúng?

*Hướng làm.* Đặt $n = 20$ và $\alpha = 0{,}05$ vào @eq:trl-many. Với số trung bình thì nhân.

*Lời giải.* $0{,}95^{20} = 0{,}36$, vậy $P = 1 - 0{,}36 = 0{,}64$. Trung bình là $20 \times 0{,}05 = 1$.

*Kiểm tra.* Với $n = 1$, công thức cho 0,05, đúng như phải thế. Với $n = 100$, nó cho 0,994, gần như chắc chắn và không bao giờ quá 1.

*Điều này có nghĩa là:* trong ba lượt như thế thì khoảng hai lượt có người viết được: "Nghiên cứu tìm thấy tác động của thức ăn." Phép tính trong nghiên cứu là đúng. Điều còn thiếu là câu "và mười chín thứ khác thì không cho thấy gì".
:::

Câu này trả lời câu hỏi thứ hai ở trang mở đầu: trong khoảng 64 của 100 lượt.

::: figure fig:trl-twenty {fig=e3-14-twenty-tests width=1 interactive=twenty-tests-again}
Hai mươi thức ăn không có tác động nào, mỗi thứ thử một lần. Mỗi dấu là chênh lệch giữa hai nhóm, tính bằng độ không đảm bảo của nó. Những dấu nằm ngoài dải trông như thật. Vẽ bằng số ngẫu nhiên của máy tính. Trên bản web, bạn chọn số thức ăn đem thử rồi rút lại.
:::

::: figure fig:trl-false-hit {fig=e3-14-chance-of-a-false-hit width=1}
Xác suất có ít nhất một lần trúng giả theo số phép thử, với giới hạn 0,05. Nó vượt một nửa ở 14 phép thử.
:::

Có hai lối ra thành thật. Người ta có thể nêu *một* câu hỏi trước khi nghiên cứu bắt đầu, trong một danh sách công khai, rồi trả lời đúng câu ấy. Hoặc người ta có thể hỏi nhiều câu và siết giới hạn chặt hơn, chẳng hạn lấy 0,05 chia cho số phép thử. Với hai mươi phép thử thì đó là 0,0025, và theo @eq:trl-many, xác suất có một lần trúng giả nào đó lại trở về khoảng 0,05.

## Cả cuốn sách nấu ăn {#sec:trl-cookbook}

Trong các bài báo thật thì chuyện này trông ra sao? Năm 2013, hai nhà nghiên cứu lấy một cuốn sách nấu ăn, mở ngẫu nhiên các công thức và ghi ra năm mươi nguyên liệu thường gặp. Rồi họ tìm các nghiên cứu về ung thư và từng nguyên liệu ấy. Với 40 trong 50 nguyên liệu, họ tìm thấy vài nghiên cứu. Họ gom được 264 kết quả riêng lẻ. Trong 103 kết quả, nguyên liệu đi cùng với nhiều ung thư hơn, trong 88 kết quả thì với ít hơn, và chỉ 73 kết quả không tìm thấy điều gì rõ ràng. Trong bốn tác động thì ba có chỗ dựa yếu về mặt con số, hoặc không có chỗ dựa. Và khi người ta gộp nhiều nghiên cứu về một nguyên liệu lại với nhau, tác động phần lớn trở nên nhỏ [@schoenfeld2013].

Vậy gần như thứ gì trong bếp cũng đã có báo cáo là gây ung thư hoặc bảo vệ khỏi ung thư, và với nhiều thứ thì có báo cáo theo cả hai hướng. Điều này không nói rằng chẳng thức ăn nào đáng kể. Nó nói báo cáo đầu tiên về một thức ăn đáng giá bao nhiêu.

Bạn thấy vì sao tờ báo của bạn cứ mỗi thứ Hai lại đổi ý. Nó in những báo cáo *đầu tiên*. Nghiên cứu lớn hơn, muộn hơn và tẻ nhạt hơn, nơi người ta gộp chúng lại, thì không có dòng tít nào để viết.

## Một nghiên cứu là một nghiên cứu {#sec:trl-one-study}

Người cẩn thận làm gì với mười nghiên cứu về cùng một câu hỏi? Họ vẽ chúng cái này dưới cái kia. Mỗi nghiên cứu là một vạch ngang. Dấu là kết quả của nó, và chiều dài của vạch là khoảng 95 phần trăm. Nghiên cứu nhỏ có vạch dài và nhảy từ trái sang phải. Nghiên cứu lớn có vạch ngắn và đứng sát nhau. Ở dưới cùng là kết quả chung. Hình vẽ như thế gọi là *biểu đồ rừng* (forest plot), và @exr:trl-eight-studies có một cái.

Kết quả chung vẫn có thể sai. Nếu cả mười đều là nghiên cứu thuần tập, có thể tất cả cùng mang một yếu tố gây nhiễu, và khi ấy vạch ở dưới cùng thì chính xác mà sai. Và những nghiên cứu không tìm thấy gì thường nằm lại trong ngăn kéo. Một chồng nghiên cứu chỉ tốt bằng thói quen tệ nhất của nó.

Còn một lỗ hổng nữa. Đôi khi một nghiên cứu quá nhỏ nên không thấy được điều nó tìm. Khi ấy nó không tìm thấy gì, và tờ báo viết "không có tác động". Nhưng "chúng tôi không tìm thấy chênh lệch" và "không có chênh lệch" là hai câu khác nhau. Muốn phân biệt 5 trong 100 với 5,9 trong 100 ở phần lớn các lần thử, người ta cần khoảng 10 000 người trong mỗi nhóm (@exr:trl-how-many-people). Một nghiên cứu với 200 người thì không nói được gì về điều này, theo hướng nào cũng vậy.

::: check chk:trl-many-tests
1. Một công ty thử một loại trà với 14 chứng khó chịu, mỗi chứng với giới hạn 0,05. Loại trà ấy chẳng gây ra gì. Xác suất có ít nhất một lần trúng là bao nhiêu?
2. Một bài báo cho biết sô-cô-la đi cùng với ít lần cảm hơn ở phụ nữ trên 50 tuổi sống ở thành phố, $p = 0{,}04$. Bạn sẽ hỏi gì trước tiên?
3. "Một nghiên cứu với 30 người không tìm thấy tác động nào của thức ăn. Vậy thức ăn ấy không có tác động." Sai ở đâu?
:::

**Nếu không có nó.** Hãy bỏ thói quen hỏi hai lần đi. Chênh lệch thật và chênh lệch do may rủi sẽ được in cạnh nhau, và không ai biết cái nào là cái nào. Điều tách chúng ra thì tẻ nhạt: có người làm lại đúng việc ấy.
