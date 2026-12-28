---
title: Hãy đếm các trạng thái
source: content/B3-molecular-biology-for-chemists/10-switches/03-count-the-states.md
source_hash: 765e32d5
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong mục trước có một điều quá đơn giản. Chúng ta đã để các protein ức chế bơi trong nước sạch. Một tế bào thật thì đầy DNA, và đoạn nào cũng hơi giống cái chỗ đúng. Chúng ta còn quên cả polymerase, mà toàn bộ câu chuyện lại sinh ra vì nó. Hãy đưa cả hai vào. *Ta không cần định luật mới nào, chỉ cần một danh sách.*

## Những phân tử kia ở đâu? {#sec:swi-wrong-places}

DNA của con vi khuẩn này có 4,6 triệu cặp [@razomejia2018]. Một protein ức chế có thể đậu xuống ở bất kì cặp nào, vì DNA nào cũng có cùng một hàng phosphate mang điện tích âm. Nó đậu ở đó rất hờ và sớm rời đi. Nhưng có đến 4,6 triệu chỗ như thế, và chỉ có một chỗ tốt. Trong một tế bào sống, một protein ức chế dành khoảng chín phần mười thời gian của mình ở những chỗ sai [@elf2007].

::: figure fig:swi-many-wrong-places {fig=b3-10-many-wrong-places width=1}
Một chỗ đúng và 4,6 triệu chỗ khác. Một chỗ sai giữ rất kém, nhưng có rất nhiều chỗ sai. Hai con số lớn là các trọng số cho một protein ức chế.
:::

Vậy câu hỏi đổi khác. Không phải "chỗ đúng hay nước?" mà là "chỗ đúng hay một trong vô số chỗ kia?". Năng lượng đáng kể là *hiệu* giữa chúng. Giả sử chỗ đúng tốt hơn $15\,RT$. Theo thừa số Boltzmann (@law:bol-ratio), khi đó một protein ức chế ở chỗ đúng nhiều gấp $\mathrm{e}^{15} = 3{,}3$ triệu lần so với ở *một* chỗ sai cho trước. So với tất cả các chỗ sai gộp lại thì đó là

$$ \frac{\qty{3.3}{}\ \text{triệu}}{\qty{4.6}{}\ \text{triệu}} = \qty{0.71}{} . $$

Ba triệu nghe có vẻ nhiều. *Nó chỉ vừa đủ để chống lại đám đông.*

## Ba trạng thái, ba trọng số {#sec:swi-three-states}

Điều gì có thể xảy ra ở đầu gen của chúng ta? Hãy lập một danh sách.

1. Nó trống.
2. Polymerase ở đó, và gen có thể được đọc.
3. Protein ức chế ở đó, và polymerase không vào được.

Không có dòng thứ tư, vì hai bên cản đường nhau. Hãy cho trạng thái trống trọng số 1. Đây là lựa chọn của chúng ta, và ta được phép chọn vì chỉ các tỉ số mới đáng kể. Mỗi trạng thái còn lại nhận một *trọng số*: con số cho biết nó xuất hiện nhiều gấp bao nhiêu lần trạng thái trống. Bạn đã biết những trọng số như thế từ tập B1 (@sec:prt-two-doors).

::: figure fig:swi-three-states {fig=b3-10-three-states width=1}
Ba trạng thái và các trọng số của chúng. Dưới mỗi trạng thái là tỉ lệ của nó, cho một polymerase có trọng số 0,05 và mười protein ức chế với $15\,RT$. Các năng lượng và số phân tử được chọn cho trang này.
:::

::: law law:swi-shares-from-weights (Tỉ lệ từ các trọng số) {lean="none: một tổng các số hạng, và mỗi số hạng chia cho tổng"}
Một chỗ có vài trạng thái loại trừ lẫn nhau. Nó đổi qua đổi lại giữa các trạng thái ấy, và nó ở trạng thái cân bằng. Nếu trạng thái $i$ xuất hiện nhiều gấp $w_i$ lần trạng thái trống thì tỉ lệ thời gian của nó là
$$ p_i = \frac{w_i}{\sum_j w_j} , $$ {#eq:swi-shares}
trong đó tổng lấy trên mọi trạng thái, với $w = 1$ cho trạng thái trống.
:::

*Công thức này từ đâu ra?* Theo nghĩa của các trọng số, $p_i = w_i\,p_0$, với $p_0$ cho trạng thái trống. Tất cả các tỉ lệ cộng lại bằng 1, vậy $p_0 \sum_j w_j = 1$. Đặt $p_0$ trở lại, và ta có công thức. Phần hoá học nằm trong các trọng số, và chúng đến từ thừa số Boltzmann.

Trọng số của protein ức chế lớn bao nhiêu khi tế bào có $n$ phân tử? Phân tử nào cũng có thể là phân tử nằm ở chỗ đúng. Vậy có $n$ cơ hội, và

$$ w_\mathrm{R} = \frac{n}{N}\,\mathrm{e}^{\Delta\varepsilon/RT} , $$ {#eq:swi-weight}

với $N$ là số chỗ sai và $\Delta\varepsilon$ là phần năng lượng mà chỗ đúng tốt hơn.

## Giảm bao nhiêu? {#sec:swi-how-far}

Gen được đọc khi polymerase ở đó. Vậy hãy so sánh tỉ lệ của polymerase khi có và khi không có protein ức chế. Khi không có, nó là $w_\mathrm{P}/(1 + w_\mathrm{P})$, còn khi có, nó là $w_\mathrm{P}/(1 + w_\mathrm{P} + w_\mathrm{R})$. Hãy chia:

$$ \frac{\text{có protein ức chế}}{\text{không có}} = \frac{1 + w_\mathrm{P}}{1 + w_\mathrm{P} + w_\mathrm{R}} \approx \frac{1}{1 + w_\mathrm{R}} . $$ {#eq:swi-fold-change}

Vế phải đúng khi polymerase gắn yếu, sao cho $w_\mathrm{P}$ nhỏ so với 1. Trong các bài báo, con số này có tên là *fold change*, và chúng ta gọi nó là *mức thay đổi*. Nó bằng 1 khi protein ức chế không làm gì, và bằng 0,1 khi protein ấy làm gen giảm đi mười lần. *Mọi điều ta không biết về polymerase đều đã triệt tiêu.* Vì vậy công thức này kiểm tra được rất tốt.

::: example ex:swi-weights (Mười protein ức chế và mười lăm RT)
Mười protein ức chế, 4,6 triệu chỗ sai, và một chỗ đúng tốt hơn $15\,RT$. Gen bị giảm đi bao nhiêu?

$$ w_\mathrm{R} = \frac{10}{\qty{4.6}{} \times 10^6} \times \mathrm{e}^{15} = \qty{7.1}{} , \qquad \frac{1}{1 + \qty{7.1}{}} = \qty{0.12}{} . $$

*Gen được đọc ít đi 8,1 lần.* Với $17\,RT$ thay cho 15, trọng số là 52,5, và gen bị giảm 53,5 lần. Hai đơn vị $RT$ là khoảng 5 kJ/mol. Với một protein thì đó là ít, vậy mà nó tạo ra thừa số $\mathrm{e}^2 = 7{,}4$ trong trọng số.

*Tính ngược lại.* Công thức chính xác với $w_\mathrm{P} = 0{,}05$ cho $8{,}16/1{,}05 = 7{,}8$ lần. Công thức ngắn ở đây sai 4 phần trăm.
:::

::: figure fig:swi-fold-change-line {fig=b3-10-fold-change-line width=1}
Gen bị giảm đi bao nhiêu, theo số protein ức chế, với ba năng lượng. Các đường được tính bằng dạng ngắn của @eq:swi-fold-change. Những vòng tròn nhỏ trên các đường đánh dấu điểm mà gen được đọc ít đi một nửa.
:::

Hãy nhìn các vòng tròn nhỏ trong @fig:swi-fold-change-line. Với $15\,RT$, chỉ 1,4 phân tử trong tế bào đã làm gen giảm một nửa. Theo cách nói của mục trước, đó là 2,3 nmol/L, và đó chính là $K_\mathrm{R}$ *như tế bào cảm nhận*. Trong nước sạch, cũng protein ức chế ấy gắn tốt hơn, vì ở đó không có chỗ sai nào kéo nó đi. Vậy đừng bao giờ lấy một hằng số từ ống nghiệm rồi đặt vào tế bào mà không xem lại. *Các chỗ sai là một phần của hằng số.*

## Hãy thay đổi năng lượng {#sec:swi-move-energy}

::: figure fig:swi-move-the-energy {fig=b3-10-move-the-energy interactive=move-the-energy width=1}
Tỉ lệ của ba trạng thái khi chỗ đúng ngày càng tốt hơn. Polymerase có trọng số 0,05, và tế bào có mười protein ức chế. Trong hình động, bạn chọn cả năng lượng lẫn số phân tử.
:::

Ở $8\,RT$ trong @fig:swi-move-the-energy, các protein ức chế có mặt mà chẳng ai nhận ra chúng. Ở $13\,RT$, chúng chiếm chỗ ấy trong một nửa thời gian. Ở $18\,RT$, chúng gần như luôn chiếm nó. Giữa "không gì cả" và "gần như đóng" là khoảng năm đơn vị $RT$. Đó là khoảng 12 kJ/mol. *Vì vậy chỉ một chữ sai ở chỗ ấy cũng có thể làm hỏng công tắc.*

::: check chk:swi-weights
::: figure fig:swi-check-weights {fig=b3-10-check-weights width=1}
Các trạng thái của một gen khác với trọng số của chúng. Các con số được tự đặt ra cho trang này.
:::

1. Polymerase ở đó trong bao nhiêu phần thời gian?
2. Protein ức chế bị lấy đi. Bây giờ tỉ lệ của polymerase là bao nhiêu, và mức thay đổi trước đó lớn bao nhiêu?
3. Số protein ức chế tăng gấp đôi. Trọng số nào thay đổi, và thay đổi ra sao?
:::
