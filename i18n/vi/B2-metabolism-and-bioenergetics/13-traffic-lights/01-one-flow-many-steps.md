---
title: Một dòng chảy, nhiều bước
source: content/B2-metabolism-and-bioenergetics/13-traffic-lights/01-one-flow-many-steps.md
source_hash: bf5ed9a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi hỏi ai mở cổng, ta cần hai con số. Con số thứ nhất cho biết có bao nhiêu thứ chạy trên con đường. Con số thứ hai cho biết một bước ở xa chỗ nghỉ đến đâu.

## Cái gì đang chảy {#sec:trf-what-flows}

Một tế bào sống nhận glucose vào ở đầu này và nhả pyruvate hoặc lactate ra ở đầu kia. Giữa hai đầu có mười bước và chín chất. Nhà hoá học đứng ngoài tế bào chỉ nhìn thấy hai đầu. Nhưng hai đầu là đủ để biết mỗi bước chạy nhanh chừng nào.

::: definition def:trf-flux (Thông lượng của con đường chuyển hoá) {lean="none: một định nghĩa của một tốc độ, không có gì để chứng minh"}
**Thông lượng của con đường chuyển hoá** là lượng chất chạy qua nó trong một đơn vị thời gian. Kí hiệu của nó là $J$. Ta đếm nó theo số lượt chạy của cả con đường: một lượt của sự đường phân dùng một glucose.
:::

Lượng của các chất ở giữa gần như đứng yên. Đó là một *trạng thái dừng* (@sec:mbl-steady): mỗi giây, một chất được làm ra bao nhiêu thì cũng dùng hết bấy nhiêu. Từ đó có một phép đếm đơn giản. Cái gì ra khỏi bước 2 thì phải vào bước 3. Nếu vào ít hơn, chất nằm giữa hai bước sẽ dồn lại, và trạng thái ấy không còn là trạng thái dừng. Vậy *mọi bước trong hàng có cùng một thông lượng*. Bước hẹp và bước rộng chạy nhanh như nhau (@fig:trf-three-gates).

::: figure fig:trf-three-gates {fig=b2-13-three-gates-one-flow width=1}
Ba cái cổng rộng hẹp khác nhau đứng thành một hàng, nhìn từ trên xuống. Mỗi phút có mười quả bóng đi qua mỗi cổng. Trước cái cổng hẹp có một đám đông lớn. Hình vẽ tự đặt ra.
:::

Hãy nhìn đám đông trong @fig:trf-three-gates. Cổng hẹp cho qua nhiều bằng các cổng rộng, vì trước nó có nhiều người đứng hơn. Một cái cổng cho thấy nó hẹp đến đâu bằng *mức sụt* từ phía này sang phía kia. Nó không cho thấy điều đó bằng tốc độ.

::: example ex:trf-flux-from-a-product (Thông lượng đọc từ cuối con đường)
Các tế bào nằm trong một cái lọ kín có nhiều glucose. Lactate trong chất lỏng tăng từ 1,2 lên 3,2 mmol/L trong một giờ. Lượng các chất bên trong tế bào không thay đổi. Thông lượng cho một lít chất lỏng là bao nhiêu? Bước 8 chạy bao nhiêu lượt? Các con số do chúng tôi đặt ra cho trang này.

*Lời giải.* Trong một giờ có $3{,}2 - 1{,}2 = 2{,}0$ mmol lactate đi ra cho mỗi lít. Một glucose cho hai lactate. Vậy $J = 2{,}0/2 = 1{,}0$ mmol glucose cho mỗi lít và mỗi giờ. Bước 8 nằm sau chỗ cắt thành hai nửa. Nó chạy hai lượt cho một glucose, tức là 2,0 mmol trong một giờ.

*Kiểm tra.* Carbon vào: $1{,}0 \times 6 = 6$ mmol. Carbon ra: $2{,}0 \times 3 = 6$ mmol. Không ai phải mở một tế bào nào.
:::

Chảy đều không phải là nghỉ. Trong một cái lọ kín ở cân bằng, các lượng cũng đứng yên, nhưng không có gì chạy từ đầu này đến đầu kia. Các thầy cô dạy hoá sinh xếp điều này vào năm ý mà thiếu chúng thì người học không đi tiếp được [@loertscher2014]. Một bức ảnh chụp các lượng không phân biệt được hai trường hợp. Bạn phải nhìn vào dòng chảy.

## Xa chỗ nghỉ, gần chỗ nghỉ {#sec:trf-far-from-rest}

Bây giờ đến con số thứ hai. Mỗi bước có một hằng số cân bằng $K'$, và tế bào có một thương số $Q$ cho bước ấy. Khi hai số bằng nhau, bước ấy nghỉ, dù ở đó có enzyme nào đi nữa. Năng lượng Gibbs cho biết nó còn cách bao xa (@eq:far-gibbs-quotient). Với $\Delta G^{\circ\prime} = -RT\ln K'$, bạn được
$$ \Delta G = RT \ln\frac{Q}{K'}. $$ {#eq:trf-distance}

Vậy một con số chứa trọn khoảng cách: $Q/K'$. Bằng 1 thì bước ấy nghỉ. Thấp hơn 1 rất nhiều thì nó chạy tới và ở xa chỗ nghỉ. Cao hơn 1 thì nó sẽ chạy ngược.

::: example ex:trf-far-from-rest (Hai bước cạnh nhau trong một hồng cầu)
Trong một hồng cầu, lượng các chất tính bằng mmol/L là: glucose 6-phosphate 0,083; fructose 6-phosphate 0,014; fructose 1,6-bisphosphate 0,031; ATP 1,85; ADP 0,14 [@wikipediaglycolysis2026]. Giá trị chuẩn là +1,67 kJ/mol cho bước 2 và −14,2 kJ/mol cho bước 3. Hãy tìm $Q/K'$ cho cả hai ở 37 °C, khi $RT = 2{,}579$ kJ/mol. Các giá trị chuẩn là cho 25 °C. Trong chương này ta dùng chúng ở 37 °C, và việc ấy làm $\Delta G$ xê dịch một chút.

*Lời giải.* Bước 2, glucose 6-phosphate → fructose 6-phosphate: $Q = 0{,}014/0{,}083 = 0{,}169$ và $K' = e^{-1{,}67/2{,}579} = 0{,}523$. Vậy $Q/K' = 0{,}32$, khoảng một phần ba.

Bước 3, fructose 6-phosphate + ATP → fructose 1,6-bisphosphate + ADP:
$$ Q = \frac{\qty{0.031}{} \times \qty{0.14}{}}{\qty{0.014}{} \times \qty{1.85}{}} = \qty{0.168}{}, \qquad K' = e^{\qty{14.2}{}/\qty{2.579}{}} = 246. $$
Vậy $Q/K' = 0{,}168/246 = 6{,}8 \times 10^{-4}$, khoảng 1/1500.

*Kiểm tra.* Theo @eq:trf-distance, bước 2 có $2{,}579 \times \ln 0{,}32 = -2{,}9$ kJ/mol và bước 3 có −18,8. Hai thương số giống nhau đến hai chữ số. Chỉ các hằng số khác nhau. Vậy riêng $Q$ không nói gì về khoảng cách.
:::

::: figure fig:trf-far-and-near {fig=b2-13-far-and-near width=1}
$Q/K'$ cho mười bước của sự đường phân trong một hồng cầu. Trục đi theo luỹ thừa của mười. Ba bước đứng xa về bên trái, và bảy bước đứng gần 1. Tính từ dữ liệu của `red-cell-steps`.
:::

@fig:trf-far-and-near cho thấy cả mười bước. Bước 1, 3 và 10 ở xa chỗ nghỉ: thương số của chúng phải tăng gấp 1000 lần hoặc hơn. Bảy bước kia đứng gần 1. Bốn bước trong số đó còn đứng hơi cao hơn 1, riêng bước 5 ở 2,5. Với một con đường đang chạy tới, điều đó không thể đúng. Các lượng này do nhiều phòng thí nghiệm đo bằng nhiều phương pháp khác nhau, và có vài lượng ta chưa biết rõ. @lab:trf-far-from-rest hỏi phải nghi ngờ chúng đến mức nào.

## Một bước có dây dắt {#sec:trf-leash}

Khoảng cách ấy có nghĩa gì với dòng chảy? Một enzyme làm việc theo hai chiều cùng một lúc. Ở gần chỗ nghỉ, số phân tử đi ngược gần bằng số phân tử đi tới, và dòng chảy *thực* là phần nhỏ còn lại. Hai tốc độ có một tỉ số cố định. Với một bước chỉ có một lối đơn giản để đi và về, tỉ số ấy là
$$ \frac{\text{tốc độ đi ngược}}{\text{tốc độ đi tới}} = \frac{Q}{K'}. $$ {#eq:trf-one-way-rates}

Nó suy ra từ @eq:trf-distance, và nó cũng đúng cho một dòng chảy đều [@beardqian2007]. Khi ấy phần của tốc độ đi tới còn lại làm dòng chảy thực là $1 - Q/K'$ (@fig:trf-leash-of-a-step).

::: figure fig:trf-leash-of-a-step {fig=b2-13-leash-of-a-step width=1}
Phần của tốc độ đi tới còn lại làm dòng chảy thực, theo $Q/K'$. Bước 3 ở đầu bên trái, bước 4 ở gần chỗ nghỉ. Tính từ quy tắc $1 - Q/K'$.
:::

Hãy lấy bước 4, với $Q/K' = 0{,}91$. Muốn có dòng chảy thực là 10 thì khoảng 111 phân tử đi tới và 101 phân tử quay lại. Bây giờ một sản phẩm của nó tăng thêm một phần mười, và $Q/K'$ thành 1,00. Dòng chảy thực biến mất. Vậy một bước gần chỗ nghỉ bị giữ bằng một sợi dây dắt ngắn: các lượng ở hai bên giữ lấy nó. Thêm enzyme thì cả hai tốc độ cùng tăng, và các lượng chỉ cần xê dịch một chút.

Bước 3 có $Q/K' = 1/1500$. Khi sản phẩm của nó tăng một phần mười, hay gấp đôi, đường quay lại vẫn chẳng đáng kể. Không thứ gì nằm *sau* bước này đẩy nó lùi được. Tốc độ của nó tuỳ vào enzyme: có bao nhiêu enzyme, và enzyme mở đến đâu. Nếu tế bào muốn có một cái van trên con đường, thì đây là chỗ một cái van sẽ có tác dụng.

Đó là một dấu hiệu tốt, nhưng chưa phải là câu trả lời. @sec:trf-measured cho thấy một bước ở xa chỗ nghỉ mà vẫn có ít quyền kiểm soát.

::: figure fig:trf-check-flow {fig=b2-13-check-flow width=1}
Một con đường chia nhánh. Các con số là thông lượng, tính bằng mmol cho mỗi lít và mỗi giờ. Hai con số còn thiếu.
:::

::: check chk:trf-flow
Trạng thái trong @fig:trf-check-flow là trạng thái dừng. (a) Thông lượng nào đi từ B đến D? (b) Mỗi C được cắt thành hai E. Trong một giờ có bao nhiêu mmol E đi ra? (c) Một người bạn nói rằng bước từ B đến C chậm, vì thông lượng của nó nhỏ hơn của bước trước. Bạn trả lời thế nào?
:::
