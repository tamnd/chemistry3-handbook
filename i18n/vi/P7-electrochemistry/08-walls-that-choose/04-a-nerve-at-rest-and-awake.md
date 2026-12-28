---
title: Dây thần kinh lúc nghỉ và lúc thức
source: content/P7-electrochemistry/08-walls-that-choose/04-a-nerve-at-rest-and-awake.md
source_hash: b3a5f107
translator: agent:vi-2026-12
reviewed_by: ""
---

Con mực phụt nước ra phía sau rồi biến mất. Mệnh lệnh cho việc ấy chạy dọc theo vài sợi thần kinh to [@wikipediasquid2026]. Với con mực, đó là cách để nhanh. Với những người nghiên cứu dây thần kinh, đó là một món quà, vì người ta luồn được một ống thuỷ tinh mảnh *vào trong* một sợi như thế.

Mục này đọc một bài báo [@hodgkin1949]. Đó là một thí nghiệm trên mô của một con vật, từ lâu rồi và trong một phòng thí nghiệm. Chúng ta dùng các con số của nó, và không ai lặp lại nó vì cuốn sách này. Cũng không ai gắn dây điện vào người hay vào con vật nào vì nó.

## Các con số {#sec:wal-numbers}

::: figure fig:wal-squid-numbers {fig=p7-08-squid-numbers width=1}
Các ion bên trong sợi và trong nước biển, theo các con số mà các tác giả dùng [@hodgkin1949], và điện áp mà ở đó mỗi ion sẽ dừng lại. Cột cuối tính cho 21 °C.
:::

Nước biển mặn hơn máu, nên mọi con số đều lớn hơn ở tế bào trong mục trước. Nhưng cách sắp xếp thì vẫn thế: ion potassium đông ở trong, ion sodium đông ở ngoài. Ion potassium cân bằng ở −90 mV, ion sodium ở +47.

Các tác giả đo ba điện áp, luôn là bên trong trừ bên ngoài. Các giá trị là trung bình của mười lăm sợi.

| trạng thái | đọc được, mV | tỉ số $P_{\ce{K}} : P_{\ce{Na}} : P_{\ce{Cl}}$ | tính ra, mV |
| ------------ | ------------ | ------------ | ------------ |
| khi nghỉ | −48 | 1 : 0,04 : 0,45 | −60 |
| đỉnh của tín hiệu | +40 | 1 : 20 : 0,45 | +38 |
| điểm thấp nhất sau đó | −62 | 1,8 : 0 : 0,45 | −75 |

Hãy đọc các tỉ số từ dòng này sang dòng kia. Khi nghỉ, ion sodium qua khó hơn ion potassium 25 lần. Ở đỉnh tín hiệu, nó qua *dễ* hơn 20 lần. Độ thấm của ion sodium đã tăng 500 lần, và bức tường vốn chọn ion potassium giờ lại chọn ion sodium. Một lát sau, ion sodium bị khoá ở ngoài, và ion potassium có nhiều cửa hơn lúc nghỉ.

::: figure fig:wal-one-number-changes {fig=p7-08-one-number-changes width=1}
Một tín hiệu do bức tường thay đổi mà có. Ở trên: độ thấm của ion sodium và của ion potassium theo thời gian, một diễn biến do chúng tôi tự nghĩ ra giữa các tỉ số của bài báo. Ở dưới: điện áp mà @eq:wal-goldman cho ở mỗi lúc. Các nồng độ suốt thời gian ấy vẫn như cũ.
:::

*Thay đổi đầu tiên đã là toàn bộ ý tưởng.* Mở cửa cho ion sodium, và điện áp chạy từ gần điện áp cân bằng này đến gần điện áp cân bằng kia. Đóng cửa lại, và nó chạy về. Không nồng độ nào phải thay đổi vì việc đó.

## Khớp đến đâu? {#sec:wal-how-good}

Hai trong ba giá trị tính ra lệch 12 hoặc 13 mV. Hãy tìm lí do trước khi bạn gọi đó là một thuyết tồi.

*Chỗ tiếp xúc.* Ống thuỷ tinh trong sợi chứa nước biển. Nơi nước biển chạm vào chất lỏng của sợi có một chỗ giáp ranh giữa hai chất lỏng (@der:sit-junction). Nó có điện áp riêng, và đồng hồ chỉ tổng. Các tác giả không đo được nó. Họ nói rằng 11 mV sẽ giải thích được lúc nghỉ, và một ước lượng thô cho 14. Nếu mọi số đọc âm hơn 11 mV, ba giá trị sẽ là −59, +29 và −73. Khi ấy lúc nghỉ và điểm thấp nhất khớp, còn đỉnh thì không.

*Chiều cao.* Chiều cao của tín hiệu, từ lúc nghỉ đến đỉnh, không vướng chuyện này, vì điện áp ở chỗ tiếp xúc biến mất khi ta lấy hiệu. Đồng hồ nói 88 mV, và phương trình nói 98.

*Các tỉ số.* Chúng từ đâu ra? Các tác giả thử hết số này đến số khác cho đến khi phương trình khớp. Vậy cái bảng không phải là phép thử cho phương trình. Muốn thử thì cần nước mới. Bạn sẽ làm việc ấy ở bài thực hành trên giấy, với chín loại nước.

Hodgkin và Katz gọi phương trình là "không hơn một phép gần đúng thô". Hãy tin lời họ: mô hình giải thích được chiều và độ lớn, còn mười milivôn cuối cùng thì không.

## Những cánh cửa có chốt {#sec:wal-gate}

Làm sao một bức tường đổi ý được trong một phần mười của một phần nghìn giây? Cửa là những phân tử lớn, gọi là [kênh]{.idx}. Có kênh lúc nào cũng mở. Kênh khác có một phần đậy cái lỗ lại, và phần ấy mang điện tích. Khi điện áp của tường thay đổi, điện trường mạnh của @sec:wal-field đẩy phần mang điện sang chỗ khác, và cửa mở ra.

::: figure fig:wal-channel-with-a-gate {fig=p7-08-channel-with-a-gate width=1}
Một cánh cửa cho ion sodium trong tường, đóng khi nghỉ và mở trong lúc có tín hiệu. Đây là hình phác: hình dạng và số điện tích là do chúng tôi tự nghĩ ra.
:::

Bây giờ hãy xem điều gì theo sau. Một cú đẩy nhỏ làm bên trong bớt âm một chút. Vài cánh cửa cho ion sodium mở ra. Ion sodium đi vào và làm bên trong bớt âm hơn nữa, nên thêm nhiều cửa mở. Sự thay đổi tự nuôi chính mình, như một đám lửa. Trong các bản ghi của các tác giả, chỗ dốc nhất tăng 630 V mỗi giây. Với tốc độ ấy, đi hết chiều cao chỉ mất 0,14 ms.

Bài báo năm 1949 không nhìn thấy cửa. Nó thấy các điện áp trong những loại nước khác nhau, rồi kết luận rằng trong chốc lát ion sodium phải qua dễ hơn. Một cánh cửa trông thế nào là câu chuyện dành cho các tập về tế bào sống.

## Tín hiệu đi tiếp {#sec:wal-moves-on}

Mỗi chỗ trên sợi đều có hàng xóm. Nơi bên trong đã thành dương, điện tích lan theo nước mặn bên trong sang chỗ kế tiếp. Ở đó, nó làm bên trong bớt âm, và cửa ở đó mở ra. Cứ thế tín hiệu chạy dọc sợi, và chỗ nào cũng dựng nó lại từ đầu. Vì vậy, nó không nhỏ dần trên đường đi.

Trong một sợi nửa milimét, tín hiệu đi khoảng 25 m trong một giây [@wikipediasquid2026]. Với một làn sóng của những cánh cửa thì thế là nhanh, với điện thì thế là chậm. Không ion nào đi cùng tín hiệu. Mỗi ion chỉ đi vài nanômét, xuyên qua tường.

::: figure fig:wal-signal-moves-on {fig=p7-08-signal-moves-on width=1}
Điện áp dọc theo một sợi ở bốn lúc, cách nhau một phần nghìn giây. Hình dạng là của tín hiệu tự nghĩ ra trong @fig:wal-one-number-changes, và nó đi với 25 m/s. Còn chính các ion thì chỉ đi xuyên qua tường.
:::

## Một tín hiệu tốn bao nhiêu {#sec:wal-one-signal}

Hãy đếm một lần nữa, lần này với điện dung mà các tác giả dùng cho sợi, 1,5 µF/cm². Với 88 mV, điện tích là $1{,}3\times10^{-7}$ C trên mỗi xentimét vuông, tức là $1{,}4\times10^{-12}$ mol ion.

::: figure fig:wal-ions-of-one-signal {fig=p7-08-ions-of-one-signal width=1}
Lượng ion sodium phải đi vào cho một tín hiệu 88 mV, ở một sợi to và một sợi mảnh. Sợi mảnh được tính với cùng điện dung. Các dòng ion đo được thì lớn hơn, vì có một ít ion potassium đi ra trong lúc ion sodium còn đang vào.
:::

Trong sợi to, ion sodium bên trong tăng 0,0001 mmol/L, từ 72 mmol/L. Phải mất chừng 300 000 tín hiệu mới dùng hết một phần mười ion potassium của nó. Vậy một dây thần kinh có bơm đã chết vẫn còn chạy được lâu. Con số này là giới hạn dưới của số ion, vì hai dòng ion chồng lên nhau. Trong sợi to của mực nang, một họ hàng của mực ống, một tín hiệu tốn 3,7 picômol cho mỗi xentimét vuông tường, chứ không phải 1,4 [@wikipediasquid2026].

Sợi mảnh lại là chuyện khác. Nó có nhiều tường và ít nước. Trong một sợi dày một phần nghìn milimét, mỗi tín hiệu làm lượng ion potassium thay đổi một phần 6000, và sau vài trăm tín hiệu thì cái bơm phải làm xong việc của nó.

*Ý chính.* Khi nghỉ, bức tường chủ yếu cho ion potassium qua. Trong lúc có tín hiệu, nó chủ yếu cho ion sodium qua. Điện áp đi theo các cánh cửa, còn các nồng độ gần như không nhận ra điều gì.

::: check chk:a-nerve-at-rest-and-awake
1. Sợi nằm trong nước chỉ có một nửa ion sodium. Bạn dự đoán điều gì ở lúc nghỉ, và điều gì ở đỉnh tín hiệu?
2. Mọi cửa cho ion sodium mở ra, và cửa cho ion potassium đóng hết. Điện áp cao nhất mà tín hiệu có thể đạt tới là bao nhiêu?
3. "Tín hiệu là một dòng điện chạy dọc dây thần kinh như trong một sợi dây dẫn." Hãy nêu hai lí do để bác câu này.
4. Vì sao chiều cao của tín hiệu là một con số chắc hơn điện áp khi nghỉ?
:::

Nước mặn, gel, dây thần kinh: tất cả đều mềm và ướt. Bức tường cuối cùng của chương này thì cứng, và có thể bạn đã từng dùng nó.
