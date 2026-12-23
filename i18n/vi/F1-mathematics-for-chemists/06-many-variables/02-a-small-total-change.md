---
title: Một biến thiên nhỏ toàn phần
source: content/F1-mathematics-for-chemists/06-many-variables/02-a-small-total-change.md
source_hash: ca2a08b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Chất khí ở 300 K và có 20 L. Bây giờ nó ấm thêm 5 K, và cùng lúc ấy pit-tông cho nó thêm 1 L. Nóng lên thì áp suất tăng. Rộng ra thì áp suất giảm. Bên nào thắng?

Bạn đã có cả hai độ dốc từ @ex:var-gas, vậy hãy tách một bước thành hai. Trước hết, khí ấm lên trong khi pit-tông bị khoá. Sau đó, pit-tông di chuyển trong khi nhiệt độ được giữ nguyên:

| Bước | Giữ | Độ biến thiên của áp suất |
| --- | --- | --- |
| thêm 5 K | $V$ | $\qty{4.16}{mbar/K} \times \qty{5}{K} = \qty{+20.8}{mbar}$ |
| thêm 1 L | $T$ | $\qty{-62.4}{mbar/L} \times \qty{1}{L} = \qty{-62.4}{mbar}$ |
| cả hai | | $\qty{-41.6}{mbar}$ |

Một lít kia thắng. Nhưng có ai bảo chất khí làm xong việc này rồi mới làm việc kia đâu. Điều đó có quan trọng không? @fig:var-two-steps vẽ hai bước trên mặt áp suất. Chúng là hai cạnh của một viên gạch lát nhỏ, và độ biến thiên từ A đến C là hiệu của hai độ cao. Bạn có thể đi qua góc B, hoặc qua góc kia, hoặc đi chéo thẳng qua. Độ cao ở C vẫn thế.

::: figure fig:var-two-steps {fig=f1-06-two-steps width=0.85}
Từ A đến C trong hai bước. Dọc theo các đường nâu đỏ, thể tích được giữ nguyên; dọc theo các đường xanh lá, nhiệt độ được giữ nguyên. Đường nét đứt đi hai bước theo thứ tự ngược lại. Các bước được vẽ dài gấp mười và gấp năm lần so với trong bài.
:::

## Tổng ấy tốt đến đâu? {#sec:var-tile}

Với một chất khí thì ta thử được, vì ta có công thức. Ở 305 K và 21 L, công thức cho 1,2076 bar, ít hơn lúc đầu 39,6 mbar. Tổng của hai bước lại cho 41,6. Thế là thừa 5 phần trăm.

Lí do là một chút gian dối nho nhỏ. Ta đã lấy cả hai độ dốc ở A. Nhưng bước thứ hai bắt đầu từ B, nơi khí ấm hơn và mặt dốc hơn một chút, và trên đường đi thì mặt cũng cong đi. Tổng của ta không đi trên mặt. Nó đi trên một viên gạch phẳng chạm vào mặt ở A rồi cứ thế đi thẳng. Bây giờ hãy làm cả hai bước nhỏ đi:

| Bước | Trên viên gạch phẳng | Trên mặt | Thừa |
| --- | --- | --- | --- |
| 5 K và 1 L | −41,57 mbar | −39,59 mbar | 5 % |
| 0,5 K và 0,1 L | −4,157 mbar | −4,137 mbar | 0,5 % |
| 0,05 K và 0,01 L | −0,41572 mbar | −0,41552 mbar | 0,05 % |

Bước nhỏ đi mười lần thì sai số, tính theo phần trăm, cũng nhỏ đi mười lần. Nhìn qua kính lúp, một mảnh nhỏ của một mặt cong là phẳng, như trong @fig:var-tile-error. Đó cũng là điều bạn đã thấy với một đường cong và tiếp tuyến của nó ở @sec:the-slope-at-a-point.

::: figure fig:var-tile-error {fig=f1-06-tile-error width=1 interactive=flat-tile}
Mặt áp suất và viên gạch phẳng chạm vào nó ở 300 K và 20 L. (a) Một bước lớn: ở góc xa, viên gạch nằm thấp quá 69 mbar. (b) Một bước nhỏ hơn mười lần, nhìn qua kính mạnh hơn mười lần: khoảng hở là 1,0 mbar.
:::

Vậy ở giới hạn thì quy tắc này chính xác. Ta viết nó bằng d thay cho Δ, để nói rằng các bước nhỏ đến mức nào cũng được.

::: derivation der:var-total (Biến thiên toàn phần) {lean="none: đó là mệnh đề nói rằng một hàm trơn có một xấp xỉ tuyến tính, và thư viện Mathlib đã có nó"}
1. Trong bước thứ nhất chỉ có $T$ di chuyển. Theo ý nghĩa của độ dốc, áp suất thay đổi $\left(\frac{\partial p}{\partial T}\right)_V \Delta T$, sai kém một lượng nhỏ đi nhanh hơn $\Delta T$.
2. Trong bước thứ hai chỉ có $V$ di chuyển, và độ dốc là độ dốc ở B. Nó khác độ dốc ở A một lượng tỉ lệ với $\Delta T$, nếu mặt không có góc gãy. Vậy khi dùng độ dốc ở A, sai số của ta tỉ lệ với $\Delta T \times \Delta V$. Đó là tích của hai số nhỏ.
3. Hãy cho cả hai bước cùng nhỏ dần. Các sai số giảm theo bình phương của bước, còn hai phần của tổng chỉ giảm theo chính bước ấy. Còn lại là
$$ \mathrm{d}p = \left(\frac{\partial p}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial p}{\partial V}\right)_T \mathrm{d}V. $$ {#eq:var-total}
:::

Đây gọi là [vi phân toàn phần]{.idx} của áp suất. Hãy đọc to lên: độ biến thiên của áp suất là phần do nhiệt độ cộng với phần do thể tích. Mỗi phần là một độ dốc nhân với một bước, và mỗi độ dốc giữ nguyên cái mà phần kia làm di chuyển. Có đầu vào thứ ba thì có phần thứ ba. Nếu có người cho thêm khí vào, $\left(\frac{\partial p}{\partial n}\right)_{T,V}\mathrm{d}n$ cũng vào tổng.

## Ba độ dốc thành một vòng {#sec:var-cyclic}

Quy tắc này không chỉ biết cộng. Nếu ta đã biết trước đáp số thì sao? Trên một đường có áp suất như nhau, $\mathrm{d}p$ bằng không. Khi đó hai phần của @eq:var-total triệt tiêu nhau, và điều này nối các độ dốc lại với nhau.

::: derivation der:var-cyclic (Độ dốc thứ ba từ hai độ dốc kia)
1. Hãy đi dọc theo một đường có áp suất như nhau. Ở đó $\mathrm{d}p = 0$, nên
$$ 0 = \left(\frac{\partial p}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial p}{\partial V}\right)_T \mathrm{d}V. $$
2. Trên đường này, thương $\mathrm{d}V/\mathrm{d}T$ có áp suất được giữ nguyên. Nó là độ dốc thứ ba:
$$ \left(\frac{\partial V}{\partial T}\right)_p = -\frac{\left(\frac{\partial p}{\partial T}\right)_V}{\left(\frac{\partial p}{\partial V}\right)_T}. $$ {#eq:var-third-slope}
3. Hãy lật ngược độ dốc dưới vạch phân số, vì $\left(\frac{\partial V}{\partial p}\right)_T$ bằng một chia cho $\left(\frac{\partial p}{\partial V}\right)_T$: cả hai thuộc cùng một đường cong, với $T$ được giữ nguyên. Chuyển tất cả về một vế:
$$ \left(\frac{\partial p}{\partial T}\right)_V \left(\frac{\partial T}{\partial V}\right)_p \left(\frac{\partial V}{\partial p}\right)_T = -1. $$ {#eq:var-cyclic}
:::

::: lean der:var-cyclic
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:var-third-slope và @eq:var-cyclic cho mọi mặt có biến thiên toàn phần tại điểm đang xét. Với công thức thứ nhất, độ dốc theo thể tích phải khác không. Các đường có áp suất như nhau và có nhiệt độ như nhau được đưa vào như những đường cong có độ dốc. Mặt của một chất thật có trơn hay không là kết quả của các phép đo, và ở nơi một chất lỏng sôi thì nó có góc gãy.
:::

@fig:var-three-slopes có các con số cho chất khí của ta. Hãy thử @eq:var-third-slope với chúng. Âm 4,157 mbar/K chia cho −62,36 mbar/L là 0,0667 L/K, đúng con số mà ta đã đọc từ đường trên bản đồ ở @sec:var-contour.

@eq:var-cyclic trông như một lỗi in. Chẳng phải $\partial p$, $\partial T$ và $\partial V$ giản ước hết, để lại +1 hay sao? Nếu chúng là những con số thì đúng thế. Nhưng $\partial p$ của độ dốc thứ nhất thuộc về một bước giữ nguyên thể tích, còn $\partial p$ của độ dốc cuối thuộc về một bước giữ nguyên nhiệt độ. Đó là hai độ biến thiên khác nhau. Dấu trừ có một lí do rất giản dị ở chất khí. Nóng lên thì áp suất tăng, rộng ra thì áp suất giảm. Vậy muốn giữ áp suất, thể tích phải *tăng* theo nhiệt độ. Ít nhất một trong ba độ dốc phải âm, và với chất khí thì đó là độ dốc của $V$ theo $p$.

::: figure fig:var-three-slopes {fig=f1-06-three-slopes width=0.85}
Ba độ dốc của một mol khí ở 300 K và 20 L, xếp thành một vòng. Mỗi mũi tên đi từ đầu vào đến đầu ra, và màu của nó cho biết cái gì được giữ nguyên. Hãy nhân ba con số lại.
:::

## Hai con số cho nước {#sec:var-alpha-kappa}

Bây giờ hãy trở lại với cái chai. Nước không có công thức ngắn, nhưng có các bảng số, và hai độ dốc là đủ. Trong cốc hở, nước nở ra bao nhiêu khi ấm lên? Và khi bị ép, nó co lại bao nhiêu? Cả hai đều là độ biến thiên của một thể tích. Cốc lớn thì nở nhiều hơn cốc nhỏ, nên các nhà hoá học chia cho thể tích và được những con số thuộc về chính nước:

$$ \alpha_V = \frac{1}{V}\left(\frac{\partial V}{\partial T}\right)_p, \qquad \kappa_T = -\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_T. $$ {#eq:var-alpha-kappa}

Số thứ nhất là [hệ số nở nhiệt]{.idx}, tức là tỉ lệ thể tích tăng thêm ứng với mỗi kelvin. Số thứ hai là [hệ số nén]{.idx}, tức là tỉ lệ thể tích co lại ứng với mỗi bar. Dấu trừ có mặt để nó thành số dương.

Các bảng ghi khối lượng riêng. Một lít nước giữ nguyên khối lượng của mình, nên khối lượng riêng giảm đi tỉ lệ bao nhiêu thì thể tích tăng thêm đúng tỉ lệ nhỏ ấy. @fig:var-water-tables có năm số liệu mà ta cần [@nistfluid2026].

::: figure fig:var-water-tables {fig=f1-06-water-tables width=1}
Năm khối lượng riêng của nước. Bên trái, áp suất được giữ nguyên; bên phải, nhiệt độ được giữ nguyên. Hãy chia mỗi độ biến thiên cho bước của nó và cho khối lượng riêng ở 25 °C, và bạn có hai con số.
:::

Ấm thêm một kelvin thì nước lớn thêm 257 phần triệu. Ép thêm một bar thì nó nhỏ đi 45 phần triệu. Hãy nhìn hai con số ấy. Phải gần sáu bar mới bù lại được một kelvin.

::: example ex:var-bottle (Lời giải cho cái chai đầy)
Cái chai đầy, nó kín, và ta coi như thép hoàn toàn cứng. Vậy thể tích của nước không thay đổi được, $\mathrm{d}V = 0$. Hãy viết biến thiên toàn phần của $V$, với $T$ và $p$ là đầu vào:
$$ 0 = \mathrm{d}V = \alpha_V V\,\mathrm{d}T - \kappa_T V\,\mathrm{d}p. $$
Thể tích giản ước. Cái chai lớn hay nhỏ không quan trọng:
$$ \left(\frac{\partial p}{\partial T}\right)_V = \frac{\alpha_V}{\kappa_T} = \frac{\qty{2.57e-4}{K^{-1}}}{\qty{4.52e-5}{bar^{-1}}} = \qty{5.7}{bar/K}. $$ {#eq:var-bottle}
:::

@fig:var-water-two-steps nói cùng điều ấy mà không cần công thức. Trước hết hãy để nước nở ra, như trong một cái cốc hở. Rồi ép nó về thể tích cũ. Áp suất cần cho việc này chính là áp suất trong cái chai.

::: figure fig:var-water-two-steps {fig=f1-06-water-two-steps width=1}
Một lít nước trong hai bước. Phần 3,0 mL được vẽ lớn hơn nhiều so với thật. Trong cái chai kín, cả hai bước xảy ra cùng một lúc.
:::

## Có đúng không? {#sec:var-bottle-test}

Ta đã dùng năm số liệu, và không số nào trong đó được đo khi giữ nguyên thể tích. Bộ bảng số ấy cũng có một trang mà ở đó thể tích *được* giữ nguyên. Trên trang ấy, nước luôn có 997,048 kg/m³, dù nhiệt độ là bao nhiêu. Từ 25 đến 30 °C, áp suất ở đó tăng 6,3 bar/K, và từ 30 đến 35 °C tăng 7,5 bar/K. Vậy ở đúng 25 °C, độ dốc phải nhỏ hơn 6,3 một chút. Nếu nó tăng đều thì nó là 5,7. Đó là con số của ta, từ những số liệu khác.

Nhưng độ dốc ở 25 °C chỉ tốt cho một bước nhỏ. Mười kelvin thì không nhỏ. @fig:var-isochore cho thấy đường thẳng tụt lại ra sao: nếu cứ 5,7 bar/K suốt chặng đường thì ở 35 °C phải là 58 bar, còn bảng thì có 70.

::: figure fig:var-isochore {fig=f1-06-isochore width=0.85}
Áp suất của nước không nở ra được, theo các bảng của NIST. Đường nét đứt bắt đầu với độ dốc của @ex:var-bottle và giữ nguyên độ dốc ấy.
:::

Trên đường đi, cái gì đã thay đổi? Chủ yếu là $\alpha_V$. Ở 35 °C nó là $\qty{3.46e-4}{K^{-1}}$, hơn ở 25 °C một phần ba, vì nước ấm nở nhanh hơn nước mát. Hãy lấy $\alpha_V$ trong bảng ở từng độ rồi cộng mười bước nhỏ lại. Khi đó bạn được 68 bar. Phần còn lại là do $\kappa_T$, vốn cũng thay đổi một chút.

Một cái chai thật không cứng đến mức tuyệt đối. Thép cũng nở ra khi ấm lên, và áp suất kéo giãn nó, nên rốt cuộc nước cũng có được một phần chỗ của mình, và áp suất thấp hơn một ít. Chai thuỷ tinh thì không giãn được bao nhiêu trước khi vỡ.

## Vì sao có một bọt khí ở cổ chai {#sec:var-bubble}

Hãy nhìn một chai nước trong cửa hàng. Nó không bao giờ đầy đến nắp, và @fig:var-bubble-saves cho thấy để làm gì. Giả sử trong chai có 970 mL nước và 30 mL không khí, ở 1 bar và 25 °C. Ở 35 °C, nước cần thêm 2,9 mL. Nó lấy chỗ của không khí, và bây giờ không khí còn 27 mL. Không khí ấm hơn và có ít chỗ hơn, nên áp suất của nó là
$$ \qty{1}{bar} \times \frac{\qty{30}{mL}}{\qty{27.06}{mL}} \times \frac{\qty{308}{K}}{\qty{298}{K}} = \qty{1.15}{bar}. $$

Một bọt khí 30 mL biến 70 bar thành 1,15 bar. Không khí co lại dễ hơn nước trên hai mươi nghìn lần, vì ở 1 bar, cứ thêm một phần trăm bar thì chất khí co đi cả một phần trăm thể tích.

::: figure fig:var-bubble-saves {fig=f1-06-bubble-saves width=1}
Hai cái chai ở 35 °C. Một ít không khí ở cổ chai nhường cho nước chỗ mà nước cần. Bậc của mực nước được vẽ lớn hơn thật. Ở đây ta bỏ qua lượng nhỏ hơi nước và phần không khí tan vào nước.
:::

::: check chk:a-small-total-change
1. Từ 300 K và 20 L, hãy tính biến thiên toàn phần của áp suất khi thêm 2 K và bớt 0,5 L. Hai phần giúp nhau hay chống nhau?
2. Thể tích phải tăng bao nhiêu để thêm 5 K mà áp suất vẫn như cũ? Hãy tìm bằng @eq:var-third-slope, rồi tìm bằng $V/T$.
3. Trong bảng ở @sec:var-tile, sai số giảm từ 5 xuống 0,5 phần trăm khi bước nhỏ đi mười lần. Tính bằng mbar thì nó nhỏ đi bao nhiêu lần?
4. Một chất lỏng có $\alpha_V = \qty{1.0e-3}{K^{-1}}$ và $\kappa_T = \qty{1.0e-4}{bar^{-1}}$. Trong một bình thép đầy, mỗi kelvin ứng với bao nhiêu bar? Nó nguy hiểm hơn hay kém nước?
5. Một bọt khí nhỏ hơn có 5 mL không khí trong 1 L. Hãy ước lượng phần còn lại của nó ở 35 °C, và áp suất.
:::

Ta đã đi từ A đến C qua góc này hoặc qua góc kia, và áp suất ở C không để ý đến điều đó. Điều ấy tự nhiên đến mức ta chỉ nói nó trong một câu. Nhưng hãy hỏi cũng chất khí ấy xem nó đã thực hiện bao nhiêu *công* trên hai đường, và bạn được hai câu trả lời. Nhìn vào một công thức, làm sao biết mình đang có loại đại lượng nào?
