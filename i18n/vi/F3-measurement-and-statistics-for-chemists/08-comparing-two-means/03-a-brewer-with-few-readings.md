---
title: Một người làm bia với ít số đọc
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/03-a-brewer-with-few-readings.md
source_hash: 4484dfd6
translator: agent:vi-2026-12
reviewed_by: ""
---

William Gosset, người bạn đã gặp ở @sec:rep-wider-factor, làm việc cho một xưởng bia và viết dưới tên "Student". Bài báo năm 1908 của ông bàn về những thí nghiệm không thể lặp lại nhiều lần. Ông kể ra các thí nghiệm hoá học, sinh học, và nhất là phần lớn thí nghiệm trên đồng ruộng [@student1908]. Một thửa ruộng cho một vụ mỗi năm, dù người làm thống kê có muốn gì đi nữa. @fig:two-few-samples có năm ví dụ trong bài báo của ông. Danh sách dài nhất có mười một mục, và danh sách ngắn nhất có hai.

::: figure fig:two-few-samples {fig=f3-08-few-samples width=0.95}
Student có ít số đọc đến mức nào. Mỗi chấm là một lần so sánh hai cách xử lí trong một ví dụ của bài báo. Dữ liệu: [@student1908].
:::

Ông cần khả năng xảy ra của một chênh lệch từ một danh sách như thế. Dùng hình chuông thì dễ, nhưng ở đây hình chuông sai. Bạn biết lí do từ Chương 7: $u$ đến từ cùng một ít số đọc với chênh lệch, và nó có thể quá nhỏ do may rủi.

## Tỉ số có đường cong riêng {#sec:two-ratio-curve}

Hãy nhìn lại $t$ trong @eq:two-t. Trong đó có hai thứ phụ thuộc vào may rủi. Chênh lệch ở trên phân tán, và $u$ ở dưới cũng phân tán. Khi một $u$ nhỏ gặp một chênh lệch hơi lớn, $t$ trở nên rất lớn. Với ba mươi số đọc, chuyện này hầu như không xảy ra, vì khi đó $u$ đã được biết rõ. Với ba số đọc thì nó hay xảy ra.

@fig:two-student-and-bell cho biết hay đến mức nào. Hãy lấy hai nhóm không có khác biệt thật nào, và hỏi $t$ vượt quá 2 bao nhiêu lần, về phía nào cũng tính. Với hình chuông là 5 trên 100 trường hợp. Nếu đằng sau $s$ có ba khoảng cách tự do thì là 14 trên 100. Vượt quá 3 thì hình chuông có 3 trường hợp trong một nghìn, còn với ba khoảng cách tự do thì có 58. Vậy một chênh lệch $3u$ từ một nhúm số đọc không phải là phép lạ.

::: figure fig:two-student-and-bell {fig=f3-08-student-and-bell width=0.85}
Tỉ số $t$ vượt quá 2 và vượt quá 3 bao nhiêu lần, về phía nào cũng tính, khi không có khác biệt thật. Các con số là số trường hợp trên 1000. Hình chuông là giới hạn khi số đọc nhiều vô tận.
:::

## Đếm các khoảng cách tự do {#sec:two-free-distances}

Đường cong phụ thuộc vào một con số, và đó không phải là số lượng số đọc. Đó là số khoảng cách được tự do, như ở @sec:sca-one-less. Với một danh sách $N$ số đọc thì là $N - 1$, vì các khoảng cách đến trung bình cộng lại bằng không, và khoảng cuối suy ra được từ các khoảng kia.

Hai nhóm có hai trung bình, nên mỗi nhóm mất một khoảng cách. Hai nhóm năm số đọc có $4 + 4 = 8$ khoảng cách tự do (@fig:two-free-distances). Ta viết $\nu$ cho số bậc tự do, và với hai nhóm cùng loại thì
$$ \nu = (N_1 - 1) + (N_2 - 1) = N_1 + N_2 - 2. $$ {#eq:two-nu}

::: figure fig:two-free-distances {fig=f3-08-free-distances width=0.9}
Hai nhóm năm kết quả từ thanh hợp kim, theo đơn vị 0,001 phần trăm, và khoảng cách của chúng đến trung bình của nhóm. Trong mỗi nhóm, bốn khoảng cách có thể là số nào cũng được. Khoảng thứ năm, trong ô để trống, phải đưa tổng về không. Dữ liệu: [@youden1984, Table 6].
:::

## Từ t đến khả năng {#sec:two-t-to-chance}

::: law law:two-student (Khả năng xảy ra của một tỉ số t) {evidence=xp:two-two-roads lean="none: một bảng số cho các số đọc từ một hình chuông; công thức của đường cong không được dùng"}
Lấy hai nhóm có cùng số lượng số đọc từ cùng một hình chuông, và các số đọc không phụ thuộc vào nhau. Khi đó $\lvert t\rvert$ lớn ít nhất bằng số trong bảng với khả năng $P$ ghi ở đầu cột. Hàng là số bậc tự do $\nu$ theo @eq:two-nu.

| $\nu$ | $P = 0{,}10$ | 0,05 | 0,02 | 0,01 | 0,002 |
| --- | --- | --- | --- | --- | --- |
| 2 | 2,92 | 4,30 | 6,96 | 9,92 | 22,33 |
| 3 | 2,35 | 3,18 | 4,54 | 5,84 | 10,21 |
| 4 | 2,13 | 2,78 | 3,75 | 4,60 | 7,17 |
| 5 | 2,02 | 2,57 | 3,36 | 4,03 | 5,89 |
| 6 | 1,94 | 2,45 | 3,14 | 3,71 | 5,21 |
| 7 | 1,89 | 2,36 | 3,00 | 3,50 | 4,79 |
| 8 | 1,86 | 2,31 | 2,90 | 3,36 | 4,50 |
| 9 | 1,83 | 2,26 | 2,82 | 3,25 | 4,30 |
| 10 | 1,81 | 2,23 | 2,76 | 3,17 | 4,14 |
| 18 | 1,73 | 2,10 | 2,55 | 2,88 | 3,61 |
| vô tận | 1,64 | 1,96 | 2,33 | 2,58 | 3,09 |
:::

Chương trình của chúng tôi đã tính bảng này, và nó khớp với bảng trong sổ tay của NIST, viện tiêu chuẩn của Hoa Kỳ [@nistttable]. Cũng vậy, giá trị $P$ cho $t = 3{,}250$ và chín bậc tự do là 0,010 ở đó và ở đây. Sổ tay cho khả năng ở một phía của đường cong, nên ở đó hãy tìm một nửa giá trị $P$ của bạn.

Để dùng bảng, hãy đến hàng có $\nu$ của bạn và tìm hai số nằm hai bên giá trị $t$ của bạn. Đầu các cột của chúng là các giới hạn cho $P$. Nếu bạn có $t = 2{,}7$ và $\nu = 8$ thì $P$ nằm giữa 0,05 và 0,02. Phần lớn trường hợp như thế là đủ. Một bảng tính cho chính con số ấy: hàm `T.DIST.2T` với 2,7 và 8 trả lời 0,027.

@fig:two-map-of-p là bảng ấy vẽ thành bản đồ. Các đường dốc xuống ở bên trái và gần như nằm ngang ở bên phải. Ở bên trái, thêm một số đọc có ích cho bạn hơn là một chênh lệch lớn hơn.

::: figure fig:two-map-of-p {fig=f3-08-map-of-p width=1}
Bản đồ của $P$. Mỗi đường nối các giá trị $t$ có cùng $P$. Các chấm là mười chênh lệch trống của thanh hợp kim. Một trong mười chấm nằm ngay trên đường 0,05, do may rủi. Mũi tên cho biết quả cầu ở đâu, cao hơn hình này rất nhiều.
:::

## Hai con đường đến một khả năng {#sec:two-two-roads}

Bây giờ ta có hai đường đến một giá trị $P$. Một đường chia bài và không biết gì về hình chuông. Đường kia dùng một đường cong gắn với hình chuông. Nếu cả hai đều đúng thì chúng phải khớp nhau, và thanh hợp kim cho phép ta thử điều đó.

::: experiment xp:two-two-roads (Mười chênh lệch trống qua hai con đường)
Lấy mười chênh lệch của @xp:two-empty-gaps, làm từ thanh hợp kim của Youden [@youden1984, Table 6]. Mỗi chênh lệch có hai nhóm năm kết quả, nên $\nu = 8$. Hãy tính $P$ một lần từ $t$ và đường cong Student. Rồi tính lại bằng cách đi qua 252 cách chia mười kết quả thành hai phần năm.

Có một chi tiết cần quyết định. Các kết quả đi theo bước 0,001 phần trăm, nên nhiều lần chia có chênh lệch đúng bằng chênh lệch thật. Đường cong không biết đến các bước. Trong phép so sánh này, ta đếm mỗi lần bằng nhau như thế là một nửa.

Với chênh lệch có $t = 2{,}39$, đường cong cho 0,044 và phép đếm cho 0,048. Với $t = 1{,}01$ thì là 0,34 và 0,35. Trong chín trên mười trường hợp, hai con số cách nhau nhiều nhất là 0,06. Trong một trường hợp chúng chẳng giống nhau chút nào: 0,63 theo đường cong và 0,87 theo các lá bài.
:::

@fig:two-two-roads có đủ cả mười. Trường hợp lạ kia đáng để xem kĩ. Trong nhóm thứ hai của nó, bốn kết quả nằm giữa 63 và 66, còn kết quả thứ năm là 82. Không hình chuông nào có độ phân tán của bốn kết quả kia lại cho ra một số như vậy. Vậy chỗ duy nhất mà hai con đường rẽ ra là chỗ các số đọc không giống một hình chuông. Chương 10 bàn về những số đọc như thế.

::: figure fig:two-two-roads {fig=f3-08-two-roads width=0.75}
Khả năng $P$ của mười chênh lệch, theo đường cong Student và theo cách chia bài. Trên đường chéo, hai giá trị bằng nhau. Chấm nằm xa đường chéo là nhóm có một kết quả ở xa các kết quả khác. Dữ liệu: [@youden1984, Table 6].
:::

Còn quả cầu thì sao? Đường cong cho $P$ khoảng một phần mười triệu. Các lá bài đã cho một trên 6435, và chúng không thể cho ít hơn, vì không còn cách chia nào nữa. Đừng coi khác biệt ấy là tin mới về nitơ. Đường cong được tính cho tận mép ngoài cùng của hình chuông, và từ tám lần nạp thì không ai biết được hình chuông có còn đúng ở ngoài đó không. Nên viết "$P$ nhỏ hơn 0,001". Lập luận không mạnh hơn nhờ có thêm số không.

::: check chk:a-brewer-with-few-readings
1. Hai nhóm bốn số đọc có $t = 2{,}6$. Giá trị $P$ nằm giữa hai số nào ở đầu bảng?
2. Vì sao với hai nhóm năm số đọc, $\nu$ bằng 8 chứ không bằng 9?
3. Một người bạn dùng hình chuông cho hai nhóm ba số đọc và thấy $t = 2{,}5$ "có ý nghĩa ở mức 5 phần trăm". Bảng nói gì?
4. Phép đếm cho hai nhóm ba số đọc không bao giờ cho được $P$ dưới 0,10. Đường cong thì có thể. Đường cong biết điều gì mà các lá bài không biết?
:::

Có một điều trong định luật không hợp với quả cầu. Nó nói "từ cùng một hình chuông", tức một độ phân tán cho cả hai nhóm. Các lần nạp từ hợp chất phân tán gấp mười lần các lần kia, và một bên có tám lần, bên kia có bảy. Với những nhóm như thế, ta cần thêm một bước.
