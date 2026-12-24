---
title: Hydrogen iodide của năm 1899
source: content/P4-chemical-kinetics/04-one-step-or-many/07-the-iodide-of-1899.md
source_hash: 21e1d02d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng số liệu của mục này và một máy tính bỏ túi, hoặc một bảng tính. Một chương trình đã gõ các con số từ ảnh chụp các trang in, và lần gõ thứ hai, cũng do một chương trình làm, cho kết quả trùng với lần đầu. Chưa có người nào so chúng với bản giấy.

## Câu hỏi

Có phải mỗi giai đoạn được chính chiều nghịch của nó bù lại không? Max Bodenstein đã đo ba con số mà bạn cần cho câu trả lời, mỗi con số đo riêng: chiều thuận, chiều nghịch và cân bằng [@bodenstein1899]. Chúng khớp nhau đến mức nào? Và khi chúng khớp không tốt thì lỗi ở đâu?

::: lab lab:ste-the-iodide-of-1899 (Một hằng số, tìm theo hai cách) {kind=data data=hydrogen-iodide-1899}

Đừng làm lại thí nghiệm này. Bình thuỷ tinh kín và nóng có hydrogen bên trong có thể nổ, còn hydrogen iodide và iodine làm hại mắt và phổi. Ở đây mọi việc chỉ làm với các con số.

**Các con số.** Hằng số thứ nhất là cho chiều thuận, từ hydrogen và iodine. Hằng số thứ hai là cho chiều nghịch. Cả hai đều đếm xem HI thay đổi nhanh thế nào. Đơn vị nồng độ là nồng độ của một chất khí ở 0 °C và 1 atm (1/22,414 mol/L), và đơn vị thời gian là phút. Cột cuối là phần HI đã tách ra ở trạng thái cân bằng, $\alpha$.

| $t$, °C | $T$, K | $k$ thuận | $k$ nghịch | $\alpha$ |
| --- | --- | --- | --- | --- |
| 508 | 781 | 3,58 | 0,1059 | 0,2408 |
| 443 | 716 | 0,375 | 0,00670 | 0,2198 |
| 427 | 700 | 0,172 | 0,00310 | 0,2157 |
| 410 | 683 | 0,0659 | 0,00137 | 0,2100 |
| 393 | 666 | 0,0379 | 0,000588 | 0,2058 |
| 374 | 647 | 0,0140 | 0,000230 | 0,2010 |
| 356 | 629 | 0,00676 | 0,0000809 | 0,1946 |
| 302 | 575 | 0,000353 | 0,00000326 | 0,1815 |
| 283 | 556 | 0,000119 | 0,000000942 | 0,1787 |

**Phần việc của bạn.**

1. **Cân bằng.** Hãy chứng tỏ rằng $K = 4(1 - \alpha)^2/\alpha^2$ cho $\ce{H2 + I2 <=> 2HI}$, và tính nó cho mỗi hàng.
2. **Con đường thứ hai.** Hãy nhân hằng số của chiều nghịch với $K$. Đó là hằng số của chiều thuận mà cân bằng chi tiết đòi hỏi.
3. **Tỉ số.** Hãy chia kết quả của bước 2 cho hằng số chiều thuận đo được. Vẽ chín tỉ số theo nhiệt độ. Nếu mọi thứ đều hoàn hảo thì bạn thấy gì?
4. **Có xu hướng không?** Hãy lấy trung bình của các tỉ số từ 781 đến 629 K, và của hai tỉ số ở 575 và 556 K. Hiệu số có lớn hơn độ phân tán không?
5. **Độ dốc.** Hãy vẽ $\ln k$ của chiều thuận theo $1/T$, và tìm hàng rào từ độ dốc.
6. **Một cái lò sai.** Ở 575 K, tỉ số quá nhỏ. Một trong hai bể phải lệch bao nhiêu kelvin để chỉ riêng điều đó giải thích được việc này? Một hằng số có độ dốc $E$ thay đổi một phần bằng $E/(RT^2)$ cho mỗi kelvin.

:::

::: figure fig:ste-data-lab {fig=p4-04-data-lab-1899 width=1}
Để so sánh, sau khi bạn đã tự làm. Bên trái là hằng số của chiều thuận, tìm theo hai cách. Bên phải là tỉ số của hai kết quả. Đường đứt nét ở mức 1 là cân bằng chi tiết.
:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

- **Cân bằng.** Trong 1 mol HI còn lại phần $1 - \alpha$, và mỗi đơn chất có $\alpha/2$. Vậy $K = (1-\alpha)^2/(\alpha/2)^2$. Chín giá trị là 39,8; 50,4; 52,9; 56,6; 59,6; 63,2; 68,5; 81,3 và 84,5.
- **Con đường thứ hai** cho 4,21; 0,338; 0,164; 0,0776; 0,0350; 0,0145; 0,00554; 0,000265 và 0,0000796.
- **Tỉ số** là 1,18; 0,90; 0,95; 1,18; 0,92; 1,04; 0,82; 0,75 và 0,67.
- **Xu hướng.** Bảy tỉ số đầu có trung bình 1,00 với độ lệch chuẩn 0,14. Hai tỉ số ở chỗ lạnh có trung bình 0,71. Như vậy là thấp hơn hai độ lệch chuẩn, hai lần liền. Khó mà vui lòng gọi đó là ngẫu nhiên.
- **Độ dốc.** Dọc theo đường này, hằng số thay đổi hơn bốn luỹ thừa của mười, và đường này thẳng. Bodenstein có một nhiệt độ thứ mười, 599 K, với 0,00146. Cả mười điểm cho $165{,}5 \pm 2{,}2$ kJ/mol. Với chín điểm của bạn thì được 165,7.
- **Cái lò.** Ở 575 K, độ dốc 165,5 kJ/mol có nghĩa là 6,0 phần trăm cho mỗi kelvin. Tỉ số 0,75 cần 29 phần trăm trên thang logarit, nên hai bể phải khác nhau gần 5 K.

Bodenstein nói gì? Ông đã thấy. Ông viết rằng sự phù hợp nằm trong phạm vi sai số cho đến khoảng 356 °C, và dưới đó thì các con số khác nhau đến 35 phần trăm. Ông cho rằng lỗi là ở sai số của nhiệt độ và ở nồng độ cao của iodine trong những bình này. Ông kết luận rằng mối liên hệ giữa cân bằng và hai hằng số đã được xác nhận tốt đến mức mà một thí nghiệm khó như thế cho phép [@bodenstein1899, trang 311 và 312].

::: pitfall pit:ste-printed-mean (Một trung bình in ra có thể giấu một chỗ nhầm)
Bài báo in tất cả 45 lần chạy của chiều thuận, với các lượng lúc đầu và lúc cuối. Chúng tôi đã đặt từng lần chạy vào định luật tốc độ. Ở 37 lần chạy, các lượng in ra và hằng số in ra khớp với nhau. Ở 8 lần thì không, lệch hơn 5 phần trăm. Bốn trong số này ở các nhiệt độ thấp, và khi sửa chúng thì trung bình ở 599 K là 0,00120 thay cho 0,00146. Độ dốc thay đổi chưa đến 1 kJ/mol. Chúng tôi không biết chỗ nhầm nằm ở các lượng, ở phép tính hay ở bản in. Khi một bài báo in các lần chạy của nó, bạn hỏi được. Khi nó chỉ in trung bình, bạn không hỏi được.
:::

**Số liệu loại bỏ điều gì.** Rằng chiều thuận và chiều nghịch là hai hằng số tự do. Trong khoảng nhiệt độ này, cả hai thay đổi hơn 30 000 lần, và suốt đường đi tỉ số của chúng theo $K$ trong phạm vi 33 phần trăm.

**Chúng không cho biết được điều gì.** Rằng độ trôi ở đầu lạnh là hoá học hay là cái lò. Và chúng im lặng về các giai đoạn. Nếu phản ứng đi qua các nguyên tử iodine thì vẫn ra cùng một tỉ số, vì mỗi giai đoạn trong danh sách ấy cũng cân bằng (@sec:what-a-law-cannot-say).
