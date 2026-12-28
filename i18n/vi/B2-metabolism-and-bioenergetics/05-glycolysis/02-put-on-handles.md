---
title: Gắn tay cầm
source: content/B2-metabolism-and-bioenergetics/05-glycolysis/02-put-on-handles.md
source_hash: 9ceee547
translator: agent:vi-2026-12
reviewed_by: ""
---

Chặng một có ba bước và không kiếm được gì. Nó chuẩn bị phân tử đường cho nhát cắt. Hãy nhìn mỗi bước với hai câu hỏi: electron nào chuyển động, và nếu không có bước ấy thì hỏng chuyện gì?

## Phân tử đường không ra được nữa {#sec:gly-cannot-leave}

Glucose đi qua lớp vỏ của hồng cầu nhờ một protein làm việc như một cánh cửa. Cánh cửa này mở cả hai chiều. Nếu không có gì khác xảy ra, chẳng mấy chốc glucose bên trong sẽ đặc như bên ngoài, và khi ấy vào bao nhiêu thì ra bấy nhiêu.

Bước 1 thay đổi chuyện này. Phân tử đường nhận một nhóm phosphate, và cùng với nó là hai điện tích âm. Nó không còn vừa với cánh cửa, và một điện tích kép thì không tự đi qua lớp dầu của màng. Vậy glucose 6-phosphate ở lại trong tế bào [@wikipediaglycolysis2026]. Và vì glucose bên trong bị dùng hết dần, glucose mới cứ tiếp tục đi vào (@fig:gly-keeps-it-in).

::: figure fig:gly-keeps-it-in {fig=b2-05-phosphate-keeps-it-in width=0.97}
Glucose qua cửa theo cả hai chiều. Có phosphate trên mình thì không qua được. Đĩa tím mang hai điện tích âm. (Số phân tử là do chúng tôi đặt ra.)
:::

Phosphate còn là tay cầm theo một nghĩa thứ hai. Enzyme phải giữ được cơ chất của mình, và một nhóm có hai điện tích âm thì dễ giữ: vài mạch bên có điện tích dương là đủ. Từ đây đến bước 10, mọi enzyme đều giữ vị khách của mình ở một phosphate. Vì thế mục này có tên như vậy.

## Bước 1, với các mũi tên {#sec:gly-step-one}

Phosphate tự do và glucose không làm ra phosphate của glucose với lượng dùng được, vì như thế là lên dốc khoảng 14 kJ/mol. Tế bào để glucose nhận nhóm ấy *thẳng từ ATP* (@fig:gly-arrows-one).

::: figure fig:gly-arrows-one {fig=b2-05-arrows-step-one width=0.97}
Bước 1. Oxygen trên carbon số 6 tấn công nguyên tử phosphorus cuối của ATP. Ở phía bên kia, cặp electron của liên kết P−O cũ đi sang ADP. Một base của enzyme nhận proton. *Bên dưới:* cái gì đã thay đổi. Một liên kết P−O đứt và một liên kết P−O hình thành.
:::

1. Nhóm OH trên carbon số 6 có những cặp electron. Một base trong túi nhận proton của nó, và một cặp electron của oxygen đi đến nguyên tử phosphorus.
2. Phosphorus chỉ có chỗ cho bạn ghép thứ năm trong một khoảnh khắc. Ở phía đối diện, liên kết với phần còn lại của ATP mở ra, và cặp electron của nó rời đi cùng ADP.

Phosphorus đã đổi bạn ghép, từ oxygen này sang oxygen khác. Đó là một *sự chuyển nhóm phosphoryl*. Nước cũng làm được việc ấy, mà xung quanh thì đầy nước. Khi đó ATP bị tiêu mà không được gì. Enzyme *hexokinase* khép lại quanh phân tử đường khi đường đã ngồi vào túi. Nhờ vậy nhóm ấy tìm đến đường và hầu như không bao giờ gặp nước.

Một ion magnesium ngồi giữa các điện tích âm của ATP và giúp kéo. Từ đây chúng tôi không vẽ ion này nữa. Trong tế bào, mỗi ATP đều có một ion như thế.

::: example ex:gly-step-one (Bước 1 toả ra bao nhiêu trong hồng cầu)
Trong một hồng cầu có 5,0 mmol/L glucose, 1,85 mmol/L ATP, 0,083 mmol/L glucose 6-phosphate và 0,14 mmol/L ADP [@wikipediaglycolysis2026]. Giá trị chuẩn của bước 1 là −16,7 kJ/mol. *Trong tế bào, bước này toả ra bao nhiêu năng lượng Gibbs?*

*Lời giải.* Trước hết là thương số. Hai chất đứng trên và hai chất đứng dưới, nên đơn vị triệt tiêu:
$$ Q = \frac{\qty{0.083}{} \times \qty{0.14}{}}{\qty{5.0}{} \times \qty{1.85}{}} = \qty{1.26}{} \times 10^{-3}. $$
Ở 37 °C ta có $RT$ = 8,314 J/(mol K) × 310,15 K = 2,579 kJ/mol. Vậy
$$ \Delta G = \Delta G'^\circ + RT \ln Q = -\qty{16.7}{} + \qty{2.579}{} \times (-\qty{6.68}{}) = \qty{-33.9}{kJ/mol}. $$

*Kiểm tra.* Sản phẩm thì ít, còn chất đi vào thì nhiều. Vậy giá trị trong tế bào phải thấp hơn giá trị chuẩn, và đúng là thế. Bước này ở rất xa chỗ nghỉ. Nó sẽ không chạy ngược.
:::

Các giá trị chuẩn của chương này là cho 25 °C và pH 7. Ở đây và ở mọi chỗ sau, chúng tôi dùng chúng ở 37 °C như một phép tính gần đúng.

## Dời nhóm C=O {#sec:gly-move-it}

Bước 2 trông như phí mất một enzyme. Glucose 6-phosphate trở thành fructose 6-phosphate. Hai chất có cùng các nguyên tử, và nhóm C=O đã dời từ carbon số 1 sang carbon số 2. Chỉ có thế. Hai dạng gần như tốt ngang nhau: giá trị chuẩn chỉ là +1,7 kJ/mol.

::: figure fig:gly-move-the-carbonyl {fig=b2-05-move-the-carbonyl width=1}
Bước 2 trên chuỗi mở. *Bên trái:* một base B nhận hydrogen của carbon số 2. *Ở giữa:* *enediol*, có một OH ở cả hai đầu của liên kết C=C. *Bên phải:* proton trở lại ở carbon số 1, và C=O nằm ở carbon số 2. Chỉ hai nguyên tử carbon trên cùng tham gia.
:::

Hãy đi theo các mũi tên trong @fig:gly-move-the-carbonyl.

1. *Một proton rời carbon số 2.* Vì sao lại là proton này? Nó ở cạnh một nhóm C=O. Khi nó đi, cặp electron của nó dời vào một liên kết C=C mới, còn cặp electron của C=O đi sang oxygen, và oxygen nhận một proton. Hydrogen trên một carbon khác thì không có chỗ như vậy cho cặp electron của mình.
2. *Phân tử ở giữa* có hai nguyên tử carbon, mỗi nguyên tử có một OH, và một liên kết đôi ở giữa. Nó không còn phân biệt carbon số 1 với carbon số 2.
3. *Một proton trở lại*, lần này ở carbon số 1. Oxygen của carbon số 2 bỏ hydrogen của mình và làm ra nhóm C=O mới.

Enediol có thể rơi trở lại về phía nào cũng được. Động tác này, lấy một proton ở cạnh nhóm C=O rồi trả lại nó cách đó một chỗ, sẽ gặp lại ở bước 5.

## Vì sao phải dời {#sec:gly-why-move}

Bây giờ là lí do. Nhát cắt của chặng hai theo một quy tắc chặt chẽ: chuỗi mở ra *giữa nguyên tử carbon thứ nhất và nguyên tử carbon thứ hai cạnh nhóm C=O*, nếu nguyên tử thứ hai mang một OH. Mục sau cho bạn thấy vì sao. Hãy áp dụng quy tắc ấy cho cả hai phân tử đường (@fig:gly-why-move).

::: figure fig:gly-why-move {fig=b2-05-why-move-it width=0.95}
Nhát cắt sẽ rơi vào đâu? *Bên trái:* với C=O ở carbon số 1, nó rơi vào giữa 2 và 3, và hai mảnh có hai và bốn nguyên tử carbon. *Bên phải:* với C=O ở carbon số 2, nó rơi vào giữa 3 và 4, và hai mảnh là ba và ba.
:::

Với C=O ở carbon số 1, hai mảnh sẽ khác nhau: hai và bốn. Tế bào sẽ phải xây hai con đường khác nhau cho chúng. Với C=O ở carbon số 2, cả hai mảnh có ba nguyên tử carbon, và một con đường là đủ. Vậy một bước chẳng cho năng lượng cũng chẳng cho electron lại tiết kiệm được một nửa số máy móc.

Bước 3 gắn tay cầm thứ hai vào carbon số 1, bằng một ATP thứ hai. Các mũi tên là các mũi tên của bước 1. Không có bước này thì một trong hai nửa sẽ rời nhát cắt mà không có tay cầm.

::: example ex:gly-step-three (Bước 3 có xa chỗ nghỉ như bước 1 không?)
Bước 3 là fructose 6-phosphate + ATP → fructose 1,6-bisphosphate + ADP, với −14,2 kJ/mol. Hồng cầu có 0,014 mmol/L chất thứ nhất và 0,031 mmol/L sản phẩm. *Giá trị trong tế bào là bao nhiêu?*

*Lời giải.*
$$ Q = \frac{\qty{0.031}{} \times \qty{0.14}{}}{\qty{0.014}{} \times \qty{1.85}{}} = \qty{0.168}{}, \qquad \Delta G = -\qty{14.2}{} + \qty{2.579}{} \ln \qty{0.168}{} = \qty{-18.8}{kJ/mol}. $$

*Kiểm tra.* $\ln 0{,}168$ là $-1{,}79$, và $2{,}579 \times 1{,}79 = 4{,}6$. Bước này cũng xuống dốc rất xa, và không chạy trở lại. Sau nó, phân tử đường chỉ còn một lối đi, và ở Chương 13 bạn sẽ thấy tế bào mở và đóng con đường đúng ở chỗ này.
:::

::: figure fig:gly-check-handles {fig=b2-05-check-handles width=0.95}
Cho phần tự kiểm tra bên dưới. Một phân tử đường tưởng tượng có năm nguyên tử carbon, trước và sau khi C=O dời chỗ.
:::

::: check chk:put-on-handles
1. Một glucose đã nhận một phosphate ở carbon số 6. Hãy nêu hai lí do vì sao điều đó có ích cho tế bào.
2. Ở bước 1, cặp electron đi *từ* phân tử đường *đến* phosphorus. Liên kết nào mở ra, và cặp electron của nó đi đâu?
3. Hãy nhìn @fig:gly-check-handles. Base nhận hydrogen nào? Trước khi dời, nhát cắt sẽ rơi vào giữa những nguyên tử nào, và sau khi dời thì vào giữa những nguyên tử nào?
4. Một tế bào có glucose 6-phosphate nhiều gấp mười lần trong @ex:gly-step-one, mọi thứ khác như cũ. $\Delta G$ thay đổi bao nhiêu kJ/mol?
:::
