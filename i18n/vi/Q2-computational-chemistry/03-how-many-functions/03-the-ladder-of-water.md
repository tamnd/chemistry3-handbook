---
title: Cái thang của nước
source: content/Q2-computational-chemistry/03-how-many-functions/03-the-ladder-of-water.md
source_hash: "e272bb7c"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử, một hình dạng, một phương pháp, và ngày càng nhiều hàm. Con số nào sẽ đứng yên, và ở đâu? Chúng tôi đã tính nước bằng HF trong mười sáu bộ hàm. Hình dạng luôn như nhau: các liên kết dài 95,78 pm và góc là 104,48 độ. Không có gì thay đổi ngoài bộ hàm.

## Năng lượng đi xuống {#sec:bas-ladder-energy}

| Bộ hàm | Số hàm | Năng lượng, $E_\mathrm{h}$ | Cao hơn cc-pV5Z, kJ/mol | Moment lưỡng cực, D |
| --- | --- | --- | --- | --- |
| STO-3G | 7 | −74,96303 | 2898,6 | 1,73 |
| 3-21G | 13 | −75,58541 | 1264,5 | 2,44 |
| 6-31G | 13 | −75,98397 | 218,1 | 2,63 |
| 6-31G\* | 18 | −76,00911 | 152,1 | 2,22 |
| 6-31G\*\* | 24 | −76,02261 | 116,7 | 2,18 |
| cc-pVDZ | 24 | −76,02677 | 105,7 | 2,06 |
| 6-311++G\*\* | 36 | −76,05280 | 37,4 | 2,24 |
| cc-pVTZ | 58 | −76,05713 | 26,0 | 2,03 |
| cc-pVQZ | 115 | −76,06479 | 5,9 | 2,01 |
| cc-pV5Z | 201 | −76,06705 | 0 | 2,00 |

Table: Một phân tử nước tính bằng HF ở một hình dạng. Chúng tôi tự tính.

Hãy đọc cột thứ ba từ trên xuống dưới. Năng lượng hạ xuống từ hàng này sang hàng khác, và các bước nhỏ dần. Có định luật nào bắt nó phải hạ không?

::: law law:bas-lower (Nhiều hàm hơn, năng lượng thấp hơn) {evidence=lab:bas-has-it-settled lean="none: thm:gue-more-functions, dùng cho một định thức"}
Nếu một bộ hàm nhỏ nằm trong một bộ lớn hơn, năng lượng HF trong bộ lớn thấp hơn hoặc bằng. Với moment lưỡng cực, hình dạng và mọi con số khác thì không có định luật nào như vậy.
:::

Lí do là @thm:gue-more-functions. Mọi orbital của bộ nhỏ vẫn được phép có trong bộ lớn, nên năng lượng tốt nhất không thể đi lên. Hai chữ "nằm trong" là quan trọng. 6-31G nằm trong 6-31G\*, vì ngôi sao chỉ thêm vào. cc-pVDZ không nằm trong cc-pVTZ, vì các hình chuông của nó là những hình khác. Ở đó năng lượng hạ xuống vì bộ hàm tốt hơn, chứ không phải vì bắt buộc.

::: figure fig:bas-ladder-energy {fig=q2-03-ladder-of-energies width=1}
Năng lượng của nước tính bằng HF theo số hàm, trong mười sáu bộ. Trên thang của số hàm, những bước bằng nhau ứng với những thừa số bằng nhau. Đường nét đứt là ước lượng của chúng tôi cho điểm cuối, lấy từ @sec:bas-trust. Chúng tôi tự tính.
:::

Trong @fig:bas-ladder-energy, các điểm của cùng một họ nằm trên một đường cong trơn. Các điểm của những họ khác nhau thì không. Với 24 hàm có đến ba năng lượng, và chúng cách nhau tới 173 kJ/mol.

## Moment lưỡng cực đi lang thang {#sec:bas-ladder-dipole}

Bây giờ đến cột cuối. Đi từ trên xuống, moment lưỡng cực là 1,73; 2,44; 2,63; 2,22; 2,18; 2,06; 2,24; 2,03; 2,01 và 2,00 D. Nó đi lên, đi xuống, lại đi lên rồi đứng yên ở gần 2,0. Vậy chữ cái đúng cho câu hỏi ở đầu chương là C.

::: figure fig:bas-ladder-dipole {fig=q2-03-ladder-of-dipoles width=1}
Moment lưỡng cực của nước tính bằng HF, vẫn trong mười sáu bộ ấy. Đường đen là giá trị đo được, 1,855 D. Các vòng tròn rỗng là do chúng tôi tính.
:::

Và nó không đứng yên ở giá trị đo được là 1,855 D [@cccbdb2022]. Những bộ có hàm rộng là tốt nhất cho con số này, và chúng cho 1,98 D. Một bộ có một tỉ hàm cũng không sửa được phần còn lại. Phần còn lại thuộc về phương pháp: HF bỏ ra ngoài việc các electron tránh nhau.

Vậy một con số tính ra có hai sai số, và chúng có hai nguyên nhân.

::: figure fig:bas-two-errors {fig=q2-03-two-errors-two-causes width=1}
Hai sai số vẽ thành hai mũi tên, cho moment lưỡng cực của nước trong bộ 6-31G. Mũi tên thứ nhất là sai số của bộ hàm, và thêm hàm thì nó ngắn lại. Mũi tên thứ hai là sai số của phương pháp, và dù có bao nhiêu hàm cũng không đụng đến nó.
:::

::: example ex:bas-two-errors (Hai sai số cho một moment lưỡng cực)
*HF/6-31G cho nước 2,63 D, và giá trị đo được là 1,855 D. Bao nhiêu phần của sai số thuộc về bộ hàm?*

*Toàn bộ sai số.* $2{,}631 - 1{,}855 = +0{,}776$ D.

*Sai số của phương pháp.* Cái thang kết thúc ở gần 1,984 D, giá trị trong bộ aug-cc-pVTZ. Vậy phần này là $1{,}984 - 1{,}855 = +0{,}129$ D.

*Sai số của bộ hàm.* $2{,}631 - 1{,}984 = +0{,}647$ D.

*Cũng thế cho STO-3G.* Sai số của bộ hàm là $1{,}725 - 1{,}984 = -0{,}259$ D. Sai số của phương pháp vẫn là $+0{,}129$ D. Cộng lại, chúng cho $-0{,}130$ D.

*Đọc nó.* Bộ hàm nhỏ nhất gần giá trị đo được ngang với bộ lớn nhất, chỉ là ở phía bên kia. Nếu bạn chỉ biết giá trị đo được, bạn có thể tưởng STO-3G là một bộ tuyệt vời cho moment lưỡng cực.
:::

::: figure fig:bas-cancel {fig=q2-03-when-they-cancel width=1}
Năm bộ hàm, mỗi bộ hai mũi tên. Màu xám: sai số của phương pháp, luôn như nhau. Màu cam: sai số của bộ hàm. Chỗ hai mũi tên kết thúc là thứ bạn thấy khi so với giá trị đo được.
:::

Đây là cái bẫy cho bất cứ ai chọn bộ hàm bằng cách so với một con số đo được. Trong @fig:bas-cancel, bộ nhỏ nhất làm tốt nhờ may mắn, và với phân tử sau thì may mắn ấy có thể biến mất. Hãy so với điểm cuối của cái thang trong chính phương pháp của bạn. Khi đó bạn thử bộ hàm, và không thử gì khác.

## Không phải mọi thứ cùng đứng yên một lúc {#sec:bas-settle}

Cho đến đây hình dạng được giữ cố định. Bây giờ ta để chương trình tìm đáy thung lũng trong từng bộ hàm, và ta hỏi ba con số cùng một lúc: độ dài liên kết, số sóng của dao động uốn và moment lưỡng cực.

Độ dài liên kết đứng yên trước tiên. Trong STO-3G nó dài quá 5 phần trăm. Từ 6-31G trở đi, bộ nào cũng cho nó cách giá trị cuối, 94,10 pm, không quá 1 phần trăm. Dao động uốn bắt đầu cao quá 24 phần trăm, và chỉ sau một bước đã cách không quá 5 phần trăm. Moment lưỡng cực là con số không chịu ngồi yên. Nó cao quá 29 phần trăm trong 6-31G, đi xuống, rồi lại nhảy lên đến 9 phần trăm trong def2-TZVP. Bộ này có 43 hàm, nhưng không có hàm rộng nào.

Vậy không có "bộ hàm tốt" cho một phân tử. Chỉ có bộ hàm tốt cho một câu hỏi.

::: figure fig:bas-three-settle {fig=q2-03-three-numbers-settle width=1}
Ba con số của nước tính bằng HF, mỗi con số ở đáy thung lũng của chính bộ hàm ấy. Độ cao là khoảng cách đến giá trị trong bộ cuối, aug-cc-pVTZ. Con số dưới mỗi tên là số hàm. Chúng tôi tự tính.
:::

::: figure fig:bas-add-rung {fig=q2-03-add-one-rung width=1 interactive=add-one-rung}
Từng bước một lên cái thang của Dunning. Sau mỗi bước, bạn thấy ba con số đã dời đi bao xa. Với mỗi con số, câu hỏi là bước cuối còn quan trọng với bạn không.
:::

Một bộ hàm lớn tốn thời gian, và @law:lev-scaling cho biết là bao nhiêu. Vì vậy không ai đòi bộ lớn nhất. Câu hỏi đúng là: bộ nhỏ nhất nào làm cho con số *của tôi* đứng yên? Để trả lời, bạn không cần giá trị đo được nào. Bạn cần thêm một bước.

::: check chk:bas-settled
1. @fig:bas-check-settled có bốn bảng ngắn. Trong bảng nào con số đã đứng yên, nếu bạn cần nó đúng đến 1 phần trăm?
2. Nước có năng lượng HF trong 6-311++G\*\* thấp hơn trong cc-pVDZ. Đây có phải là một ví dụ của @law:bas-lower không?
3. Một đồng nghiệp được moment lưỡng cực 1,86 D với một bộ hàm nhỏ và dừng lại ở đó. Bạn hỏi anh ấy điều gì?
:::

::: figure fig:bas-check-settled {fig=q2-03-check-has-it-settled width=1}
Dành cho câu 1 của @chk:bas-settled. Bốn con số, mỗi con số trong ba hoặc bốn bộ hàm.
:::
