---
title: Hai trung bình, một con số
source: content/M1-polymer-chemistry/05-the-flory-distribution/04-two-averages-one-number.md
source_hash: f1d76ae6
translator: agent:vi-2026-12
reviewed_by: ""
---

Cả hai đường cong đều đến từ một con số, $p$. Vậy các trung bình cũng phải đến từ nó. Trung bình thứ nhất bạn đã biết. Trung bình thứ hai cần một hình vẽ, hoặc một chuyến đi bộ.

## Một tổng trong một ô vuông {#sec:flr-sum-in-a-square}

Tất cả các phần khối lượng cộng lại phải bằng 1. Có đúng thế không? Với @eq:flr-mass, câu hỏi này đòi tổng $1 + 2p + 3p^2 + 4p^3$ và cứ thế, không có điểm dừng. Bạn không cần giải tích để tính nó. Bạn cần một ô vuông.

::: figure fig:flr-sum-as-a-square {fig=m1-05-sum-as-a-square width=0.9}
Một ô vuông có hai cạnh đều được cắt thành các mẩu 1, $p$, $p^2$ và cứ thế. Mọi ô cùng màu có cùng diện tích. Vẽ với $p = 0{,}7$.
:::

::: derivation der:flr-sum-as-a-square (Tổng có x) {lean="none: một hình vẽ cho hai tổng đã biết"}
*Một cạnh.* Gọi độ dài một cạnh là $S = 1 + p + p^2 + \dots$ Bỏ mẩu đầu tiên đi, cạnh còn $p + p^2 + \dots$, và đó là $p$ lần cả cạnh. Vậy $S = 1 + pS$, và
$$ S = \frac{1}{1-p}. $$ {#eq:flr-side}

*Các ô.* Ô ở góc có diện tích 1. Bên cạnh nó là hai ô có diện tích $p$. Rồi đến ba ô có diện tích $p^2$, rồi bốn ô có diện tích $p^3$. Mỗi màu mới có thêm một ô.

*Ô vuông lớn.* Tất cả các ô cộng lại lấp đầy ô vuông lớn, vậy
$$ 1 + 2p + 3p^2 + \dots = S^2 = \frac{1}{(1-p)^2}. $$ {#eq:flr-square}
:::

Nhân @eq:flr-square với $(1-p)^2$ thì các phần khối lượng cộng lại thành 1. Chỉ nhân nó với $1-p$ thôi thì bạn có số đơn vị trung bình của một mạch, tức mỗi độ dài nhân với phần của nó: $X_\mathrm{n} = 1/(1-p)$. Đó là phương trình Carothers, @eq:stg-carothers. Trong Chương 4 nó đến từ việc đếm các liên kết nối. Bây giờ nó đến từ sự ngẫu nhiên, và hai bên khớp nhau.

## Đứng trên một đơn vị {#sec:flr-stand-on-a-unit}

Trung bình khối có một ý nghĩa không cần đến tổng nào. Hãy đánh dấu một *đơn vị* của mẫu, đơn vị nào cũng được. Mạch mà nó nằm trong đó dài bao nhiêu?

Mạch dài có nhiều đơn vị hơn, nên bạn rơi vào đó thường hơn. Mỗi mạch được tính bấy nhiêu lần bằng số đơn vị của nó. Đó chính là trọng số của trung bình khối. Vậy *trung bình khối là độ dài trung bình của mạch chứa một đơn vị được đánh dấu*.

::: figure fig:flr-stand-on-a-unit {fig=m1-05-stand-on-a-unit width=1}
Một đơn vị được đánh dấu trong mạch của nó. Về bên phải, chuyến đi giống như trong hàng chữ số. Về bên trái cũng thế.
:::

::: derivation der:flr-dispersity (Trung bình khối và độ đa phân tán) {lean="none: một chuyến đi về hai phía"}
*Về bên phải.* Từ đơn vị được đánh dấu đến đầu bên phải, ở mỗi đơn vị bạn hỏi có liên kết nối hay không. Đó lại là hàng chữ số. Số đơn vị trung bình là $1/(1-p)$, kể cả đơn vị được đánh dấu.

*Về bên trái.* Mạch không có trí nhớ và không có chiều. Vậy ở đây cũng là $1/(1-p)$, kể cả đơn vị được đánh dấu.

*Gộp lại.* Ta đã đếm đơn vị được đánh dấu hai lần:
$$ X_\mathrm{w} = \frac{2}{1-p} - 1 = \frac{1+p}{1-p}. $$ {#eq:flr-mass-average}

*Tỉ số.* Chia cho $X_\mathrm{n} = 1/(1-p)$:
$$ \text{Đ} = \frac{X_\mathrm{w}}{X_\mathrm{n}} = 1 + p. $$ {#eq:flr-dispersity}
:::

Với các chữ số, công thức này hứa $2\times10 - 1 = 19$ đơn vị. 96 mạch của ta có trung bình khối là 19,01.

Một bến xe buýt cũng có điều bất ngờ ấy. Các xe đến một cách ngẫu nhiên, trung bình mười phút một chuyến. Bạn đến vào một lúc bất kì. Khoảng trống giữa hai chuyến mà bạn đứng trong đó dài khoảng hai mươi phút, vì bạn rơi vào một khoảng dài thường hơn vào một khoảng ngắn.

## Không bao giờ xa số hai {#sec:flr-near-two}

Bây giờ hãy đọc @eq:flr-dispersity từ trái sang phải. Lúc đầu $p = 0$, chỉ có các đơn vị đơn lẻ, và Đ bằng 1. Rồi nó tăng lên. Với mọi mẫu đủ dài để là một chất dẻo, $p$ lớn hơn 0,98, và Đ nằm giữa 1,98 và 2 (@fig:flr-dispersity-goes-to-two).

::: figure fig:flr-dispersity-goes-to-two {fig=m1-05-dispersity-goes-to-two width=0.95}
Độ đa phân tán theo độ chuyển hoá. Đó là một đường thẳng từ 1 đến 2. Kết quả tính.
:::

Đây là một khẳng định mạnh. Trong nó không có dữ kiện nào về nylon hay về polyester. Nó không nêu nhiệt độ, chất xúc tác hay nhà máy nào. Nếu các đầu gặp nhau một cách ngẫu nhiên và không đầu nào biết độ dài của mình, thì phải ra một độ đa phân tán gần 2.

| Mẫu | Trung bình số, đơn vị | Trung bình khối, đơn vị |
| --- | --- | --- |
| D | 25 | 49 |
| E | 25 | 26 |
| F | 25 | 80 |

Table: Ba mẫu cho câu hỏi thứ nhất.

::: check chk:flr-two-averages-one-number
1. Mẫu nào của bảng có thể có phân bố Flory? $p$ của nó là bao nhiêu?
2. Khi $p = 0{,}995$, hai trung bình và Đ là bao nhiêu?
3. Trong ô vuông của @fig:flr-sum-as-a-square có bao nhiêu ô có diện tích $p^6$?
4. Bạn đánh dấu một *mạch* chứ không phải một đơn vị. Bạn được trung bình nào?
:::
