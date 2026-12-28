---
title: Bài tập
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/exercises.md
source_hash: d400b6e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một ý trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và dữ liệu. Với ba sao, bạn tự tìm đường, và có một gợi ý trong phần lời giải. Hãy viết ra một ước đoán trước khi tính. Con số nào không có nguồn là do chúng tôi tự nghĩ ra. Lúc nào bạn cũng có thể dùng: $\tilde\nu = 130{,}28\sqrt\lambda$ tính bằng cm⁻¹, với $\lambda$ tính bằng (N/m)/u. Các khối lượng tính bằng u: H 1,00783; D 2,01410; C 12,000; ¹³C 13,0034; O 15,9949; S 31,9721. Vài chất khí ở đây là chất độc. Trong các bài này, chúng chỉ là những con số.

## Những bước đầu

::: exercise exr:nmd-count-eight {level=1 kind=computation}
Hãy đếm các điệu múa của $\ce{N2}$, $\ce{SO2}$, $\ce{HCN}$ (thẳng), $\ce{C2H2}$ (thẳng), $\ce{H2CO}$, $\ce{CH3OH}$, $\ce{C2H6}$ và $\ce{C60}$.

- *(a)* Viết ra tám con số.
- *(b)* Có những phân tử cùng số nguyên tử mà khác số điệu múa. Đó là những phân tử nào, và vì sao?
- *(c)* $\ce{C60}$ chỉ cho bốn vạch mạnh trong ánh sáng hồng ngoại. Vì sao điều này không mâu thuẫn?
:::

::: exercise exr:nmd-three-equal-atoms {level=1 kind=context}
Một phân tử thẳng có ba nguyên tử *bằng nhau*, và hai liên kết của nó là hai lò xo bằng nhau không có sự ghép.

- *(a)* Vẽ mọi điệu múa của nó bằng các mũi tên. Có bao nhiêu?
- *(b)* Lúc nghỉ nó không có lưỡng cực. Điệu múa nào có thể thay đổi điều này?
- *(c)* Tỉ số của hai vạch kéo dãn là bao nhiêu? Hãy dùng ví dụ về carbon dioxide.
:::

::: exercise exr:nmd-what-says-this-line {level=1 kind=data}
**Vạch này nói gì?** Phổ hồng ngoại của một căn phòng đầy người có một dải mạnh ở 2349 cm⁻¹, và có một dải khác ở 667 cm⁻¹. Với một cái máy tốt, dải thứ nhất có nhiều chiếc răng mảnh. Từ 1250 đến 1400 cm⁻¹ không có gì thuộc về chất khí ấy.

- *(a)* Nó đứng ở đâu, và đó là chất khí nào, điệu múa nào?
- *(b)* Đó là một trong những dải mạnh nhất mà người ta biết. Trong điệu múa này, cái gì đung đưa mạnh đến thế?
- *(c)* Những chiếc răng mảnh nói gì về trạng thái của chất?
- *(d)* Bên cạnh nó *thiếu* cái gì, và vì sao đó cũng là một dấu hiệu?
:::

::: exercise exr:nmd-c-h-and-c-d {level=1 kind=computation}
Methane có các vạch 2917, 1534, 3019 và 1306 cm⁻¹. Trong $\ce{CD4}$, chúng ở 2109, 1092, 2259 và 996 [@nistvibtables2026].

- *(a)* Vạch của một liên kết C-H phải tụt theo thừa số nào khi H thành D? Chỉ nghĩ đến hai nguyên tử của liên kết.
- *(b)* Tính bốn thừa số đo được.
- *(c)* Trong hai của bốn điệu múa, nguyên tử carbon không thể chuyển động, vì cả bốn nguyên tử H kéo nó đều nhau. Bạn dự đoán thừa số nào cho chúng, và đó là những vạch nào?
- *(d)* Ngay cả hai vạch này cũng không đạt tới thừa số dự đoán. Hãy nêu lí do.
:::

## Thêm một chút

::: exercise exr:nmd-wall {level=2 kind=derivation}
Một bức tường, một lò xo, một quả cầu, một lò xo thứ hai như thế, một quả cầu thứ hai như thế. Cả hai quả cầu có khối lượng $m$, cả hai lò xo có độ cứng $k$, và chúng chuyển động trên một đường thẳng.

- *(a)* Viết bảng lò xo. Vì sao hàng thứ nhất của nó *không* có tổng bằng 0?
- *(b)* Chứng tỏ rằng $\lambda = \frac{k}{m}\cdot\frac{3 \mp \sqrt5}{2}$.
- *(c)* Tính cả hai tần số theo đơn vị $\sqrt{k/m}$. Hai con số ấy có gì lạ?
- *(d)* Trong điệu múa nào thì hai quả cầu đi cùng chiều? Hãy quyết định mà không cần phép tính.
:::

::: exercise exr:nmd-ocs {level=2 kind=computation}
Carbonyl sulfide, $\ce{OCS}$, là một phân tử thẳng. Chất khí này cháy được và có thể giết người nếu hít phải [@pubchemocs2026]; chúng ta chỉ cần hai con số của nó. Hai vạch kéo dãn của nó ở 2062 và 859 cm⁻¹ [@shimanouchi1972]. Một mô hình có hai lò xo và không có sự ghép thì cho
$$ \lambda_1 + \lambda_2 = k_\ce{CO}\,g_1 + k_\ce{CS}\,g_2, \qquad \lambda_1\lambda_2 = k_\ce{CO}k_\ce{CS}\left(g_1g_2 - \frac1{m_\ce{C}^2}\right), $$
với $g_1 = 1/m_\ce{O} + 1/m_\ce{C}$ và $g_2 = 1/m_\ce{C} + 1/m_\ce{S}$.

- *(a)* Chứng tỏ rằng 1382 N/m cho C=O và 806 N/m cho C=S cho ra cả hai vạch.
- *(b)* Chứng tỏ rằng 634 và 1759 N/m cũng cho ra chúng. Vì sao chúng tôi bỏ cặp này?
- *(c)* Với các lò xo ở (a), mỗi liên kết ở một mình sẽ đứng ở đâu?
- *(d)* So (c) với các vạch. Một bảng gọi 2062 là "kéo dãn C-O" và 859 là "kéo dãn C-S". Những cái tên này tốt đến đâu?
:::

::: exercise exr:nmd-other-solution {level=2 kind=data}
Các phương trình cho nước có một nghiệm thứ hai: $p$ = 144,8 N/m, $q$ = 367,7 N/m, và $k - k_{12}$ = 776,4 N/m như trước.

- *(a)* Tính $k$ và $k_{12}$. Với hai liên kết, $k_{12}$ như thế nghĩa là gì?
- *(b)* Báo trước các vạch của $\ce{D2O}$ bằng các lò xo này. Các vạch đo được (2671, 1178, 2788) có bác bỏ chúng không?
- *(c)* Với HDO, các lò xo này cho 1309, 3206 và 3326 cm⁻¹. So với các vạch đo được ở @sec:nmd-hod, rồi phân xử.
- *(d)* Vì sao ở đây HDO là quan toà giỏi hơn $\ce{D2O}$?
:::

::: exercise exr:nmd-pure-levels {level=2 kind=computation}
Cặp vạch của carbon dioxide đứng ở 1285,40 và 1388,15 cm⁻¹. Có người đã tìm ra sự ghép: $w$ = 51,2 cm⁻¹.

- *(a)* Không có sự ghép thì hai trạng thái cách nhau bao xa?
- *(b)* Chúng đứng ở đâu?
- *(c)* Vạch trên có phần $\tfrac12(1 + \Delta/d)$ của trạng thái trên. Tính cả hai phần.
- *(d)* Một đồng nghiệp hỏi vạch nào trong hai vạch là dao động kéo dãn "thật". Bạn trả lời sao?
:::

::: exercise exr:nmd-three-waters {level=2 kind=context}
**Vạch này nói gì?** Có người trộn hơi nước thường với hơi của nước nặng. Sau một thời gian, một cái máy tìm thấy các vạch 3707 và 2727 cm⁻¹, mà trước đó không chất khí nào trong hai chất có chúng.

- *(a)* Các vạch này đứng ở đâu, và chất nào có chúng?
- *(b)* Giữa các phân tử hẳn đã xảy ra chuyện gì?
- *(c)* Hỗn hợp có số nguyên tử H và D bằng nhau, và các nguyên tử được chia một cách ngẫu nhiên. Bao nhiêu phần của các phân tử là $\ce{H2O}$, $\ce{D2O}$ và HDO?
- *(d)* Để tìm một *ít* D trong nước thường, bạn sẽ dùng vạch nào, 2671 hay 2727 cm⁻¹?
:::

::: exercise exr:nmd-zero-point {level=2 kind=estimation}
Mỗi điệu múa có ít nhất nửa bậc năng lượng.

- *(a)* Ước lượng nhẩm năng lượng của ba điệu múa của nước ở trạng thái thấp nhất, tính bằng cm⁻¹.
- *(b)* Đổi nó sang kJ/mol. Một mol của 1 cm⁻¹ là 0,01196 kJ.
- *(c)* Làm như thế cho nước nặng.
- *(d)* Một liên kết O-H có năng lượng khoảng 460 kJ/mol. Đặt cạnh số ấy, con số của bạn ở (b) lớn hay nhỏ? Loại nước nào khó tách ra thành các nguyên tử hơn, và khó hơn khoảng bao nhiêu cho một mol?
:::

::: exercise exr:nmd-arrows-and-lines {level=2 kind=context views=true}
Một phân tử tự nghĩ ra X-Y-X có dạng gấp khúc, và hai nguyên tử X của nó bằng nhau. Các vạch của nó ở 700, 1500 và 1600 cm⁻¹. Vạch ở 1500 yếu, các vạch kia mạnh.

- *(a)* Vẽ ba điệu múa với các mũi tên trên các nguyên tử.
- *(b)* Vẽ cái thang: trạng thái thấp nhất và một bậc của mỗi điệu múa, với các khoảng cách đúng.
- *(c)* Vẽ phổ bằng ba que có độ mạnh đúng. Dưới mỗi que, viết điệu múa ở (a) mà bạn nghĩ là của nó, và nêu một lí do.
- *(d)* Một phép đo duy nhất nào sẽ thử được lựa chọn của bạn cho 1500 và 1600?
:::

::: exercise exr:nmd-bend-at-room {level=2 kind=computation}
Dao động uốn của carbon dioxide có 667,4 cm⁻¹, và có hai điệu múa như thế. Nhiệt ở 298 K là $kT/hc$ = 207,1 cm⁻¹.

- *(a)* Tính trung bình, một trong hai dao động uốn có bao nhiêu bậc? Công thức là $n = 1/(\mathrm{e}^{x} - 1)$ với $x$ = 667,4/207,1.
- *(b)* Đó là bao nhiêu năng lượng cho một mol và cho cả hai dao động uốn, tính từ trạng thái thấp nhất?
- *(c)* Chất khí có $\tfrac32RT$ = 3,7 kJ/mol nhờ bay. Hãy so sánh.
- *(d)* Với điệu múa ở 2349 cm⁻¹ thì điều gì thay đổi? Trả lời mà không cần phép tính.
:::

::: exercise exr:nmd-heavy-carbon {level=2 kind=data}
**Dự báo, rồi lật sang trang.** Trong không khí, cứ khoảng 90 phân tử carbon dioxide thì một phân tử có nguyên tử carbon với khối lượng 13. Các lò xo là các lò xo của @ex:nmd-carbon-dioxide.

- *(a)* Báo trước vạch của dao động kéo dãn ngược nhau.
- *(b)* Dao động uốn cũng có $\lambda$ tỉ lệ với $1/m_\ce{O} + 2/m_\ce{C}$. Hãy báo trước nó.
- *(c)* Bây giờ hãy giở phần lời giải và so sánh. Bạn lệch bao nhiêu cm⁻¹?
- *(d)* Dự báo này tốt hơn dự báo cho nước nặng mười lần. Vì sao?
:::

## Một buổi tối với một bài toán

::: exercise exr:nmd-two-sums {level=3 kind=derivation}
Hãy suy ra ba phương trình @eq:nmd-water cho nước.

- *(a)* Cho cả hai nguyên tử H chuyển động thẳng dọc theo liên kết của chúng, nguyên tử này đi $+s$ và nguyên tử kia đi $-s$. Oxygen phải đi về phía nào để phân tử ở yên tại chỗ? Vì sao góc giữ nguyên độ lớn?
- *(b)* Tìm $\lambda_3$ từ lực lên một nguyên tử H và chuyển động của oxygen dọc theo liên kết này.
- *(c)* Hai điệu múa kia là những kiểu trộn của "cả hai liên kết dài hơn" và "góc rộng hơn". Hãy viết ma trận lò xo $2\times2$ và ma trận $2\times2$ làm việc của các khối lượng nghịch đảo. Ma trận thứ hai có $a$ và $b$ trên đường chéo theo các đơn vị thích hợp, và định thức của nó là $c$ theo các đơn vị ấy.
- *(d)* Đọc ra tổng và tích.
:::

::: exercise exr:nmd-sum-of-squares {level=3 kind=derivation}
Tổng của mọi $\lambda$ của một ma trận là tổng của đường chéo.

- *(a)* Lấy hai điệu múa đã chia cho khối lượng, với $\lambda_1$ và $\lambda_2$ trên đường chéo, và cho chúng một sự ghép $w$ ở hai chỗ còn lại. Tổng của các $\lambda$ ra sao, và tổng của các $\tilde\nu^2$ ra sao?
- *(b)* Với nước, số $k_{12}$ giữa hai *liên kết* thì lại làm thay đổi tổng. Dùng @eq:nmd-water để chứng tỏ rằng phần của nó là $2k_{12}\cos\theta/m_\ce{O}$. Phần này từ đâu ra?
- *(c)* Chứng tỏ rằng mỗi nguyên tử H thêm phần riêng của mình vào tổng, và vì thế tổng các bình phương của HDO là trung bình của hai tổng của $\ce{H2O}$ và $\ce{D2O}$.
- *(d)* Thử (c) với chín vạch đo được. Không cần lò xo nào!
:::

::: exercise exr:nmd-three-equal-bonds {level=3 kind=derivation views=true}
Ba liên kết bằng nhau gặp nhau ở một nguyên tử, và mỗi cặp liên kết có cùng một sự ghép. Vậy ma trận có $A$ ở ba chỗ trên đường chéo và $B$ ở mọi chỗ khác.

- *(a)* Chứng tỏ rằng $(1, 1, 1)$ là một điệu múa, với $\lambda = A + 2B$.
- *(b)* Tìm thêm hai điệu múa. Chứng tỏ rằng cả hai có $\lambda = A - B$.
- *(c)* Vẽ ba chuyển động cạnh nhau, và dưới chúng là các mức, một lần với $B = 0$ và một lần với $B$ âm.
- *(d)* Các dao động kéo dãn N-H của ammonia ở 3337 (một điệu múa) và ở 3444 cm⁻¹ (hai điệu múa). Đó là điểm giữa của những cặp hẹp. Tính $A$ và $B$. Một liên kết N-H sẽ đứng ở đâu nếu các liên kết kia để nó yên?
:::

::: exercise exr:nmd-wider-pair {level=3 kind=estimation}
Cặp mức của cái ô ở ammonia rộng 0,79 cm⁻¹ ở trạng thái thấp nhất và 35,8 cm⁻¹ khi lên một bậc.

- *(a)* Một phân tử bắt đầu với nitơ ở phía "lên" là tổng của cả hai nửa của cặp. Sau thời gian $1/(2c\,\Delta\tilde\nu)$, nitơ ở phía "xuống". Tính thời gian này cho cả hai trạng thái.
- *(b)* Một lượt đung đưa của cái ô mất khoảng 35 fs. Trong mỗi trạng thái, nó đung đưa bao nhiêu lượt trước khi đi xuyên qua?
- *(c)* Vì sao thêm một bậc lại làm việc ấy dễ hơn nhiều đến thế? Hãy dùng hình ngọn đồi.
- *(d)* Trong $\ce{ND3}$, cặp mức của trạng thái thấp nhất hẹp hơn nhiều. Hãy giải thích bằng một từ của Q1.
:::
