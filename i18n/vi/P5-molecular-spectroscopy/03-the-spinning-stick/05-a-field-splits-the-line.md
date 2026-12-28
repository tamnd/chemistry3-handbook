---
title: Một điện trường tách vạch ra
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/05-a-field-splits-the-line.md
source_hash: dad4a279
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc lược còn kể được nhiều hơn chỗ đứng của các răng. Hãy nhìn một cái răng trong điện trường, và nó cho bạn biết lưỡng cực. Hãy theo chiếc lược lên $J$ cao, và các răng xích lại gần nhau một chút: liên kết đang dãn ra.

## Chỗ này chậm, chỗ kia nhanh {#sec:rgd-field}

Một phân tử đang quay đi vào giữa hai tấm kim loại, một tấm dương và một tấm âm. Điện trường kéo đầu cộng và đầu trừ theo hai hướng ngược nhau. Trong lúc lưỡng cực quay về phía điện trường, nó nhanh lên, và trong lúc nó quay đi, nó chậm lại (@fig:rgd-field-and-dipole). Một phân tử lộn nhào nhanh thì đi qua cả hai nửa rất nhiều lần, và gần như toàn bộ lực kéo triệt tiêu nhau. Còn sót lại một chút, và chút ấy không tỉ lệ với điện trường. Nó tỉ lệ với *bình phương* của điện trường.

::: figure fig:rgd-field-and-dipole {fig=p5-03-field-and-dipole width=1}
Một lưỡng cực quay giữa hai tấm kim loại, vẽ ở tám thời điểm cách đều nhau. Nó quay nhanh khi nằm dọc theo điện trường và quay chậm khi nằm ngược lại. Vì vậy nó mất nhiều thời gian hơn ở tư thế quay nhầm đầu về phía tấm kim loại. Hiệu ứng được vẽ to hơn thật rất nhiều.
:::

Thật lạ, vì phần chậm là phần *ngược* với điện trường. Vậy phân tử đang quay trong hình không được lợi năng lượng từ điện trường như một phân tử đứng yên. Nó phải trả thêm, và mức của nó đi lên. Một phân tử quay trong mặt phẳng song song với hai tấm thì được lợi một chút, còn trạng thái $J$ = 0, vốn không quay, thì được lợi nhiều nhất. Vì vậy hai trạng thái của một vạch dời đi khác nhau, và vạch cũng dời đi. Và vì $J$ = 1 có hai kiểu quay so với điện trường, một vạch trở thành hai.

::: derivation der:rgd-field (Vạch đầu tiên dời đi bao xa?)
Trong điện trường $\mathcal E$, phân tử có năng lượng $-\mu\mathcal E\cos\vartheta$, với $\vartheta$ là góc giữa lưỡng cực và điện trường. Giá trị trung bình của $\cos\vartheta$ trong mỗi trạng thái bằng 0, vì không đầu nào được ưu ái. Vậy không có sự dời chỗ nào ở bậc một. Bậc hai của Q1 (@law:nud-second-order) cần sự ghép giữa các trạng thái bên cạnh nhau. Với những trạng thái có cùng $M$, nó là
$$ \langle\cos\vartheta\rangle_{J,J+1}^2 = \frac{(J+1)^2 - M^2}{(2J+1)(2J+3)} . $$
Viết $x = \mu\mathcal E/h$, một tần số. Hai trạng thái ghép với nhau thì đẩy nhau ra xa một đoạn bằng bình phương của sự ghép chia cho khoảng cách của chúng.

*Trạng thái $J$ = 0* chỉ có một trạng thái bên cạnh, nằm trên nó ở khoảng cách $2B$. Bình phương của sự ghép là $x^2/3$. Vậy trạng thái này đi xuống $x^2/6B$.

*Trạng thái $J$ = 1, $M$ = 0* bị $J$ = 0 đẩy lên, cũng $x^2/6B$. Nó bị $J$ = 2, ở khoảng cách $4B$ và với bình phương $\tfrac4{15}x^2$, đẩy xuống $x^2/15B$. Tính gộp lại, nó đi lên $x^2/10B$.

*Các trạng thái $J$ = 1, $M = \pm1$* không có bạn ghép ở dưới. Bạn ghép ở trên có bình phương $\tfrac15x^2$. Vậy chúng đi xuống $x^2/20B$.

Vạch từ $J$ = 0 lên 1 trở thành hai vạch:
$$ \Delta\nu_{M=0} = \frac{4}{15}\,\frac{x^2}{B}, \qquad \Delta\nu_{M=\pm1} = \frac{7}{60}\,\frac{x^2}{B}, \qquad x = \frac{\mu\mathcal E}{h}. $$ {#eq:rgd-field}
:::

Một vạch trở thành hai, và khoảng cách của chúng lớn lên theo bình phương của điện trường. Bây giờ hãy đo khoảng cách ấy, biết thêm điện trường, là bạn tính ra được lưỡng cực. Cũng cần hằng số $B$, và chính vạch ấy cho biết nó. Có bao nhiêu khí thì không quan trọng.

::: example ex:rgd-field-on-ocs (Vạch đầu tiên của OCS trong điện trường)
Lưỡng cực của carbonyl sulfide là 0,7152 D [@nisttriatomic]. Một điện trường 1000 V/cm làm vạch đầu tiên của nó, ở 12,163 GHz, dời đi bao xa?

Trước hết là ước đoán. Điện trường giữa hai tấm rất lớn. Vạch có nhảy đi cả gigahéc không?

Phép tính. Với 1 D và 1000 V/cm thì $\mu\mathcal E/h$ là 503,4 MHz. Vậy $x = 0{,}7152 \times 503{,}4 = 360{,}0$ MHz. Với $B$ = 6081,5 MHz, chúng ta có $x^2/B$ = 21,3 MHz, và
$$ \Delta\nu_{M=0} = \tfrac4{15}\times \qty{21.3}{} = \qty{5.7}{}\ \mathrm{MHz}, \qquad \Delta\nu_{M=\pm1} = \tfrac7{60}\times \qty{21.3}{} = \qty{2.5}{}\ \mathrm{MHz}. $$

*Điều này nghĩa là:* vạch dời đi nửa phần nghìn. Máy thu vô tuyến thấy điều đó dễ dàng, vì ở áp suất thấp bản thân vạch rộng chưa đến 1 MHz. Điện trường gấp đôi làm vạch dời xa gấp bốn (@fig:rgd-one-becomes-two). Carbon monoxide có lưỡng cực chỉ 0,110 D và $B$ lớn gấp khoảng mười lần. Trong cùng điện trường ấy, vạch đầu tiên của nó dời đi 0,014 MHz.
:::

::: figure fig:rgd-one-becomes-two {fig=p5-03-one-line-becomes-two width=1}
Vạch đầu tiên của OCS trong điện trường. Vẽ theo bình phương của điện trường thì cả hai phần đều là đường thẳng, và độ dốc cho biết lưỡng cực. Tính bằng @eq:rgd-field từ lưỡng cực đo được [@nisttriatomic].
:::

## Cái máy cho một vạch {#sec:rgd-machine}

Làm thế nào nghe được một chiếc lược? Đây là việc diễn ra trong phòng thí nghiệm, và chúng tôi kể ra để bạn biết các con số từ đâu mà có. Đây không phải bản thiết kế một cái máy. Một nguồn phát gửi một sóng vô tuyến có một tần số sắc nét qua một ống dài và kín, bên trong có một chút khí. Một máy thu ở đầu kia lắng nghe. Tần số được dời đi từ từ, và đến một cái răng thì tín hiệu yếu đi một chút (@fig:rgd-machine).

Chỗ lõm thì nhỏ, còn nhiễu thì lớn. Năm 1947, Bright Wilson và Richard Hughes có một ý hay [@wikipediawilson2026]. Người ta bật tắt một điện trường hàng nghìn lần mỗi giây. Vạch nhảy qua nhảy lại theo nhịp ấy, còn những gì không phải là vạch thì đứng yên. Máy thu chỉ lắng nghe thứ đi theo nhịp. Vậy chính điện trường đo được lưỡng cực cũng giúp tìm ra vạch.

::: figure fig:rgd-machine {fig=p5-03-machine-for-one-line width=1}
Trong một cái máy như thế có gì: một nguồn phát, một ống dài có một tấm kim loại ở trong, một máy thu, và một điện trường bật tắt được. Hình vẽ ý tưởng, không theo tỉ lệ.
:::

## Quay nhanh thì liên kết dãn ra {#sec:rgd-stretching}

Q1 đã tìm thấy một chỗ lệch nhỏ trong chiếc lược của carbon monoxide (@sec:vib-stretch). Các răng của nó đứng hơi quá sát nhau, chưa đến một phần nghìn. Ở một phân tử nhẹ, chỗ lệch ấy lớn, nên hãy lấy hydrogen chloride. (Đó là chất khí làm bỏng da, mắt và phổi. Chúng ta dùng các vạch của nó.) Vạch thứ nhất và vạch thứ mười hai của nó đứng ở
$$ \qty{20.878}{}\ \mathrm{cm^{-1}} \quad\text{và}\quad \qty{246.939}{}\ \mathrm{cm^{-1}} \quad \text{[@jplcatalog2026]}. $$
Một cây gậy cứng sẽ có vạch thứ mười hai ở $12 \times 20{,}878 = 250{,}5$ cm⁻¹. Thiếu mất hơn 3 cm⁻¹.

Lí do là một lực kéo mà bạn đã biết từ vòng đu quay. Vật nào đang quay cũng muốn tự mình đi thẳng, và liên kết phải giữ nó lại. Liên kết là một lò xo, và nó dãn ra. Phân tử dài hơn có moment quán tính lớn hơn, và các mức của nó nằm thấp hơn so với một phân tử cứng. Đó là **sự biến dạng li tâm** (@fig:rgd-turns-and-stretches).

::: law law:rgd-stretching (Chiếc lược của một cây gậy dãn được) {evidence=lab:vib-co-and-its-lines lean="none: công thức đã được dẫn ra ở Q1, Chương 4"}
Một phân tử thẳng dãn ra được một chút thì hấp thụ ở
$$ \tilde\nu = 2\tilde B\,(J+1) - 4\tilde D\,(J+1)^3 . $$ {#eq:rgd-stretching}
Hằng số dãn $\tilde D$ nhỏ hơn $\tilde B$ rất nhiều. Nó không phải là độ sâu của một thung lũng.
:::

::: figure fig:rgd-turns-and-stretches {fig=p5-03-turns-and-stretches width=1}
Một lượt quay chậm và một lượt quay nhanh của hydrogen chloride. Khi quay nhanh, lò xo dài hơn. Độ dãn được vẽ to hơn thật rất nhiều: ở $J$ = 11, liên kết thật chỉ dài thêm 0,8 pm, chưa đến một phần trăm.
:::

::: example ex:rgd-stretch-of-hcl (Hydrogen chloride cứng đến đâu?)
Hãy tìm $\tilde B$ và $\tilde D$ từ vạch thứ nhất và vạch thứ mười hai. Rồi dùng điều Q1 đã tìm ra, $\tilde D = 4\tilde B^3/\tilde\nu_\text{dao động}^2$, để báo trước phân tử dao động ở đâu.

Phép tính. Theo @eq:rgd-stretching, hai vạch là $2\tilde B - 4\tilde D = 20{,}878$ và $24\tilde B - 6912\tilde D = 246{,}939$. Lấy mười hai lần phương trình thứ nhất rồi trừ đi phương trình thứ hai:
$$ 6864\,\tilde D = \qty{3.597}{}, \qquad \tilde D = \qty{5.24e-4}{}\ \mathrm{cm^{-1}}, \qquad \tilde B = \qty{10.440}{}\ \mathrm{cm^{-1}}. $$
Khi ấy $\tilde\nu_\text{dao động} = \sqrt{4 \times 10{,}440^3/5{,}24\times 10^{-4}}$ = 2950 cm⁻¹.

*Điều này nghĩa là:* ngay trong lúc quay, phân tử đã cho thấy nó sẽ dao động thế nào. Dải hồng ngoại của hydrogen chloride nằm ở 2886 cm⁻¹, thấp hơn con số chúng ta báo trước hai phần trăm. Phần còn lại là do liên kết không phải một lò xo hoàn hảo. Chương 4 xem xét dải này.
:::

Bạn thấy trực tiếp điều đó ở khoảng cách giữa các vạch. Từ răng này đến răng kế tiếp, khoảng cách giảm từ 20,87 xuống 20,05 cm⁻¹ (@fig:rgd-closes-slowly).

::: figure fig:rgd-closes-slowly {fig=p5-03-comb-closes-slowly width=1}
Khoảng cách từ mỗi vạch của hydrogen chloride đến vạch kế tiếp. Một cây gậy cứng sẽ có đường đứt nét. Các điểm lấy từ danh mục, và những vạch cao trong đó được tính từ những vạch thấp đã đo [@jplcatalog2026].
:::

## Tinh hơn nữa {#sec:rgd-finer}

Với một dụng cụ sắc nét, vạch đầu tiên của hydrogen chloride không phải là một vạch đơn. Đó là một nhóm ba vạch, ở 625 901,6; 625 918,8 và 625 932,0 MHz [@jplcatalog2026]. Hạt nhân chlorine không phải là một quả cầu tròn. Nó nằm trong điện trường không đều của các electron, và có vài hướng với năng lượng hơi khác nhau. Vậy là phân tử đang quay biết cả hình dạng của một hạt nhân.

Ở mỗi bước của chương này, quy tắc vẫn là một. Một mô hình cho ta bức tranh lớn. Thứ mà mô hình bỏ sót không phải là rác. Đó là lời nhắn tiếp theo. Phần lệch của chiếc lược cho độ cứng, sự tách vạch cho lưỡng cực và hình dạng của một hạt nhân, còn các độ dài cho nhiệt độ.
