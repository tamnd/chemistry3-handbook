---
title: Đồng hồ trong nước ấm
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/07-a-clock-in-warm-water.md
source_hash: c946471f
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập F1 đã lấy sự khuếch tán của nước, độ nhớt và nhiệt độ của nó để làm ra một độ dài (@lab:uni-hidden-length). Ở đây bạn dùng chính những số đo ấy cho một câu hỏi khác. Từ một phép đo ở 25 °C, có nói trước được thời gian khuếch tán ở mọi nhiệt độ khác không?

::: lab lab:stw-water-from-self (Một phép đo và một quy tắc) {kind=data data=F1/water-diffusion}

**Các con số.** Một nhóm đã đo $D$ của nước trong nước từ 0 đến 100 °C, với sai số 0,2 % [@dietrich2018]. Độ nhớt $\eta$ cho biết một chất lỏng đặc sánh đến đâu, và Chương 2 nói về nó. Trong bài này, nó chỉ là một con số lấy từ bảng.

| $t$, °C | 0 | 10 | 20 | 25 | 30 | 40 | 50 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $T$, K | 273,15 | 283,15 | 293,15 | 298,15 | 303,15 | 313,15 | 323,15 |
| $D$, 10⁻⁹ m²/s | 1,130 | 1,536 | 2,022 | 2,296 | 2,590 | 3,240 | 3,968 |
| $\eta$, mPa s | 1,792 | 1,306 | 1,002 | 0,890 | 0,797 | 0,653 | 0,547 |

**Quy tắc.** Chất lỏng đặc sánh giữ phân tử lại, còn hơi ấm thì đẩy nó đi. Vậy hãy thử đoán rằng $D\eta/T$ bằng nhau ở mọi nhiệt độ.

**Việc của bạn.**

1. Tính $D\eta/T$ cho bảy cột. Từ cột đầu đến cột cuối nó giảm bao nhiêu phần trăm? Cũng trong khoảng ấy, $D$ tăng mấy lần?
2. Bây giờ hãy coi như người ta mới chỉ đo $D$ ở 25 °C. Dùng quy tắc để nói trước sáu số còn lại: $D(T) = D(25\,\text{°C})\times\dfrac{0{,}890}{\eta}\times\dfrac{T}{298{,}15}$.
3. Tính sai số của từng số nói trước, theo phần trăm. Quy tắc tốt ở đâu, và kém nhất ở đâu? Sai số ấy có lớn hơn sai số của phép đo không?
4. Hãy dùng quy tắc cho một thứ không được đo ở đây. Với đường, lấy $5{,}2\times10^{-10}$ m²/s ở 25 °C. Quy tắc nói trước số nào cho nước máy ở 10 °C và ở 50 °C?
5. Đường cần bao lâu cho 1 cm ở 10, 25 và 50 °C?
6. Viết một câu nói quy tắc này làm được gì, và một câu nói nó không làm được gì.

:::

## Các con số nói gì {#sec:stw-warm-answer}

Hãy che phần này cho đến khi bạn có bảng của mình.

Các tích là 7,41; 7,08; 6,91; 6,85; 6,81; 6,75 và 6,71, tính theo đơn vị $10^{-15}$ m² Pa/K. Vậy $D\eta/T$ giảm 9,5 % trong khi $D$ tăng 3,5 lần. Các số nói trước từ một điểm ở 25 °C lệch −7,5 % ở 0 °C, −3,3 % ở 10 °C, −0,8 % ở 20 °C, +0,6 % ở 30 °C, +1,5 % ở 40 °C và +2,1 % ở 50 °C. Phép đo thì chính xác đến 0,2 %. Vậy nói cho chặt thì quy tắc này *sai*, thế mà nó vẫn đủ tốt cho mọi phép tính thời gian trong chương.

Với đường, quy tắc nói trước 3,4 ở 10 °C và 9,2 ở 50 °C, tính theo 10⁻¹⁰ m²/s. Từ đó 1 cm mất 41 giờ, 27 giờ và 15 giờ. Trong bài này không ai đo đường cả. Quy tắc được thử với nước trong nước, và một phân tử to hơn có thể theo nó tốt hơn hoặc kém hơn. Hãy viết một câu như thế bên cạnh mỗi con số lấy từ quy tắc mà không phải từ phép đo.

Tập P4 có lí do nằm sau quy tắc ấy: một quả cầu bị kéo qua chất lỏng (@eq:cro-stokes-einstein). Ở đó bạn cũng sẽ thấy vì sao trong quy tắc có cả kích thước của phân tử.
