---
title: Tóm tắt
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/summary.md
source_hash: ea1b2bc4
translator: agent:vi-2026-12
reviewed_by: ""
---

Giữa cốc trà và ngọn đồi ở phút 3,4, những gì đã phải diễn ra cho đúng? Bây giờ bạn nói được rồi. @fig:clm-summary gói cả chương vào một hình.

::: figure fig:clm-summary {fig=a3-09-summary-column width=1}
Điều gì dời chỗ một pic, điều gì làm nó rộng ra, và điều gì tách hai pic khỏi nhau.
:::

- *Một cái ống và một chiếc đồng hồ.* Mọi phân tử có cùng một quãng đường. Chúng trôi trong cùng một thời gian $t_0$, phần còn lại là ngồi (@sec:clm-rested).
- *Đĩa.* Một pic hẹp so với thời gian của nó đến từ một cột có nhiều đĩa. Hãy lấy bề rộng ở nửa chiều cao và @eq:clm-plates.
- *Ba nguyên nhân làm pic rộng ra.* Nhiều đường đi, đi lang thang, và những phân tử buông ra chậm. Bơm chạy chậm thì việc đi lang thang gây hại, còn bơm chạy nhanh thì việc buông ra chậm gây hại (@sec:clm-speed).
- *Hạt nhỏ* giúp ta hai lần và đòi áp suất: nhỏ bằng một nửa thì phải đẩy mạnh gấp bốn.
- *Khoảng cách.* $R_\mathrm{s}$ là khoảng cách chia cho bề rộng trung bình ở chân (@def:clm-resolution). Với 1,5, hai ngọn đồi bằng nhau tách nhau tốt.
- *Ba cách.* Khi ống dài ra, độ phân giải chỉ tăng theo căn bậc hai của chiều dài (@der:clm-root-of-length). Hoá học khác có thể đem lại nhiều hơn mà không tốn thêm thời gian, nhưng không ai hứa trước. Kiên nhẫn thì lúc đầu có lời.
- *Khí hay lỏng.* Chất nào bay được mà không vỡ thì đi với chất khí trong một cái lò. Các chất còn lại đi với chất lỏng và một cái bơm (@sec:clm-who-flies).
- *Đầu dò nào cũng mù trước một thứ gì đó.* Vậy một đường nằm ngang chỉ là câu trả lời cho những chất mà nó nhìn thấy được.
- *Một pic là một thời gian.* Nó không chứng tỏ chất nào có mặt. Một chỗ trống thì có thể chứng tỏ chất nào không có mặt (@sec:clm-when).
- *Diện tích* cho biết lượng chất, khi mọi pic trong ngày có cùng một kiểu đường nền. Một người bạn trong mẫu chữa được sai số của lần bơm mẫu.

## Các công thức và giới hạn của chúng

| Phát biểu | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $N$ từ thời gian và bề rộng | @eq:clm-plates | pic có hình đường cong phân bố chuẩn, và lò hoặc hỗn hợp chất lỏng không thay đổi trong lượt chạy |
| $R_\mathrm{s}$ của hai pic | @eq:clm-gap | luôn đúng; nó có nghĩa gì với phần mất ở thung lũng thì tuỳ vào cỡ của hai pic |
| $R_\mathrm{s} \propto \sqrt{L}$ | @eq:clm-root | ống dài hơn thuộc cùng loại và có cùng dòng chảy |
| diện tích là $1{,}064\,h\,w_{1/2}$ | @sec:clm-area | không có đuôi; nếu có thì cộng các số đọc lại |

Một hàng cho bảng các máy đo ở Chương 14:

| Máy đo | Câu hỏi của nó | Nếu không có chất ấy |
| ---------------- | ------------------------ | ------------------------ |
| cột sắc kí khí hoặc cột sắc kí lỏng | nó ra khi nào, và diện tích lớn bao nhiêu? | một đường nằm ngang ở thời gian của nó, tính đến giới hạn của đầu dò |

## Năm câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Hai pic ra ở phút 3 và phút 6. Lúc đang đi, phân tử nào nhanh hơn? (@sec:clm-rested)
2. Trong một cái cột, các đĩa ở đâu? (@sec:clm-ten)
3. Vì sao bơm chạy quá chậm làm các pic rộng ra? (@sec:clm-three-reasons)
4. Một ống dài gấp đôi đem lại gì, và phải trả giá gì? (@sec:clm-longer)
5. Một pic trơn đứng ở đúng thời gian. Bạn được phép viết câu nào? (@sec:clm-when)
