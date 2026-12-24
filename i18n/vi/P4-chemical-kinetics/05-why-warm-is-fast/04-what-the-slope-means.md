---
title: Độ dốc có nghĩa là gì
source: content/P4-chemical-kinetics/05-why-warm-is-fast/04-what-the-slope-means.md
source_hash: 81c70291
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một bình đựng một chất khí đang phân huỷ, và đường thẳng của bạn nói 50 kJ/mol. Hãy chỉ vào một phân tử trong bình. Nó có năng lượng hoạt hoá 50 kJ/mol không?

Nó có *một* năng lượng, và năng lượng này thay đổi mỗi khi nó gặp một phân tử khác. Lúc này có thể là 1 kJ/mol, lát nữa là 9. Nó không có nhiệt độ, không có đường thẳng và không có độ dốc. Con số 50 đến từ nhiều bình ở nhiều nhiệt độ, mỗi bình có một đám đông phân tử nhiều vô kể. Vậy con số ấy nói điều gì đó về các đám đông. Nó nói gì?

::: figure fig:war-one-molecule {fig=p4-05-one-molecule-has-no-slope width=1}
Ba thứ dễ lẫn với nhau. Năng lượng thuộc về một phân tử ở một thời điểm. Rào năng lượng thuộc về một giai đoạn, như một độ cao trên con đường của nó. Năng lượng hoạt hoá thuộc về một mẫu chất, như một độ dốc của các hằng số đo được.
:::

## Hãy định nghĩa thứ bạn đo {#sec:war-define}

Chúng ta cần một định nghĩa không phụ thuộc vào hình ảnh nào về một ngọn đồi. Hãy lấy thứ bạn đo được, sự thay đổi của $\ln k$ theo nhiệt độ, và đặt tên cho nó.

::: definition def:war-measured-slope (Năng lượng hoạt hoá là một độ dốc) {lean="none: định nghĩa của một đại lượng đo được"}
*Năng lượng hoạt hoá* của một phản ứng ở nhiệt độ $T$ là
$$ E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T} = -R\,\frac{\mathrm{d}\ln k}{\mathrm{d}(1/T)}. $$ {#eq:war-measured-slope}
:::

Nếu đường ấy thẳng thì đây chính là $E_\mathrm{a}$ của @law:war-arrhenius, như nhau ở mọi nhiệt độ. Nếu nó cong thì @eq:war-measured-slope vẫn dùng được. Nó cho độ dốc của tiếp tuyến, và độ dốc này có giá trị khác ở một $T$ khác. Vậy từ nay "năng lượng hoạt hoá" cần có một nhiệt độ bên cạnh, cũng như một tốc độ cần có một thời điểm.

::: figure fig:war-slope-is-local {fig=p4-05-slope-is-local width=0.85}
Một đường hơi cong, và hai tiếp tuyến. Độ dốc là 65 kJ/mol ở 300 K và 73 ở 400 K. Tính cho $k \propto T^{10}\,\mathrm{e}^{-E_0/(RT)}$ với $E_0$ = 40 kJ/mol, một trường hợp tự đặt ra và cong mạnh.
:::

## Hai trung bình {#sec:war-two-means}

Bây giờ là câu hỏi của mục này. Hãy xếp các phân tử của mẫu theo năng lượng của chúng. Những phân tử có năng lượng $E_i$ chiếm phần $p_i$ của tất cả, và ta cho mỗi phân tử trong số đó phản ứng với hằng số tốc độ riêng $\kappa_i$. Với một phân tử lười thì $\kappa_i$ bằng 0, và với một phân tử giàu thì nó lớn. Hằng số bạn đo được là trung bình trên tất cả:
$$ k = \sum_i p_i\,\kappa_i. $$ {#eq:war-mean-of-constants}

Nhiệt độ làm gì ở đây? Trong hình ảnh này, nó không làm gì cả với một phân tử đơn lẻ. Một phân tử có 60 kJ/mol không biết bình có ấm hay không. Nhiệt độ chỉ quyết định có bao nhiêu phân tử có 60 kJ/mol. Các phần dịch chuyển, còn các $\kappa_i$ đứng yên.

::: law law:war-tolman (Năng lượng hoạt hoá là hiệu của hai trung bình) {lean="none: một tổng các hàm mũ, lấy đạo hàm từng số hạng; giả thiết về các hằng số được nêu ra chứ không chứng minh"}
Cho các phần tuân theo $p_i \propto \mathrm{e}^{-E_i/(RT)}$, và cho các $\kappa_i$ không thay đổi theo nhiệt độ. Khi đó
$$ E_\mathrm{a} = \overline{E}_\text{phản ứng} - \overline{E}_\text{tất cả}. $$ {#eq:war-tolman}

Đó là năng lượng trung bình của các phân tử *có phản ứng*, trừ đi năng lượng trung bình của *tất cả* các phân tử.
:::

::: derivation der:war-tolman (Hai trung bình từ đâu ra) {lean="none: một tổng các hàm mũ, lấy đạo hàm từng số hạng"}
1. Các phần cộng lại bằng một, nên $p_i = \mathrm{e}^{-E_i/(RT)}/q$ với $q = \sum_j \mathrm{e}^{-E_j/(RT)}$.
2. Lấy logarit rồi lấy đạo hàm. Phần đầu cho $E_i/(RT^2)$. Với phần thứ hai, $\mathrm{d}\ln q/\mathrm{d}T = \sum_j p_j E_j/(RT^2)$, và tổng này là năng lượng trung bình của tất cả các phân tử. Vậy
$$ \frac{\mathrm{d}\ln p_i}{\mathrm{d}T} = \frac{E_i - \overline{E}_\text{tất cả}}{RT^2}. $$ {#eq:war-share-moves}
Phần của những phân tử giàu hơn trung bình thì tăng, và các phần khác thì co lại.
3. Lấy đạo hàm của $k = \sum p_i\kappa_i$ rồi chia cho $k$:
$$ RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T} = \frac{\sum p_i\kappa_i\,(E_i - \overline{E}_\text{tất cả})}{\sum p_i\kappa_i} = \frac{\sum p_i\kappa_i E_i}{\sum p_i\kappa_i} - \overline{E}_\text{tất cả}. $$
4. Trong phân số cuối, mỗi năng lượng được tính với trọng số $p_i\kappa_i$. Đó là mức độ thường xuyên mà các phân tử có năng lượng này phản ứng. Vậy phân số ấy là năng lượng trung bình của những phân tử có phản ứng.
:::

Richard Tolman viết về ý nghĩa này vào năm 1920 [@tolman1920], và mệnh đề mang tên ông. Chúng tôi mới thấy nhan đề bài báo của ông, chưa thấy bài báo.

Hãy thử với trường hợp đơn giản nhất. Các năng lượng trải ra như ở P2, với mật độ $\frac{1}{RT}\mathrm{e}^{-E/(RT)}$ (@eq:fas-energy-of-meetings). Một phân tử phản ứng nếu nó có ít nhất $E_0$ = 50 kJ/mol, và tất cả những phân tử ấy phản ứng dễ như nhau.

- Tất cả các phân tử: năng lượng trung bình là $RT$, tức là 2,5 kJ/mol ở 25 °C.
- Những phân tử có phản ứng: chúng là phần đuôi ở trên 50. Phần đuôi của đường cong này có cùng dạng với cả đường cong, chỉ bị dời đi. Vậy trung bình của chúng là $E_0 + RT$, tức là 52,5 kJ/mol.
- Hiệu là $E_0$: 50 kJ/mol.

::: figure fig:war-those-that-react {fig=p4-05-energies-of-those-that-react width=1}
Tất cả các phân tử, và những phân tử có phản ứng, mỗi nhóm vẽ với cùng một diện tích. Hai trung bình là 2,5 và 52,5 kJ/mol ở 25 °C. Trong mẫu, nhóm thứ hai chỉ là một trong $6 \times 10^8$. Trục bị cắt giữa 20 và 45.
:::

Điều này làm nhiều người ngạc nhiên. Phân tử trung bình trong số có phản ứng *không* có 50 kJ/mol. Nó có nhiều hơn. Độ dốc là 50 vì đám đông cũng có một ít, và độ dốc đo *khoảng cách* giữa hai thứ.

::: figure fig:war-distance {fig=p4-05-distance-of-two-means width=0.85}
Hai trung bình theo nhiệt độ. Chúng cùng đi lên, nên khoảng cách của chúng vẫn là 50 kJ/mol. Trong mô hình này, đường Arrhenius là đường thẳng.
:::

::: figure fig:war-move-the-crowd {fig=p4-05-move-the-crowd width=1 interactive=move-the-crowd}
Làm ấm chất khí. Đường cong trải rộng ra, và cả hai trung bình dời sang phải. Hãy nhìn khoảng cách giữa chúng, và nhìn phần đã sẵn sàng.
:::

## Khi số lần gặp cũng được tính {#sec:war-root-of-t}

Trong một chất khí thật, các lần gặp cũng nhiều lên một chút, theo $\sqrt{T}$. Độ dốc có thấy điều đó không?

::: example ex:war-root-of-t (Một thừa số căn của T)
Cho $k = B\sqrt{T}\,\mathrm{e}^{-E_0/(RT)}$. $E_\mathrm{a}$ là gì, và năm điểm của năm 1921 có cho thấy dấu căn không?

$\ln k = \ln B + \tfrac12 \ln T - E_0/(RT)$. Theo @eq:war-measured-slope,
$$ E_\mathrm{a} = RT^2\left(\frac{1}{2T} + \frac{E_0}{RT^2}\right) = E_0 + \tfrac12 RT. $$ {#eq:war-root-of-t}
Ở 25 °C, $\tfrac12RT$ là 1,2 kJ/mol, và ở giữa khoảng nhiệt độ của năm 1921 nó là 1,3.

*Năm điểm.* Hãy khớp cả hai dạng. Đường thẳng thường cho $E_\mathrm{a}$ = 103,6. Có dấu căn ở trước, cũng các điểm ấy cho $E_0$ = 102,3 kJ/mol. Giữa 25 và 65 °C, hai đường cong không chỗ nào khác nhau quá khoảng 0,05 phần trăm, còn các điểm phân tán 4 phần trăm.
:::

::: figure fig:war-root {fig=p4-05-root-of-t width=0.85}
Hai dạng, khớp với cùng các điểm, rồi chia dạng này cho dạng kia. Thang của trục là một phần mười của một phần trăm. Độ phân tán của các điểm đo được sẽ gấp bốn mươi lần chiều cao của hình này.
:::

Không ai thấy được dấu căn trong những dữ liệu như thế. Vậy dữ liệu không nói cho bạn biết 103,6 hay 102,3 là "độ cao của ngọn đồi". Và chúng cũng không cần phải nói. $E_\mathrm{a}$ là thứ bạn đã đo. $E_0$ thuộc về một mô hình, và một mô hình khác cho một $E_0$ khác từ cùng các điểm ấy. Các chênh lệch vào cỡ $RT$, chừng 1 đến 5 kJ/mol. Với một ước lượng nhanh, chúng không đáng kể. Khi bạn so một độ dốc đo được với một rào năng lượng tính ra, chúng đáng kể.

::: pitfall pit:war-top-of-the-hill (Độ dốc không phải là đỉnh của một ngọn đồi)
"Năng lượng hoạt hoá là năng lượng nhỏ nhất mà một phân tử cần có." Câu này có trong nhiều sách, và với năm đầu tiên thì nó đủ tốt. Nó hỏng theo ba cách. Độ dốc là một trung bình trên một đám đông, chứ không phải một giới hạn cho một phân tử. Nó khác độ cao của rào năng lượng vài kJ/mol. Và nếu nhiều giai đoạn cùng góp phần thì nó không nhất thiết gần với độ cao của rào *nào* cả. Mục tiếp theo có những độ dốc nhỏ hơn 0, mà không ngọn đồi nào thấp hơn chân của chính nó.
:::

::: check chk:what-the-slope-means
1. Một bình có độ dốc đo được là 80 kJ/mol ở 300 K. Tất cả các phân tử có năng lượng trung bình 10 kJ/mol. Năng lượng trung bình của những phân tử có phản ứng là bao nhiêu?
2. Bạn làm bình ấm lên mười độ. Điều gì xảy ra với một phân tử đang có 60 kJ/mol ở thời điểm này? Điều gì xảy ra với số phân tử như thế?
3. Trong một phản ứng, mọi phân tử phản ứng dễ như nhau, dù giàu hay nghèo. Năng lượng hoạt hoá của nó là bao nhiêu?
4. Những câu nào trong @fig:war-check-means là đúng?
:::

::: figure fig:war-check-means {fig=p4-05-check-what-it-means width=1}
Cho câu hỏi kiểm tra số 4. Ba câu về năng lượng hoạt hoá.
:::
