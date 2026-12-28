---
title: Áp suất hỏi về kích thước
source: content/O3-physical-organic-chemistry/06-transition-states/03-pressure-asks-for-size.md
source_hash: 6e98edef
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiệt độ hỏi về nhiệt và trật tự. Áp suất hỏi một câu giản dị hơn: *Bạn cần bao nhiêu chỗ?*

Hãy nghĩ đến một thang máy đông người. Càng nhiều người chen vào thì đứng sát nhau càng có lợi. Một chất lỏng dưới áp suất cao đối xử với các phân tử của nó cũng như vậy. Cái gì chiếm ít chỗ hơn thì trở nên dễ hơn. Cái gì chiếm nhiều chỗ hơn thì trở nên khó hơn.

## Áp suất hỏi gì {#sec:tsx-what-pressure-asks}

Hãy lấy một mol các chất đầu trong dung môi của chúng, và ghi lại thể tích của tất cả. Bây giờ, trong ý nghĩ, hãy nâng tất cả chúng lên ngọn đèo và ghi lại thể tích lần nữa. Hiệu của hai số ấy là điều mà áp suất cảm thấy được.

::: definition def:tsx-volume-of-activation (Thể tích hoạt hoá) {lean="none: một định nghĩa bằng lời"}
**Thể tích hoạt hoá** $\Delta V^\ddagger$ là thể tích mol riêng phần của trạng thái chuyển tiếp trừ đi thể tích mol riêng phần của các chất đầu. Nó tính cả dung môi ở xung quanh. Nó âm nếu cả hệ ở trên đèo nhỏ hơn ở điểm đầu.
:::

Thể tích mol riêng phần là sự thay đổi của thể tích toàn bộ khi thêm vào một ít chất (@def:pot-partial-molar). Với một chất đựng trong chai thì đo được nó. Với một ngọn đèo thì không. Vậy chúng ta cần một định luật rút $\Delta V^\ddagger$ ra từ các tốc độ.

::: figure fig:tsx-smaller-at-the-pass {fig=o3-06-smaller-at-the-pass width=1}
Chất lỏng dưới một cái pít-tông. Hai phân tử có chung một nửa liên kết đứng gần nhau hơn hai phân tử tự do, và pít-tông hạ xuống một chút. Bước hạ ấy nhỏ quá, không thể nhìn thấy như thế này. Hình vẽ theo mô hình.
:::

::: law law:tsx-pressure (Định luật về áp suất) {evidence=xp:tsx-pressed-flask lean="none: một định luật từ nhiệt động lực học và phương trình Eyring, suy ra ở dưới"}
$$ \left(\frac{\partial \ln k}{\partial p}\right)_T = -\frac{\Delta V^\ddagger}{RT}. $$ {#eq:tsx-pressure}
Một ngọn đèo nhỏ hơn điểm đầu làm cho phản ứng nhanh hơn dưới áp suất. Một ngọn đèo lớn hơn làm nó chậm lại.
:::

::: derivation der:tsx-pressure (Từ độ cao đến áp suất) {lean="none: hai dòng giải tích với các giả thiết vật lí"}
*Bắt đầu từ độ cao.* Phương trình Eyring nói $\ln k = \ln(k_\mathrm{B}T/h) - \Delta G^\ddagger/RT$ (@law:pas-eyring). Nhiệt độ được giữ nguyên, nên chỉ có $\Delta G^\ddagger$ đáp lại áp suất.

*Hỏi xem một năng lượng Gibbs đáp lại thế nào.* Với mỗi chất, $(\partial G/\partial p)_T = V$. Điều này đúng với các chất đầu. Phương trình Eyring coi ngọn đèo như thêm một chất nữa, nên ở đó nó cũng đúng. Trừ đi:
$$ \left(\frac{\partial \Delta G^\ddagger}{\partial p}\right)_T = \Delta V^\ddagger . $$

*Ghép lại.* Đạo hàm của $\ln k$ là $-\Delta V^\ddagger/RT$, và đó chính là @eq:tsx-pressure.

*Với một áp suất hữu hạn.* Nếu $\Delta V^\ddagger$ không đổi theo áp suất thì
$$ \ln\frac{k(p)}{k(0)} = -\frac{\Delta V^\ddagger\,p}{RT}. $$ {#eq:tsx-factor}
*Chúng ta đã giả thiết ở chỗ nào?* Ba lần. Ngọn đèo được coi như một chất cân bằng với điểm đầu. $\Delta V^\ddagger$ được coi là hằng số. Và các nồng độ được coi như không đổi khi nén. Điều cuối cùng không đúng hẳn với một chất lỏng, bạn sẽ thấy ngay sau đây.
:::

::: example ex:tsx-pressure (Một trăm megapascal làm được bao nhiêu?)
*Điều cần tìm.* Thừa số cho $\Delta V^\ddagger = \qty{-10}{cm^3/mol}$ ở 100 MPa và 25 °C. Áp suất ấy bằng khoảng một nghìn lần áp suất của không khí.

*Trước hết là đơn vị.* Một cm³ nhân một MPa là 1 J. Vậy $RT = \qty{2479}{J/mol}$ cũng là 2479 cm³ MPa/mol.

*Thay số.* $\ln(k/k_0) = 10 \times 100/2479 = 0{,}403$, và thừa số là $\mathrm{e}^{0{,}403} = 1{,}50$. Ở 200 MPa nó là $1{,}50^2 = 2{,}24$ (tính với số chưa làm tròn). Với +10 cm³/mol, thừa số ở 100 MPa là $1/1{,}50 = 0{,}67$.

*Hỏi ngược lại.* Thể tích nào làm tốc độ tăng gấp đôi ở 100 MPa? $\Delta V^\ddagger = -2479 \times \ln 2/100 = \qty{-17.2}{cm^3/mol}$.

*Nhìn lại.* 10 cm³ mỗi mol là hơn nửa chỗ của một mol nước (18 cm³). Vậy một thay đổi nhỏ về kích thước cần một áp suất rất lớn mới nhận ra được. Trong một cái bình để hở, bạn có thể quên áp suất đi.
:::

::: figure fig:tsx-press-the-flask {fig=o3-06-factor-against-pressure interactive=press-the-flask width=1}
Thừa số cho bốn thể tích hoạt hoá ở 25 °C, trên một trục luỹ thừa. **Hãy kéo áp suất và thể tích.** Bạn có tìm được một cặp làm cho phản ứng chậm đi mười lần không? Tính bằng @eq:tsx-factor.
:::

## Một trường hợp thật {#sec:tsx-one-real-case}

Trở lại với bức hình mở đầu chương này.

::: experiment xp:tsx-pressed-flask (Một phản ứng dưới pít-tông)
Maleic anhydride kết hợp với 9,10-dimethylanthracene trong toluene, và hai phân tử thành một. Năm 2013 V. D. Kiselev công bố các hằng số tốc độ ở 25 °C cho tám áp suất [@kiselev2013]. Ở áp suất của không khí, $k = \qty{1.92e-2}{L/(mol.s)}$. Ở 260 MPa, $k = \qty{0.199}{L/(mol.s)}$. Logarit của tám hằng số tăng theo áp suất, gần như trên một đường thẳng (@fig:tsx-opening-two-lines).
:::

*Phản ứng nhanh gấp mười lần.* Định luật nói "ở trên đèo thì nhỏ hơn", và nó nói cả nhỏ hơn bao nhiêu.

Ở trang đầu bạn đã chọn "nhanh gấp nhiều lần" chưa? Thế thì có lẽ bạn cũng biết vì sao. Hai phân tử lại gần nhau, và ngọn đèo nhỏ hơn. Chỉ với hai điểm này thì
$$ \Delta V^\ddagger \approx -2479 \times \frac{\ln(\qty{0.199}{}/\qty{0.0192}{})}{260} = \qty{-22.3}{cm^3/mol}. $$
Bài báo lấy độ dốc ở chỗ bắt đầu của đường cong và cho $-23{,}9 \pm 1{,}0$ cm³/mol.

Bây giờ đến giả thiết về các nồng độ. Dưới áp suất, chính toluene co lại, và trong một lít có nhiều chất đầu hơn. Điều này cũng làm phản ứng nhanh hơn, mà chẳng liên quan gì đến ngọn đèo. Bỏ phần ấy đi thì bài báo cho $-21{,}7 \pm 1{,}0$ cm³/mol.

## Một thể tích có hai phần {#sec:tsx-two-parts}

Cái gì ở đây co lại 22 cm³ mỗi mol? "Các phân tử lại gần nhau" là một câu trả lời tốt, nhưng chưa phải toàn bộ câu trả lời.

- *Các chất tham gia.* Một liên kết hình thành đưa hai nguyên tử từ khoảng cách chạm nhau về độ dài của một liên kết. Một liên kết đứt thì làm ngược lại.
- *Dung môi.* Các điện tích lớn lên kéo dung môi vào, và dung môi cần ít chỗ hơn. Các điện tích mất đi thì thả nó ra. Và giữa các phân tử của chất lỏng nào cũng có những lỗ trống.

::: figure fig:tsx-volume-has-two-parts {fig=o3-06-volume-has-two-parts width=1}
Hai phần trong một con số. Phía trên là các chất tham gia: một liên kết hình thành hoặc đứt. Phía dưới là dung môi: các điện tích lớn lên hoặc mất đi. Hai dấu có thể ngược nhau. Hình vẽ theo mô hình.
:::

Với các phản ứng của mình, Kiselev đã tính xem chính các phân tử mất bao nhiêu chỗ. Chỉ có 4 đến 5 cm³ mỗi mol. Phần lớn thể tích đến từ những *lỗ trống* giữa các phân tử. Hai phân tử riêng rẽ cần nhiều chỗ trống xung quanh hơn một phân tử.

Còn một điều bất ngờ nữa. Khi phản ứng xong hẳn, thể tích đã giảm 18,9 cm³ mỗi mol. Ở trên đèo nó đã giảm 21,7 rồi. Vậy ngọn đèo dường như *nhỏ hơn cả sản phẩm*. Không ai vì thế mà bảo rằng các liên kết ở trên đèo ngắn hơn trong sản phẩm. Các lỗ trống trong một chất lỏng không phải là cái thước.

> **Thể tích hoạt hoá nói được gì.** Cái dấu nói áp suất có giúp hay không, và điều đó chắc chắn. "Một liên kết đang hình thành" là một lí do tốt cho dấu trừ, "các điện tích đang lớn lên" là một lí do khác. Một liên kết đã đi được bao xa thì không đọc ra được từ độ lớn của con số.

## Ai nén mạnh đến thế? {#sec:tsx-who-presses}

Nơi sâu nhất của biển có hơn 100 MPa một chút. Chỉ vài phòng thí nghiệm tạo ra áp suất cao hơn thế, bằng máy móc và bằng những người đã học nghề này. Mẫu chỉ là vài giọt, và bình chứa xung quanh thì dày. Nếu một cái bình như thế vỡ, nó có thể làm người đứng cạnh bị thương nặng. Vì thế đây là việc chỉ dành cho người đã được huấn luyện.

::: figure fig:tsx-how-high-pressure-is-made {fig=o3-06-how-high-pressure-is-made width=1}
Ý tưởng trong một hàng. Một cái bơm ép dầu, dầu ép lên một ngăn nhỏ chứa chất lỏng, và ánh sáng chiếu xuyên qua để đếm các phân tử còn lại. Chỉ là hình phác của ý tưởng.
:::

::: figure fig:tsx-check-faster-or-slower {fig=o3-06-check-faster-or-slower width=1}
Dành cho các câu hỏi. Bốn giai đoạn trong một chất lỏng.
:::

::: check chk:tsx-faster-or-slower
1. Trong bốn giai đoạn của @fig:tsx-check-faster-or-slower, giai đoạn nào nhanh hơn dưới áp suất? Ở một trong số đó, hai hiệu ứng ngược nhau. Đó là giai đoạn nào?
2. $\Delta V^\ddagger = \qty{+10}{cm^3/mol}$. Thừa số ở 200 MPa và 25 °C là bao nhiêu?
3. Một người bạn đo được $-12$ cm³/mol và nói: "Vậy liên kết mới đã hình thành được một nửa." Bạn trả lời thế nào?
:::
