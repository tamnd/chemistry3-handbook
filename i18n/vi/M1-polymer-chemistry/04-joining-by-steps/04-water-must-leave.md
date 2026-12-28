---
title: Nước phải đi khỏi
source: content/M1-polymer-chemistry/04-joining-by-steps/04-water-must-leave.md
source_hash: 52528608
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, liên kết nối nào đã tạo ra là còn mãi. Nhưng từ Tập O2 bạn biết rằng một ester lại mở ra khi có nước đến (@sec:acy-share). Liên kết nối và nước cùng ở trong một cân bằng. Điều này làm gì với độ dài?

::: figure fig:stg-the-way-back {fig=m1-04-the-way-back width=1}
Đường về. Một phân tử nước mở một liên kết nối ở giữa mạch. Khối lượng gần như vẫn như trước, và có thêm một mạch.
:::

## Một bình kín {#sec:stg-closed-vessel}

Hãy khép kín acid và alcohol trong một cái bình. Không gì ra được. Mạch dài đến đâu?

[Hằng số cân bằng]{.idx} đặt liên kết nối và nước lên trên, các đầu tự do xuống dưới:
$$ K = \frac{[\text{liên kết nối}][\text{nước}]}{[\text{đầu acid}][\text{đầu alcohol}]}. $$ {#eq:stg-constant}

Ta lại giả thiết rằng một đầu không biết mạch của mình dài bao nhiêu. Khi ấy một $K$ là đủ cho mọi bước.

::: derivation der:stg-closed-vessel (Độ dài trong một bình kín) {lean="none: định luật tác dụng khối lượng và một căn bậc hai"}
*Lúc đầu* hai loại đầu có số lượng bằng nhau. Gọi nồng độ của mỗi loại là $c_0$. Chưa có liên kết nối nào và chưa có nước.

*Ở cân bằng* một phần $p$ đã phản ứng. Liên kết nối và nước đều là $pc_0$, vì mỗi liên kết nối cho một phân tử nước. Đầu tự do của mỗi loại là $(1-p)c_0$. Vậy
$$ K = \frac{p^2}{(1-p)^2}, \qquad p = \frac{\sqrt K}{1 + \sqrt K}. $$ {#eq:stg-closed}

*Độ dài.* Từ $1 - p = 1/(1 + \sqrt K)$ suy ra
$$ X_\mathrm{n} = 1 + \sqrt K. $$ {#eq:stg-closed-length}
:::

Công thức của $p$ chính là công thức mà Tập O2 đã tìm ra cho một ester đơn lẻ (@der:acy-ester-share). Chỉ có câu hỏi là mới.

::: example ex:stg-closed-ester (Một polyester trong bình kín)
Với ethanoic acid và ethanol, $K$ bằng 4. Giả sử các đầu mạch của ta cũng có con số ấy. Khi đó $p = 2/3$, và độ dài trung bình là $1 + 2 = 3$ đơn vị.

Với $K = 1$ thì là 2 đơn vị, và với $K = 100$ thì là 11. Muốn có 100 đơn vị trong một bình kín thì $K$ phải là $99^2 = 9801$.
:::

Chờ mãi mãi mà trung bình chỉ có ba đơn vị: đó không phải là chất dẻo. Căn bậc hai thật khắc nghiệt. Một hằng số lớn gấp một trăm lần chỉ làm mạch dài gấp khoảng mười lần.

## Ít nước đến mức nào {#sec:stg-how-little}

Cái bình phải mở. Nước đi ra, và mỗi lần như thế cân bằng lại tạo ra những liên kết nối mới để bù vào (@sec:far-two-thirds). Với một độ dài mong muốn thì được phép còn lại bao nhiêu nước?

Gọi $w$ là lượng nước còn lại, tính bằng số phân tử cho mỗi đơn vị. Trong bình, con số này cũng là số phân tử nước cho mỗi đầu của một loại lúc ban đầu. Số liên kết nối là $p$ và số đầu tự do của mỗi loại là $1 - p$. Vậy
$$ K = \frac{p\,w}{(1-p)^2}, \qquad w = \frac{K(1-p)^2}{p} = \frac{K}{X_\mathrm{n}(X_\mathrm{n}-1)}. $$ {#eq:stg-water-left}

Với mạch dài, đó gần bằng $K/X_\mathrm{n}^2$. Mạch dài gấp đôi thì chỉ cho phép một phần tư lượng nước.

::: figure fig:stg-how-little-water {fig=m1-04-how-little-water width=1}
Lượng nước được phép còn lại, với ba giá trị của $K$. Cả hai thang đi theo hệ số mười. Các dấu tròn bên trái chỉ bình kín, nơi toàn bộ nước vẫn còn đó. Kết quả tính.
:::

::: example ex:stg-how-dry (Phải khô đến đâu?)
Một polyester phải có 100 đơn vị, và các đầu của nó có $K = 4$. Trong 1 kg của nó được phép còn bao nhiêu nước?

*Cho mỗi đơn vị:* $w = 4/(100\times99) = 4{,}04\times10^{-4}$.

*Trong một kilôgam.* Với $M_0 = \qty{96.09}{g/mol}$ có 10,41 mol đơn vị. Nước là $10{,}41\times4{,}04\times10^{-4} = 4{,}2\times10^{-3}$ mol, tức 0,076 g.

*So sánh.* Khi làm ra một kilôgam ấy từ một acid và một diol, cứ mỗi đơn vị có một phân tử nước rời đi. Đó là $10{,}41\times18{,}015 = \qty{187}{g}$. Vậy trong 187 g nước, tất cả phải đi hết, trừ 76 mg.
:::

Đó là một việc khó cho người kĩ sư. Lúc đầu nước tự sôi mà bay đi. Đến cuối chỉ còn những vết nước trong một khối nhựa nóng chảy đặc như mật ong. Chúng phải đi xuyên qua khối nhựa đến bề mặt, và ở đó phải được lấy đi ngay. Vì thế một nhà máy như vậy làm việc với một cái bơm mạnh, và nó dàn nhựa nóng chảy thành những lớp mỏng. Khi ấy đường ra thì ngắn.

Nước cũng quyết định cả thời gian. Nếu các đầu nhanh mà nước chậm thì @eq:stg-line không còn đúng nữa. Khi ấy mạch chỉ lớn nhanh bằng nước rời đi.

## Nhựa nóng chảy mà ẩm {#sec:stg-wet-melt}

Phương trình chạy theo cả hai chiều. Hãy lấy một polyester đã xong, làm nó nóng chảy, và để cho nó có một ít nước. Nước tìm thấy các liên kết nối và mở chúng ra. Khối lượng không mất đi chút nào, thế mà chất dẻo đã hỏng.

::: example ex:stg-damp-pellets (Hơi ẩm một chút)
Một kilôgam PET có độ dài trung bình 200 đơn vị. Nó đi vào một cái máy nóng cùng với 0,2 g nước ở trong, và toàn bộ nước này mở các liên kết nối. Độ dài mới là bao nhiêu?

*Trước:* 10,41 mol đơn vị trong $10{,}41/200 = 0{,}0520$ mol mạch.

*Nước:* $0{,}2/18{,}015 = 0{,}0111$ mol. Mỗi phân tử mở một liên kết nối và làm thêm một mạch.

*Sau:* $0{,}0520 + 0{,}0111 = 0{,}0631$ mol mạch, và $10{,}41/0{,}0631 = 165$ đơn vị.

Hai phần nước trong 10 000 phần chất dẻo đã lấy mất một phần sáu độ dài.
:::

Đó là lí do một nhà máy sấy khô hạt nhựa trước khi làm chúng nóng chảy. Nếu có quá nhiều nước trong nhựa nóng chảy thì các mạch bị cắt và sản phẩm sẽ giòn [@wikipediapolyester2026]. Một chai nước uống không gặp nỗi khổ ấy. Nó lạnh, nó rắn, và nước đứng ở bên ngoài thành chai.

Nylon chơi cùng một ván bài ấy với những lá bài tốt hơn. Khi có nước, một amide giữ chặt hơn một ester nhiều, nên $K$ của nó lớn hơn, và được phép còn lại nhiều nước hơn một chút. Nhưng nó không đủ lớn cho một bình kín.

::: check chk:stg-water-must-leave
1. Trong một bình kín, các mạch dừng ở trung bình 9 đơn vị. $K$ là bao nhiêu?
2. Lượng nước còn lại giảm xuống một phần tư. Độ dài trung bình, khi đã dài, sẽ ra sao, nếu bạn chờ đến cân bằng mới?
3. Một người bạn nói: "Nước sôi bay hết trong mười phút đầu, nên nước không phải là vấn đề." Bạn trả lời thế nào?
4. Một bình kín đã có sẵn một ít nước lúc ban đầu. Các mạch dài hơn hay ngắn hơn $1 + \sqrt K$, và vì sao?
:::
