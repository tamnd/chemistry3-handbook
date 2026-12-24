---
title: Tóm tắt
source: content/A1-quantitative-analysis/11-calibration/summary.md
source_hash: 21ec0d64
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai đường thẳng ở đầu chương có cùng một con số ở cuối trang. Bây giờ bạn biết phải nhìn vào đâu. Bỏ đường thẳng ra, thì một đường để lại một đám mây và đường kia để lại một hình cung. @fig:cal-summary có các câu hỏi của chương này theo thứ tự mà bạn hỏi chúng.

::: figure fig:cal-summary {fig=a1-11-summary-choose-a-ruler width=1}
Cái thước nào? Bốn câu hỏi, và con đường mà mỗi câu trả lời mở ra. Một mẫu có thể cần nhiều hơn một con đường: sửa xong một chỗ thì đi tiếp đến câu hỏi sau. Sự trôi cũng là một kiểu, và cách chữa nó là một thứ tự xáo trộn vào một ngày khác.
:::

- *Đường chuẩn biến một tín hiệu thành một nồng độ.* Nó đến từ các mẫu chuẩn, và mẫu trắng là một trong số đó (@def:cal-calibration-line, @sec:cal-five-and-blank).
- *Hãy xáo thứ tự.* Một sự trôi đi cùng với nồng độ thì trốn vào độ dốc (@sec:cal-order).
- *Mỗi cốc một phần riêng, và một dung dịch gốc thứ hai.* Sai số của dung dịch gốc không để lại dấu vết gì ở các điểm (@sec:cal-dilution).
- *Mẫu nằm giữa các mẫu chuẩn* (@sec:cal-where).
- *Hãy nhìn phần còn lại.* Một hình cung đòi một đường cong hoặc một khoảng ngắn hơn, một cái phễu đòi các trọng số, một sự trôi đòi một ngày khác (@sec:cal-shape-and-cause, @sec:cal-three-ways-out).
- *Những lần làm lại cho biết một phần dư được phép lớn đến đâu* (@sec:cal-lack-of-fit).
- *Thanh ngắn nhất ở giữa, còn tính bằng phần trăm thì ngắn nhất ở đầu trên* (@eq:cal-read-back, @sec:cal-waist).
- *Nền mẫu có thể dời đường thẳng hoặc làm nó quay đi.* Một mẫu trắng tìm ra phần dời, và một lần thêm đã biết tìm ra phần nghiêng (@def:cal-matrix-effect, @sec:cal-tilt).
- *Phương pháp thêm chuẩn dùng mẫu làm cái thước của chính nó.* Đường thẳng gặp trục tại $-c_0$, dù độ dốc là bao nhiêu (@law:cal-additions-meet-the-axis).
- *Chất nội chuẩn đi cùng đường* và mất cùng một tỉ phần (@def:cal-internal-standard).
- *Giới hạn phát hiện là $3 s_0/B$, và nó là một lời hứa có một khả năng sai.* Một mẫu nằm ngay ở giới hạn thì cứ hai lần được tìm ra một lần (@def:cal-detection-limit, @sec:cal-promise).
- *Hãy viết "dưới 0,08 mg/L" và đừng bao giờ viết "0"* (@sec:cal-report).

## Cái gì hỏng, và cái gì giúp được

| Cái gì hỏng | Cái gì giúp được |
| --- | --- |
| $r^2 = 0{,}999$, vậy đường thẳng tốt | vẽ các phần dư |
| Đường thẳng bị đóng đinh vào số 0 | để cho mẫu trắng là một điểm |
| Mẫu nằm cao hơn cốc cuối cùng | pha loãng nó với một hệ số đã biết |
| Thanh được tính từ hai thanh của độ dốc và của hằng số | dùng @eq:cal-read-back, công thức xuất phát từ chính giữa |
| Một cốc được đo ba lần và được gọi là ba mẫu | làm mẫu ba lần |
| Một đường thẳng sạch trong nước được dùng cho một món súp | một lần thêm đã biết |
| Dùng các lần thêm để chống lại một màu của mẫu | các lần thêm sửa phần nghiêng; hãy lấy một mẫu trắng cho phần dời |
| Thể tích tăng theo mỗi lần thêm | làm đầy đến cùng một thể tích |
| "Không tìm thấy" được gõ vào thành 0 | viết ra giới hạn |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $A_0$ | tín hiệu của một mẫu không có gì bên trong, không có đơn vị nếu là độ hấp thụ | @def:cal-calibration-line |
| $B$ | độ dốc của đường chuẩn, L/mg | @def:cal-calibration-line |
| $s$ | độ phân tán của các điểm quanh đường thẳng, theo đơn vị của tín hiệu | @sec:cal-five-and-blank |
| $S_{cc}$ | tổng các bình phương khoảng cách từ các mẫu chuẩn đến trung bình của chúng, mg²/L² | @sec:cal-where |
| $M$, $N$ | số lần đo mẫu, số điểm trên đường thẳng | @sec:cal-where |
| $c_0$ | nồng độ trong mẫu trước khi thêm, mg/L | @law:cal-additions-meet-the-axis |
| $x$ | nồng độ thêm vào, mg/L | @law:cal-additions-meet-the-axis |
| $s_0$ | độ phân tán của mẫu trắng | @def:cal-detection-limit |
| $c_\mathrm{L}$ | giới hạn phát hiện, mg/L | @def:cal-detection-limit |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời vào ngày mai. Mục để quay lại nằm trong ngoặc.

1. Sáu cốc hoàn hảo được đo từ loãng đến đậm trong khi đèn nóng dần lên. Bạn thấy gì ở các phần dư? (@sec:cal-order)
2. Làm sao bạn biết một hình cung có lớn hay không? (@sec:cal-lack-of-fit)
3. Một mẫu trắng bằng súp không cho thấy gì cả. Bạn có được dùng đường thẳng của nước không? (@sec:cal-tilt)
4. Vì sao súp không làm phiền phương pháp thêm chuẩn, dù nó làm tín hiệu của mọi cốc yếu đi? (@sec:cal-additions)
5. Một cốc có lượng chất đúng bằng giới hạn phát hiện. Nó được tìm ra bao nhiêu lần? (@sec:cal-promise)
