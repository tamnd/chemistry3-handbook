---
title: Một photon nâng lên
source: content/B2-metabolism-and-bioenergetics/12-photosynthesis/02-a-photon-lifts.md
source_hash: 9db16bdc
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều người nói "cây làm đường từ ánh sáng". Hãy thử viết câu ấy thành phương trình, và bạn sẽ bí. Ánh sáng không có nguyên tử. Nó không thể thành một phần của đường. Vậy ánh sáng làm gì?

## Hai cái xưởng {#sec:psn-two-workshops}

Chiếc lá có hai cái xưởng. Mỗi xưởng có việc riêng và sổ sách riêng (@fig:psn-two-workshops).

*Xưởng ánh sáng* lấy ánh sáng và nước. Nó nhả ra O₂. Nó làm ra hai thứ bạn đã biết từ các chương khác: NADPH, chất mang electron, và ATP.

*Xưởng carbon* lấy CO₂, và nó lấy NADPH cùng ATP. Nó làm ra đường. Không photon nào đi vào đó.

::: figure fig:psn-two-workshops {fig=b2-12-two-workshops width=1}
Hai cái xưởng với hai chất mang ở giữa. Các chất mang trở về rỗng và lại được làm đầy. Không có ánh sáng đi vào xưởng bên phải, và không có CO₂ đi vào xưởng bên trái.
:::

Nếu bạn chỉ mang theo một điều từ chương này, hãy mang bức hình này. *Ánh sáng làm ra ATP và NADPH. ATP và NADPH làm ra đường.* Hai cái xưởng nằm sát nhau trong cùng một vật thể nhỏ, lục lạp. Một tế bào lá có khoảng một trăm lục lạp, mỗi cái dài hai hoặc ba phần nghìn milimét [@johnson2016photosynthesis]. Bên trong là những bọng dẹt có tường mỏng, và xưởng ánh sáng nằm trong bức tường ấy. Quanh các bọng là một dung dịch đặc, gọi là *stroma*. Đường được làm ra ở đó.

Trong mục này và hai mục tiếp theo, chúng ta ở trong bức tường. Câu hỏi lúc nào cũng vậy: một gói ánh sáng trả được cho cái gì?

## Giá của một photon {#sec:psn-price}

Một photon có $E = hc/\lambda$ (@eq:lin-photon). Với một mol photon, ta nhân với số Avogadro:

$$ E = \frac{\const{N_A}hc}{\lambda} = \frac{119\,630}{\lambda\ \text{tính bằng nm}}\ \unit{kJ/mol} . $$ {#eq:psn-photon}

::: example ex:psn-photon (Hai màu đỏ)
*Câu hỏi.* Hai trung tâm trong chiếc lá mang tên của chỗ mà chúng hấp thụ ánh sáng tốt nhất, 680 nm và 700 nm. Như thế là bao nhiêu năng lượng?

*Phép tính.* $119\,630/680 = \qty{176}{kJ/mol}$, và $119\,630/700 = \qty{171}{kJ/mol}$.

*Tính bằng vôn.* Ta muốn so con số này với cái thang của Chương 4. Một mol electron rơi 1 V cho 96,5 kJ. Vậy một photon 680 nm nâng được một electron nhiều nhất là $176/96{,}5 = \qty{1.82}{V}$, và một photon 700 nm nâng được 1,77 V.

*Hãy nhìn kết quả.* Con số này lớn hơn cả quãng đường từ O₂ đến NADH, vốn là 1,14 V. Chỉ một photon đỏ đã là một thứ mạnh. Nó cũng gấp vài lần giá của một ATP.
:::

::: figure fig:psn-photon-price {fig=b2-12-photon-and-its-price interactive=photon-and-its-price width=1}
**Đi từng bước từ tím đến quá màu đỏ.** Mỗi bước làm sóng dài thêm 50 nm. Một mol photon mang đến bao nhiêu, và một photon nâng được một electron cao đến đâu?
:::

Đường cong này có một điều bất ngờ. Một photon xanh lam 450 nm mang 266 kJ, bằng một lần rưỡi photon đỏ. Vậy mà nó không cho chiếc lá nhiều hơn photon đỏ. Electron được nâng lên rơi từ trạng thái cao xuống trạng thái được nâng thấp nhất trong một phần triệu của một phần triệu giây, và phần năng lượng này là nhiệt [@johnson2016photosynthesis]. Sau đó, không ai nói được nó từng là màu gì. *Một photon, một lần nâng.* Vì thế người nghiên cứu lá đếm photon chứ không đếm jun.

## Nhiều kẻ bắt, một kẻ làm {#sec:psn-antenna}

Cỗ máy đứng sau trung tâm có thể làm việc nhanh. Nếu chỉ có một mình, trung tâm bắt được số photon ít hơn khoảng một trăm lần so với số mà cỗ máy này dùng được [@johnson2016photosynthesis]. Nó sẽ ngồi không gần như suốt thời gian. Chiếc lá làm khác.

::: definition def:psn-photosystem (Quang hệ) {lean="none: một định nghĩa"}
**Quang hệ** là một bộ protein nằm trong tường của bọng và giữ nhiều sắc tố. Phần lớn sắc tố là *ăng-ten*: chúng bắt ánh sáng và chuyển năng lượng đi tiếp. Vài phân tử chlorophyll là *trung tâm*: ở đó một electron rời đi. Thực vật có hai loại, quang hệ II với trung tâm P680 và quang hệ I với trung tâm P700.
:::

Các số II và I cho biết hệ nào được tìm ra trước, không phải hệ nào làm việc trước. Quang hệ II đứng đầu. Thật đáng tiếc, nhưng tên thì đã định rồi.

Ăng-ten chuyển đi cái gì? Hãy nhìn @fig:psn-antenna. Đó *không phải* là electron. Một chlorophyll được nâng lên thì rơi về, và thay vào đó chất bên cạnh được nâng lên. Hai quả chuông đứng gần nhau làm được như thế với âm thanh. Cách này chỉ chạy được qua vài nanômét, nên các sắc tố phải đứng sát nhau, cách nhau chưa đến bảy nanômét [@johnson2016photosynthesis].

::: figure fig:psn-antenna {fig=b2-12-antenna-to-centre width=1}
Một photon trong ăng-ten. Lần nâng đi từ vòng này sang vòng khác cho đến khi tới trung tâm. Chỉ ở đó mới có electron rời chỗ. Hình vẽ.
:::

## Tách ra trước khi mất {#sec:psn-parted}

Electron được nâng lên thì không ở lại trên đó. Một chlorophyll nằm một mình trong dung môi rơi về sau vài phần tỉ giây. Nó nhả năng lượng ra dưới dạng nhiệt hoặc ánh sáng đỏ. Bạn nhìn thấy được ánh đỏ này, gọi là sự huỳnh quang (@def:lau-fluorescence), và nó chẳng được việc gì. Vậy chiếc lá phải nhanh hơn.

Ở trung tâm, electron được nâng lên gặp một chất đứng cạnh sẵn sàng nhận nó. Chất ấy là một chlorophyll không có magnesium. Nó nhận electron sau khoảng 3 ps. Bây giờ có một dấu cộng ở một phía và một dấu trừ ở phía kia. Nhưng cộng và trừ hút nhau, và electron có thể quay về. Vì thế có trạm thứ ba, ở xa hơn một chút. Electron đến đó sau khoảng 250 ps [@shevela2023], rồi nó đi đến trạm thứ tư. Cứ mỗi bước nó lại xa dấu cộng hơn, và đường về lại khó xảy ra hơn (@fig:psn-parted).

::: figure fig:psn-parted {fig=b2-12-parted-before-lost width=1}
Ai đến trước? Mỗi vạch là một luỹ thừa của mười về thời gian. Hai bước tách các điện tích đã xong trước khi ánh đỏ bắt đầu. Các khoảng thời gian là số đo, đã làm tròn.
:::

Đây là mẹo của cả chương. Nhiệt và ánh đỏ không bị cấm. Chúng đến quá muộn. Bạn biết điều này từ các chương khác: khi có vài đường mở ra, đường nhanh nhất thắng, và đường nào cho nhiều năng lượng hơn thì không quan trọng.

Mẹo này không miễn phí. Mỗi bước ra xa là một bước đi xuống, và bước nào cũng mất một phần năng lượng. Chiếc lá bỏ ra một ít năng lượng để mua thời gian.

Còn gì ở lại trung tâm? Một chlorophyll đã mất một electron. Nó khát một electron mới. Khát đến mức nào thì bạn sẽ thấy ở mục tiếp theo.

::: check chk:psn-photon (Hai ngọn đèn và một chiếc lá)
Một chiếc lá nhận 100 photon trong một giây từ một ngọn đèn đỏ 660 nm. Rồi nó nhận 100 photon trong một giây từ một ngọn đèn xanh lam 450 nm. Tất cả đều được hấp thụ. @fig:psn-check-photon có ba lời đoán về năng lượng đi vào và số electron được nâng lên. Lời đoán nào đúng?

::: figure fig:psn-check-photon {fig=b2-12-check-photon width=1}
Ba lời đoán. Trong mỗi lời đoán, cặp cột bên trái là năng lượng đi vào, và cặp bên phải là số electron được nâng lên.
:::
:::
