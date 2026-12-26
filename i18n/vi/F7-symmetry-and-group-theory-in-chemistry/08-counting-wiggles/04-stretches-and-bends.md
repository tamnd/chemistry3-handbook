---
title: Kéo dãn và uốn
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/04-stretches-and-bends.md
source_hash: d9bd356d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã nói được rằng methane có chín dao động ở bốn chỗ. Trong một cuốn sách bảng số, bạn tìm thấy 1306; 1534; 2917 và 3019 cm⁻¹. Chỗ nào là các liên kết dãn ra, chỗ nào là các góc uốn lại? Phép đếm cũng trả lời được câu này, nếu bạn hỏi nó về các liên kết thay cho các nguyên tử.

## Một mũi tên trên mỗi liên kết {#sec:wig-bonds}

Cho đến giờ, bạn đặt ba mũi tên lên mỗi nguyên tử. Bây giờ hãy đặt *một* mũi tên lên mỗi liên kết, dọc theo liên kết ấy. Nó có nghĩa là "liên kết này dài ra". Làm một phép, rồi hỏi câu cũ: mũi tên nào lại nằm đúng chỗ của mình? Lần này không phải nghĩ đến góc quay nào cả. Mũi tên nào ở lại trên liên kết của mình thì cho 1, vì "dài ra" vẫn là "dài ra" với mọi phép. Mũi tên nào sang liên kết khác thì cho 0.

::: figure fig:wig-bond-arrows {fig=f7-08-arrows-on-the-bonds width=1}
Một mũi tên trên mỗi liên kết của nước, ammonia và methane. Câu hỏi chỉ là mũi tên nào ở lại.
:::

::: proposition prop:wig-stretches (Dao động kéo dãn) {lean="none: đếm các liên kết mà một phép để nguyên tại chỗ"}
Với các dao động kéo dãn của một phân tử, đặc biểu của một phép là số liên kết ở lại chỗ của mình. Lấy các dao động (vib) bỏ đi các dao động kéo dãn (stretch) thì còn các dao động uốn (bend):
$$ \Gamma_\mathrm{bend} = \Gamma_\mathrm{vib} - \Gamma_\mathrm{stretch} . $$
Điều này đúng khi các liên kết không làm thành vòng.
:::

Chữ "uốn" ở đây hơi rộng nghĩa. Trong ethene hay trong hydrogen peroxide, một trong các chuyển động ấy là *xoắn*: nửa này của phân tử quay ngược với nửa kia quanh một liên kết.

::: example ex:wig-methane (Methane: bốn dao động kéo dãn và năm dao động uốn)
*Mọi chuyển động.* Số nguyên tử ở lại với $E$, $C_3$, $C_2$, $S_4$, $\sigma_\mathrm{d}$ là 5; 2; 1; 1; 3. Vậy $\chi_{3N} = 15,\ 0,\ -1,\ -1,\ 3$, và $\Gamma_{3N} = \mathrm{A_1} + \mathrm{E} + \mathrm{T_1} + 3\mathrm{T_2}$. Phần dời chỗ là $\mathrm{T_2}$ và phần quay là $\mathrm{T_1}$. Còn lại
$$ \Gamma_\mathrm{vib} = \mathrm{A_1} + \mathrm{E} + 2\mathrm{T_2}, \qquad 1 + 2 + 2 \times 3 = 9 . $$

*Kéo dãn.* Với $E$, bốn liên kết ở lại. Một trục $C_3$ giữ một liên kết. $C_2$ và $S_4$ đi giữa các liên kết và không giữ cái nào. Một gương $\sigma_\mathrm{d}$ giữ hai. Các đặc biểu là 4; 1; 0; 0; 2, và
$$ \Gamma_\mathrm{stretch} = \mathrm{A_1} + \mathrm{T_2} . $$

*Uốn:* $\Gamma_\mathrm{bend} = \mathrm{E} + \mathrm{T_2}$. Đó là năm dao động.

*So sánh.* Cơ sở dữ liệu cho $\mathrm{A_1}$ ở 2917 và $\mathrm{E}$ ở 1534 cm⁻¹. Mỗi hàng này chỉ có một lần, nên không có gì phải nghi ngờ: cái đầu là kéo dãn, cái sau là uốn. Hàng $\mathrm{T_2}$ có hai lần, ở 3019 và 1306. Phép đếm nói rằng một trong hai chủ yếu là kéo dãn. Cái nào? Muốn biết thì bạn cần đoạn tiếp theo.
:::

Kéo dãn một liên kết tốn sức hơn uốn một góc đi một đoạn tương tự. Đây là hoá học chứ không phải đối xứng, và bạn đã biết điều đó từ các lò xo của Tập F1. Với các liên kết nối tới hydrogen, khoảng cách ấy rất rộng. Các dao động kéo dãn nằm gần 3000 cm⁻¹ trở lên, còn các dao động uốn nằm dưới 1700. Trong @fig:wig-where, hai nhóm đứng tách nhau như hai ngôi làng có cánh đồng ở giữa.

::: figure fig:wig-where {fig=f7-08-where-bands-lie width=1}
Các chỗ đo được của nước, ammonia và methane. Vạch đậm là kéo dãn, vạch nhạt là uốn. Số vạch và hàng của chúng là do phép đếm cho biết. Chúng đứng ở đâu là do máy đo cho biết.
:::

::: figure fig:wig-stretch-table {fig=f7-08-stretches-counted width=1}
Các dao động kéo dãn của năm phân tử, tìm từ các liên kết ở lại. Các lớp của $\mathrm{D_{4h}}$ đứng theo thứ tự $E$, $2C_4$, $C_2$, $2C_2'$, $2C_2''$, $i$, $2S_4$, $\sigma_\mathrm{h}$, $2\sigma_\mathrm{v}$, $2\sigma_\mathrm{d}$, và các lớp của $\mathrm{O_h}$ theo thứ tự của @sec:wig-sf6.
:::

Đừng đem hình ảnh hai ngôi làng áp cho mọi phân tử. Ở sulfur hexafluoride, cả sáu chỗ đều nằm dưới 1000 cm⁻¹, vì fluorine nặng còn hydrogen nhẹ. Dao động uốn cao nhất ở 616 và dao động kéo dãn thấp nhất ở 642. Phép đếm vẫn cho bạn biết các hàng. Nhưng cánh đồng ở giữa không còn đó để giúp bạn.

## Sáu góc, nhưng chỉ năm cách uốn {#sec:wig-too-many}

Bây giờ đến điều bất ngờ. Methane có bốn liên kết. Giữa bốn liên kết có sáu góc, mỗi cặp liên kết một góc. Bốn và sáu là mười. Nhưng có chín dao động. Con số nào sai?

Không số nào sai cả. Hãy thử mở cả sáu góc cùng một lúc. Bạn không làm được. Nếu bạn kéo hai nguyên tử hydrogen ra xa nhau, chúng lại đến gần các nguyên tử còn lại. Cách xếp tốt nhất cho bốn liên kết quanh một điểm là hình tứ diện, và ở đó cả sáu góc đều là 109,5°. Không ai cho được cả sáu góc thêm dù chỉ một độ.

::: figure fig:wig-six-angles {fig=f7-08-six-angles-five-bends width=1 interactive=six-angles-five-bends}
Methane với sáu góc của nó. Khi đã cho trước năm góc, góc thứ sáu không còn được chọn nữa.
:::

Lí do thấy được trong một dòng. Hãy cho mỗi liên kết một mũi tên dài bằng 1, từ giữa hướng ra ngoài. Tổng của bốn mũi tên là một mũi tên nào đó, và bình phương độ dài của nó không nhỏ hơn 0:
$$ (\mathbf{e}_1 + \mathbf{e}_2 + \mathbf{e}_3 + \mathbf{e}_4)^2 = 4 + 2\,(\cos\theta_{12} + \cos\theta_{13} + \dots + \cos\theta_{34}) \ge 0 . $$ {#eq:wig-six-cosines}
Vậy tổng của sáu cosin không bao giờ xuống dưới −2. Trong hình tứ diện, mỗi cosin là $-\tfrac13$, và tổng đúng bằng −2. Nó đang đứng ở giá trị thấp nhất có thể có. Nếu cả sáu góc cùng mở ra, thì cosin nào cũng giảm, và tổng giảm theo. Không thể như thế.

::: example ex:wig-six-angles (Sáu góc trong cái bảng)
*Đặt bài toán.* Hãy coi sáu góc là sáu thứ và hỏi góc nào ở lại. Một góc ở lại khi hai liên kết của nó ở lại, hoặc khi hai liên kết ấy chỉ đổi chỗ cho nhau. Với $E$, cả sáu góc ở lại; với $C_3$, không góc nào; với $C_2$, hai góc; với $S_4$, không góc nào; với $\sigma_\mathrm{d}$, hai góc. Các đặc biểu là 6; 0; 2; 0; 2.

*Các hàng:* $\mathrm{A_1} + \mathrm{E} + \mathrm{T_2}$, tổng cộng là sáu.

*So với các dao động uốn* của @ex:wig-methane, $\mathrm{E} + \mathrm{T_2}$. Thừa ra một $\mathrm{A_1}$. Đó là kiểu mà không phép nào làm thay đổi điều gì, tức là cả sáu góc cùng mở ra bằng nhau. Chính kiểu này không tồn tại.
:::

::: proposition prop:wig-one-angle-too-many (Một góc bị thừa) {lean="none: tổng của các mũi tên dài bằng 1, hoặc của ba góc trong một mặt phẳng"}
Điều này đúng cho ba liên kết trong một mặt phẳng, và cho bốn liên kết chĩa ra các đỉnh của một hình tứ diện. Mọi góc ở nguyên tử ấy không thể cùng mở ra, nên một tổ hợp của chúng không phải là dao động. Hãy lấy đi một hàng đầu khỏi các hàng của các góc.
:::

Đừng dùng khung này cho năm hay sáu liên kết. Mười hai góc vuông của sulfur hexafluoride thừa ra ba tổ hợp, không phải một. Con đường chắc chắn luôn là con đường của @prop:wig-stretches: đếm mọi dao động, lấy đi các dao động kéo dãn, và giữ phần còn lại.

Ở một phân tử phẳng cũng xảy ra điều ấy, và ở đó bạn thấy ngay mà không cần mũi tên nào. Ba góc của boron trifluoride luôn cộng lại thành 360°, chừng nào phân tử còn phẳng. Nếu hai góc mở thêm 3°, thì góc thứ ba phải khép bớt 6°. Ba góc có các đặc biểu 3; 0; 1; 3; 0; 1, tức là $\mathrm{A_1'} + \mathrm{E'}$, và $\mathrm{A_1'}$ là một kiểu mà không phân tử nào làm được. Vậy boron trifluoride có hai dao động uốn trong mặt phẳng của nó. Dao động uốn thứ ba đi ra khỏi mặt phẳng: nguyên tử boron đi lên và các nguyên tử fluorine đi xuống.

::: figure fig:wig-bends-bf3 {fig=f7-08-bends-of-bf3 width=1 interactive=bends-of-bf3}
Ba dao động uốn của boron trifluoride, hai trong mặt phẳng và một ra khỏi mặt phẳng.
:::

Còn ammonia, với ba liên kết và ba góc, thì sao? Ba và ba là sáu, và có sáu dao động. Ở đây mọi thứ đều khớp. Ba góc *có thể* cùng mở ra, vì phân tử là một cái ô xoè gần phẳng. Khi cả ba góc lớn lên, cái ô mở rộng ra. Vậy hãy luôn hỏi trước rồi mới lấy đi thứ gì. Và như thế, quy tắc mà ta đem thử ở trang đầu cũng đã rõ. "Liên kết và góc" cho đúng *số* dao động của ammonia, nhờ may mắn. Nhưng nó không nói gì về các cặp.

::: figure fig:wig-stretch-or-bend {fig=f7-08-check-stretch-or-bend width=1}
Cho phần tự kiểm tra: cái thước của methane với hai trong bốn chỗ của nó, cả hai đều ở hàng $\mathrm{T_2}$.
:::

::: check chk:wig-stretches
1. Trong @fig:wig-stretch-or-bend, vạch nào là kéo dãn? Điều gì đã giúp bạn, đối xứng hay một thứ khác?
2. Hãy đếm các dao động kéo dãn của boron trifluoride. Có bao nhiêu liên kết ở lại với $C_2$?
3. Nước có một góc. Vì sao ở đó không có góc nào bị thừa?
4. Với một liên kết ở lại chỗ của mình, dao động kéo dãn không bao giờ có đặc biểu −1. Vì sao?
:::
