---
title: Một mặt và các nhát cắt
source: content/F1-mathematics-for-chemists/06-many-variables/01-a-surface-and-its-cuts.md
source_hash: cec9acdb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy để nước lại một lúc và lấy một chất khí. Chất khí thì có công thức, và ta có thể dùng công thức ấy để thử từng bước.

Một mol khí lí tưởng bị nhốt trong một xi lanh. Xi lanh có bộ phận đun nóng ở dưới và pit-tông ở trên, nên bạn có hai tay điều khiển. Bằng bộ phận đun, bạn đặt nhiệt độ $T$. Bằng pit-tông, bạn đặt thể tích $V$. Áp suất đi theo cả hai:

$$ p = \frac{nRT}{V}. $$ {#eq:var-gas}

Ở đây $n$ là một mol và vẫn cứ là một mol, vì không có gì vào hay ra. Hai đại lượng còn lại thì tự do. Đây là áp suất tính bằng bar ở chín vị trí của hai tay điều khiển:

| Thể tích | 290 K | 300 K | 310 K |
| --- | --- | --- | --- |
| 18 L | 1,340 | 1,386 | 1,432 |
| 20 L | 1,206 | 1,247 | 1,289 |
| 22 L | 1,096 | 1,134 | 1,172 |

Áp suất thay đổi nhanh đến đâu? Bạn không trả lời được cho cả cái bảng. Nhưng hãy đi dọc một *hàng*. Trong hàng giữa, cột nào thể tích cũng là 20 L. Áp suất tăng từ 1,206 lên 1,289 bar trong khi nhiệt độ tăng 20 K, và thế là 4,15 mbar/K. Bây giờ hãy đi xuống theo một *cột*. Trong cột giữa, hàng nào nhiệt độ cũng là 300 K. Áp suất giảm từ 1,386 xuống 1,134 bar trong khi thể tích tăng 4 L, và thế là −63 mbar/L.

Trong một hàng, và trong một cột, cái bảng là một bảng bình thường của Chương 4. Bạn đã tìm được hai độ dốc của cùng một chất khí ở cùng một trạng thái. Chúng không mâu thuẫn với nhau. Chúng còn không có cùng đơn vị nữa kia.

## Một độ cao trên bản đồ {#sec:var-surface}

Một đại lượng có một đầu vào là một đường cong trên một đường thẳng. Một đại lượng có hai đầu vào cần nhiều chỗ hơn. Hãy trải một tấm bản đồ lên bàn, với nhiệt độ dọc theo một cạnh và thể tích dọc theo cạnh kia. Mỗi điểm của bản đồ là một trạng thái của khí. Trên mỗi điểm, hãy cắm một cái ghim, áp suất càng lớn thì ghim càng dài. Đầu của tất cả các ghim gộp lại thành một [mặt]{.idx}, như trong @fig:var-surface.

::: figure fig:var-surface {fig=f1-06-surface width=0.85}
Áp suất của một mol khí lí tưởng trên bản đồ của nhiệt độ và thể tích. Cái ghim nét đứt đứng ở 300 K và 20 L. Hãy nhìn dọc theo các cạnh: ở góc nào khí đẩy mạnh nhất?
:::

Mặt đất cao dần về một góc, nơi khí nóng và có ít chỗ. Nó thấp ở nơi khí lạnh và có nhiều chỗ. Mọi điều mà @eq:var-gas nói đều nằm trong một hình này. Nhưng hãy thử đọc áp suất ở 350 K và 15 L trên hình. Khó lắm, vì tờ giấy thì phẳng. Vậy ta làm với mặt này điều mà nhà địa chất làm với một quả đồi. Ta cắt nó ra rồi nhìn vào vết cắt.

## Giữ một, dời một {#sec:var-hold-one}

Hãy hình dung một con dao đi thẳng đứng từ trên xuống qua mặt ấy, dọc theo đường có thể tích 20 L. Mép trên của vết cắt là một đường cong, và dọc theo nó chỉ có nhiệt độ thay đổi. Nhát cắt thứ hai chạy dọc theo đường 300 K. Trên mép của nó chỉ có thể tích thay đổi. @fig:var-two-cuts có cả hai, và @fig:var-cuts-flat trải chúng phẳng ra trên trang giấy.

::: figure fig:var-two-cuts {fig=f1-06-two-cuts width=0.85 interactive=gas-surface}
Mặt áp suất với hai nhát cắt. Dọc theo mép nâu đỏ, thể tích được giữ ở 20 L. Dọc theo mép xanh lá, nhiệt độ được giữ ở 300 K. Hai mép gặp nhau ở trạng thái mà ta đã bắt đầu.
:::

::: figure fig:var-cuts-flat {fig=f1-06-cuts-flat width=1}
Hai mép ấy, vẽ thành những đường cong có một đầu vào. Trái: áp suất theo nhiệt độ ở 20 L là một đường thẳng. Phải: áp suất theo thể tích ở 300 K là một đường cong, và đường nét đứt là tiếp tuyến của nó ở 20 L.
:::

Độ dốc của một mép như thế có tên riêng và kí hiệu riêng.

::: definition def:var-partial (Đạo hàm riêng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho một đại lượng $f$ phụ thuộc vào hai đầu vào $x$ và $y$. Hãy giữ $y$ ở một giá trị. Khi đó $f$ phụ thuộc vào $x$ theo kiểu của Chương 4, và độ dốc của đường cong này là **đạo hàm riêng** của $f$ theo $x$ khi $y$ không đổi. Người ta viết
$$ \left(\frac{\partial f}{\partial x}\right)_y. $$ {#eq:var-partial}
:::

Chữ $\partial$ tròn là một chữ d nhắc bạn: còn một đầu vào nữa, và có ai đó đang giữ nó. @fig:var-how-to-read gọi tên bốn phần của kí hiệu. Dấu ngoặc và chữ cái nhỏ không phải để trang trí. Thiếu chúng thì không ai biết bạn muốn nói cái chai hay cái cốc.

::: figure fig:var-how-to-read {fig=f1-06-how-to-read width=0.8}
Cách đọc kí hiệu. Hãy đọc là "đạo hàm riêng của p theo T khi V không đổi".
:::

Bạn không cần quy tắc mới nào để tính một độ dốc như thế. Chừng nào bạn còn giữ một chữ cái thì nó là một con số như mọi con số khác. Vậy hãy xử lí nó như số 5 trong $5x$ hoặc trong $5/x$.

::: example ex:var-gas (Hai độ dốc của một chất khí)
Một mol khí lí tưởng ở 300 K và có 20,0 L. Hãy tìm hai đạo hàm riêng của áp suất.

*Giữ V.* Trong $p = nRT/V$, hệ số $nR/V$ không thay đổi. Vậy $p$ là một con số nhân với $T$, và độ dốc là con số ấy:
<!-- chb:allow U008 the constant in litre and bar, for a sum by hand -->
$$ \left(\frac{\partial p}{\partial T}\right)_V = \frac{nR}{V} = \frac{\qty{1}{mol} \times \qty{0.08314}{L.bar/(K.mol)}}{\qty{20.0}{L}} = \qty{0.00416}{bar/K}. $$
*Giữ T.* Bây giờ $nRT$ là con số, và $1/V$ có độ dốc $-1/V^2$:
$$ \left(\frac{\partial p}{\partial V}\right)_T = -\frac{nRT}{V^2} = -\frac{p}{V} = -\frac{\qty{1.247}{bar}}{\qty{20.0}{L}} = \qty{-0.0624}{bar/L}. $$
Thêm một kelvin thì tăng 4,16 mbar. Thêm một lít thì bớt 62,4 mbar.
:::

Hãy so sánh với cái bảng. Mép của nhát cắt thứ nhất là một đường thẳng, nên hàng phải cho cùng độ dốc, và đúng thế. Nó cho 4,15 mbar/K chỉ vì các áp suất trong bảng đã được làm tròn đến 1 mbar. Cột thì cho −63 mbar/L chứ không phải −62,4. Bước 4 L là một cát tuyến, mà đường này cong. Bạn đã biết sai số ấy từ @sec:the-slope-at-a-point, và bước càng nhỏ thì nó càng nhỏ.

## Chất khí làm gì {#sec:var-gas-does}

Đằng sau hai độ dốc là hai thí nghiệm. @fig:var-gas-three-views vẽ chúng, với những bước đủ lớn để nhìn thấy.

::: figure fig:var-gas-three-views {fig=f1-06-gas-three-views width=1}
Cùng một chất khí, đi từ trạng thái ở giữa theo hai cách. (b) Mũi tên cho thấy một hạt đi được bao xa trong cùng một khoảng thời gian ngắn. Bốn hạt thay mặt cho tất cả, và chúng được vẽ lớn hơn nhiều so với thật. (c) Hai độ dốc ở trạng thái ở giữa.
:::

Trong thí nghiệm thứ nhất, pit-tông bị khoá và khí được đun nóng. Các hạt vẫn có chừng ấy chỗ, nhưng chúng nhanh hơn. Chúng đập vào thành thường xuyên hơn, và mỗi cú đập mạnh hơn. Vì thế áp suất tăng. Trong thí nghiệm thứ hai, nhiệt độ được giữ nguyên và pit-tông đi lên. Các hạt vẫn nhanh như trước, và mỗi cú đập vẫn mạnh như trước. Nhưng đường từ thành này sang thành kia dài hơn, nên các cú đập thưa hơn, và áp suất giảm.

Nếu làm cả hai cùng một lúc, bạn sẽ thấy áp suất thay đổi thế nào đó, và không nói được bao nhiêu là do tốc độ, bao nhiêu là do chỗ rộng. Vì thế các nhà hoá học giữ một thứ lại. Đó cũng là sự cẩn thận của một thí nghiệm công bằng: đổi một thứ, và giữ nguyên phần còn lại.

## Bản đồ của những áp suất bằng nhau {#sec:var-contour}

Còn một cách khác để đưa một mặt xuống tờ giấy. Bản đồ cho người leo núi không vẽ ngọn núi nhìn từ bên cạnh. Nó có những đường, và dọc theo mỗi đường thì độ cao như nhau. Hãy làm thế với áp suất. Trong @eq:var-gas, hãy đặt $p$ bằng 1,25 bar rồi hỏi mọi cặp $T$ và $V$ ứng với nó:
$$ V = \frac{nR}{p}\,T. $$
Đó là một đường thẳng trên bản đồ. Mỗi áp suất có đường của mình, như trong @fig:var-contour-map.

::: figure fig:var-contour-map {fig=f1-06-contour-map width=0.85}
Mặt áp suất nhìn từ trên xuống. Dọc theo mỗi đường, áp suất như nhau, và từ đường này sang đường kế tiếp nó thay đổi 0,25 bar. Ba mũi tên rời trạng thái 300 K và 20 L, và trên mỗi mũi tên có một thứ khác được giữ nguyên.
:::

Ở nơi các đường nằm sát nhau thì mặt đất dốc: một bước ngắn đã đưa bạn sang đường bên cạnh. Đó là ở phía dưới, nơi khí có ít chỗ. Và bạn thấy một cách đi thứ ba. Nếu bạn đi *dọc theo* một đường thì không giữ nhiệt độ, cũng không giữ thể tích. Bạn giữ áp suất. Điều này xảy ra trong một xi lanh có pit-tông thả lỏng ở ngoài trời, khi nắng làm nó ấm lên. Độ dốc trên đường này có kí hiệu riêng,
$$ \left(\frac{\partial V}{\partial T}\right)_p = \frac{nR}{p} = \frac{V}{T} = \frac{\qty{20.0}{L}}{\qty{300}{K}} = \qty{0.0667}{L/K}, $$
và nó nói rằng cứ thêm một kelvin thì khí lớn thêm 67 mL.

::: remark rem:var-not-written (Điều được giữ mà không viết ra)
Trong tất cả những điều trên, lượng $n$ cũng được giữ nguyên. Nhiều cuốn sách không viết nó ra, vì xi lanh kín. Khi có chất đi vào hay đi ra thì phải viết: $\left(\frac{\partial p}{\partial T}\right)_{V,n}$. Nếu ngờ ngợ, hãy viết ra mọi chữ cái mà bạn giữ.
:::

Với nước trong một cái chai thép, không có công thức ngắn nào như @eq:var-gas. Điều đó không sao. Đã có các bảng số, và một bảng thì đọc được dọc theo hàng và dọc theo cột. Đạo hàm riêng chỉ cần có thế.

::: check chk:a-surface-and-its-cuts
1. Hãy lấy bảng chín áp suất. Độ dốc trung bình dọc theo hàng cuối cùng là bao nhiêu, và cái gì được giữ nguyên ở đó?
2. Còn đi xuống theo cột cuối cùng thì sao? Vì sao độ lớn của nó lớn hơn ở cột giữa?
3. Từ $V = nRT/p$, hãy tìm $\left(\frac{\partial V}{\partial p}\right)_T$ cho khí lí tưởng. Nó có dấu gì, và dấu ấy nói gì về chất khí?
4. Một chất khí được làm ấm trong bình thép, một chất khí khác trong quả bóng mềm. Trong mỗi trường hợp, bạn thấy độ dốc nào?
5. Một bản báo cáo viết: "Độ dốc của áp suất theo nhiệt độ của nước là 7 bar mỗi kelvin." Còn thiếu điều gì?
:::

Mỗi độ dốc này dời một tay điều khiển và giữ tay kia. Những biến đổi thật ít khi chiều ta như thế. Nắng làm ấm khí, và cùng lúc ấy pit-tông nhường chỗ. Khi đó áp suất làm gì?
