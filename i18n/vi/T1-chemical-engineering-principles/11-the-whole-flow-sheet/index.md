---
title: Toàn bộ sơ đồ dòng
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/index.md
source_hash: 2db30db0
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:wfs-opening-snake {fig=t1-11-opening-snake width=1}
Một sơ đồ dòng có mười hộp và hai vòng, và một con rắn tự cắn đuôi mình. Bạn sẽ bắt đầu tính từ đâu?
:::

Muốn biết thứ gì ra khỏi thiết bị phản ứng, bạn phải biết thứ gì đi vào. Mà một phần của thứ đi vào lại chính là thứ đi ra. Vậy bắt đầu từ đâu?

Có một hình vẽ rất xưa cho loại câu hỏi này: con rắn ngậm đuôi của chính mình. Cứ lấy ngón tay lần theo thân rắn, bạn sẽ không bao giờ gặp chỗ bắt đầu (@fig:wfs-opening-snake). Ở Chương 5 bạn đã gặp một vòng mà vẫn mở được, vì người ra đề đã khéo chọn các số cho sẵn. Phần lớn các vòng không dễ tính như thế.

Vậy những người phải tính cả một nhà máy, với năm mươi hộp và sáu vòng, làm thế nào? Họ làm một việc mà có lẽ bạn không nghĩ là kĩ sư lại làm. Họ đoán. Họ viết ra một con số sai, và biết rõ là nó sai. Rồi họ mang con số ấy đi một vòng, và nhà máy cho họ một con số tốt hơn.

Bạn cũng làm vậy. Bạn mở vòi sen, thử nước rồi vặn thêm một chút. Bạn nếm canh, thêm muối rồi nếm lại. Không ai bảo thế là gian lận. Nhưng muốn thành một phương pháp thì phải trả lời được ba câu hỏi. Từ một số đoán, làm sao đi đến số tốt hơn? Làm sao biết lúc nào nên dừng? Và làm sao biết chỗ dừng ấy có đúng không?

::: figure fig:wfs-three-views-loop-again {fig=t1-11-three-views-loop-again width=1}
Một vòng, ba cách nhìn: một hình vẽ, một bảng số lặng dần qua từng vòng, và một điểm nơi hai đường cắt nhau.
:::

Ba câu hỏi ấy là ba mục ở giữa chương, và @fig:wfs-three-views-loop-again cho thấy những gì đang chờ bạn ở đó. Trước ba mục ấy, bạn sắp thứ tự cho các hộp để phải đoán càng ít càng tốt. Sau ba mục ấy, bạn vặn một cái núm của nhà máy đã tính xong rồi xem những gì thay đổi. Và cuối chương là trang mà cả tập này dẫn tới: một câu, một tờ giấy trắng, và một nhà máy bạn tự tính từ hộp đầu tiên cho đến nhiệt của nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một thứ tự để giải các hộp của nhà máy, và tìm ra các vòng của nó;
- cắt một vòng, đoán dòng ở chỗ cắt, rồi đi vòng cho đến khi bảng số lặng hẳn;
- nói được còn cách đích bao xa, và kiểm tra đích bằng đường bao quanh toàn bộ;
- từ hai vòng tìm ra một số đoán tốt hơn, và nói được khi nào bước nhảy ấy hỏng;
- thay đổi một con số của nhà máy, rồi nói điều gì xảy ra theo và nên đo cái gì trước.

## Bạn đã sẵn sàng chưa?

1. Một vòng nhận 100 mol khí mới, và 390 mol quay về. Bao nhiêu mol đi vào hộp đầu tiên sau điểm trộn?
2. Một đường thẳng bắt đầu ở độ cao 6, và cứ sang phải một bước thì lên 0,7. Sau 10 bước, nó ở độ cao nào?
3. Từ 100 g, bạn lấy đi một phần mười, rồi lấy tiếp một phần mười của chỗ còn lại. Còn bao nhiêu?

Đáp án đây. Câu 1: 490 mol. Đó là vòng trong @ex:rec-loop, và bạn sẽ gặp lại nó ở gần như mọi trang của chương này. Câu 2: $6 + 0{,}7 \times 10 = 13$. Nếu còn phải nghĩ, hãy đọc khung bên dưới. Câu 3: 90 g, rồi 81 g. Mỗi lần còn lại chín phần mười, tức là bạn nhân với 0,9 hai lần.

> **Đường thẳng.** Một đường thẳng có độ cao lúc bắt đầu, $c$, và độ dốc, $s$. Độ dốc cho biết cứ sang phải một bước thì độ cao tăng bao nhiêu. Vậy tại chỗ $x$, độ cao là $c + s x$. Chỉ cần hai điểm là tìm được cả hai số: độ dốc bằng hiệu của hai độ cao chia cho hiệu của hai vị trí. Một đoạn ngắn của đường cong trơn trông cũng giống đường thẳng. Chương 12 của Tập F1 thay đường cong bằng đường thẳng theo cách này.

Nếu đã học Chương 13 của Tập F1, bạn biết những chương trình làm đi làm lại một việc. Mọi thứ sắp tới đều có thể viết thành một chương trình như thế. Nhưng mỗi bước đều đủ nhỏ cho một cây bút chì, và ở đây chúng ta dùng bút chì.

## Dự đoán

Bạn đoán rằng trong vòng ammonia *không có gì* quay về: không hydrogen, không nitơ, không argon. Bạn đi vòng với số đoán ấy, hết vòng này đến vòng khác, và mỗi vòng cho bạn những con số mới của dòng tuần hoàn. Trong ba chất ấy, chất nào lặng sau cùng? Hãy viết ra, kèm một lí do. Lời giải ở @ex:wfs-slow-one.
