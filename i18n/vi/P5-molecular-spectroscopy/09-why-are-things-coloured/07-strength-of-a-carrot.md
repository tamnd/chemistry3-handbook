---
title: Độ mạnh của một củ cà rốt
source: content/P5-molecular-spectroscopy/09-why-are-things-coloured/07-strength-of-a-carrot.md
source_hash: 5865408a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số của bài này đến từ một bảng mở. Một chương trình đã làm các phép tính, và chưa có bạn đọc nào làm bài này giúp chúng tôi.

## Câu hỏi

Dải của beta-carotene mạnh đến đâu, và điện tích đung đưa bao xa trong đó? Bạn cần chín con số, một phép cộng và một căn bậc hai.

::: lab lab:cfl-strength-of-a-carrot (Cắt một dải thành những cột) {kind=data data=carrot-and-leaf materials="none"}

Bạn cần giấy kẻ ô và một máy tính đơn giản. Công việc mất khoảng 40 phút. Phổ này được đo năm 1995 trong một dung dịch [@omlccarotene2026]. Chúng tôi đã đọc nó ở chín số sóng. Tệp `data/P5/carrot-and-leaf` có một giá trị cho cứ mỗi hai nanômét.

| Giữa cột, cm⁻¹ | Bước sóng, nm | ε, L/(mol cm) |
| ---: | ---: | ---: |
| 18 500 | 540,5 | 1800 |
| 19 500 | 512,8 | 7600 |
| 20 500 | 487,8 | 86 000 |
| 21 500 | 465,1 | 111 100 |
| 22 500 | 444,4 | 131 500 |
| 23 500 | 425,5 | 105 500 |
| 24 500 | 408,2 | 68 700 |
| 25 500 | 392,2 | 46 200 |
| 26 500 | 377,4 | 29 800 |

1. **Dự báo.** Đỉnh ở 139 500. Độ mạnh $f$ nhỏ hơn 1, gần 1 hay lớn hơn 1? Hãy dùng quy tắc nhanh của @ex:cfl-as-strong-as-it-gets.
2. Vẽ chín cột. Mỗi cột rộng 1000 cm⁻¹. Trục ngang đi từ 18 000 đến 27 000 cm⁻¹.
3. **Diện tích.** Cộng chín độ cao rồi nhân tổng với bề rộng.
4. **Độ mạnh.** Nhân diện tích với $4{,}32 \times 10^{-9}$.
5. **Điểm giữa.** Nhân mỗi độ cao với số sóng của nó, cộng chín tích lại, rồi chia cho tổng các độ cao. Đó là số sóng mà tại đó dải được thăng bằng.
6. **Độ đung đưa.** Tính $\mu = \sqrt{f / (4{,}70 \times 10^{-7}\,\tilde\nu)}$ bằng debye, với số sóng của bước 5.
7. **Một độ dài.** Một electron dời đi 1 pm làm ra 0,0480 D. μ của bạn ứng với bao nhiêu picômét?

:::

## So sánh

Hãy làm phần của bạn trước. @fig:cfl-data-carotene có cả đường cong, và @fig:cfl-data-strips có các cột của chúng tôi.

::: figure fig:cfl-data-carotene {fig=p5-09-data-carotene width=1}
Beta-carotene trong một dung dịch, từ 380 đến 560 nm. Đo được [@omlccarotene2026]. Trục đi theo bước sóng, như máy đo đưa ra.
:::

::: figure fig:cfl-data-strips {fig=p5-09-data-area-in-strips width=1}
Cùng một dải theo số sóng, với chín cột của bài thực hành. Trong hình này, diện tích bằng nhau nghĩa là độ mạnh bằng nhau.
:::

| Bước | Kết quả |
| --- | ---: |
| Tổng các độ cao | 588 200 L/(mol cm) |
| Diện tích | 5,88 × 10⁸ L/(mol cm²) |
| Độ mạnh $f$ | 2,54 |
| Điểm giữa của dải | 22 820 cm⁻¹ |
| Độ đung đưa của điện tích | 15,4 D |
| Thành độ dài cho một điện tích | 320 pm |

**Các con số nói gì.** Độ mạnh lớn hơn 1. Vậy có hơn một electron tham gia. Điện tích đung đưa như thể một electron trọn vẹn đi tới đi lui trên 320 pm, dài hơn hai liên kết một chút. Dãy liên kết đôi dài 2583 pm, gấp tám lần. Vậy electron *không* chạy từ đầu này đến đầu kia của phân tử.

**So với cái hộp tự do.** Trong một cái hộp tự do dài 2583 pm, chính bước nhảy ấy sẽ có độ đung đưa 739 pm (@exr:cfl-lycopene-in-a-box hỏi về nó). Giá trị đo được chưa đến một nửa. Đây là dấu hiệu thứ hai cho thấy dãy không phải là một cái hộp tự do. Dấu hiệu thứ nhất là năng lượng.

**Điều mà các con số không nói.** Dải không có điểm cuối rõ ràng. Ở 26 500 cm⁻¹, độ cao vẫn là 29 800, và chúng tôi đã cắt ở đó. Nếu bạn dừng ở 25 000 cm⁻¹, bạn được $f = 2{,}21$. Nếu bạn đi tiếp, bạn cộng thêm ánh sáng có thể thuộc về một bước nhảy khác. Tệp chấm dứt ở 380 nm, sớm hơn điểm cuối của cột cuối cùng một chút. Vì vậy tất cả các điểm của tệp cộng lại cho $f = 2{,}45$. Vậy người ta biết độ mạnh này đến khoảng 10 đến 15 phần trăm, và không máy tính nào làm nó tốt hơn. Chúng tôi cũng lấy ε của dung dịch như nó vốn có. Một phép hiệu chỉnh theo chiết suất của dung môi sẽ đổi μ thêm vài phần trăm.

**Nếu số của bạn khác.** Nếu $f$ của bạn gần 0,05, bạn đã cộng các cột theo nanômét. Nếu μ của bạn gần 237 D, bạn đã quên căn bậc hai. Nếu độ dài ra 0,7 pm, bạn đã nhân với 0,0480 chứ không chia.

**Thay đổi một điều.** Hãy lấy những cột rộng 2000 cm⁻¹: chỉ dùng các hàng có 18 500; 20 500; 22 500; 24 500 và 26 500. $f$ thay đổi bao nhiêu? Điều này nói gì về chín cột?
