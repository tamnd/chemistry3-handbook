---
title: Màng đứng yên
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/02-the-still-film.md
source_hash: a377daf2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái cốc có nước đến nửa cốc. Trên mặt nước có một lớp không khí, và thành cốc che cho nó khỏi gió của căn phòng. Ở đáy lớp này, không khí đầy hơi nước. Ở trên cùng, căn phòng mang hết hơi nước đi. Ở giữa thì sao?

## Không có gì ở lại, nên đường phân bố thẳng {#sec:mfx-straight-line}

Lúc đầu, không khí trong cốc khô như trong phòng. Hơi nước leo dần vào, và đường phân bố lớn lên từ dưới. Việc này kéo dài bao lâu? Chiếc đồng hồ ở @sec:stw-clock cho câu trả lời. Với 5 cm không khí thì cần $L^2/2D = 0{,}05^2/(2\times2{,}4\times10^{-5}) = 52$ s. Sau vài phút thì không còn gì thay đổi nữa. Đây là [[steady-state|trạng thái dừng]], và nó giữ nguyên nhiều ngày, vì mỗi ngày mặt nước hạ chưa đến một milimét.

Bây giờ hãy cắt một lát mỏng trong lớp không khí (@fig:mfx-film-straight-line). Không có gì ở lại trong lát ấy. Vậy mật độ dòng vào ở dưới bằng mật độ dòng ra ở trên. Điều này đúng với *mọi* lát, nên ở mọi độ cao mật độ dòng như nhau. Nhưng theo định luật Fick, mật độ dòng là $D$ nhân với độ dốc. Cùng mật độ dòng và cùng $D$ thì chỗ nào cũng cùng độ dốc. Đường có một độ dốc duy nhất là đường thẳng.

::: figure fig:mfx-film-straight-line {fig=t2-04-film-straight-line width=1}
Hơi nước trên mặt nước trong cốc, thấp hơn miệng cốc 5 cm, trong căn phòng có một nửa lượng hơi ẩm mà nó chứa được. Nồng độ giảm theo một đường thẳng. Các mũi tên của mật độ dòng dài như nhau ở mọi độ cao. Do tính ra.
:::

::: definition def:mfx-still-film (Màng đứng yên) {lean="none: một định nghĩa"}
**Màng đứng yên** là một lớp khí hay lỏng trong đó không có gì chảy, và mỏng đến mức đường phân bố của nó lúc nào cũng ở trạng thái dừng. Nó có bề dày $\delta$ và hai phía với nồng độ cố định. Nó không giữ lại gì cho riêng mình. *Vào ở phía này bao nhiêu thì ra ở phía kia bấy nhiêu.*
:::

::: derivation der:mfx-film (Mật độ dòng qua một màng) {lean="none: một cân bằng trên lát mỏng và một định luật của tự nhiên"}
1. Đường phân bố ở trạng thái dừng, nên lát giữa hai độ cao giữ nguyên lượng chất của mình. Mật độ dòng vào bằng mật độ dòng ra.
2. Vậy $J$ không phụ thuộc vào độ cao. Với $J = -D\,\mathrm{d}c/\mathrm{d}x$ thì độ dốc ở đâu cũng là $-J/D$.
3. Đường này giảm từ $c_1$ xuống $c_2$ trên chiều dài $\delta$. Độ dốc của nó là $-(c_1 - c_2)/\delta$.
4. Ghép hai điều lại:
$$ J = \frac{D\,(c_1 - c_2)}{\delta} = \frac{c_1 - c_2}{\delta/D} . $$ {#eq:mfx-film}
:::

Hãy đọc dạng cuối như bạn đọc một bức tường ở @sec:cdc-resistance. Trên vạch là độ chênh, thứ đẩy các phân tử đi. Dưới vạch là một *trở lực*, $\delta/D$. Nó có đơn vị s/m. Màng không khí dày 1 mm có $10^{-3}/(2{,}4\times10^{-5}) = 42$ s/m với hơi nước. Hai màng xếp thành hàng thì có tổng của cả hai.

::: figure fig:mfx-half-the-film {fig=t2-04-half-the-film width=1}
Màng mỏng một nửa thì mật độ dòng gấp đôi. Hai phía có cùng các nồng độ ấy, chỉ quãng đường ở giữa là khác.
:::

Từ đó suy ra ba điều, và điều nào cũng đáng nhìn lại lần nữa.

- *Màng mỏng một nửa cho mật độ dòng gấp đôi* (@fig:mfx-half-the-film). Quãng đường ngắn một nửa thì độ dốc gấp đôi. Ở đây không có bình phương của chiếc đồng hồ. Đồng hồ cho biết những phân tử *đầu tiên* cần bao lâu, còn cái màng đã có từ một lúc rồi thì có phân tử ở khắp quãng đường.
- *Chỉ độ chênh là quan trọng.* Một bên ẩm và một bên ẩm hơn nữa cho cùng mật độ dòng như một bên khô và một bên chỉ ẩm chút ít, nếu độ chênh bằng nhau.
- *Màng không quan tâm ai đi qua.* Oxygen, hơi nước và nước hoa có thể qua màng cùng một lúc, mỗi thứ xuống dốc của mình.

## Hai mực nước, một hệ số {#sec:mfx-two-levels}

Bây giờ là hai cái cốc của phần dự đoán (@fig:mfx-glass-with-two-levels).

::: figure fig:mfx-glass-with-two-levels {fig=t2-04-glass-with-two-levels width=1}
Hai cái cốc. Ở một cốc, hơi nước phải đi 1 cm, ở cốc kia là 5 cm. Đến miệng cốc thì căn phòng mang hơi nước đi.
:::

::: example ex:mfx-glass (Một cốc nước mất bao nhiêu trong một ngày?)
*Câu hỏi.* Mặt nước thấp hơn miệng cốc 5 cm. Phòng và nước đều có 20 °C, độ ẩm tương đối là 50 phần trăm. Trong một ngày, mực nước hạ bao nhiêu?

*Hai phía.* Sát mặt nước, không khí đầy hơi: $c_1 = 0{,}960$ mol/m³. Ở miệng cốc là không khí của phòng: $c_2 = 0{,}480$ mol/m³.

*Mật độ dòng.*
$$ J = \frac{\qty{2.4e-5}{m^2/s}\times\qty{0.480}{mol/m^3}}{\qty{0.05}{m}} = \qty{2.30e-4}{mol/(m^2 s)} . $$

*Trong một ngày.* Nhân với 86 400 s và 0,0180 kg/mol thì được 0,36 kg cho mỗi mét vuông. Một lớp nước 0,36 mm có khối lượng như thế.

*Các mực nước khác.* Mật độ dòng tỉ lệ với một chia cho độ sâu:

| Độ sâu dưới miệng cốc | 1 cm | 2 cm | 5 cm | 8 cm |
| ------------------- | ---: | ---: | ---: | ---: |
| mực nước hạ trong một ngày | 1,8 mm | 0,9 mm | 0,36 mm | 0,22 mm |
| nước mất trong một ngày, miệng cốc 35 cm² | 6,3 g | 3,1 g | 1,3 g | 0,8 g |

*Nhìn lại.* Cốc thứ nhất mất gấp năm lần cốc thứ hai, vì màng của nó mỏng bằng một phần năm. Vậy câu trả lời thứ ba của phần dự đoán là đúng. Nếu ở đây chiếc đồng hồ quyết định thì con số là hai mươi lăm, còn nếu chỉ diện tích là quan trọng thì là một.
:::

Bạn đã chọn "như nhau", vì hai cốc có cùng bề mặt? Đó là câu trả lời tự nhiên nhất. Ở cả hai cốc, bề mặt gửi đi cùng một số phân tử. Nhưng nó nhận lại gần như tất cả, và cốc có mực nước thấp thì nhận lại nhiều hơn một chút.

> **Mặt nước hạ xuống mà lại gọi là dừng?** Mỗi ngày mực nước hạ 0,36 mm. Đường phân bố chỉ cần khoảng một phút để khớp với mực nước mới. Vậy lúc nào nó cũng là đường phân bố ứng với mực nước của lúc ấy. Người ta gọi màng như thế là *gần như dừng*. Giọt nước ở Mục 4.4 sẽ dùng cùng mẹo này.

::: figure fig:mfx-check-steady {fig=t2-04-check-steady width=1}
Dùng cho phần tự kiểm tra. Bốn đường phân bố trong một màng không có phản ứng. Chỉ vài đường trong số đó có thể giữ nguyên như thế.
:::

## Một cái màng cầm được trong tay {#sec:mfx-plastic-wrap}

Màng không nhất thiết phải là một lớp khí. Tấm màng bọc bằng nhựa, vỏ quả, lớp sơn và kính áp tròng cũng là màng. Phân tử tan vào ở một phía, đi xuyên qua chất rắn, rồi ra ở phía kia (@fig:mfx-plastic-wrap).

::: figure fig:mfx-plastic-wrap {fig=t2-04-plastic-wrap width=1}
Hơi nước đi qua một tấm nhựa mỏng. Trong tấm nhựa có ít hơi nước hơn không khí, và phân tử đi rất chậm. Vì thế một tấm 0,01 mm giữ lại nhiều hơn mấy mét không khí đứng yên.
:::

Trong tấm nhựa, phân tử đi chậm hơn trong không khí rất nhiều. Hãy lấy một tấm 0,01 mm. Cứ cho rằng $D$ trong đó là $1\times10^{-12}$ m²/s, và phía ướt nhận vào 5 mol/m³ nước. Đây là số tròn của riêng chúng tôi. Khi phía kia khô thì
$$ J = \frac{10^{-12}\times5}{10^{-5}} = \qty{5e-7}{mol/(m^2 s)} . $$
Lớp không khí đứng yên phải dày bao nhiêu thì mới giữ được như thế? Từ @eq:mfx-film ta được $2{,}4\times10^{-5}\times0{,}96/(5\times10^{-7}) = 46$ m. Vì vậy quả táo bọc màng thì tươi lâu, và cũng vì vậy mà cuối cùng nó vẫn khô.

Với tấm nhựa, chúng tôi đã nói nó nhận vào bao nhiêu nước, và con số ấy không phải là nồng độ trong không khí. Giữa không khí và tấm nhựa, nồng độ có *bước nhảy*. Mục 4.5 nói về những bước nhảy như thế.

::: check chk:the-still-film
1. Trong bốn đường phân bố ở @fig:mfx-check-steady, đường nào có thể ở trạng thái dừng trong một màng không có phản ứng? Những đường kia thì sẽ thế nào?
2. Phòng có 20 °C, và độ ẩm tương đối tăng từ 50 lên 75 phần trăm. Lượng nước mà cốc mất đi thay đổi ra sao?
3. Một màng 2 mm và một màng 3 mm chồng lên nhau, đều bằng không khí. So với chỉ có màng thứ nhất thì mật độ dòng nhỏ đi bao nhiêu lần?
4. Thời gian để qua một lớp tỉ lệ với bình phương của bề dày. Vậy vì sao phần nước mất đi của hai cốc không theo tỉ lệ 1 trên 25?
:::
