---
title: Một phép đếm đầy đủ
source: content/P4-chemical-kinetics/08-over-the-pass/05-one-full-count.md
source_hash: 7a735c02
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử hydrogen gặp một phân tử hydrogen. Nó lấy đi một trong hai nguyên tử thường xuyên đến đâu? Bây giờ chúng ta đi hết con đường từ tấm bản đồ đến một con số mà một cái bình có thể kiểm tra. Không có gì được khớp cho vừa. Tất cả những gì đưa vào là độ cao của con đèo, hình dạng của nó, và khối lượng của một nguyên tử.

## Ngưỡng {#sec:pas-threshold}

Trước hết là độ cao. Trên mặt tốt nhất mà chúng tôi đọc được, con đèo của $\ce{H3}$ cao hơn thung lũng 9,61 kcal/mol, tức 40,2 kJ/mol [@boothroyd1996]. Tấm bản đồ của chính chúng tôi cho 40,6 với bộ hàm lớn hơn. Khoảng 0,4 kJ/mol giữa hai con số cho thấy bộ hàm của chúng tôi còn thiếu bao nhiêu, và chúng ta lấy giá trị đã công bố.

Nhưng không phân tử nào nằm yên trên đáy thung lũng của nó. Một liên kết vẫn dao động ngay cả ở trạng thái thấp nhất, và việc này tốn năng lượng (@fig:pas-hydrogen-atom-comes). Trong $\ce{H2}$, dao động thấp nhất tốn 26,3 kJ/mol. Ở trên đèo, dao động cũ không còn. Ba dao động yếu hơn đã thế chỗ nó: hai nguyên tử ngoài cùng đi ra xa nguyên tử giữa rồi trở lại, và cả hàng uốn, theo hai hướng. Gộp lại chúng tốn 23,0 kJ/mol.

Vậy trạng thái thấp nhất ở trên đèo nằm cao hơn
$$ E_0 = \qty{40.2}{} + \qty{23.0}{} - \qty{26.3}{} = \qty{36.8}{kJ/mol} $$
so với trạng thái thấp nhất của thung lũng (tính bằng các con số trước khi làm tròn). Phân tử trả ít hơn 3 kJ/mol so với điều tấm bản đồ nói, vì ở trên đèo liên kết của nó đã lỏng rồi.

::: figure fig:pas-hydrogen-atom-comes {fig=p4-08-hydrogen-atom-comes width=1}
Năng lượng dọc theo con đường của $\ce{H + H2}$. Đường cong là mặt thế năng: 40,2 kJ/mol ở đỉnh. Các vạch ngắn là những trạng thái thấp nhất, đã gồm dao động: 26,3 ở trên thung lũng và 23,0 ở trên con đèo. Từ vạch này đến vạch kia là 36,8 kJ/mol, tức là ngưỡng.
:::

::: figure fig:pas-three-hydrogens-swing {fig=p4-08-three-hydrogens-swing width=1 interactive=three-hydrogens-swing}
Các chuyển động của ba nguyên tử hydrogen ở trên đèo. Trong chuyển động thứ nhất, hai nguyên tử ngoài cùng đi ra và đi vào cùng lúc. Trong chuyển động thứ hai, cả hàng uốn (có hai chuyển động như thế, lên xuống và ra trước ra sau). Trong chuyển động thứ ba, nguyên tử giữa đi từ hạt này sang hạt kia, và không có gì kéo nó lại: đó là con đường đi qua. Trên trang web bạn chọn một chuyển động, đẩy các nguyên tử theo nó, và xem năng lượng làm gì.
:::

Phép tính của chúng tôi cho độ cứng của mỗi chuyển động từ độ cong của tấm bản đồ ở gần đèo. Chuyển động thứ nhất có 2054 sóng trên mỗi xentimét và mỗi chuyển động uốn có 892. Chuyển động thứ ba không có tần số, vì không có lực nào kéo nó lại. Nếu bạn vẫn cứ tính, bạn được căn của một số âm, $1499\,\mathrm{i}$. Một chương trình đánh dấu con đèo bằng cách ấy: *đúng một tần số ảo*.

## Từng thừa số một {#sec:pas-factor-by-factor}

Bây giờ đến các số đếm. Hằng số tốc độ của @eq:pas-count là một tích, và mỗi loại chuyển động cho một thừa số. Chúng ta lấy 300 K.

::: example ex:pas-hydrogen (Hằng số của H + H₂ chỉ từ mặt thế năng)
*1. Con số đứng trước.* $k_\mathrm{B}T/h = \qty{6.25e12}{1/s}$.

*2. Hai con đường.* Nguyên tử có thể lấy nguyên tử bên trái hoặc nguyên tử bên phải. Thừa số là 2.

*3. Bay.* Trước đó có hai hạt bay tự do. Ở trên đèo có một vật bay. Một chuyển động tự do của hai hạt so với nhau bị mất, với khối lượng $\mu = \tfrac{2}{3}m_\mathrm{H}$. Phép đếm của P6 cho
$$ \left(\frac{h^2}{2\pi\mu k_\mathrm{B}T}\right)^{3/2} = \qty{1.86e-24}{cm^3}. $$
Hãy đọc nó như một thể tích. Hai hạt được tính là "ở cùng nhau" trong một cái hộp có cạnh 0,12 nm, giữa cả cái bình. Đó là cái giá để gặp nhau.

*4. Xoay.* Một hàng dài ba nguyên tử có nhiều trạng thái xoay với tới được hơn một cặp ngắn: 21,6 so với 3,8. Thừa số là 5,7.

*5. Dao động.* Ở 300 K gần như mọi dao động đều ở trạng thái thấp nhất. Thừa số là 1,03.

*6. Độ cao.* $\mathrm{e}^{-36{,}8/2{,}494} = 3{,}9 \times 10^{-7}$.

Tích của chúng là
$$ k = \qty{6.25e12}{} \times 2 \times \qty{1.86e-24}{} \times \qty{5.7}{} \times \qty{1.03}{} \times \qty{3.9e-7}{} = \qty{5.3e-17}{cm^3/s}, $$
cho mỗi cặp hạt. Với một mol cặp thì nhân với $6{,}02 \times 10^{20}$: đó là $\qty{3.2e4}{L/(mol.s)}$.
:::

::: figure fig:pas-factors-of-the-count {fig=p4-08-factors-of-the-count width=1}
Các thừa số của @ex:pas-hydrogen trên một cái thước chia theo luỹ thừa của mười. Hai thừa số trong số đó làm gần như toàn bộ công việc: cuộc gặp và độ cao.
:::

Thừa số nào trong số này là entropy? Các thừa số từ 2 đến 5 gộp lại. Ở 1 mol/L, tích của chúng là 0,013, và $R\ln 0{,}013 = \qty{-36}{J/(K.mol)}$. Một đường thẳng Eyring vẽ qua các phép đếm của chúng tôi cho −47. Sự khác nhau này có lí do. Thừa số 3 giảm khi ấm lên. Điều này làm đường thẳng thoải hơn một chút, và một đường thoải hơn gặp cái trục xa ở chỗ thấp hơn. Vậy con đèo của hai hạt này chặt theo cả hai con số, đúng như @sec:pas-sign đã nói với bạn, và bây giờ bạn thấy được chúng từ đâu ra. Việc bay tự do bị mất. Việc xoay trả lại một chút.

## So với cái bình {#sec:pas-against-the-flask}

Làm thế nào để đo một phản ứng có sản phẩm trông y như lúc đầu? Hydrogen có một dấu hiệu dành cho bạn. Hai hạt nhân của $\ce{H2}$ là hai nam châm nhỏ, và chúng có thể đứng với nhau theo hai cách. Vì vậy có hai loại hydrogen, gọi là *ortho* và *para*. Loại này không tự biến thành loại kia. Nhưng khi một nguyên tử lấy đi một trong hai nguyên tử, cặp mới là một lần gieo xúc xắc mới. Trong khí ấm, cứ bốn cặp mới thì ba cặp là ortho. Vậy hãy bắt đầu với nhiều para-hydrogen, cho các nguyên tử vào, và xem phần para phai đi thế nào. Vì thế, hằng số của sự trao đổi bằng $\tfrac{4}{3}$ hằng số của para thành ortho.

::: figure fig:pas-computed-and-measured {fig=p4-08-computed-and-measured width=1}
Hằng số của sự trao đổi. Đường mảnh: phép đếm của @ex:pas-hydrogen ở các nhiệt độ khác. Đường đậm: một phép tính lượng tử đầy đủ của chuyển động [@lique2014]. Chấm đặc: Schulz và Le Roy đo năm 1965, chúng tôi đọc từ một hình trong cùng bài tổng quan [@lique2014], đúng đến khoảng 5 phần trăm.
:::

::: example ex:pas-count-against-flask (Tốt khi nóng, quá nhỏ khi lạnh)
| $T$, K | phép đếm, cm³/s | đường lượng tử, cm³/s | đường trên phép đếm |
| --- | --- | --- | --- |
| 300 | $5{,}3 \times 10^{-17}$ | $2{,}8 \times 10^{-16}$ | 5,2 |
| 500 | $1{,}8 \times 10^{-14}$ | $3{,}4 \times 10^{-14}$ | 1,9 |
| 1000 | $1{,}9 \times 10^{-12}$ | $2{,}0 \times 10^{-12}$ | 1,1 |
| 1500 | $1{,}2 \times 10^{-11}$ | $9{,}6 \times 10^{-12}$ | 0,8 |

Các chấm của cái bình nằm gần đường lượng tử. Ở 301 K chúng cho $2{,}8 \times 10^{-16}$, bằng đường ấy. Ở 444 K chúng nằm thấp hơn nó khoảng 40 phần trăm.
:::

Hãy nghĩ xem ở đây đã xảy ra chuyện gì. Một cây bút chì, một tấm bản đồ và một công thức cho hằng số của một phản ứng thật ở 1000 K, sai khoảng một phần mười. Không ai phải đo tốc độ nào để có nó. Đó là lời hứa của năm 1935, và với ba nguyên tử thì lời hứa được giữ.

Còn ở 300 K, cũng công thức ấy nhỏ quá năm lần. Sai số không nằm ở phép tính, và nó có một chiều: càng lạnh càng tệ. Khi lạnh, có một điều gì đó giúp các nguyên tử đi qua, và nó không có trong phép đếm của chúng ta.

::: check chk:one-full-count
1. Trong @fig:pas-check-which-motion, chuyển động nào trong bốn chuyển động là con đường đi qua đèo?
2. Vì sao ngưỡng của $\ce{H + H2}$ thấp hơn độ cao của mặt thế năng? Cần có gì để nó cao hơn?
3. Thừa số 3 của @ex:pas-hydrogen nhỏ đi khi ấm lên. Thừa số 4 hầu như không đổi. Hãy nói vì sao, cho cả hai.
4. Nếu ở 300 K hằng số sai hai lần, bạn sẽ sửa thừa số nào trước tiên?
:::

::: figure fig:pas-check-which-motion {fig=p4-08-check-which-motion width=1}
Dành cho câu hỏi 1 của phần tự kiểm tra. Bốn chuyển động của ba nguyên tử xếp thành hàng. Các mũi tên cho thấy mỗi nguyên tử đi về đâu.
:::
