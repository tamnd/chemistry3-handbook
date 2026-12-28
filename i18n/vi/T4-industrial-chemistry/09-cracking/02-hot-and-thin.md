---
title: Nóng và loãng
source: content/T4-industrial-chemistry/09-cracking/02-hot-and-thin.md
source_hash: 0951a2fd
translator: agent:vi-2026-12
reviewed_by: ""
---

Dây chuyền cho biết ethane (etan) vỡ như thế nào. Nó không cho biết vỡ đến đâu. Ethene (etilen) và hydrogen (hiđro) cũng có thể quay lại thành ethane, và trong khí lạnh chúng quay lại gần như hết. Có hai thứ đẩy phản ứng sang phải, và lò cracking dùng cả hai: nó nóng, và khí của nó loãng.

## Nó đổi chiều ở đâu {#sec:crk-where-it-turns}

Phản ứng cần nhiệt, 136,9 kJ cho mỗi mol ethane. Bù lại, độ hỗn độn tăng lên, vì một phân tử thành hai. Ở nhiệt độ thấp thì nhiệt quyết định, ở nhiệt độ cao thì độ hỗn độn quyết định. Đâu đó ở giữa, phản ứng đổi chiều.

::: example ex:crk-where-it-turns (Nhiệt độ đổi chiều)
*Câu hỏi.* Từ nhiệt độ nào trở lên thì phần lớn ethane ở 1 bar có thể thành ethene? Và khi nào thì ethene đi thêm một bước nữa, đến ethyne (axetilen)?

*Kế hoạch.* Năng lượng Gibbs của phản ứng bằng không ở $T_1 = \Delta H/\Delta S$, nếu ta coi cả hai là hằng số. Nhiệt và entropy ở 25 °C có trong các bảng của dự án.

*Bước thứ nhất.* $\ce{C2H6 -> C2H4 + H2}$ có $\Delta H = 136{,}9$ kJ/mol và $\Delta S = 219{,}6 + 130{,}7 - 229{,}6 = 120{,}6$ J/(K mol). Vậy

$$T_1 = \frac{\qty{136900}{}}{\qty{120.6}{}}\ \text{K} = 1135\ \text{K} = 862\ \text{°C}.$$

*Bước thứ hai.* $\ce{C2H4 -> C2H2 + H2}$ có 174,5 kJ/mol và 112,1 J/(K mol), cho ra 1557 K, tức 1284 °C.

*Như thế đã đủ tốt chưa?* Với bước thứ nhất thì chưa. $\Delta H$ và $\Delta S$ tăng thêm một chút trên đường nóng lên, vì ethene và hydrogen cộng lại nhận nhiều nhiệt hơn ethane. Dùng nhiệt dung trong bảng [@linstrom2026], ở 800 °C chúng là 143,9 kJ/mol và 134,8 J/(K mol), và như vậy được 1067 K, tức 794 °C. Con số đơn giản cao hơn gần 70 độ. Từ đây về sau chúng ta tính với con số tốt hơn.

*Nhìn lại.* Lò cracking làm việc ở khoảng 850 °C. Nhiệt độ ấy cao hơn chỗ đổi chiều thứ nhất và thấp hơn nhiều so với chỗ thứ hai. Vì thế nó làm được nhiều ethene, và chỉ một ít ethyne đi kèm.
:::

Vì thế cái ống phải rực sáng. Nhiệt không chỉ có mặt để làm phản ứng *nhanh*. Dưới 700 °C, phản ứng không thể đi đủ xa, dù chờ bao lâu. Chất xúc tác không giúp được chuyện này. Nó làm con đường ngắn lại và để điểm cuối nguyên chỗ cũ (@sec:cat-same-ends).

## Một thành hai {#sec:crk-thin}

@fig:crk-how-far-ethane-goes cho biết ethane đi được bao xa khi nó có bao nhiêu thời gian cũng được.

::: figure fig:crk-how-far-ethane-goes {fig=t4-09-how-far-ethane-goes width=1 interactive=slide-the-steam}
Phần ethane có thể thành ethene, theo nhiệt độ, ở 2 bar. Đường cong trên có một phân tử hơi nước cho mỗi phân tử ethane. Tính từ các bảng nhiệt và entropy, với ethene và hydrogen là các sản phẩm duy nhất.
:::

Ở 850 °C và 2 bar, phần ấy là 73 phần trăm. Hơi nước không tham gia phản ứng, vậy mà đường cong có hơi nước lại cao hơn. Vì sao?

Hãy nghĩ đến một ethene và một hydrogen có thể quay lại thành ethane. Chúng phải *gặp* nhau. Trong khí đặc chúng gặp nhau luôn, trong khí loãng thì hiếm khi. Còn ethane chẳng cần ai để vỡ. Vì thế khí loãng vỡ nhiều hơn và ghép lại ít hơn (@fig:crk-thin-gas-breaks-better).

::: figure fig:crk-thin-gas-breaks-better {fig=t4-09-thin-gas-breaks-better width=1}
Mười hai phân tử ethane ở 850 °C: trong một hộp nhỏ, trong một hộp to gấp bốn, và trong chính hộp to ấy nhưng được làm đầy bằng hơi nước. Số phân tử đã vỡ được tính cho trạng thái cân bằng và làm tròn đến phân tử nguyên. Với ethene và hydrogen, hơi nước chẳng khác gì chỗ trống.
:::

Có hai cách làm một chất khí loãng ra. Có thể làm việc ở áp suất thấp. Hoặc có thể làm đầy nó bằng một thứ không phản ứng. Nếu áp suất thấp hơn áp suất của không khí thì qua mỗi chỗ hở, không khí sẽ bị hút vào một cái ống nóng đỏ chứa đầy nhiên liệu, và không ai muốn thế. Vì vậy nhà máy làm đầy bằng hơi nước. Trong thiết bị làm mát, hơi nước thành nước lỏng, và nước lỏng thì dễ lấy ra. Với cân bằng, nitơ cũng làm được việc như vậy, nhưng sau đó lại phải có người lấy nitơ ra.

::: example ex:crk-steam (Hơi nước giúp được bao nhiêu?)
*Câu hỏi.* Ở 850 °C hằng số cân bằng là $K = 2{,}24$, với áp suất tính bằng bar. Ở 2 bar ethane đi được bao xa, khi không có hơi nước và khi có một phân tử hơi nước cho mỗi ethane?

*Kế hoạch.* Bắt đầu với 1 mol ethane và $n$ mol hơi nước. Khi phần $x$ đã phản ứng, có $1 - x$ ethane, $x$ ethene, $x$ hydrogen và $n$ hơi nước, cộng lại là $1 + x + n$. Áp suất của mỗi khí là phần của nó trong áp suất tổng $P$. Vậy

$$ K = \frac{x^2}{(1 - x)(1 + x + n)}\cdot\frac{P}{1\ \text{bar}}. $$ {#eq:crk-steam}

*Không có hơi nước.* Với $n = 0$, hai dấu ngoặc cho $1 - x^2$. Khi đó $x^2 = K/(K + 2) = 2{,}24/4{,}24 = 0{,}528$, và $x = 0{,}73$.

*Có một phân tử hơi nước.* Với $n = 1$ ta được $4{,}24\,x^2 + 2{,}24\,x - 4{,}48 = 0$. Nghiệm dương là $x = 0{,}80$.

*Nhìn lại.* Được thêm bảy trong một trăm phân tử. Trông có vẻ ít, nhưng một nhà máy lớn sẽ phải đưa bảy phân tử ấy đi thêm một vòng và đun nóng chúng lần nữa. Ở 700 °C, hơi nước nâng phần này từ 31 lên 39 phần trăm, tức là thêm một phần tư.
:::

Nhà máy thật không dùng cùng một lượng hơi nước cho mọi nguyên liệu. Với ethane, họ dùng khoảng 0,3 kg hơi nước cho mỗi kilôgam, tức là nửa phân tử cho mỗi phân tử. Với dầu nặng thì đến 3 kg [@doeethylene2000]. Cân bằng của ethane không giải thích được điều đó. Hơi nước có mặt còn vì một lí do thứ hai, và lí do ấy là muội.

> **Hơi nước làm gì, và không làm gì.** Nó làm loãng khí. Nó mang nhiệt theo. Và nó làm muội trên thành ống chậm lại, vì hơi nước nóng ăn mất một phần carbon: $\ce{C + H2O -> CO + H2}$. Chất khí sinh ra ở đó là carbon monoxide (cacbon oxit). Không ai nhìn thấy hay ngửi thấy nó, và nó giết người. Nhà nào có đốt thứ gì thì nên có một máy báo khí này [@epaco2026].

## Ga cuối của đường tàu {#sec:crk-end-of-the-line}

Vậy 73 phần trăm có phải là lời cuối cùng không? Với @fig:crk-how-far-ethane-goes, chúng ta chỉ cho phép hai sản phẩm là ethene và hydrogen. Nhưng các nguyên tử còn có thể làm việc khác. Ethene có thể tan rã thành các đơn chất của nó:

$$\ce{C2H4(g) -> 2 C(s) + 2 H2(g)}.$$

Phản ứng này *toả ra* 52,3 kJ/mol, và sau đó độ hỗn độn lớn hơn. Cả hai điều cùng chỉ về một phía. Vì thế phản ứng này đi xuống dốc ở mọi nhiệt độ, trong ống nóng và cả trong một bình thép lạnh.

> **Thung lũng sâu nhất.** Ở 850 °C và 1 bar, ethene cùng với hydrogen nằm cao xấp xỉ bằng ethane đã sinh ra chúng. Carbon cùng với hydrogen nằm thấp hơn khoảng 110 kJ/mol. Cả hai đều được tính với nhiệt và entropy ở 25 °C. Nếu cân bằng được nói lời cuối cùng thì lò cracking sẽ làm ra muội và hydrogen, và không gì khác.

Thế thì vì sao vẫn có ethene? Vì con đường đến muội đi rất chậm. Trong bình lạnh nó chậm đến nỗi không ai thấy nó bao giờ. Trong ống nó chậm *được một phần tư giây*. Mục sau sẽ bấm đồng hồ.

::: check chk:hot-and-thin
1. Để có nhiều ethene hơn từ ethane, bạn chọn áp suất cao hơn hay thấp hơn? Hãy nói vì sao, dùng chữ "gặp".
2. Hơi nước không có mặt trong phương trình. Làm sao nó dời được cân bằng?
3. Một người bạn có một chất xúc tác làm phản ứng nhanh gấp một nghìn lần ở 500 °C. Hãy đọc @fig:crk-how-far-ethane-goes. Bạn ấy có được nhiều ethene không?
4. Ethane ở 850 °C và 1 bar, không có hơi nước: phần này lớn hơn hay nhỏ hơn 73 phần trăm?
:::
