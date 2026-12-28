---
title: Ba mươi mảnh giấy
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/06-thirty-squares.md
source_hash: fe83beeb
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số dưới đây lấy từ một phép đếm và từ số ngẫu nhiên của một chương trình. Nếu bạn làm bài này, hãy cho chúng tôi biết bảng của bạn ra sao.

Bạn đã đọc rằng một đám đông mảnh giấy hẹp lại. Bây giờ hãy tự làm ra đám đông ấy. Bài thực hành này tốn một tờ giấy và khoảng 40 phút.

::: lab lab:thr-thirty-squares (Ba mươi mảnh giấy, hai mươi lần tung) {kind=home kit=kitchen materials="paper 1 piece, paper-bag 1 piece"}

Bạn cần một tờ giấy, một cây bút chì, một cái thước, một cái kéo đầu tròn, và một phong bì to hoặc một túi giấy.

::: safety {}

- **Kéo cắt được cả ngón tay.** Ngồi vào bàn mà cắt, và để bàn tay kia ở phía sau lưỡi kéo. Trẻ em chỉ cắt khi có người lớn ngồi cạnh. Cất kéo đi trước lần tung đầu tiên.
- **Trẻ nhỏ:** chỉ làm bài này khi trong phòng không có trẻ dưới sáu tuổi. Trẻ nhỏ hay cho mảnh giấy vào miệng.
- **Sàn nhà:** giấy nằm trên sàn nhẵn thì trơn. Mảnh nào rơi xuống sàn thì nhặt lên ngay.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng ra.
- **Bỏ đi:** cuối buổi, hãy đếm các mảnh giấy. Đủ cả 30 mảnh thì bỏ vào thùng rác, hoặc vào chỗ gom giấy vụn.
- **Khi cần giúp đỡ:** có người bị hóc, không thở được hoặc chảy máu không cầm thì gọi số cấp cứu ngay. **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

1. Trước khi tung, hãy viết ra hai dự đoán. Trong 20 lần tung, bao nhiêu lần có từ 10 đến 20 chấm? Bao nhiêu lần có đúng 15 chấm?
2. Cắt 30 mảnh giấy vuông, cạnh khoảng 2 cm. Vẽ một chấm lên một mặt của mỗi mảnh. Ấn nhẹ thôi, để chấm không hằn sang mặt kia.
3. Cho các mảnh vào phong bì, lấy tay giữ kín miệng phong bì và lắc trong năm giây.
4. Từ độ cao khoảng 30 cm, thả các mảnh xuống bàn. Mảnh nào nằm đè lên nhau thì cứ để thế mà đếm. Mảnh nào dựng đứng bên tường hoặc rơi xuống sàn thì tung lại riêng mảnh ấy.
5. Đếm những chấm mà bạn nhìn thấy, và ghi con số vào danh sách.
6. Làm như thế 20 lần. Lần tung nào cũng tính, kể cả lần mà bạn thấy có vẻ sai.
7. Mỗi lần tung, vẽ một dấu chéo phía trên con số của nó, như trong @fig:thr-lab-sheet.
8. Cộng các con số của lần tung 1 đến 5, 6 đến 10, 11 đến 15 và 16 đến 20. Mỗi tổng là một lần tung 150 mảnh giấy. Cộng tất cả lại, bạn có một lần tung 600 mảnh.

:::

::: figure fig:thr-lab-sheet {fig=p6-01-lab-sheet-throws width=1}
Tờ ghi cho bài thực hành. Hàng đầu đã điền sẵn làm ví dụ. Các con số của ví dụ lấy từ các chữ số ngẫu nhiên của trang này, không phải từ giấy.
:::

## Không cần kéo {#sec:thr-lab-digits}

Bạn không cắt hoặc không tung được, hay không có bàn? Vậy thì hãy dùng chữ số ngẫu nhiên. Chữ số chẵn (0, 2, 4, 6, 8) là một chấm, chữ số lẻ là không có chấm. Mỗi dòng dưới đây là một lần tung 30 mảnh giấy. Các chữ số do một chương trình làm ra, với số khởi đầu cố định là 6.

| Lần tung | Ba mươi chữ số |
| ----: | :----------------------------------- |
| 1 | 9174002975 5047368813 9849165156 |
| 2 | 4713410935 7389805396 4591188319 |
| 3 | 4436732938 0320589945 6864270269 |
| 4 | 6173197761 8674613477 2008149534 |
| 5 | 8758466974 9777267475 5296945672 |
| 6 | 4809702099 1557903249 0687173155 |
| 7 | 2395201107 7108291294 7702377778 |
| 8 | 4791454501 8444767501 3938025500 |
| 9 | 3651216827 7121580282 2428963392 |
| 10 | 6253890963 5687068823 8542222610 |
| 11 | 0070181590 0836394171 9027112006 |
| 12 | 4473383490 4858199055 1305560520 |
| 13 | 0517074199 4322682369 6987442403 |
| 14 | 7129108212 9677887362 7056452459 |
| 15 | 5304216993 1366228088 7559641420 |
| 16 | 1999288111 1355232232 7791927395 |
| 17 | 2541400077 5004169515 2257608217 |
| 18 | 5028741716 3827548548 4780839087 |
| 19 | 8842050394 3240445329 0159252737 |
| 20 | 6895116099 3974307884 8454651862 |

## So sánh {#sec:thr-lab-compare}

Phép đếm cho biết nên chờ đợi điều gì. Độ phân tán của một lần tung là $\tfrac12\sqrt{30} = 2{,}74$. Trong 95,7 % số lần tung có từ 10 đến 20 chấm, và trong 14,4 % có đúng 15 chấm. Cột thứ ba là kết quả của các chữ số ngẫu nhiên.

| | Dự tính | Chữ số | Của bạn |
| ------------------------------ | ---------- | ---------- | ---------- |
| Số lần tung có 10 đến 20 chấm | 19 trong 20 | 19 | |
| Số lần tung có đúng 15 chấm | 3 trong 20 | 3 | |
| Trung bình của 20 lần tung | 15,0 ± 0,6 | 14,75 | |
| Độ phân tán của 20 lần tung | 2,7 ± 0,4 | 2,84 | |
| Số chấm trong bốn lần tung 150 mảnh | 75 ± 6 | 68, 76, 78, 73 | |
| Số chấm trong một lần tung 600 mảnh | 300 ± 12 | 295 | |
| Tỉ lệ chấm lúc cuối | 50 ± 2 % | 49,2 % | |

::: figure fig:thr-lab-twenty {fig=p6-01-lab-twenty-throws width=1}
Hai mươi lần tung của các chữ số ngẫu nhiên, vẽ bằng dấu chéo, và các con số mà phép đếm dự tính, vẽ bằng cột.
:::

Hãy đặt các dấu chéo của bạn bên cạnh các dấu trong @fig:thr-lab-twenty. Của bạn trông sẽ khác, và phải khác. Bản thân hai mươi lần tung cũng là một đám đông nhỏ. Thay vào đó, hãy nhìn các số 30 mảnh, 150 mảnh và 600 mảnh trong bảng. Số chấm lệch ngày càng nhiều, từ khoảng 3 lên 6 rồi 12. Tỉ lệ thì lệch ngày càng ít, từ 9 % xuống 4 % rồi 2 %. Đó là @law:thr-width trên bàn của bạn.

Nếu trung bình của bạn là 17 hay 13 thì sao? Trung bình của 20 lần tung lệch chừng $2{,}74/\sqrt{20} = 0{,}61$. Lệch 2 là hơn ba lần như thế. Khi ấy hãy xem lại các mảnh giấy. Có thể giấy có chấm bị cong và hay rơi về một mặt. Đó không phải là lỗi của bạn mà là một phát hiện. @exr:thr-bag chỉ cho bạn cách đi tiếp.

## Thay đổi một điều {#sec:thr-lab-change}

Gấp nhẹ một góc của mỗi mảnh giấy, luôn gấp về phía có chấm, rồi tung thêm mười lần. Các cách có còn cùng một xác suất không? Điều gì giữ nguyên, trung bình hay độ rộng? Hãy viết dự đoán của bạn ra trước khi tung.
