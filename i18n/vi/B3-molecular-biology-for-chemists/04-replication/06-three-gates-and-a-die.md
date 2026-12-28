---
title: Hai cổng và một con xúc xắc
source: content/B3-molecular-biology-for-chemists/04-replication/06-three-gates-and-a-die.md
source_hash: b0e515ea
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số do một chương trình đã chơi trò này 20 000 lần đưa ra. Chưa có người nào làm bài thực hành này.

::: lab lab:rpl-three-gates (Hai cổng và một con xúc xắc) {kind=activity materials="paper 4 pieces, dice 1 piece" kit=kitchen adult=true}

**Câu hỏi.** Một trăm tấm thẻ ra khỏi một cỗ máy, và 72 tấm trong đó sai. Hai người kiểm tra tồi đứng thành một hàng. Bao nhiêu tấm thẻ sai lọt qua cả hai? Tôi đoán ______.

::: safety
- *Kéo* cắt đứt tay. Trẻ em chỉ cắt khi có người lớn ngồi bên cạnh, và không ai đi lại với cái kéo đang mở.
- *Không có trẻ dưới sáu tuổi và không có con vật nào* ở trong phòng, vì con xúc xắc và các mẩu giấy nhỏ có thể bị nuốt hoặc làm nghẹt thở. Không ai cho xúc xắc vào miệng. Làm xong thì tìm lại con xúc xắc, nhặt hết giấy và cất kéo đi.
- *Làm xong*, giấy bỏ vào thùng rác dành cho giấy.
- *Gọi số cấp cứu ngay* khi có người bị nghẹn hoặc không thở được. **Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số ấy vào đây trước khi bắt đầu: ______
:::

Bạn cần bốn tờ giấy, kéo, một cây bút chì và một con xúc xắc. Bài này mất khoảng 40 phút. Hai người làm nhanh hơn một người.

**Các tấm thẻ.** Gấp mỗi tờ giấy nhiều lần cho đến khi thấy 32 ô, rồi cắt rời các ô ra. Bạn cần 100 tấm thẻ. Vẽ một dấu chéo lên 72 tấm, đó là các chữ sai. Vẽ một dấu móc lên 28 tấm còn lại, đó là các chữ đúng. Xáo chúng lên.

::: figure fig:rpl-paper-gates {fig=b3-04-paper-gates width=1}
Các tấm thẻ và quy tắc của hai cổng. Một tấm thẻ sai chỉ qua được cổng khi gieo ra 1.
:::

**Lượt thứ nhất: cổng không bao giờ làm hại thẻ đúng.**

1. Lấy tấm thẻ đầu tiên. Nếu nó có dấu móc thì đặt nó lên chồng "qua".
2. Nếu nó có dấu chéo thì gieo xúc xắc. Ra 1 thì nó sang chồng "qua". Ra số khác thì nó sang chồng "ra ngoài".
3. Làm như thế với cả 100 tấm thẻ. Đếm các dấu chéo đã qua.
4. Lấy chồng "qua" và cho nó đi qua cổng thứ hai, với cùng quy tắc và gieo lại từ đầu. Đếm lại các dấu chéo.

**Lượt thứ hai: cổng phải trả giá.**

5. Gộp cả 100 tấm thẻ lại và xáo lên. Quy tắc cho dấu chéo vẫn như cũ.
6. Bây giờ dấu móc cũng phải gieo. Ra 6 thì cổng ném nó ra ngoài do nhầm.
7. Cho các tấm thẻ đi qua cả hai cổng. Sau mỗi cổng, đếm các dấu móc và các dấu chéo đã qua.

| | Dấu chéo | Dấu móc |
| --- | --- | --- |
| lúc bắt đầu | 72 | 28 |
| lượt thứ nhất, sau cổng 1 | ______ | 28 |
| lượt thứ nhất, sau cổng 2 | ______ | 28 |
| lượt thứ hai, sau cổng 1 | ______ | ______ |
| lượt thứ hai, sau cổng 2 | ______ | ______ |
:::

Trong nhà không có xúc xắc? Hãy dùng các lần gieo này, do một chương trình tạo ra, và đọc chúng từng dòng một. Ở mỗi cổng, cho các dấu chéo đi trước rồi đến các dấu móc.

41236 41313 54151 56625 53253 54516

61553 43262 54114 51562 61521 52454

44556 44143 21446 41424 55312 11262

62223 22655 55433 34444 64443 51343

16552 51265 35163 51152 61325 31146

56625 32315 16525 66211 51362 52316

16131 45333 33123 41531 31652 34124

43513 43323 41216 12545 12261 66335

## Hãy so sánh {#sec:rpl-gates-compare}

*Các dấu chéo.* Mỗi cổng để lọt một trong sáu. Vậy bạn chờ đợi $72/6 = 12$ sau cổng thứ nhất và $12/6 = 2$ sau cổng thứ hai. Hai cổng cùng nhau để lọt một trong 36, và đó là tích của @law:rpl-product-of-errors.

*Con số của bạn sẽ không phải là 12 và 2.* Xúc xắc không có trí nhớ và không có kế hoạch. Trong mười ván thì có chín ván, con số thứ nhất nằm giữa 7 và 17, còn con số thứ hai nằm giữa 0 và 5. Cứ tám ván thì có một ván không còn dấu chéo nào sau cổng thứ hai. Khi ấy đừng nghĩ rằng các cổng của bạn hoàn hảo. Các số nhỏ hay nhảy. Các lần gieo in ở trên cho 14 và 3 trong lượt thứ nhất.

*Các dấu móc.* Một cổng giữ lại năm trong sáu. Bạn chờ đợi 23 sau cổng thứ nhất và 19 sau cổng thứ hai. Vậy trung bình một phần ba số thẻ tốt của bạn nằm trong chồng bị loại. (Các lần gieo in ở trên nhẹ tay hơn, với 22 và 21.) Đó là cái giá của lần nhìn thứ hai (@sec:rpl-race).

*Hãy nhìn chồng thẻ lúc cuối.* Ở lượt thứ hai có khoảng 19 dấu móc và 2 dấu chéo. Lúc bắt đầu chỉ có 28 trong 100 tấm thẻ là đúng, và bây giờ là 9 trong 10. Hai người kiểm tra tồi đã làm được điều này.

## Xúc xắc không cho thấy được gì {#sec:rpl-gates-limits}

*Các con số vừa quá dễ dãi vừa quá khắc nghiệt.* Một cái túi thật để lọt một trong 100 000, không phải một trong sáu. Với các con số thật, bạn sẽ cần nhiều thẻ hơn số giấy có trong nhà mới thấy được một dấu chéo.

*Cái giá quá cao.* Ở đây, một thẻ đúng bị mất với một trong sáu lần gieo. Trong các số tròn của @ex:rpl-race, đó là một trong hai mươi, và không có gì mất hẳn, vì chữ ấy lại đi vào. Các dấu móc của bạn thì không quay lại.

*Các cổng không nói chuyện với nhau.* Lần gieo nào cũng mới, vì vậy hai cổng không phụ thuộc vào nhau. Các lần kiểm tra thật có thể bị ngập (@sec:rpl-take-away). Bạn sẽ đổi quy tắc ra sao để cổng thứ hai biết mệt? Hãy thử: sau ba dấu chéo liền nhau, cổng thứ hai cho tấm thẻ kế tiếp đi qua mà không cần gieo.
