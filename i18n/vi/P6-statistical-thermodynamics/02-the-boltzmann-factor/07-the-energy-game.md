---
title: Trò chơi năng lượng
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/07-the-energy-game.md
source_hash: 1f24f736
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số bên dưới lấy từ một phép đếm và từ số ngẫu nhiên của một chương trình. Nếu bạn chơi, hãy cho chúng tôi biết tờ ghi của bạn có gì và bạn mất bao lâu.

Bạn đã biết phép đếm. Nhưng phép đếm không cho thấy cảnh chia đều lúc đầu tan ra thế nào và vì sao nó không trở lại. Muốn thấy thì bạn phải chơi. Bài này tốn hai tờ giấy và chừng một giờ, theo ước lượng của chúng tôi. Có thêm một người thì nhanh hơn và vui hơn.

::: lab lab:bol-the-energy-game (Mười người chơi, ba mươi mảnh giấy) {kind=home kit=kitchen materials="paper 2 piece, paper-bag 1 piece"}

Bạn cần hai tờ giấy, một cây bút chì, một cây thước, kéo đầu tròn, và một túi giấy hoặc một phong bì to.

::: safety {}

- **Kéo cắt được cả ngón tay.** Hãy ngồi vào bàn mà cắt, và để tay kia ở phía sau lưỡi kéo. Trẻ em chỉ cắt khi có người lớn ngồi cạnh. Cất kéo đi trước lượt rút đầu tiên.
- **Trẻ nhỏ:** hãy làm ở nơi không có trẻ dưới sáu tuổi và không có con vật nào trong phòng. Trẻ nhỏ hay cho mảnh giấy vào miệng. Đếm đủ 30 mảnh vuông và 10 lá thăm trước và sau khi chơi.
- **Sàn nhà:** giấy rơi trên sàn nhẵn thì trơn. Mảnh nào rơi, hãy nhặt lên ngay.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng ra.
- **Ngồi lâu:** sau 100 lượt rút, hãy đứng dậy đi lại vài phút.
- **Dọn dẹp:** bỏ tất cả giấy vào thùng rác, hoặc vào chỗ gom giấy vụn.
- **Khi cần giúp:** gọi ngay số cấp cứu khi có người bị hóc, không thở được, hoặc chảy máu mà không cầm được. **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

1. Hãy viết ra một dự đoán. Sau một thời gian dài, bao nhiêu trong mười người chơi không có mảnh nào? Bao nhiêu người có từ năm mảnh trở lên?
2. Vẽ mười vòng tròn lên tờ giấy thứ nhất, mỗi vòng rộng chừng 5 cm, và đánh số từ 0 đến 9. Đó là những người chơi.
3. Cắt tờ giấy thứ hai lấy 30 mảnh vuông chừng 2 cm, và đặt ba mảnh vào mỗi vòng tròn.
4. Cắt mười lá thăm cỡ gần bằng thế, viết các số từ 0 đến 9 lên đó, gấp đôi lại một lần và bỏ vào túi.
5. Lắc túi rồi rút một lá thăm. Người chơi này cho. Bỏ lá thăm lại vào túi, lắc, rồi rút lần nữa. Người chơi này nhận.
6. Chuyển một mảnh từ người cho sang người nhận. Nếu người cho không có mảnh nào, hoặc cả hai lần là cùng một người, thì không có gì chuyển đi. Vẫn tính đó là một lượt rút.
7. Cứ mỗi lượt rút, gạch một vạch để đếm. Sau 200 lượt, hãy ghi xem bao nhiêu người chơi có 0, 1, 2, 3, 4 mảnh và nhiều hơn. Đó là lần ghi thứ nhất.
8. Chơi tiếp, và cứ sau 20 lượt lại ghi một lần, cho đến khi có mười lần ghi. @fig:bol-lab-sheet có một tờ để ghi.
9. Cộng từng cột của tờ ghi rồi chia cho mười.

:::

::: figure fig:bol-lab-sheet {fig=p6-02-lab-sheet-game width=1}
Tờ ghi kết quả. Dòng đầu đã được điền làm mẫu, theo các chữ số ngẫu nhiên ở trang này chứ không phải từ một ván chơi thật.
:::

## Không cần túi {#sec:bol-lab-digits}

Bạn không cắt hay vẽ được, hoặc muốn làm nhanh hơn? Hãy dùng các cặp số bên dưới. Chữ số thứ nhất của mỗi cặp là người cho và chữ số thứ hai là người nhận. Vậy 52 nghĩa là người chơi số 5 đưa một mảnh cho người chơi số 2. Có 380 cặp, mỗi dòng 20 cặp. Một chương trình đã tạo ra chúng với số khởi đầu cố định là 7. Bạn có thể ghi số mảnh giấy của từng người thành một danh sách, bằng bút chì và cục tẩy.

| Lượt rút | Hai mươi cặp |
| :--------- | :------------------------------------------------------------ |
| 1 đến 20 | 52 60 18 15 90  83 01 66 13 18  60 91 39 09 96  03 08 24 62 81 |
| 21 đến 40 | 94 82 19 93 51  81 90 93 78 65  79 75 43 23 19  48 75 74 91 18 |
| 41 đến 60 | 62 52 76 01 89  55 59 79 71 14  71 04 97 46 50  75 29 17 03 42 |
| 61 đến 80 | 36 67 12 76 84  26 84 65 63 21  22 33 07 92 44  02 68 59 95 28 |
| 81 đến 100 | 90 78 66 66 17  60 31 37 21 59  01 09 28 15 90  13 96 24 59 57 |
| 101 đến 120 | 11 77 77 41 21  54 72 80 38 52  80 84 14 85 25  38 88 53 93 36 |
| 121 đến 140 | 33 87 50 04 74  39 57 55 13 13  73 53 79 90 75  11 63 72 65 16 |
| 141 đến 160 | 76 12 22 02 97  29 97 52 88 20  01 82 63 30 43  48 39 54 86 20 |
| 161 đến 180 | 57 98 68 28 28  80 72 90 22 27  91 80 58 88 71  80 33 40 18 78 |
| 181 đến 200 | 01 75 98 98 34  78 87 83 84 83  72 61 67 51 36  13 41 25 24 27 |
| 201 đến 220 | 31 67 23 26 86  56 35 51 50 58  77 06 58 94 81  13 11 44 02 42 |
| 221 đến 240 | 64 62 88 97 51  40 26 14 01 41  93 14 17 05 86  49 20 83 12 40 |
| 241 đến 260 | 23 44 83 47 82  45 04 00 08 83  87 37 16 78 68  43 35 32 65 02 |
| 261 đến 280 | 01 46 20 16 84  93 40 72 24 70  45 58 53 04 35  20 56 17 48 33 |
| 281 đến 300 | 80 14 12 69 06  04 43 19 82 96  57 24 92 08 68  28 89 09 31 00 |
| 301 đến 320 | 25 16 78 00 83  74 07 18 81 81  74 14 33 37 76  17 40 93 19 25 |
| 321 đến 340 | 44 99 20 70 74  13 74 84 77 71  83 41 70 47 18  74 63 31 91 28 |
| 341 đến 360 | 45 29 84 15 37  76 02 07 76 42  65 65 15 05 56  13 04 45 16 69 |
| 361 đến 380 | 15 64 04 10 42  34 68 53 56 06  88 31 06 79 24  70 82 27 65 44 |

Nếu bạn theo đúng danh sách mà không nhầm, thì sau lượt 200 mười người chơi có 8, 2, 0, 9, 9, 1, 1, 0, 0 và 0 mảnh. Sau lượt 380 họ có 0, 1, 2, 8, 8, 7, 2, 1, 0 và 1 mảnh. Trong 380 lượt ấy có 112 lượt không có gì chuyển đi.

## So sánh {#sec:bol-lab-compare}

Các con số dự đoán lấy từ phép đếm của @ex:bol-ten-players. Con số thứ hai cho biết trung bình của mười lần ghi lệch đi bao xa trong một phần ba số ván chơi, hoặc xa hơn. Chúng tôi tìm ra nó bằng nhiều ván chơi của một chương trình.

| Số mảnh trong tay | Dự đoán | Chữ số | Của bạn |
| ---------------------- | ------------ | ------------ | ------------ |
| 0 | 2,31 ± 0,55 | 2,4 | |
| 1 | 1,82 ± 0,40 | 1,9 | |
| 2 | 1,43 ± 0,38 | 1,5 | |
| 3 | 1,11 ± 0,39 | 1,0 | |
| 4 | 0,86 ± 0,36 | 0,6 | |
| 5 trở lên | 2,48 ± 0,38 | 2,6 | |

::: figure fig:bol-lab-means {fig=p6-02-lab-means width=1}
Trung bình của mười lần ghi theo các chữ số ngẫu nhiên là các dấu chéo, còn những con số dự đoán là các cột. Các đường mảnh cho biết trung bình của mười lần ghi lệch đi bao xa.
:::

Các độ lệch khá lớn. Mười người chơi là một đám đông nhỏ, và hai lần ghi chỉ cách nhau 20 lượt rút thì còn giống nhau. Trong @fig:bol-lab-means, dấu chéo ở bốn mảnh thấp hơn cột, và điều ấy không có nghĩa gì. Thứ bạn thấy được trong một giờ là *hình dạng*. Không ai đứng yên ở gần ba, các cột thấp thì đông, và hai hoặc ba người giữ phần lớn các mảnh giấy.

Hãy nhìn lại các vạch đếm của bạn. Cảnh chia đều lúc đầu biến mất khi nào? Trong nhiều ván chơi của một chương trình, có 0,3 người trắng tay sau 10 lượt, 0,8 sau 20 lượt, 1,5 sau 40 lượt và 2,0 sau 100 lượt. Giá trị cuối cùng là 2,3. Vậy đường đến chỗ yên lúc đầu nhanh rồi sau đó chậm. Đến 200 lượt thì xong.

Còn vòng tròn của bạn có bao giờ trở lại cảnh mỗi người ba mảnh không? Cứ mỗi phút một lượt rút thì chuyện ấy xảy ra chừng một lần trong bốn trăm năm, như bạn ước lượng được ở @exr:bol-how-many-draws.

## Thay đổi một điều {#sec:bol-lab-change}

Hãy bớt đi 20 trong số 30 mảnh, và bắt đầu với mỗi người một mảnh. Viết ra dự đoán của bạn về số người trắng tay. Các cột sẽ thấp đi nhanh hơn hay chậm hơn? Trong hai bàn chơi, bàn nào lạnh hơn?
