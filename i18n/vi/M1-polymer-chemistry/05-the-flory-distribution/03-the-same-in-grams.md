---
title: Cũng thế, tính bằng gam
source: content/M1-polymer-chemistry/05-the-flory-distribution/03-the-same-in-grams.md
source_hash: 3f1143b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đếm các mạch. Cái cân thì không. Người mua trả tiền cho số gam, và một sợi làm bằng những gam. Vậy khối lượng thuộc về ai?

## Cân từng độ dài {#sec:flr-weigh-each-length}

Một mạch 40 đơn vị có khối lượng gấp 40 lần một đơn vị đơn lẻ. Vậy mỗi phần của số đếm phải được nhân với độ dài của nó.

::: derivation der:flr-mass-share (Phần khối lượng nằm trong các mạch có x đơn vị) {lean="none: một phép nhân và một phép chia"}
*Số đơn vị.* Lấy 1000 mạch. Trong đó $1000\,N_x$ mạch có $x$ đơn vị, và chúng chứa tất cả $1000\,x\,N_x$ đơn vị.

*Toàn bộ các đơn vị.* Trung bình mỗi mạch có $1/(1-p)$ đơn vị, vậy 1000 mạch chứa $1000/(1-p)$ đơn vị.

*Phần.* Chia cái thứ nhất cho cái thứ hai. Số 1000 mất đi:
$$ w_x = (1-p)\,x\,N_x = x\,p^{\,x-1}(1-p)^2. $$ {#eq:flr-mass}
:::

Ta coi mọi đơn vị có cùng khối lượng và bỏ qua phần nước ở hai đầu mỗi mạch. Với một mạch 50 đơn vị, sai số ấy chưa đến nửa phần trăm.

| Số đơn vị $x$ | Phần của các mạch | $x$ nhân với phần ấy | Phần của khối lượng |
| --- | --- | --- | --- |
| 1 | 0,500 | 0,500 | 0,250 |
| 2 | 0,250 | 0,500 | 0,250 |
| 3 | 0,125 | 0,375 | 0,188 |
| 4 | 0,063 | 0,250 | 0,125 |
| 5 | 0,031 | 0,156 | 0,078 |
| 6 trở lên | 0,031 | 0,219 | 0,109 |
| tất cả | 1 | 2 | 1 |

Table: Từ số mạch sang khối lượng khi $p = 0{,}5$. Cột thứ ba cộng lại thành trung bình, 2 đơn vị.

::: definition def:flr-flory-distribution (Phân bố Flory) {lean="none: một định nghĩa"}
Một mẫu có **phân bố Flory** khi một con số $p$ đúng cho các mạch có mọi độ dài. Khi ấy các mạch có $x$ đơn vị chiếm phần $N_x = p^{x-1}(1-p)$ của tất cả các mạch. Chúng giữ phần $w_x = x\,p^{x-1}(1-p)^2$ của khối lượng.
:::

Một con số, $p$, định ra cả hai đường cong. @fig:flr-number-above-mass đặt đường này lên trên đường kia với $p = 0{,}98$.

::: figure fig:flr-number-above-mass {fig=m1-05-number-above-mass width=1}
Một mẫu, 98 phần trăm, đếm theo hai cách. Trên: phần của các mạch. Dưới: phần của khối lượng. Đường nét đứt là trung bình số, 50 đơn vị. Kết quả tính.
:::

Đường cong trên bắt đầu ở đỉnh của nó rồi đi xuống. Đường cong dưới bắt đầu gần số không, lên đến một đỉnh rồi từ từ đi xuống. Giữa hai bức tranh, trong bình không có gì thay đổi. Chỉ câu hỏi đã đổi: *bao nhiêu mạch?* hay *bao nhiêu gam?*

## Đỉnh nằm ở đâu {#sec:flr-where-the-top-is}

Độ dài nào giữ nhiều khối lượng nhất? Hãy so một độ dài với độ dài kế tiếp. Từ @eq:flr-mass,
$$ \frac{w_{x+1}}{w_x} = p\,\frac{x+1}{x}. $$ {#eq:flr-neighbours}

Thừa số thứ nhất làm phần ấy nhỏ đi và lúc nào cũng như nhau. Thừa số thứ hai làm nó lớn lên, và nhạt dần khi $x$ tăng. Chừng nào tích còn lớn hơn 1 thì đường cong còn đi lên. Tích bằng 1 khi $x = p/(1-p)$, và đó là $X_\mathrm{n} - 1$.

::: law law:flr-top-of-the-mass (Đỉnh của khối lượng) {lean="none: suy ra từ tỉ số của hai láng giềng"}
Trong một phân bố Flory, nhiều khối lượng nhất nằm ở các mạch có độ dài gần trung bình số $X_\mathrm{n}$. Hai độ dài $X_\mathrm{n} - 1$ và $X_\mathrm{n}$ giữ hai phần bằng nhau, và đó là những phần lớn nhất.
:::

::: example ex:flr-top (Ba cái đỉnh)
Với 90; 98 và 99,5 phần trăm, độ dài trung bình là 10, 50 và 200 đơn vị. Vậy các đỉnh nằm ở 9 và 10 đơn vị, ở 49 và 50, và ở 199 và 200.

*Cao bao nhiêu?* Ở đỉnh, các phần là 3,87; 0,743 và 0,184 phần trăm. Mạch càng dài thì ngọn đồi càng thấp, vì cùng một khối lượng được trải ra trên nhiều độ dài hơn.
:::

::: figure fig:flr-mass-share-three-conversions {fig=m1-05-mass-share-three-conversions width=1 interactive=flory-slider}
Phần của khối lượng với 90; 98 và 99,5 phần trăm. Diện tích dưới mỗi đường là 1. Kết quả tính.
:::

Ba ngọn đồi này là bức tranh nên giữ lại từ chương này. Độ chuyển hoá đi từ 90 đến 99,5 phần trăm, một bước nhỏ đối với nhà hoá học của các phân tử nhỏ. Khối lượng thì dời sang những mạch dài hơn hai mươi lần.

## Mẫu thuộc về ai? {#sec:flr-who-owns}

::: example ex:flr-longer-than-the-mean (Dài hơn trung bình)
Khi $p = 0{,}98$, trung bình là 50 đơn vị. Phần nào của các mạch dài hơn thế?

*Mạch.* Theo @eq:flr-longer, phần ấy là $0{,}98^{50} = 0{,}364$, khoảng một phần ba.

*Khối lượng.* Cộng @eq:flr-mass từ 51 đơn vị trở lên. Một chương trình cho 0,728, gần ba phần tư.

*Nói ra.* Một phần ba số mạch giữ ba phần tư khối lượng. Hai phần ba kia chia nhau phần tư cuối cùng.
:::

::: figure fig:flr-longer-than-the-mean {fig=m1-05-longer-than-the-mean width=1}
Phần nằm bên kia trung bình, trong cả hai bức tranh: 36 phần trăm diện tích ở trên và 73 phần trăm ở dưới. Kết quả tính.
:::

Đây là một cách khác để thấy điều đó. Lấy một gam của mẫu này và xếp nó theo độ dài, mạch ngắn nhất trước. Cắt gam ấy thành mười phần bằng nhau. Mỗi phần có bao nhiêu mạch?

::: figure fig:flr-one-gram-by-length {fig=m1-05-one-gram-by-length width=1}
Một gam, xếp theo độ dài và cắt thành mười phần, mỗi phần 0,1 g. Dưới mỗi phần là tỉ lệ số mạch của nó. Tính cho 98 phần trăm.
:::

Phần mười đầu tiên của gam ấy giữ 41 phần trăm của tất cả các mạch, và mạch dài nhất ở đó có 26 đơn vị. Phần mười cuối cùng chỉ giữ 2 phần trăm số mạch, mạch nào cũng hơn 193 đơn vị. Vài mạch dài nặng bằng cả một đám đông mạch ngắn.

Điều này có ích. Nếu bạn muốn biết một mẫu có bao nhiêu đầu mạch, hoặc dung dịch của nó ép vào một bức vách mạnh đến đâu, hãy nhìn *số* mạch. Nếu bạn muốn biết nhựa nóng chảy chảy thế nào thì các mạch dài mới đáng kể, và chúng hiện ra trong khối lượng. Không con số đơn độc nào của một mẫu trả lời được cả hai câu hỏi.

::: figure fig:flr-check-where-is-the-mass {fig=m1-05-check-where-is-the-mass width=1}
Ba mẫu U, V và W. Phần của khối lượng theo độ dài.
:::

::: check chk:flr-the-same-in-grams
1. Hãy đọc trung bình số của các mẫu trong @fig:flr-check-where-is-the-mass từ các đỉnh. Các độ chuyển hoá là bao nhiêu?
2. Ở độ dài nào thì phần của các mạch và phần của khối lượng bằng nhau? Hãy nhìn phần đầu của @eq:flr-mass.
3. Một người bạn rửa hết các mạch có 10 đơn vị trở xuống khỏi một mẫu có $p = 0{,}98$. Cô mất 2 phần trăm khối lượng. Cô mất bao nhiêu phần trăm số mạch?
4. "Một nửa số đầu đã phản ứng, vậy còn lại một nửa monomer." Hãy sửa câu này bằng bảng của phần này.
:::
