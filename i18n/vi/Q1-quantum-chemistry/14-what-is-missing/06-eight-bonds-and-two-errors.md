---
title: Tám liên kết và hai sai số
source: content/Q1-quantum-chemistry/14-what-is-missing/06-eight-bonds-and-two-errors.md
source_hash: 2d21476b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần giấy kẻ ô, thước kẻ và máy tính bỏ túi. Một chương trình đã tính các độ mạnh và các độ dài bằng một định thức, còn những con số kia là số đo được. Chưa có người nào làm bài này cho chúng tôi.

## Câu hỏi {#sec:mis-data-question}

Một định thức làm cho các liên kết quá yếu và quá ngắn. Trong hai sai số ấy có quy tắc nào không, để bạn sửa trước được chúng?

::: lab lab:mis-on-trial (Tám liên kết và hai sai số) {kind=data data=bonds-hf}

**Các con số.** Một định thức với bộ cc-pVTZ, bên cạnh độ sâu đo được của thung lũng và độ dài đo được [@cox1989; @huberherzberg2026]. Cặp mới là những cặp mà phân tử có nhiều hơn hai nguyên tử của nó. Trong $\ce{O2}$, hai electron vẫn độc thân.

| Phân tử | Cặp mới | Độ mạnh, tính | Độ mạnh, đo | Độ dài, tính | Độ dài, đo |
| --- | --- | --- | --- | --- | --- |
| $\ce{H2}$ | 1 | 3,63 eV | 4,75 eV | 73,4 pm | 74,1 pm |
| $\ce{HF}$ | 1 | 4,15 eV | 6,13 eV | 89,8 pm | 91,7 pm |
| $\ce{HCl}$ | 1 | 3,31 eV | 4,62 eV | 126,7 pm | 127,5 pm |
| $\ce{Cl2}$ | 1 | 0,76 eV | 2,51 eV | 198,4 pm | 198,8 pm |
| $\ce{O2}$ | 1 | 1,41 eV | 5,21 eV | 115,9 pm | 120,8 pm |
| $\ce{F2}$ | 1 | −1,61 eV | 1,66 eV | 132,9 pm | 141,2 pm |
| $\ce{CO}$ | 2 | 7,54 eV | 11,24 eV | 110,4 pm | 112,8 pm |
| $\ce{N2}$ | 3 | 4,96 eV | 9,90 eV | 106,7 pm | 109,8 pm |

**Việc của bạn.**

1. **Đoán trước đã.** Sai số nào dễ sửa hơn bằng một quy tắc đơn giản: sai số của độ mạnh hay của độ dài? Hãy viết ra cùng với một lí do.
2. **Các sai số.** Với mỗi phân tử, lấy độ mạnh đo được trừ độ mạnh tính được. Rồi làm như thế với các độ dài.
3. **Đồ thị.** Vẽ số cặp mới theo chiều ngang và độ mạnh còn thiếu theo chiều đứng. Đặt thước qua điểm 0 và qua giữa các điểm của bạn, rồi kẻ một vạch.
4. **Độ dốc.** Một cặp mới ứng với bao nhiêu electronvolt?
5. **Những phân tử kém nhất.** Hai điểm nào nằm cao nhất phía trên vạch của bạn? Chúng có gì chung?
6. **Các độ dài.** Tính sai số của mỗi độ dài theo phần trăm của độ dài ấy. Thường thì nó lớn bao nhiêu? Những phân tử nào lạc ra ngoài?
7. **Phép sửa.** Dùng độ dốc của bạn để sửa độ mạnh của $\ce{N2}$ và $\ce{F2}$. Bây giờ $\ce{F2}$ đã giữ được nhau chưa? Hai phân tử còn lệch bao nhiêu?
8. **Lời kết luận của bạn.** Viết ba câu: một quy tắc cho độ mạnh, một quy tắc cho độ dài, và các quy tắc của bạn dùng được vào việc gì.

:::

## So sánh {#sec:mis-data-compare}

Hãy làm phần của bạn trước. @fig:mis-data-lab-errors có các độ mạnh còn thiếu.

::: figure fig:mis-data-lab-errors {fig=q1-14-data-lab-errors width=1}
Phần còn thiếu ở tám liên kết, với một định thức và với chùm tương tác, đều dùng bộ cc-pVTZ. Dưới mỗi tên là số cặp mới.
:::

*Các sai số.* Hãy dùng những con số này để kiểm tra. Sai số của độ mạnh là "đo được trừ tính được", của độ dài là "tính được trừ đo được".

| Phân tử | Độ mạnh còn thiếu | Cho mỗi cặp mới | Sai số của độ dài | Theo phần trăm |
| --- | --- | --- | --- | --- |
| $\ce{H2}$ | 1,12 eV | 1,1 eV | −0,7 pm | −0,9 % |
| $\ce{HF}$ | 1,98 eV | 2,0 eV | −1,9 pm | −2,1 % |
| $\ce{HCl}$ | 1,31 eV | 1,3 eV | −0,8 pm | −0,6 % |
| $\ce{Cl2}$ | 1,75 eV | 1,8 eV | −0,4 pm | −0,2 % |
| $\ce{O2}$ | 3,80 eV | 3,8 eV | −4,9 pm | −4,1 % |
| $\ce{F2}$ | 3,27 eV | 3,3 eV | −8,3 pm | −5,9 % |
| $\ce{CO}$ | 3,70 eV | 1,9 eV | −2,4 pm | −2,1 % |
| $\ce{N2}$ | 4,94 eV | 1,6 eV | −3,1 pm | −2,8 % |

*Độ dốc.* Đường thẳng qua điểm 0 và qua giữa các điểm tăng chừng 1,9 eV cho mỗi cặp mới. Nếu của bạn nằm giữa 1,6 và 2,2 thì đó là một đường tốt. Các điểm để cho bạn chừng ấy tự do.

*Những phân tử kém nhất.* $\ce{O2}$ và $\ce{F2}$ nằm cao hẳn phía trên. Cả hai có một liên kết ngắn giữa hai nguyên tử nhỏ đầy những cặp electron riêng. $\ce{Cl2}$ có số cặp riêng bằng $\ce{F2}$, mà lại nằm trên đường thẳng. Các nguyên tử của nó lớn hơn, nên chỗ rộng hơn.

*Các độ dài.* Cả tám đều quá ngắn. Sáu trong số đó lệch chưa đến 3 phần trăm, và lại là $\ce{O2}$ và $\ce{F2}$ lạc ra ngoài, với 4 và 6 phần trăm. $\ce{Cl2}$ trông gần như hoàn hảo. Đừng khen phương pháp vì điều đó: với cùng bộ hàm ấy, phương pháp tốt hơn làm liên kết này *dài* hơn thật 3 pm. Bộ hàm này kém đối với chlorine, và hai lỗi che cho nhau.

*Phép sửa.* Với 1,9 eV cho mỗi cặp mới, $\ce{N2}$ được $4{,}96 + 5{,}7 = 10{,}7$ eV. Trước đó nó yếu hơn thật 4,9 eV, bây giờ nó mạnh hơn thật 0,8 eV. $\ce{F2}$ được $-1{,}61 + 1{,}9 = 0{,}3$ eV. Bây giờ nó đã giữ được nhau, và vẫn yếu hơn thật 1,4 eV.

**Lí do.** Một cặp mới mang theo phần còn thiếu của riêng nó, và một định thức không có phần ấy. Vậy với độ mạnh, số cặp mới là điều đầu tiên đáng kể. Các cặp chen nhau đến mức nào là điều thứ hai, và một quy tắc chỉ có một con số không thể biết điều đó. Với một độ dài thì không có gì mới được tạo ra, và phần lớn của điều còn thiếu rơi đi (@sec:mis-how-long).

**Các số liệu không nói được gì.** Đây là tám phân tử nhỏ, và chỉ hai trong số đó có nhiều hơn một cặp mới. $\ce{CO}$ và $\ce{N2}$ giữ cho đường thẳng đứng vững. Ở đây không có gì cho biết quy tắc sẽ ra sao với liên kết của một kim loại, hay với một liên kết đã đứt một nửa.

**Bạn sẽ đo gì tiếp theo?** Hãy tìm một cặp mới giữa hai nguyên tử nhỏ đầy những cặp riêng. Kéo hydrogen peroxide ra thành hai nửa $\ce{OH}$ thì một cặp bị tách. Hydrazine với hai nửa $\ce{NH2}$ của nó cũng vậy, mỗi bên chỉ có một cặp riêng. Nếu lí do là sự chen chúc, các điểm của chúng phải nằm giữa đường thẳng và $\ce{F2}$.
