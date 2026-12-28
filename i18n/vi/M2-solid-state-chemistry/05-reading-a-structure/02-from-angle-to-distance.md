---
title: Từ góc đến khoảng cách
source: content/M2-solid-state-chemistry/05-reading-a-structure/02-from-angle-to-distance.md
source_hash: 22776faf
translator: agent:vi-2026-12
reviewed_by: ""
---

## Quy tắc Bragg một lần nữa {#sec:pdr-bragg-once-more}

Một vạch đứng ở 31,7°. Khoảng cách nào tạo ra nó? Bạn đã biết quy tắc từ @law:brg-bragg. Tia dưới có đường đi dài hơn, và đoạn dài thêm là $2d\sin\theta$. Hai tia cùng nhịp khi đoạn này là một số nguyên sóng.

::: figure fig:pdr-path-between-planes {fig=m2-05-path-between-planes width=1}
Hai mặt phẳng cách nhau khoảng $d$. Các đoạn màu xanh lục là phần đường dài thêm của tia dưới.
:::

Đảo quy tắc lại, và ta được khoảng cách:
$$ d = \frac{\lambda}{2\sin\theta}. $$ {#eq:pdr-distance}

Trong dòng này có hai cái bẫy. Thứ nhất, trục ghi $2\theta$, vậy hãy chia đôi góc trước khi lấy sin. Thứ hai, trong đó không còn $n$ nữa. Nó đi đâu rồi?

## Số $n$ đi đâu {#sec:pdr-where-n-went}

Hãy lấy các mặt phẳng (100) của một khối lập phương có cạnh $a$. Quy tắc Bragg cho phép phản xạ thứ nhất với $n = 1$ và phản xạ thứ hai với $n = 2$. Ở phản xạ thứ hai, phần đường dài thêm giữa hai mặt phẳng kề nhau dài hai sóng.

Bây giờ hãy nghĩ thêm một mặt phẳng nằm chính giữa chúng, dù trên đó có nguyên tử hay không. Với chồng này, khoảng cách là $a/2$ và phần đường dài thêm là một sóng. Góc vẫn là góc ấy. Vậy phản xạ thứ hai của (100) và phản xạ thứ nhất của (200) là cùng một vạch.

::: figure fig:pdr-half-planes {fig=m2-05-half-planes width=1}
Một vạch, hai cách nói. Ở (a), các mặt phẳng cách nhau một cạnh và phần đường dài thêm là hai sóng. Ở (b), chúng cách nhau nửa cạnh và phần đường dài thêm là một sóng.
:::

Chúng tôi luôn dùng cách nói thứ hai. Số $n$ đi vào trong các chỉ số, và mỗi vạch có một cái tên: 200, chứ không phải "100, bậc hai". Vạch thì viết không có ngoặc, còn chồng mặt phẳng thì viết có ngoặc. Với thói quen này, quy tắc có cùng một dạng cho mọi vạch:
$$ \lambda = 2d_{hkl}\sin\theta. $$ {#eq:pdr-bragg-indices}

Với khối lập phương, Chương 1 tìm ra các khoảng cách:
$$ d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}. $$ {#eq:pdr-cube-distance}

## Một danh sách thành cái thước {#sec:pdr-list-becomes-ruler}

::: figure fig:pdr-angle-against-distance {fig=m2-05-angle-against-distance width=1}
Khoảng cách theo góc, với tia 154,06 pm. Các chấm là năm vạch của muối. Đường cong dốc ở bên trái và thoải ở bên phải.
:::

Hãy đọc ba điều từ đường cong này. Khoảng cách lớn đứng ở góc nhỏ. Ở góc lớn, khoảng cách thay đổi một chút thì vạch đã dời đi nhiều, và điều đó sẽ giúp ta ở @sec:pdr-last-line. Và có một chỗ tận cùng. Sin không bao giờ lớn hơn 1, vậy không khoảng cách nào nhỏ hơn $\lambda/2$, ở đây là 77 pm, cho được một vạch.

::: example ex:pdr-salt-lines (Các góc của muối, trước khi có ai đo)
Ô mạng của muối có cạnh $a = \qty{564.02}{pm}$ ở 26 °C [@swanson1953]. Với tia 154,06 pm, vạch 200 phải đứng ở đâu?
$$ d_{200} = \frac{\qty{564.02}{}}{\sqrt{4}} = \qty{282.0}{pm}, \qquad \sin\theta = \frac{\qty{154.06}{}}{2 \times \qty{282.0}{}} = \qty{0.2732}{}, \qquad \theta = \qty{15.85}{}^\circ. $$
Vậy $2\theta = 31{,}70^\circ$. Các vạch khác cũng tính như thế.

| Vạch | $h^2+k^2+l^2$ | $d$, pm | $2\theta$, tính được | $d$ đo được, pm |
| --- | --: | --: | --: | --: |
| 111 | 3 | 325,6 | 27,37° | 325,8 |
| 200 | 4 | 282,0 | 31,70° | 282,1 |
| 220 | 8 | 199,4 | 45,45° | 199,4 |
| 311 | 11 | 170,1 | 53,87° | 170,1 |
| 222 | 12 | 162,8 | 56,47° | 162,8 |
| 400 | 16 | 141,0 | 66,23° | 141,0 |

Cột đo được là số đọc năm 1953 [@swanson1953]. Một cạnh giải thích được sáu vạch, sai không quá một phần nghìn.
:::

Cái bảng cũng có một phía im lặng. Các mặt phẳng (100), (110) và (210) có trong khối lập phương này, như trong mọi khối lập phương. Các vạch của chúng phải đứng ở 15,7°, 22,3° và 35,6°. Không ai có chúng trong danh sách. Bạn hãy nhớ điều này. Một vạch thiếu cũng là một quan sát.

::: check chk:from-angle-to-distance
Một thứ bột có vạch ở 40°, với tia 154,06 pm. Hãy đọc khoảng cách của nó từ @fig:pdr-check-distance. Rồi tính nó. Sin của 20° là 0,342.
:::

::: figure fig:pdr-check-distance {fig=m2-05-check-distance width=1}
Dùng cho @chk:from-angle-to-distance. Mỗi ô của lưới là 10 pm và 2°.
:::
