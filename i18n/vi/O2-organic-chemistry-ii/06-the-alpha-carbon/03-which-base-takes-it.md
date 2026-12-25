---
title: Base nào lấy được nó?
source: content/O2-organic-chemistry-ii/06-the-alpha-carbon/03-which-base-takes-it.md
source_hash: 3232cdbf
translator: agent:vi-2026-12
reviewed_by: ""
---

Một base lấy hydrogen alpha, và enolate còn lại. Nhưng đó là một phân tử trong năm mươi, hay là tất cả? Bạn nói được điều này trước khi có ai mở một cái chai. Chỉ cần hai số p$K_\mathrm{a}$ và một phép trừ.

## Hai acid và một proton {#sec:alp-two-acids}

Gọi HA là ketone và B là base. Proton có thể ở trên bên này hay bên kia:

$$ \ce{HA + B- <=> A- + HB}. $$ {#eq:alp-swap}

Mỗi vế có một acid. Phần lớn proton ở lại với acid *yếu hơn*, tức là acid có số lớn hơn, vì acid ấy giữ proton chặt hơn. Bạn đã biết điều này từ @sec:whe-choose. Bây giờ hãy biến nó thành một con số.

::: derivation der:alp-share-of-enolate (Từ hai con số đến một tỉ lệ) {lean="none: đại số với hai hằng số acid"}
**Câu hỏi.** Một base và một acid C−H gặp nhau với lượng bằng nhau. Bao nhiêu phần của acid thành enolate?

**Kế hoạch.** Tìm hằng số từ hai số p$K_\mathrm{a}$. Rồi tìm tỉ lệ ứng với hằng số ấy.

**Bước 1.** Chia hằng số acid của HA cho hằng số acid của HB. $\ce{H+}$ bị triệt tiêu:
$$ \frac{K_\mathrm{a}(\ce{HA})}{K_\mathrm{a}(\ce{HB})} = \frac{[\ce{A-}][\ce{HB}]}{[\ce{HA}][\ce{B-}]} = K. $$

**Bước 2.** Các số p$K_\mathrm{a}$ là logarit đổi dấu, nên phép chia thành một phép trừ:
$$ K = 10^{\,\mathrm{p}K_\mathrm{a}(\ce{HB}) - \mathrm{p}K_\mathrm{a}(\ce{HA})}. $$ {#eq:alp-constant}

**Bước 3.** Gọi $x$ là phần HA đã phản ứng. Mỗi lần phản ứng tạo ra một $\ce{A-}$ và một HB, và dùng hết một HA và một $\ce{B-}$. Vậy hai chất đầu là $x$ và hai chất kia là $1 - x$:
$$ K = \frac{x^2}{(1 - x)^2}, \qquad \text{và sau khi lấy căn} \qquad x = \frac{\sqrt{K}}{1 + \sqrt{K}}. $$ {#eq:alp-share}

**Kiểm tra.** Với $K = 1$, hai acid mạnh như nhau, và $x = \tfrac12$. Với $K$ rất nhỏ, tỉ lệ này gần bằng $\sqrt{K}$ chứ không bằng $K$. Với $K$ lớn, nó tiến đến gần 1 và không bao giờ vượt quá.
:::

Phép lấy căn rất dễ bị quên. Hằng số $10^{-4}$ không có nghĩa là một trong mười nghìn. Nó có nghĩa là một trong một trăm.

::: example ex:alp-ethoxide
**Ethoxide và acetone.** *Ethanol có 15,9 và acetone có 19,3. Với lượng bằng nhau thì có bao nhiêu enolate?*

*Lời giải.* $K = 10^{15{,}9 - 19{,}3} = 10^{-3{,}4} = 4{,}0 \times 10^{-4}$. Căn của nó là 0,020. Vậy $x = 0{,}020/1{,}020 = 0{,}0196$, khoảng 2%.

*Kiểm tra.* Hãy thay trở lại: $0{,}0196^2/0{,}9804^2 = 4{,}0 \times 10^{-4}$. Phần lớn proton ở lại với acetone, và như thế là đúng, vì acetone là acid yếu hơn.
:::

::: example ex:alp-strong-base
**Một base từ một amine.** *Di(propan-2-yl)amine, một amine chật chội, có số 36 [@reich2024]. Ion của nó là một base mạnh. Những base như thế bốc cháy khi gặp nước và không khí, nên chỉ dành cho người đã qua đào tạo. Nó biến bao nhiêu acetone thành enolate?*

*Lời giải.* $K = 10^{36 - 19{,}3} = 10^{16{,}7} = 5 \times 10^{16}$. Căn của nó là $2{,}2 \times 10^{8}$. Vậy phần acetone còn lại khoảng một trong 200 triệu.

*Kiểm tra.* Một micrôgam acetone có $10^{16}$ phân tử, và khoảng 50 triệu trong số đó vẫn là acetone. Trên bàn làm việc, "tất cả" là một từ tốt, nhưng nó không giống "từng phân tử một". Số 36 được đo trong một chất lỏng khác với số 19,3, nên đừng tin số mũ đến chữ số cuối.
:::

## Một cái thang của các base {#sec:alp-ladder-of-bases}

Hãy đặt các acid và các base lên cùng một cái thang, như trong @fig:alp-bases. Mỗi base đứng ở độ cao của acid tương ứng với nó. Một base lấy proton từ mọi acid đứng *thấp hơn* nó, và để yên phần lớn proton của những acid đứng cao hơn.

::: figure fig:alp-bases {fig=o2-06-ladder-of-bases width=1}
Bên trái là các acid C−H. Bên phải là các base, mỗi base ở con số của acid tương ứng. Hãy kẻ một đường từ một base đến một acid. Nếu đường ấy đi xuống, phần lớn acid thành enolate.
:::

@fig:alp-difference cho thấy cũng điều đó bằng một đường cong. Nó đi từ không có gì lên đến tất cả trong khoảng bốn đơn vị ở mỗi phía của số 0. Ra ngoài khoảng này, thêm một đơn vị nữa cũng không làm thay đổi chữ "gần như tất cả".

::: figure fig:alp-difference {fig=o2-06-share-by-difference width=1}
Phần enolate khi lượng bằng nhau, theo hiệu của hai con số. Ba dấu là ethoxide với acetone, với ethyl 3-oxobutanoate và với ethanal.
:::

::: figure fig:alp-chooser {fig=o2-06-enolate-base-chooser width=1 interactive=enolate-base-chooser}
Hãy chọn một trong ba base và một trong bốn acid C−H. Bạn sẽ thấy hai con số, hiệu của chúng và phần enolate. Ethoxide và base amide có lượng bằng lượng acid. Với hydroxide, hình dùng @eq:alp-in-water với \qty{0.1}{mol/L}. Trước khi nhìn, hãy nói proton đi lên hay đi xuống.
:::

## Hydroxide trong nước {#sec:alp-hydroxide}

Với hydroxide trong nước, phép tính hơi khác, vì nước là dung môi và nhiều hơn mọi thứ khác rất xa. Vậy nước không xuất hiện trong hằng số, như ở @sec:pro-constant, và p$K_\mathrm{a}$ của nước là 14,0:

$$ \frac{[\text{enolate}]}{[\text{ketone}]} = 10^{\,\qty{14.0}{} - \mathrm{p}K_\mathrm{a}} \times [\ce{OH-}], \qquad [\ce{OH-}] \text{ tính bằng mol/L}. $$ {#eq:alp-in-water}

Với ethanal trong nước có \qty{0.1}{mol/L} hydroxide, đó là $10^{-2{,}7} \times 0{,}1 = 2 \times 10^{-4}$. Cứ 5000 phân tử thì có một enolate. Với acetone, đó là $5 \times 10^{-7}$, một trong hai triệu.

Bạn cũng có thể xoay ngược công thức, như ở @sec:buf-turn-round: phần enolate là một nửa khi pH bằng p$K_\mathrm{a}$. Với pentane-2,4-dione, đó là ở pH 9. Với acetone, đó sẽ là ở pH 19, và không thứ nước nào đạt tới.

## Một chút hay tất cả: cái nào tốt hơn? {#sec:alp-little-or-all}

Có vẻ như base mạnh luôn thắng. Nhưng "tất cả" không phải lúc nào cũng là điều bạn muốn. Hãy nghĩ đến phản ứng aldol của Chương 7: một enolate tấn công một phân tử của *cùng* ketone ấy. Nếu toàn bộ ketone đã thành enolate thì không còn ai để bị tấn công. Với 2%, mỗi enolate có 49 bạn phản ứng.

Khi bạn phản ứng là một chất khác thì ngược lại. Lúc ấy bạn không muốn còn chút ketone nào, vì nó sẽ chen vào cuộc chơi. Vậy câu hỏi không phải là "base nào đủ mạnh?". Câu hỏi là "ở mỗi thời điểm, tôi muốn có bao nhiêu enolate?" Bảng dưới đây có ba trường hợp.

| Enolate ở mỗi thời điểm | Khi nào | Base |
| ------------------------ | ------------------------------ | -------------------- |
| một vết | nó bị bắt lấy rồi lại được tạo ra | hydroxide hoặc một alkoxide |
| gần như tất cả, C−H giữa hai nhóm C=O | một bạn phản ứng khác đang chờ | một alkoxide là đủ |
| gần như tất cả, ketone hay ester đơn giản | một bạn phản ứng khác đang chờ | một base gần 36 |

Table: Bao nhiêu enolate cho mục đích nào.

Còn một cái bẫy nữa. Một base cũng có thể là một tác nhân nucleophile. Một ion hydroxide gặp một ester có thể cộng vào C=O, động tác A, và rồi ester vỡ ra. Hai động tác chạy song song với nhau. Vì thế, với một ester, người ta chọn một alkoxide có cùng nhóm OR như ester. Khi nó cộng vào và một nhóm rời đi, ta lại có đúng ester ấy. Hoặc người ta lấy một base chật chội đến mức nó với tới được một nguyên tử H ở rìa phân tử, mà không với tới được một nguyên tử carbon ở giữa. Chính vì lí do này mà amine có số 36 mang hai nhóm phân nhánh.

::: check chk:alp-enough
1. Với mỗi cặp trong bốn cặp ở @fig:alp-check-enough, hãy quyết định mà không dùng máy tính: một vết, hay gần như tất cả?
2. Với ethanal và ethoxide có lượng bằng nhau, hãy tính $K$ và phần enolate.
3. Một người bạn có $K = 10^{-6}$ và nói: "Một phân tử trong một triệu là enolate." Bạn ấy quên điều gì?
4. Ethyl acetate có 25,6. Trong hai base, ethoxide và base amide có số 36, base nào biến gần như toàn bộ nó thành enolate?
5. Trong nước, ở pH nào thì một nửa ethyl 3-oxobutanoate là enolate?
:::

::: figure fig:alp-check-enough {fig=o2-06-check-is-it-enough width=1}
Bốn cặp cho @chk:alp-enough, mỗi cặp có hai con số của nó.
:::
