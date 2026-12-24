---
title: Một phản ứng, một tốc độ
source: content/P4-chemical-kinetics/01-what-is-a-rate/01-one-reaction-one-rate.md
source_hash: a06220fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn ba thứ cùng một lúc: cái cốc, các hạt, trang giấy. Trong cốc bạn thấy bọt khí. Ở phía các hạt, ion hydrogen của acid gặp ion hydrogencarbonate của muối nở, và carbon dioxide cùng nước sinh ra. Trên trang giấy có một dòng. Với acid và muối nở của một viên sủi như thế, dòng ấy là:

::: reaction rxn:rat-tablet (Citric acid và muối nở)
$$
\ce{C6H8O7 + 3NaHCO3 -> Na3C6H5O7 + 3CO2 + 3H2O}
$$
:::

::: figure fig:rat-three-views-tablet {fig=p4-01-three-views-tablet width=1}
Một phản ứng theo ba cách nhìn: cái cốc trên cân, các hạt ở gần viên sủi, và đường cong của khối lượng. Các hạt không vẽ theo tỉ lệ, và phần lớn nước được bỏ đi.
:::

Trong viên sủi còn có những thứ khác, chẳng hạn vitamin C, và nó cũng là một acid. Trong chương này, chúng tôi tính toàn bộ khí của viên theo @rxn:rat-tablet. Vậy tốc độ nào là tốc độ phản ứng? Muối nở mất đi nhanh gấp ba acid. Khí sinh ra nhanh gấp ba citrate. Còn cái cân thì đếm gam.

P2 đã có một câu trả lời (@def:fas-rate): lấy độ dốc của một nồng độ rồi chia cho hệ số đứng trước, thêm dấu trừ cho chất bị tiêu thụ. Cách này dùng tốt, và bên cạnh nó có hai lời cảnh báo. Thể tích phải không đổi, và phải biết phương trình. Ở đây ta đi sâu thêm một bước, đến một định nghĩa không cần lời cảnh báo thứ nhất.

## Đếm số lượt {#sec:rat-count-the-turns}

Hãy nghĩ đến một cái máy đóng hộp. Mỗi lần cần gạt quay một vòng, một cái nắp, bốn con ốc và một cái hộp được ghép lại. Bạn có thể theo dõi nắp, hoặc theo dõi ốc. Nhưng đơn giản nhất là gắn một bộ đếm vào cần gạt.

Phản ứng cũng có một bộ đếm như thế. Ta đã gặp nó ở P2: [độ tiến triển của phản ứng]{.idx} $\xi$, tức số mol phản ứng, *tính theo phương trình đã viết*, đã xảy ra (@def:eqp-extent). Nó đếm số lượt của phương trình, không đếm phân tử của riêng một chất. Một mol lượt của @rxn:rat-tablet dùng 1 mol acid và 3 mol muối nở, và cho 3 mol khí.

::: figure fig:rat-extent-as-a-counter {fig=p4-01-extent-as-a-counter width=1}
Một bộ đếm cho số lượt của phương trình. Sau bốn lượt, 4 đơn vị acid và 12 đơn vị muối nở đã mất, và có 12 phân tử carbon dioxide. Mỗi chất có con số riêng, còn bộ đếm chỉ có một con số.
:::

::: definition def:rat-extent-and-rate (Tốc độ phản ứng, cho mọi thể tích) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một phản ứng có phương trình đã biết đã đi được độ tiến triển $\xi$ trong một hỗn hợp có thể tích $V$. Tốc độ phản ứng là
$$ r = \frac{1}{V}\,\frac{\mathrm{d}\xi}{\mathrm{d}t}. $$ {#eq:rat-rate}
Khi đó lượng $n_\mathrm{J}$ của mỗi chất J, với số tỉ lượng $\nu_\mathrm{J}$, thay đổi theo $\mathrm{d}n_\mathrm{J}/\mathrm{d}t = \nu_\mathrm{J}\,V\,r$. Đơn vị của $r$ là mol/(L s).
:::

Hãy đọc to nó lên: số lượt trong mỗi giây, cho mỗi lít. Vì sao "cho mỗi lít"? Hai cốc giống nhau trên một cái khay tạo ra lượng khí gấp đôi một cốc. Hoá học bên trong thì như nhau. Tốc độ không nên thay đổi khi bạn đặt thêm một cốc bên cạnh cốc đầu, nên ta chia cho thể tích.

::: example ex:rat-run-26 (Bốn độ dốc và một tốc độ)
Ta lấy lại khí của P2, lần chạy 26 năm 1921 ở 55 °C. Lúc đầu, bình chứa $\ce{N2O5}$ với áp suất 44,17 kPa (331,3 mmHg). Lúc ấy nó mất đi với tốc độ 9,00 phần trăm mỗi phút [@daniels1921]. Các độ dốc lúc đầu bằng bao nhiêu?

$\ce{N2O5}$ giảm $0{,}0900 \times 44{,}17 = 3{,}98$ kPa trong một phút. Mỗi phân tử cho hai $\ce{NO2}$ và nửa $\ce{O2}$. Vậy $\ce{NO2}$ tăng 7,95 kPa/min và $\ce{O2}$ tăng 1,99 kPa/min. Một áp kế đo tất cả cùng lúc sẽ tăng $-3{,}98 + 7{,}95 + 1{,}99 = 5{,}96$ kPa/min, nếu không có gì khác xảy ra.

Bốn độ dốc: một cái giảm 3,98, ba cái tăng 7,95; 1,99 và 5,96. Hãy chia mỗi độ dốc cho con số của nó trong $\ce{N2O5 -> 2NO2 + 1/2 O2}$. Đó là $-1$, $2$, $\tfrac{1}{2}$, và $\tfrac{3}{2}$ cho tổng. Lần nào bạn cũng được 3,98 kPa/min. Với $p = cRT$, đó là $r = \qty{2.43e-5}{mol/(L s)}$.
:::

Áp kế có con số riêng của nó, $\tfrac{3}{2}$, dù "tổng" không phải là một chất. Hãy nhớ điều này: gần như mọi dụng cụ đều làm việc như thế.

::: figure fig:rat-three-slopes-one-rate {fig=p4-01-three-slopes-one-rate width=1}
Lần chạy 26 năm 1921 ở 55 °C. Bên trái, ba chất theo thời gian, kèm độ dốc của chúng lúc đầu. Các đường cong được tính từ $k$ = 0,0900 min⁻¹, và các chấm là $\ce{N2O5}$ trong bài báo [@daniels1921]. Bên phải, mỗi độ dốc đã chia cho con số của nó.
:::

::: figure fig:rat-coefficient-divider {fig=p4-01-coefficient-divider width=1 interactive=coefficient-divider}
Hãy chọn một chất và một cách viết phương trình. Độ dốc đổi theo chất, hệ số đứng trước đổi theo, và thương của chúng giữ nguyên. Nó chỉ đổi khi bạn viết một phương trình khác.
:::

## Cùng một bình, hai phương trình {#sec:rat-two-equations}

Trong định nghĩa có một điều do ta tự chọn, và nó gây ra những lỗi thật. "Một lượt" phụ thuộc vào điều bạn đã viết. Nếu viết $\ce{2N2O5 -> 4NO2 + O2}$ thì một lượt dùng hai phân tử. Khí trong bình vẫn làm đúng như trước, còn bộ đếm chỉ còn một nửa, và tốc độ cũng thế.

| | $\ce{N2O5 -> 2NO2 + 1/2 O2}$ | $\ce{2N2O5 -> 4NO2 + O2}$ |
| ------------------------ | ------------ | ------------ |
| $\ce{N2O5}$ giảm, kPa/min | 3,98 | 3,98 |
| hệ số đứng trước | 1 | 2 |
| tốc độ, kPa/min | 3,98 | 1,99 |
| hằng số $k$ trong $r = kp$, 1/min | 0,0900 | 0,0450 |

::: figure fig:rat-two-equations-one-flask {fig=p4-01-two-equations-one-flask width=1}
Một bình khí và hai người viết về nó. Với cả hai, các phân tử làm cùng một việc. Tốc độ và hằng số khác nhau hai lần.
:::

Vậy một hằng số tốc độ phản ứng không kèm phương trình chỉ là nửa câu. Khi chép một hằng số từ bảng, hãy chép cả phương trình. Trong tập này, hằng số của $\ce{N2O5}$ luôn ứng với một phân tử ở vế trái.

## Khi thể tích tăng {#sec:rat-volume-grows}

Bây giờ đến lời cảnh báo thứ nhất của P2. Một bình chứa 100 mL dung dịch muối 0,100 mol/L, và nước chảy vào, mỗi phút 10 mL. Không có phản ứng nào xảy ra. Vậy mà nồng độ vẫn giảm. Sau một phút, 10,0 mmol nằm trong 110 mL, tức là 0,091 mol/L. Ai chỉ nhìn nồng độ sẽ báo rằng có một phản ứng.

::: figure fig:rat-volume-that-grows {fig=p4-01-volume-that-grows width=1}
Nước chảy vào một dung dịch muối. Lượng muối giữ nguyên, còn nồng độ của nó giảm. Không có phản ứng nào xảy ra.
:::

::: derivation der:rat-volume-term (Độ dốc của một nồng độ có hai phần) {lean="none: một bước, đạo hàm của một thương"}
Nồng độ là $c = n/V$, và cả hai đều có thể thay đổi theo thời gian. Đạo hàm của một thương có hai số hạng:
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \frac{1}{V}\,\frac{\mathrm{d}n}{\mathrm{d}t} - \frac{n}{V^2}\,\frac{\mathrm{d}V}{\mathrm{d}t}. $$
Trong số hạng thứ nhất có phản ứng, $\mathrm{d}n/\mathrm{d}t = \nu V r$. Trong số hạng thứ hai, $n/V$ lại là $c$. Vậy
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \nu\,r - \frac{c}{V}\,\frac{\mathrm{d}V}{\mathrm{d}t}. $$ {#eq:rat-volume-term}
Khi thể tích không đổi, số hạng thứ hai bằng không, và ta trở lại với $r = \frac{1}{\nu}\,\mathrm{d}c/\mathrm{d}t$.
:::

Hãy thử với dung dịch muối. Ở đó $r = 0$, và độ dốc là $-\frac{0{,}100}{100} \times 10 = -0{,}010$ mol/(L min). Phép tính ở trên cho 0,009 trong trọn phút đầu. Độ dốc là giá trị ở thời điểm đầu tiên, còn thể tích thì tăng trong lúc đó.

Khí ở sau một pít tông làm cái bẫy này lớn hơn. Cho $\ce{N2O5}$ phân huỷ ở *áp suất* không đổi, và giả sử mọi $\ce{NO2}$ đều đứng một mình. Khi một nửa đã mất, số phân tử gấp $0{,}5 + 1{,}25 = 1{,}75$ lần lúc trước, nên thể tích cũng gấp 1,75 lần. Nồng độ của $\ce{N2O5}$ bằng $0{,}5/1{,}75 = 0{,}286$ nồng độ đầu. Còn một nửa lượng chất, mà nồng độ thì chưa đến một phần ba.

Viên sủi dễ tính hơn. Chất lỏng của nó tăng nhiều nhất vài xentimét khối, còn khí thì bay đi. Ta có thể giữ $V$ là 100 mL.

::: example ex:rat-tablet-mass (Từ số gam mỗi giây đến số lượt mỗi giây)
Giữa giây 20 và giây 40 của đoạn phim, số trên cân giảm từ 148,80 xuống 148,70 g. Tính bằng mol thì điều này nói gì?

Đó là 0,10 g trong 20 s, hay 5,0 mg/s. Với $M = 44{,}009$ g/mol, đó là $\qty{0.0050}{g/s} / \qty{44.009}{g/mol} = \qty{1.14e-4}{mol/s}$ carbon dioxide *rời khỏi cốc*. Mỗi lượt cho ba phân tử, nên bộ đếm sẽ chạy với $\qty{3.8e-5}{mol/s}$. Trong 0,100 L, đó là $r = \qty{3.8e-4}{mol/(L s)}$.

Hãy so sánh với khí của năm 1921: viên sủi nhanh hơn khoảng mười sáu lần, nhưng con số của nó vẫn chưa tin được. Đó là tốc độ mà khí rời đi. @sec:the-first-minutes cho thấy viên sủi tạo ra khí nhanh hơn thế.
:::

::: check chk:one-reaction-one-rate
1. Trong phản ứng tổng hợp ammonia, $\ce{N2 + 3H2 -> 2NH3}$, hydrogen giảm 0,60 mol/L trong một giờ. Ammonia tăng nhanh đến mức nào? Tốc độ phản ứng là bao nhiêu?
2. Có người viết $\ce{1/2 N2 + 3/2 H2 -> NH3}$ cho cùng cái bình ấy. Bây giờ tốc độ là bao nhiêu?
3. @fig:rat-check-which-slope vẽ ba đường cong cho một phản ứng $\ce{A -> 2B + 3C}$. Đường nào ứng với chất nào?
4. Một dung dịch đứng trong cốc hở và nước bay hơi. Nồng độ của một muối trong đó tăng. Số hạng nào của @eq:rat-volume-term gây ra điều này, và nó mang dấu gì?
:::

::: figure fig:rat-check-which-slope {fig=p4-01-check-which-slope width=0.8}
Cho câu hỏi 3 của phần kiểm tra. Ba đường cong không có tên.
:::

Vậy tốc độ phản ứng là tốc độ của một bộ đếm mà không ai nhìn thấy. Thứ bạn thấy là một con số trên dụng cụ. Làm sao đi từ con số này đến bộ đếm kia?
