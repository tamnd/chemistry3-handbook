---
title: Những vòng quanh một hạt cườm
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/01-rings-around-a-bead.md
source_hash: 18866f36
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến một cái khay phẳng, 12 cm nhân 12 cm, có thành. Trong khay có 200 hạt cườm nằm thành một lớp, mỗi hạt rộng 6 mm. Ai đó đã lắc khay một chút rồi đặt xuống. @fig:rdf-rings cho thấy một cái khay như thế. Ở đây việc lắc do một chương trình làm bằng số ngẫu nhiên, và quy tắc duy nhất của nó là hai hạt không được đè lên nhau.

## Đếm trong các vòng {#sec:rdf-rings}

Hãy nhìn hạt màu đỏ. Các hạt khác cách nó bao xa? Bạn có thể ghi 199 khoảng cách thành một danh sách. Nhưng xếp loại chúng thì tốt hơn. Vẽ các đường tròn quanh hạt đỏ, với bán kính 2 mm, 4 mm, 6 mm và cứ thế. Bây giờ bạn có những cái vòng. Hãy đếm số *tâm* hạt nằm trong mỗi vòng.

::: figure fig:rdf-rings {fig=p6-11-rings-on-a-photograph width=1}
Một khay có 200 hạt cườm, mô phỏng. Các vòng quanh hạt đỏ rộng 2 mm. Một hạt thuộc về vòng chứa tâm của nó, tức là cái chấm nhỏ.
:::

Ba vòng đầu trống không. Không tâm nào ở gần hơn 6 mm được, vì khi ấy hai hạt sẽ đè lên nhau. Trong vòng thứ tư, từ 6 đến 8 mm, có một hạt. Các vòng tiếp theo có 0, 4, 2 và 3 hạt.

Số đếm có tăng theo khoảng cách không? Có, và điều ấy chẳng có gì hay. Vòng ở xa hơn thì dài hơn, nên rộng chỗ hơn (@fig:rdf-chance-ring). Trước hết ta phải bỏ phần này đi.

::: figure fig:rdf-chance-ring {fig=p6-11-chance-in-a-ring width=0.9}
Ba vòng có cùng bề rộng. Các điểm được rắc ngẫu nhiên lên tờ giấy. Vòng ngoài có nhiều điểm hơn chỉ vì nó lớn hơn.
:::

## Chia cho ngẫu nhiên {#sec:rdf-divide}

Nếu chỉ do ngẫu nhiên thì một vòng có bao nhiêu hạt? Khay có 200 hạt trên 14 400 mm². Như vậy là $\rho = 0{,}0139$ hạt cho mỗi mm². Sự ngẫu nhiên cho mm² nào cũng phần như nhau, dù nó nằm ở đâu. Vậy một vòng có diện tích $A$ nhận $\rho A$ hạt. Ta chia số đếm cho con số này.

::: example ex:rdf-tray (Một cái vòng)
Sự ngẫu nhiên sẽ đặt bao nhiêu hạt vào vòng từ 6 đến 8 mm?

Diện tích là $\pi\,(8^2 - 6^2) = 88{,}0$ mm². Nhân với 0,0139 thì được 1,22 hạt.

Ta đã đếm được một, và $1/1{,}22 = 0{,}82$. Vậy ở đây có số hạt bằng 0,82 lần số mà ngẫu nhiên cho. Trong vòng từ 10 đến 12 mm có bốn hạt, còn ngẫu nhiên cho 1,92. Tỉ số là 2,08.

*Nhìn lại.* Tỉ số trên một nghĩa là "hay gặp hơn so với ngẫu nhiên", dưới một nghĩa là "ít gặp hơn". Muốn có nó, bạn không cần biết gì về các hạt, chỉ cần một cái thước.
:::

| vòng, mm | 0 đến 2 | 2 đến 4 | 4 đến 6 | 6 đến 8 | 8 đến 10 | 10 đến 12 | 12 đến 14 | 14 đến 16 |
| ------------ | -----: | -----: | -----: | -----: | ------: | -------: | -------: | -------: |
| số hạt | 0 | 0 | 0 | 1 | 0 | 4 | 2 | 3 |
| theo ngẫu nhiên | 0,17 | 0,52 | 0,87 | 1,22 | 1,57 | 1,92 | 2,27 | 2,62 |
| tỉ số | 0 | 0 | 0 | 0,82 | 0 | 2,08 | 0,88 | 1,15 |

Table: Tám vòng quanh hạt đỏ.

Các tỉ số nhảy lên nhảy xuống. Đó có phải là cấu trúc của cái khay không? Không, đó là một hạt. Hạt khác có những láng giềng khác. Ta phải hỏi nhiều hạt.

## Hỏi nhiều hạt {#sec:rdf-many}

@fig:rdf-many-centres có cùng phép đếm ấy cho một hạt, cho mười hạt, và cho cả 88 hạt cách mép khay ít nhất 20 mm. (Gần mép hơn thì vòng sẽ thò ra ngoài khay.) Những bước nhảy biến mất, và một hình dạng còn lại.

::: figure fig:rdf-many-centres {fig=p6-11-many-centres width=1}
Tỉ số trong các vòng rộng 2 mm. Trái: quanh hạt đỏ. Giữa: trung bình của mười hạt. Phải: trung bình của 88 hạt. Tất cả từ cái khay của @fig:rdf-rings, mô phỏng.
:::

Hình dạng này đáng để nhìn. Cho đến 6 mm không có gì. Rồi đến một cái đỉnh: bên cạnh một hạt, bạn gặp một hạt khác nhiều gấp 1,5 lần so với ngẫu nhiên. Sau đó là một thung lũng với 0,7, và từ đấy tỉ số ở gần một. *Ở xa, một hạt không biết gì về hạt đầu tiên.*

::: figure fig:rdf-move-ring {fig=p6-11-move-the-ring width=1 interactive=move-the-ring}
Hãy đẩy cái vòng ra ngoài. Số hạt trong vòng được đếm, rồi chia cho số theo ngẫu nhiên. Trên trang web, bạn chọn vòng và chọn hỏi bao nhiêu hạt.
:::

Bây giờ hãy đặt tên cho tỉ số ấy. Trong một chất lỏng thật, các vòng trở thành các lớp, vì láng giềng ở mọi phía. Một lớp có bán kính $r$ và bề dày $\mathrm{d}r$ thì có phần chỗ $4\pi r^2\,\mathrm{d}r$. Với $\rho$ phân tử trong một đơn vị thể tích, sự ngẫu nhiên đặt vào đó $4\pi r^2\rho\,\mathrm{d}r$ phân tử.

::: definition def:rdf-g (Hàm phân bố cặp) {lean="none: một định nghĩa, không có gì để chứng minh"}
Đếm số phân tử trong một lớp mỏng có bán kính $r$ quanh một phân tử. Lấy trung bình trên mọi phân tử và trên nhiều khoảnh khắc, và gọi số ấy là $\mathrm{d}n$. **Hàm phân bố cặp** là số này chia cho số mà sự ngẫu nhiên cho:
$$ g(r) = \frac{\mathrm{d}n}{4\pi r^2\rho\,\mathrm{d}r}. $$ {#eq:rdf-g}
Trên một cái khay phẳng, $2\pi r$ đứng thay cho $4\pi r^2$, và $\rho$ là số hạt trong một đơn vị diện tích.
:::

Đó là một con số thuần tuý, không có đơn vị. Số không nghĩa là "không bao giờ", số một nghĩa là "như ngẫu nhiên", và 2,5 nghĩa là "nhiều gấp hai lần rưỡi so với ngẫu nhiên". Nó không nói gì về hướng và không nói gì về thời gian. Một chất lỏng đang chảy và một chất lỏng đứng yên có cùng $g(r)$, miễn là các khoảng cách có cùng phân bố.

Bạn cũng có thể đi ngược lại. Biết $g(r)$ thì biết số đếm. Số láng giềng cho đến khoảng cách $R$ là tổng trên các lớp:
$$ n(R) = \int_0^R 4\pi r^2\rho\,g(r)\,\mathrm{d}r. $$ {#eq:rdf-count}

Hãy nhìn cái khay một lần nữa. Quy tắc là hai hạt không được đè lên nhau. *Trong chương trình không có gì kéo hạt này lại gần hạt kia. Thế mà tỉ số ở bên cạnh một hạt là 1,5.* Một con số như thế đòi một lí do. Cái khay đầy quá, không đếm bằng tay được, nên ta lấy một thứ nhỏ hơn.

::: check chk:rdf-rings
1. @fig:rdf-check-ring có một cái khay khác, với một vòng được tô màu. Hãy đếm số hạt trong vòng, và tính tỉ số.
2. Có người dùng hạt cườm 12 mm và một cái khay 24 cm nhân 24 cm, cũng với 200 hạt. Đường cong thay đổi ra sao?
3. Một bạn cùng lớp quên chia cho ngẫu nhiên và vẽ luôn các số đếm. Ở khoảng cách lớn, đường cong ấy đi thế nào?
:::

::: figure fig:rdf-check-ring {fig=p6-11-check-count-a-ring width=0.9}
Cho câu hỏi thứ nhất. Vòng tô màu đi từ 12 đến 14 mm quanh hạt đỏ. Khay có 200 hạt trên 14 400 mm².
:::
