---
title: Đọc tiêu đề của cột
source: content/F1-mathematics-for-chemists/01-numbers-with-units/01-read-the-head.md
source_hash: 7e2f671b
translator: agent:vi-2026-12
reviewed_by: ""
---

Con số 2,296 trong bảng là gì? Nó không phải là hệ số khuếch tán. Hệ số khuếch tán có đơn vị, còn đây chỉ là một con số trơ trọi. Tác giả đã bỏ đơn vị và một luỹ thừa của mười ra ngoài, để khỏi phải in chúng mười hai lần trong một cột. Phần bỏ ra ấy nằm ở tiêu đề. Đọc bảng nghĩa là đặt nó trở lại.

Đặt lại bằng cách nào? Muốn vậy, bạn phải biết một giá trị có đơn vị thật ra là gì.

## Dấu nhân không ai viết {#sec:uni-hidden-sign}

::: definition def:uni-quantity-value (Giá trị đại lượng) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
**Giá trị đại lượng** là một con số nhân với một đơn vị [@sibrochure2019, section 5.4.1]:
$$ \text{đại lượng} = \text{con số} \times \text{đơn vị}. $$ {#eq:uni-product}
:::

"25 cm" nghĩa là 25 nhân với một xentimét. Dấu nhân có ở đó, chỉ là không ai viết ra. Vậy đơn vị là một thừa số, như chữ $a$ trong $25a$, và bạn làm được với nó mọi việc vẫn làm với một chữ: nhân, giản ước, bình phương. @sec:a-number-times-a-unit cũng bắt đầu từ câu này rồi hỏi phép đo cho ra con số như thế nào.

Một thừa số có thể chuyển sang vế bên kia:
$$ \frac{\text{đại lượng}}{\text{đơn vị}} = \text{con số}. $$ {#eq:uni-number}

Mọi bảng số đều dựa trên bước nhỏ này. Chia 25 cm cho 1 cm, còn lại 25. Chia cho 1 m, bạn được 0,25. Lần nào cũng ra một con số thuần tuý, và bảng chỉ in được những con số thuần tuý.

## Tiêu đề là một vế của phương trình {#sec:uni-head-equation}

Đây lại là một phần của bảng ấy, lần này với tiêu đề viết theo @eq:uni-number:

| $t/\text{°C}$ | 0 | 20 | 25 | 40 | 60 | 80 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $D/(10^{-9}\,\mathrm{m^2/s})$ | 1,130 | 2,022 | 2,296 | 3,240 | 4,772 | 6,582 | 8,623 |

Đây là hệ số khuếch tán của nước ở áp suất thường, do A. J. Easteal và các cộng sự đo năm 1989, được tập hợp cùng kết quả của tám bài báo khác trong [@dietrich2018].

Hãy đọc mỗi ô như một phương trình. Vế trái là tiêu đề của hàng, vế phải là con số:
$$ \frac{D}{10^{-9}\,\mathrm{m^2/s}} = \qty{2.296}{}. $$
$D$ bằng bao nhiêu? Nhân cả hai vế với phần nằm dưới gạch phân số. Phần ấy rời vế trái và sang vế phải:
$$ D = \qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}. $$

Chỉ có thế. Bạn không cần quy tắc nào về chuyện dời dấu phẩy "sang trái" hay "sang phải", và cũng không phải đoán ý tác giả. @fig:uni-head-as-equation vẽ hai bước ấy.

::: figure fig:uni-head-as-equation {fig=f1-01-head-as-equation width=1}
Từ một ô của bảng đến đại lượng. Viết "tiêu đề = con số", rồi tìm đại lượng như giải một phương trình bất kì.
:::

Giờ ta quay về cái bảng ở đầu chương. Tiêu đề của nó là "$D \times 10^9$, m²/s". Hãy đọc theo cùng một cách. Tác giả đã nhân $D$ với $10^9$ và được 2,296 m²/s:
$$ D \times 10^9 = \qty{2.296}{}\,\mathrm{m^2/s}, \qquad\text{nên}\qquad D = \frac{\qty{2.296}{}\,\mathrm{m^2/s}}{10^9} = \qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}. $$
Bình đúng, nếu tác giả theo đúng quy tắc này. Thừa số trong tiêu đề cho biết người ta *đã làm gì* với đại lượng trước khi ghi vào bảng. Nó không bảo bạn làm việc ấy thêm một lần nữa.

## Ba tiêu đề cho một con số {#sec:uni-three-heads}

Quy tắc này tốt, nhưng không phải tác giả nào cũng theo. @fig:uni-three-heads có ba tiêu đề cho cùng một cột số. Sớm muộn bạn sẽ gặp cả ba.

::: figure fig:uni-three-heads {fig=f1-01-three-heads width=1 interactive=read-the-head}
Một con số dưới ba tiêu đề. Ở (a) và (b), luỹ thừa của mười đi với một phần xác định, và chỉ có một cách đọc. Ở (c), nó lơ lửng giữa chừng.
:::

Ở (a), luỹ thừa đi với $D$. Ở (b), nó đi với đơn vị, dưới gạch phân số. Hãy nhìn dấu của số mũ. Ở (a) là $10^9$, ở (b) là $10^{-9}$, vậy mà cả hai nói cùng một điều. Một luỹ thừa chuyển từ tử số xuống mẫu số thì số mũ đổi dấu.

Còn (c) thì không ai biết chắc. Nếu "×10⁹" đi với kí hiệu đứng trước, Bình đúng. Nếu nó đi với đơn vị đứng sau thì đơn vị là $10^9$ m²/s, và An đúng. Một tiêu đề như thế là một cái bẫy, và lỗi không ở người đọc.

Gặp nó thì làm gì? Hãy tìm trong bảng một giá trị mà bạn đã biết. Hoặc hỏi xem độ lớn ấy có thể có hay không. Với $D$, ta sẽ làm việc này trong @sec:the-units-check-the-equation. Còn trong bảng của chính bạn, hãy viết theo (a) hoặc (b), để không ai phải hỏi.

::: example ex:uni-read-head (Hằng số của một chất khí tự phân huỷ)
*Trong một bảng về khí* $\ce{N2O5}$*, tiêu đề của một cột là* $10^5\,k/\mathrm{s^{-1}}$*, và ở 25 °C có con số 3,38 [@daniels1921].* $k$ *bằng bao nhiêu, và độ lớn ấy có thể có không?*

Ô này nói rằng $10^5\,k/\mathrm{s^{-1}} = 3{,}38$. Từ đó tìm $k$:
$$ k = \qty{3.38}{} \times 10^{-5}\,\mathrm{s^{-1}}. $$
Chu kì bán huỷ bằng $\ln 2$ chia cho $k$ (@sec:straight-lines-from-curves), tức là $0{,}693/(\qty{3.38e-5}{1/s}) = \qty{2.05e4}{s}$, hay 5,7 giờ.

*Thử lại:* Cách đọc kia, $3{,}38 \times 10^{5}\,\mathrm{s^{-1}}$, cho chu kì bán huỷ là hai phần triệu giây. Daniels và Johnston đọc áp kế vài phút một lần, suốt nhiều giờ. Nếu khí phân huỷ nhanh như thế thì chẳng còn gì để đọc.
:::

## Số mũ tính cả tiền tố {#sec:uni-prefix-power}

Có một cách viết $D$ không cần luỹ thừa nào của mười: 2,296 µm²/ms. Có phải vẫn là giá trị ấy không?

Tiền tố là một con số. Micrô nghĩa là $10^{-6}$, và mili nghĩa là $10^{-3}$. Nhưng số 2 nhỏ trong µm² đi với cái gì? Quy tắc của SI rất rõ: tiền tố và đơn vị gộp thành một đơn vị mới, và số mũ tính cho cả hai [@sibrochure2019, section 3]:
$$ 1\,\text{µm}^2 = (1\,\text{µm})^2 = (10^{-6}\,\mathrm{m})^2 = 10^{-12}\,\mathrm{m^2}. $$
Đó là một hình vuông cạnh một micrômét, chứ không phải một phần triệu mét vuông. @fig:uni-square-millimetre cho thấy điều tương tự với milimét.

::: figure fig:uni-square-millimetre {fig=f1-01-square-millimetre width=0.85}
Một xentimét vuông, vẽ phóng to. Milimét bằng một phần mười xentimét, nhưng milimét vuông không bằng một phần mười xentimét vuông. Nó bằng một phần mười của một phần mười. Tiền tố nằm dưới số mũ hai thì tính hai lần.
:::

Bây giờ ta kiểm tra:
$$ \qty{2.296}{}\,\frac{\text{µm}^2}{\mathrm{ms}} = \qty{2.296}{} \times \frac{10^{-12}\,\mathrm{m^2}}{10^{-3}\,\mathrm{s}} = \qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}. $$
Đúng là giá trị ấy. Bảng trong bài báo gốc được in với đơn vị này, và ngay dưới tiêu đề, tác giả ghi một đơn vị ấy bằng bao nhiêu m²/s. Việc đó chỉ tốn một dòng, và người đọc không mắc lỗi của An.

Với thể tích, tiền tố tính ba lần. Vậy $\qty{1}{cm^3} = 10^{-6}\,\mathrm{m^3}$, còn một lít, tức $1000\,\mathrm{cm^3}$, bằng $10^{-3}\,\mathrm{m^3}$. Lát nữa bạn sẽ cần cả hai.

@fig:uni-water-three-views ghép mọi thứ lại: bạn thấy gì, các phân tử làm gì, và ta viết điều đó ra sao.

::: figure fig:uni-water-three-views {fig=f1-01-water-three-views width=1}
Nước ở 25 °C, theo ba cách nhìn. Nhìn vào cốc, bạn không thấy gì xảy ra. Phân tử thì đi lang thang. Đại lượng là một con số nhân với một đơn vị, còn bảng chỉ in con số.
:::

::: remark rem:uni-digits (Viết bao nhiêu chữ số?)
Chương này không nói nên ghi bao nhiêu chữ số cho một kết quả. Chúng tôi giữ đủ chữ số để bạn kiểm tra được từng bước. Quy tắc nằm ở @sec:digits-follow-the-doubt.
:::

::: check chk:read-the-head
1. Tiêu đề của một cột là $\eta/(\text{µPa s})$, và trong một ô có 890,0. $\eta$ bằng bao nhiêu Pa s?
2. Một tiêu đề ghi $10^3\,c/(\mathrm{mol/L})$, và một ô có 2,5. $c$ bằng bao nhiêu?
3. Bạn có $c = 0{,}00042$ mol/L và muốn trong ô là 4,2. Hãy viết hai tiêu đề có thể dùng, một với luỹ thừa đứng cạnh $c$ và một với luỹ thừa đứng cạnh đơn vị.
4. Một milimét khối bằng bao nhiêu micrômét khối?
:::
