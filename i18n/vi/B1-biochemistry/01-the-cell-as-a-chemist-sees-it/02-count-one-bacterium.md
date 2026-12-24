---
title: Đếm một vi khuẩn
source: content/B1-biochemistry/01-the-cell-as-a-chemist-sees-it/02-count-one-bacterium.md
source_hash: 2486539a
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đếm được một thứ mà bạn không nhìn thấy? Tập P1 đã làm việc đó bằng một cái cân (@sec:the-mole). Lấy khối lượng của tất cả, chia cho khối lượng của một cái, thế là có số đếm. Bây giờ ta làm như vậy với cả một tế bào.

## Một picôgam {#sec:cel-one-picogram}

Ta cần một tế bào để đếm, mà tế bào thật thì không cái nào giống cái nào. Một tế bào của vi khuẩn đường ruột *Escherichia coli* lớn nhanh thì nặng gấp mấy lần một tế bào lớn chậm. Vì vậy, cuốn sách này chọn *một* tế bào với những số đã làm tròn, và giữ nó cho mọi chương.

::: model mod:cel-bacterium (Vi khuẩn mẫu) {lean="none: một bộ giá trị đã làm tròn"}
Một cái que rộng 1 µm và dài 2 µm, có thể tích 1 fL và khối lượng 1 pg. Trong khối lượng ấy, 70 phần trăm là nước. Phần khô còn lại gồm 55 phần trăm protein, 20 phần trăm RNA, 10 phần trăm lipid, 3 phần trăm DNA và 12 phần trăm những thứ khác [@bionumberscomposition2026; @bionumbersecoli2026]. Chỗ bên trong màng là 0,9 fL. Một protein trung bình có 300 amino acid và 33 000 g/mol.
:::

Những số ấy có khớp nhau không? Một cái que 1 µm nhân 2 µm có hai đầu tròn thì có 1,3 fL chứ không phải 1, và với khối lượng riêng của nước, nó nặng hơn 1 pg. Các số đều đã làm tròn, và số nào cũng có thể sai chừng một phần tư. Cuối phần này, ta sẽ trở lại chuyện đó.

Bây giờ hãy chia một picôgam ấy ra từng phần. Nước chiếm 0,70 pg. Khối lượng khô là 0,30 pg, và 55 phần trăm của nó, 0,165 pg, là protein (@fig:cel-mass).

::: figure fig:cel-mass {fig=b1-01-where-the-mass-is width=1}
Khối lượng của một picôgam nằm ở đâu. Thanh trên là cả tế bào. Thanh dưới cho thấy phần khô, dài gấp ba lần so với ở thanh trên. Các số tính bằng femtôgam, tức là phần nghìn của picôgam.
:::

## Từ khối lượng đến số phân tử {#sec:cel-mass-to-number}

::: example ex:cel-water-count (Bao nhiêu phân tử nước?)
Tế bào có 0,70 pg nước. Đó là bao nhiêu phân tử?

*Lời giải.* Một picôgam là $10^{-12}$ g. Một mol nước có 18,0 g.
$$ N = \frac{\qty{0.70}{} \times 10^{-12}\ \text{g}}{\qty{18.0}{}\ \text{g/mol}} \times \const{N_A} = \qty{2.3}{} \times 10^{10}. $$

*Kiểm tra.* Nước có 55 mol/L, và 0,70 fL nước là $0{,}70 \times 10^{-15}$ L. Nhân với $N_\mathrm{A}$ thì lại được $2{,}3 \times 10^{10}$. Chia cho mọi người trên Trái Đất, mỗi người có khoảng ba phân tử nước, mà tất cả nằm trong một vật không con mắt nào thấy được.
:::

::: example ex:cel-protein-count (Bao nhiêu protein?)
Tế bào có 0,165 pg protein, và một mol protein trung bình có 33 000 g. Có bao nhiêu protein, và mỗi protein có bao nhiêu phân tử nước?

*Lời giải.*
$$ N = \frac{\qty{0.165}{} \times 10^{-12}\ \text{g}}{33000\ \text{g/mol}} \times \const{N_A} = \qty{3.0}{} \times 10^{6}. $$
Ba triệu protein. Ứng với mỗi protein có $2{,}34 \times 10^{10}/(3{,}01 \times 10^{6}) = 7800$ phân tử nước.

*Kiểm tra.* Có một cách thứ hai, bắt đầu từ một số đo. Một lít vi khuẩn có 0,19 đến 0,24 kg protein. Với 1 fL, điều đó cho từ 2 đến 4 triệu phân tử, theo cuốn sách đã gom những phép đo như thế [@bionumbersproteins2026]. Số 3 triệu của chúng ta nằm ở giữa.
:::

Hãy dừng một chút trước hai kết quả này. Nước chỉ nặng gấp bốn lần protein. Vậy mà cứ một protein lại có 7800 phân tử nước. Khối lượng và số phân tử là hai cách nhìn khác nhau về cùng một tế bào, và một protein nặng gấp 1800 lần một phân tử nước (@fig:cel-water-each).

::: figure fig:cel-water-each {fig=b1-01-water-for-each-protein width=1}
Một protein trung bình và phần nước của nó. Cả 7800 phân tử gom lại thành một quả cầu rộng 8 nm, với protein ở giữa. Mọi thứ được vẽ đúng tỉ lệ, và hình chỉ cho thấy một lát phẳng của quả cầu.
:::

Cũng phép chia ấy dùng được cho mọi thứ khác trong tế bào. @fig:cel-ladder ghi kết quả.

::: figure fig:cel-ladder {fig=b1-01-count-ladder width=1}
Có những ai, và mỗi loại có bao nhiêu? Mỗi bậc trên thang là mười lần. Tính từ các khối lượng và nồng độ của vi khuẩn mẫu.
:::

| Thứ gì | Biết nhờ đâu | Số lượng trong tế bào |
| ------------------ | ------------------------------------------ | --------------- |
| nước | 0,70 pg | 23 tỉ |
| ion $\ce{K+}$ | khoảng 200 mmol/L [@bionumbersmetabolites2026] | 110 triệu |
| glutamate, một amino acid tự do | khoảng 100 mmol/L [@bionumbersmetabolites2026] | 54 triệu |
| lipid | 0,030 pg, khoảng 750 g/mol | 24 triệu |
| protein | 0,165 pg, 33 000 g/mol | 3,0 triệu |
| ribosome | 85 phần trăm của 0,060 pg RNA | 17 000 |
| DNA, chuỗi kép rất dài | 0,009 pg, 2,9 tỉ g/mol | khoảng 2 |

*Ribosome* là cỗ máy lắp ráp protein. Nó gồm khoảng năm mươi protein và ba chuỗi RNA [@wikipediaribosome2026]. Nó nặng 2,7 triệu g/mol [@bionumbersribosomes2026], và hai phần ba trong đó là RNA. Hàng cuối của bảng thật đặc biệt. Mọi thứ khác trong tế bào đều có hàng nghìn hay hàng triệu. Riêng bản vẽ thì chỉ có một, hoặc vài bản trong một tế bào sắp chia đôi. Chuỗi kép của nó có 4,6 triệu cặp nucleotide [@wikipediaecoli2026].

::: example ex:cel-glutamate (Từ nồng độ đến số phân tử)
Bên trong tế bào, glutamate có nồng độ khoảng 100 mmol/L. Đó là bao nhiêu phân tử, và mỗi protein ứng với bao nhiêu phân tử?

*Lời giải.* Chỗ bên trong là $0{,}9 \times 10^{-15}$ L. Vậy
$$ N = c\,V N_\mathrm{A} = \qty{0.100}{} \times \qty{0.9}{} \times 10^{-15} \times \qty{6.02}{} \times 10^{23} = \qty{5.4}{} \times 10^{7}. $$
Đó là 54 triệu phân tử, 18 phân tử cho mỗi protein.

*Kiểm tra.* Cả 54 triệu phân tử nặng $0{,}100 \times 0{,}9 \times 10^{-15} \times 146 = 1{,}3 \times 10^{-14}$ g. Đó là 13 fg, hay 4 phần trăm khối lượng khô. Con số ấy nằm gọn trong 12 phần trăm dành cho những thứ khác.
:::

## Ta chắc chắn đến đâu? {#sec:cel-how-sure}

Con số không kèm độ nghi ngờ thì mới là nửa con số. Có gì có thể sai với số 3 triệu? Ta đã dùng bốn số đầu vào: khối lượng của tế bào, phần nước, phần protein trong khối lượng khô, và khối lượng của một protein. Với từng số, hãy hỏi nó có thể lệch bao nhiêu.

- *Khối lượng của tế bào.* Đây là chỗ lớn nhất. Khối lượng khô của cùng một loại vi khuẩn đi từ 0,15 pg đến 0,87 pg, tuỳ nó có thức ăn gì [@bionumbersecoli2026]. Nếu ai đó đưa cho bạn một tế bào, số đếm có thể là một nửa hoặc gấp ba.
- *Các phần.* Với một tế bào đã biết kích thước, tác giả của bảng cho rằng sai lệch là 10 đến 30 phần trăm [@bionumberscomposition2026].
- *Protein trung bình.* Số 300 amino acid là trung bình đã làm tròn trên mọi bản sao, đúng trong khoảng 10 đến 20 phần trăm [@bionumbersproteins2026].

Vậy ta viết: *khoảng 3 triệu, và với một tế bào cỡ này thì có thể sai đến hai lần* (@fig:cel-doubt). Kết quả ấy không hề yếu. Trước khi làm phép chia, bạn không nói được một vi khuẩn có một nghìn protein hay một tỉ. Bây giờ cả hai số đó đều bị loại.

::: figure fig:cel-doubt {fig=b1-01-count-with-doubt width=1}
Cùng một số đếm, bốn lần. Chấm là kết quả của chúng ta, còn thanh là khoảng mà riêng số đầu vào ấy còn để ngỏ. Hàng cuối ghi hai đầu của ước tính trong sách [@bionumbersproteins2026].
:::

Có một thói quen tốt đi kèm. Khi viết một con số có thể sai đến hai lần, hãy viết một chữ số, nhiều nhất là hai. "3 011 070 protein" là điều máy tính bỏ túi nói, và sáu chữ số trong đó chẳng có nghĩa gì.

Có cách nào thử lại số đếm không? Người ta đếm được protein của tế bào bằng một phương pháp khác. Tất cả protein bị cắt thành mẩu, rồi một máy khối phổ cân và đếm các mẩu ấy. Với vi khuẩn, tổng số khớp với ước tính. Với những tế bào lớn hơn, vài tổng số ra thấp hơn đến mười lần, và các tác giả của bộ số liệu chưa biết bên nào sai [@bionumbersproteins2026]. @exr:cel-two-books xem xét một trường hợp như thế.

::: check chk:count-one-bacterium
1. Bốn con số của vi khuẩn mẫu nằm trên các thẻ của @fig:cel-check-number. Một số sai khoảng một nghìn lần. Đó là số nào? Hãy tìm nó từ ba số kia, không dùng máy tính.
2. Tế bào hút nước và phồng lên đến 1,2 pg. Các protein vẫn còn nguyên. Bây giờ mỗi protein có bao nhiêu phân tử nước?
3. Một protein có 66 000 g/mol chiếm một phần trăm khối lượng của mọi protein. Có bao nhiêu bản sao của nó?
4. Câu nào hay nhất? "Tế bào có 3 011 070 protein." "Tế bào có khoảng 3 triệu protein, có thể ít hơn hoặc nhiều hơn đến hai lần." "Không ai biết được một tế bào có bao nhiêu protein."
:::

::: figure fig:cel-check-number {fig=b1-01-check-which-number width=1}
Cho câu kiểm tra 1. Bốn thẻ, một số sai.
:::
