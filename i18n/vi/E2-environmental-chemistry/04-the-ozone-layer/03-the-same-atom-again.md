---
title: ---
source: content/E2-environmental-chemistry/04-the-ozone-layer/03-the-same-atom-again.md
source_hash: 6491a216
translator: agent:vi-2026-12
reviewed_by: ""
---
title: Lại nguyên tử ấy
---

## Một người giúp cho sự kết thúc {#sec:ozn-helper}

Bước kết thúc của ozone trong danh sách của Chapman thì chậm. Một nguyên tử oxygen phải đập trúng một phân tử ozone, và trong cái lạnh thì phần lớn các cú va chẳng làm được gì. Có một ngọn đồi chắn đường (@sec:fas-energy-profile). Vậy hãy tìm một người làm cho đường đi dễ hơn. Năm 1970, Paul Crutzen đề xuất chất khí NO, và nó đi hai bước [@crutzen1970]:

$$ \ce{NO + O3 -> NO2 + O2}, $$
$$ \ce{NO2 + O -> NO + O2}. $$

Hãy nhìn xem cái gì đứng bên phải dòng thứ hai. NO lại ở đó, tươi mới như lúc đầu. Nó có thể đi đến phân tử ozone kế tiếp, rồi kế tiếp nữa.

Bạn đã biết một người giúp như vậy. Đó là chất xúc tác (@def:cat-catalyst): nó mở một con đường với những bước khác, và cuối cùng vẫn có mặt như trước. NO là một chất như thế. Năm 1974, hai nhóm chỉ ra một chất nữa, một nguyên tử chlorine đơn lẻ [@molina1974; @stolarski1974]. Nó làm đúng việc ấy, và nhanh hơn:

$$ \ce{Cl + O3 -> ClO + O2}, $$ {#eq:ozn-cl-one}
$$ \ce{ClO + O -> Cl + O2}. $$ {#eq:ozn-cl-two}

::: figure fig:ozn-one-chlorine {fig=e2-04-one-chlorine width=1 interactive=one-chlorine}
Một nguyên tử chlorine trên vòng đi của nó. Nó lấy một nguyên tử oxygen của phân tử ozone và thành ClO. Một nguyên tử oxygen rời lại lấy nguyên tử ấy đi, và chlorine được tự do. Trên trang web, bạn đi tiếp từng bước và đếm số ozone đã mất. Hình vẽ.
:::

::: definition def:ozn-catalytic-loss (Sự phân huỷ ozone có xúc tác) {lean="none: một định nghĩa bằng lời"}
**Sự phân huỷ ozone có xúc tác** là một vòng phản ứng, trong đó một gốc tự do tham gia ở bước đầu và được tạo lại ở bước cuối. Cộng cả vòng lại thì ozone ít hơn trước, còn gốc tự do thì vẫn nhiều như cũ.
:::

Từ [[radical>|gốc tự do]] hợp với tất cả những người giúp này. NO, OH, Cl và Br có một electron không có bạn cặp (@def:rad-radical), và các oxide của chúng cũng vậy. Vì thế chúng rất dễ phản ứng với ozone.

## Gạch đi những gì quay lại {#sec:ozn-cross-out}

Làm sao biết cả một vòng thì làm được gì? Bạn viết các bước dưới nhau rồi cộng lại. Cái gì đứng ở cả hai bên thì gạch đi (@fig:ozn-cross-out).

::: derivation der:ozn-catalyst-comes-back (Người giúp rời khỏi phản ứng tổng)
1. Hãy viết một người giúp là X. Bước đầu là $\ce{X + O3 -> XO + O2}$, và bước hai là $\ce{XO + O -> X + O2}$.
2. Gộp tất cả các vế trái lại, và tất cả các vế phải lại:
$$ \ce{X + O3 + XO + O -> XO + O2 + X + O2}. $$
3. X đứng ở bên trái và ở bên phải. XO cũng vậy. Hãy gạch cả hai.
4. Còn lại là
$$ \ce{O3 + O -> 2 O2}. $$ {#eq:ozn-sum}
Đây chính là bước kết thúc của Chapman, @eq:ozn-end. Và trong đó không có X, dù X là chất gì.
:::

::: lean der:ozn-catalyst-comes-back
**Máy tính đã kiểm tra điều này.** Lean tự mình gạch bỏ. Dù X và XO là gì, hai bước ấy cộng lại vẫn cho @eq:ozn-sum. Với một vòng dài bao nhiêu cũng được, người giúp rời khỏi phản ứng tổng đúng vào khi bước cuối trả lại dạng ban đầu của nó. Đây là việc ghi sổ. Nó không nói một bước nhanh đến đâu, hay bước ấy có xảy ra không.
:::

::: figure fig:ozn-cross-out {fig=e2-04-cross-out width=1}
Ba người giúp, một phản ứng tổng. Trong mỗi vòng, hai bước được cộng lại. Người giúp và oxide của nó đứng ở cả hai bên và bị gạch đi. Phần còn lại giống nhau ở mọi dòng.
:::

::: example ex:ozn-cycle-sum (Cùng lượng nhiệt theo đường khác)
Một vòng với chlorine cho cùng phản ứng tổng như bước kết thúc của Chapman. Nó có cho cùng lượng nhiệt không?

Trước hết hãy đoán: phải thế. Đầu và cuối là cùng những phân tử ấy.

Phép tính, từ các nhiệt tạo thành đã đo [@demore1997]: Bước đầu toả 162 kJ/mol và bước hai toả 230 kJ/mol, cộng lại là 392 kJ/mol. Đường thẳng, một O và một $\ce{O3}$ thành hai $\ce{O2}$, toả 392 kJ/mol.

*Điều này có nghĩa là:* chlorine không thêm chút năng lượng nào. Đường đi xuống vốn đã có sẵn. Nguyên tử ấy chỉ dẹp ngọn đồi khỏi con đường.
:::

Đường đi dễ hơn bao nhiêu? Bảng dưới so sánh các bước ở 250 K, cỡ nhiệt độ ở 40 km. Các số tính từ những hằng số đo trong phòng thí nghiệm [@demore1997]. Bước $\ce{ClO + O}$ nhanh gấp 19 000 lần $\ce{O3 + O}$. Vậy chỉ một ClO giữa 19 000 phân tử ozone đã kết thúc nhiều ozone bằng cả con đường thẳng. Căn lều trên băng không nhìn thấy một lượng lớn của chất nào cả. Nó nhìn thấy một lượng rất ít làm được gì khi lượng ấy không bao giờ cạn.

| Bước | Hằng số tốc độ ở 250 K, tính bằng cm³ mỗi phân tử mỗi giây |
| --- | ---: |
| $\ce{O + O3 -> 2 O2}$ (kết thúc của Chapman) | $2{,}1\times 10^{-15}$ |
| $\ce{NO + O3 -> NO2 + O2}$ | $7{,}4\times 10^{-15}$ |
| $\ce{Br + O3 -> BrO + O2}$ | $6{,}9\times 10^{-13}$ |
| $\ce{Cl + O3 -> ClO + O2}$ | $1{,}0\times 10^{-11}$ |
| $\ce{ClO + O -> Cl + O2}$ | $4{,}0\times 10^{-11}$ |

::: misconception mis:ozn-used-up (Chlorine bị dùng hết)
"Nó phản ứng với ozone, vậy mỗi nguyên tử chlorine phá huỷ một phân tử ozone." Phần lớn các phản ứng bạn biết đều như vậy, và ở đây thì đó sẽ là tin vui. Vài trăm nghìn tấn của một chất khí hầu như chẳng làm hại nổi ba tỉ tấn ozone. Nhưng nguyên tử ấy quay lại. Cơ quan Bảo vệ Môi trường Hoa Kỳ cho biết một nguyên tử chlorine có thể phá huỷ hơn 100 000 phân tử ozone trước khi rời tầng bình lưu [@epaozonelayer2026].

*Một câu đúng hơn:* chlorine tham gia vào từng vòng, và ra khỏi vòng y như lúc đi vào (@sec:ozn-cross-out).
:::

## Chlorine ngủ ở đâu {#sec:ozn-sleep}

Nếu chỉ có thế thì đã chẳng còn chút ozone nào. Có thứ gì đó làm vòng ấy dừng lại.

Thỉnh thoảng một nguyên tử chlorine không gặp ozone mà gặp methane. Nó lấy của methane một nguyên tử hydrogen, như OH vẫn làm (@sec:atm-clock), và thành hydrogen chloride. Còn ClO có thể gặp $\ce{NO2}$ và nối với nó thành chlorine nitrate:

$$ \ce{Cl + CH4 -> HCl + CH3}, $$
$$ \ce{ClO + NO2 + M -> ClONO2 + M}. $$

HCl và $\ce{ClONO2}$ không làm gì ozone. Mọi electron của chúng đều có cặp. Chlorine *ngủ* trong đó (@fig:ozn-sleeps). Nó thức dậy khi OH lấy lại nguyên tử hydrogen, hoặc khi ánh sáng tách chlorine nitrate ra. Phần lớn thời gian, phần lớn chlorine trong tầng bình lưu đang ngủ, và chỉ một phần nhỏ đang đi vòng. Bạn sẽ chơi trò này với giấy ở @sec:ozn-slips.

::: figure fig:ozn-sleeps {fig=e2-04-where-the-chlorine-sleeps width=1}
Hai phân tử mà chlorine ngủ trong đó, hydrogen chloride và chlorine nitrate, và hai dạng phá huỷ ozone. Dấu chấm bên cạnh công thức là một electron không có bạn cặp.
:::

Cuối cùng thì chlorine rời đi. Không khí của tầng bình lưu chìm chậm trở lại phần không khí bên dưới, và ở đó HCl đi vào mưa.

Vậy vì sao muối của biển không gây hại như thế? Trong muối ấy có nhiều chlorine hơn tất cả những gì chúng ta từng làm ra. Nhưng nó tan trong nước, và mưa lấy nó ra trước khi nó lên được đến trên kia. Với chlorine của bể bơi cũng vậy. Một chất khí phải có hai tính chất thì mới nguy hiểm cho ozone. Nó phải mang chlorine hoặc bromine, và nó phải quá trơ đối với phần không khí bên dưới: không có hydrogen cho OH, và gần như không tan trong nước. Cũng có những chất khí tự nhiên làm được việc ấy. Năm 2020, chúng đưa lên khoảng 17 phần trăm lượng chlorine và khoảng 56 phần trăm lượng bromine trong tầng bình lưu [@wmo2022]. Không có chúng ta thì vẫn có một sự mất mát chậm, và một sự cân bằng.

::: check chk:ozn-catalyst
@fig:ozn-check-catalyst cho thấy ba vòng, mỗi vòng có hai bước.

1. Vòng nào là chu trình xúc tác? Vòng còn lại sai ở đâu?
2. Hãy viết phản ứng tổng của mỗi chu trình thật.
3. Một nguyên tử chlorine đi vòng trong 1 phần trăm thời gian, và ngủ trong phần còn lại. Điều đó làm sự mất mát chậm đi bao nhiêu? Nó có làm đổi phản ứng tổng không?
:::

::: figure fig:ozn-check-catalyst {fig=e2-04-check-catalyst width=1}
Dùng cho @chk:ozn-catalyst. Ba cặp bước, vẽ thành vòng. Mũi tên đi vào vòng là thứ đi vào, mũi tên đi ra khỏi vòng là thứ đi ra.
:::
