---
title: Kẻ đường thẳng bằng tay
source: content/E4-geochemistry/07-radioactive-clocks/08-a-line-by-hand.md
source_hash: "07f454fd"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đây bạn vẽ một đường đẳng thời bằng thước, rồi tính nó. Khối granite là tự nghĩ ra, để không ai phải đi tìm một hòn đá. Chỉ có chu kì bán rã là thật. Bạn cần một cây bút chì, một cây thước, một tờ giấy kẻ ô và một máy tính cầm tay có phím logarit. Hai người đọc thì tốt hơn một.

## Câu hỏi {#sec:wcl-hand-question}

*Hai người đặt thước lên cùng năm điểm thì hai tuổi của họ cách nhau bao xa?*

| Khoáng vật | $x = {}^{87}\mathrm{Rb}/{}^{86}\mathrm{Sr}$ | $y = {}^{87}\mathrm{Sr}/{}^{86}\mathrm{Sr}$ |
|:--|--:|--:|
| plagioclase | 0,2 | 0,7109 |
| hornblende | 1,1 | 0,7259 |
| feldspar có kali | 3,0 | 0,7678 |
| muscovite | 5,8 | 0,8174 |
| biotite | 9,4 | 0,8925 |

Table: Năm khoáng vật của một khối granite tự nghĩ ra. Chúng tôi chọn một tuổi và một tỉ số ban đầu, rồi thêm cho mỗi điểm một sai số nhỏ ngẫu nhiên.

::: lab lab:wcl-a-line-by-hand (Đường đẳng thời bằng thước và bằng các tổng) {kind=data data=made-up-samples}

1. *Đoán trước.* Khoáng vật nào cho thấy tỉ số ban đầu rõ nhất, và khoáng vật nào cho thấy độ dốc rõ nhất?
2. *Vẽ.* Đặt $x$ trên trục ngang từ 0 đến 10, và $y$ trên trục đứng từ 0,70 đến 0,90. Đánh dấu năm điểm.
3. *Đặt thước.* Kẻ đường thẳng mà bạn thấy hợp nhất. Nó không cần đi qua điểm nào. Người đọc kia làm như thế trên một tờ giấy riêng, và không nhìn sang.
4. *Đọc.* Đọc $y$ tại $x = 0$ và tại $x = 10$. Độ dốc là hiệu của hai số chia cho 10.
5. *Tính tuổi* từ $t = \ln(1+s)/\lambda$, với $\lambda = 1{,}395 \times 10^{-11}$ trong một năm.
6. *Tính đường thẳng.* Điền vào bảng các tổng bên dưới. Khi đó $s = \dfrac{n\sum xy - \sum x \sum y}{n\sum x^2 - (\sum x)^2}$ và $y_0 = \dfrac{\sum y - s\sum x}{n}$, với $n = 5$.
7. *Các độ lệch.* Với mỗi khoáng vật, tính xem nó nằm cao hơn hay thấp hơn đường thẳng tính được bao nhiêu.
8. *So sánh.* Hai tuổi từ hai cây thước cách nhau bao xa? Mỗi tuổi cách tuổi tính được bao xa?

| Khoáng vật | $x$ | $y$ | $x^2$ | $xy$ |
|:--|--:|--:|--:|--:|
| plagioclase | 0,2 | 0,7109 | 0,04 | 0,14218 |
| hornblende | 1,1 | 0,7259 | | |
| feldspar có kali | 3,0 | 0,7678 | | |
| muscovite | 5,8 | 0,8174 | | |
| biotite | 9,4 | 0,8925 | | |
| tổng | | | | |

:::

## So sánh {#sec:wcl-hand-compare}

Hãy làm phần của bạn trước.

*Các tổng* là $\sum x = 19{,}5$, $\sum y = 3{,}9145$, $\sum x^2 = 132{,}25$ và $\sum xy = 16{,}37449$. Chúng cho $s = 0{,}0197$ và $y_0 = 0{,}7060$. Tuổi là
$$ t = \frac{\ln(\qty{1.0197}{})}{\qty{1.395e-11}{}} = \qty{1.40e9}{}\ \text{năm}. $$

*Các độ lệch* là +0,9; −1,8; +2,6; −3,0 và +1,2 phần nghìn, từ plagioclase đến biotite. Độ phân tán của chúng cho độ dốc một độ không đảm bảo 0,0004, và cho tuổi một độ không đảm bảo 0,025 Ga. Vậy tuổi là $1{,}40 \pm 0{,}03$ Ga.

*Các cây thước.* Một độ dốc sai 0,0004 nâng đường thẳng tại $x = 10$ lên 0,004. Đó là một phần năm của một ô, nếu một ô ứng với 0,02. Chúng tôi chưa thử xem người đọc làm việc này tốt đến đâu. Nếu hai tuổi của các bạn cách nhau không quá 0,1 Ga thì cả hai đã làm rất cẩn thận.

*Hai điểm tốt nhất.* Chỉ lấy plagioclase và biotite, bạn lại được 1,40 Ga. Lấy hornblende và feldspar ngay cạnh nó, bạn được 1,56 Ga. Cặp thứ nhất có cánh tay đòn dài, cặp thứ hai có cánh tay đòn ngắn.

*Bí mật.* Chúng tôi làm ra các con số này từ 1,40 Ga và một tỉ số ban đầu 0,7060, rồi thêm một sai số cho mỗi $y$. Đường thẳng đã tìm lại được cả hai.

## Thay đổi một điều {#sec:wcl-hand-change}

Hãy cho khối granite nóng lên thêm một lần, cách đây không lâu, để biotite mất một phần strontium-87. Đặt điểm của nó ở $y = 0{,}850$ rồi vẽ lại. Đường thẳng của năm điểm cho tuổi nào? Đường thẳng của bốn điểm còn lại cho tuổi nào? Nếu không ai kể cho bạn về lần nóng lên ấy, làm sao bạn nhận ra nên tin đường nào?
