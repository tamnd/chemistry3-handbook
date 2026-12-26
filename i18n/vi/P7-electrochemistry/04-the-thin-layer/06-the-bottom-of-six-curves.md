---
title: Đáy của sáu đường cong
source: content/P7-electrochemistry/04-the-thin-layer/06-the-bottom-of-six-curves.md
source_hash: 42e4d945
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, và một bảng tính hoặc một máy tính bỏ túi có phím căn. Các con số lấy từ dữ liệu mở [@ojha2022data]. Chúng tôi lấy chúng ra từ các tệp của tác giả bằng một chương trình. Chưa có người nào so chúng với các tệp ấy.

## Câu hỏi

Bạn có dòng điện của một tinh thể platinum trong sáu dung dịch. Ở đâu thì kim loại không mang điện tích? Điện dung ở chỗ ấy tăng theo muối thế nào? Và một thuyết mất đi điều gì khi bạn chỉ biết áng chừng diện tích của điện cực?

::: lab lab:lay-dip-on-platinum (Ở đâu thì kim loại không có điện tích?) {kind=data data=P7/platinum-dip materials=none}

Bảng ghi một nửa của hiệu giữa dòng điện ở lượt đi lên và ở lượt đi xuống, tính bằng nA. Tốc độ là 10 mV/s. Mặt tinh thể rộng 0,08 cm². Mọi dung dịch đều có perchloric acid 0,1 mmol/L. Hàng đầu cho biết đã thêm bao nhiêu sodium perchlorate. Điện áp đo so với điện cực hydrogen trong cùng một acid.

| $E$, V | 0 | 0,1 mmol/L | 0,3 mmol/L | 0,5 mmol/L | 1 mmol/L | 5 mmol/L |
| --- | --- | --- | --- | --- | --- | --- |
| 0,46 | 71 | 75 | 87 | 90 | 88 | 82 |
| 0,48 | 60 | 65 | 79 | 88 | 90 | 93 |
| 0,50 | 52 | 56 | 70 | 83 | 90 | 103 |
| 0,52 | 45 | 50 | 64 | 78 | 90 | 109 |
| 0,53 | 43 | 48 | 63 | 77 | 90 | 111 |
| 0,54 | 42 | 49 | 64 | 78 | 91 | 112 |
| 0,56 | 45 | 55 | 67 | 81 | 94 | 109 |
| 0,58 | 54 | 65 | 73 | 82 | 92 | 108 |
| 0,60 | 71 | 86 | 92 | 90 | 96 | 121 |

**Việc của bạn.**

1. Vẽ cột thứ nhất, cột thứ ba và cột cuối theo $E$ trên cùng một đồ thị.
2. Tìm chỗ thấp nhất của mỗi cột, nếu nó có. Bạn thấy chỗ trũng ở những cột nào?
3. Đổi hàng 0,53 V sang µF/cm². Dùng các đơn vị để cho thấy ở đây 1 nA là 1,25 µF/cm².
4. Tính $\lambda_\mathrm{D} = \qty{0.304}{nm}/\sqrt{I_m}$ cho mỗi dung dịch. Đừng quên acid. Rồi tính điện dung của đám mây, $69{,}4/\lambda_\mathrm{D}$ theo µF/cm² với $\lambda_\mathrm{D}$ theo nm.
5. Vẽ $1/C_\mathrm{d}$ theo $1/C_\text{mây}$. Dùng thước kẻ một đường thẳng qua các điểm và tìm độ dốc của nó.
6. Vẽ đường của thuyết vào cùng đồ thị, với $C_\text{cứng} = 20\ \text{µF/cm}^2$.
7. Giả sử có người đo sai diện tích, và nó là 0,8 cm². Những kết quả nào của bạn thay đổi?

:::

Hãy tự làm trước. Phần còn lại của trang là kết quả của chúng tôi.

## So sánh

::: figure fig:lay-data-six-curves {fig=p7-04-data-six-curves width=1}
Sáu cột đúng như trong các tệp, ở lượt đi lên và lượt đi xuống. Khoảng cách giữa hai lượt bằng hai lần dòng nạp. Dữ liệu: Ojha, Doblhoff-Dier và Koper, CC BY 4.0. Chúng tôi lấy một giá trị cho mỗi 5 mV.
:::

**Vị trí.** Cột thứ nhất thấp nhất ở 0,54 V, ba cột tiếp theo ở 0,53. Bảng đi theo bước 10 hoặc 20 mV, nên trong độ chính xác của bảng, tất cả là cùng một chỗ. Ở cột 1 mmol/L, bốn giá trị bằng nhau, và không có chỗ trũng nào đáng kể. Ở cột cuối, giá trị thấp nhất nằm ở mép, và đó là chân của một chỗ gồ, không phải một chỗ trũng.

**Độ lớn.** Bạn được 54, 60, 79, 96, 112 và 139 µF/cm². Đó là các số của bảng ở @sec:lay-and-the-size. Có hai số lệch một đơn vị, vì ở đây bạn bắt đầu từ các dòng điện đã làm tròn.

**Độ dốc.** Các điểm cho 0,03. Dùng thước, bạn có thể được 0,025 hoặc 0,04. Đường của thuyết có độ dốc bằng một. Sáu điểm của nó nằm giữa 0,11 và 0,49. Vậy chúng ở rất xa phía trên tờ giấy của bạn, trừ khi bạn kéo trục đứng dài ra ba mươi lần.

**Độ cao ở đầu bên trái.** Đường thẳng gặp mép trái ở 0,005. Theo thuyết, đó là một chia cho điện dung của lớp cứng, và như thế là 200 µF/cm². Đó là con số cho nước xoay tự do (@sec:lay-hard-layer). Đừng vội mừng. Một đường thẳng có độ dốc sai ba mươi lần thì không có quyền mang một ý nghĩa ở đầu của nó.

**Diện tích sai.** Với 0,8 cm², cả sáu giá trị nhỏ đi mười lần, và giá trị đầu là 5,4. Độ dốc lớn hơn mười lần, 0,33. Vị trí của chỗ trũng vẫn thế. Không diện tích nào cho bạn vừa độ dốc bằng một *vừa* một lớp cứng hợp lí: độ dốc bằng một cần 2,4 cm², và khi đó lớp cứng có 6,4 µF/cm².

**Một cách đếm thứ hai nói gì.** Hãy vẽ logarit của $C_\mathrm{d}$ theo logarit của nồng độ. Đám mây đòi độ dốc một nửa. Các điểm cho 0,26. Đồ thị này hoàn toàn không cần diện tích. Vậy một diện tích sai không thể là toàn bộ câu chuyện.

## Nếu số của bạn trông lạ

| Bạn thấy gì | Có lẽ là do đâu |
| --- | --- |
| mọi giá trị của bạn lớn gấp 1000 lần | lẫn nA với µA |
| đám mây trong acid không có muối thì vô hạn | bạn bỏ quên các ion của acid |
| độ dốc của bạn là 30 chứ không phải 0,03 | hai trục bị đổi chỗ |
| điện dung của đám mây giảm khi thêm muối | bạn nhân với $\lambda_\mathrm{D}$ mà không chia |

## Thay đổi một điều

- Lấy hàng 0,46 V. Ở đó các giá trị hầu như không đổi theo muối. Bạn nghi ngờ phản ứng nào?
- Bộ dữ liệu trong thư mục của cuốn sách này còn có các đường cong với lithium và với caesium. Hãy vẽ cùng đồ thị ấy cho chúng. Các tác giả nói rằng độ dốc không phụ thuộc vào muối. Bạn có thấy thế không?
- Chỉ lấy ba điểm đầu. Độ dốc thay đổi bao nhiêu? Điều đó cho bạn biết gì về chữ số cuối?
