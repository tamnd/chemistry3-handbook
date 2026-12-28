---
title: Tóm tắt
source: content/A3-instrumental-analysis/08-paper-and-thin-layers/summary.md
source_hash: 0de8bbb1
translator: agent:vi-2026-12
reviewed_by: ""
---

Có phải tờ giấy đã làm ra ba màu không? Không. Nó cho mỗi màu một số lần nghỉ khác nhau. @fig:ppr-summary gói cả chương vào một hình.

::: figure fig:ppr-summary {fig=a3-08-summary-time-and-place width=1}
Một ngọn đồi trên dải giấy của nó. Phần thời gian cho vị trí, còn số bước cho bề rộng.
:::

- *Một tốc độ.* Lúc đang đi, mọi phân tử đều nhanh như chất lỏng. Khoảng cách sinh ra ở những chiếc ghế (@sec:ppr-benches).
- *Phần thời gian.* $R_\mathrm{f}$ là phần thời gian mà một chất ở trong chất lỏng đang đi (@law:ppr-share-of-time). Mép trước đi chậm cũng không hại gì (@der:ppr-share).
- *Sai số.* Với 1 mm ở mỗi độ dài và mép trước ở 60 mm, $R_\mathrm{f}$ đúng đến chừng 0,02. Quy tắc là @eq:ppr-rf-error. Ba dải giấy và một người thứ hai cho bạn biết nhiều hơn cái thước.
- *Khác hay không.* Hai giá trị khác nhau khi chúng cách nhau xa hơn mức ngẫu nhiên cho phép. Hai giá trị bằng nhau thì không chứng minh gì (@sec:ppr-different).
- *Xa và rộng.* Sau $n$ bước, một vết đứng ở $np$ và có độ phân tán $\sqrt{np(1-p)}$ (@der:ppr-binomial). Quãng đường thắng bề rộng.
- *Khác biệt nhỏ thì phải trả giá đắt.* Khác biệt còn một nửa thì cần số bước gấp bốn.
- *Ở giữa là tốt nhất.* Một cặp dễ tách nhất khi hai phần của nó ở gần một nửa (@ex:ppr-best-place).
- *Chất lỏng có tiếng nói.* Nó có thể đảo ngược thứ tự, và vì thế chất lỏng thứ hai là nhân chứng thứ hai (@sec:ppr-change-liquid).
- *Có bao nhiêu.* Độ đậm của một vết bị cong. Một hàng những lượng đã biết trên cùng một bản mỏng đổi nó thành một con số (@sec:ppr-row).

## Các công thức và giới hạn của chúng

| Phát biểu | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $R_\mathrm{f} = p$ | @eq:ppr-share | chất lỏng thấm đầy giấy cho đến mép trước, và dọc đường không có nước nào bay đi |
| $u(R_\mathrm{f})$ từ hai độ dài | @eq:ppr-rf-error | cái thước là nguyên nhân duy nhất; các dải giấy khác nhau nhiều hơn thế |
| trung bình $np$, độ phân tán $\sqrt{np(1-p)}$ | @eq:ppr-hill | mọi bước bằng nhau và độc lập với nhau, và lúc đầu vết là một điểm |
| $K/S = (1-R)^2/(2R)$ | @eq:ppr-kubelka | một lớp dày, mờ và đều; hãy thử nó bằng một hàng chất chuẩn |

Một dòng cho bảng các máy đo ở Chương 14:

| Máy đo | Câu hỏi của nó | Nếu không có chất ấy |
| ---------------- | ------------------------ | ------------------------ |
| giấy hoặc lớp mỏng | chất nào chia thời gian ra sao, và vết đậm bao nhiêu? | một chỗ sạch, và đó không phải là bằng chứng của sự vắng mặt |

## Năm câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Một màu ở phía trước một màu khác. Lúc đang đi thì màu nào nhanh hơn? (@sec:ppr-benches)
2. Vì sao nước leo càng lúc càng chậm mà không ảnh hưởng gì? (@sec:ppr-share)
3. Một quãng đường dài ra gấp bốn. Bề rộng của vết thay đổi thế nào? (@sec:ppr-far-wide)
4. Một vết trong một chất lỏng chứng minh được điều gì? (@sec:ppr-change-liquid)
5. Vì sao hàng chất chuẩn đứng trên cùng một bản mỏng với chất chưa biết? (@sec:ppr-row)
