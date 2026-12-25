---
title: Haemoglobin
source: content/B1-biochemistry/06-haemoglobin/index.md
source_hash: 6b9b5e3e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy mở một cuốn atlas giải phẫu cũ và nhìn hình các mạch máu ở cánh tay. Một nhóm mạch tô đỏ tươi, nhóm kia tô xanh. Hoạ sĩ đã phóng đại, vì chẳng có máu nào xanh cả. Nhưng ông có lí ở chỗ đúng là có hai màu. Máu từ phổi đi ra thì đỏ tươi. Máu từ cơ bắp trở về thì đỏ sẫm. Trên đường đi, có thứ gì đó trong máu đã thay đổi, và về đến phổi nó lại trở về như cũ.

Thứ thay đổi ấy là một protein. Tế bào hồng cầu chứa đầy protein này, và người ta gọi nó là *haemoglobin* (sách Mỹ viết hemoglobin). Ở phổi, mỗi phân tử nhận oxygen, và ở cơ bắp nó nhả bớt ra. Nghe thì đơn giản, cho đến khi bạn nghĩ về chuyện đó như một nhà hoá học. Phân tử nào giữ chặt oxygen thì ở phổi nó đầy, rồi nó không chịu nhả. Phân tử nào giữ lỏng thì nhả dễ, nhưng rồi nó không đầy. *Ở phổi, máu phải giữ chặt oxygen. Ở một cơ bắp đang làm việc, máu phải buông ra. Làm sao một phân tử làm được cả hai việc?*

::: figure fig:hbn-opening {fig=b1-06-opening-two-curves width=1}
Hai chất chở oxygen đầy đến đâu ở mỗi áp suất của khí? Đường cong trên là của myoglobin, chất ở lại trong cơ bắp. Đường cong dưới là của máu. Ở áp suất của phổi, cả hai gần như đầy. Ở áp suất của cơ bắp, một chất đã cho đi nhiều, còn chất kia gần như không cho gì. Các đường cong vẽ theo áp suất nửa đầy và dạng cong đã đo [@seiyama2006; @boning2023].
:::

@fig:hbn-opening là câu trả lời đo được. Đường cong của máu có dạng chữ S nằm nghiêng. Nó thoải ở chỗ máu nhận oxygen và dốc ở chỗ máu giao oxygen. Chương này hỏi phân tử loại nào tạo ra một đường cong như thế. Bạn sẽ tìm ra nó qua bốn bước: một chỗ ngồi cho oxygen, nguyên tử sắt ở chỗ ngồi ấy, bốn chỗ ngồi trong một phân tử, và cú chuyển giữa hai hình dạng.

::: figure fig:hbn-three-views {fig=b1-06-three-views-blood width=1}
Máu theo ba cách nhìn. Mắt thấy một màu đỏ tươi và một màu đỏ sẫm. Trong phân tử, một nguyên tử sắt nằm giữa một vòng phẳng, có oxygen hoặc không. Bằng con số, đó là phần số chỗ đã có khách ở một áp suất.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dẫn ra đường cong liên kết của một phân tử có một chỗ ngồi;
- đọc từ một đường cong áp suất nửa đầy, và lượng oxygen giao được giữa hai áp suất;
- nói điều gì thay đổi khi bốn chỗ ngồi hợp tác với nhau, và dùng hệ số 81;
- mô tả bằng ångström sắt dịch chuyển thế nào, và việc này gây ra điều gì ở đầu kia của phân tử;
- đoán trước đường cong dời về phía nào khi có acid, có carbon dioxide và khi ấm lên.

## Bạn đã sẵn sàng chưa?

1. Với $\ce{A + B <=> AB}$, hằng số là $K = [\ce{AB}]/([\ce{A}][\ce{B}])$. Ở nồng độ nào của B thì một nửa A đã liên kết?
2. Không khí có áp suất 101 kPa, và cứ 100 phân tử trong đó thì 21 là oxygen. Áp suất riêng phần của oxygen là bao nhiêu?
3. Mạch bên của histidine mất một proton với $\mathrm{p}K_\mathrm{a} = 6{,}5$. Ở pH 7,4, phần lớn nó còn hay đã mất proton này?

Đây là các câu trả lời. Ở câu 1, một nửa đã liên kết khi $[\ce{AB}] = [\ce{A}]$, và khi đó $[\ce{B}] = 1/K$. Nếu câu này khó, hãy đọc @sec:one-number trước. Ở câu 2, đó là $0{,}21 \times 101 = 21$ kPa. Ở câu 3, phần lớn đã mất proton: tỉ lệ là $10^{7{,}4 - 6{,}5} = 8$ trên 1. Ở pH 6,5 thì một nửa số mạch bên này còn proton, và con số đó không xa pH của máu. Hãy nhớ điều này cho đến @sec:acid-lets-go.

Bạn cũng cần một ý của Chương 5. Protein là một chuỗi dài đã cuộn gấp thành một khối gọn, và các mạch bên như dầu phần lớn nằm ở trong.

## Dự đoán

Hai chất chở có cùng một áp suất nửa đầy: ở áp suất ấy, mỗi chất đầy một nửa. Một chất có đường cong uốn ngay từ đầu, chất kia có đường cong chữ S. Cả hai nhận oxygen ở phổi và giao ở cơ bắp. Chất nào giao được nhiều oxygen hơn, hay cả hai giao như nhau? Hãy viết ra điều bạn đoán, kèm một lí do. Câu trả lời ở @sec:four-seats.
