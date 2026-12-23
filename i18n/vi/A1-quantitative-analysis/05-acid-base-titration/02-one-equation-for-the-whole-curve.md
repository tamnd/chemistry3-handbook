---
title: Một phương trình cho cả đường cong
source: content/A1-quantitative-analysis/05-acid-base-titration/02-one-equation-for-the-whole-curve.md
source_hash: f0598a13
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập P2 dùng mỗi đoạn của đường cong một quy tắc khác nhau. Có một quy tắc cho acid yếu lúc đầu và một cho dung dịch đệm. Có một quy tắc cho base yếu lúc kết thúc, và một cho đoạn sau đó. Đó là bốn quy tắc, và quy tắc nào cũng có những ranh giới mà ở đó nó sai. Một cái máy đo không đổi ý khi đến một ranh giới. Có một phương trình nào cho tất cả không?

## Hỏi ngược lại {#sec:abt-turn-round}

Ai cũng hỏi: "Tôi đã thêm 20 mL. pH là bao nhiêu?" Câu hỏi này khó. Với một acid có một proton, bạn phải giải một phương trình bậc ba theo $h$, còn với citric acid thì là bậc năm. Bạn có thể chia đôi một khoảng cho đến khi có nó (@sec:spc-halving), nhưng bạn phải làm lại cho từng điểm.

Bây giờ hãy hỏi: "pH là 5. Đã thêm bao nhiêu?" Bỗng nhiên mọi thứ trong bình đều đã biết. Ở pH 5, nồng độ $h$ của $\ce{H3O+}$ là $10^{-5}$ mol/L. Nồng độ của $\ce{OH-}$ là $10^{-9}$ mol/L. Và điện tích trung bình $\bar{z}$ của acid cũng đã biết, vì nó phụ thuộc vào pH và không phụ thuộc vào gì khác. Chỉ còn lại thể tích, và nó ra sau một phép chia (@fig:abt-turn-question).

::: figure fig:abt-turn-question {fig=a1-05-turn-the-question width=1}
Hai chiều đi qua cùng một phương trình. Từ thể tích đến pH, con đường lên dốc, bằng cách chia đôi. Từ pH đến thể tích, đó là một phép chia.
:::

Trong cả hai trường hợp bạn vẽ cùng một đường cong. Không ai nhìn một đường cong đã xong mà nói được bạn đến từ phía nào.

## Cuốn sổ có sodium trong đó {#sec:abt-account}

::: derivation der:abt-volume (Thể tích ứng với một pH cho trước) {lean="none: đại số sơ cấp từ cân bằng điện tích"}
Một bình có thể tích $V_0$ của một acid với nồng độ tổng $c_0$. Người ta thêm vào một thể tích $V$ sodium hydroxide nồng độ $c_\mathrm{b}$. Bây giờ mọi thứ ở trong thể tích $V_0 + V$. (Ta coi các thể tích là cộng được với nhau. Với dung dịch loãng thì như thế là đủ tốt.)

Trong đó có những ion nào? Bên dương là sodium và $\ce{H3O+}$. Bên âm là các ion của acid, tính ra $\bar{z}$ điện tích cho mỗi phân tử, và $\ce{OH-}$. Hai bên bằng nhau:

$$ h + \frac{c_\mathrm{b}V}{V_0+V} = \frac{\bar{z}\,c_0V_0}{V_0+V} + \frac{K_\mathrm{w}}{h} . $$ {#eq:abt-account}

Hãy viết $\Delta = h - K_\mathrm{w}/h$ cho phần dư của $\ce{H3O+}$ so với $\ce{OH-}$, chuyển nó về một bên rồi nhân với $V_0+V$:

$$ \Delta\,(V_0+V) + c_\mathrm{b}V = \bar{z}\,c_0V_0 . $$

Bây giờ gom những số hạng có $V$ lại, rồi chia.
:::

::: law law:abt-volume-from-ph (Thể tích là một hàm của pH) {evidence=lab:abt-the-curve-of-1955 lean="none: định luật dựa vào cân bằng điện tích, và phép thử của nó là bài thực hành với số liệu"}
Một acid có nồng độ $c_0$ và thể tích $V_0$ được chuẩn độ bằng một base mạnh nồng độ $c_\mathrm{b}$. Ở một pH cho trước, thể tích base là

$$ V = V_0\,\frac{\bar{z}\,c_0 - \Delta}{c_\mathrm{b} + \Delta}, \qquad \Delta = h - \frac{K_\mathrm{w}}{h} . $$ {#eq:abt-volume}
:::

@fig:abt-account cho thấy cũng cân bằng ấy dưới dạng hai cặp cột.

::: figure fig:abt-account {fig=a1-05-account-with-sodium width=1}
Cuốn sổ điện tích ở pH 5 và ở pH 10, tính bằng mmol/L. Chất chuẩn độ vào sổ dưới tên sodium. Ở pH 5, hai ion tự do của nước quá nhỏ, không vẽ được.
:::

Hãy xem phương trình nói gì trước khi bạn đặt số vào. Ở giữa đường cong, $\Delta$ rất nhỏ. Khi đó $V = V_0\bar{z}c_0/c_\mathrm{b}$, và thể tích base đo thẳng điện tích trung bình. *Một đường cong chuẩn độ là cầu thang của $\bar{z}$, vẽ nằm ngang* (so với @fig:abt-sideways). Lúc kết thúc, $\bar{z}$ là 1, và thể tích là $V_\mathrm{e} = V_0c_0/c_\mathrm{b}$, phép tính đơn giản mà bạn biết từ Tập P2. Chỉ ở hai đầu của đường cong, nơi chính dung dịch rất acid hoặc rất base, $\Delta$ mới có tiếng nói.

::: figure fig:abt-sideways {fig=a1-05-volume-against-ph width=1}
Phương trình đúng như nó là: mỗi pH một thể tích. Hãy xoay trang giấy một phần tư vòng rồi nhìn nó trong gương, và bạn có đường cong quen thuộc.
:::

Hằng số $K_\mathrm{a}$ nấp trong $\bar{z}$. Với một proton, $\bar{z} = K_\mathrm{a}/(h + K_\mathrm{a})$. Với ba proton thì trong đó có ba hằng số, còn @eq:abt-volume vẫn như cũ. Với một acid mạnh, $\bar{z}$ lúc nào cũng bằng 1. Với hai acid trong một bình, hãy viết $\bar{z}_1c_1 + \bar{z}_2c_2$ thay cho $\bar{z}c_0$. Một phương trình, và bạn chỉ thay đám đông.

## Một đường cong trong mười dòng {#sec:abt-ten-lines}

::: example ex:abt-one-row (Một hàng của bảng)
Ở pH 5, trong bình có 25,00 mL acetic acid (0,100 mol/L, base 0,100 mol/L) đã có bao nhiêu base?

1. $h = 10^{-5}$ mol/L, và $K_\mathrm{w}/h = 10^{-9}$ mol/L. Vậy $\Delta = 1{,}0 \times 10^{-5}$ mol/L.
2. $K_\mathrm{a} = 10^{-4{,}757} = 1{,}750 \times 10^{-5}$ mol/L. Vậy $\bar{z} = 1{,}750/(1{,}000 + 1{,}750) = 0{,}6364$.
3. $$ V = \qty{25.00}{mL} \cdot \frac{\qty{0.06364}{} - \qty{0.00001}{}}{\qty{0.10000}{} + \qty{0.00001}{}} = \qty{15.91}{mL}. $$

Máy tính, với nhiều chữ số hơn, cho 15,904 mL. Và @fig:abt-ten-lines cho thấy cũng ba bước ấy như một con đường từ trái sang phải.
:::

::: figure fig:abt-ten-lines {fig=a1-05-curve-in-ten-lines width=1}
Một hàng và điểm của nó. pH cho đám đông, đám đông cho thể tích. Mười hàng như thế cho đường cong.
:::

Hãy làm như vậy mười lần, và bạn có một đường cong mà không quy tắc ngắn nào làm tốt hơn được.

| pH | $\bar{z}$ | $\Delta$, mol/L | $V$, mL |
| --- | --- | --- | --- |
| 3 | 0,0172 | 0,0010 | 0,18 |
| 4 | 0,1489 | 0,0001 | 3,69 |
| 4,757 | 0,5000 | 0,00002 | 12,49 |
| 5 | 0,6364 | 0,00001 | 15,90 |
| 6 | 0,9459 | 0,000001 | 23,65 |
| 7 | 0,9943 | 0 | 24,86 |
| 8 | 0,9994 | −0,000001 | 24,99 |
| 9 | 0,9999 | −0,00001 | 25,00 |
| 10 | 1,0000 | −0,0001 | 25,05 |
| 11 | 1,0000 | −0,0010 | 25,51 |
| 12 | 1,0000 | −0,0100 | 30,56 |

pH 13 cho gì? Tử số là $0{,}100 + 0{,}100 = 0{,}200$, còn mẫu số là $0{,}100 - 0{,}100 = 0$. Không có thể tích nào như thế. Cái bình không thể có tính base mạnh bằng dung dịch chảy vào nó, dù người ta để chảy bao lâu. Phương trình biết điều này, tuy không ai bảo nó.

Còn pH 2? Bạn được một thể tích âm, −2,2 mL. Đó cũng không phải là chuyện vô nghĩa. Ở pH 2, cái bình acid hơn mức mà acetic acid 0,100 mol/L làm ra được. Vậy phải *lấy bớt* base ra. Một thể tích âm trong bảng của bạn có nghĩa là pH ấy không thuộc về đường cong.

## Chỗ các quy tắc ngắn rời khỏi đường cong {#sec:abt-short-rules}

Thế thì các quy tắc của Tập P2 sai à? Không. @fig:abt-short-rules đặt tất cả lên đường cong chính xác. Quy tắc của dung dịch đệm, $\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{V}{V_\mathrm{e}-V}$, tốt đến mức bạn không thấy chỗ khác nhau từ 2 mL đến 24,9 mL. Nó hỏng ở cả hai đầu, nơi một trong hai bên của cặp gần như đã hết và một ít ion của nước bắt đầu có trọng lượng.

::: figure fig:abt-short-rules {fig=a1-05-short-rules-on-exact-curve width=1}
Bốn quy tắc ngắn, mỗi quy tắc với đoạn đường cong mà ở đó nó lệch chưa đến 0,02. Tính cho cái bình của @ex:abt-ethanoic.
:::

Vậy hãy dùng một quy tắc ngắn khi bạn biết mình đang ở đoạn nào của đường cong. Hãy dùng phương trình khi bạn không biết, khi acid có nhiều proton với các hằng số nằm sát nhau, hoặc khi dung dịch loãng. Và hãy dùng nó để kiểm tra một quy tắc mà có người đưa cho bạn.

Một base được chuẩn độ bằng một acid không cần ý tưởng nào mới. Gọi $\bar{n}$ là số proton mà một phân tử base đã nhận, tính trung bình. Cũng cuốn sổ ấy, với chloride thay cho sodium, cho

$$ V = V_0\,\frac{\bar{n}\,c_0 + \Delta}{c_\mathrm{a} - \Delta} . $$ {#eq:abt-base}

Đường cong trồng cây chuối: nó bắt đầu ở trên cao rồi đi xuống. @fig:abt-mirror ở mục sau có một đường như thế.

::: check chk:abt-one-row
@fig:abt-check-row có một chỗ trống trên đường cong của formic acid (methanoic acid), $\mathrm{p}K_\mathrm{a} = 3{,}745$ [@harveyacpka2026]: 25,00 mL với 0,100 mol/L, và base 0,100 mol/L.

1. Hãy tính thể tích cho pH 4. Điểm ấy thuộc về chỗ nào?
2. Trong năm chỗ được đánh dấu, chỗ nào đúng?
3. Không dùng máy tính: ở khoảng thể tích nào thì pH bằng 3,745?
:::

::: figure fig:abt-check-row {fig=a1-05-check-one-row width=1}
Cho phần tự kiểm tra. Đường cong thiếu một điểm, và chỉ một trong năm dấu ở đúng chỗ.
:::
