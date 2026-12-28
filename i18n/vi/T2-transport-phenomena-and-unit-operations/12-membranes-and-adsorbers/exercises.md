---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/exercises.md
source_hash: 11a568b7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Hãy bắt đầu mỗi bài bằng câu hỏi "hai bên có gì?". Nếu không nói gì thêm thì nhiệt độ là 25 °C, $RT$ là 2,48 kJ/mol, biển có 35 g/L và 26 bar, và 1 kWh là 3,6 MJ. Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:mbr-parts {level=1 kind=computation}
Một hỗn hợp lí tưởng được tách thành các chất tinh khiết. Một mol hỗn hợp cần ít nhất bao nhiêu công?

- *(a)* Hai chất với phần bằng nhau.
- *(b)* Ba chất với phần bằng nhau.
- *(c)* 90 phần trăm chất này và 10 phần trăm chất kia.
- *(d)* Trường hợp nào trong ba là đắt nhất, và vì sao đó không phải là (c)?
:::

::: exercise exr:mbr-three-pressures {level=1 kind=computation}
Nước của một cái giếng mặn có 5 g/L muối và áp suất thẩm thấu 4 bar. Một cái màng cho loại nước này có $A$ = 3,0 L/(m² h bar) và $B$ = 0,20 L/(m² h). Các con số là bịa ra.

- *(a)* Ở 3, 8 và 14 bar, bao nhiêu nước đi qua mỗi mét vuông? Câu trả lời đầu tiên có nghĩa là gì?
- *(b)* Ở 8 và 14 bar, trong nước ngọt có bao nhiêu muối? Hãy bỏ qua muối ở phía nước ngọt, như trong @ex:mbr-flux.
- *(c)* Ở 14 bar, cần bao nhiêu mét vuông để có 600 L trong một giờ?
- *(d)* Hãy vẽ đường của dòng nước. Nó cắt mức 0 ở đâu, và khác đường của biển ở @fig:mbr-push-against-the-salt thế nào?
:::

::: exercise exr:mbr-read-exit {level=1 kind=data views=true}
@fig:mbr-problem-front cho thấy lối ra của một tầng hạt 1,5 m. Đường cong là bịa ra.

- *(a)* *Đường cong:* Khi nào lối ra đạt 5 phần trăm so với lối vào, khi nào đạt một nửa, và khi nào đạt 95 phần trăm?
- *(b)* *Kí hiệu:* Điểm giữa của ranh giới đi nhanh bao nhiêu? Ranh giới dài bao nhiêu, tính từ 5 đến 95 phần trăm?
- *(c)* Nếu đổi tầng ở 5 phần trăm thì bao nhiêu phần của tầng hạt đã được dùng?
- *(d)* *Các hạt:* Hãy vẽ tầng hạt lúc 24 giờ thành một hàng chỗ ngồi. Đánh dấu các chỗ đầy, các chỗ trống và phần ở giữa.
:::

::: figure fig:mbr-problem-front {fig=t2-12-problem-front width=1}
Cho @exr:mbr-read-exit. Nồng độ ở lối ra của một tầng hạt 1,5 m, so với nồng độ ở lối vào.
:::

::: exercise exr:mbr-well {level=1 kind=computation}
Một lít nước của một cái giếng khác có 3,0 g muối ăn, ngoài ra không có gì. Muối ăn có 58,44 g/mol.

- *(a)* Trong một lít có bao nhiêu mol hạt?
- *(b)* $\Pi$ lớn bao nhiêu, nếu dung dịch là lí tưởng?
- *(c)* Mét khối nước ngọt đầu tiên cần ít nhất bao nhiêu công, theo kWh?
- *(d)* So với biển thì ít hơn bao nhiêu lần?
:::

::: exercise exr:mbr-how-much-holds {level=1 kind=computation}
Một tầng hạt có 500 kg zeolite của @fig:mbr-loading-curves. Trong một khí khô ở 21 °C, carbon dioxide có áp suất 0,12 bar. Hãy bỏ qua phần nitơ cũng đậu xuống.

- *(a)* Khi đầy, tầng hạt giữ bao nhiêu mol carbon dioxide? Như thế là bao nhiêu kilôgam? Ở áp suất này zeolite giữ được 2,83 mol/kg.
- *(b)* Sau đó tầng hạt được làm ấm lên 100 °C, và carbon dioxide tinh khiết đi ra ở 1 bar. Lúc ấy zeolite vẫn giữ 1,90 mol/kg. Bao nhiêu đã đi ra?
- *(c)* Bao nhiêu phần của lượng nạp đầy được trả lại?
- *(d)* Bạn có thể thay đổi gì để lấy lại được nhiều hơn?
:::

## Hai ý cùng một lúc

::: exercise exr:mbr-top-of-the-curve {level=2 kind=derivation}
Với hai chất, công tối thiểu là $W = RT\left(x\ln\frac1x + (1-x)\ln\frac1{1-x}\right)$. @fig:mbr-least-work-curve vẽ nó.

- *(a)* Lấy đạo hàm theo $x$, và chỉ ra rằng đường cong cao nhất ở $x = \frac12$.
- *(b)* Chia $W$ cho $x$. Kết quả có nghĩa là gì?
- *(c)* Chỉ ra rằng khi $x$ nhỏ, cái giá ở (b) gần bằng $RT\left(\ln\frac1x + 1\right)$. Với 1 phần trăm, công thức này khớp đến đâu?
- *(d)* @eq:mbr-first-drop không có "+ 1". Số ấy từ đâu ra?
:::

::: exercise exr:mbr-half-the-film {level=2 kind=computation}
*Trở lực nào?* Một nhà máy muốn 40 L/(m² h) từ biển. Màng có $A$ = 1,0 L/(m² h bar), và màng đứng yên có $k$ = 86,4 L/(m² h).

- *(a)* Hệ số dồn $\mathrm e^{J/k}$ lớn bao nhiêu, và áp suất thẩm thấu ở sát mặt màng là bao nhiêu?
- *(b)* Nhà máy cần áp suất bao nhiêu?
- *(c)* Một tấm lưới tốt hơn làm cho màng đứng yên mỏng đi một nửa. Bây giờ cần áp suất bao nhiêu?
- *(d)* Thay vì tấm lưới, bạn mua một cái màng có $A$ = 2,0. Bây giờ cần áp suất bao nhiêu?
- *(e)* Với dòng nước này, mua thứ nào thì lợi hơn, và với loại dòng nước nào thì câu trả lời đảo ngược?
:::

::: exercise exr:mbr-two-temperatures {level=2 kind=data views=true}
Bảng cho biết một loại zeolite giữ được bao nhiêu carbon dioxide, theo mol/kg. Dòng 21 °C được tính từ các phương trình khớp với số đo [@buchner2026], còn dòng 100 °C là một mô hình.

| Áp suất, bar | 0,1 | 0,5 | 1 | 2 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 21 °C | 2,71 | 3,76 | 4,23 | 4,66 | 5,05 |
| 100 °C | 0,41 | 1,34 | 1,90 | 2,44 | 3,06 |

- *(a)* *Đường cong:* Hãy vẽ cả hai dòng vào một hình.
- *(b)* Lấy lại được bao nhiêu nếu đi từ 2 bar xuống 0,1 bar ở 21 °C? Còn ở 100 °C?
- *(c)* Lấy lại được bao nhiêu nếu làm ấm tầng hạt từ 21 °C lên 100 °C ở 1 bar? Còn nếu đồng thời hạ xuống 0,1 bar?
- *(d)* *Kí hiệu:* Phương trình đơn giản nhất cho một đường cong như thế là $q = q_\mathrm m\,bp/(1 + bp)$. $q_\mathrm m$ và $b$ nói gì về chất rắn? Khi ấm lên, đại lượng nào trong hai thay đổi?
- *(e)* *Các hạt:* Ở (b), tầng hạt ấm giữ được ít hơn mà lại trả nhiều hơn một chút. Hãy nói vì sao, bằng chỗ ngồi và người ngồi.
:::

::: exercise exr:mbr-one-person {level=2 kind=estimation}
Một người ở nhà dùng khoảng 100 L nước ngọt mỗi ngày. Đó là số tròn của chúng tôi, và ở một số nước con số thật cao hơn gấp đôi.

- *(a)* Trong một năm, một nhà máy lọc nước biển cần bao nhiêu điện cho người này?
- *(b)* Hãy đổi nó thành một công suất không đổi, tính bằng W. Ở nhà, thứ gì cần chừng ấy?
- *(c)* Đun bay hơi hết chỗ nước ấy một lần thì cần bao nhiêu nhiệt?
- *(d)* Con số của bạn đã bỏ qua những gì?
:::

::: exercise exr:mbr-one-long-two-short {level=2 kind=context}
Bạn có chất rắn đủ cho 2 m tầng hạt. Ranh giới dài 0,4 m và đi 0,18 m mỗi ngày.

- *(a)* Bạn dựng một tầng 2 m. Sau bao nhiêu ngày thì có vết đầu tiên, và bao nhiêu phần đã được dùng?
- *(b)* Bạn dựng hai tầng 1 m, dùng hết tầng này rồi mới đến tầng kia, mỗi tầng chạy một mình. Cả hai dùng được bao nhiêu ngày?
- *(c)* Bạn mắc hai tầng 1 m nối tiếp nhau, giữa chúng có một chỗ lấy mẫu. Bạn chỉ thay tầng thứ nhất khi lối ra của nó đặc bằng lối vào. Lúc ấy tầng thứ hai trở thành tầng thứ nhất. Với cách này, bao nhiêu phần của mỗi tầng được dùng?
- *(d)* Có một tầng hạt không bao giờ được để lọt chất ấy, dù chỉ một giờ. Bạn chọn cách nào trong ba cách, và vì sao? Cái giá của cách ấy là gì?
:::

::: exercise exr:mbr-why-purer {level=2 kind=derivation}
Hãy lấy @eq:mbr-two-fluxes, và gọi nồng độ muối ở sát mặt màng là $c_\mathrm w$.

- *(a)* Nước ngọt chỉ gồm những gì đi qua, nên $c_\mathrm p = J_\mathrm s/J_\mathrm w$. Chỉ ra rằng $c_\mathrm p = Bc_\mathrm w/(J_\mathrm w + B)$.
- *(b)* Công thức cho gì khi $J_\mathrm w$ tăng vô hạn, và cho gì khi nó tiến về 0? Kết quả thứ hai có hợp lí không?
- *(c)* Bây giờ thêm chỗ dồn vào: với một cái màng tốt, $c_\mathrm w\approx c_\mathrm b\,\mathrm e^{J/k}$. Khi ấy $c_\mathrm p\approx Bc_\mathrm b\,\mathrm e^{J/k}/J$. Với dòng nước nào thì nước sạch nhất?
- *(d)* Điều này nói gì về câu "ép mạnh hơn, nước sạch hơn"?
:::

## Cho một buổi tối dài

::: exercise exr:mbr-a-cut {level=3 kind=derivation}
Một mol hỗn hợp lí tưởng, trong đó một chất có phần $x$, được tách thành hai sản phẩm có phần $y$ và $z$ của cùng chất ấy. Hãy viết $h(x) = x\ln\frac1x + (1-x)\ln\frac1{1-x}$.

- *(a)* Sản phẩm thứ nhất nhận phần $\theta$ của tổng số mol. Tìm $\theta$ từ một cân bằng.
- *(b)* Chỉ ra rằng công tối thiểu là $RT\,[h(x) - \theta h(y) - (1-\theta)h(z)]$.
- *(c)* Hãy thử công thức với cái tháp ở @ex:mbr-least-work.
- *(d)* Một khí ống khói có 12 phần trăm carbon dioxide. Một cỗ máy lấy ra 90 phần trăm lượng này dưới dạng khí tinh khiết. Tính công tối thiểu cho một mol và cho một tấn carbon dioxide.
:::

::: exercise exr:mbr-two-in-a-row {level=3 kind=derivation}
Trước một cái màng có hệ số $A$ là một màng đứng yên có hệ số $k$. Dòng nước có áp suất thẩm thấu $\Pi$. Hãy bỏ qua muối trong nước ngọt.

- *(a)* Chỉ ra rằng muốn có dòng nước $J$ thì cần áp suất $\Delta p = J/A + \Pi\,\mathrm e^{J/k}$.
- *(b)* Lấy đạo hàm rồi nghịch đảo nó. Chỉ ra rằng mỗi bar thêm vào cho thêm dòng nước $1/(1/A + (\Pi/k)\,\mathrm e^{J/k})$.
- *(c)* Hãy đọc (b) như hai trở lực mắc nối tiếp. Cái nào là của màng, cái nào là của màng đứng yên?
- *(d)* Tính cả hai với $A$ = 1,0 L/(m² h bar), $k$ = 86,4 L/(m² h) và 26 bar, khi dòng nước gần bằng 0 và khi là 65 L/(m² h).
- *(e)* Với dòng nước nào thì hai trở lực bằng nhau?
:::

::: exercise exr:mbr-speed-of-a-point {level=3 kind=derivation}
Trong @thm:mbr-front-speed, cả ranh giới có chung một tốc độ. Bây giờ hãy cho mỗi nồng độ một tốc độ riêng. Khí chảy với $u$, tính bằng thể tích trên mỗi mét vuông tầng hạt và mỗi giây. Nó có nồng độ $c$, và chất rắn bên cạnh nó giữ $q(c)$.

- *(a)* Hãy nhìn một lát của tầng hạt nằm giữa hai điểm của ranh giới có nồng độ $c$ và $c + \mathrm dc$. Chỉ ra rằng điểm có nồng độ $c$ đi với tốc độ $u/(\rho_\mathrm b\,\mathrm dq/\mathrm dc)$. Hãy bỏ qua khí ở giữa các hạt.
- *(b)* Một đường cong lượng giữ dốc ở đầu và phẳng ở cuối. Những điểm nào đi nhanh hơn, điểm có nồng độ nhỏ hay điểm có nồng độ lớn? Khi tầng hạt được làm đầy, ranh giới thay đổi ra sao?
- *(c)* Nếu làm trống chính tầng ấy bằng khí sạch thì ranh giới thay đổi ra sao?
- *(d)* Đường lượng giữ nào cho mọi điểm cùng một tốc độ?
- *(e)* Trong tầng hạt ở @ex:mbr-front, chất rắn của một mét khối giữ 2300 mol. Khí ở giữa các hạt có khoảng 7 mol. Bỏ qua phần này có đúng không?
:::

::: exercise exr:mbr-last-tenth {level=3 kind=computation}
Từ không khí, bạn có thể bắt một nửa lượng carbon dioxide, hoặc 90 phần trăm, hoặc tất cả. Công tối thiểu cho mỗi tấn bắt được là 126, 133 và 137 kWh.

- *(a)* Tính công tối thiểu cho *phần mười cuối cùng*, từ 90 đến 100 phần trăm, cho mỗi tấn của riêng phần ấy.
- *(b)* Khí bị bắt ở các mặt giữ khí. Mỗi mét đường đi lấy cùng một tỉ phần của những gì còn lại. Quãng dài $L$ lấy một nửa. Muốn lấy 90, 99 và 99,9 phần trăm thì quãng ấy phải dài bao nhiêu?
- *(c)* Muốn có một tấn, bao nhiêu mét khối không khí ở 25 °C và 1,013 bar phải đi qua cỗ máy, khi bắt 50 phần trăm và khi bắt 90 phần trăm? Không khí có 425 phần trong một triệu.
- *(d)* Những cỗ máy thật cho không khí không cố bắt cho hết. Hãy nói vì sao, dùng (a), (b) và (c).
:::

::: exercise exr:mbr-hand-pump {level=3 kind=context}
*Điều này có đúng được không?* Trên mạng có người rao một cái bơm tay nhỏ. "Bơm có màng và ép với 3 bar. Nó biến nước biển thành nước uống, cho thuỷ thủ và cho người đi biển."

- *(a)* Ở 3 bar, màng làm gì với nước biển? Tính dòng nước với $A$ = 1,0 L/(m² h bar).
- *(b)* Có người đã thử, và nước *có* đi ra. Cái màng ấy phải thế nào?
- *(c)* Nước có nhiều nhất bao nhiêu muối thì 3 bar vẫn còn ép qua được? Áp suất thẩm thấu tỉ lệ với lượng muối.
- *(d)* Nước đi ra từ một cái bơm như thế trông trong veo. Bạn phải biết những gì trước khi có ai uống nó, và ai tìm ra được những điều ấy?
:::

::: exercise exr:mbr-break-it {level=3 kind=data}
*Làm cho nó gãy.* Quy tắc $\Pi = cRT$ dành cho dung dịch loãng. Đây là hệ số thẩm thấu $\varphi$ của muối ăn ở 25 °C [@pitzer1984]. Với chúng, áp suất thẩm thấu gần bằng $24{,}7\times2b\varphi$, theo bar, trong đó $b$ là số mol muối cho mỗi kilôgam nước.

| $b$, mol/kg | 0,5 | 1 | 2 | 3 | 4 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\varphi$ | 0,922 | 0,935 | 0,984 | 1,045 | 1,114 | 1,272 |

- *(a)* Tính áp suất thẩm thấu lí tưởng và áp suất thật cho mỗi cột.
- *(b)* Nước biển gần với cột thứ nhất. Nước muối đặc sau khi đã lấy đi một nửa nước gần với cột thứ hai. Ở đó quy tắc lí tưởng cho kết quả cao quá hay thấp quá?
- *(c)* Quy tắc lí tưởng tình cờ đúng ở giữa hai cột nào? Hai hiệu ứng nào triệt tiêu nhau ở đó?
- *(d)* Một nhà máy muốn lấy nhiều nước đến mức nước muối đặc đạt 6 mol/kg, gần chỗ muối bắt đầu rơi ra. Quy tắc lí tưởng làm nhà máy tính sai bao nhiêu? Với một cái màng, điều đó có nghĩa là gì?
:::
