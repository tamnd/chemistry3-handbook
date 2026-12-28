---
title: Mười sáu ô và một con xúc xắc trên bàn của bạn
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/07-a-grid-on-your-table.md
source_hash: f1142b3e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chương trình đã đếm 65 536 cách để có một con số, 0,856. Bạn có thể đến gần con số ấy với giấy, một con xúc xắc và một giờ kiên nhẫn. Các mảnh giấy của bạn theo cùng một quy tắc với những phân tử trong chương này, và bạn sẽ thấy không ai ra lệnh cả.

**Chưa có người nào làm thử.** Một chương trình đã chơi bài thực hành này, từng bước như ghi dưới đây.

::: lab lab:nei-sixteen-squares-and-a-die (Một cái lưới ở nhiệt độ của một con xúc xắc) {kind=home kit=kitchen materials="paper 2 pieces, dice 1 piece"}

Bạn cần hai tờ giấy, một cây bút chì, một cái thước, một cái kéo đầu tròn và một con xúc xắc. Nếu không có xúc xắc, hãy dùng danh sách in sẵn ở dưới.

::: safety {}

- **Con xúc xắc và các mảnh giấy là những vật nhỏ.** Chỉ làm bài này khi trong phòng không có trẻ dưới sáu tuổi và không có con vật nào. Trẻ nhỏ hoặc chó có thể cho con xúc xắc hay mảnh giấy vào miệng và bị hóc.
- **Kéo cũng cắt được ngón tay.** Hãy ngồi vào bàn mà cắt, và giữ tay kia ở phía sau lưỡi kéo. Trẻ em chỉ cắt khi có người lớn ngồi cạnh. Cất kéo đi trước lần gieo đầu tiên.
- **Sàn nhà:** gieo ở độ cao một bàn tay phía trên mặt bàn. Con xúc xắc hay mảnh giấy nào rơi xuống thì nhặt lên ngay, để không ai giẫm phải.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng ra.
- **Đếm lại khi xong:** một con xúc xắc và 16 mảnh giấy. Cất con xúc xắc vào hộp của nó. Bỏ giấy vào thùng rác, hoặc vào chỗ gom giấy vụn.
- **Khi cần giúp đỡ:** có người nuốt phải vật gì, bị hóc hoặc không thở được, hoặc chảy máu không cầm thì gọi số cấp cứu ngay. **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

*Chuẩn bị.* Kẻ một cái lưới bốn hàng bốn cột, mỗi ô 2,5 cm, như trong @fig:nei-lab-sheet. Đánh số các ô từ 1 đến 16, hết hàng này đến hàng khác. Cắt 16 mảnh giấy vuông 2 cm và tô sẫm một mặt của mỗi mảnh bằng bút chì. Đặt vào mỗi ô một mảnh, mặt sẫm ở trên.

1. *Dự đoán.* Sau mười lượt, bao nhiêu trong 16 mảnh sẽ sẫm? Và bao nhiêu lần cả 16 mảnh cùng màu?
2. *Một mảnh.* Bắt đầu với ô 1. Đếm xem bao nhiêu trong bốn láng giềng của nó cùng màu với nó. Các mép nối với nhau: láng giềng bên trái của ô 1 là ô 4, và láng giềng phía trên là ô 13.
3. *Quyết định.* Với 0, 1 hoặc 2 láng giềng cùng màu, lật mảnh giấy, không cần gieo. Với 3, gieo một lần, và lật nếu được mặt sáu. Với 4, gieo một lần. Được mặt sáu thì gieo lại, và lật nếu lần này cũng là mặt sáu. Trong mọi trường hợp khác, để nó yên.
4. *Một lượt.* Làm như thế với ô 2, ô 3, và cứ thế đến ô 16. Đó là một lượt. Các láng giềng được tính theo màu của chúng đúng lúc ấy.
5. *Khởi động.* Chơi năm lượt và không ghi gì cả. Chúng làm cái lưới quên đi cách bạn đã xếp nó.
6. *Chơi.* Chơi thêm mười lượt. Sau mỗi lượt, ghi lại bao nhiêu mảnh đang sẫm.
7. *Tính.* Ở mỗi lượt, lấy con số lớn hơn, sẫm hoặc nhạt. Trừ đi 8 rồi chia cho 8. Đó là điểm không kể dấu. Tìm trung bình của mười điểm ấy. Trong bao nhiêu lượt cả 16 mảnh cùng màu?

:::

::: figure fig:nei-lab-sheet {fig=p6-13-lab-sheet-grid width=1}
Tờ lưới của bài thực hành. Trái: 16 ô. Các số nhỏ ở ngoài lưới là những láng giềng qua các mép nối với nhau. Phải: việc phải làm với mỗi số láng giềng cùng màu.
:::

| Lượt | Hai lần gieo cho mỗi ô, từ ô 1 đến ô 16 |
| ----: | :------------------------------------------------ |
| 1 | 33 66 26 26 22 66 22 15 26 31 42 65 13 21 34 64 |
| 2 | 23 32 45 54 63 46 36 13 56 36 45 56 24 66 45 23 |
| 3 | 22 53 33 43 53 42 54 52 52 26 32 14 66 44 16 41 |
| 4 | 22 46 46 32 64 63 32 66 35 66 26 52 64 25 15 65 |
| 5 | 13 56 53 23 22 65 12 21 46 55 56 14 36 15 12 31 |
| 6 | 43 35 56 14 53 11 33 24 55 54 26 23 14 56 26 23 |
| 7 | 46 23 45 23 25 34 26 34 13 44 11 15 16 32 44 54 |
| 8 | 31 35 42 21 13 22 33 54 31 32 13 44 55 41 35 32 |
| 9 | 13 25 62 12 62 14 31 33 21 62 62 54 25 45 15 11 |
| 10 | 52 53 54 32 53 31 31 12 61 15 63 13 64 25 66 63 |
| 11 | 11 13 44 44 32 24 31 51 53 33 22 34 24 43 24 55 |
| 12 | 42 46 42 15 14 52 21 15 23 14 55 61 26 66 64 15 |
| 13 | 16 23 52 61 65 43 24 15 12 35 51 54 36 25 15 64 |
| 14 | 25 61 13 24 32 63 62 63 51 36 22 62 51 15 62 56 |
| 15 | 51 43 45 54 55 41 45 33 46 12 63 45 14 43 16 44 |

Table: Các lần gieo cho 15 lượt, do một chương trình làm ra với số khởi đầu cố định là 13. Cặp đầu tiên là của ô 1. Nếu bạn chỉ cần một lần gieo, hãy lấy chữ số đầu của cặp và bỏ qua chữ số thứ hai.

## Kết quả ra sao {#sec:nei-lab-result}

Hãy chơi xong ván của mình rồi mới đọc tiếp.

*Danh sách in sẵn.* Sau từng lượt trong 15 lượt, số mảnh sẫm là: 14, 14, 15, 14, 14 lúc khởi động, rồi 16, 16, 16, 16, 14, 16, 14, 16, 16, 16. Mười điểm ấy có trung bình 0,95, và cả 16 mảnh cùng màu trong 8 trên 10 lượt. Nếu bạn chơi theo danh sách mà được những số khác, hãy tìm lượt đầu tiên khác với chúng tôi.

*Phép đếm đủ.* Nó cho 0,856 làm điểm trung bình, và tất cả cùng màu trong 51 % thời gian. Vậy ván chơi in sẵn cao quá, và đó không phải là lỗi.

*Bạn có thể lệch bao xa?* Chúng tôi cho một chương trình tìm điều này mà không gieo lần nào, bằng cách theo dõi tỉ lệ của mọi cách từ lượt này sang lượt khác. Trong một trăm buổi tối, mỗi buổi mười lần ghi, chín mươi buổi kết thúc với điểm trung bình từ 0,65 đến 0,98, và với "tất cả cùng màu" trong 2 đến 8 lượt trên 10. Đó là một khoảng rộng. Mười lần ghi không giống như mười cái lưới mới, vì mỗi lượt bắt đầu ở chỗ lượt trước dừng lại. Ba buổi tối, hoặc ba người bạn, thu sự tản mát xuống còn khoảng 0,06.

*Nên để ý điều gì.* Phần lớn các lần gieo của bạn không đổi được gì, vì hầu như mảnh nào cũng nằm giữa những mảnh cùng màu. Rồi một mảnh lật ngược với cả bốn láng giềng, và bây giờ các láng giềng của nó chỉ cần một mặt sáu, không phải hai. Có khi chỗ hở khép lại ngay, có khi nó lớn lên thành một hòn đảo. Nếu may mắn, bạn thấy cả 16 mảnh chuyển sang nhạt. Trong quy tắc không có chữ nào nói "cùng nhau". Vậy mà chúng vẫn giữ lấy nhau.
