---
title: Một chỗ ngồi nóng đến mức nào?
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/04-how-hot-is-a-seat.md
source_hash: 6d5b4280
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn hà hơi lên một ô cửa kính lạnh, hơi nước ngồi xuống đó, và kính ấm lên một chút. Một phân tử ngồi xuống trên than cũng làm như vậy. *Một chỗ ngồi toả ra bao nhiêu nhiệt, và có tìm được con số ấy mà không cần cắm nhiệt kế vào than không?*

## Một lượng, ba áp suất {#sec:sts-same-amount}

Ở 298 K, than giữ 4 mmol/g butane khi áp suất là 0,0505 bar. Ở 323 K, phải đến 0,119 bar nó mới giữ được chừng ấy, và ở 348 K phải đến 0,317 bar (@fig:sts-one-uptake). Cả ba lần, than đầy như nhau. Chỗ khác nhau là phải đẩy mạnh đến đâu.

::: figure fig:sts-one-uptake {fig=p8-05-one-uptake-three-pressures width=1}
Một đường nằm ngang ở 4 mmol/g cắt qua ba đường cong của butane. Ba chân trên trục là ba áp suất mà tại đó than đầy như nhau.
:::

Điều này trông giống một thứ bạn đã biết. Một chất lỏng nóng lên thì cần áp suất hơi cao hơn, và từ hai áp suất như thế người ta tính được nhiệt hoá hơi. Ở đây, lớp phân tử đóng vai chất lỏng.

::: derivation der:sts-isosteric (Nhiệt từ độ dịch của áp suất) {lean="none: phương trình Clausius-Clapeyron cho một lớp có lượng cố định"}
*Bước đi.* Một mol đi từ chất khí vào lớp phân tử, và lượng $n$ trên chất rắn lớn đến mức hầu như không đổi. Lớp phân tử toả ra nhiệt $q_\mathrm{st}$. Khí và lớp ấy ở cân bằng với nhau, nên phương trình Clausius-Clapeyron đúng dọc theo đường có $n$ không đổi (@der:ice-clausius-clapeyron):
$$ \left(\frac{\mathrm{d}p}{\mathrm{d}T}\right)_{n} = \frac{q_\mathrm{st}}{T\,\Delta V}. $$

*Thể tích.* Lớp phân tử thì mỏng, còn chất khí thì rộng. Vậy $\Delta V$ gần bằng thể tích của khí, $RT/p$. Khi ấy
$$ \left(\frac{\mathrm{d}\ln p}{\mathrm{d}(1/T)}\right)_{n} = -\frac{q_\mathrm{st}}{R}. $$ {#eq:sts-isosteric}

Hãy vẽ $\ln p$ theo $1/T$ cho một lượng giữ được cố định. Độ dốc của đường thẳng là $-q_\mathrm{st}/R$.
:::

Con số $q_\mathrm{st}$ là **nhiệt hấp phụ đẳng lượng**, tức là nhiệt ở "mức đầy như nhau". Chúng tôi in nó thành số dương: đó là nhiệt *toả ra* khi một mol ngồi xuống. Nó không chứa giả thiết nào về các chỗ ngồi. Chúng không cần giống nhau, và Langmuir không cần đúng. Chỉ cần lớp phân tử ở cân bằng và chất khí gần như lí tưởng.

::: example ex:sts-heat (Nhiệt của butane trên than)
*Câu hỏi.* Ở 4 mmol/g, $q_\mathrm{st}$ bằng bao nhiêu?

*Kế hoạch.* Trước hết lấy hai trong ba điểm và tính tay. Rồi kẻ đường thẳng qua cả ba.

*Lời giải.* Từ 298 đến 348 K:
$$ q_\mathrm{st} = R\,\frac{\ln(p_2/p_1)}{1/T_1 - 1/T_2} = \qty{8.314}{}\times\frac{\ln(\qty{0.317}{}/\qty{0.0505}{})}{1/298 - 1/348}\ \mathrm{J/mol} = \qty{31.7}{}\ \mathrm{kJ/mol}. $$
Đường thẳng qua cả ba điểm cho 31,6 kJ/mol. Làm tương tự cho những lượng khác:

| Lượng giữ được, mmol/g | 3 | 4 | 5 | 6 | 7 | 8 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nhiệt, kJ/mol | 31,3 | 31,6 | 31,7 | 31,0 | 30,1 | 28,9 |

*Kiểm tra.* Nhiệt này phải lớn hơn nhiệt mà butane toả ra khi hoá lỏng. Nhiệt ấy là 22,4 kJ/mol ở nhiệt độ sôi [@rossini1952]. Đúng là lớn hơn.

*Ý nghĩa.* Một mol butane ưa thành của than hơn là ưa butane khác, hơn khoảng 9 kJ. Đó là phần giá mà bề mặt trả lại.
:::

::: figure fig:sts-slope {fig=p8-05-heat-from-a-slope width=1}
Năm lượng giữ được, năm đường thẳng. Các điểm của một đường là ba nhiệt độ. Độ dốc gần bằng nhau nghĩa là nhiệt gần bằng nhau.
:::

Ở 2 mmol/g, cũng phép tính ấy cho 25,6 kJ/mol, và chúng tôi không đưa nó vào bảng. Vì sao? Nó thấp hơn những giá trị khác, và rất dễ nghĩ ra một câu chuyện cho nó. Nhưng các áp suất dùng cho nó ở gần 0,02 bar. Ở đó, những người làm ra chương trình mã nguồn mở nói đến một sai số đo [@pygaps2026]. Khi chính $p$ đã nhỏ như vậy thì một sai số vài phần nghìn bar làm $\ln p$ thay đổi rất nhiều. *Một điểm bị bỏ ra phải được nêu tên, kèm theo lí do.* Ở đây bạn có cả hai.

## Nhiệt giảm nghĩa là gì {#sec:sts-fall}

Từ 5 mmol/g trở đi, nhiệt giảm dần, và ở 8,5 mmol/g nó là 27,9 kJ/mol (@fig:sts-heat-falls). Định luật Langmuir sẽ nói gì? Mọi chỗ ngồi của nó giống nhau, nên vị khách nào cũng đem theo nhiệt như nhau. Đường cong sẽ nằm ngang.

::: figure fig:sts-heat-falls {fig=p8-05-heat-falls-with-filling width=1}
Nhiệt của butane trên than theo lượng giữ được. Phía dưới là đường của sự ngưng tụ bình thường. Khoảng cách giữa hai đường là phần do thành của than thêm vào. Thang đo bắt đầu từ 20.
:::

Vậy đây là nhân chứng thứ tư chống lại những chỗ ngồi giống nhau, và nhân chứng này không dùng phép khớp nào. Những chỗ tốt nhất có khách trước. Khách đến sau gặp những chỗ kém hơn, và khoảng cách đến chất lỏng nhỏ dần. Cuối cùng, khi thành than ở xa, nhiệt phải bằng nhiệt của chất lỏng. Khi ấy một phân tử ngồi lên đồng loại của nó. Đó là bước đầu tiên sang Chương 6.

## Vì sao lúc nào cũng toả nhiệt? {#sec:sts-always-warm}

*Dấu* của nhiệt thì không cần đo. Trong chất khí, một phân tử có cả khoảng không gian. Trên một chỗ ngồi, nó có một chỗ. Nó đã mất tự do, nên entropy của chất khí giảm, $\Delta S < 0$. Vậy mà nó tự ngồi xuống, nên $\Delta G = \Delta H - T\,\Delta S$ nhỏ hơn 0. Vậy $\Delta H$ cũng phải nhỏ hơn 0, và độ lớn của nó phải vượt độ lớn của $T\,\Delta S$ (@fig:sts-always-warm).

::: figure fig:sts-always-warm {fig=p8-05-why-always-warm width=1}
Khi một chất khí ngồi xuống, trật tự tăng lên. Vậy mà việc ấy tự xảy ra, nên nhiệt phải đi ra.
:::

Vì thế than nóng giữ được ít hơn. Nhiệt đứng ở phía sản phẩm, và một hệ bị làm nóng thì đi theo chiều ngược lại. Cũng vì thế một tầng than lớn có thể nóng lên nhiều khi có nhiều khí vào cùng một lúc. Những người vận hành các tầng than như vậy theo dõi nhiệt độ chính vì lí do này (@exr:sts-canister).

Lập luận này có một giới hạn. Nó đúng cho một *chất khí* và một chất rắn không thay đổi. Từ một *dung dịch*, một phân tử có thể đến một bề mặt và làm cho nước ở đó được tự do. Khi ấy trật tự tính chung có thể giảm, và nhiệt thậm chí có thể bị thu vào. Với một dung dịch, bạn phải đo.

::: check chk:sts-heat
1. Áp suất cho cùng một lượng giữ được là 0,10 bar ở 300 K và 0,20 bar ở 320 K. Nhiệt bằng bao nhiêu?
2. Với một chất rắn thứ hai, áp suất cho cùng một lượng giữ được tăng 10 lần cũng qua bước nhiệt độ ấy. Nhiệt của nó lớn hơn hay nhỏ hơn?
3. Nhiệt của một chất khí trên một chất rắn không thay đổi từ khi bề mặt trống đến khi đầy. Điều đó ủng hộ giả thiết nào của Langmuir? Nó có chứng minh những giả thiết khác không?
:::
