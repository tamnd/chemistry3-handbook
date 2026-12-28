---
title: Tóm tắt
source: content/A3-instrumental-analysis/01-inside-the-box/summary.md
source_hash: 9207bf4d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Máy đo không đọc một con số có sẵn trên mẫu; nó làm ra con số qua năm bước, và bạn chỉ biết con số đáng giá bao nhiêu khi biết các bước ấy làm gì và máy cho ra gì khi chất cần đo không có mặt.**

- *Năm cái hộp.* Nguồn, mẫu, bộ chọn, đầu dò, con số. Chất cần đo chỉ gặp một hộp trong số đó. Khi thiếu một hộp thì một người làm việc của nó (@sec:ins-kitchen).
- *Ánh sáng thành dòng điện.* Một photon giải phóng một electron, hoặc không giải phóng gì. Dòng điện đếm photon chứ không đếm năng lượng (@law:ins-one-for-one).
- *Ánh sáng quá ít* thì cần một ống nhân, biến một electron thành một triệu trước khi có dây nào thêm nhiễu của mình (@ex:ins-million-fold).
- *Dòng điện thành con số.* Một bộ số hoá $n$ bit có $2^n$ bậc. Một bậc nên nhỏ hơn độ run, và bộ khuếch đại chỉ có ích khi đứng trước bộ số hoá (@sec:ins-few-steps).
- *Chỗ cong và trần.* Tệp ảnh cong có chủ ý. Các máy đo khác thì cong rồi kết thúc ở một cái trần. Hãy pha loãng còn một nửa và đọc lại (@sec:ins-roof-in-record).
- *Mức tối và mẫu trắng* là hai số đọc trống khác nhau, và muốn có phần ánh sáng thì cần cả hai (@ex:ins-dark-and-blank).
- *Một mẫu trắng tốt* có mọi thứ trừ một điều, và đã đi qua cùng những bước ấy (@sec:ins-into-a-blank).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| --- | --- | --- |
| $i = qNe$ | @eq:ins-current | ánh sáng đủ yếu để điốt chưa chạm trần, và đã trừ dòng tối |
| $\Delta U = U/2^n$ | @eq:ins-step | mọi bậc đều rộng bằng nhau |
| $L$ tính từ giá trị $V$ | @eq:ins-share | tệp theo đúng sRGB; điện thoại có thể thay đổi nhiều hơn thế |
| $b_1 = \Delta y/\Delta c$ | @eq:ins-sensitivity | ở phần thẳng, với một cái máy trong một ngày |
| $T = (y - y_0)/(y_\mathrm{B} - y_0)$ | @eq:ins-dark-and-blank | đèn và mức tối không thay đổi giữa các lần đọc |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị |
| --- | --- | --- |
| $y$, $y_\mathrm{B}$, $y_0$ | số đọc, số đọc của mẫu trắng, số đọc trong bóng tối | đơn vị của máy |
| $N$ | số photon đi tới mỗi giây | s⁻¹ |
| $q$ | hiệu suất của đầu dò, số electron cho mỗi photon | không có |
| $i$ | dòng điện | A |
| $n$ | số bit | không có |
| $U$, $\Delta U$ | khoảng đo của bộ số hoá, một bậc của nó | V |
| $V$, $L$ | giá trị trong bức ảnh, phần ánh sáng | không có |
| $b_1$ | độ nhạy, độ dốc của số đọc theo nồng độ | L/mg |

## Sáu câu hỏi cho ngày mai

1. Hãy gọi tên năm cái hộp, và nói mỗi hộp làm gì trong máy ảnh của một chiếc điện thoại.
2. Một photon tím và một photon đỏ đập vào điốt, và cả hai đều bị bắt. Photon nào cho nhiều điện tích hơn?
3. Vì sao một chương trình không sửa lại được điều mà một bộ số hoá thô đã làm mất?
4. 188 và 255 có liên quan gì với nhau?
5. Làm sao biết trong một phút rằng một số đọc có nằm trên trần hay không?
6. Máy sẽ chỉ gì nếu chất cần đo không có mặt? Hãy trả lời cho một cái máy bạn đã dùng tuần trước.
