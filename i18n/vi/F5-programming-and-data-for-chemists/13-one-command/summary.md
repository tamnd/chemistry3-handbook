---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/13-one-command/summary.md
source_hash: 3710da41
translator: agent:vi-2026-12
reviewed_by: ""
---

Một kết quả là một con số cùng với con đường của nó. Nếu bạn giữ con số mà để mất con đường, không ai hỏi nó được điều gì nữa.

1. *Ba chỗ và một trang.* Thứ con người đã đo, thứ con người đã viết và thứ chương trình đã làm ra nằm tách nhau. Trang đầu nói cái gì là cái gì, và phải ra con số nào (@sec:onc-first-page).
2. *Làm ra hay đo được.* Thứ do chương trình làm ra thì xoá được, nếu chương trình và mọi thứ nó đọc vẫn được giữ (@law:onc-made-files). Vậy hãy xoá thường xuyên.
3. *Một ý nghĩ, một bước, một câu.* Lịch sử nhớ thay cho bạn. Có một bài kiểm thử, bạn tìm ra bước đã làm con số thay đổi bằng cách chia đôi: mười lần xem cho một nghìn bước (@ex:onc-find-the-day).
4. *Một con số cho một tệp.* Nếu hai tổng kiểm tra khác nhau thì hai tệp khác nhau. Nếu chúng giống nhau thì trong thực tế hai tệp giống nhau, và cả hai vẫn có thể cùng sai (@def:onc-checksum).
5. *Sáu thứ cố định.* Dữ liệu, chương trình, các phiên bản, hạt giống, thứ tự và số chữ số quyết định những gì được in ra (@sec:onc-fixed).
6. *Một lệnh duy nhất.* So sánh, xoá, làm ra, so sánh (@alg:onc-rebuild). Nó cho thấy con đường đúng là con đường đã được ghi. Nó không cho thấy con đường ấy đúng.
7. *Một người lạ quyết định.* Thư mục chỉ xong khi một người không phải bạn đã gõ lệnh, và được phép dùng những gì chạy ra (@alg:onc-hand-over).

## Cả tập sách trên một trang

::: figure fig:onc-volume {fig=f5-13-map-of-the-volume width=1}
Mười ba chương và con đường của một con số, từ thiết bị đo đến màn hình của một người lạ.
:::

Bạn có thể đi dọc theo @fig:onc-volume với bất kì con số nào bạn sẽ in ra sau này. Một máy dò cho một tệp, và Chương 3 đọc tệp mà không động vào nó. Nếu tín hiệu là một pic, Chương 6 tìm diện tích của nó. Nếu là một sóng, Chương 7 tìm tần số. Chương 4 cho người khác xem, và Chương 5 hỏi nó về một hằng số. Khi bạn có một định luật mà chưa có số đo nào, các Chương 8, 9 và 10 tính xem điều gì sẽ xảy ra: theo từng bước nhỏ, ở lúc cuối, hay bằng xúc xắc. Chương 11 dạy cho chương trình biết một phân tử là gì, và Chương 12 hỏi phần còn lại của thế giới xem họ đã đo được gì. Các Chương 1 và 2 nằm dưới tất cả, vì một chương trình phải chạy được, và phải có người kiểm thử nó. Chương này buộc một sợi dây quanh mọi thứ.

## Công thức

| Công thức | Dùng để làm gì | Khi nào nó hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $2^k \ge n$ | tính số lần xem $k$ để tìm ra một bước hỏng trong $n$ bước | khi con số đã đúng, rồi sai, rồi lại đúng, hoặc khi chính bài kiểm thử có may rủi |
| $n \approx \sqrt{2 \times 16^k}$ | tính số tệp mà đến đó hai tổng kiểm tra có $k$ kí tự trùng nhau do may rủi | khi có người cố tình đi tìm một cặp như thế |
| $c = (A_\text{end} - A)/0{,}015$ | tính lượng phẩm màu còn lại, theo µmol/L, trong các lần đo của chương này | khi độ hấp thụ cuối cùng được đọc trước lúc toàn bộ phẩm màu đã phản ứng |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $K_\mathrm{M}$, $V$ | hai hằng số của một enzyme, µmol/L và µmol/L mỗi phút | @sec:onc-paper |
| $k_\mathrm{cat}$ | số vòng xúc tác, tức là $V$ chia cho lượng enzyme, mỗi giây | @sec:onc-came-out |
| $A$, $A_\text{end}$ | độ hấp thụ ở một thời điểm, và sau khi toàn bộ phẩm màu đã phản ứng, không có đơn vị | @sec:onc-one-dot |
| $n$, $k$ | có bao nhiêu bước hoặc bao nhiêu tệp, và bao nhiêu lần xem hoặc bao nhiêu kí tự | @sec:onc-find-the-day |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai mới trả lời. Trong ngoặc là mục để bạn quay lại xem.

1. Trong một dự án, bạn được xoá những tệp nào, và với điều kiện gì? (@sec:onc-made)
2. Bạn cần mấy lần xem để tìm ra một bước hỏng trong 40 bước? (@sec:onc-find-the-day)
3. Hai tổng kiểm tra giống nhau. Bạn biết điều gì, và không biết điều gì? (@sec:onc-can-say)
4. Vì sao chúng ta in một cái bảng với ít chữ số, nếu muốn tổng kiểm tra của nó giữ nguyên? (@sec:onc-fixed)
5. Mười người đã dựng lại một kết quả. Nó có đúng không? (@sec:onc-same-or-true)
6. Bạn ngồi cạnh một người bạn đang không tìm ra lệnh. Bạn nói gì? (@sec:onc-friend)
