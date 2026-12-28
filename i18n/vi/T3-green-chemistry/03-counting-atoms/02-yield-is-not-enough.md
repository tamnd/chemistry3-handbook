---
title: Hiệu suất là chưa đủ
source: content/T3-green-chemistry/03-counting-atoms/02-yield-is-not-enough.md
source_hash: 9282b60a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người đánh mất đồ trên cùng một quãng đường. Một người mất đúng thứ mà kế hoạch đã hứa là sẽ mất. Người kia mất thứ không ai tính trước. Nếu bạn lẫn hai người với nhau thì bạn sửa nhầm chỗ.

## Hai lần mất {#sec:cta-two-losses}

Mức tiết kiệm nguyên tử nói về phần mất *theo kế hoạch*. Phương trình bảo rằng các nguyên tử ấy ra đi, và chúng ra đi cả trong phòng thí nghiệm tốt nhất thế giới. Hiệu suất (@def:yld-yield) nói về phần mất *ngoài kế hoạch*. Những phân tử đáng lẽ phải thành sản phẩm thì không phản ứng, phản ứng thành thứ khác, nằm lại trên giấy lọc hoặc bám vào thành bình.

::: figure fig:cta-two-losses {fig=t3-03-two-losses width=1}
Mười phân tử của mỗi chất phản ứng. Bên trên, phần mất theo kế hoạch: mỗi cặp mới nhả ra một mẩu nhỏ. Bên dưới, phần mất ngoài kế hoạch: trong mười cặp có một cặp không bao giờ thành sản phẩm.
:::

Một chiếc bình tốt hơn, một chất xúc tác tốt hơn hoặc một nhà hoá học cẩn thận hơn có thể chữa lần mất thứ hai. Lần mất thứ nhất thì cần một *phản ứng* khác. Vì thế hai con số phải đứng riêng. Hiệu suất 99 phần trăm không nói gì về lần mất thứ nhất, và mức tiết kiệm nguyên tử 100 phần trăm không nói gì về lần mất thứ hai.

## Lần mất thứ ba {#sec:cta-third-loss}

Còn một lần nữa. Người ta thường cho vào một chất phản ứng nhiều hơn phương trình đòi hỏi, để chắc chắn rằng chất đắt tiền được dùng hết (@def:lim-limiting). Phần thừa cũng không nằm lại trong sản phẩm.

Vậy một kilôgam trên đường từ thùng phuy đến cái chai bị cắt ba lần.

::: figure fig:cta-three-factors {fig=t3-03-three-factors width=1}
Thanh của toàn bộ phần đi vào, bị cắt ba lần. Trước hết là phần dư, rồi đến các nguyên tử không có chỗ, rồi đến các phân tử bị thất lạc. Còn lại là sản phẩm.
:::

::: definition def:cta-rme (Hiệu suất khối lượng phản ứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hiệu suất khối lượng phản ứng** (tiếng Anh: reaction mass efficiency, viết tắt RME) là khối lượng sản phẩm chia cho khối lượng của tất cả các chất phản ứng đã đi vào, không tính dung môi và nước:
$$ \mathrm{RME} = \frac{m_\mathrm{P}}{m_\text{vào}}. $$ {#eq:cta-rme}
:::

::: proposition prop:cta-three-factors (Ba lần cắt, một con số) {lean="none: một tích của ba thương khối lượng, chỉ ra trong bài bằng ba dòng"}
Gọi $m_\mathrm{eq}$ là khối lượng các chất phản ứng mà phương trình đòi hỏi khi chất phản ứng hết được dùng hết, và gọi $m_\text{vào}$ là khối lượng đã đi vào. Khi đó
$$ \mathrm{RME} = \frac{m_\mathrm{eq}}{m_\text{vào}} \times \mathrm{AE} \times Y. $$ {#eq:cta-three-factors}
Cả ba thừa số đều nằm giữa 0 và 1.
:::

Vì sao lại thế? Hãy đi ngược từ sản phẩm. Khối lượng được hứa là $m_\mathrm{eq} \times \mathrm{AE}$, vì AE là phần khối lượng của phương trình có chỗ trong sản phẩm. Khối lượng thật là khối lượng được hứa nhân với $Y$. Vậy $m_\mathrm{P} = m_\mathrm{eq} \times \mathrm{AE} \times Y$, và chia cho $m_\text{vào}$ thì được công thức. Trong đó không có chút hoá học nào. Nó là một chuỗi ba tỉ lệ.

::: example ex:cta-one-step (Người lái xe chở đi những gì)
Phản ứng ở đầu chương có hiệu suất 95 phần trăm và mức tiết kiệm nguyên tử 40 phần trăm. Không chất nào dư. Để được một kilôgam, bao nhiêu phải đi vào, và bao nhiêu rơi vào thùng rác?

Hãy đoán trước. Chất thải ít hơn một kilôgam, hay nhiều hơn?

*Phép tính.* Thừa số thứ nhất là 1. Vậy
$$ \mathrm{RME} = 1 \times \qty{0.40}{} \times \qty{0.95}{} = \qty{0.38}{}, \qquad m_\text{vào} = \frac{\qty{1.00}{}\ \text{kg}}{\qty{0.38}{}} = \qty{2.63}{}\ \text{kg}. $$
Một kilôgam là sản phẩm, nên 1,63 kg là chất thải.

*Nhìn lại.* Nếu hiệu suất hoàn hảo thì $1/0{,}40 = 2{,}50$ kg đi vào, và vẫn có 1,50 kg chất thải. Năm phần trăm của nhà hoá học tốn 0,13 kg. Phương trình tốn 1,50 kg còn lại. Vì vậy nhà hoá học có quyền tự hào về 95 phần trăm, và người lái xe nói đúng về thùng rác.
:::

## Khi thuốc chữa tốn hơn {#sec:cta-cure}

Đây là một cái bẫy mà những nhà hoá học giỏi vẫn bước vào. Có người tìm ra một phản ứng mới với mức tiết kiệm nguyên tử tốt hơn. Nhưng nó chậm, và nó cần một chất phản ứng với lượng dư lớn.

::: example ex:cta-excess (Ba lần cắt viết bằng chữ cái)
Trong A + B → P + W, một mol A nặng 100 g, B nặng 50 g, P nặng 120 g và W nặng 30 g. Nhà hoá học lấy hai mol B cho mỗi mol A. Hiệu suất là 90 phần trăm. Hãy tìm từng lần cắt và hiệu suất khối lượng phản ứng.

*Phép tính.* Phương trình đòi hỏi $100 + 50 = 150$ g, còn $100 + 100 = 200$ g đã đi vào.
$$ \mathrm{RME} = \frac{150}{200} \times \frac{120}{150} \times \qty{0.90}{} = \qty{0.75}{} \times \qty{0.80}{} \times \qty{0.90}{} = \qty{0.54}{}. $$

*Thử lại trên cân.* $0{,}90 \times 120 = 108$ g sản phẩm đến từ 200 g. Và $108/200 = 0{,}54$.

*Nhìn lại.* Lần cắt nào tốn nhất? Phần dư, với thừa số 0,75. Đó chính là lần cắt không ai ghi lên áp phích. Nếu thu lại được 50 g B dư và dùng lần nữa thì chúng không bị tính là mất, và con số tăng lên 0,72.
:::

Một tấm bản đồ cho thấy hai trong ba lần cắt làm việc với nhau thế nào. Hãy lấy một phản ứng không có chất dư. Với mỗi điểm của @fig:cta-lines, số kilôgam chất thải cho một kilôgam sản phẩm là
$$ \frac{1}{\mathrm{AE} \times Y} - 1. $$ {#eq:cta-waste-of-a-step}

::: figure fig:cta-lines {fig=t3-03-lines-of-equal-waste width=1}
Hiệu suất theo mức tiết kiệm nguyên tử. Mọi điểm trên một đường có cùng khối lượng chất thải cho một kilôgam sản phẩm. Phản ứng ở đầu chương đứng tít bên trái và ở trên cao. Dù hiệu suất hoàn hảo, nó vẫn còn 1,50 kilôgam chất thải.
:::

Hãy nhìn hình dạng của các đường. Ở góc trên bên phải chúng gần như thẳng, và hai lần mất nặng như nhau: thêm năm phần trăm hiệu suất đỡ được nhiều bằng thêm năm phần trăm mức tiết kiệm nguyên tử. Càng sang trái các đường càng dốc. Một bước sang phải băng qua nhiều đường hơn một bước lên trên. Với phản ứng ở đầu chương, thêm năm điểm hiệu suất đỡ 0,13 kg, còn thêm năm điểm mức tiết kiệm nguyên tử đỡ 0,29 kg.

::: figure fig:cta-check-map {fig=t3-03-check-point-on-the-map width=1}
Hai quy trình, P và Q, trên cùng tấm bản đồ, không có các đường.
:::

::: check chk:cta-map (Tự kiểm tra)
1. Hãy tính chất thải của P và của Q trong @fig:cta-check-map cho một kilôgam sản phẩm. Thùng rác nào đầy hơn?
2. Cả hai tăng hiệu suất thêm 5 điểm, từ 90 lên 95 hoặc từ 55 lên 60. Ai đỡ được nhiều chất thải hơn?
3. Một phản ứng có mức tiết kiệm nguyên tử 100 phần trăm, và một chất phản ứng được lấy gấp năm lần. Khối lượng của hai chất cho một mol bằng nhau, và hiệu suất là 100 phần trăm. Hãy tìm hiệu suất khối lượng phản ứng.
:::
