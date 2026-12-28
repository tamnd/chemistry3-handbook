---
title: Đi vòng quanh một hình vuông
source: content/P9-photochemistry/08-excited-molecules-are-new-molecules/02-around-a-square.md
source_hash: 6296d0a9
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đo hằng số acid của một chất chỉ sống vài nanô giây? Muốn chuẩn độ, bạn cần một buret, vài phút và một chất chịu chờ. Förster đã tìm ra một cách không cần thứ nào trong số đó. Ông không đi đến cái góc mà ông không tới được. Ông đi vòng.

## Bốn góc {#sec:nap-four-corners}

Câu chuyện này có bốn chất, và bạn có thể đặt chúng vào bốn góc của một hình vuông. Ở góc dưới bên trái là acid tối, HA. Ở góc dưới bên phải là base tối của nó, A⁻, cùng với proton đã đi vào nước. Ở trên là hai chất kích thích, HA\* và A⁻\*.

Hai cạnh đứng là ánh sáng. Chúng là năng lượng giữa hai bậc thấp nhất của hai trạng thái. Năng lượng này có kí hiệu $E_{00}$, vì nó đi từ bậc số 0 đến bậc số 0. Chúng tôi cho nó theo một mol phân tử. Hai cạnh nằm ngang là việc mất một proton: ở dưới là trong tối, ở trên là trong ánh sáng.

::: figure fig:nap-square {fig=p9-08-around-the-square width=1 interactive=around-the-square}
Chu trình Förster cho 2-naphthol, với các năng lượng tính bằng kJ/mol. Ba cạnh đã biết, và cạnh thứ tư suy ra được. Trên trang web, bạn đi vòng quanh hình vuông từng bước một.
:::

Bạn biết mẹo này. Đó là định luật Hess (@law:hea-hess): đường đi không quan trọng, chỉ điểm đầu và điểm cuối là quan trọng. Từ HA trong tối đến A⁻\* trong ánh sáng có hai đường. Bạn có thể nhận photon trước rồi mất proton sau. Hoặc bạn có thể mất proton trước rồi đưa photon cho base. Hai đường phải tốn như nhau.

::: derivation der:nap-forster (Cạnh thứ tư của hình vuông) {lean="none: một tổng các bước quanh một chu trình, và một phép chia"}
**Ta muốn gì.** Hằng số acid của HA\*, từ hằng số acid của HA và hai năng lượng của ánh sáng.

**Bước 1. Đường thứ nhất.** Đi lên ở bên trái, rồi đi ngang ở trên: $E_{00}(\ce{HA}) + \Delta G^{\circ *}$.

**Bước 2. Đường thứ hai.** Đi ngang ở dưới, rồi đi lên ở bên phải: $\Delta G^\circ + E_{00}(\ce{A-})$.

**Bước 3. Bằng nhau.** Hai đường có cùng điểm đầu và cùng điểm cuối. Vậy
$$ \Delta G^{\circ *} = \Delta G^\circ - \left[E_{00}(\ce{HA}) - E_{00}(\ce{A-})\right] . $$ {#eq:nap-square}

**Bước 4. Từ năng lượng sang p$K_\mathrm{a}$.** Với việc mất một proton, $\Delta G^\circ = -RT\ln K_\mathrm{a} = RT\ln 10 \cdot \mathrm{p}K_\mathrm{a}$, và điều ấy cũng đúng khi có dấu sao. Hãy chia cho $RT\ln 10$, và ta có định luật ở dưới.

**Điều chúng ta đã coi là hiển nhiên.** $E_{00}$ là một năng lượng, và ta đã dùng nó như một năng lượng tự do. Điều này đúng khi một phân tử và dạng kích thích của nó có cùng entropy, hoặc khi hai chênh lệch ấy như nhau ở acid và ở base.

**Kiểm tra.** Nếu acid và base nhận ánh sáng có cùng năng lượng thì ngoặc vuông bằng 0, và ánh sáng không thay đổi acid. Nếu acid cần photon lớn hơn thì ngoặc vuông dương, và p$K_\mathrm{a}$ giảm.
:::

::: law law:nap-forster-cycle (Chu trình Förster) {lean="none: suy ra từ một chu trình, với giả thiết là các entropy bằng nhau"}
**Chu trình Förster** nối một acid, base của nó và các dạng kích thích của hai chất. Nó cho
$$ \mathrm{p}K_\mathrm{a}^* = \mathrm{p}K_\mathrm{a} - \frac{E_{00}(\ce{HA}) - E_{00}(\ce{A-})}{RT\ln 10} . $$ {#eq:nap-forster}
Ở 25 °C, mẫu số là 5,708 kJ/mol.
:::

Vậy quy tắc nhanh là một quy tắc cho mắt. *Nếu base nhận và cho ra ánh sáng có bước sóng dài hơn acid thì ánh sáng làm acid mạnh lên.* Bạn nói được điều này từ hai màu trong một bảng, không cần tính gì.

::: example ex:nap-ten-kilojoules (Một bậc ánh sáng đáng giá bao nhiêu?)
*Câu hỏi.* Acid cần nhiều hơn base của nó 10 kJ/mol để lên cao. p$K_\mathrm{a}$ giảm bao nhiêu? Và với một phần mười electronvôn thì sao?

*Đoán trước đã.* Một đơn vị tốn 5,7 kJ/mol. Vậy 10 kJ/mol là gần hai đơn vị.

*Tính.* $10/5{,}708$ = 1,75 đơn vị. Một electronvôn cho mỗi phân tử là 96,485 kJ/mol, nên 0,1 eV là 9,65 kJ/mol, và đó là 1,69 đơn vị.

*Nhìn lại.* Một phần mười electronvôn ở gần 400 nm là một độ dịch 13 nm. Bạn hầu như không thấy nó trên một phổ. Hằng số acid thì thay đổi 50 lần.
:::

::: figure fig:nap-energies-to-strength {fig=p9-08-energies-to-strength width=1}
Độ giảm của p$K_\mathrm{a}$ theo chênh lệch của hai năng lượng ánh sáng. Đường thẳng là @eq:nap-forster ở 25 °C. Các chấm là những giá trị mà tài liệu cho với ba acid quang và với fluorescein.
:::

## Con số nào là năng lượng ấy? {#sec:nap-which-number}

Bạn đọc $E_{00}$ ở đâu? Không có trong bảng cực đại nào cả. Một phân tử nhận ánh sáng và đáp xuống một bậc cao hơn, nên sự hấp thụ đòi quá nhiều. Nó cho ra ánh sáng và lại đáp xuống một bậc cao hơn, nên sự phát sáng đem đến quá ít. Năng lượng từ bậc thấp nhất đến bậc thấp nhất nằm ở giữa, và một ước lượng thường dùng là trung bình của hai số [@hurley2021; @yucknovsky2025].

::: example ex:nap-from-four-numbers (2-Naphthol từ bốn con số)
*Câu hỏi.* Acid nhận ánh sáng ở 329 nm và phát sáng ở 360 nm. Base có 350 và 425 nm. Trong tối, p$K_\mathrm{a}$ là 9,5. p$K_\mathrm{a}^*$ là bao nhiêu?

*Đoán trước đã.* Cả hai con số của base đều dài hơn. Vậy acid mạnh lên.

*Tính.* Một mol photon mang $119\,627/\lambda$ tính bằng kJ/mol (@eq:mea-mole-of-photons).

| Dạng | sự hấp thụ | sự phát sáng | trung bình |
| --- | --- | --- | --- |
| ArOH | 363,6 | 332,3 | 348,0 |
| ArO⁻ | 341,8 | 281,5 | 311,6 |

Chênh lệch, lấy trước khi làm tròn, là 36,3 kJ/mol, và đó là $36{,}3/5{,}708$ = 6,4 đơn vị. Vậy p$K_\mathrm{a}^* = 9{,}5 - 6{,}4$ = 3,1.

*Nhìn lại.* Tài liệu có 2,8 và 3,3. Ước lượng nằm giữa hai số ấy. Nếu chỉ dùng sự hấp thụ, bạn được 5,7, và nếu chỉ dùng sự phát sáng, bạn được 0,6. *Đừng bao giờ đi quanh hình vuông chỉ với một màu.*
:::

Vì sao hai cách đọc khác nhau nhiều như thế? Một lí do là nước. Nước xoay theo đám mây mới trước khi ánh sáng đi ra, và nó làm việc ấy quanh một base có điện tích mạnh hơn quanh một acid không có điện tích. Trung bình của hai cách đọc làm sai số này còn một nửa, nhưng không xoá được nó. Vậy một p$K_\mathrm{a}^*$ từ các cực đại chỉ tốt đến khoảng một đơn vị. Cách thứ hai là theo dõi sự phát sáng trong khi pH thay đổi, và cách thứ ba là đo xem proton rời đi và quay về nhanh đến đâu [@sulzner2025].

::: figure fig:nap-two-titrations {fig=p9-08-two-titrations width=1}
Hai đường cong cho một phân tử: phần của base theo pH trong tối, và phần mà các phân tử kích thích sẽ đạt tới nếu có đủ thời gian. Khoảng cách giữa hai đường là sự thay đổi của p$K_\mathrm{a}$. Một mô hình với các giá trị của 2-naphthol.
:::

## Ánh sáng có làm mọi acid mạnh lên không? {#sec:nap-every-acid}

Sau một ví dụ như thế thì dễ nghĩ là có. Hãy nhìn lại ngoặc vuông trong @eq:nap-forster. Nó có thể dương, có thể bằng 0, và có thể âm.

*Bằng 0.* Fluorescein là một chất màu vàng lục mạnh và là một acid yếu với p$K_\mathrm{a}$ = 6,4. Trong ánh sáng nó có 6,3. Các tác giả nói thẳng: fluorescein không phải là một acid quang [@hurley2021].

*Âm.* Quinoline là một hệ vòng có một nguyên tử nitơ, và nitơ ấy có thể nhận một proton. Ở phân tử kích thích, đám mây dời *về phía* nitơ, và base mạnh lên. Với một phân tử của họ này, p$K_\mathrm{a}$ của dạng có proton đi từ 4,0 lên 14,1 [@sittig2021]. Ở đây ánh sáng làm *acid yếu đi*, đến mười luỹ thừa của mười. Một số base kích thích thuộc loại này có thể kéo một proton ra khỏi chính nước [@antalicz2023].

::: figure fig:nap-bases {fig=p9-08-bases-get-stronger-too width=1}
Bốn phân tử và việc ánh sáng làm với chúng. Hai phân tử có nhóm OH trên một hệ vòng trở thành acid mạnh hơn. Fluorescein ở yên tại chỗ. Quinoline trở thành một base mạnh hơn.
:::

::: misconception mis:nap-every-acid (Ánh sáng làm mọi acid mạnh lên)
*Vì sao người ta nghĩ vậy.* Các ví dụ nổi tiếng đều như thế, và "nhiều năng lượng hơn" nghe giống như "mạnh hơn".

*Sai ở đâu* (@sec:nap-every-acid). Dấu là do đám mây. Nếu ánh sáng lấy mây khỏi chỗ đang giữ proton thì acid mạnh lên. Nếu ánh sáng đem mây đến đó thì acid yếu đi. Và một acid không nhận ánh sáng, như giấm để ngoài nắng, thì chẳng thay đổi gì cả.

*Một phép thử.* Hãy so sánh các màu. Base có sóng dài hơn acid của nó thì acid mạnh hơn trong ánh sáng. Base có sóng ngắn hơn thì acid yếu hơn.
:::

::: check chk:nap-one-side-missing
Trong @fig:nap-check-square, ba cạnh của hình vuông của một acid tự nghĩ ra có ghi số, tính bằng kJ/mol.

1. Ở cạnh thứ tư là số nào?
2. Phân tử này có phải là một acid quang không?
3. p$K_\mathrm{a}$ là bao nhiêu trong tối, và bao nhiêu trong ánh sáng?
:::

::: figure fig:nap-check-square {fig=p9-08-check-around-the-square width=0.8}
Cho @chk:nap-one-side-missing. Các con số là tự nghĩ ra.
:::
