---
title: Đường thẳng Arrhenius
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/06-the-line-of-arrhenius.md
source_hash: 6fa74b83
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có nói trước được một phản ứng chạy nhanh đến mức nào ở một nhiệt độ mà chưa ai đo không? Với hình ảnh của mục trước, bạn có thể thử.

@fig:fas-k-against-t cho thấy những gì Daniels và Johnston tìm ra cho $\ce{N2O5}$ ở sáu nhiệt độ. Từ 0 đến 65 °C, hằng số tốc độ phản ứng tăng khoảng 6000 lần. Trên đồ thị này, phần lớn các điểm nằm sát đáy. Bạn không đọc được từ nó giá trị ở 0 °C, và cũng không đoán được giá trị ở 75 °C. Ta cần một đồ thị khác.

::: figure fig:fas-k-against-t {fig=p2-06-k-against-t width=0.8}
Các hằng số tốc độ phản ứng của $\ce{N2O5}$ từ 0 đến 65 °C [@daniels1921], cùng đường của phương trình Arrhenius đi qua chúng.
:::

## Từ hình ảnh đến đường thẳng {#sec:fas-arrhenius-line}

Trong mô hình, phần $e^{-E_\mathrm{a}/RT}$ của các lần gặp có tác dụng. Mọi thứ khác, như số lần gặp và việc va đúng mặt, ta gộp vào một thừa số $A$. Số lần gặp hầu như không đổi theo nhiệt độ, nên ta coi $A$ là hằng số. Phương trình mang tên Svante Arrhenius, theo bài báo năm 1889 của ông về việc acid phân cắt đường mía nhanh đến mức nào [@arrhenius1889].

::: law law:fas-arrhenius (Phương trình Arrhenius) {evidence=lab:fas-n2o5 lean="none: định luật thực nghiệm"}
Trong một khoảng nhiệt độ giới hạn, hằng số tốc độ của nhiều phản ứng là
$$ k = A\,e^{-E_\mathrm{a}/RT}. $$ {#eq:fas-arrhenius}
Ở đây $R$ là hằng số khí và $T$ là nhiệt độ tính bằng kelvin. $A$ là **thừa số trước hàm mũ**. Nó có đơn vị của $k$.
:::

Mô hình cho ta ý tưởng chứ không chứng minh định luật. Với $\ce{N2O5}$, vốn có bậc một, mô hình thậm chí không áp dụng được. Chỉ các điểm đo mới nói được định luật có đúng hay không. Vì vậy ta biến nó thành một đường thẳng.

::: derivation der:fas-arrhenius-line (Đường thẳng Arrhenius)
Lấy logarit hai vế của @eq:fas-arrhenius, sau khi chia $k$ và $A$ cho đơn vị của chúng:
$$ \ln k = \ln A - \frac{E_\mathrm{a}}{R}\,\frac{1}{T}. $$ {#eq:fas-arrhenius-line}
Vẽ $\ln k$ theo $1/T$. Đó là một đường thẳng có độ dốc $-E_\mathrm{a}/R$. Và nếu các điểm của $\ln k$ nằm trên một đường như thế thì hàm mũ đưa ta trở lại @eq:fas-arrhenius. Khi $E_\mathrm{a}$ lớn hơn không, $T$ cao hơn làm $1/T$ nhỏ đi, nên $k$ lớn lên: ấm hơn thì nhanh hơn.
:::

Đường dốc nhiều ứng với năng lượng hoạt hoá cao. @fig:fas-arrhenius-1921 là phép thử.

::: figure fig:fas-arrhenius-1921 {fig=p2-06-arrhenius-1921 width=0.8}
Sáu hằng số tốc độ phản ứng, trải trên một khoảng 6000 lần, nằm trên một đường thẳng, và đường này cho năng lượng hoạt hoá 103,1 ± 0,5 kJ/mol. Trục đứng là trục logarit. Điểm ở 0 °C đến từ một lần chạy với $\ce{N2O5}$ rắn [@daniels1921, Table VI].
:::

Ở đây phía ấm nằm bên trái, vì $1/T$ nhỏ khi $T$ lớn. Các điểm nằm trên đường thẳng. Đường khớp nhất cho $E_\mathrm{a} = 103{,}1 \pm 0{,}5$ kJ/mol. Với $\ln A$, khi $A$ tính bằng 1/s, nó cho $31{,}3 \pm 0{,}2$. Các tác giả tìm được 24 700 calo trên mol, tức là 103,3 kJ/mol. Với bút chì và một bảng logarit, họ đi đến cùng chỗ với chương trình của chúng tôi.

Trong @fig:fas-fraction-above bạn có thể thay đổi nhiệt độ và năng lượng hoạt hoá, rồi xem phần đuôi và đường thẳng thay đổi cùng nhau.

::: figure fig:fas-fraction-above {fig=p2-06-fraction-above width=1 interactive=fraction-above}
Phần các lần gặp vượt quá 50 kJ/mol, theo công thức. Nó là 1,7 phần tỉ ở 25 °C và 3,3 phần tỉ ở 35 °C. Phần đuôi được vẽ to hơn một trăm triệu lần.
:::

## Hai nhiệt độ là gần đủ {#sec:fas-two-temperatures}

Thường thì bạn chỉ có hằng số tốc độ phản ứng ở hai nhiệt độ.

::: derivation der:fas-arrhenius-two-point (Hai nhiệt độ)
Viết @eq:fas-arrhenius-line cho $T_1$ và cho $T_2$, rồi trừ. Số hạng $\ln A$ mất đi:
$$ \ln\frac{k(T_2)}{k(T_1)} = \frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right). $$ {#eq:fas-arrhenius-two-point}
Vế trái là logarit của một tỉ số, nên đơn vị của $k$ không quan trọng. Có thể tính theo giây hay theo phút, miễn là cả hai lần như nhau.
:::

::: lean der:fas-arrhenius-two-point
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra đường thẳng của @der:fas-arrhenius-line theo cả hai chiều. Nó đã kiểm tra @eq:fas-arrhenius-two-point rồi lật ngược nó lại: hai hằng số tốc độ phản ứng ở hai nhiệt độ khác nhau cho đúng một $E_\mathrm{a}$. Nó coi @eq:fas-arrhenius là đúng ở cả hai nhiệt độ, với $A$ lớn hơn không. Hai điểm thì lúc nào cũng nằm trên một đường thẳng, nên chúng không cho bạn biết định luật có đúng hay không. Phải có thêm điểm mới biết được.
:::

::: example ex:fas-ea-two-points (Rào năng lượng từ hai hằng số)
Ở 25 °C hằng số là \qty{3.383e-5}{1/s}, ở 35 °C là \qty{1.347e-4}{1/s}. Logarit của tỉ số là $\ln 3{,}98 = 1{,}38$. Khi đó
$$ E_\mathrm{a} = \frac{\const[4]{R} \times \ln(\qty{1.347e-4}{1/s} / \qty{3.383e-5}{1/s})}{1/\qty{298.15}{K} - 1/\qty{308.15}{K}} = \qty{105.5}{kJ/mol}. $$
Cả sáu điểm cho 103,1. Hai điểm nằm gần nhau tạo thành một đoạn thẳng ngắn, và một sai số nhỏ ở một trong hai điểm làm nó nghiêng đi.
:::

## Một dự đoán khi chưa nhìn thấy {#sec:fas-blind-prediction}

Một đường thẳng qua sáu điểm không nói được nhiều nếu ta chọn đường ấy sau khi đã thấy các điểm. Có một phép thử khó hơn. Lấy tay che điểm ở 0 °C. Vẽ đường thẳng qua năm điểm kia rồi kéo dài nó. Nó nói điểm bị che nằm ở đâu?

::: example ex:fas-blind-prediction (Điểm bị che)
Đường thẳng qua năm điểm ấm có $E_\mathrm{a} = 103{,}59$ kJ/mol và $\ln A = 31{,}51$, với $A$ tính bằng 1/s. Ở 0 °C, tức là \qty{273.15}{K},
$$ \frac{E_\mathrm{a}}{R\,T} = \frac{\qty{103590}{J/mol}}{\const[4]{R} \times \qty{273.15}{K}} = \qty{45.61}{}, $$
nên $\ln k = 31{,}51 - 45{,}61 = -14{,}10$ và $k = \qty{7.5e-7}{1/s}$. Các điểm phân tán quanh đường thẳng của chúng, và điều này làm dự đoán có độ không chắc chắn 8 phần trăm.

Bây giờ bỏ tay ra. Giá trị đo được là \qty{7.9e-7}{1/s}. Nó cao hơn 5 phần trăm, nằm trong độ không chắc chắn.
:::

Điểm đo gần nhất cách đó 25 độ, và trên quãng ấy hằng số giảm 43 lần. @fig:fas-blind-prediction cho thấy cả hai giá trị. Một lần đo cần nhiều ngày trong nước đá, còn đường thẳng chỉ cần một phút.

::: figure fig:fas-blind-prediction {fig=p2-06-blind-prediction width=1}
Một đường thẳng qua năm điểm từ 25 đến 65 °C dự đoán $k$ ở 0 °C: 7,5 × 10⁻⁷ mỗi giây, với sai số là một thừa số 1,08. Giá trị đo được là 7,9 × 10⁻⁷ [@daniels1921].
:::

Bạn đi được bao xa? Không phải vô tận. Đường thẳng có thể cong đi khi một cách phản ứng khác chiếm ưu thế, hoặc khi khoảng nhiệt độ rộng. Tập P4 sẽ trở lại với điều này. Trong khoảng đã đo hoặc gần đó, đường thẳng là một chỉ dẫn tốt. Ở rất xa bên ngoài, nó chỉ là phỏng đoán.

Ta cũng có thể kiểm tra mối nối giữa đường thẳng và các lần gặp. Trong đám đông đĩa tròn, ta biết năng lượng mà một lần gặp cần, vì chính ta đã đặt nó vào: 10 kJ/mol. Một đường thẳng qua các hằng số tốc độ của đám đông cho $9{,}88 \pm 0{,}08$ kJ/mol, như trong @fig:fas-collide-against-theory. Vậy độ dốc đúng là đo năng lượng mà một lần gặp cần. (Để làm việc này, trước hết chương trình chia mỗi hằng số cho $\sqrt{T}$, vì tốc độ của các hạt. Không có bước này, độ dốc lớn hơn một nửa $RT$, khoảng 1 kJ/mol ở nhiệt độ phòng.)

::: figure fig:fas-collide-against-theory {fig=p2-06-collide-against-theory width=1}
Mô phỏng `P2/collide` so với lí thuyết va chạm. Các điểm là số mô phỏng, không phải số đo. Các vạch là một sai số chuẩn.
:::

## Một ngọn đồi giữa hai thung lũng {#sec:fas-energy-profile}

Bây giờ hãy vẽ năng lượng của các phân tử trên đường đi từ $\ce{N2O5}$ đến các sản phẩm. Trước tiên nó phải tăng lên bằng năng lượng hoạt hoá. @fig:fas-profile-n2o5 là một [giản đồ năng lượng]{.idx} như vậy. Các sản phẩm nằm cao hơn điểm bắt đầu 55 kJ/mol, vì phản ứng này thu nhiệt (Chương 3 của tập này cho thấy cách tính điều đó từ một bảng số).

::: figure fig:fas-profile-n2o5 {fig=p2-06-profile-n2o5 width=0.8}
Ngọn đồi của $\ce{N2O5}$. Năng lượng hoạt hoá lấy từ các phép đo năm 1921, độ cao của các sản phẩm lấy từ enthalpy tạo thành [@wagman1968, pages 61 and 62]. Chỉ hai độ cao này là đo được; hình dạng của đường cong là vẽ.
:::

Hai độ cao trả lời hai câu hỏi. Đỉnh đồi cho biết nhanh đến mức nào. Vị trí của các sản phẩm cho biết bao nhiêu nhiệt đi vào hay đi ra. Không độ cao nào cho bạn biết độ cao kia. Một phản ứng toả nhiều nhiệt vẫn có thể có một ngọn đồi cao và kéo dài nhiều năm. Giấy trong không khí là một ví dụ: nó cháy và toả nhiều nhiệt, vậy mà cuốn sách trên tay bạn không tự bốc cháy.

## Thêm mười độ, nhanh gấp đôi? {#sec:fas-ten-degrees}

Nhiều sách có một quy tắc: ấm thêm mười độ thì phản ứng nhanh gấp đôi. Với $\ce{N2O5}$ thì gấp bốn. Khi nào quy tắc đúng?

::: example ex:fas-ten-degrees (Năng lượng hoạt hoá của một quy tắc)
Đặt $k(T_2)/k(T_1) = 2$ vào @eq:fas-arrhenius-two-point, với 25 và 35 °C:
$$ E_\mathrm{a} = \frac{\const[4]{R} \times \ln 2}{1/\qty{298.15}{K} - 1/\qty{308.15}{K}} = \qty{52.9}{kJ/mol}. $$
Với bất kì năng lượng hoạt hoá nào khác, số lần sẽ khác. Với 103,1 kJ/mol của $\ce{N2O5}$, nó là 3,9.
:::

Vậy quy tắc này là một phát biểu về những phản ứng có rào năng lượng gần 53 kJ/mol, và @fig:fas-ten-degrees cho thấy các phản ứng khác. Nó cũng là một phát biểu về nhiệt độ phòng. Từ 300 lên 310 °C, cũng mười độ ấy có tác dụng ít hơn nhiều, vì ở đó $1/T$ thay đổi ít hơn.

::: figure fig:fas-ten-degrees {fig=p2-06-ten-degrees width=0.8}
Một phản ứng nhanh lên bao nhiêu lần từ 25 đến 35 °C, theo phương trình Arrhenius. "Nhanh gấp đôi" chỉ đúng với năng lượng hoạt hoá 53 kJ/mol. $\ce{N2O5}$ nhanh lên 3,9 lần.
:::

Đây là lí do bạn có tủ lạnh. Từ 20 xuống 5 °C, một phản ứng có 50 kJ/mol chậm đi 3 lần, và một phản ứng có 80 kJ/mol chậm đi 6 lần. Không có gì dừng lại. Mọi thứ chỉ mất nhiều thời gian hơn.

::: check chk:the-line-of-arrhenius
1. Hai phản ứng cho hai đường thẳng trong đồ thị $\ln k$ theo $1/T$, một đường dốc và một đường thoải. Phản ứng nào có rào năng lượng cao hơn? Phản ứng nào nhanh lên nhiều hơn nhờ mười độ?
2. Đường thẳng của @eq:fas-arrhenius-line gặp trục đứng ở đâu, tại $1/T = 0$? Bạn có đo được ở đó không?
3. Điều gì sai khi bạn đặt nhiệt độ tính bằng độ Celsius vào $1/T$?
4. Một phản ứng toả nhiều nhiệt. Điều này cho bạn biết gì về tốc độ của nó?
:::

Có một điều trong mục này hẳn làm bạn thấy vướng. Ta vẽ một ngọn đồi cho $\ce{N2O5}$ và nói rằng một phân tử phải leo qua nó. Nhưng phương trình hoá học có hai phân tử ở vế trái, còn phương trình tốc độ phản ứng thì nói là một. Ai đúng?
