---
title: Tám bước
source: content/B2-metabolism-and-bioenergetics/07-the-citric-acid-cycle/03-eight-steps.md
source_hash: 16f6f772
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn đã biết ý tưởng. Mục này có các tên gọi. Đừng học chúng như một danh sách. Ở mỗi trạm hãy hỏi một câu: *bước này để làm gì?*

## Đi một vòng {#sec:cit-around}

::: definition def:cit-cycle (Chu trình citric acid) {lean="none: một định nghĩa"}
**Chu trình citric acid** là một con đường khép kín gồm tám phản ứng. Trong mỗi lượt, một nhóm acetyl nối vào oxaloacetate, hai phân tử $\ce{CO2}$ rời đi, bốn cặp electron lên khay, một GTP hoặc ATP được làm ra, và một oxaloacetate trở về.
:::

Nó còn có những tên khác: *chu trình tricarboxylic acid*, vì citrate có ba nhóm carboxylate, và *chu trình Krebs*. Trong tế bào của chúng ta, nó chạy trong chất nền, căn phòng trong cùng của ti thể [@wikipediacitricacidcycle2026].

::: figure fig:cit-stations {fig=b2-07-eight-stations width=1 interactive=walk-the-eight-steps}
Tám trạm. Số trên mỗi mũi tên là số của bước. Bên cạnh mũi tên là những gì đi vào và những gì đi ra.
:::

| Bước | Chuyện gì xảy ra | Để làm gì | Cái gì đi ra |
| ---: | ------------------------------ | ------------------------------ | ---------------- |
| 1 | acetyl−CoA và oxaloacetate làm thành citrate | hai nguyên tử carbon có chất mang | CoA−SH |
| 2 | citrate thành isocitrate | OH dời đến chỗ mà nó có thể thành C=O | |
| 3 | isocitrate thành 2-oxoglutarate | C=O cách đúng khoảng, $\ce{CO2}$ thứ nhất đi | $\ce{CO2}$, NADH |
| 4 | 2-oxoglutarate thành succinyl−CoA | như với pyruvate, $\ce{CO2}$ thứ hai đi | $\ce{CO2}$, NADH |
| 5 | succinyl−CoA thành succinate | thioester trả tiền cho một liên kết phosphate | GTP hoặc ATP, CoA−SH |
| 6 | succinate thành fumarate | hai H đi, một C=C đến | $\ce{FADH2}$ |
| 7 | fumarate thành malate | nước mang đến một OH | |
| 8 | malate thành oxaloacetate | OH thành C=O | NADH |

Hãy cắt vòng ở giữa. *Các bước 1 đến 4 bỏ đi hai nguyên tử carbon. Các bước 5 đến 8 lấy lại nhóm C=O.* Nửa thứ hai có một nhịp mà bạn sẽ gặp lại ở chất béo: lấy hai H đi thì có C=C, thêm nước thì có OH, lấy thêm hai H nữa thì có C=O.

Hai điều nhỏ. Ở bước 6, cái khay không phải là NAD⁺ mà là FAD, và nó không trôi đi. Nó được gắn sẵn trong enzyme, và enzyme ấy nằm trong màng trong. Chương 10 làm rỗng cái khay này ngay tại chỗ. Và ở bước 5 có hai enzyme, một enzyme làm ra GTP và một enzyme làm ra ATP [@wikipediacitricacidcycle2026]. Chúng tôi viết GTP, và đếm nó như ATP.

## Sổ sách của một lượt {#sec:cit-books}

Hãy cộng tám phản ứng lại. Mọi thứ được làm ra ở bước này và dùng ở bước sau thì triệt tiêu, và còn lại là:

$$ \begin{aligned} & \text{acetyl-CoA} + 3\,\ce{NAD+} + \ce{FAD} + \ce{GDP} + \mathrm{P_i} + 2\,\ce{H2O} \\ &\quad \longrightarrow 2\,\ce{CO2} + \ce{CoA-SH} + 3\,\ce{NADH} + 2\,\ce{H+} + \ce{FADH2} + \ce{GTP} \end{aligned} $$ {#eq:cit-one-turn}

Đây không phải là một định luật mới. Nó là tổng của tám dòng, như một hoá đơn là tổng của những thứ bạn đã mua. (Viết bao nhiêu H⁺ thì tuỳ cách viết các phosphate. Chúng tôi lấy các ion ở pH cao hơn 7 một chút.)

Oxaloacetate không đứng ở bên nào cả. Nó đã vào và nó đã ra. Nó là một phụ tá, và ở @sec:cit-which-first bạn sẽ thấy người ta đã tìm ra nó chính là nhờ điều ấy.

::: example ex:cit-one-turn (Các electron có khớp không?)
Bốn cái khay, mỗi khay hai electron, đã đi ra. Nhóm acetyl có tám electron để cho không?

Hãy viết ra giấy phản ứng đốt nhóm ấy. Một thioester và acid làm ra nó có số electron như nhau, nên chúng ta được phép đếm với acetate:
$$ \ce{CH3COO- + 2 O2 + H+ -> 2 CO2 + 2 H2O}. $$
Hai phân tử $\ce{O2}$ nhận $2 \times 4 = 8$ electron. Ở phía kia, $3 \times 2$ trong NADH và $1 \times 2$ trong $\ce{FADH2}$ là 8.

*Điều này có nghĩa là:* không mất gì và không có gì từ hư không mà đến. Bây giờ mọi electron của hai nguyên tử carbon đều ngồi trên khay. Chưa electron nào chạm vào oxygen.
:::

Bạn có thể ghi cuốn sổ này ở từng trạm. Hãy đếm xem phân tử còn cho oxygen được bao nhiêu electron: citrate 18, isocitrate 18, 2-oxoglutarate 16, succinate 14, fumarate 12, malate 12, oxaloacetate 10. Mỗi khay lấy đi hai, và bước không có khay thì không lấy gì (@fig:cit-electrons).

::: figure fig:cit-electrons {fig=b2-07-eight-electrons width=1}
Bốn cuốn sổ của một lượt. Bên trái, một nhóm acetyl và bốn khay đầy của nó. Bên phải, cái bảng.
:::

Bây giờ là một câu hỏi có bẫy. *Bốn nguyên tử oxygen của hai $\ce{CO2}$ từ đâu đến?* Hãy nhìn vế trái của @eq:cit-one-turn. Ở đó không có $\ce{O2}$. Một nguyên tử đến cùng nhóm acetyl. Hai nguyên tử đến từ hai phân tử nước. Nguyên tử cuối đến từ phosphate, chất trao một nguyên tử oxygen của mình cho succinate ở bước 5. Không thấy đâu thứ oxygen mà bạn hít vào.

Đây là cân đối qua nhiều lượt. Nó không đi theo từng nguyên tử. Hai $\ce{CO2}$ của một lượt là các nhóm carboxylate cũ của oxaloacetate, và chúng mang theo các nguyên tử oxygen cũ của mình. Những nguyên tử mới ở lại trong vòng và rời đi sau.

## Bước lên dốc {#sec:cit-uphill}

Hãy nhìn bước 8. Malate cho NAD⁺ hai electron. Các thế ở Chương 4 nói một điều đáng lo: −0,17 V cho oxaloacetate và malate, −0,32 V cho NAD⁺ và NADH. Malate giữ electron của mình *chặt hơn* NADH. Làm đầy cái khay này thì tốn năng lượng Gibbs.

::: example ex:cit-hard-step (Oxaloacetate ít đến mức nào?)
Quãng lên dốc cao bao nhiêu, và có bao nhiêu oxaloacetate nằm cân bằng với malate?

Hai electron đi từ −0,17 V lên −0,32 V. Với $F$ = 96,485 kJ/(mol V):
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times (-\qty{0.32}{} - (-\qty{0.17}{})) = +\qty{28.9}{}\ \mathrm{kJ/mol}. $$
Ở 25 °C, hằng số của cân bằng này là $e^{-28{,}95/2{,}479} = 8{,}5 \times 10^{-6}$. Giả sử một ti thể có 1 mmol/L malate, và tám NAD⁺ cho mỗi NADH. Khi ấy
$$ [\text{oxaloacetate}] = \qty{8.5}{} \times 10^{-6} \times 8 \times 1\ \mathrm{mmol/L} = \qty{6.8}{} \times 10^{-5}\ \mathrm{mmol/L} = \qty{0.07}{}\ \text{µmol/L}. $$

*Điều này có nghĩa là:* cứ một oxaloacetate thì có khoảng 15 000 phân tử malate. (Bảng số thuộc về 25 °C, còn ti thể của chúng ta ở 37 °C. Điều này làm các con số xê dịch một chút. pH làm chúng xê dịch nhiều hơn: bảng số thuộc về pH 7, mà bước 8 thả ra một H⁺. Ở pH 8, oxaloacetate sẽ nhiều gấp mười, và vẫn ít hơn 1 µmol/L.) Nếu bước 1 đợi cho có nhiều hơn thì cả vòng sẽ đứng yên.
:::

::: figure fig:cit-hard-step {fig=b2-07-hard-step-is-pulled width=1}
Bước 8 và bước 1 trên cùng một thang năng lượng Gibbs. Bên trái, khi mọi thứ ở trạng thái chuẩn, bước 8 là một bức tường. Bên phải, với 0,07 µmol/L oxaloacetate, nó bằng phẳng, và bước 1 giữ cho oxaloacetate thấp như thế. (Với bước 1, chúng tôi lấy −31 kJ/mol của một liên kết thioester [@wikipediaacetylcoa2026], và ở bên phải lấy 0,1 mmol/L citrate, với lượng coenzyme A tự do bằng lượng đã mang nhóm acetyl.)
:::

Bước 1 không đợi. Thioester bị cắt đẩy nó mạnh đến mức nó lấy oxaloacetate cả khi gần như chẳng có. Nó hút cạn cái vũng nhỏ ấy, và malate chạy theo. Một bước lên dốc được bước đứng sau nó kéo đi. Vì thế cú đẩy đầu tiên phải mạnh như vậy, và vì thế cái vòng cần lưu huỳnh của mình.

::: example ex:cit-how-fast (Một ngày bao nhiêu lượt?)
Người ở Chương 1 thu vào 21,7 mol $\ce{O2}$ trong một ngày yên tĩnh. Có thể có bao nhiêu mol nhóm acetyl đi qua vòng?

Mỗi nhóm acetyl có tám electron, đủ cho hai $\ce{O2}$. Vậy nhiều nhất là
$$ \qty{21.7}{} / 2 = \qty{10.9}{}\ \mathrm{mol}. $$

*Điều này có nghĩa là:* không phải mọi oxygen đều dành cho các nhóm acetyl, vì các khay của những bước trước cũng cần một phần. Vậy 11 mol là cái trần. Nếu tất cả đến từ đường thì là hai phần ba của số ấy, khoảng 7 mol. Oxaloacetate cho ngần ấy lượt nặng gần 1 kg. Không ti thể nào chứa chừng ấy. Vẫn những phân tử đó quay hết lượt này đến lượt khác.
:::

::: check chk:cit-one-turn
@fig:cit-check-turn cho thấy hoá đơn của một lượt với bốn ô trống.

1. Hãy điền vào các ô.
2. Một phân tử glucose ứng với hai lượt. Với một glucose, bao nhiêu khay ra khỏi vòng, và thuộc loại nào?
3. Carbon rời đi ở những bước nào, và khay được làm đầy ở những bước nào? Có phải cùng những bước ấy không?
4. Vì sao oxaloacetate không có trên hoá đơn?
:::

::: figure fig:cit-check-turn {fig=b2-07-check-one-turn width=1}
Cho @chk:cit-one-turn. Bên trái là những gì đi vào một lượt, bên phải là những gì đi ra.
:::
