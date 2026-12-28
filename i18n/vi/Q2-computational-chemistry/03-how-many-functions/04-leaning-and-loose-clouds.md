---
title: Đám mây nghiêng và đám mây lỏng
source: content/Q2-computational-chemistry/03-how-many-functions/04-leaning-and-loose-clouds.md
source_hash: "22c1f2b7"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một kết quả sai, và lỗi tại bộ hàm. Thiếu những hàm nào? Thường có hai câu trả lời: đám mây không nghiêng được, hoặc nó không vươn ra đủ xa. Ngôi sao dành cho chuyện thứ nhất, dấu cộng dành cho chuyện thứ hai.

## Một đám mây biết nghiêng {#sec:bas-leaning}

Đặt một nguyên tử hydrogen vào một điện trường. Đám mây của nó dời sang một bên một chút. Một chương trình có cho thấy điều này được không, nếu nguyên tử chỉ có hàm loại s? Các hàm ấy đều tròn, và đều có tâm ở hạt nhân. Tổng nào của chúng cũng lại tròn. Đám mây không nghiêng được.

Bây giờ thêm một hàm loại p, với trọng số nhỏ. Nó dương ở một bên và âm ở bên kia. Ở một bên nó cộng vào hàm tròn, ở bên kia nó bớt đi. Cái tổng đã dời chỗ.

::: definition def:bas-polarization (Hàm phân cực) {concept=polarization-function lean="none: một từ để gọi một loại hàm"}
Một **hàm phân cực** là một hàm thuộc loại cao hơn loại mà nguyên tử cần cho các electron của chính nó: p trên hydrogen, d trên carbon, nitrogen và oxygen. Nhờ nó, đám mây của nguyên tử có thể nghiêng sang một bên.
:::

Trong một phân tử, nguyên tử nào cũng ở trong một điện trường, trường của các nguyên tử hàng xóm. Một hàm loại p cũng nghiêng theo cách ấy khi trộn thêm một ít d. Đó là thứ mà ngôi sao thêm vào.

::: figure fig:bas-without-star {fig=q2-03-cloud-without-a-star width=1}
Mật độ của một phân tử nước trong mặt phẳng của nó, tính bằng HF. Bên trái: trong 6-31G. Ở giữa: trong 6-31G\*\*. Bên phải: hình thứ hai trừ hình thứ nhất. Chỗ màu đỏ có nhiều đám mây hơn khi các hàm nghiêng được, chỗ màu xanh có ít hơn. Chúng tôi tự tính.
:::

Hai bản đồ đầu trông gần như nhau. Hiệu của chúng cho thấy các ngôi sao làm gì. Đám mây đi từ phía ngoài của các nguyên tử hydrogen và từ phía xa của oxygen vào khoảng giữa oxygen và hydrogen. Ở đó nó nằm giữa hai hạt nhân, và cả hai cùng hút nó. Thay đổi này nhỏ: những mảng đậm nhất ứng với từ 1,6 phần trăm electron trên mỗi bohr khối trở lên. Dù vậy năng lượng vẫn hạ xuống 39 phần nghìn hartree.

Đừng nghĩ các hàm d là những orbital d của nguyên tử oxygen tham gia vào liên kết. Chúng là dụng cụ để nghiêng. Chương trình có thể đạt được cùng điều đó bằng nhiều hàm loại s và p hơn, đặt bên cạnh hạt nhân.

## Một góc đi sai {#sec:bas-ammonia}

Việc nghiêng có tác động nhỏ lên năng lượng, nhưng có thể có tác động lớn lên hình dạng. Ammonia, $\ce{NH3}$, là một hình chóp dẹt. Góc đo được giữa hai liên kết của nó là 106,7 độ [@cccbdbammonia2022]. Một phân tử phẳng thì có 120 độ.

::: figure fig:bas-ammonia {fig=q2-03-ammonia-goes-flat width=1}
Góc giữa hai liên kết của ammonia ở đáy thung lũng, tính bằng HF trong sáu bộ hàm. Đường đen là góc đo được, đường nét đứt là phân tử phẳng. Chúng tôi tự tính.
:::

Trong 6-31G, góc là 116,1 độ. Như vậy là lớn quá 9,4 độ, và phân tử gần như phẳng. Ngôi sao đưa nó về 107,2 độ. Hai bộ lớn nhất cùng cho 107,6 độ. Khoảng một độ cuối cùng giữa chúng và góc đo được thuộc về phương pháp, và không bộ hàm nào sửa được.

Vì sao nó sai theo hướng này? Hình chóp có cặp electron riêng ở một phía của nitrogen. Muốn thế, đám mây phải nghiêng mạnh. Trong một phân tử phẳng thì hai phía như nhau, và không cần nghiêng. Trong 6-31G, đám mây nghiêng không giỏi. Hình chóp trở nên quá đắt, và thung lũng dời về phía dạng phẳng.

STO-3G không theo câu chuyện này. Nó cũng không nghiêng được, mà góc của nó lại quá nhỏ. Với 8 hàm thì nhiều sai số gặp nhau, và không ai nói trước được sai số nào thắng.

## Một đám mây vươn ra xa {#sec:bas-loose}

Một nguyên tử giữ các electron của mình vì hạt nhân hút chúng. Một ion thừa một electron thì giữ electron cuối cùng rất yếu, và đám mây vươn ra xa. Các hàm của một bộ thông thường được chọn cho nguyên tử trung hoà. Trong một ion, chúng quá ngắn.

::: definition def:bas-diffuse (Hàm khuếch tán) {concept=diffuse-function lean="none: một từ để gọi một loại hàm"}
Một **hàm khuếch tán** là một đường cong hình chuông có số mũ nhỏ. Nó vươn ra xa hạt nhân, và cần cho những electron bị giữ yếu.
:::

::: figure fig:bas-chloride {fig=q2-03-loose-electron-of-an-ion width=1}
Phần ngoài của đám mây của ion chloride, $\ce{Cl-}$, tính bằng HF khi có và khi không có hàm rộng. Đường cong là số electron trong một lớp vỏ mỏng ở mỗi khoảng cách. Chúng tôi tự tính.
:::

Hãy đếm các electron ở ngoài 300 pm. Trong cc-pVDZ có 0,002 electron, còn trong aug-cc-pVDZ là 0,040. Bộ lớn nhất, aug-cc-pVQZ, cũng cho 0,040. Vậy chín hàm rộng đã đặt mép của đám mây vào đúng chỗ.

Năng lượng cũng cho thấy như vậy. Chúng tôi đã tính xem được lợi bao nhiêu khi một nguyên tử chlorine nhận thêm một electron. Mọi con số đều là con số HF, nên chúng thử các bộ hàm chứ không thử phương pháp.

| Bộ hàm | Số hàm | Được lợi, kJ/mol | Bộ có hàm rộng | Số hàm | Được lợi, kJ/mol |
| --- | --- | --- | --- | --- | --- |
| cc-pVDZ | 18 | 186,6 | aug-cc-pVDZ | 27 | 238,6 |
| cc-pVTZ | 34 | 208,0 | aug-cc-pVTZ | 50 | 229,8 |
| cc-pVQZ | 59 | 219,7 | aug-cc-pVQZ | 84 | 228,9 |

Table: Năng lượng mà một nguyên tử chlorine toả ra khi nhận thêm một electron, tính bằng HF. Chúng tôi tự tính.

Không có hàm rộng thì phần được lợi quá nhỏ, và nó bò dần lên từ bộ này sang bộ khác. Với 59 hàm, nó vẫn còn cách giá trị cuối 9 kJ/mol. Có hàm rộng thì 50 hàm là đủ để đến gần trong vòng 1 kJ/mol.

Điều này cũng đúng với mọi con số sống ở mép của đám mây. Moment lưỡng cực là một: một điện tích nhỏ ở xa có giá trị ngang một điện tích lớn ở gần giữa. Vì thế 6-31G cho 2,63 D, còn các bộ có hàm rộng cho từ 1,98 đến 2,00 D. Phản ứng của một phân tử với một điện trường là con số thứ hai. Và con số thứ ba là lực hút giữa hai phân tử, vì chúng chạm nhau bằng phần ngoài.

::: figure fig:bas-field {fig=q2-03-field-pulls-a-cloud width=1}
Đám mây của nước dời đi thế nào trong một điện trường dọc theo trục của nó, tính bằng HF trong 6-31G và trong aug-cc-pVTZ. Điện trường kéo các electron xuống dưới, ra xa các nguyên tử hydrogen. Chỗ màu đỏ được thêm, chỗ màu xanh mất bớt. Chúng tôi tự tính, với cùng một điện trường.
:::

::: figure fig:bas-polarizability {fig=q2-03-polarizability-needs-width width=1}
Độ phân cực hoá của nước dọc theo trục của nó, tính bằng HF trong chín bộ hàm. Màu cam: các bộ có hàm rộng. Đường đen là trung bình đo được trên mọi hướng, 1,50 Å³. Chúng tôi tự tính.
:::

Bộ có hàm rộng để cho đám mây dời ra xa hơn, bên dưới oxygen trong @fig:bas-field. Đo bằng một con số thì sự khác nhau rất lớn. Hãy đi từ trên xuống trong @fig:bas-polarizability. Ngôi sao cho thêm 0,07 Å³, và cả con đường từ cc-pVDZ với 24 hàm đến cc-pVQZ với 115 hàm cho thêm 0,35. Nhưng 17 hàm rộng thêm vào cc-pVDZ cho thêm 0,44. Vậy ở đây aug-cc-pVDZ với 41 hàm tốt hơn cc-pVQZ với 115 hàm.

Bộ tốt nhất vẫn dừng thấp hơn đường đen 16 phần trăm. Trong khoảng chênh này có hai thứ trộn vào nhau. Đường đen là trung bình trên mọi hướng, còn các con số của chúng tôi là cho một hướng. Và HF là một phương pháp có sai số riêng. Không bộ hàm nào sửa được điều đó.

## Rộng quá cũng phiền {#sec:bas-too-wide}

Có nên lúc nào cũng lấy hết các hàm rộng mà bạn có thể có không? Trong một phân tử lớn, làm thế kết thúc chẳng ra gì. Một hàm rộng trùm lên các hàng xóm của nó, và hàng xóm nào cũng có một hàm rộng. Chúng trông giống hệt nhau.

::: figure fig:bas-too-wide {fig=q2-03-too-wide-is-trouble width=1}
Một dãy sáu nguyên tử, mỗi nguyên tử một hàm. Bên trên là hàm chặt: sáu mảnh khác nhau. Bên dưới là hàm rộng: mỗi mảnh gần như là bản sao của mảnh kế bên.
:::

::: example ex:bas-too-wide (Hai hàm rộng giống nhau đến mức nào?)
*Trong aug-cc-pVTZ, hàm rộng nhất của nguyên tử hydrogen có số mũ 0,02526. Tích phân xen phủ của hai hàm như thế trong một phân tử nước lớn bao nhiêu?*

*Khoảng cách.* Hai nguyên tử hydrogen cách nhau $2 \times 95{,}78\ \mathrm{pm} \times \sin(52{,}24^\circ) = 151{,}4$ pm, tức 2,862 bohr.

*Công thức.* Hai hình chuông bằng nhau ở khoảng cách $R$ có tích phân xen phủ $S = \mathrm e^{-gR^2/2}$.

*Các con số.* $S = \mathrm e^{-0{,}02526 \times 8{,}19/2} = 0{,}90$. Với hàm có số mũ 0,3258 trên cùng hai nguyên tử ấy thì nó là $\mathrm e^{-0{,}3258 \times 8{,}19/2} = 0{,}26$.

*Đọc nó.* Xen phủ 0,90 nghĩa là hàm thứ hai chẳng mang lại bao nhiêu điều mới. Khi có nhiều hàng xóm, một hàm có thể viết gần như trọn vẹn thành tổng của các hàm khác. Khi đó các trọng số không còn xác định rõ: những con số khổng lồ trái dấu triệt tiêu nhau, và sai số làm tròn lớn lên. Các vòng của @sec:lev-rounds không chịu đứng yên.
:::

Vậy hãy lấy hàm rộng ở chỗ câu hỏi cần đến chúng, còn lại thì bỏ ra. Một số chương trình tìm những bản sao như thế và vứt chúng đi. Chúng in ra một dòng nói điều đó.

::: check chk:bas-star-or-plus
1. Với mỗi việc trong @fig:bas-check-star, hãy nói cái gì đang thiếu trước nhất: hàm để nghiêng, hàm rộng, hay không thiếu gì.
2. Bạn tính moment lưỡng cực của nước trong 6-31G và trong 6-31G\*. Ngôi sao dời nó theo hướng nào? Hãy nhìn vào bảng của @sec:bas-ladder-energy.
3. Vì sao một nguyên tử hydrogen ở xa mọi nguyên tử khác, tính bằng HF, không được lợi gì từ các hàm loại p?
:::

::: figure fig:bas-check-star {fig=q2-03-check-star-or-plus width=1}
Dành cho câu 1 của @chk:bas-star-or-plus. Năm việc.
:::
