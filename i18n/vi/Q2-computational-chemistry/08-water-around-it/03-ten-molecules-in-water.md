---
title: Mười phân tử trong nước
source: content/Q2-computational-chemistry/08-water-around-it/03-ten-molecules-in-water.md
source_hash: "5af51f49"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mô hình về dung môi chỉ tốt đến mức nó khớp với cái bình. Trong mục này, bạn đặt các giá trị tính ra cạnh các giá trị đo được, với cùng một trạng thái chuẩn ở cả hai bên. Khi đó bạn nói được loại phân tử nào bị sai, và sai về phía nào.

## Một lít bên này, một lít bên kia {#sec:sur-hydration}

Cái bình đo điều gì? Hãy đậy kín một cái chai chứa một nửa nước, một nửa không khí, và thêm một chút acetone. Đợi đến khi không còn gì thay đổi, rồi đo xem trong một lít không khí có bao nhiêu và trong một lít nước có bao nhiêu. Thế là hết. Tỉ số của hai số ấy là một hằng số cân bằng không có đơn vị, và nó có một năng lượng Gibbs.

::: definition def:sur-hydration (Năng lượng Gibbs hydrat hoá) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Năng lượng Gibbs hydrat hoá* $\Delta G_\mathrm{hyd}$ của một chất thuộc về bước
$$ \text{X (khí, }\qty{1}{mol/L}\text{)} \longrightarrow \text{X (trong nước, }\qty{1}{mol/L}\text{)}. $$
Hai bên có cùng nồng độ, và trong nước mỗi phân tử chỉ gặp nước. Nó cho tỉ số các nồng độ khi cân bằng:
$$ \frac{c(\text{nước})}{c(\text{khí})} = \mathrm{e}^{-\Delta G_\mathrm{hyd}/RT}. $$ {#eq:sur-hydration}
:::

Giá trị âm nói rằng chất ấy đi vào nước. Ở 25 °C, cứ 5,7 kJ/mol là một thừa số mười.

::: example ex:sur-ratio (Acetone và methane trên mặt nước)
*Các giá trị đo là −15,9 kJ/mol cho acetone và +8,4 kJ/mol cho methane [@freesolvfile2017]. Hai chất này tự chia nhau giữa một lít nước và một lít không khí như thế nào?*

*Acetone.* $\mathrm{e}^{15{,}9/2{,}479} = 610$. Một lít nước chứa nhiều hơn một lít không khí ở trên nó khoảng 600 lần.

*Methane.* $\mathrm{e}^{-8{,}37/2{,}479} = 0{,}034$. Một lít nước chứa một phần ba mươi lượng có trong một lít khí.

*Vậy mà.* Hai giá trị chỉ cách nhau 24 kJ/mol. Đó là khoảng một liên kết hydrogen, và nó làm nên một thừa số 18 000.
:::

Bây giờ là cái bẫy. Nhiều bảng không lấy 1 mol/L cho chất khí. Chúng lấy 1 bar. Một chất khí ở 1 bar và 25 °C chỉ có 0,040 mol/L. Nén nó lại đến 1 mol/L tốn $RT\ln 24{,}8 = \qty{7.96}{kJ/mol}$, như bạn đã học ở Chương 6. Thành ra cùng một phép đo có hai con số:

$$ \Delta G(\text{từ }\qty{1}{bar}) = \Delta G_\mathrm{hyd} + \qty{7.96}{kJ/mol}. $$ {#eq:sur-bar}

::: figure fig:sur-gas-litre-or-bar {fig=q2-08-gas-litre-or-bar width=1}
Hai điểm xuất phát và một điểm cuối. Bước đi từ khí loãng ở 1 bar dài hơn bước đi từ khí đặc 1 mol/L là 7,96 kJ/mol. Methane được vẽ đúng tỉ lệ.
:::

Nếu bạn so một giá trị tính ra thuộc loại này với một giá trị đo thuộc loại kia, bạn tìm thấy một "sai số" 8 kJ/mol không phải là sai số của mô hình. Nó lớn hơn hầu hết các sai số trong mục này. Vậy hãy ghi trạng thái chuẩn bên cạnh mỗi con số.

Chương trình in ra gì? Hãy nhìn lại @alg:sur-circle. Phân tử đứng yên, một lần trong khoảng không và một lần trong môi trường, và chương trình lấy hiệu. Không có gì chuyển động, nên cũng không có gì bị nén lại. Đó là một bước từ một lít sang một lít, và nó phải đặt cạnh $\Delta G_\mathrm{hyd}$ với 1 mol/L ở cả hai bên. Chuyển động bay tự do của phân tử thì hai bên như nhau và triệt tiêu.

## Cái bảng {#sec:sur-table}

Thư mục số liệu `hydration-12` của chúng ta có mười hai phân tử nhỏ. Hai phân tử được giữ lại cho bài thực hành: ethane, một chất khí cháy được, và acetic acid, làm bỏng da [@njaceticacid2016]. Mười phân tử kia ở đây. Nhiều chất trong số đó nguy hiểm khi cầm đến, và ở đây chúng ta chỉ dùng tên và các con số của chúng. Benzene gây ung thư máu [@ncibenzene2024], và methanol có thể làm người ta mù [@njmethanol2016]. Hơi toluene tác động lên thần kinh [@njtoluene2016]. Butane và dimethyl ether là những chất khí dễ cháy [@cameobutane2026; @cameodimethylether2026]. Ethanal cũng dễ cháy, và cũng như acetamide, nó bị nghi là gây ung thư [@wikipediaacetaldehyde2026; @wikipediaacetamide2026].

Các giá trị tính ra không đến từ một môi trường trơn. Chúng đến từ cách đắt nhất ở @sec:sur-three-ways, cái hộp đầy: các phân tử nước chuyển động, và một trường lực với một điện tích cố định trên mỗi nguyên tử. Bộ số liệu FreeSolv in chúng cạnh các giá trị đo [@freesolvfile2017; @mobley2014]. Các giá trị của môi trường trơn cho đúng mười phân tử này sẽ có chỗ ở đây khi các lần chạy của chúng tôi kết thúc (@rem:sur-to-come).

| Phân tử | Đo được | Hộp đầy | Sai số |
| --- | ---: | ---: | ---: |
| Methane | 8,4 | 10,2 | +1,9 |
| Butane | 8,8 | 10,8 | +2,0 |
| Benzene | −3,8 | −3,4 | +0,4 |
| Toluene | −3,8 | −3,3 | +0,5 |
| Dimethyl ether | −8,0 | −3,6 | +4,4 |
| Ethanal | −14,6 | −14,1 | +0,5 |
| Acetone | −15,9 | −14,7 | +1,2 |
| Methanol | −21,3 | −14,6 | +6,7 |
| Ethanol | −20,9 | −14,2 | +6,7 |
| Acetamide | −40,6 | −36,9 | +3,7 |

Mọi con số là $\Delta G_\mathrm{hyd}$, tính bằng kJ/mol. Sai số là giá trị tính ra trừ giá trị đo. Các giá trị đo cũng có thanh sai số: 0,8 kJ/mol cho methane, butane, benzene và toluene. Với các chất khác, tệp ghi 2,5 kJ/mol, và nói rằng số này được điền vào ở những chỗ không ai nêu sai số.

Nhưng từ lít nào đến lít nào? Tệp không nói, mà bạn thì đã học cách hỏi. Vậy hãy thử một hàng. Một bộ số liệu khác cho $1{,}8\times10^{-3}$ mol/(m³ Pa) cho benzene, tức là nồng độ trong nước chia cho áp suất của khí ở 25 °C [@sander2023]. Nhân với $RT = \qty{2479}{J/mol}$ thì được tỉ số của hai nồng độ, 4,5. Hàng của chúng ta cho $\mathrm{e}^{3{,}77/2{,}479} = 4{,}6$. Nếu khí ở 1 bar thì tỉ số đã nhỏ hơn 25 lần. Vậy cái bảng đi từ 1 mol/L đến 1 mol/L.

::: figure fig:sur-computed-against-measured {fig=q2-08-computed-against-measured width=1}
Năng lượng Gibbs hydrat hoá tính ra so với đo được, của mười phân tử. Trên đường chéo, hai giá trị bằng nhau. Ở góc trên bên phải, hộp đầy đúng trong khoảng 2 kJ/mol, còn ở phía dưới, cả hai alcohol nằm cao hơn đường này nhiều.
:::

Mười lần thì cả mười lần sai số đều dương. Sai số trung bình là +2,8 kJ/mol, và độ lớn trung bình của sai số cũng là 2,8. Vậy chương trình này giữ phân tử nào cũng quá lỏng. Đó là tin tốt: một sai số có một dấu duy nhất thì sửa được. Nhưng hãy nhìn đã, trước khi trừ 2,8 ở khắp nơi. Với ethanal thì trừ thế là quá nhiều, còn với ethanol thì quá ít.

## Ba loại phân tử {#sec:sur-kinds}

Đừng dừng lại ở sai số trung bình. Trước hết hãy hỏi các sai số có quy luật nào không. Hãy xếp mười phân tử theo điều chúng làm được với một phân tử nước.

- *Không có đối tác.* Methane, butane, benzene, toluene. Vòng benzene giỏi lắm cũng chỉ là một đối tác yếu.
- *Chỉ một phía.* Dimethyl ether, ethanal, acetone. Nguyên tử oxygen của chúng nhận liên kết hydrogen từ nước, và chúng không có O-H hay N-H để cho.
- *Cả hai phía.* Methanol, ethanol, acetamide. Chúng vừa nhận vừa cho.

::: figure fig:sur-errors-by-kind {fig=q2-08-errors-by-kind width=1}
Các sai số ở @fig:sur-computed-against-measured, xếp theo loại. Một điểm nằm trên số không là một phân tử mà mô hình giữ quá lỏng.
:::

Sai số trung bình của ba loại là +1,2, +2,1 và +5,7 kJ/mol. Bốn phân tử không có đối tác nằm gần nhau. Cả hai alcohol sai đúng 6,7 như nhau. Chúng tôi đoán thế này: nhóm O-H giữ nước bằng một liên kết mạnh và có hướng, còn các điện tích cố định làm liên kết ấy quá yếu. Bài thực hành @lab:sur-ten-molecules thử phỏng đoán này. Và dimethyl ether lệch 4,4 còn ethanal chỉ lệch 0,5, dù cả hai đứng cùng một nhóm. Vậy ba loại là cách xếp đầu tiên chứ không phải định luật. Chương 12 có thêm phân tử cho mỗi loại.

::: figure fig:sur-acetamide {fig=q2-08-acetamide-stands-out width=1}
Năng lượng Gibbs hydrat hoá, đo được và từ hộp đầy, theo số liên kết hydrogen mà một phân tử có thể nhận hoặc cho trong nước. Chúng tôi đếm hai cho mỗi nguyên tử oxygen và một cho mỗi H trên một nguyên tử oxygen hay nitrogen.
:::

Trong mười phân tử, acetamide có phần lợi lớn nhất, 40,6 kJ/mol. Nguyên tử oxygen của nó nhận được hai liên kết hydrogen, và nhóm $\ce{NH2}$ cho được hai. @fig:sur-acetamide xếp mười phân tử thành hàng theo số đếm này. Mỗi liên kết hydrogen đáng giá khoảng 10 kJ/mol, nhưng độ tản trong cùng một cột cũng lớn gần bằng thế. Với một phỏng đoán đầu tiên không cần máy tính thì cũng không tệ.

Môi trường trơn tốt đến đâu? Với SMD, các tác giả cho 2,5 đến 4 kJ/mol (0,6 đến 1,0 kcal/mol) với các phân tử trung hoà [@marenich2009]. Như thế là tốt ngang hộp đầy trên mười phân tử của chúng ta, mà chỉ tốn một phần nhỏ công việc. Bốn kJ/mol là một thừa số năm trong nồng độ. Nó đủ tốt để nói acetone đi vào nước còn butane thì không. Nó chưa đủ tốt để chọn giữa hai loại thuốc khác nhau ba lần.

## Vì sao ion khó {#sec:sur-ions-hard}

Với các ion, chính các tác giả ấy cho sai số trung bình 17 kJ/mol (4 kcal/mol). Vì sao cùng một mô hình lại kém đi nhiều đến thế?

Tính theo phần trăm thì nó lại khá hơn. Một ion chloride có 340 đến 373 kJ/mol, và 17 trong số đó là 5 phần trăm. Với acetone, 5 phần trăm sẽ là 0,8 kJ/mol, và không mô hình trơn nào đến gần được như thế. Rắc rối ở chỗ cái bình không quan tâm đến phần trăm. Nó đòi kilôjun, và 17 kilôjun là một thừa số một nghìn.

::: figure fig:sur-ions-are-hard {fig=q2-08-ions-are-hard width=1}
Một lỗ hổng rộng quá 5 phần trăm làm gì với phần lợi tính ra. Một ion chloride mất 18 kJ/mol. Đó là gấp ba lần con số 5,7 kJ/mol của một thừa số mười.
:::

Bây giờ hãy cho các sai số vào việc, trong một việc hay gặp nhất: một acid mạnh đến đâu trong nước? Máy tính không làm trực tiếp được bước ấy trong nước. Nó đi vòng qua pha khí, như bạn đã làm ở O3 (@law:sup-solvent-cycle).

::: figure fig:sur-cycle {fig=q2-08-cycle-of-a-pair-of-charges width=1}
Lối đi vòng cho methanol với vai một acid. Bước ở trên tạo ra hai điện tích trong khoảng không. Ba bước đi xuống dẫn vào nước. Sai số của những bước do mô hình tính đứng bên cạnh. Ion làm hỏng cái tổng.
:::

::: example ex:sur-acid-cycle (Methanol cho đi một proton)
*Methanol có* p$K_\mathrm{a}$ *bằng 15,5 trong nước. Trong pha khí, proton có giá 1573 kJ/mol (@sec:sup-gas). Nước phải trả lại bao nhiêu cho hai ion?*

*Trong nước.* $15{,}5 \times 5{,}708 = \qty{88}{kJ/mol}$.

*Trong pha khí, với 1 mol/L.* Con số 1573 thuộc về các khí ở 1 bar. Một phân tử thành hai hạt, nên có thêm một hạt phải nén lại: $1573 + 8 = \qty{1581}{kJ/mol}$.

*Hai ion.* Bản thân methanol có −21 kJ/mol, và trước hết nó phải ra khỏi nước. Vậy
$$ \Delta G_\mathrm{hyd}(\ce{H+}) + \Delta G_\mathrm{hyd}(\ce{CH3O-}) = 88 - 1581 - 21 = \qty{-1514}{kJ/mol}. $$

*Sai số.* Con số cần tìm, 88, là một hiệu nhỏ của hai số trên 1500. Nếu mô hình sai 17 kJ/mol ở ion methoxide, p$K_\mathrm{a}$ sai $17/5{,}7 = 3$ đơn vị. Một danh sách acid lệch ba đơn vị thì không phải là danh sách acid.
:::

Bạn làm được gì? So sánh. Lấy một acid cùng loại đã biết p$K_\mathrm{a}$, tính cả hai theo cùng một cách, và chỉ dùng hiệu số. Proton triệt tiêu, và sai số của một nhóm $\ce{O-}$ trong nước thì ở hai bên gần như nhau. Đây lại là @law:pln-difference, cái mẹo lâu đời nhất của cuốn sách này. Nó hỏng khi hai ion không cùng loại.

::: check chk:ten-molecules-in-water
1. Hãy xếp các chất này vào ba loại của @sec:sur-kinds: propane, butan-2-one, propan-1-ol và hexane. Trong hộp đầy, bạn ít tin chất nào nhất?
2. Một bảng viết "Năng lượng Gibbs solvate hoá của ethanol: −13,0 kJ/mol". Bảng của chúng ta viết −20,9. Ai sai?
3. Một chất có $\Delta G_\mathrm{hyd} = 0$. Bạn thấy gì trong một cái chai đậy kín có một nửa nước và một nửa không khí?
4. Một mô hình cho các sai số +6, +5, +7 và +6 kJ/mol với bốn alcohol. Cách dùng nào của mô hình vẫn còn an toàn?
:::
