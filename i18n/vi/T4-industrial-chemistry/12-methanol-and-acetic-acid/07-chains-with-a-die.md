---
title: Những mạch dài với một con xúc xắc
source: content/T4-industrial-chemistry/12-methanol-and-acetic-acid/07-chains-with-a-die.md
source_hash: f4c079b1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một kim loại làm ra các mạch không vạch kế hoạch cho chúng. Nó chỉ quyết định hết lần này đến lần khác: thêm một, hay dừng. Một con xúc xắc cũng làm được như thế. Vì vậy ngay tại bàn, bạn có thể làm ra một hỗn hợp giống như của nhà máy, và cân nó bằng cách đếm ô vuông.

::: lab lab:mtl-chains-with-a-die (Sự ngẫu nhiên tự làm được bao nhiêu?) {kind=activity kit=kitchen materials="dice 1 piece, paper 2 pieces"}

**Chưa có người nào làm thử.** Chúng tôi đã chơi bằng một chương trình nhỏ. Thời gian là ước đoán: 30 phút cho mỗi luật chơi.

Bạn cần một con xúc xắc, hai tờ giấy kẻ ô và một cây bút chì. Nếu không có xúc xắc, hãy dùng dãy số ở cuối khung này. Một máy tính đã tạo ra dãy ấy.

::: safety

- **Có trẻ nhỏ trong phòng:** một con xúc xắc có thể làm tắc đường thở của trẻ. Trong phòng không có trẻ dưới sáu tuổi và không có con vật nào, và không ai bỏ xúc xắc vào miệng. Hãy đếm nó trước khi bắt đầu và khi dừng lại: một.
- **Vứt bỏ:** giấy cho vào chỗ giấy bỏ đi.
- **Nếu có chuyện không hay:** nếu một đứa trẻ đã nuốt một con xúc xắc hoặc không thở được, hãy gọi số cấp cứu ngay. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Hãy viết số vào đây trước khi bắt đầu: ______
- Ở đây mọi thứ đều là giấy. Không cần hoá chất nào.

:::

::: figure fig:mtl-lab-dice-chains {fig=t4-12-lab-dice-chains width=1}
Luật chơi của lượt thứ nhất và ba mạch. Ra 1 đến 5 thì mạch thêm một ô vuông, ra 6 thì nó dừng. Mạch nào dừng ngay ở lần gieo đầu thì có một ô vuông.
:::

**Hãy đoán trước.** Bạn sẽ làm ra 40 mạch. Mạch dài nhất có bao nhiêu ô vuông? Tôi đoán: ______. Trong tất cả các ô vuông, bao nhiêu phần nằm trong những mạch có 5 đến 11 ô? Tôi đoán: ______ phần trăm.

**Lượt thứ nhất.**

1. Vẽ một ô vuông. Gieo xúc xắc. Ra 1, 2, 3, 4 hoặc 5 thì vẽ thêm một ô vuông bên cạnh, rồi gieo lại. Ra 6 thì mạch đã xong. Viết độ dài của nó bên cạnh.
2. Làm 40 mạch theo cách ấy, mạch này dưới mạch kia. Việc này cần khoảng 240 lần gieo.
3. Điền vào bảng. Cột thứ ba là khối lượng: tổng số ô vuông của tất cả các mạch trong hàng.

| Độ dài | Bao nhiêu mạch | Số ô vuông của chúng | Phần trăm của tất cả các ô |
| :----- | :-------------- | :------------ | :--------------------- |
| 1 | | | |
| 2 đến 4 | | | |
| 5 đến 11 | | | |
| 12 trở lên | | | |

**Lượt thứ hai.** Bây giờ kim loại kém hơn. Mạch chỉ dài thêm khi ra 1, 2, 3 hoặc 4, và dừng khi ra 5 hoặc 6. Lại làm 40 mạch, và một bảng thứ hai.

**Dãy số thay cho xúc xắc.** Hãy đọc từ trái sang phải, và ở lượt thứ hai lại đọc từ đầu.

66113 21655 42521 52141 15616 32612 44535 22151 11444 14311

22434 55254 31412 56133 35215 32156 31413 16316 24236 64626

23342 35346 32631 21563 11635 54533 61654 54642 24123 26626

41465 35331 41215 34322 41365 14125 21635 41235 26163 33226

65445 22323 66126 46155 33513 23311 41416 41366 62561 26512

:::

## Bạn sẽ thấy gì {#sec:mtl-dice-find}

Hãy che phần này lại cho đến khi bạn có hai cái bảng của mình.

Ở lượt thứ nhất, xác suất dài thêm là $\alpha = 5/6$, ở lượt thứ hai là $4/6$. @eq:mtl-chain-share cho các phần, và cột bên phải cho biết dãy số của chúng tôi đã cho gì.

| Độ dài | Công thức, 5/6 | Dãy của chúng tôi | Công thức, 4/6 | Dãy của chúng tôi |
| :----- | --: | --: | --: | --: |
| 1 | 3 % | 3 % | 11 % | 8 % |
| 2 đến 4 | 17 % | 17 % | 43 % | 39 % |
| 5 đến 11 | 42 % | 37 % | 41 % | 40 % |
| 12 trở lên | 38 % | 43 % | 5 % | 13 % |

*Số mạch và khối lượng.* Bạn có thấy bao nhiêu mạch chỉ có một ô vuông không? Trong 40 mạch của chúng tôi có 8 mạch như thế, và chúng giữ 3 phần trăm số ô vuông. Một ít mạch dài giữ phần lớn khối lượng. Một mạch của chúng tôi có 39 ô, gần một phần sáu của tất cả.

*Các con số của bạn sẽ khác,* và như thế là đúng. Bốn mươi mạch là ít. Trong 90 trên 100 ván chơi, hàng cuối của lượt thứ nhất nằm đâu đó giữa 16 và 56 phần trăm. Trong một giây, nhà máy làm ra nhiều mạch hơn số hạt cát trên một bãi biển, và ở đó công thức đúng chính xác.

*Phần giữa hầu như không xê dịch.* Luật chơi đổi, các mạch dài gần như biến mất, các mạch ngắn tăng gấp đôi, còn hàng 5 đến 11 vẫn ở gần 40 phần trăm. Chính điều đó làm cho xăng ương bướng đến thế.

## Không thành công? {#sec:mtl-dice-trouble}

- *Bạn không có mạch nào một ô vuông.* Khi ấy bạn đã gieo trước khi vẽ ô đầu tiên, hoặc bạn đã không tính một mạch dừng ngay.
- *Lượt thứ nhất của bạn chỉ có khoảng 130 ô vuông.* Bạn đã dừng cả khi ra 5.
- *Các số phần trăm của bạn cộng lại không được 100.* Hãy chia cho tất cả các ô vuông, không phải cho 40 mạch.

## Thay đổi một điều {#sec:mtl-dice-change}

Hãy để mạch nhớ độ dài của mình: đến ba ô vuông thì nó dừng khi ra 5 hoặc 6, sau đó chỉ dừng khi ra 6. @eq:mtl-chain-share có còn đúng không? Một nhà hoá học phải tìm thấy điều gì trên kim loại thì mới tin vào một luật như thế?
