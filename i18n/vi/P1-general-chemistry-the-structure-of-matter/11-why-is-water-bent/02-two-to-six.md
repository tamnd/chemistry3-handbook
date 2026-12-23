---
title: Từ hai đến sáu
source: content/P1-general-chemistry-the-structure-of-matter/11-why-is-water-bent/02-two-to-six.md
source_hash: c827e985
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử có thể có bao nhiêu nhóm? Một nhóm thì chẳng có góc nào. Hai đến sáu nhóm là đủ cho gần như mọi phân tử mà bạn sẽ gặp trong những năm đầu. Vậy bạn cần năm cách sắp xếp, và @fig:sha-five-arrangements có đủ cả năm. Khoan học thuộc. Hãy nhìn từng cách và tự hỏi: có nhóm nào còn tránh ra xa các nhóm khác được mà không lại gần thêm một nhóm nào không?

::: figure fig:sha-five-arrangements {fig=p1-11-five-arrangements width=1}
Những vị trí tốt nhất cho hai đến sáu nhóm giống nhau. Ở trên, mỗi nhóm là một đám mây có hai electron. Ở dưới, mỗi nhóm giữ một nguyên tử X.
:::

| Số nhóm | Tên cách sắp xếp | Các góc | Một phân tử đã đo |
| --- | --- | --- | --- |
| 2 | thẳng | 180° | $\ce{BeCl2}$ ở thể khí: 180° |
| 3 | tam giác phẳng | 120° | $\ce{BF3}$: 120° |
| 4 | tứ diện | 109,5° | $\ce{CH4}$: 109,5° |
| 5 | lưỡng chóp tam giác | 120° và 90° | $\ce{PF5}$: 120° và 90° |
| 6 | bát diện | 90° | $\ce{SF6}$: 90° |

Các góc đo được đều lấy từ một bộ sưu tập [@nistgeometry2022]. Chúng khớp với mô hình đến chữ số cuối cùng. Đừng vội thán phục: trong mỗi phân tử này, các nhóm đều giống nhau, nên chẳng có gì làm lệch thế cân bằng. Những trường hợp khó nằm ở mục sau.

Hai cái tên cần giải thích một chút. *Lưỡng chóp tam giác* là hai hình chóp đáy tam giác úp đáy vào nhau, còn *bát diện* là một khối có tám mặt. Tên gọi đếm số mặt. Số nhóm thì bằng số đỉnh, tức là sáu.

## Góc trong tứ diện

Bốn trong năm góc có được nhờ chia một vòng tròn thành hai, ba hoặc bốn phần bằng nhau. Tứ diện thì khác. 109,5° từ đâu ra? Một hình lập phương cho thấy điều đó, như trong @fig:sha-tetrahedron-in-a-cube.

::: figure fig:sha-tetrahedron-in-a-cube {fig=p1-11-tetrahedron-in-a-cube width=0.9}
Methane đặt vừa vào một hình lập phương. Carbon ở chính giữa, và cứ cách một đỉnh lại có một H. Tam giác bên phải dùng đúng các chữ của phần suy dẫn.
:::

::: derivation der:sha-tetrahedron (Góc trong một tứ diện)
Mỗi mặt của hình lập phương có hai H, ở hai đầu của một đường chéo. Vậy mọi cặp H đều cách nhau bằng nhau, và đó chính là tứ diện đều. Gọi cạnh của hình lập phương là $2a$.

1. *Đi lên.* Từ C ở giữa đến tâm của mặt trên là nửa cạnh, $a$.
2. *Đi ngang.* Từ đó đến một H là nửa đường chéo của mặt. Đường chéo là $\sqrt{(2a)^2 + (2a)^2} = 2\sqrt2\,a$, nên một nửa là $\sqrt2\,a$.
3. *Liên kết.* Đoạn từ C đến H là cạnh huyền của một tam giác vuông, $\sqrt{a^2 + 2a^2} = \sqrt3\,a$.
4. *Nửa góc.* Đoạn đi lên chia đôi góc $\theta$ giữa hai liên kết, nên
$$ \cos\frac{\theta}{2} = \frac{a}{\sqrt3\,a} = \frac{1}{\sqrt3}. $$
5. *Cả góc.* Dùng $\cos\theta = 2\cos^2\frac{\theta}{2} - 1$, bạn được
$$ \cos\theta = -\frac13, \qquad \theta = \qty{109.47}{}°. $$ {#eq:sha-tetrahedron}
:::

Còn một cách thứ hai, không cần hình lập phương. Bốn mũi tên độ dài 1 chỉ từ tâm ra bốn đỉnh. Chúng kéo đều về mọi phía, nên tổng của chúng bằng không. Hãy lấy phần của cả bốn mũi tên dọc theo mũi tên thứ nhất. Mũi tên thứ nhất cho 1, và mỗi mũi tên trong ba mũi tên kia cho $\cos\theta$. Vậy $1 + 3\cos\theta = 0$, và ta lại gặp $-\frac13$.

::: lean der:sha-tetrahedron
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra nhiều hơn phần suy dẫn một chút. Bốn liên kết đi ra từ một nguyên tử, và hai liên kết nào cũng làm với nhau cùng một góc khác không. Khi đó $\cos\theta = -\frac13$. Các liên kết có thể dài ngắn khác nhau, và các mũi tên không cần có tổng bằng không: trong không gian, chỉ cần các góc bằng nhau là đủ. Lean không kiểm tra vì sao bốn nhóm lại làm thành những góc bằng nhau. Đó là phần của mô hình, và các phân tử sẽ thử thách nó.
:::

Các nhà hoá học vẽ hình tứ diện theo nhiều cách, và mỗi cách trả lời một câu hỏi khác. @fig:sha-tetrahedron-four-ways có bốn cách. Trong (b), nét thường nằm trong mặt phẳng của trang giấy. Hình nêm đặc chĩa về phía bạn, còn hình nêm gạch chìm ra phía sau trang giấy. Bạn sẽ dùng cách vẽ này trong suốt hoá học hữu cơ.

::: figure fig:sha-tetrahedron-four-ways {fig=p1-11-tetrahedron-four-ways width=1}
Một phân tử methane trong bốn cách vẽ. Các quả cầu lớn ở (d) cho thấy các nguyên tử chiếm chỗ chừng nào khi hai phân tử chạm vào nhau.
:::

## Năm nhóm thì đặc biệt

Hãy nhìn lại năm nhóm. Trong bốn cách sắp xếp kia, mọi vị trí đều như nhau: xoay hình đi thì vị trí nào cũng có thể trở thành bất kì vị trí nào khác. Với năm nhóm thì không phải vậy. Ba vị trí nằm trên một tam giác phẳng, mỗi vị trí có hai láng giềng ở 120° và hai láng giềng ở 90°. Hai vị trí còn lại, ở trên và ở dưới, có ba láng giềng ở 90°. Chỗ ấy chật hơn.

Phân tử có cảm thấy sự khác nhau đó không? @fig:sha-two-kinds-of-places cho hai câu trả lời. Trong phosphorus pentafluoride, $\ce{PF5}$, cả năm nguyên tử xung quanh đều là fluorine. Vậy mà các liên kết không bằng nhau. Ba liên kết trên tam giác dài 153,4 pm, hai liên kết kia dài 157,7 pm [@nistgeometry2022, phosphorus pentafluoride]. Ở những chỗ chật, các nguyên tử fluorine nằm lùi ra xa hơn một chút. Chênh lệch thì nhỏ, nhưng đúng về phía mà mô hình nói.

::: figure fig:sha-two-kinds-of-places {fig=p1-11-two-kinds-of-places width=0.9}
Năm nhóm. (a) Phosphorus pentafluoride có hai loại vị trí. (b) Một cách khác để đặt năm nhóm: một ở trên và bốn trên một hình vuông. Cách này gần tốt bằng cách kia.
:::

::: example ex:sha-five (Hai hình cho năm nhóm, gần như không hơn kém)
Hãy chấm điểm số cho lưỡng chóp, phần (a) của hình. Điểm trên và điểm dưới cách nhau 2. Mỗi điểm ấy có ba láng giềng ở khoảng cách $\sqrt2$, tức là sáu cặp. Ba điểm trên tam giác cách nhau $\sqrt3$. Vậy
$$ \frac{1}{2} + \frac{6}{\sqrt{2}} + \frac{3}{\sqrt{3}} = \qty{6.475}{}. $$
Máy tính tìm được hình chóp đáy vuông tốt nhất, với bốn điểm dưới nằm thấp hơn mặt phẳng giữa 14°. Tổng của nó là 6,484, chỉ nhiều hơn 0,009.
:::

Hai hình chỉ khác nhau khoảng một phần 700. Vậy năm nhóm không có một lựa chọn chắc chắn. Chỉ cần rất ít là phân tử bị đẩy từ hình này sang hình kia rồi quay lại, và trong lúc ấy các nhóm đổi chỗ cho nhau. Hình dạng có năm nhóm dễ bị xáo trộn. Hãy nhớ điều này khi có một cặp electron riêng nhập bọn.

Đến sáu nhóm, trật tự trở lại. Mỗi nhóm trong sáu nhóm có bốn láng giềng ở 90° và một nhóm đối diện, và cả sáu vị trí đều như nhau.

::: simulation sim:sha-electron-pairs (Những điểm đẩy nhau) {sim=electron-pairs}
Chương trình ném các điểm lên một mặt cầu ở những chỗ ngẫu nhiên rồi để chúng đẩy nhau cho đến khi nằm yên. Nó dùng cách chấm điểm số của @ex:sha-five. Với năm điểm, nó tìm ra lưỡng chóp, tổng là 6,475.

- Đổi số điểm từ 2 đến 6 và đọc các góc. Rồi thử 8. Các điểm có nằm ở các đỉnh của một hình lập phương không?
- Cho điểm thứ nhất trong bốn điểm đẩy mạnh gấp 1,5 lần các điểm khác. Các góc giữa ba điểm còn lại thay đổi thế nào?
- Làm như vậy với năm điểm. Điểm mạnh chọn tam giác, hay chọn chỗ ở trên hoặc ở dưới tam giác?
:::

## Từng nguyên tử một

Phần lớn phân tử không chỉ có một tâm. Chuyện ấy không khó. Hãy lấy từng nguyên tử một và đếm các nhóm của nó. @fig:sha-one-centre-at-a-time làm việc đó cho ethanol, chất cồn trong rượu.

::: figure fig:sha-one-centre-at-a-time {fig=p1-11-one-centre-at-a-time width=0.9}
Ethanol, $\ce{C2H5OH}$. Mỗi C trong hai C có bốn liên kết, còn O có hai liên kết và hai cặp riêng. Vậy ở nguyên tử nào cũng có bốn nhóm, và mạch gãy khúc ở C thứ hai và ở O.
:::

Cả ba tâm đều có bốn nhóm, nên góc nào cũng phải gần 109,5°. Bộ sưu tập cho 107,8° với góc giữa hai C và O, và 105,4° ở O [@nistgeometry2022, ethanol]. Cả hai đều hơi nhỏ, và góc ở O nhỏ hơn. Hãy nhớ điều này cho mục sau. Trong ethene, $\ce{C2H4}$, mỗi C có ba nhóm: hai liên kết đơn và một liên kết đôi. Sáu nguyên tử nằm trong một mặt phẳng, và các góc gần 120°.

Một phân tử protein có hàng nghìn tâm như thế. Quy tắc cho từng tâm vẫn vậy. Điều mà mô hình *không* cho bạn biết là tâm này xoay thế nào so với tâm kế bên. Đó là câu hỏi của hoá học hữu cơ.

::: check chk:two-to-six
1. Hãy gọi tên cách sắp xếp các nhóm trong $\ce{SiCl4}$, $\ce{CS2}$ và $\ce{SO3}$.
2. Một bát diện có bao nhiêu cặp láng giềng ở 90°? Có bao nhiêu cặp nằm đối diện nhau? Cộng hai số ấy lại có được số cặp của sáu điểm không?
3. Dùng các mũi tên cho ba nhóm: $1 + 2\cos\theta = 0$. Bạn được góc nào?
4. Trong ethanoic acid, $\ce{CH3COOH}$, một carbon có bốn nhóm và carbon kia có ba nhóm. Bạn đoán các góc ở mỗi carbon là bao nhiêu?
:::
