---
title: Gán chỉ số cho khối lập phương
source: content/M2-solid-state-chemistry/05-reading-a-structure/03-index-a-cube.md
source_hash: 04fea335
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đi theo chiều ngược lại. Bạn có một danh sách vạch, và không ai cho bạn biết cạnh hay các số $hkl$. Bạn có tìm được cả hai không? Với khối lập phương thì được, bằng một cây bút chì.

## Những bình phương cộng lại {#sec:pdr-squares-that-add}

Đặt @eq:pdr-cube-distance vào @eq:pdr-bragg-indices rồi bình phương:
$$ \sin^2\theta = \frac{\lambda^2}{4a^2}\,(h^2 + k^2 + l^2). $$ {#eq:pdr-sine-square}

Thừa số đầu như nhau cho mọi vạch của một giản đồ. Vậy các số $\sin^2\theta$ của các vạch tỉ lệ với nhau như những số nguyên. Và không phải số nguyên nào cũng được: mỗi số là tổng của ba số chính phương. Ta viết $N$ cho tổng $h^2+k^2+l^2$.

::: figure fig:pdr-squares-that-add {fig=m2-05-squares-that-add width=1}
Mọi tổng cho đến 16. Các chấm cho biết mạng lập phương nào có vạch ấy: P đơn giản, I tâm khối, F tâm mặt. Với 7 và 15 thì không có ba số chính phương nào.
:::

Hãy thử làm ra 7 từ ba trong các số chính phương 0, 1, 4 và 9. Không được, và với 15 cũng không được. Hai chỗ trống này là chuyện số học, và không tinh thể nào lấp được chúng.

Trong bảng còn nhiều chỗ trống hơn thế. Mạng có thêm một điểm ở giữa khối lập phương chỉ có vạch khi $h+k+l$ chẵn. Mạng có thêm điểm ở giữa các mặt chỉ có vạch khi $h$, $k$ và $l$ đều chẵn hoặc đều lẻ. Mục 5.4 nói vì sao. Ở đây ta cứ dùng.

- *Đơn giản* (P): 1, 2, 3, 4, 5, 6, 8, 9, ...
- *Tâm khối* (I): 2, 4, 6, 8, 10, 12, 14, 16, ...
- *Tâm mặt* (F): 3, 4, 8, 11, 12, 16, ...

::: figure fig:pdr-ladder-of-three-lattices {fig=m2-05-ladder-of-three-lattices width=1 interactive=ladder-of-three-lattices}
Ba mạng có cùng một cạnh, 400 pm. Hãy thay đổi cạnh: mọi vạch cùng dời đi, còn dãy số thì không đổi.
:::

Các dãy có dáng vẻ riêng mà bạn quen rất nhanh. F có cặp: hai vạch sát nhau, rồi một vạch, rồi lại hai. I có những bước đều nhau. P có những bước đều nhau và thiếu một bước.

::: example ex:pdr-copper (Ba vạch của đồng)
Một kim loại màu đỏ có những vạch đầu ở 43,3°, 50,4° và 74,1°, với tia 154,06 pm. Hãy tìm mạng và cạnh của nó.

| $2\theta$ | $\sin\theta$ | $\sin^2\theta$ | chia cho số đầu | nhân 3 |
| --: | --: | --: | --: | --: |
| 43,3° | 0,3689 | 0,1361 | 1,00 | 3,0 |
| 50,4° | 0,4258 | 0,1813 | 1,33 | 4,0 |
| 74,1° | 0,6025 | 0,3630 | 2,67 | 8,0 |

Cột thứ tư không phải là số nguyên. Nhân 3 thì thành số nguyên: 3, 4, 8. Đó là dãy của khối lập phương tâm mặt, và các vạch là 111, 200 và 220. Cạnh lấy từ vạch cuối, ở đó $d = 154{,}06/(2 \times 0{,}6025) = \qty{127.8}{pm}$:
$$ a = d\sqrt{N} = \qty{127.8}{} \times \sqrt{8} = \qty{361.6}{pm}. $$
Bảng năm 1953 ghi 361,50 pm ở 26 °C [@swanson1953a].
:::

::: figure fig:pdr-index-copper {fig=m2-05-index-copper width=1}
Các vạch đo được của đồng cho đến 100°, kèm chỉ số và tổng của chúng.
:::

Vậy có ba bước. Bình phương các sin. Chia cho số đầu. Tìm một số nhỏ làm cho tất cả thành số nguyên. Rồi gọi tên dãy.

## Một cái bẫy trong dãy số {#sec:pdr-trap-in-the-row}

Dãy 2, 4, 6, 8, 10, 12 chia cho số đầu của nó thì thành 1, 2, 3, 4, 5, 6. Mạng đơn giản cũng bắt đầu như thế. Với sáu vạch hoặc ít hơn, bạn không phân biệt được tâm khối với đơn giản. Vạch thứ bảy quyết định: 14 chia 2 là 7, mà mạng đơn giản không có 7.

Vậy hãy đếm trước khi nói. "Sáu vạch với những bước đều nhau" hợp với hai mạng. Một khối lập phương có *bảy* bước đều nhau thì không phải là mạng đơn giản.

Dãy kia cần cẩn thận là dãy có một chỗ trống mà bạn không để ý. Giả sử vạch đầu yếu đến mức bạn bỏ sót nó. Khi ấy bạn chia cho một số sai, và cả dãy sai theo. Chuyện này không hiếm: ở muối, vạch đầu chỉ có 13 % cường độ của vạch mạnh nhất [@swanson1953]. Khi không có số nhỏ nào dùng được, hãy hỏi xem có thiếu một vạch ở đầu không, hoặc chất rắn ấy có phải là lập phương không.

## Vạch cuối là vạch tốt nhất {#sec:pdr-last-line}

Mỗi vạch cho một giá trị riêng của cạnh. Với đồng thì có tám giá trị. Chúng có khớp nhau không?

::: figure fig:pdr-edge-from-each-line {fig=m2-05-edge-from-each-line width=1}
Cạnh của đồng tính từ mỗi vạch đo được. Các đường đứt nét cho thấy những giá trị sẽ ra khi mọi góc đều sai 0,02°. Sai số lớn ở bên trái và nhỏ ở bên phải.
:::

Chúng khớp nhau đến 0,2 pm, và hai vạch đầu nằm cao nhất. Lí do nằm trong đường cong ở @fig:pdr-angle-against-distance. Ở góc nhỏ, đường cong dốc, nên góc sai một chút thì khoảng cách sai nhiều. Ở góc lớn thì nó thoải.

::: derivation der:pdr-last-line (Vì sao góc lớn thì tốt hơn) {lean="none: độ dốc của một hàm số, một bước của toán phổ thông"}
Từ $d = \lambda/(2\sin\theta)$, độ dốc là
$$ \frac{\mathrm{d}d}{\mathrm{d}\theta} = -\frac{\lambda\cos\theta}{2\sin^2\theta} = -d\,\frac{\cos\theta}{\sin\theta}. $$
Cạnh là $d$ nhân với một số cố định, vậy với một sai số nhỏ $\Delta\theta$ tính bằng radian,
$$ \frac{\Delta a}{a} = -\frac{\Delta\theta}{\tan\theta}. $$ {#eq:pdr-error-edge}
Ở $\theta = 90^\circ$ thì tang lớn vô hạn, và sai số của cạnh tiến về không.
:::

Hãy lấy sai số 0,02° ở $2\theta$. Với đồng, vạch ở 43,3° khi ấy cho một cạnh sai 0,16 pm. Vạch ở 144,7° cho một cạnh sai 0,02 pm. Những người làm ra các bảng biết điều này: họ lấy trung bình của năm vạch cuối [@swanson1953a].

Hãy nhớ nó như một quy tắc. *Gán chỉ số bằng những vạch đầu, và đo bằng những vạch cuối.*

## Cạnh dùng để làm gì {#sec:pdr-what-edge-is-good-for}

Một cạnh và một mạng chưa phải là một cấu trúc. Chúng cho biết cái hộp to bao nhiêu và lặp lại ra sao. Chúng không cho biết trong hộp có gì. Nhưng nếu biết thêm khối lượng riêng của chất rắn thì cạnh cho biết trong hộp có bao nhiêu nguyên tử, và Chương 1 làm việc đó. Với đồng là bốn, mỗi điểm mạng một nguyên tử, và thế là không còn gì phải tìm.

Với muối thì trong hộp có tám ion và hai loại chỗ. Ion nào nằm ở đâu? Muốn biết, ta phải nhìn vào điều mà đến giờ ta bỏ qua: có vạch mạnh, và có vạch yếu.

::: check chk:index-a-cube
Một kim loại lập phương có các vạch như ở @fig:pdr-check-index, với tia 154,06 pm. Đó là mạng nào? Cạnh bằng bao nhiêu? Các giá trị sin là 0,3264; 0,3770; 0,5329 và 0,6259.
:::

::: figure fig:pdr-check-index {fig=m2-05-check-index width=1}
Dùng cho @chk:index-a-cube. Bốn vạch đầu của một kim loại lập phương.
:::
