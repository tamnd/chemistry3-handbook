---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/10-random-molecules/summary.md
source_hash: 4f5e2fd6
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta hỏi một tế bào có 30 bản sao cùng một câu hỏi, và lần nào nó cũng trả lời bằng một con số khác. @fig:rnd-summary vẽ đường đi từ xúc xắc đến một câu trả lời mà người khác kiểm tra được.

::: figure fig:rnd-summary {fig=f5-10-summary-random width=1}
Từ hạt giống đến câu trả lời. Trong mỗi khung có câu hỏi mà một người lạ có thể hỏi về nó.
:::

1. *Xúc xắc là một quy tắc.* Nhân, cộng, giữ số dư. Cùng hạt giống thì cùng câu chuyện trở lại, nên hãy ghi hạt giống ra (@def:rnd-seed). Một quy tắc hỏng có thể trông ổn ở từng số mà hỏng ở từng cặp (@sec:rnd-bad-rules).
2. *Định luật phân rã cho mỗi bản một xác suất chứ không cho nó một ngày hẹn.* Trong một bước dài $\Delta t$, xác suất ấy là $1 - \mathrm{e}^{-k\Delta t}$. Từ 30 bản, còn lại đúng 15 thì bảy tế bào mới có một, và bản cuối cùng mất đi khi đường cong trơn đã xuống dưới một từ lâu (@ex:rnd-last-one).
3. *Câu trả lời của các lần thử có độ xê dịch.* Số lần thử gấp bốn thì độ xê dịch còn một nửa (@law:rnd-root-n). Không có độ xê dịch, câu trả lời chỉ là một con số.
4. *Một chuyến đi tìm ra được một định luật.* Hãy giữ bước nào đi xuống, thỉnh thoảng giữ bước đi lên, và đếm chỗ bạn đang đứng, kể cả khi chẳng có gì nhúc nhích (@law:rnd-metropolis). Các tỉ lệ của Boltzmann tự hiện ra.

Bạn đem được bốn điều này đến bất cứ câu hỏi nào có quá nhiều trường hợp để viết ra hết: một hàng người đợi, một đám đông, hình dạng của một phân tử dài. Hãy cho mỗi phần xác suất của nó, gieo xúc xắc nhiều lần, rồi nói các câu trả lời cách nhau bao xa.

## Công thức

| Công thức | Dùng để làm gì | Khi nào nó hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $x_\mathrm{next} = (a\,x + c) \bmod m$ | làm ra một dãy số trông như ngẫu nhiên | khi chọn $a$, $c$ và $m$ không tốt; với các bí mật thì lúc nào cũng hỏng |
| $p = 1 - \mathrm{e}^{-k\Delta t}$ | tính xác suất để một bản mất đi trong một bước | với phân rã bậc một thì không bao giờ; dạng ngắn $k\,\Delta t$ hỏng khi nó không nhỏ |
| $1/(Nk)$ | tính khoảng đợi trung bình đến sự kiện tiếp theo khi có $N$ bản | khi các bản tác động lên nhau |
| $u = s/\sqrt n$ | tính độ xê dịch của trung bình $n$ lần thử | khi các lần thử biết về nhau, như trong một chuyến đi |
| $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ | tính xác suất để giữ một bước đi lên | khi dùng để nói về thời gian: một bước đi không phải là một giây |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $a$, $c$, $m$ | số nhân, số cộng vào, cỡ của bánh xe | @sec:rnd-wheel |
| $k$ | hằng số tốc độ của một bản, 1/min | @sec:rnd-chance-in-a-step |
| $p$, $\Delta t$ | xác suất mất đi trong một bước; độ dài của bước, min | @sec:rnd-chance-in-a-step |
| $N$ | số bản còn lại | @sec:rnd-clocks |
| $u$ trong $1-u$ | một số của xúc xắc, từ 0 đến dưới 1 | @sec:rnd-clocks |
| $u$, $s$, $n$ | độ xê dịch của một câu trả lời, độ phân tán của một lần thử, số lần thử | @sec:rnd-root |
| $q$ | một phần, một tỉ lệ | @sec:rnd-root |
| $\Delta E$, $k_\mathrm{B}T$ | khoảng cách giữa hai mức; năng lượng mà nhiệt độ mang đến | @sec:rnd-metropolis |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai mới trả lời. Trong ngoặc là mục để bạn quay lại xem.

1. Trong một số giả ngẫu nhiên, cái gì là ngẫu nhiên? (@sec:rnd-wheel)
2. Vì sao một chương trình in ra hạt giống của nó? (@sec:rnd-seed)
3. Trong 30 bản, sau một chu kì bán huỷ còn lại 12. Có gì sai chăng? (@sec:rnd-many-cells)
4. Bản nào mất đi tiếp theo, và khi nào? (@sec:rnd-clocks)
5. Câu trả lời của bạn có độ xê dịch 4 phần trăm. Muốn có 1 phần trăm thì tốn bao nhiêu? (@sec:rnd-root)
6. Một bước đi bị từ chối. Bạn đếm cái gì? (@sec:rnd-metropolis)
