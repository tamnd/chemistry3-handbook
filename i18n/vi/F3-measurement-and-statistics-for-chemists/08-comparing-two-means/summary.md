---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/summary.md
source_hash: ed743eb5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quả cầu, hai thứ nitơ, và một chênh lệch nửa phần trăm. Giờ bạn nói được chênh lệch ấy chắc đến mức nào, và sự chắc chắn ấy không nói lên điều gì.

- *Chênh lệch và độ không đảm bảo của nó.* Đánh giá một chênh lệch theo $u$ của chính nó, không theo độ lớn tính bằng phần trăm (@law:two-gap). Hai độ phân tán cộng lại theo bình phương.
- *Tráo các nhãn.* Nếu các nhãn không tạo ra khác biệt nào, mọi cách chia chúng có khả năng như nhau. Tỉ lệ những cách có chênh lệch lớn ít nhất bằng của bạn là giá trị P (@def:two-p-value).
- *Đường cong Student.* Với ít số đọc, tỉ số $t$ vượt quá 2 hoặc 3 thường xuyên hơn hình chuông nói (@law:two-student). Đường cong phụ thuộc vào số bậc tự do.
- *Hai nhóm.* Hãy để mỗi nhóm có độ phân tán riêng (@def:two-t-test). Khoảng của chênh lệch nói mọi điều phép thử nói, và nó còn nói chênh lệch có thể lớn đến đâu.
- *Các cặp.* Khi hai số đọc có chung một bệnh nhân, một mẫu hay một ngày, hãy lấy hiệu của chúng trước. Phần chung biến mất (@def:two-paired). Hãy quyết định điều này trước khi đo.
- *$P$ không phải là gì.* Nó không phải là khả năng không có chênh lệch, không phải là khả năng bạn sai, và không phải là độ lớn của chênh lệch. Một giá trị $P$ lớn không chứng tỏ hai thứ bằng nhau.
- *Bao nhiêu số đọc?* Ba con số quyết định $N$: chênh lệch đáng kể, độ phân tán, và rủi ro mà bạn chấp nhận. Chênh lệch nhỏ đi một nửa thì tốn số đọc gấp bốn. Hãy định $N$ trước, và thử một lần.

Còn chênh lệch của Rayleigh? Nó là $10{,}6 \pm 1{,}2$ mg ở mức 95 phần trăm, và trong 6435 cách chia bài có một cách cho được chừng ấy. Không giá trị $P$ nào nói cho ông biết chênh lệch ấy là gì. Argon thì có.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $u = \sqrt{\frac{s_1^2}{N_1} + \frac{s_2^2}{N_2}}$ | @eq:two-gap-uncertainty | sai số của một số đọc không biết gì về sai số của số đọc khác |
| $t = \frac{\bar{x}_2 - \bar{x}_1}{u}$ | @eq:two-t | lúc nào cũng đúng; đó là một định nghĩa |
| $\nu = N_1 + N_2 - 2$ | @eq:two-nu | hai độ phân tán thật bằng nhau |
| $\nu = \frac{(u_1^2 + u_2^2)^2}{u_1^4/(N_1-1) + u_2^4/(N_2-1)}$ | @eq:two-welch | mỗi độ phân tán là một hình chuông; hai hình có thể khác nhau |
| $\bar{x}_2 - \bar{x}_1 \pm t_{95}\,u$ | @eq:two-range | như trên |
| $s_\mathrm{p}^2 = \frac{(N_1-1)s_1^2 + (N_2-1)s_2^2}{N_1+N_2-2}$ | @eq:two-pooled | hai độ phân tán thật bằng nhau; bạn không cần đến nó |
| $F = \frac{s_1^2}{s_2^2}$ | @eq:two-f | mỗi độ phân tán là một hình chuông; nó hỏi về độ phân tán chứ không hỏi về trung bình |
| $s_\mathrm{diff}^2 = 2 s_e^2$ | @eq:two-pairs | phần chung của cặp là như nhau trong cả hai nửa |
| $N \approx 16\left(\frac{s}{\text{chênh lệch}}\right)^2$ trong mỗi nhóm | @eq:two-plan | giới hạn 5 phần trăm, và tìm ra 80 trên 100 chênh lệch thật; $N$ trên khoảng 15 |
| $N \approx 8\left(\frac{s_\mathrm{diff}}{\text{chênh lệch}}\right)^2$ cặp | @eq:two-plan-pairs | như trên |

Không công thức nào ở đây thấy được một sai số chỉ nằm trong một nhóm. Sai số ấy đi vào chênh lệch, và $u$ không chứa nó (@sec:two-what-u-leaves-out).

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N_1$, $N_2$ | số lượng số đọc trong hai nhóm | @sec:a-gap-and-its-uncertainty |
| $s_1$, $s_2$ | độ lệch chuẩn của hai nhóm, cùng đơn vị với số đọc | @sec:a-gap-and-its-uncertainty |
| $u$ | độ không đảm bảo đo chuẩn của chênh lệch, cùng đơn vị với số đọc | @sec:a-gap-and-its-uncertainty |
| $t$ | chênh lệch đếm bằng độ không đảm bảo, không có đơn vị | @sec:a-gap-and-its-uncertainty |
| $P$ | giá trị P, một khả năng từ 0 đến 1 | @sec:shuffle-the-labels |
| $\nu$ | số bậc tự do, không có đơn vị | @sec:a-brewer-with-few-readings |
| $u_1$, $u_2$ | độ không đảm bảo đo chuẩn của hai trung bình | @sec:two-groups |
| $t_{95}$ | giá trị $t$ mà may rủi vượt qua trong 5 trên 100 trường hợp | @sec:two-groups |
| $s_\mathrm{p}$ | một $s$ chung cho cả hai nhóm | @sec:two-groups |
| $F$ | tỉ số của bình phương hai độ lệch chuẩn, không có đơn vị | @sec:two-groups |
| $s_\mathrm{diff}$ | độ lệch chuẩn của các hiệu trong các cặp | @sec:pairs |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày sau mới trả lời. Mục cần xem lại ghi trong ngoặc.

1. Hai chênh lệch đều là 1 phần trăm. Vì sao một cái có thể chắc chắn, còn cái kia chẳng là gì? (@sec:a-gap-and-its-uncertainty)
2. Chữ "nếu" làm gì trong định nghĩa của $P$? (@sec:shuffle-the-labels)
3. Vì sao $t$ bằng 2,5 với 4 số đọc có ít sức nặng hơn với 40? (@sec:a-brewer-with-few-readings)
4. Điều gì hỏng khi bạn dồn hai độ phân tán không bằng nhau vào một $s$? (@sec:two-groups)
5. Khi nào ghép cặp có ích, và khi nào không? (@sec:pairs)
6. Một người bạn đo mãi cho đến khi $P$ xuống dưới 0,05. Bạn nói gì với bạn ấy? (@sec:how-many-readings)
