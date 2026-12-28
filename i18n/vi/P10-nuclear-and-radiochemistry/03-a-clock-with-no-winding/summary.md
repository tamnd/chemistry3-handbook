---
title: Tóm tắt
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/summary.md
source_hash: 49bafbae
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với một nguyên tử mà không ai nói trước được điều gì, và kết thúc với một chiếc đồng hồ mà không ngọn lửa nào làm sai được. Một câu đã dẫn từ đầu này đến đầu kia: *mỗi nguyên tử có cùng một xác suất trong mỗi giây.*

::: figure fig:clk-summary {fig=p10-03-summary-one-chance width=1}
Từ một xác suất đến một chuỗi. Mỗi bước sang phải dùng bước đứng trước nó và không dùng gì mới.
:::

- *Một nguyên tử* có một xác suất và không có tuổi. Nguyên tử nào đi tiếp theo thì không có câu trả lời, còn bao nhiêu nguyên tử đi thì có câu trả lời tốt (@sec:clk-random-or-not).
- *Nhiều nguyên tử* theo $N = N_0\,\mathrm{e}^{-\lambda t}$, tính trung bình (@law:clk-exponential).
- *Ba cách viết thời gian cho một hằng số.* Chu kì bán rã là $0{,}693/\lambda$, thời gian sống trung bình là $1/\lambda$, và trên một trục có hệ số bằng nhau thì hằng số là độ dốc (@sec:clk-half-again, @sec:clk-mean-life, @sec:clk-log-axis).
- *Độ phóng xạ* là $\lambda N$. Gam đối gam, nuclit sống ngắn có độ phóng xạ lớn nhất (@sec:clk-grams).
- *Hai lối ra* có hai phần và một chu kì bán rã. Trong một trăm phân rã của kali-40, 89 cho calcium và 11 cho argon (@sec:clk-potassium).
- *Một đứa con* tăng lên rồi giảm xuống. Ở đỉnh, độ phóng xạ của con đúng bằng của mẹ (@sec:clk-top).
- *Cuối cùng* thì nuclit chậm nhất giữ nhịp (@sec:clk-pace).
- *Một chuỗi dài đi đều bước* khi mẹ của nó hầu như không thay đổi: cùng một độ phóng xạ ở mỗi bậc, và những số nguyên tử khác nhau nhiều luỹ thừa của mười (@def:clk-secular-equilibrium). Radon (rađon) có đủ 99 phần trăm sau 25 ngày (@ex:clk-radon).
- *Không ai giục được nó.* Thay đổi mà bạn thấy ở đây là 0,8 phần trăm, với beryllium-7 và các electron của chính nó (@sec:clk-beryllium).

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $N = N_0\,\mathrm{e}^{-\lambda t}$ | @eq:clk-exponential | có một nuclit, không gì được thêm vào, và có nhiều nguyên tử hoặc ta nói về giá trị trung bình |
| $t_{1/2} = \ln 2/\lambda$ | @eq:clk-half-life | luôn luôn, với một nuclit |
| $\mathcal{A} = \lambda N$ | @eq:clk-activity | luôn luôn, tính trung bình. Với một hỗn hợp thì các độ phóng xạ cộng lại |
| $\mathcal{A} = \ln 2\; m N_\mathrm{A}/(t_{1/2} M)$ | @eq:clk-grams | khối lượng là của chính nuclit, không phải của một muối hay một tảng đá |
| $N_2 = N_1(0)\,\frac{\lambda_1}{\lambda_2-\lambda_1}(\mathrm{e}^{-\lambda_1 t}-\mathrm{e}^{-\lambda_2 t})$ | @eq:clk-daughter | lúc đầu chưa có con, và hai hằng số khác nhau |
| $\mathcal{A}_2 = \mathcal{A}_1(1-\mathrm{e}^{-\lambda_2 t})$ | @eq:clk-grows-in | mẹ hầu như không thay đổi trong thời gian $t$ |

## Chỗ hay sai, và cách tránh

| Chỗ sai | Cách tránh |
| ------------------------------ | -------------------------------------------- |
| Lẫn chu kì bán rã với thời gian sống trung bình | Sau cái thứ nhất còn 50 phần trăm, sau cái thứ hai còn 37 |
| Lấy khối lượng của muối làm khối lượng của nuclit | Đi từ gam sang nguyên tử bằng hai bước viết ra giấy |
| Để nguyên năm trong một công thức cho becquerel | Trước hết đổi mỗi chu kì bán rã ra giây |
| Đọc một chu kì bán rã từ một đường bị cong | Bắt đầu ở cuối, trừ đi, rồi nhìn lại |
| Tưởng độ phóng xạ bằng nhau là số nguyên tử bằng nhau | Nhân với thời gian sống trung bình |
| Tưởng đỉnh của con là chỗ mẹ và con *đông* bằng nhau | So sánh các dòng, đừng so sánh các đám đông |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N$, $N_0$ | số nguyên tử, bây giờ và lúc đầu | @law:clk-exponential |
| $\lambda$ | hằng số phân rã, 1/s | @def:clk-decay-constant |
| $t_{1/2}$ | chu kì bán rã, s hoặc đơn vị thời gian bất kì | @eq:clk-half-life |
| $\tau$ | thời gian sống trung bình, $1/\lambda$ | @eq:clk-mean-life |
| $\mathcal{A}$ | độ phóng xạ của mẫu, Bq | @def:clk-activity |
| $b_i$ | tỉ số phân nhánh của kiểu phân rã $i$ | @def:clk-branching |
| $N_1$, $N_2$ | số mẹ, số con | @eq:clk-two-rules |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng vào ngày mai. Nếu một câu không nhớ ra, hãy tìm đến mục đứng sau nó.

1. Một nguyên tử đã đợi mười chu kì bán rã có điểm gì chung với một nguyên tử mới? Xem @sec:clk-no-memory.
2. Làm sao đi từ một xác suất cho một giây đến một chu kì bán rã? Xem @sec:clk-half-again.
3. Hai mẫu có cùng độ phóng xạ, và một mẫu có số nguyên tử nhiều gấp một trăm lần. Bạn biết gì về các chu kì bán rã? Xem @sec:clk-few-or-many.
4. Điều gì bằng nhau ở đỉnh đường cong của con? Xem @sec:clk-top.
5. Sau bao lâu thì một con đi đều bước với một mẹ hầu như không thay đổi? Xem @sec:clk-how-long.
6. Vì sao beryllium-7 là nuclit mà ở đó người ta thấy được tác động của hoá học? Xem @sec:clk-beryllium.
