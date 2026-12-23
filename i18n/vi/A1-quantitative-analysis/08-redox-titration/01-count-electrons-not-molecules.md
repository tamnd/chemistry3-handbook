---
title: Hãy đếm electron, đừng đếm phân tử
source: content/A1-quantitative-analysis/08-redox-titration/01-count-electrons-not-molecules.md
source_hash: 242f6422
translator: agent:vi-2026-12
reviewed_by: ""
---

Một electron không nằm lang thang trong nước. Khi một chất buông nó ra thì một chất khác đã có nó. Vì thế bạn có thể ghi sổ như ở một cửa hàng: đồng xu nào rời một cái ví thì nằm trong cái ví kia.

Đó là tất cả những gì bạn cần cho một phép chuẩn độ. Bạn không cần biết phương trình đã cân bằng. Bạn cần biết mỗi hạt nhường hay lấy bao nhiêu đồng xu.

## Cuốn sổ {#sec:rdx-account}

::: law law:rdx-electron-count (Phép đếm electron) {evidence=lab:rdx-is-it-six lean="none: một định luật của tự nhiên, rằng điện tích không sinh ra và không mất đi, chứ không phải một mệnh đề để chứng minh"}
Khi A nhường electron cho B và không có gì khác tham gia, B lấy đúng bằng số A nhường. Nếu một hạt A nhường $z_\text{A}$ electron và một hạt B lấy $z_\text{B}$ electron thì
$$ z_\text{A}\, n_\text{A} = z_\text{B}\, n_\text{B}. $$ {#eq:rdx-count}
:::

Khi chuẩn độ một acid có một proton bằng một base nhận một proton, cả hai số đều là một. Khi ấy một mol là một mol, và bạn có thể quên định luật này. Với electron thì không được, vì các số ấy hiếm khi là một. Đây là tám hạt mà trong nghề này bạn gặp đi gặp lại.

| Hạt | Nó trở thành | Số electron cho mỗi hạt |
| --- | --- | --- |
| thiosulfate, $\ce{S2O3^2-}$ | một nửa của $\ce{S4O6^2-}$ | nhường 1 |
| sắt(II), $\ce{Fe^2+}$ | $\ce{Fe^3+}$ | nhường 1 |
| vitamin C, $\ce{C6H8O6}$ | $\ce{C6H6O6}$ | nhường 2 |
| iodine, $\ce{I2}$ | $\ce{2I-}$ | lấy 2 |
| oxygen, $\ce{O2}$ | $\ce{2H2O}$ | lấy 4 |
| permanganate, $\ce{MnO4-}$, trong acid | $\ce{Mn^2+}$ | lấy 5 |
| iodate, $\ce{IO3-}$ | $\ce{I-}$ | lấy 6 |
| dichromate, $\ce{Cr2O7^2-}$ | $\ce{2Cr^3+}$ | lấy 6 |

Các số ấy từ đâu ra? Từ số oxi hoá. Trong dichromate, mỗi chromium có +6, trong $\ce{Cr^3+}$ nó có +3, và có hai nguyên tử như thế. Vậy là sáu. Trong thiosulfate, hai nguyên tử lưu huỳnh có trung bình +2, còn trong tetrathionate thì trung bình là +2,5. Không ai nhường được nửa electron. Hai ion thiosulfate ghép lại thành một tetrathionate, và khi làm thế, chúng cùng nhau nhường đi hai electron:
$$ \ce{2S2O3^2- -> S4O6^2- + 2e-} $$ {#eq:rdx-thiosulfate}

Bây giờ là một phép tính không cần phương trình đã cân bằng. Trong một phòng thí nghiệm, người ta chuẩn độ sắt(II) bằng permanganate. Burette đã cho ra 0,200 mmol permanganate. Mỗi ion lấy năm electron, vậy có 1,00 mmol electron đã đi sang. Mỗi ion sắt nhường một, vậy có 1,00 mmol sắt. Bạn không phải hỏi lần nào xem phương trình có bao nhiêu nước hay bao nhiêu acid. @fig:rdx-factor cho thấy ba dòng như thế, và dưới mỗi dòng là phương trình đầy đủ cho ai muốn kiểm tra.

::: figure fig:rdx-factor {fig=a1-08-factor-in-one-line width=1}
Ba phép chuẩn độ, mỗi phép một dòng. Hệ số là số electron này chia cho số electron kia. Phương trình đã cân bằng ở dưới mỗi dòng có cùng hệ số ấy.
:::

Phương trình đầy đủ vẫn có chỗ dùng. Nó cho bạn biết rằng permanganate cần tám $\ce{H+}$ cho mỗi ion, nên không có acid thì phản ứng đi theo đường khác và con số không phải là năm. Cuốn sổ đúng cho những sản phẩm thật sự hình thành, và phải có người biết đó là những sản phẩm nào.

## Qua nhiều bàn tay {#sec:rdx-many-hands}

Trong chai, oxygen không gặp thiosulfate. Có hai chất khác đứng giữa chúng, như trong @fig:rdx-electrons-go.

::: figure fig:rdx-electrons-go {fig=a1-08-electrons-go-through width=1}
Bốn electron trên đường đi từ thiosulfate đến một phân tử oxygen. Manganese và iodine mang chúng đi, mỗi chất qua phản ứng riêng của mình, và mỗi chất kết thúc đúng như khi bắt đầu.
:::

Hãy đi theo bốn electron ấy qua các căn phòng. Một phân tử oxygen lấy cả bốn từ manganese(II). Ở phòng kế tiếp, manganese lấy lại bốn electron từ iodide, và iodine xuất hiện. Ở phòng cuối, iodine lấy bốn electron từ thiosulfate, và iodide lại có mặt. Manganese và iodine mang đi thứ mà chúng được trao, và cuối cùng chúng lại là chính chúng lúc đầu.

Vì thế phần ở giữa biến khỏi cuốn sổ. Bốn ion thiosulfate ứng với một phân tử oxygen, và đây là câu trả lời cho câu hỏi ở trang đầu. Nếu bạn viết 2 thì bạn chỉ nhìn phản ứng cuối cùng, với hai thiosulfate cho một $\ce{I2}$. Đó là cách làm mất hệ số thường gặp nhất.

Với một chuỗi dài bao nhiêu cũng được, bạn cần chất đầu và chất cuối:
$$ n_\text{đầu} = \frac{z_\text{cuối}}{z_\text{đầu}}\; n_\text{cuối}. $$ {#eq:rdx-ends}

Công thức này đúng với một điều kiện. Mỗi người trung gian phải chuyển đi tất cả những gì mình đã lấy, và không ai khác được bỏ thêm đồng xu vào hàng hay lấy bớt ra. Hãy nhớ câu này, vì Mục 8.2 cho thấy hai lỗ hổng trong hàng.

@fig:rdx-count-four cho bạn đếm qua bốn chuỗi, từng bước một. Trên giấy, hãy dùng cái bảng: lấy chất đầu, rồi chất cuối, và chia.

::: figure fig:rdx-count-four {fig=a1-08-count-four-titrations interactive=count-four-titrations width=1}
Bốn phép chuẩn độ được vẽ thành những hàng electron. Hãy đi từng bước và đếm trước khi con số hiện ra. Trong bản in, bạn thấy bước cuối của mỗi phép.
:::

::: check chk:rdx-which-factor
@fig:rdx-check-factor có ba hàng với ô cuối để trống. Ở hàng có dichromate, iodine đứng ở giữa.

1. Điền ba hệ số.
2. Ở hàng nào thì người nghĩ "một đối một" sai với hệ số lớn nhất?
3. Iodine tham gia vào cả ba hàng. Vì sao số của chính nó không bao giờ xuất hiện trong hệ số của hai hàng đầu?
:::

::: figure fig:rdx-check-factor {fig=a1-08-check-which-factor width=1}
Dùng cho phần kiểm tra. Mỗi hàng có một chất đầu, một chất cuối và các số electron của chúng.
:::

## Ai lấy của ai? {#sec:rdx-ladder}

Cuốn sổ cho biết có bao nhiêu electron đi sang. Nó không cho biết chúng có đi hay không. Muốn biết điều đó, bạn có cái thang các thế (@sec:ele-reading). Thế của một cặp, tính bằng vôn, càng cao thì cặp ấy lấy electron càng mạnh. Cũng như trong Tập P2, @fig:rdx-ladder đặt các thế lớn ở dưới, để electron rơi xuống.

::: figure fig:rdx-ladder {fig=a1-08-pairs-on-a-ladder width=1}
Sáu cặp ở 25 °C trong điều kiện chuẩn. Một electron có thể rơi từ bên phải của một bậc xuống bên trái của một bậc thấp hơn. Iodine và iodide ở gần giữa thang. Giá trị của tetrathionate là giá trị mà tập này dùng, các giá trị khác lấy từ @sec:ele-ladder-in-numbers và các bảng chung của tập.
:::

Hãy nhìn bậc của iodine ở 0,534 V. Bên dưới nó có dichromate, permanganate và oxygen, và tất cả đều có thể lấy electron của iodide. Bên trên nó có thiosulfate, chất nhường electron cho iodine. Vậy iodine là người trung gian nhờ chỗ đứng của mình: những chất lấy mạnh thì tạo ra nó, và thiosulfate thì làm nó biến đi.

Cái thang có kèm hai lời cảnh báo. Nó không nói gì về tốc độ. Xét theo chỗ đứng, oxygen của không khí phải làm cho mọi dung dịch iodide hoá nâu, nhưng nó chỉ làm được điều đó sau nhiều ngày. Và các bậc thang là cho điều kiện chuẩn. Ở Mục 8.3, thế bắt đầu chuyển động.
