---
title: Sáu tốc độ của một cặp
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/04-six-speeds-of-one-couple.md
source_hash: 542edcdf
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, ta mới nhìn những đường cong tính ra. Những đường cong thật có nghe lời không? Ta lấy một bộ số liệu mà ai cũng tải về được, và mang theo một cái thước.

## Một số 0 đi theo {#sec:duk-ferrocene}

Trước hết ta cần một số 0. Trong nước đã có những điện cực so sánh mà ai cũng biết. Trong các chất lỏng khác, điện thế của chúng xê dịch từ bình này sang bình khác, từ ngày này sang ngày khác. Vì thế các nhà hoá học cho một cặp vào ngay trong chất lỏng và đếm từ điểm giữa của nó.

::: figure fig:duk-ferrocene {fig=p7-10-ferrocene width=1}
Ferrocene trong ba cách nhìn. Chất rắn màu cam, một nguyên tử sắt giữa hai vòng phẳng gồm carbon và hydrogen, và việc nó làm ở kim loại: nó cho một electron và vẫn nguyên một mảnh.
:::

Cặp hay được chọn là *ferrocene*, $\ce{Fe(C5H5)2}$. Nó được báo cáo lần đầu năm 1951. Nó tan trong hầu hết các chất lỏng hữu cơ và cho một electron, và việc này đi được cả hai chiều mà không hỏng gì [@wikipediaferrocene2026]. Một con vịt của ferrocene trong cùng bình đánh dấu một chỗ trên trục. Rồi người ta gọi chỗ ấy là số 0. Người ta viết "so với ferrocene", hoặc viết tắt là $\text{Fc}^+/\text{Fc}$.

## Các đường cong {#sec:duk-cobalt}

Chất ở đây là một ion cobalt nằm trong một vòng lớn và phẳng, một *cobalt porphyrin*. Trong cốc là dạng có $\ce{Co^{2+}}$. Ở kim loại, nó nhận một electron và trở thành dạng có $\ce{Co+}$:
$$ \ce{Co^{2+} + e- <=> Co+}. $$
Chất này có 1 mmol/L trong một chất lỏng hữu cơ tên là dimethylformamide, cùng với lượng muối nhiều gấp một trăm lần. Cái đĩa rộng 3 mm. Một dụng cụ đặt trong hộp không có oxygen tự pha các chất lỏng và tự ghi các đường cong [@sheng2024].

::: figure fig:duk-cobalt-six-speeds {fig=p7-10-cobalt-six-speeds width=1}
Cặp cobalt ở sáu tốc độ quét. Lần quét bắt đầu ở bên phải và đi sang trái, và đỉnh thứ nhất chĩa xuống: ở đây chất phản ứng nhận electron. Số liệu: Sheng và các cộng sự, 2024, CC BY 4.0 [@sheng2024data]; chúng tôi lấy một trong 420 bộ và đánh dấu các đỉnh.
:::

Trước hết là ba câu hỏi của chúng ta. Sự oxi hoá là dương, và các con số tăng về bên phải. Lần quét bắt đầu ở đầu dương. Vậy con vịt này lộn đầu xuống, và chẳng có gì sai cả.

Ta đọc hai đỉnh ở dòng điện lớn nhất và dòng điện nhỏ nhất trong tệp, tính từ dòng điện 0. *Khoảng cách hai đỉnh* là điện thế của đỉnh oxi hoá trừ đi điện thế của đỉnh khử. *Điểm giữa* là một nửa tổng của chúng.

| tốc độ quét, V/s | đỉnh thứ nhất, V | dòng điện, µA | đỉnh thứ hai, V | dòng điện, µA | khoảng cách, mV |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 0,20 | −1,312 | −17,8 | −1,241 | 12,2 | 71 |
| 0,32 | −1,314 | −22,5 | −1,240 | 15,5 | 74 |
| 0,50 | −1,318 | −28,1 | −1,240 | 19,4 | 78 |
| 0,80 | −1,319 | −35,9 | −1,235 | 24,9 | 84 |
| 1,26 | −1,320 | −45,5 | −1,234 | 31,9 | 86 |
| 2,00 | −1,333 | −57,3 | −1,237 | 39,5 | 96 |

## Phép thử thứ nhất: căn bậc hai {#sec:duk-test-root}

::: figure fig:duk-cobalt-root {fig=p7-10-cobalt-root width=1}
Đỉnh thứ nhất theo căn bậc hai của tốc độ quét. Chấm: đo được. Đường thẳng: đi qua 0 và qua giữa các chấm. Một màng dính vào kim loại sẽ đi theo đường nét đứt. Số liệu: Sheng và các cộng sự, 2024, CC BY 4.0 [@sheng2024data].
:::

Đường thẳng đi qua 0, và không chấm nào lệch quá khoảng 1 phần trăm. Tốc độ tăng mười lần và đỉnh tăng 3,22 lần. Căn bậc hai của 10 là 3,16. Vậy chất phản ứng tự đi. Nó không dính vào đĩa.

Đỉnh còn phải có *độ lớn* đúng. Ta biết diện tích và nồng độ, nên đọc được hệ số khuếch tán.

::: example ex:duk-d-from-a-peak (Hợp chất cobalt tự đi nhanh đến đâu?)
Đỉnh thứ nhất ở 0,20 V/s cao 17,8 µA. Cái đĩa rộng 3,0 mm, và $c^* = 1$ mmol/L. Lấy 25 °C.

*Diện tích.* $\pi\,(0{,}15\ \text{cm})^2 = \qty{0.0707}{cm^2}$.

*Mật độ dòng điện.* $17{,}8/0{,}0707 = 252$ µA/cm², tức là $\qty{2.52}{A/m^2}$.

*Lật ngược @eq:duk-peak.*
$$ D = \Bigl(\frac{j_\mathrm{p}}{\qty{0.4463}{}\,zFc^*}\Bigr)^2\frac{RT}{zFv} = \Bigl(\frac{\qty{2.52}{}}{\qty{0.4463}{}\times\qty{96485}{}\times1}\Bigr)^2\times\frac{\qty{0.02569}{}}{\qty{0.20}{}} = \qty{4.4e-10}{m^2/s}. $$

*Có thể thế không?* Một ion nhỏ trong nước có khoảng 10 đến 20 lần $10^{-10}$ (@rem:cro-diffusion). Một phân tử lớn và phẳng trong một chất lỏng khác thì chậm hơn. Độ lớn này hợp lí.

*Chắc đến đâu?* Trước đỉnh, dụng cụ đã chỉ 0,9 µA rồi. Nếu bỏ phần này đi, bạn được $\qty{4.0e-10}{m^2/s}$. Dòng điện đi vào $D$ bằng bình phương, nên 5 phần trăm ở dòng điện là 10 phần trăm ở $D$.
:::

## Phép thử thứ hai: chỗ đứng {#sec:duk-test-places}

Điểm giữa ở yên tại −1,277 V, xê dịch không quá 8 mV, với cả sáu tốc độ. Bài báo cho −1,275 V. Đó là một cặp tốt.

Nhưng khoảng cách *không phải* là 57 mV. Nó là 71 mV ở lần quét chậm nhất và 96 mV ở lần quét nhanh nhất. Hai đỉnh đi xa nhau ra.

::: figure fig:duk-cobalt-distances {fig=p7-10-cobalt-distances width=1}
Khoảng cách hai đỉnh ở sáu tốc độ. Chấm: đo được. Nét đứt: một cặp nhanh có cùng chỗ quay đầu cho 57,6 mV ở mọi tốc độ. Số liệu: Sheng và các cộng sự, 2024, CC BY 4.0 [@sheng2024data].
:::

Một phép thử hỏng không phải là một phép đo tồi. Nó nói cho bạn biết một điều. Trong định luật có mấy chữ "cặp nhanh, chất lỏng đứng yên, nhiều muối thêm vào", và ở đây có một chữ không đúng hẳn. Mục sau hỏi đó là chữ nào.

::: figure fig:duk-measured-against-computed {fig=p7-10-measured-against-computed width=1}
Đường cong đo được ở 0,20 V/s (chấm, tám điểm lấy một) và hai đường tính ra. Nét đứt: một cặp nhanh. Nét liền: một cặp có electron bước qua không nhanh lắm, với hằng số tốc độ chúng tôi chọn cho khớp các khoảng cách. $D$ là số của ví dụ. Số liệu: Sheng và các cộng sự, 2024, CC BY 4.0 [@sheng2024data].
:::

## Phép thử thứ ba: sản phẩm có trở về không? {#sec:duk-test-back}

Đo từ số 0, đỉnh thứ hai bằng 0,69 đến 0,70 lần đỉnh thứ nhất ở mọi tốc độ. Một con vịt tính ra với chỗ quay đầu này có 0,74. Theo mục trước, ta không phải lo là đã mất sản phẩm.

Rồi cũng nhóm người ấy thêm vào một chất thứ hai, bromobutane. Dạng có $\ce{Co+}$ phản ứng với nó: dạng ấy nhận lấy mạch carbon và trở thành một phân tử mới [@sheng2024]. Theo bạn, đỉnh thứ hai sẽ ra sao?

::: figure fig:duk-product-taken-away {fig=p7-10-product-taken-away width=1}
Không có bromobutane ở 0,20 V/s (nét đứt), và có 20 mmol/L chất ấy ở 0,10 V/s (nét liền). Mỗi đường cong đã chia cho căn bậc hai của tốc độ của nó, nên hai tốc độ khác nhau đứng chung một đồ thị được. Đỉnh thứ nhất còn đó, đỉnh thứ hai gần như biến mất. Số liệu: Sheng và các cộng sự, 2024, CC BY 4.0 [@sheng2024data]; phép chia là của chúng tôi.
:::

Kim loại vẫn làm phần việc của nó, nên đỉnh thứ nhất vẫn có. Nhưng khi điện thế trở về, hầu như không còn sản phẩm nào đợi ở đó. Có ai đó đã lấy chúng đi.

Đó là mẹo hay nhất của con vịt. Đỉnh thứ nhất làm ra một chất, và đỉnh thứ hai, vài giây sau, hỏi xem chất ấy còn sống được bao nhiêu. Quét nhanh hơn thì hỏi sớm hơn. Với 20 mmol/L bromobutane, đỉnh thứ hai bằng 5 phần trăm đỉnh thứ nhất ở 0,03 V/s, và 16 phần trăm ở 0,10 V/s. Vậy đường cong đo được tuổi thọ của một phân tử mà không ai cho vào chai được. @exr:duk-product-disappears làm việc này.

::: check chk:six-speeds-of-one-couple
1. Vì sao đỉnh thứ nhất của các đường cong cobalt chĩa xuống?
2. Dòng điện của một đỉnh bị đọc cao hơn 4 phần trăm. Con số $D$ bạn tính từ đó cao hơn bao nhiêu?
3. Trong bảng, tốc độ tăng từ 0,20 lên 0,80 V/s. Đỉnh thứ nhất phải tăng mấy lần, và nó tăng mấy lần?
4. Trong chất lỏng có bromobutane, bạn quét nhanh hơn nhiều, 50 V/s. Bạn dự đoán gì về đỉnh thứ hai, và vì sao?
:::
