---
title: Những mũi tên của nước đá
source: content/P6-statistical-thermodynamics/09-leftover-entropy/06-arrows-of-ice.md
source_hash: 8cefb47a
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong 256 cách có mười tám cách hợp lệ. Bạn có tìm được hết bằng tay không? Và khi bạn gieo các mũi tên một cách ngẫu nhiên, chúng có hiện ra nhiều như chúng phải hiện ra không? Cả hai việc đều không cần đến nước đá.

**Chưa có người nào làm thử.** Một chương trình đã gieo và đã đếm.

::: lab lab:lef-arrows-of-ice (Mười tám cách làm nước đá) {kind=home kit=kitchen materials="paper 1 piece, coin 1 piece"}

Bạn cần một tờ giấy, một cây bút chì có tẩy, và một đồng xu.

::: safety {}

- **Đồng xu:** hãy làm bài này ở nơi không có trẻ dưới sáu tuổi và không có con vật nào trong phòng. Trẻ nhỏ hay chó có thể bỏ đồng xu vào miệng. Chỉ dùng một đồng, và cất nó vào ví khi làm xong.
- **Sàn nhà:** hãy tung đồng xu ở độ cao một bàn tay trên mặt bàn. Nếu nó rơi xuống sàn thì nhặt lên ngay, để không ai giẫm phải.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn ra hay văng ra được.
- **Dọn dẹp:** bỏ tờ giấy vào thùng rác, hoặc vào chỗ gom giấy vụn.
- **Khi cần giúp:** nếu có ai nuốt phải đồng xu, bị nghẹn hay không thở được thì gọi ngay số cấp cứu. **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

*Vẽ tấm.* Hãy chép lại @fig:lef-lab-sheet. Bốn điểm đứng thành một hình vuông: 1 và 2 ở trên, 3 và 4 ở dưới. Tám đoạn nối chúng với nhau. Đoạn nào đi ra khỏi tấm thì đi vào lại ở mép đối diện, nên mỗi chữ cái chỉ *một* đoạn nối.

| Đoạn nối | A | B | C | D | E | F | G | H |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
| từ | 1 | 2 | 3 | 4 | 1 | 3 | 2 | 4 |
| đến | 2 | 1 | 4 | 3 | 3 | 1 | 4 | 2 |

Mũi tên trên A, B, C hay D chỉ sang phải (R) hoặc sang trái (L). Mũi tên trên E, F, G hay H chỉ xuống (D) hoặc chỉ lên (U).

1. *Dự đoán.* Bạn gieo cả tám mũi tên một cách ngẫu nhiên, 100 lần. Bao nhiêu lần bạn sẽ được một tấm hợp lệ, có hai mũi tên vào và hai mũi tên ra ở cả bốn điểm?
2. *Đi săn.* Hãy đặt các mũi tên bằng bút chì sao cho cả bốn điểm đều hợp lệ. Viết cách ấy ra bằng tám chữ cái, chẳng hạn RRRR DDDD. Rồi tìm cách tiếp theo. Hãy cho mình một khắc, tức là mười lăm phút.
3. *Kiểm tra danh sách.* Cách nào trong đó cũng hợp lệ chứ? Có cách nào ghi hai lần không? Hãy đảo *mọi* mũi tên của một cách hợp lệ: cách mới có trong danh sách của bạn không?
4. *Gieo.* Với mỗi đoạn nối, từ A đến H, hãy tung đồng xu. Mặt ngửa là R hoặc D, mặt sấp là L hoặc U. Rồi nhìn bốn điểm. Chỉ cần một điểm hỏng là lần gieo hỏng, và bạn không phải nhìn tiếp nữa. Hãy gieo mười lần.
5. *Gieo thêm.* Hãy tiếp tục với các chữ số in ở dưới, mỗi nhóm tám chữ số là một lần gieo. Chữ số chẵn là R hoặc D, chữ số lẻ là L hoặc U. Hãy làm từ hai hàng trở lên, hoặc chia các hàng cho cả lớp.
6. *Đếm.* Có bao nhiêu lần gieo hợp lệ, trong bao nhiêu lần? Hãy so với $18/256$ và với dự đoán của bạn.

:::

::: figure fig:lef-lab-sheet {fig=p6-09-lab-sheet-of-arrows width=1}
Tấm của bài thực hành. Trái: tấm còn trống với tám đoạn nối. Phải: cách RRRR DDDD làm ví dụ. Các đầu màu nhạt cho biết một đoạn nối đi vào lại ở đâu.
:::

| Hàng | Năm lần gieo, mỗi lần tám mũi tên |
| ----: | :--------------------------------------------- |
| 1 | 79542205 87915890 62762230 12891614 33614364 |
| 2 | 50306067 20361901 93350128 08197836 16319229 |
| 3 | 00489249 01632980 58991519 57363906 95061337 |
| 4 | 45144180 06867539 16316858 52424002 42192000 |
| 5 | 73649054 27842184 11672869 24997510 48221230 |
| 6 | 32779886 12879481 09968488 81984132 11770709 |
| 7 | 05373599 73099190 66911309 21105978 87015150 |
| 8 | 77926721 53723311 01115107 83513048 30749018 |
| 9 | 60475930 42402560 41057369 57956631 44779977 |
| 10 | 62560512 58033521 57996385 10867358 81704831 |
| 11 | 30501252 18666982 85543569 29292040 47861442 |
| 12 | 87732525 90845092 81725382 63839608 05750567 |
| 13 | 63812915 43782808 53200993 54254601 63770522 |
| 14 | 93896826 06246729 18784459 58030874 13037144 |
| 15 | 43026455 58280231 03047558 11662039 28965358 |
| 16 | 86028547 44686105 36457516 82115670 46164397 |
| 17 | 29034081 99037916 84218842 62347478 58709871 |
| 18 | 16517298 92768719 80479194 82405878 55225557 |
| 19 | 15419440 96714637 46780321 91114074 07221411 |
| 20 | 24543337 98364736 14422099 62771919 66852353 |

Table: Một trăm lần gieo, làm bằng một chương trình với số khởi đầu cố định là 9. Không lần nào bị bỏ đi.

## Kết quả ra sao {#sec:lef-lab-result}

Hãy đi săn cho xong rồi mới đọc tiếp. Đây là danh sách đầy đủ. Các nhóm là các nhóm của @ex:lef-two-by-two.

| Cách | A B C D | E F G H |
| ---: | :------------------ | :------------------ |
| 1 | R R R R | D D D D |
| 2 | R R L L | D D D D |
| 3 | L L R R | D D D D |
| 4 | L L L L | D D D D |
| 5 | R R R R | D D U U |
| 6 | R R L L | D D U U |
| 7 | L L R R | D D U U |
| 8 | L L L L | D D U U |
| 9 | L R R L | D U U D |
| 10 | R L L R | U D D U |
| 11 | R R R R | U U D D |
| 12 | R R L L | U U D D |
| 13 | L L R R | U U D D |
| 14 | L L L L | U U D D |
| 15 | R R R R | U U U U |
| 16 | R R L L | U U U U |
| 17 | L L R R | U U U U |
| 18 | L L L L | U U U U |

Table: Tất cả 18 cách hợp lệ, với các mũi tên từ A đến D và từ E đến H. Các cách từ 1 đến 4 không có mũi tên nào chỉ lên, các cách từ 15 đến 18 không có mũi tên nào chỉ xuống.

Nếu bạn tìm được ít hơn, hãy xem mình thiếu những cách nào. Có lẽ phần lớn mọi người bắt đầu bằng những hàng có mọi mũi tên cùng chiều. Cách 9 và cách 10 không có hàng nào như thế, và chúng rất dễ bị bỏ sót.

**Các lần gieo.** Tỉ lệ các cách hợp lệ là $18/256 = 7{,}0$ %. Vậy 100 lần gieo trung bình cho 7 lần hợp lệ, và độ phân tán là chừng 2,6 (@law:thr-width). Trong 100 lần gieo in ở trên có 8 lần hợp lệ: lần cuối của hàng 3, hai lần ở hàng 4, hai lần ở hàng 9, và mỗi hàng 15, 18 và 20 một lần. Với mười lần gieo của riêng mình, nhiều khi bạn chẳng thấy lần nào, và như thế không phải là làm sai.

**Các lần gieo dạy điều gì.** Việc gieo tìm ra *tỉ lệ* của các cách hợp lệ. Từ tỉ lệ ấy và 256 cách đặt, bạn được số cách: $0{,}08\times256 = 20$, chứ không phải 18. Với bốn phân tử thì đi săn tốt hơn. Với một tấm 100 phân tử, phải gieo hơn $10^{41}$ lần mới được một lần hợp lệ, nên gieo thì vô vọng, và chỉ một phép đếm khéo mới giúp được.
