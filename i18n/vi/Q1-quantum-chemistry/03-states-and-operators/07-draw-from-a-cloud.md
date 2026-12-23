---
title: Rút thăm từ một đám mây
source: content/Q1-quantum-chemistry/03-states-and-operators/07-draw-from-a-cloud.md
source_hash: 9bb991ff
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi đã soạn bài thực hành này trên giấy và thử nó bằng một chương trình. Các con số trong lần chạy của chúng tôi lấy từ một danh sách số ngẫu nhiên, không phải từ xúc xắc.

## Câu hỏi

Bạn rút các electron từ mức 2 của một cái hộp, lần lượt từng electron. Cần bao nhiêu electron thì bạn nói được đó là mức nào? Và trung bình làm gì, khi không electron nào ngồi ở đó?

Hãy viết điều bạn dự đoán trước: sau ______ lần rút tôi sẽ thấy hai ngọn đồi, vì ______.

::: lab lab:ope-draw-from-a-cloud (Sáu mươi electron từ một hàm) {kind=activity kit=kitchen materials="dice 2 pieces"}

Bạn cần giấy kẻ ô vuông, bút chì và hai con xúc xắc mười mặt khác màu nhau. Một con cho chữ số thứ nhất, con kia cho chữ số thứ hai, nên mỗi lần gieo cho một số từ 00 đến 99. Nếu không có xúc xắc như thế, hãy dùng danh sách in ở dưới. Bài này mất nửa giờ, và hai người thì nhanh hơn một người.

::: safety {ghs=none}

Bài này không dùng hoá chất, không có gì nóng và không cần dụng cụ nào, nên không có hình cảnh báo. Chỉ có một điều: con xúc xắc nhỏ ở trong miệng trẻ nhỏ có thể làm trẻ bị nghẹt thở. Trong phòng không có trẻ dưới sáu tuổi và không có con vật nào, kể cả để đứng xem. Không cho xúc xắc vào miệng. Dùng xúc xắc còn nguyên, từ mặt này sang mặt đối diện 12 mm trở lên, không có nam châm và không có pin. Đếm hai con xúc xắc trước khi bắt đầu và đếm lại khi xong. Con nào rơi xuống sàn thì nhặt lên ngay. Nếu có người đã nuốt một con xúc xắc, hoặc có thể đã nuốt, hoặc khó thở sau khi ngậm xúc xắc, hãy gọi ngay số cấp cứu của nước bạn, và không gây nôn cho người ấy. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113.

:::

**Tờ giấy.** Chia cái hộp thành 20 dải, như trong @fig:ope-lab-draws-sheet. Trong 100 con số, mỗi dải được một phần, gần nhất có thể với xác suất của nó ở mức 2.

| Dải | Xác suất, % | Các số | Dải | Xác suất, % | Các số |
| ---: | ---: | --- | ---: | ---: | --- |
| 1 | 0,3 | không có | 11 | 0,3 | không có |
| 2 | 2,1 | 00 đến 01 | 12 | 2,1 | 50 đến 51 |
| 3 | 5,0 | 02 đến 06 | 13 | 5,0 | 52 đến 56 |
| 4 | 7,9 | 07 đến 14 | 14 | 7,9 | 57 đến 64 |
| 5 | 9,7 | 15 đến 24 | 15 | 9,7 | 65 đến 74 |
| 6 | 9,7 | 25 đến 34 | 16 | 9,7 | 75 đến 84 |
| 7 | 7,9 | 35 đến 42 | 17 | 7,9 | 85 đến 92 |
| 8 | 5,0 | 43 đến 47 | 18 | 5,0 | 93 đến 97 |
| 9 | 2,1 | 48 đến 49 | 19 | 2,1 | 98 đến 99 |
| 10 | 0,3 | không có | 20 | 0,3 | không có |

::: figure fig:ope-lab-draws-sheet {fig=q1-03-lab-draws-sheet width=0.95}
Tờ giấy của bài thực hành. Dưới mỗi dải là các số của nó. Lần gieo cho dải nào thì bạn đánh một dấu thập lên trên dải ấy, dấu này chồng lên dấu kia.
:::

**Việc của bạn.**

1. Vẽ tờ giấy với 20 dải, mỗi dải rộng một ô.
2. Gieo một lần. Tìm dải và đánh một dấu thập vào đó. *Dừng lại.* Viết ra bây giờ bạn biết gì về hàm ấy.
3. Gieo thêm chín lần. Lại viết ra bạn thấy gì.
4. Làm tiếp cho đủ 60 lần gieo. Đánh một dấu trong danh sách của bạn sau 10, 20, 40 và 60 lần.
5. Tính số dải trung bình sau 10, 20, 40 và 60 lần. Cộng số của các dải rồi chia cho số lần gieo. Chính giữa hộp là 10,5.
6. Đếm các dấu ở nửa trái, từ dải 1 đến dải 10.
7. Đếm các dấu ở các dải 9 đến 12, bốn dải ở giữa. Nếu chỗ nào cũng có xác suất như nhau thì bạn sẽ thấy ở đó 12 trong 60 dấu.

**Nếu bạn không có xúc xắc,** hãy lấy các số này theo thứ tự đọc:

| Lần rút | Các số |
| ---: | ---------------------------------------- |
| 1 đến 10 | 97 86 85 38 49 35 51 23 02 02 |
| 11 đến 20 | 52 06 53 56 62 37 68 92 69 68 |
| 21 đến 30 | 46 09 88 40 45 30 12 74 59 59 |
| 31 đến 40 | 95 67 41 35 51 56 91 85 92 36 |
| 41 đến 50 | 34 44 00 12 54 92 98 65 93 86 |
| 51 đến 60 | 12 03 78 87 73 02 47 14 97 78 |

:::

## So sánh

Hãy tự làm trước đã. Đây là kết quả của danh sách in sẵn, và của một dãy dài.

| Số lần rút | Dải trung bình, danh sách in | Nửa trái | Độ trải dự đoán của trung bình |
| ---: | ---: | ---: | ---: |
| 1 | 18,0 | 0 | 5,3 |
| 10 | 9,8 | 6 | 1,7 |
| 20 | 11,2 | 8 | 1,2 |
| 40 | 11,3 | 17 | 0,8 |
| 60 | 11,2 | 26 | 0,7 |

*Một lần rút không cho biết gì.* Một dấu ở dải 18 có thể đến từ bất cứ mức nào của hộp. Đó không phải lỗi của xúc xắc. Một electron không bao giờ cho bạn biết hàm của nó.

*Trung bình tiến đến một chỗ gần như không có ai.* Nó tản mát ít dần theo căn bậc hai của số lần rút. Độ trải của mức 2 là 0,266 chiều dài hộp, tức 5,3 dải. Với 60 lần rút, riêng trung bình có độ trải $5{,}3/\sqrt{60} = 0{,}69$ dải. Vậy cứ ba lượt chơi thì trong hai lượt, trung bình nằm giữa 9,8 và 11,2. Thế mà trong 60 dấu của danh sách in, chỉ có 3 dấu nằm ở bốn dải chính giữa. Một dãy dài cho ở đó 5 trên 100, còn nếu các xác suất bằng nhau thì là 20 trên 100.

*Nửa trái được chừng một nửa.* Theo xác suất thì có 30 dấu, thêm bớt chừng $\sqrt{60}/2 = 3{,}9$. Đếm được 24 thì chưa có lí do để tìm lỗi. Đếm được 15 thì có.

Tờ giấy của chúng ta gian lận một chút. Các dải 1, 10, 11 và 20 có xác suất 0,3 % mỗi dải, mà tờ giấy không cho chúng số nào, vì một trăm con số thì thô quá. Trong 60 lần rút, bạn mất chừng 0,8 dấu vì cách làm ấy.

## Đổi một thứ

- Làm một tờ giấy cho mức 1. Cần bao nhiêu lần rút thì phân biệt được hai mức? Hãy để một người bạn bí mật chọn mức.
- Gieo cho tổng của mức 1 và mức 2 lúc bắt đầu đung đưa. Các xác suất của nó là $(\sin\pi x + \sin2\pi x)^2$ ở mỗi vị trí. Lấy chỗ giữa của mỗi dải rồi chia cho 20.
- Cùng ba người khác rút 240 lần. Trung bình có tản mát ít đi một nửa không?
