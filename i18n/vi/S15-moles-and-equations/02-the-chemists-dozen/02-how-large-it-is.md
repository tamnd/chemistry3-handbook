---
title: Nó lớn đến mức nào
source: content/S15-moles-and-equations/02-the-chemists-dozen/02-how-large-it-is.md
source_hash: 1db6de71
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai hình dung nổi 6,02 × 10²³. Nhưng bạn có thể giao cho nó một việc để làm, rồi nhìn kết quả. Việc đầu tiên là chồng giấy ở đầu chương.

::: example ex:doz-stack-of-paper (Một mol tờ giấy)
**Bằng lời.** Chiều cao bằng số tờ nhân với bề dày của một tờ.

**Với đơn vị.** Một tờ giấy dày khoảng 0,1 mm. Đó là 10⁻⁴ m, hay 10⁻⁷ km.
$$ \qty{6.02e23}{} \times 10^{-7}\ \unit{km} = \qty{6.0e16}{km}. $$

**So sánh.** Mặt Trời ở cách ta 1,50 × 10⁸ km [@nasaearth2024].
$$ \frac{\qty{6.0e16}{km}}{\qty{1.50e8}{km}} = \qty{4.0e8}{}. $$

**Kiểm tra bằng ước lượng.** 24 bậc trừ 7 bậc là 17 bậc, và ta ở dưới 10¹⁷ km một chút.
:::

Chồng giấy vượt qua Mặt Trăng và vượt qua cả Mặt Trời. Nó dài gấp bốn trăm triệu lần quãng đường đến Mặt Trời. Nếu bạn chọn "xa hơn Mặt Trăng" thì bạn đúng. Nhưng bạn có nghĩ là xa hơn *nhiều đến thế* không? Trong @fig:doz-stack-to-the-sun, quãng đường đến Mặt Trời chỉ là một bậc trên một trục dài.

::: figure fig:doz-stack-to-the-sun {fig=s15-02-stack-to-the-sun width=1}
Chồng giấy cao bao nhiêu khi số tờ càng lúc càng nhiều. Mỗi vạch, dài hay ngắn, cao gấp mười lần vạch trước nó. Mặt Trăng ở cách ta 385 000 km [@nasamoon2026].
:::

Một mol tờ giấy là chuyện vô lí. Một mol nguyên tử thì không. Nó nằm gọn trong tay bạn. Con số lớn vì nguyên tử nhỏ, và hai điều ấy vừa khớp với nhau. Trong @fig:doz-atom-to-mole, bạn đi từ một nguyên tử đến một mol, mỗi lần vài bậc. Ở mỗi bước, hãy xem bạn nhìn thấy được gì.

::: figure fig:doz-atom-to-mole {fig=s15-02-atom-to-mole width=1 interactive=atom-to-mole}
Từ một nguyên tử vàng (gold) đến một mol nguyên tử vàng. Trong hình in, mỗi bước có số nguyên tử gấp 1000 lần bước trước, còn bước cuối thì ngắn hơn. Các khối được vẽ to bằng nhau, và con số dưới mỗi khối là cạnh thật của nó. Các cạnh được tính từ khối lượng riêng của vàng, 19,3 g/cm³ [@pubchem2026].
:::

Cho đến 10¹⁵ nguyên tử, không mắt nào thấy được khối ấy. Với 10¹⁸ nguyên tử, nó to bằng một hạt cát. Bước cuối cùng là một khối rộng bằng một ngón tay và nặng bằng một quả táo.

## Phép tính theo cả hai chiều {#sec:doz-the-sum}

Với trứng, bạn làm việc này mà không cần nghĩ. Ba tá trứng là 3 × 12 = 36 quả. Còn 60 quả trứng là 60 chia cho 12, tức 5 tá. Với mol, phép tính vẫn thế. Chỉ con số ở giữa là khác.

::: figure fig:doz-sum-two-ways {fig=s15-02-sum-two-ways width=1}
Đi sang phải thì nhân với số hạt trong một mol, đi sang trái thì chia cho nó. Hàng đầu dùng tá, để bạn kiểm tra được chiều đi.
:::

- *Từ số mol sang số hạt:* nhân với 6,02 × 10²³.
- *Từ số hạt sang số mol:* chia cho 6,02 × 10²³.

Bây giờ đến các kí hiệu. Số mol mà bạn có là $n$. Tên chính thức của nó là *lượng chất*, còn chúng tôi nói "số mol". Số hạt là $N$. Số hạt trong mỗi mol có kí hiệu riêng, $N_\mathrm{A}$, và được gọi là *hằng số Avogadro*. Nó bằng 6,02 × 10²³ cho mỗi mol.

::: law law:doz-number (Trong n mol có bao nhiêu hạt) {lean="none: một phép nhân suy ra từ nghĩa của từ mol"}
Số hạt bằng số mol nhân với số hạt trong mỗi mol:
$$ N = n\,N_\mathrm{A}. $$ {#eq:doz-number}
:::

Bạn không cần học thuộc ba công thức cho việc này. Bạn chỉ cần từ "mỗi". Nếu mỗi mol có 6,02 × 10²³ hạt thì hai mol có số hạt gấp đôi.

::: example ex:doz-quarter-mole (Một phần tư mol)
Trong 0,25 mol nước có bao nhiêu phân tử?

**Bằng lời.** Một phần tư mol thì có một phần tư số hạt.

**Với đơn vị.**
$$ N = \qty{0.25}{mol} \times \qty{6.02e23}{}\ \frac{\text{phân tử}}{\text{mol}} = \qty{1.51e23}{}\ \text{phân tử}. $$
Đơn vị mol có ở trên và ở dưới vạch phân số, nên nó được giản ước.

**Kiểm tra bằng ước lượng.** Một phần tư của 6 là 1,5. Luỹ thừa của mười giữ nguyên.

**Và chiều ngược lại.** Có người cho bạn biết con số 3,01 × 10²² phân tử. Đó là bao nhiêu mol?
$$ n = \frac{\qty{3.01e22}{}\ \text{phân tử}}{\qty{6.02e23}{}\ \text{phân tử}/\unit{mol}} = \qty{0.0500}{mol}. $$
Đáp số phải nhỏ hơn 1 nhiều, vì 10²² nhỏ hơn 10²³. Và đúng là như vậy.
:::

::: figure fig:doz-quarter-mole {fig=s15-02-quarter-mole width=0.95}
Một mol, nửa mol và một phần tư mol, vẽ thành thanh. Con số cũng nhỏ đi theo đúng như thế.
:::

## Lượng nhỏ có từ nhỏ {#sec:doz-small-amounts}

Nhà hoá học thường làm việc với một phần nghìn mol. Đó là một *milimol*, 1 mmol. Một phần nghìn của nó là một *micromol*, 1 µmol. Bạn đã gặp phần đầu của hai từ này trong milimét và micrômét.

::: figure fig:doz-small-amounts {fig=s15-02-small-amounts width=0.95}
Ba từ chỉ lượng, và quả cầu mà ngần ấy nước tạo thành. Hình này sai về kích thước: các quả cầu thật rộng hơn hai lần so với hình vẽ, và quả nhỏ nhất được vẽ quá to so với cả hàng.
:::

Ngay cả một micromol cũng là 6,02 × 10¹⁷ hạt. Như thế là gần bằng số cặp ion trong hạt muối ở @sec:doz-why-large.

::: check chk:how-large-it-is
1. Trong 2,0 mol nước có bao nhiêu phân tử?
2. @fig:doz-check-number cho hai lượng. Lượng nào có nhiều hạt hơn? Hãy trả lời mà không dùng máy tính cầm tay.
3. Một phép tính cho bạn "0,5 mol = 8,3 × 10⁻²⁵ phân tử". Làm sao bạn thấy ngay là sai, và người tính đã làm gì?
:::

::: figure fig:doz-check-number {fig=s15-02-check-number width=0.9}
Hai lượng dùng cho câu hỏi thứ hai.
:::
