---
title: Những đứa con đi đều bước
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/06-daughters-that-keep-step.md
source_hash: 84c9f30e
translator: agent:vi-2026-12
reviewed_by: ""
---

Uranium-238 (urani) cần 4,5 tỉ năm để mất một nửa. Radium-226 (rađi) cần 1600 năm. Vậy mọi radium từ thuở Trái Đất ra đời đã hết từ lâu. Thế mà trong mỗi mẩu đá cổ có uranium đều có radium, và ở đâu không có gì vào hay ra khỏi đá thì với mỗi gam uranium lại có cùng một lượng radium. Ai rót đầy nó, và ai lo cho lượng ấy vừa đúng?

## Một cầu thang mười lăm bậc {#sec:clk-staircase}

Uranium-238 không thành chì trong một cú nhảy. Nó đi xuống một cầu thang, và mỗi bậc là một nuclit có chu kì bán rã riêng.

::: definition def:clk-decay-chain (Chuỗi phân rã) {lean="none: một định nghĩa về từ ngữ, không có gì để chứng minh"}
**Chuỗi phân rã** là một dãy nuclit trong đó mỗi nuclit phân rã thành nuclit tiếp theo, cho đến khi gặp một nuclit bền.
:::

| Bậc | Nuclit | Nó phóng ra | Chu kì bán rã |
| ---: | :--- | :--- | :--- |
| 1 | uranium-238 | alpha | 4,468 × 10⁹ năm |
| 2 | thorium-234 (thori) | beta | 24,16 ngày |
| 3 | protactinium-234 (protactini), phần lớn là hạt nhân kích thích | beta | 1,159 phút |
| 4 | uranium-234 | alpha | 2,455 × 10⁵ năm |
| 5 | thorium-230 | alpha | 7,558 × 10⁴ năm |
| 6 | radium-226 | alpha | 1600 năm |
| 7 | radon-222 (rađon) | alpha | 3,822 ngày |
| 8 | polonium-218 (poloni) | alpha | 3,097 phút |
| 9 | chì-214 | beta | 27,06 phút |
| 10 | bismuth-214 (bitmut) | beta | 19,71 phút |
| 11 | polonium-214 | alpha | 163,5 micrôgiây |
| 12 | chì-210 | beta | 22,20 năm |
| 13 | bismuth-210 | beta | 5,012 ngày |
| 14 | polonium-210 | alpha | 138,4 ngày |
| 15 | chì-206 | không gì cả | bền |

: Chuỗi từ uranium-238 đến chì-206 [@iaealivechart2026]. Những lối phụ hiếm hoi, ít hơn hai trong một nghìn phân rã, đã được bỏ qua. Chu kì bán rã ở dòng 3 là của hạt nhân kích thích.

::: figure fig:clk-staircase {fig=p10-03-uranium-staircase width=1 interactive=uranium-staircase}
Chuỗi phân rã trên bản đồ các nuclit, neutron về bên phải và proton lên trên. Một bước alpha đi xuống hai và sang trái hai. Một bước beta đi lên một và sang trái một. Hình nhỏ cho biết đây là góc nào của cả bản đồ. Trên trang web, bạn có thể xuống cầu thang từng bậc một.
:::

Hãy đếm các bước. Số khối giảm từ 238 xuống 206, tức là 32, và chỉ hạt alpha mang khối lượng đi, mỗi lần 4. Vậy phải có 8 hạt alpha. Chúng sẽ hạ số proton đi 16, từ 92 xuống 76. Chì có 82, nên 6 hạt beta đã nâng nó lên lại. Trong bảng có đúng 8 và 6.

Các chu kì bán rã trên cầu thang này đi từ micrôgiây đến tỉ năm, trải gần 21 luỹ thừa của mười. Người ta sẽ chờ đợi một cảnh hỗn loạn. Điều người ta tìm thấy trong một tảng đá cổ là trật tự hoàn hảo.

## Những dòng bằng nhau {#sec:clk-equal-streams}

Hãy nhìn một bậc. Nuclit của nó được bậc trên tạo ra và mất đi cho bậc dưới. Số nguyên tử của nó tăng chừng nào số đến còn nhiều hơn số đi. Nhiều nguyên tử hơn nghĩa là nhiều phân rã hơn, nên phần mất cũng tăng, cho đến khi đuổi kịp phần thu. Khi ấy con số đứng yên. Nếu bậc trên đều đặn, chuyện này diễn ra ở từng bậc tiếp theo, và cuối cùng mỗi nuclit trong mỗi giây chuyển đi đúng những gì nó nhận.

::: definition def:clk-secular-equilibrium (Cân bằng phóng xạ lâu dài) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một mẹ sống lâu và các con ở trong **cân bằng phóng xạ lâu dài** khi tất cả có cùng độ phóng xạ:
$$ \lambda_1 N_1 = \lambda_2 N_2 = \lambda_3 N_3 = \dots $$ {#eq:clk-equal-activities}
Ta nói rằng các con đi đều bước.
:::

"Lâu dài" ở đây nghĩa là "qua các thời đại". Còn chữ "cân bằng" thì được dùng theo nghĩa rộng. Trong một cân bằng hoá học, mỗi bước cũng chạy ngược lại. Ở đây không có gì chạy ngược. Đó là một trạng thái dừng, như ở giữa một chuỗi phản ứng (@sec:req-steady), và nó cần một mẹ hầu như không thay đổi trong thời gian ta quan sát.

Độ phóng xạ bằng nhau *không* có nghĩa là số nguyên tử bằng nhau. Theo @eq:clk-atoms-behind, số nguyên tử là độ phóng xạ nhân với thời gian sống trung bình, nên con nào sống lâu thì đứng đó thành cả đám đông, còn con nào sống ngắn thì mỗi lúc chỉ có vài nguyên tử. @fig:clk-basins có bức tranh ấy: cùng một dòng nước chảy qua một cái hồ rộng và qua một cái máng hẹp.

::: figure fig:clk-basins {fig=p10-03-narrow-steps-same-flow width=1}
Một dòng sông chảy qua những bể to nhỏ khác nhau. Ở mỗi mép bể, dòng chảy như nhau. Cái khác là có bao nhiêu nước đứng trong bể, và điều đó tuỳ vào nước ở lại bao lâu. Các con số dưới những cái bể là số nguyên tử ứng với một tỉ nguyên tử uranium-238.
:::

Ứng với một tỉ nguyên tử uranium-238 trong một tảng đá cổ kín có 55 000 nguyên tử uranium-234, 358 nguyên tử radium-226 và 5 nguyên tử chì-210. Với radon-222 là 0,0023, nên trung bình phải có 430 tỉ nguyên tử uranium mới gặp được một nguyên tử radon. Tất cả đều có cùng số phân rã mỗi giây. Bây giờ câu hỏi ở đầu mục đã có lời đáp. Uranium rót đầy radium. Và chẳng ai lo cho lượng ấy: nếu có quá ít thì số mất ít hơn số đến, còn nếu có quá nhiều thì số mất nhiều hơn. *Cân bằng tự tìm lấy mình.*

## Bao lâu thì chúng đi đều bước? {#sec:clk-how-long}

Lấy một mẹ hầu như không thay đổi, và bắt đầu khi chưa có con nào. Trong @eq:clk-daughter, hằng số $\lambda_1$ rất nhỏ bên cạnh $\lambda_2$. Khi ấy hàm mũ thứ nhất giữ ở 1 và hiệu ở phía trước là $\lambda_2$, và phần còn lại, viết cho các độ phóng xạ, là

$$ \mathcal{A}_2 = \mathcal{A}_1\left(1 - \mathrm{e}^{-\lambda_2 t}\right). $$ {#eq:clk-grows-in}

Mẹ đã biến mất khỏi phần thời gian. *Chỉ chu kì bán rã của con nói cân bằng đến nhanh ra sao.* Sau một chu kì bán rã của con thì đã có một nửa cân bằng, sau hai chu kì là ba phần tư, và sau 6,6 chu kì là 99 phần trăm.

::: example ex:clk-radon (Radon phía trên radium)
Radon tụ lại phía trên radium đậy kín. Phía trên một gam radium có thể có bao nhiêu radon, và khi nào thì có chừng ấy?

*Nhiều nhất* thì radon có độ phóng xạ của radium, $3{,}66\times 10^{10}$ Bq. Số nguyên tử của nó là con số này nhân với thời gian sống trung bình 5,51 ngày, tức $4{,}76\times 10^{5}$ s:
$$ N = \qty{3.66e10}{}\ \mathrm{s}^{-1}\times \qty{4.76e5}{}\ \mathrm{s} = \qty{1.74e16}{}. $$
Đó là $2{,}9\times 10^{-8}$ mol. Ở dạng khí, tại 0 °C và 1 atm, với 22,4 L/mol, nó chiếm 0,65 mm³, một hạt cát.

*Khi nào?* $1 - (1/2)^{t/3{,}822\,\mathrm{d}} = 0{,}99$ cho $t = 3{,}822\ \mathrm{d}\times\log_2 100 = 25{,}4$ ngày.

*Kiểm tra.* Trong 25 ngày, radium mất 30 nguyên tử trong mỗi triệu. Vậy nói "hầu như không thay đổi" là phải.
:::

::: figure fig:clk-radon-grows {fig=p10-03-radon-grows-in width=1}
Radon phía trên radium được đậy kín vào ngày 0. Sau 3,8 ngày đã có một nửa cân bằng, sau 25 ngày là 99 phần trăm. Đường bên dưới là radon bị tách khỏi radium của nó vào ngày 0. Hai đường luôn cộng lại bằng 1. Tính từ @eq:clk-grows-in.
:::

Hai đường cong ở @fig:clk-radon-grows soi gương nhau, và chúng phải như thế. Đậy kín cùng radium hay bị tách ra, đó vẫn là radon ấy với xác suất ấy. Phần lớn lên trong một lọ đúng bằng phần tàn đi trong lọ kia.

Với cả cầu thang thì con chậm nhất quyết định. Ở đây đó là uranium-234 với 245 500 năm. Sau 6,6 lần khoảng ấy, 1,6 triệu năm, một tảng đá không có gì vào hay ra sẽ đi đều bước, sai không quá một phần trăm. Khi ấy một gam uranium-238 cùng 13 con có $14\times 12{\,}400 = 174{\,}000$ phân rã mỗi giây, gấp mười bốn lần riêng uranium.

Nếu nước mang một nguyên tố ra khỏi đá, hoặc một chất khí thoát ra, thì các bậc bên dưới nó tụt lại sau. Một nhà địa chất thấy các độ phóng xạ không bằng nhau thì biết rằng đã có chuyện gì xảy ra, và nhờ khoảng chênh lớn hay nhỏ mà biết cả chuyện ấy xảy ra cách đây bao lâu. @exr:clk-missing-stair có một tảng đá như thế.

::: figure fig:clk-in-step {fig=p10-03-check-in-step-or-not width=1}
Hai cặp mẹ và con, dùng cho @chk:clk-in-step. Các trục cho độ phóng xạ. Các con số là tự nghĩ ra.
:::

::: check chk:clk-in-step
1. Trong hai cặp ở @fig:clk-in-step, ở cặp nào con đi đều bước với một mẹ hầu như không thay đổi?
2. Chu kì bán rã của con ở cặp A, đọc trên hình, là bao nhiêu?
3. Ở cặp B, cuối cùng con phóng xạ mạnh hơn mẹ một chút. Có phải hình vẽ sai không?
4. Trong một tảng đá cổ, nuclit nào trong bảng ở @sec:clk-staircase có ít nguyên tử nhất?
:::
