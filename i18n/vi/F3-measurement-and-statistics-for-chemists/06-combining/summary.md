---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/06-combining/summary.md
source_hash: 556974cb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai khối lượng biết đến 0,002 và 0,02 phần trăm, mà hiệu của chúng chỉ đến 5. Giờ bạn biết rằng không phải dụng cụ nào gây ra điều này. Số gam vẫn giữ nguyên, còn con số nằm dưới chúng nhỏ đi 200 lần. Bạn cũng biết lối ra: khi cần chỗ chênh nhỏ giữa hai vật lớn thì đừng đo hai vật lớn ấy.

- *Hai loại tiền.* Trong tổng và hiệu, bạn trả bằng đơn vị; trong tích và thương, bằng phần trăm. Cả hai bên đều cộng các bình phương (@law:prp-squares). Luỹ thừa thì nhân số phần trăm lên.
- *Một bước.* Với mọi công thức khác, hãy dịch một đại lượng đầu vào đi một đoạn bằng độ không đảm bảo của nó, và xem kết quả dời bao xa, như trong @eq:prp-step. Một bảng tính có một cột cho mỗi đại lượng làm được tất cả.
- *Một nguyên nhân, một ô.* Các bình phương cần những nguyên nhân riêng rẽ. Cái gì hai đại lượng cùng chung thì có một ô riêng. Trong một tổng nó gây hại nhiều hơn bạn tưởng, còn trong một hiệu nó có thể biến mất.
- *Bốn câu đáng nghi.* "Số phần trăm giữ nguyên", "phép chia thì triệt tiêu", "ba số đọc là ba điều chưa chắc" và "cộng hết lại thì an toàn", mỗi câu chỉ đúng trong một trường hợp.
- *Đường bị cong.* Khi bước lên và bước xuống khác nhau nhiều, hãy cho cả hai đầu. Khi có nhiều đại lượng cùng đáng kể, hãy cho một đám đông mười nghìn phần tử đi qua công thức.

@fig:prp-summary-map có các câu hỏi, theo thứ tự chúng đến với bạn ở bàn làm việc.

::: figure fig:prp-summary-map {fig=f3-06-summary-map width=1}
Từ bảng thành phần đến độ không đảm bảo của kết quả, mỗi chặng dừng có một ví dụ của chương này.
:::

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng khi |
| ------------------------ | ------------ | ------------------------------ |
| $u(x \pm y)^2 = u(x)^2 + u(y)^2$ | @eq:prp-squares | các nguyên nhân riêng rẽ; hình dạng nào của điều chưa chắc cũng được |
| $\left(\frac{u(z)}{z}\right)^2 = \left(\frac{u(x)}{x}\right)^2 + \left(\frac{u(y)}{y}\right)^2$ | @eq:prp-relative | $z$ là $xy$ hoặc $x/y$, các nguyên nhân riêng rẽ, và số phần trăm nhỏ |
| $\frac{u(d^n)}{d^n} = \lvert n\rvert\,\frac{u(d)}{d}$ | @eq:prp-power | số phần trăm nhỏ; $n$ có thể là phân số |
| $u^2 = (c_1 u_1)^2 + (c_2 u_2)^2 + \dots$ | @eq:prp-general | đường cong gần như thẳng trên mỗi bước, và các nguyên nhân riêng rẽ |
| $c_1 u_1 = f(x_1 + u_1, \dots) - f(x_1, \dots)$ | @eq:prp-step | bước xuống có độ lớn gần như thế |
| $u(x + y) = 2u(x)$, $u(x - y) = 0$ | @eq:prp-shared | một sai số nằm trong cả hai đại lượng, cùng độ lớn và cùng dấu |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $u(x)$ | độ không đảm bảo đo chuẩn của $x$, cùng đơn vị với $x$ | @sec:prp-four-boxes |
| $u(x)/x$ | độ không đảm bảo tương đối, không có đơn vị, thường tính bằng phần trăm | @sec:prp-relative |
| $e_x$ | sai số của $x$, không ai biết | @sec:prp-four-boxes |
| $c_1$ | độ dốc của kết quả theo đại lượng đầu vào thứ nhất, đơn vị của kết quả chia cho đơn vị của đại lượng ấy | @sec:prp-one-at-a-time |
| $X$ | phần các phân tử là argon, không có đơn vị | @sec:prp-argon |
| $E_\mathrm{a}$ | năng lượng trong số mũ của một tốc độ, kJ/mol | @sec:prp-arrhenius |
| $q$ | hệ số của một cái cân, gần bằng 1, không có đơn vị | @sec:prp-one-cell |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và trả lời các câu này sau một ngày. Trong ngoặc là mục để đọc lại.

1. Vì sao dấu trừ không làm độ không đảm bảo nhỏ đi? (@sec:prp-four-boxes)
2. Nhà hoá học làm thế nào để đo tốt một hiệu nhỏ? (@sec:prp-measure-the-gap)
3. Vì sao thể tích của một quả cầu có 3 phần trăm chứ không phải 1,7, nếu đường kính của nó có 1? (@sec:prp-powers)
4. Bạn viết gì vào mỗi cột của bảng tính? (@sec:prp-sheet)
5. Ba câu hỏi nào giúp tìm ra một nguyên nhân chung? (@sec:prp-one-cell)
6. Khi nào bạn viết hai đầu mà không viết ±? (@sec:prp-bend)
