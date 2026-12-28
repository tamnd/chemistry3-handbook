---
title: Khử kích thước tự chọn
source: content/M3-materials-chemistry/05-choosing-by-numbers/02-taking-out-the-free-size.md
source_hash: 55b476cc
translator: agent:vi-2026-12
reviewed_by: ""
---
Kích thước tự chọn đứng ở hai chỗ. Nó làm chi tiết cứng vững hơn, và nó làm chi tiết nặng hơn. Nếu tính được nó từ câu thứ nhất thì bạn đặt được nó vào câu thứ hai, và thế là nó biến mất. Cái còn lại là một khối lượng chỉ phụ thuộc vào vật liệu.

Ta làm việc này ba lần: cho một thanh bị kéo, cho một cây sào bị uốn và cho một tấm bị uốn. Lần nào các bước cũng như nhau. Kết quả thì không.

## Một thanh chịu kéo {#sec:idx-rod-pulled}

::: derivation der:idx-rod (Thanh nhẹ nhất mà vẫn cứng vững khi bị kéo) {lean="none: hai dòng đại số với các số dương"}
Một thanh dài $L$, tiết diện $A$ bị kéo bằng lực $F$. Từ $\sigma = E\varepsilon$ ta có $F/A = E\,\delta/L$, nên độ cứng vững của nó là $S = F/\delta = EA/L$.

*Điều kiện cho kích thước tự chọn.* $A = SL/E$.

*Mục đích.* $m = \rho A L$.

*Đặt cái thứ nhất vào cái thứ hai.*

$$
m = S L^2 \cdot \frac{\rho}{E}
$$ {#eq:idx-rod}
:::

Hãy nhìn hai phần của phương trình này. $SL^2$ là công việc. Nó như nhau với mọi vật liệu, và không ai chọn được nó. $\rho/E$ là vật liệu, và ở đây không còn gì của công việc. Vậy thanh nhẹ nhất làm bằng vật liệu có giá trị lớn nhất của

$$
M_1 = \frac{E}{\rho}.
$$ {#eq:idx-m1}

Đó cũng là điều người ta đoán: cứng vững và nhẹ thì lấy cái này chia cho cái kia. Bây giờ hãy tính nó cho vài kim loại.

::: example ex:idx-three-slopes (Bốn kim loại, một giá trị)
*Thép 1025 có $E = 200$ GPa và $\rho = 7{,}86$ g/cm³. Hợp kim nhôm 6061-T6 có 68,3 GPa và 2,71 g/cm³. Hợp kim titanium Ti-6Al-4V có 110 GPa và 4,43 g/cm³. Hợp kim magnesium AZ31B-H24 có 44,8 GPa và 1,77 g/cm³ [@milhdbk1994a; @milhdbk1994b]. Hãy tính $M_1$ cho cả bốn.*

*Thực hiện.* Với GPa và g/cm³, ta được $200/7{,}86 = 25{,}4$, rồi $68{,}3/2{,}71 = 25{,}2$, rồi $110/4{,}43 = 24{,}8$, và $44{,}8/1{,}77 = 25{,}3$.

*Nhìn lại.* Các môđun chênh nhau hơn bốn lần, vậy mà bốn giá trị khớp nhau trong khoảng ba phần trăm. Trong một thanh bị kéo, các kim loại này *tốt ngang nhau*. "Thép cứng vững hơn, nên khung thép nhẹ hơn" là sai, và "nhôm nhẹ hơn, nên khung nhôm nhẹ hơn" cũng sai. Đằng sau đó có lí do gì không? Chúng tôi không biết lí do đơn giản nào. Ta coi đó là một sự thật về bốn thứ này, còn đồng, với 12,3, thì không theo.
:::

## Một cây sào bị uốn {#sec:idx-pole-bent}

Bây giờ đến công việc của cuộc đánh cuộc. Khi cây sào bị uốn, phía trên ngắn lại và phía dưới dài ra, như ở phần giữa của @fig:idx-three-views. Ở khoảng giữa có một hàng giữ nguyên chiều dài. Một thớ nằm gần hàng ấy hầu như chẳng làm gì. Một thớ nằm ngoài xa thì bị kéo nhiều, và nó còn kéo lại bằng một cánh tay đòn dài. Vậy khoảng cách đến giữa được tính *hai lần* cho vật liệu, một lần vì độ dãn và một lần vì cánh tay đòn.

Con số cộng tất cả những điều ấy cho cả một mặt cắt là *mômen quán tính của tiết diện*, viết là $I$. Với cây sào tròn đặc bán kính $r$, nó là

$$
I = \frac{\pi r^4}{4}.
$$ {#eq:idx-round}

Trong bốn bậc của $r$, hai bậc đến từ diện tích và hai bậc đến từ khoảng cách. Và một cây sào nằm trên hai giá đỡ, có tải ở giữa, có độ cứng vững

$$
S = \frac{48\,E\,I}{L^3}.
$$ {#eq:idx-three-point}

Ta lấy công thức này từ sách về dầm, và ở đây không dẫn ra con số 48. Nhưng hãy thử nó. Đơn vị là $\unit{N/m^2}\times\unit{m^4}/\unit{m^3} = \unit{N/m}$, đúng như phải có. Và sào dài hơn thì kém cứng vững hơn, kém nhiều: dài gấp đôi thì chỉ còn một phần tám.

::: derivation der:idx-pole (Cây sào nhẹ nhất mà vẫn cứng vững khi bị uốn) {lean="none: đại số với các số dương, công thức của dầm được nêu ra mà không chứng minh"}
*Điều kiện cho kích thước tự chọn.* Đặt $I$ vào $S$, bạn có $S = 12\pi E r^4/L^3$. Hãy giải ra $r^2$, vì ngay sau đây ta cần $r^2$:

$$r^2 = \left(\frac{S L^3}{12\pi E}\right)^{1/2}$$

*Mục đích.* $m = \rho\,\pi r^2 L$.

*Đặt cái thứ nhất vào cái thứ hai.*

$$
m = \left(\frac{\pi S L^5}{12}\right)^{1/2} \cdot \frac{\rho}{E^{1/2}}
$$ {#eq:idx-pole}
:::

::: figure fig:idx-two-to-one {fig=m3-05-from-two-equations-to-one width=1}
Bán kính có mặt trong cả hai phương trình. Khi nó biến mất, công việc và vật liệu đứng cạnh nhau, mỗi bên có dấu ngoặc của mình.
:::

Dấu căn đây rồi. Vật liệu tốt nhất cho một cây sào bị uốn có giá trị lớn nhất của

$$
M_2 = \frac{E^{1/2}}{\rho}.
$$ {#eq:idx-m2}

Vì sao ở đây môđun lại kém quan trọng hơn? Vì bề dày là một công cụ quá mạnh. Cây sào có môđun còn một nửa không cần tiết diện gấp đôi. Nó chỉ cần gấp 1,4 lần, vì dày thêm một chút là cứng vững thêm rất nhiều. Còn *khối lượng riêng* thì bạn phải trả đủ.

::: definition def:idx-index (Chỉ số hiệu năng) {concept=performance-index lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Chỉ số hiệu năng** là phần chỉ chứa tính chất của vật liệu trong phương trình của mục đích, viết sao cho giá trị lớn hơn thì tốt hơn. Nó thuộc về một công việc: về một chức năng, một điều kiện, một mục đích và một kích thước tự chọn.
:::

::: example ex:idx-tent-pole (Cuộc đánh cuộc)
*Hai giá đỡ cách nhau 0,50 m, tải 100 N ở giữa, võng 10 mm. Cây sào thép tròn đặc dày bao nhiêu và nặng bao nhiêu, và những cây khác nặng bao nhiêu?*

*Những gì đã biết.* $S = \qty{1.0e4}{N/m}$ và $L = \qty{0.50}{m}$.

*Cách làm.* Tính $I$ từ @eq:idx-three-point, rồi $r$, rồi $m$. Với các vật liệu khác thì dùng chỉ số.

*Thực hiện, cho thép.*

$$I = \frac{SL^3}{48E} = \frac{\qty{1.0}{}\times10^4 \times \qty{0.125}{}}{48 \times 200\times10^9}\ \unit{m^4} = \qty{1.30e-10}{m^4}$$

$$r = \left(\frac{4I}{\pi}\right)^{1/4} = \qty{3.59}{mm}, \qquad m = \qty{7.86}{} \times \pi \times \qty{0.359}{}^2 \times 50 = \qty{159}{g}$$

*Thực hiện, cho gỗ thông.* Công việc như nhau, nên khối lượng tỉ lệ với $1/M_2$. Với thép, $M_2 = \sqrt{200}/7{,}86 = 1{,}80$, và với gỗ thông, $\sqrt{9{,}2}/0{,}46 = 6{,}59$. Vậy cây sào gỗ thông có $159 \times 1{,}80/6{,}59 = 43$ g.

| Vật liệu | $E$ / GPa | $\rho$ / g cm⁻³ | $M_2$ | Đường kính / mm | Khối lượng / g |
| --- | ---: | ---: | ---: | ---: | ---: |
| thép 1025 | 200 | 7,86 | 1,80 | 7,2 | 159 |
| hợp kim titanium Ti-6Al-4V | 110 | 4,43 | 2,37 | 8,3 | 121 |
| hợp kim nhôm 6061-T6 | 68,3 | 2,71 | 3,05 | 9,4 | 94 |
| hợp kim magnesium AZ31B-H24 | 44,8 | 1,77 | 3,78 | 10,4 | 76 |
| gỗ thông lodgepole | 9,2 | 0,46 | 6,59 | 15,5 | 43 |
| sợi carbon trong nhựa | 181 | 1,6 | 8,41 | 7,4 | 34 |

*Nhìn lại.* Cây gậy gỗ thông dày gấp đôi thanh thép mà khối lượng chỉ bằng 27 phần trăm. Đơn vị của $M_2$ thật lạ, $\unit{GPa^{1/2} cm^3/g}$. Không sao cả. Ta chỉ dùng *tỉ số* của hai giá trị, mà tỉ số thì không có đơn vị.
:::

Vậy người bạn thứ hai thắng, hơn gần bốn lần. Hãy lấy dự đoán của bạn ra. Bạn có chọn một phần tư không? Nếu bạn chọn "nặng bằng nhau" thì cũng nhiều người nghĩ như bạn, vì khi chịu *kéo*, gỗ thông đúng là không hơn thép: $M_1$ là 20,0 so với 25,4.

Các giá trị của gỗ là cho những mẩu nhỏ, sạch, không có mắt gỗ, đo dọc thớ [@woodhandbook2021]. Cây gậy thật thì có mắt gỗ. Và tên của loài cây này có một câu chuyện. Người dân vùng núi Rocky dựng những căn lều lớn, tiếng Anh gọi là *lodge*, bằng những thân cây cao và thẳng của nó, vì vậy nó có tên là thông *lodgepole*, thông làm sào lều [@wikipedialodgepole2026]. Họ đã thắng cuộc từ lâu trước khi có ai viết ra công thức.

## Một tấm bị uốn {#sec:idx-plate-bent}

::: derivation der:idx-plate (Tấm nhẹ nhất mà vẫn cứng vững khi bị uốn) {lean="none: đại số với các số dương, công thức của dầm được nêu ra mà không chứng minh"}
Một cái kệ có chiều dài $L$ cố định và chiều sâu $b$ cố định. Chỉ bề dày $t$ là tự chọn. Với mặt cắt dẹt như thế, $I = b t^3/12$, và @eq:idx-three-point cho $S = 4Ebt^3/L^3$.

*Điều kiện cho kích thước tự chọn.* $t = \left(\dfrac{S L^3}{4Eb}\right)^{1/3}$.

*Mục đích.* $m = \rho\, b\, t\, L$.

*Đặt cái thứ nhất vào cái thứ hai.*

$$
m = L^2 b^{2/3}\left(\frac{S}{4}\right)^{1/3} \cdot \frac{\rho}{E^{1/3}}
$$ {#eq:idx-plate}
:::

Bây giờ là căn bậc ba, và chỉ số là

$$
M_3 = \frac{E^{1/3}}{\rho}.
$$ {#eq:idx-m3}

Bạn có thể thấy các dấu căn từ đâu ra mà chẳng cần đại số. Hãy lấy khối lượng gấp đôi, rồi hỏi chi tiết đã cứng vững thêm bao nhiêu.

::: figure fig:idx-free-size {fig=m3-05-free-size-decides width=1 interactive=free-size-decides}
Ba chi tiết, và khối lượng gấp đôi làm được gì. Thanh bị kéo cứng vững gấp đôi. Cây sào cứng vững gấp bốn, vì nó lớn lên cả chiều rộng lẫn chiều cao. Tấm thì gấp tám, vì mọi vật liệu thêm vào đều chồng lên trên. Trong hình động, bạn chọn chi tiết và khối lượng của nó.
:::

Quy tắc thật ngắn. Khi độ cứng vững tăng theo luỹ thừa $n$ của khối lượng thì trong chỉ số có căn bậc $n$ của môđun. Kích thước tự chọn giúp càng nhiều thì bạn càng ít cần một vật liệu cứng vững, và một vật liệu *nhẹ* càng đáng giá.

::: figure fig:idx-three-ratios {fig=m3-05-three-ratios width=1}
Bảy chất rắn và ba chỉ số, mỗi chỉ số so với thép. St là thép 1025, Ti hợp kim titanium, Al hợp kim nhôm, Mg hợp kim magnesium, Ao alumina đặc [@munro1997], Pi gỗ thông lodgepole, CF sợi carbon trong nhựa, đo dọc sợi [@wikipediaspecificmodulus2026].
:::

## Không danh sách nào là đúng nhất {#sec:idx-no-list}

Hãy lần theo các nét đậm ở @fig:idx-order. Thép đứng thứ ba cho một thanh bị kéo, và đứng cuối cho một tấm. Gỗ thông đi ngược lại, từ chỗ cuối lên chỗ đầu. Chẳng có gì xảy ra với các vật liệu. Chỉ có công việc đã đổi.

::: figure fig:idx-order {fig=m3-05-order-changes width=1}
Vẫn bảy chất rắn ấy, theo ba thứ hạng. Con số cạnh các chữ cái là chỉ số cho công việc đó.
:::

Vậy một câu hỏi như "vật liệu nào tốt nhất?" không có câu trả lời, và không phải vì chúng ta biết quá ít. Câu hỏi ấy chưa hỏi xong. Hãy nói công việc, và sẽ có một danh sách. Với một chi tiết có kích thước tự chọn khác, bạn lập một danh sách mới, cũng bằng ba bước ấy:

1. viết điều kiện thành một phương trình, và giải ra kích thước tự chọn;
2. viết mục đích thành một phương trình;
3. đặt cái thứ nhất vào cái thứ hai, và xem còn lại gì của vật liệu.

::: check chk:idx-derive
::: figure fig:idx-check-free {fig=m3-05-check-what-is-free width=1}
Bốn chi tiết. "Độ dốc" hỏi về dấu căn: 1, 2 hoặc 3 ứng với $E$, $E^{1/2}$ hoặc $E^{1/3}$.
:::

::: figure fig:idx-check-shelf {fig=m3-05-check-derive-for-a-shelf width=1}
Một cái kệ sách.
:::

1. Hãy điền hai cột của @fig:idx-check-free. Cả bốn chi tiết đều phải cứng vững và nhẹ.
2. Cái kệ ở @fig:idx-check-shelf làm bằng gỗ sồi trắng, $E = 12{,}3$ GPa và $\rho = 0{,}76$ g/cm³ [@woodhandbook2021]. Có người mời mua một cái kệ hợp kim nhôm cũng võng ít như thế. Cái nào nhẹ hơn, và nhẹ hơn mấy lần?
3. Trong @eq:idx-pole, chiều dài đứng với số mũ $5/2$. Sào dài hơn có làm đổi *thứ hạng* của các vật liệu không?
4. Có người dùng $E/\rho$ cho một cây sào lều. Cái sai này ưu ái những vật liệu nào?
:::
