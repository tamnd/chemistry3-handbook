---
title: Nhiệt đi qua một lát mỏng
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/01-heat-crosses-a-slice.md
source_hash: 2fc68b93
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tấm phẳng có một mặt nóng và một mặt lạnh. Nhiệt đi từ mặt nóng sang mặt lạnh, lúc nào cũng thế, mà chẳng ai đẩy nó.

## Các nguyên tử truyền tay nhau sự rung {#sec:cdc-shaking}

Ở chỗ nóng, các nguyên tử rung mạnh. Ở chỗ lạnh, chúng rung nhẹ hơn. Nguyên tử rung mạnh thì va vào nguyên tử bên cạnh, và nguyên tử bên cạnh rung mạnh lên. Cứ thế, sự rung đi từ nguyên tử này sang nguyên tử khác, mà không nguyên tử nào rời chỗ (@fig:cdc-shaking-goes-on). Đó là sự dẫn nhiệt.

::: figure fig:cdc-shaking-goes-on {fig=t2-03-shaking-goes-on width=1}
Một hàng nguyên tử trong chất rắn. Nguyên tử bên trái rung mạnh. Nó truyền một phần sự rung cho nguyên tử bên cạnh. Các nguyên tử ở lại, còn nhiệt đi tiếp. Hình vẽ.
:::

Kim loại còn có cách thứ hai. Các electron tự do của nó chạy khắp cả miếng và mang năng lượng theo. Vì thế cái thìa kim loại trong bát canh nóng thì ấm đến tận cán, còn thìa gỗ thì không.

Trong chất khí, không có nguyên tử nào xếp hàng cạnh nhau cả. Các phân tử bay, gặp nhau rồi chia nhau năng lượng. Mỗi xentimét khối chỉ có ít phân tử, nên khí đứng yên là con đường tồi cho nhiệt.

Hãy đếm phần đi qua. **Mật độ dòng nhiệt** $J_q$ là lượng nhiệt đi qua một mét vuông trong một giây. Đơn vị của nó là W/m², vì một oát là một jun trong mỗi giây. Đây là cùng một loại số với mật độ dòng của đường ở Chương 1 (@def:stw-molar-flux), chỉ thay mol bằng jun.

## Độ dốc làm nhiệt chạy {#sec:cdc-fourier}

Cái gì quyết định mật độ dòng này lớn hay nhỏ? Hãy thử với một tấm phẳng trong đầu.

- Cho mặt nóng hơn mặt lạnh gấp đôi số độ. Khi ấy mỗi nguyên tử truyền đi gấp đôi.
- Làm tấm dày gấp đôi. Khi ấy cũng độ giảm ấy phải chia cho số nguyên tử gấp đôi, và mỗi nguyên tử chỉ truyền đi một nửa.

Vậy chỉ có *độ dốc* của nhiệt độ là đáng kể, tức là độ giảm trên mỗi mét. Đó là điều Joseph Fourier đã viết ra.

::: law law:cdc-fourier (Định luật Fourier) {lean="none: một định luật của tự nhiên"}
Trong một vật đứng yên, mật độ dòng nhiệt đi xuống dốc nhiệt độ:
$$ J_q = -\lambda\,\frac{\mathrm dT}{\mathrm dx} . $$ {#eq:cdc-fourier}
Hệ số $\lambda$ là **độ dẫn nhiệt** của vật liệu, tính bằng W/(m K). Với một tấm phẳng dày $d$, có hai mặt ở $T_1$ và $T_2$, ta được
$$ J_q = \lambda\,\frac{T_1 - T_2}{d} . $$ {#eq:cdc-slab}
:::

Dấu trừ nghĩa là "xuống dốc". Khi nhiệt độ giảm về bên phải, $\mathrm dT/\mathrm dx$ âm, và mật độ dòng sang phải thì dương. Độ dốc không cần biết số không của nhiệt độ nằm ở đâu, nên ở đây kelvin và độ Celsius cho cùng một con số.

::: figure fig:cdc-three-laws-second-card {fig=t2-03-three-laws-second-card width=1}
Ba tấm thẻ, một hình vẽ. Động lượng, nhiệt và phân tử, mỗi thứ đi xuống dốc của riêng mình. Bây giờ hai tấm đã đầy, và Chương 4 sẽ quay lại với tấm thứ ba.
:::

Hãy nhìn ba tấm thẻ trong @fig:cdc-three-laws-second-card. Định luật Fick ở @law:stw-fick có cùng dạng. Đây không chỉ là một sự trùng hợp cho đẹp. Nó có nghĩa là: điều gì bạn học được về nhiệt trong tấm phẳng, bạn biết chắc cho cả đường trong tấm phẳng.

## Từ không khí đến đồng: gấp mười nghìn lần {#sec:cdc-conductivity}

| Vật liệu | $\lambda$, W/(m K) |
| --- | ---: |
| không khí đứng yên | 0,026 |
| bông khoáng | 0,04 |
| vải khô | 0,05 |
| gỗ, ngang thớ | 0,15 |
| nước đứng yên | 0,60 |
| gạch | 0,7 |
| kính cửa sổ | 1,0 |
| thép không gỉ | 16 |
| nhôm | 235 |
| đồng | 400 |

Chúng tôi làm tròn các con số này cho cuốn sách, từ một bảng có nhiều giá trị đo được [@wikipediathermalconductivities2026]. Gỗ này với gỗ kia khác nhau đến ba lần, gạch cũng vậy. Vậy hãy dùng chữ số thứ nhất và đừng tin chữ số thứ hai.

::: figure fig:cdc-ladder-of-conductivity {fig=t2-03-ladder-of-conductivity width=1}
Cũng bảng ấy, xếp thành cái thang theo luỹ thừa của mười. Không khí ở dưới cùng, đồng ở trên cùng. Bông, vải và gỗ đứng gần không khí, vì trong chúng đầy không khí.
:::

Hãy đọc cái thang từ dưới lên (@fig:cdc-ladder-of-conductivity). Không khí đứng yên là thứ tốt nhất để bọc một ngôi nhà, mà lại chẳng tốn tiền. Khổ nỗi là không khí không chịu đứng yên. Chỗ ấm thì nó bay lên, chỗ lạnh thì nó chìm xuống, và nó mang nhiệt theo. Vì thế người ta cho vào không khí một thứ để giữ nó lại: sợi thuỷ tinh, len, lông vũ, bọt trong miếng xốp. *Lớp cách nhiệt là không khí không chạy đi được.* Chính các sợi chỉ làm nó kém đi một chút, 0,04 thay cho 0,026.

::: example ex:cdc-one-layer (Cùng một độ giảm qua gạch và qua bông khoáng)
*Câu hỏi.* Một lớp rộng 1 m² có hai mặt ở 17 °C và 2 °C. Bao nhiêu nhiệt đi qua 25 cm gạch, và bao nhiêu đi qua 10 cm bông khoáng?

*Gạch:*
$$ J_q = \qty{0.7}{W/(m.K)}\times\frac{\qty{15}{K}}{\qty{0.25}{m}} = \qty{42}{W/m^2} . $$
*Bông khoáng:*
$$ J_q = \qty{0.04}{W/(m.K)}\times\frac{\qty{15}{K}}{\qty{0.10}{m}} = \qty{6.0}{W/m^2} . $$

*Nhìn lại.* Lớp bông mỏng hơn mà chỉ cho qua một phần bảy. Phải bao nhiêu gạch thì mới bằng 10 cm bông? Bạn cần cùng một $d/\lambda$: $0{,}10\times0{,}7/0{,}04 = 1{,}75$ m. Chẳng ai xây tường như thế.
:::

## Vì sao nhiệt độ giảm theo đường thẳng {#sec:cdc-steady}

Hãy lấy một lát mỏng ở giữa tấm phẳng. Nhiệt vào ở bên trái và ra ở bên phải. Nếu phần vào nhiều hơn phần ra thì lát mỏng ấm lên. Sau một thời gian, chẳng có gì thay đổi nữa. Khi ấy phần vào bằng phần ra, và điều này đúng cho mọi lát trong tấm. Cùng một mật độ dòng trong cùng một vật liệu nghĩa là cùng một độ dốc ở mọi chỗ. Vậy nhiệt độ giảm theo một *đường thẳng*.

Đây lại là cân bằng của @sec:stw-slice. Dòng nhiệt ở trạng thái dừng, nhưng tấm phẳng không ở trạng thái cân bằng. Nhiệt chảy qua nó suốt ngày đêm, và ở phía nóng phải có người trả tiền cho nhiệt ấy.

Hãy cẩn thận với hai từ. *Dừng* nghĩa là không có gì thay đổi theo thời gian. *Đều* nghĩa là mọi chỗ có cùng nhiệt độ. Tường nhà mùa đông có thể ở trạng thái dừng. Nó không đều, nếu không thì sưởi ấm chẳng tốn đồng nào.

::: figure fig:cdc-check-slab {fig=t2-03-check-slab width=1}
Bốn tấm phẳng cùng một vật liệu, cùng hai nhiệt độ. Tấm đầu tiên là tấm để so sánh.
:::

::: check chk:heat-crosses-a-slice
1. Hãy nhìn các tấm trong @fig:cdc-check-slab. Tấm B dày gấp đôi A, tấm C có diện tích gấp đôi, tấm D có cả hai. Hãy so *mật độ dòng* và *tổng lượng nhiệt* mỗi giây của chúng với A.
2. Một lớp vải dày 4 mm, hai mặt ở 33 °C và 25 °C. Mật độ dòng là bao nhiêu?
3. Trong bức tường làm từ một vật liệu, nhiệt độ giảm 3 K ở xentimét đầu tiên và 2 K ở xentimét cuối cùng. Bức tường có ở trạng thái dừng không? Nó đang ấm lên hay lạnh đi?
:::
