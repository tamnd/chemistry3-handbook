---
title: Vì sao những con số lớn lại có trật tự?
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/index.md
source_hash: c5b8bb20
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cô bạn rủ bạn đánh cuộc. Bạn tung mười đồng xu, và cô ấy trả tiền nếu có đúng năm đồng ngửa. Rồi cô ấy đưa ra cuộc thứ hai, với một nghìn đồng xu. Lần này bạn thắng khi số mặt ngửa nằm đâu đó từ 450 đến 550. Bạn chọn cuộc nào? Và bạn có dám đặt cả chiếc xe đạp của mình không?

@fig:thr-opening cho biết sẽ thấy gì. Thay cho đồng xu là những mảnh giấy vuông nhỏ, một mặt có chấm. Mảnh giấy rơi xuống thì hoặc chấm nằm trên, hoặc chấm nằm dưới. Trước hết hãy nhìn ba lần tung mười mảnh. Chúng chẳng giống nhau mấy. Bây giờ nhìn ba lần tung một nghìn mảnh. Có đổi chỗ chúng cho nhau thì cũng không ai nhận ra.

::: figure fig:thr-opening {fig=p6-01-opening-ten-and-a-thousand width=1}
Mười mảnh giấy rơi ba lần, và một nghìn mảnh rơi ba lần. Mảnh xanh lam là mảnh có chấm nằm trên. Các lần tung do một chương trình làm ra bằng số ngẫu nhiên, không phải tung bằng tay.
:::

Không mảnh giấy nào biết gì về những mảnh khác. Không ai bảo một nghìn mảnh phải chia cho đều. Mảnh nào rơi thế nào thì rơi, vậy mà cả đám lần nào cũng làm gần như một việc. Trật tự ấy từ đâu ra, khi phần nào cũng chỉ theo ngẫu nhiên?

Đây là một câu hỏi của hoá học. Kim áp kế trên một bình khí đứng yên. Thế nhưng chất khí là một đám đông phân tử, từng phân tử đập vào thành mà chẳng theo kế hoạch nào. Ở tập P3, áp suất, entropy và nhiệt độ là những đại lượng của cả mẫu, và bạn chưa bao giờ phải nói một phân tử làm gì. Ở tập Q1, bạn đã gặp từng phân tử riêng lẻ với các mức năng lượng của nó. Tập này bắc cây cầu giữa hai bên, và nó chỉ có một công cụ: ta đếm.

::: figure fig:thr-three-views {fig=p6-01-three-views width=1}
Một chuyện nhìn theo ba cách. Trái: kim áp kế đứng yên. Giữa: các phân tử lúc nào cũng qua lại giữa hai nửa bình. Phải: số cách của mỗi cách chia, ở đây là với 100 phân tử.
:::

Cả chương nằm trong @fig:thr-three-views. Điều bạn thấy là một cây kim đứng yên. Điều các phân tử làm là qua lại không ngừng. Các cột bên phải nối hai điều ấy với nhau, và đến cuối chương, bạn vẽ được chúng cho số phân tử bất kì.

## Mục tiêu

Sau chương này, bạn có thể:

- phân biệt một cách với một phân bố, và đếm số cách của một trường hợp nhỏ bằng bút chì;
- nói trước khi tung rằng kết quả sẽ xê dịch trong khoảng rộng bao nhiêu, với 10 vật hay với 10²² vật;
- viết logarit của một số cách khổng lồ, và nói vì sao chỉ cần phân bố lớn nhất là đủ;
- tìm entropy của một chất khí giãn ra, và cả áp suất của nó, từ một phép đếm;
- nói giả thiết duy nhất của tập này khẳng định điều gì, và không khẳng định điều gì.

## Bạn đã sẵn sàng chưa?

1. Có bao nhiêu thứ tự để viết ba mặt ngửa và hai mặt sấp?
2. $\ln(6\times10)$ bằng bao nhiêu, nếu bạn biết $\ln 6 = 1{,}79$ và $\ln 10 = 2{,}30$?
3. Tung 100 đồng xu thì độ phân tán của số mặt ngửa là bao nhiêu?
4. Một mẫu có thể được sắp xếp theo $W$ cách, và các cách đều có khả năng xảy ra như nhau. Entropy của nó là bao nhiêu?

Các câu trả lời là: 10 thứ tự (@eq:cha-ways). Ở câu 2, cộng hai logarit lại, bạn được 4,09. Độ phân tán ở câu 3 là $\tfrac12\sqrt{100} = 5$ (@eq:cha-spread). Ở câu 4 là $S = k\ln W$, với $k$ là hằng số Boltzmann (@eq:why-boltzmann). Nếu thấy câu 1 khó, hãy đọc @sec:cha-triangle trước. Nếu thấy câu 4 khó, hãy đọc @sec:why-log-of-ways.

## Dự đoán

Hai con xúc xắc rơi xuống. Tổng 7 dễ gặp bằng tổng 2, hay gấp hai lần, hay gấp sáu lần? Hãy viết con số của bạn ra. Mục đầu tiên có câu trả lời. Rồi hãy viết thêm một dự đoán nữa: trong hai cuộc đánh cuộc, cuộc nào có lợi hơn, và hơn bao nhiêu?
