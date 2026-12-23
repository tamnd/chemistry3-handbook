---
title: Giai đoạn chậm nhất quyết định nhịp độ
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/08-the-slowest-step.md
source_hash: 614b45ed
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phản ứng có nhiều giai đoạn, còn bạn đo được một tốc độ. Nó thuộc về giai đoạn nào? Hãy trở lại với cái cốc. Đồng hồ iodine có một giai đoạn chậm tạo ra iodine và một giai đoạn nhanh lấy nó đi. Công thức của thời gian chờ, @eq:fas-clock-law, có hằng số $k_\mathrm{s}$ của giai đoạn chậm. Hằng số $k_1$ của giai đoạn nhanh không có trong đó.

Giả sử bạn tìm được thứ gì đó làm giai đoạn nhanh nhanh thêm mười lần. Cốc chuyển xanh lam sớm hơn, muộn hơn, hay vẫn vào lúc ấy? Hãy quyết định trước khi đọc tiếp.

## Một cái cổng trên con đường rộng {#sec:fas-gate}

@fig:fas-narrow-gate vẽ một con đường rộng có một cái cổng hẹp. Trong một giờ có bao nhiêu người ra được ở đầu kia? Cái cổng quyết định. Làm con đường rộng gấp đôi thì không có gì thay đổi. Làm cái cổng rộng gấp đôi thì số người qua được gấp đôi.

::: figure fig:fas-narrow-gate {fig=p2-06-narrow-gate width=1}
Chỉ riêng cái cổng quyết định bao nhiêu người qua được trong một phút. Hình vẽ này có giới hạn: các phân tử không đứng xếp hàng.
:::

::: definition def:fas-rate-determining-step (Giai đoạn quyết định tốc độ) {lean="none: một tên gọi; mô hình hai giai đoạn và phần suy ra của nó làm cho nó chính xác"}
Nếu một giai đoạn của cơ chế chậm đến mức tốc độ của nó quyết định tốc độ của cả phản ứng thì đó là **giai đoạn quyết định tốc độ**.
:::

Không phải phản ứng nào cũng có một giai đoạn như thế. Khi hai giai đoạn chậm gần như nhau thì cả hai đều góp phần quyết định tốc độ. Vì vậy ta cần biết chậm hơn bao nhiêu là đủ chậm. Hãy lấy trường hợp đơn giản nhất có câu trả lời.

::: model mod:fas-two-steps (Hai giai đoạn nối tiếp nhau)
- A biến thành B với tốc độ $k_1\,[\mathrm{A}]$, và B biến thành C với tốc độ $k_2\,[\mathrm{B}]$. Không giai đoạn nào đi ngược lại.
- Lúc đầu chỉ có A, với nồng độ $c_0$.
- Thể tích và nhiệt độ không đổi.
:::

::: derivation der:fas-slow-step (Sản phẩm bị chậm lại bao nhiêu)
Viết $a$, $b$ và $c$ cho ba nồng độ. A theo bậc một, nên $a = c_0\,e^{-k_1 t}$. Những gì giai đoạn đầu tạo ra thì giai đoạn hai lấy đi:
$$ \frac{\mathrm{d}b}{\mathrm{d}t} = k_1\,a - k_2\,b. $$
$b$ có thể lớn đến đâu? Nó bắt đầu từ không. Nếu có lúc nào nó ở trên $(k_1/k_2)\,c_0$ thì $k_2\,b$ sẽ lớn hơn $k_1\,c_0$, và do đó lớn hơn $k_1\,a$. Khi đó $b$ sẽ đang giảm. Vậy nó không bao giờ vượt qua được giá trị này:
$$ 0 \le b \le \frac{k_1}{k_2}\,c_0. $$
Không hạt nào mất đi, nên $a + b + c = c_0$, và
$$ c = c_0\left(1 - e^{-k_1 t}\right) - b. $$ {#eq:fas-product-behind}
Số hạng thứ nhất là đường cong mà bạn sẽ có nếu giai đoạn hai không mất chút thời gian nào. Sản phẩm thấp hơn đường cong này một khoảng $b$, và khoảng đó nhiều nhất là phần $k_1/k_2$ của $c_0$.
:::

::: lean der:fas-slow-step
**Máy tính đã kiểm tra điều này.** Lean lấy ba dòng của @mod:fas-two-steps và kiểm tra cả hai kết quả cho mọi thời điểm sau lúc bắt đầu. B không bao giờ vượt quá phần $k_1/k_2$ của $c_0$. Còn sản phẩm chậm hơn đường cong của giai đoạn thứ nhất nhiều nhất cũng chừng ấy, và không bao giờ đi trước nó. Cơ chế có một giai đoạn chạy được cả chiều ngược lại là một trường hợp khác, và ở đây Lean không xét đến.
:::

Nếu giai đoạn hai nhanh hơn một trăm lần thì sản phẩm không bao giờ thấp hơn quá một phần trăm của $c_0$. Bạn khó mà tìm ra điều đó trong một phép đo, và bạn sẽ chỉ thấy $k_1$.

Đồng hồ iodine có các phương trình tốc độ phản ứng khác, nhưng ở đó cũng xảy ra điều tương tự. Trong chương trình đằng sau @fig:fas-curves-of-the-clock, giai đoạn nhanh có hằng số lớn gấp 10 000 lần giai đoạn chậm. Cốc chuyển màu lúc 121,65 s, còn công thức không có $k_1$ cho 121,23 s. Chênh lệch là 0,4 phần trăm. Vậy đây là câu trả lời cho câu hỏi: với giai đoạn nhanh nhanh thêm mười lần, cốc chuyển xanh lam sớm hơn chưa đến nửa giây. Bạn sẽ không nhận ra.

## Giai đoạn chậm không phải lúc nào cũng là giai đoạn đầu {#sec:fas-not-the-first}

Trong @mech:fas-n2o5, giai đoạn đầu phải làm đứt một liên kết. Nó có phải là giai đoạn chậm không? Hãy so sánh hai hằng số ở 25 °C. Một phân tử $\ce{N2O5}$ vỡ ra với hằng số 0,044 mỗi giây, trong khí nitơ ở 1 bar, tính từ [@atkinson2004, page 1591]. Nhưng chất khí mất đi chỉ với $3{,}38 \times 10^{-5}$ mỗi giây [@daniels1921]. Tỉ số là 1300.

Vậy cứ một phân tử mất hẳn thì có 1300 phân tử vỡ ra. Gần như tất cả đều được ghép lại. Giai đoạn đầu chạy suốt, đi rồi về, còn phản ứng thì chờ giai đoạn 2. Giai đoạn này chậm vì một lí do khác, không phải vì rào năng lượng cao: bạn phản ứng của nó, $\ce{NO3}$, rất hiếm.

Bây giờ hãy nhìn lại định luật, $r = k_2 K\,[\ce{N2O5}]$. Nó có hằng số của giai đoạn 2 và các hằng số của giai đoạn 1, tức là giai đoạn đứng trước. Giai đoạn 3 đứng sau và không có mặt. Điều này đúng nói chung khi một giai đoạn chậm hơn hẳn các giai đoạn khác. Tốc độ phụ thuộc vào giai đoạn chậm và những gì đứng trước nó. Một giai đoạn đứng sau thì không đáng kể, dù nó nhanh đến đâu.

## Từng phân tử một {#sec:fas-one-molecule-at-a-time}

Ta đã viết những đường cong trơn cho những thứ nhảy từng bước. Một phân tử vỡ ra, hoặc không. Không ai nói được khi nào một phân tử cho trước sẽ vỡ. Làm sao một cốc đầy những phân tử như thế lại chạy đúng giờ?

::: simulation sim:fas-one-by-one (Đồng hồ iodine, từng sự kiện một) {sim=one-by-one}
Chương trình đặt một ít phân tử vitamin C và lượng iodide tương ứng vào một cái hộp nhỏ. Trong đó không có đường cong nào. Ở mỗi thời điểm, giai đoạn chậm có một khả năng xảy ra, cho bởi tốc độ của nó, và chương trình gieo xúc xắc để quyết định. Nó đếm các phân tử và ghi lại lúc hết vitamin C.
:::

@fig:fas-clock-one-by-one cho thấy một lần chạy với 20 phân tử vitamin C. Chúng không mất đi đều đặn sáu giây một phân tử. Có lúc ba phân tử mất nhanh liên tiếp, rồi một hồi không có gì xảy ra. Cái hộp này chuyển màu sau 97,5 s, sớm hơn nhiều so với cốc. Một lần chạy khác cho một thời gian khác. Hãy cho chạy vài lần trong hình động và xem chúng khác nhau bao nhiêu.

::: figure fig:fas-clock-one-by-one {fig=p2-06-clock-one-by-one width=1 interactive=clock-one-by-one}
Đồng hồ iodine với 20 phân tử vitamin C, một lần chạy với các sự kiện ngẫu nhiên. Sau 60 s còn bảy phân tử. Cái hộp này chuyển màu lúc 97,5 s, cốc thì lúc 122 s.
:::

Qua 2000 lần chạy, những cái hộp có 20 phân tử cần trung bình 125 s, với độ lệch chuẩn 28 s. Giá trị trung bình dài hơn một chút so với 122 s của cốc, vì một ion không thể gặp chính nó: 42 ion iodide trong hộp có $42 \times 41$ cách gặp nhau chứ không phải $42 \times 42$. Bây giờ hãy làm cái hộp to hơn. Với 1280 phân tử, độ lệch chuẩn là 3,4 s, như trong @fig:fas-spread-of-the-switch. Số phân tử gấp bốn làm độ phân tán còn một nửa.

::: figure fig:fas-spread-of-the-switch {fig=p2-06-spread-of-the-switch width=0.8}
Hộp càng to thì đồng hồ của nó càng chính xác. Các điểm cho thấy độ phân tán (một độ lệch chuẩn) của 2000 lần chạy mô phỏng: 53 s với 5 phân tử vitamin C, 3,4 s với 1280.
:::

Bạn thấy được vì sao. Lúc chuyển màu đến sau $N$ lần giai đoạn chậm, lần này nối tiếp lần kia. Mỗi lần chờ một thời gian ngẫu nhiên, với trung bình $t_\mathrm{s}/N$ và một độ lệch chuẩn cũng lớn bằng thế. Các sai số độc lập cộng theo bình phương, như trong @der:fas-slope-error. Vậy tổng có độ lệch chuẩn $\sqrt{N}\,t_\mathrm{s}/N = t_\mathrm{s}/\sqrt{N}$.

::: example ex:fas-spread-of-a-glass (Một cái cốc thật chính xác đến mức nào?)
Hỗn hợp thứ ba của năm 2019 có \qty{3.263e-3}{mol/L} vitamin C trong \qty{0.145}{L}. Số phân tử của nó là
$$ N = \qty{3.263e-3}{mol/L} \times \qty{0.145}{L} \times \const[4]{N_A} = \qty{2.85e20}{}. $$
Với thời gian chờ \qty{121}{s}, sự ngẫu nhiên làm lúc chuyển màu phân tán
$$ \frac{\qty{121}{s}}{\sqrt{\qty{2.85e20}{}}} = \qty{7.2e-9}{s}. $$
Đó là bảy phần tỉ giây.
:::

Mỗi phân tử hành động ngẫu nhiên, và có nhiều phân tử đến mức sự ngẫu nhiên được san đều. Đó là lí do một phương trình tốc độ phản ứng trơn dùng được cho một cái cốc, và lí do nó không dùng được cho cái hộp có 20 phân tử. Với một số loại phân tử của mình, một tế bào sống chính là một cái hộp nhỏ như thế.

## Trở lại với cái cốc {#sec:fas-back-to-the-glass}

Lúc đầu bạn đã bỏ phiếu xem điều gì diễn ra trong hai phút im lặng. Bây giờ bạn có thể nói đầy đủ. Hydrogen peroxide tạo ra iodine, chậm rãi, ngay từ giây đầu tiên. Vitamin C lấy từng phân tử iodine đi. Giai đoạn chậm quyết định nhịp độ, nên thời gian chờ là lượng vitamin C chia cho tốc độ của giai đoạn đó. Và bạn có thể nói trước về một cốc mới:

1. Tìm hằng số từ một cốc mà bạn đã bấm giờ, ở cùng nhiệt độ và với cùng lượng hydrogen peroxide.
2. Đặt các lượng mới vào @eq:fas-clock-law.
3. Nêu một khoảng chứ không chỉ một thời gian. Độ phân tán của các cốc cho biết khoảng ấy rộng bao nhiêu.
4. Ở trong phạm vi các lượng mà bạn đã thử.

Còn một câu hỏi để ngỏ, và bạn có thể góp phần trả lời. Năm 2019, bậc theo iodide là hai, và năm 2025 nó là một. Một cơ chế có thể cho cả hai [@alsaleh2025]. $\ce{HOI}$ sinh ra từ lần gặp thứ nhất có hai lối đi. Nó có thể gặp một ion iodide và trở thành iodine, hoặc gặp một phân tử hydrogen peroxide khác và quay về iodide. Gọi $k_2$ là hằng số của lần gặp tạo ra $\ce{HOI}$, $k_3$ của lối đi tới và $k_4$ của lối quay về. Trong toàn bộ $\ce{HOI}$, phần đi tới là $k_3[\ce{I-}]/(k_3[\ce{I-}] + k_4[\ce{H2O2}])$, nên
$$ r = k_2\,[\ce{I-}]\,[\ce{H2O2}] \times \frac{k_3\,[\ce{I-}]}{k_3\,[\ce{I-}] + k_4\,[\ce{H2O2}]}. $$
Nếu lối quay về hiếm khi xảy ra thì phân số bằng 1, và định luật có bậc một theo iodide và bậc một theo hydrogen peroxide. Nếu có nhiều hydrogen peroxide đến mức gần như tất cả quay về thì mẫu số là $k_4[\ce{H2O2}]$. Nồng độ hydrogen peroxide triệt tiêu, và còn lại $r = (k_2k_3/k_4)\,[\ce{I-}]^2$. Đó là dạng của định luật năm 2019.

Dạng thì khớp, còn các con số thì vẫn chưa: một số hỗn hợp của hai bài báo giống nhau, vậy mà hai định luật cho chúng những thời gian khác nhau. Vậy cốc của bạn đứng về phía nào? @fig:fas-two-clock-models cho thấy một phép thử tách được hai định luật: lấy một nửa lượng hydrogen peroxide. Một định luật nói thời gian chờ giữ nguyên. Định luật kia nói nó dài gấp đôi. Hai cái cốc và một đồng hồ bấm giờ có thể loại bỏ một trong hai, đối với cốc của bạn.

::: figure fig:fas-two-clock-models {fig=p2-06-two-clock-models width=0.8}
Hai mô hình của đồng hồ iodine và một phép thử. Với một nửa hydrogen peroxide, mô hình năm 2019 vẫn cho 480 s [@kerr2019]; mô hình năm 2025 đi từ 149 s lên 300 s [@alsaleh2025]. Tính cho cốc 1 của bài thực hành tại nhà ở 22 °C, với năng lượng hoạt hoá 56 kJ/mol cho giai đoạn chậm. Không bài báo nào trong hai bài đo giá trị này. Chúng tôi lấy nó từ một tài liệu dạy học về hydrogen peroxide với iodide [@dolhun2012].
:::

::: check chk:the-slowest-step
1. Trong @mod:fas-two-steps, cho giai đoạn đầu là giai đoạn nhanh, với $k_1$ lớn gấp một trăm lần $k_2$. Bây giờ giai đoạn nào quyết định nhịp độ, và chất nào tích lại?
2. Có người tìm ra cách làm giai đoạn 3 của @mech:fas-n2o5 nhanh gấp đôi. Tốc độ hình thành $\ce{O2}$ thay đổi thế nào?
3. Hai cốc cùng một công thức có thời gian khác nhau 10 phần trăm. Có phải vì cùng lí do như trong cái hộp nhỏ không? Còn có thể vì điều gì khác?
4. Một cái hộp phải có bao nhiêu phân tử để sự ngẫu nhiên làm lúc chuyển màu phân tán một phần trăm?
:::
