---
title: Một chiếc lược gồm các vạch
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/01-a-comb-of-lines.md
source_hash: 57c7f805
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử trong chất khí thì bay, và vừa bay vừa quay. Q1 đã tìm ra những cách quay nào được phép (@law:vib-rotor). Mục này biến chúng thành một phổ, rồi đi ngược lại: từ phổ về độ dài.

## Cái thang giãn ra, chiếc lược thì không {#sec:rgd-ladder-and-comb}

Trong tập này, năng lượng được viết dưới dạng số hạng phổ, nghĩa là đã chia cho $hc$. Vì vậy chúng có đơn vị cm⁻¹, và mang một dấu ngã trên đầu. Các mức của cây gậy khi ấy là
$$ \tilde F(J) = \tilde B\,J(J+1), \qquad J = 0, 1, 2, \ldots $$ {#eq:rgd-levels}
Chúng bằng 0, 2, 6, 12 và 20 lần một con số. Tất cả những gì thuộc về phân tử, các nguyên tử và độ dài của nó, đều nằm trong con số này.

::: definition def:rgd-rotational-constant (Hằng số quay) {lean="none: một định nghĩa"}
**Hằng số quay** của một phân tử có moment quán tính $I$ là
$$ \tilde B = \frac{h}{8\pi^2 c\,I}. $$ {#eq:rgd-constant}
Có dấu ngã thì đó là một số sóng tính bằng cm⁻¹. Không có dấu ngã thì $B = c\tilde B$ là chính đại lượng ấy viết thành tần số, tính bằng héc.
:::

Moment quán tính lớn cho $\tilde B$ nhỏ, nên một phân tử nặng hoặc dài có các mức nằm sát nhau. Với carbon monoxide, $\tilde B$ là 1,92 cm⁻¹, và $B$ là 57,6 GHz.

Bây giờ một photon đến. Theo quy tắc ở Chương 2, phân tử được đi lên một bậc, từ $J$ lên $J + 1$, và không xa hơn. Photon phải mang đến hiệu của hai mức:
$$ \tilde F(J+1) - \tilde F(J) = \tilde B\,\bigl[(J+1)(J+2) - J(J+1)\bigr] = 2\tilde B\,(J+1). $$
Các bậc là 2, 4, 6, 8 lần $\tilde B$. Chúng lớn dần, và lớn dần *đều đặn*. Vì vậy các vạch cách đều nhau, dù các mức thì không (@fig:rgd-levels-and-lines).

::: law law:rgd-lines (Chiếc lược của một phân tử quay) {evidence=lab:vib-co-and-its-lines lean="none: phép dẫn ra nằm trong bài"}
Một phân tử thẳng, cứng và có lưỡng cực thì hấp thụ ở
$$ \tilde\nu = 2\tilde B\,(J+1), \qquad J = 0, 1, 2, \ldots $$ {#eq:rgd-lines}
Ở đây $J$ là trạng thái xuất phát. Vạch đầu tiên đứng ở $2\tilde B$, và vạch nào cũng cách vạch kế tiếp đúng bằng chừng ấy.
:::

::: figure fig:rgd-levels-and-lines {fig=p5-03-levels-apart-lines-even width=1}
Bên trái, phân tử ở bốn cách quay đầu tiên. Ở giữa, các mức của nó: khoảng cách lớn dần. Bên phải, các vạch: mỗi mũi tên đã thành một răng, và các răng cách đều nhau. Bốn kiểu nét và các chữ cái cho thấy mũi tên nào làm ra răng nào. Tính ra cho carbon monoxide.
:::

Đây là chỗ khó đầu tiên của chương, nên bạn hãy nói lại một lần bằng lời của mình. Một mức là một chỗ trên cái thang. Một vạch là *hiệu* của hai chỗ. Không bao giờ có phân tử nào "đang ở một vạch".

## Từ một cái răng đến một độ dài {#sec:rgd-tooth-to-length}

Với hai nguyên tử, moment quán tính là $m_\mathrm{r}R^2$, trong đó khối lượng rút gọn là $m_\mathrm{r} = m_1m_2/(m_1+m_2)$ (@eq:vib-inertia). Hãy đưa nó vào @eq:rgd-constant, và dùng đơn vị khối lượng nguyên tử, picômét và cm⁻¹. Mọi hằng số gộp lại thành một con số:
$$ R^2 = \frac{\qty{168576}{}}{m_\mathrm{r}\,\tilde B}. $$ {#eq:rgd-length}

::: example ex:rgd-co-length (Liên kết của carbon monoxide)
Vạch đầu tiên của $\ce{^{12}C^{16}O}$ đứng ở 115 271,202 MHz [@jplco2026]. Liên kết dài bao nhiêu?

Trước hết là ước đoán. Tổng bán kính của hai nguyên tử nhỏ nằm giữa 100 và 150 pm.

Phép tính. Chia tần số cho $c$ = 29 979,2458 MHz cm. Vạch nằm ở 3,845033 cm⁻¹, nên $\tilde B$ = 1,922517 cm⁻¹. Hai khối lượng là 12 và 15,994915 u, và $m_\mathrm{r}$ = 6,856209 u. Khi ấy
$$ R^2 = \frac{\qty{168576}{}}{\qty{6.856209}{} \times \qty{1.922517}{}} = \qty{12789}{}, \qquad R = \qty{113.09}{}\ \mathrm{pm}. $$

*Điều này nghĩa là:* một vạch và hai khối lượng cho độ dài với năm chữ số. Nếu vạch sai một phần triệu thì $R$ chỉ đổi nửa phần triệu. Các khối lượng cũng chính xác như vạch. Cái giới hạn chúng ta là mô hình, chứ không phải máy.
:::

::: figure fig:rgd-from-gap-to-length {fig=p5-03-from-gap-to-length width=1}
Con đường từ một chiếc lược đến một độ dài. Mỗi ô là một bước tính, và các con số là của carbon monoxide. Bạn cũng có thể đi từ phải sang trái: từ một độ dài đến một chiếc lược.
:::

@fig:rgd-longer-bond cho bạn tự tay đi cả hai chiều. Hãy đổi độ dài, rồi đổi các khối lượng. Liên kết dài hơn làm chiếc lược khít lại, và nguyên tử nặng hơn cũng thế.

::: figure fig:rgd-longer-bond {fig=p5-03-longer-bond-closer-comb width=1 interactive=longer-bond-closer-comb}
Liên kết dài hơn, chiếc lược khít hơn. Ở trên là phân tử, ở dưới là các vạch của nó đến 50 cm⁻¹. Mọi chiếc lược đều tính ra cho một cây gậy cứng, bằng @eq:rgd-lines và @eq:rgd-length.
:::

## Đó là độ dài nào? {#sec:rgd-which-length}

Một bảng ghi 112,83 pm cho chính liên kết ấy [@huberherzberg2026]. Có phải một trong hai con số sai không?

Không. Các nguyên tử không bao giờ đứng yên, kể cả ở trạng thái thấp nhất (@def:vib-zero-point-energy). Trong lúc phân tử quay một vòng, liên kết dao động nhiều lần, khoảng 75 lần ở $J$ = 7, nên chuyển động quay chỉ cảm thấy một giá trị trung bình. Sườn thung lũng ở phía ngắn lại dốc hơn ở phía dài, nên giá trị trung bình nằm hơi ra ngoài điểm thấp nhất. Chúng ta viết $R_0$ cho độ dài lấy từ hằng số của trạng thái thấp nhất, và $R_\mathrm{e}$ cho điểm thấp nhất của thung lũng. Với carbon monoxide, $R_0$ = 113,09 pm và $R_\mathrm{e}$ = 112,83 pm.

Bạn không lấy được $R_\mathrm{e}$ từ một chiếc lược. Bạn còn cần chiếc lược của một phân tử dao động mạnh hơn, và Chương 5 sẽ tìm ra nó. Cho đến lúc ấy: khi có người nói với bạn độ dài của một liên kết với năm chữ số, hãy hỏi đó là độ dài *nào*.

## Quay quanh điểm nào? {#sec:rgd-middle}

Một cây gậy ném lên thì quay quanh khối tâm của nó. Điểm ấy nằm gần đầu nặng hơn (@fig:rgd-middle-of-mass). Trong carbon monoxide, carbon cách nó 64,6 pm còn oxygen cách nó 48,5 pm. Trong hydrogen chloride, chlorine (clo) chỉ cách nó 3,6 pm. Ở đó gần như chỉ có hydrogen chạy, và khối lượng rút gọn 0,98 u cũng nói như vậy: nó gần bằng khối lượng của hydrogen.

::: figure fig:rgd-middle-of-mass {fig=p5-03-middle-of-mass width=1}
Điểm đứng yên trong lúc phân tử quay, ở hydrogen chloride và ở carbon monoxide. Các khoảng cách được tính từ $R_0$ và các khối lượng, và hai phân tử được vẽ theo cùng một tỉ lệ. Độ lớn của các hình tròn không có ý nghĩa gì.
:::

Điều này có ích. Nếu bạn thay một nguyên tử chạy trên một vòng rộng, chiếc lược thay đổi mạnh. Nếu bạn thay một nguyên tử nằm gần điểm đứng yên, chiếc lược hầu như không hay biết. Mục 3 cần cả hai trường hợp.

## Thêm một neutron {#sec:rgd-one-neutron}

Bây giờ trở lại dự đoán của bạn. Trong $\ce{^{13}C^{16}O}$, các electron vẫn như cũ, nên liên kết vẫn như cũ. Khối lượng rút gọn lớn hơn, 7,1724 thay vì 6,8562 u. Vậy $\tilde B$ nhỏ đi theo tỉ số $6{,}8562/7{,}1724 = 0{,}9559$, và vạch đầu tiên phải giảm từ 115,27 xuống 110,19 GHz. Các vạch *xích lại gần nhau*.

Vạch thật đứng ở 110,201 GHz [@jplcatalog2026]. Ước đoán đúng đến một phần mười nghìn, và phần lệch nhỏ còn lại là thật: phân tử nặng hơn dao động ít hơn một chút, nên độ dài trung bình của nó ngắn hơn một chút, 0,006 pm. Các kính thiên văn vô tuyến nghe được cả hai vạch từ cùng một đám mây. Vì vậy chúng đếm được có bao nhiêu ¹³C bên cạnh ¹²C, ở rất xa, giữa các vì sao.

::: check chk:rgd-read-the-length
@fig:rgd-check-length cho thấy chiếc lược của hai phân tử tự nghĩ ra, P và Q. Mỗi phân tử có hai nguyên tử.

1. $\tilde B$ của P lớn bao nhiêu?
2. P có khối lượng rút gọn 6,0 u. Liên kết của nó dài bao nhiêu?
3. Liên kết của Q cũng dài như thế. Khối lượng rút gọn của nó lớn bao nhiêu?
4. Bạn sẽ tìm răng thứ sáu của P ở chỗ nào?
:::

::: figure fig:rgd-check-length {fig=p5-03-check-read-the-length width=1}
Cho @chk:rgd-read-the-length. Hai chiếc lược cùng một thang đo. Hai phân tử này là tự nghĩ ra.
:::
