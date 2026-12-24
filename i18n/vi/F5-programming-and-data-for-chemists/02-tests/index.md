---
title: Kiểm thử
source: content/F5-programming-and-data-for-chemists/02-tests/index.md
source_hash: 4f14c3fb
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:tst-opening {fig=f5-02-opening-green-lamps width=1}
Tám bản sao của cùng một chương trình nhận cùng một công thức, và bản nào cũng in ra khối lượng đúng. Đèn xanh nói: đây là câu trả lời mà tôi muốn có.
:::

Trên bàn có tám bản sao của bộ phân tích cú pháp trong @sec:hlo-pile-in-go. Đêm qua có người đã sửa chúng. Trong mỗi bản, một chỗ nhỏ bị đổi, và chỗ đổi nào cũng là một lỗi. Có bản chỉ lấy chữ cái đầu của kí hiệu. Có bản bỏ qua con số đứng sau dấu ngoặc. Có bản chỉ đọc chữ số cuối của một con số. Bạn không biết bản nào mang lỗi nào.

Bạn cẩn thận, nên bạn kiểm thử từng bản trước khi dùng. Bạn gõ `H2O`, vì bạn biết đáp án: 18,015 g/mol. Trong tám bản, bao nhiêu bản qua được?

Hãy nghĩ một lát, rồi mới nhìn lại @fig:tst-opening. Nước có hai kí hiệu, mỗi kí hiệu một chữ cái. Nó có một con số với một chữ số. Nó không có dấu ngoặc, cũng không có dấu chấm. Và không có gì trong đó xuất hiện hai lần. Dù trong các bản ấy hỏng chỗ nào, nước cũng không chạm tới. Cả tám bản đều qua.

::: figure fig:tst-three-views {fig=f5-02-three-views-wrong-mass width=1}
Đèn xanh có thể che giấu điều gì. Một trong tám bản sao đã tính lượng vôi tôi này. Cái lọ và cái cân trông vẫn như bình thường.
:::

Bây giờ hãy nghĩ đến bản chỉ đếm nguyên tử cuối cùng trước dấu ngoặc. Có người hỏi nó khối lượng của 0,100 mol $\ce{Ca(OH)2}$. Nó nói 5,81 g, và cân chỉ 5,81 g. Trong lọ có 78 đơn vị công thức, trong khi dự tính là 100 (@fig:tst-three-views). Không có thông báo nào. Cân đúng, bột tinh khiết, còn con số thì sai.

Làm sao bạn tìm ra được điều đó? Bạn không thể thử mọi công thức, vì công thức thì nhiều hơn thời gian. Vậy bạn phải chọn, và chương này nói về cách chọn. Bạn sẽ thấy rằng sáu bài kiểm thử nhỏ làm được điều mà sáu mươi bài không làm được. Bạn sẽ học cách xoay xở khi không ai biết đáp án đúng. Và đến cuối chương, chính bạn cài lỗi vào một chương trình tốt, để xem các bài kiểm thử của mình đáng giá bao nhiêu.

## Mục tiêu

Sau chương này bạn có thể:

- chọn một đầu vào theo cái lỗi mà nó sẽ làm lộ ra;
- so sánh hai con số tính được với một dung sai, và nêu lí do cho dung sai ấy;
- kiểm thử một chương trình không có bảng đáp án, bằng một điều phải giữ nguyên;
- cố ý cài một lỗi vào chương trình, và nói một bộ kiểm thử đáng giá bao nhiêu;
- đọc một bản kể về một con số sai, và gọi tên bài kiểm thử đáng lẽ đã tìm ra nó.

## Bạn đã sẵn sàng chưa?

1. Trong $\ce{CuSO4.5H2O}$ có bao nhiêu nguyên tử của mỗi nguyên tố?
2. Các quy tắc của bộ phân tích cú pháp có một câu cho dấu mở ngoặc và một câu cho dấu đóng ngoặc. Chúng làm gì với chồng danh sách?
3. Số 18,015 có bao nhiêu chữ số có nghĩa?
4. Trong một vòng lặp có dòng này: `sum = sum + 0.1`. Nó làm gì?

Đây là đáp án. Câu 1: một Cu, một S, chín O và mười H (@sec:hlo-number-in-front). Câu 2: dấu mở ngoặc đặt một danh sách trống lên trên cùng. Dấu đóng ngoặc nhấc danh sách trên cùng ra, nhân nó với con số đứng sau dấu ngoặc rồi cộng vào danh sách bên dưới (@alg:hlo-parse). Câu 3: năm chữ số (@def:rep-significant-digits). Câu 4: nó lấy con số trong hộp `sum` ra, cộng 0,1 và cất kết quả trở lại (@sec:hlo-box).

## Dự đoán

Dòng `a, b, c := 0.1, 0.2, 0.3` đặt ba con số vào ba cái hộp. Sau đó ta hỏi chương trình xem `a+b` và `c` có bằng nhau không. Trong Go, câu hỏi này viết là `a+b == c`, và câu trả lời là `true` (đúng) hoặc `false` (sai). Chương trình nói gì? Hãy ghi lại câu trả lời của bạn, và cả mức độ chắc chắn của bạn. Chúng ta sẽ trở lại chuyện này ở @sec:tst-equal.
