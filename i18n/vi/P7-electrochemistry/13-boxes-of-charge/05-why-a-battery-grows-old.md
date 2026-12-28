---
title: Vì sao một viên pin già đi
source: content/P7-electrochemistry/13-boxes-of-charge/05-why-a-battery-grows-old.md
source_hash: f6cc4ead
translator: agent:vi-2026-12
reviewed_by: ""
---

Phản ứng của pin lithium-ion quay lại được, và không bộ phận nào của nó bị dùng hết. Thế mà chiếc điện thoại của năm năm trước chỉ còn chạy được nửa ngày. Tập E1 đã gọi tên kẻ trộm: một lớp màng trên carbon giữ lithium lại (@sec:led-skin). Bây giờ bạn đếm được nó lấy bao nhiêu, và nói được lúc nào nó lấy nhiều nhất.

## Bao nhiêu trở về? {#sec:pwr-comes-back}

::: definition def:pwr-return-of-charge (Tỉ lệ trở về của điện tích) {lean="none: một định nghĩa, không có gì để chứng minh"}
Tỉ lệ trở về của điện tích trong một chu kì là điện tích đi ra khỏi pin, chia cho điện tích vừa đi vào ngay trước đó. Các sách khác gọi nó là [hiệu suất coulomb]{.idx}:
$$ r = \frac{Q_\text{ra}}{Q_\text{vào}}. $$ {#eq:pwr-return}
:::

Đây là một phép đếm electron, và nó không liên quan gì đến vôn. Một pin có thể trả lại 99,9 phần trăm điện tích mà vẫn chỉ trả lại 90 phần trăm năng lượng, vì lúc đi vào bạn trả nhiều vôn hơn số bạn nhận lúc đi ra.

Than chì của mục trước trả lại 94,6 phần trăm trong chu kì đầu, và 99,3 đến 99,4 phần trăm trong bốn chu kì sau (tính từ [@flores2026]). Phần lớn lớp màng được xây trong chu kì đầu. Phần mất về sau trông nhỏ. Nhưng không ai dùng một viên pin chỉ một lần.

::: example ex:pwr-thousand (Một nghìn phần mất nhỏ)
Trong mỗi chu kì, một pin trả lại cùng một phần $r$ của số lithium nó có, và không nhận thêm lithium mới. Sau $n$ chu kì còn lại bao nhiêu?

*Hết chu kì này đến chu kì khác.* Sau chu kì đầu còn $r$, sau chu kì thứ hai còn $r\times r$, và cứ thế, $r^n$.

| $r$ | sau 100 chu kì | sau 1000 chu kì |
| --- | --- | --- |
| 0,99 | 0,37 | 0,00004 |
| 0,999 | 0,90 | 0,37 |
| 0,9999 | 0,99 | 0,90 |

*Tính ngược.* Một nhà sản xuất hứa còn 80 phần trăm sau 1000 chu kì. Vậy $r = 0{,}8^{1/1000} = 0{,}99978$. Trong mỗi chu kì, cứ 100 000 electron chỉ được đi lạc 22.
:::

::: figure fig:pwr-power-of-a-thousand {fig=p7-13-power-of-a-thousand width=1}
Phần còn lại khi lần nào cũng trở về cùng một tỉ lệ. Ba đường cho 0,99; 0,999 và 0,9999. Đường nét đứt là lời hứa 80 phần trăm. Hình tính ra.
:::

Với 99,3 phần trăm, vì sao than chì trong phòng thí nghiệm không chết sau một trăm chu kì? Chất đi cặp với nó là một lá kim loại lithium, có nhiều lithium hơn hẳn mức than chì cần. Lá ấy bù mọi phần mất. Điện thoại không có lá nào như thế. Và một chu kì trong phòng thí nghiệm ấy kéo dài bốn ngày, nên trong mỗi chu kì lớp màng có rất nhiều thời gian. Hãy nhớ điều này khi có ai nêu một tỉ lệ trở về: hãy hỏi một chu kì kéo dài bao lâu.

## Định luật của lớp màng {#sec:pwr-law-of-the-skin}

Lớp màng cho ion đi qua và giữ electron lại (@fig:pwr-skin-on-graphite). Nó hình thành từ chất lỏng ở sát than chì đã sạc, nơi điện thế thấp đến mức chất lỏng nhận electron. Khi đã có mặt, nó che chất lỏng khỏi than chì. Vậy nó tự chặn sự lớn lên của mình, gần như vậy [@wikipediasei2026].

::: figure fig:pwr-skin-on-graphite {fig=p7-13-skin-on-graphite width=1}
Lớp màng giữa than chì và chất lỏng. Sát carbon, nó chứa những muối như $\ce{LiF}$ và $\ce{Li2CO3}$, còn ở phía ngoài là những phân tử lớn hơn từ chất lỏng. Ion lithium đi qua được. Lithium nằm trong lớp màng thì thôi không đi đâu nữa. Không đúng tỉ lệ.
:::

*Gần như* có thể viết thành số. Vẫn phải có thứ gì đó đi xuyên qua lớp màng, một electron hay một phân tử của chất lỏng, nếu không thì nó chẳng lớn thêm được. Lớp màng càng dày, quãng đường càng dài. Bạn đã biết kiểu này từ chất lỏng đứng yên ở @sec:way-one-shape: một quãng đường lớn lên nhờ chính việc của nó thì dài ra theo căn bậc hai của thời gian. Vậy nếu mọi chu kì dài như nhau, điện tích đã mất phải đi theo $\sqrt n$.

Hãy thử. Một phòng thí nghiệm đã sạc rồi xả những viên pin to bằng ngón tay, hết lần này đến lần khác [@zhu2022]. Một viên ở 35 °C mất 198 mAh trong một trăm chu kì đầu. Theo định luật căn bậc hai, một trăm chu kì thứ hai phải tốn $198\,(\sqrt2 - 1) = 82\text{ mAh}$, một trăm thứ ba 63 và một trăm thứ tư 53. Viên pin mất 81, 61 và 53.

::: figure fig:pwr-ageing-curves {fig=p7-13-ageing-curves width=1}
Điện tích đã mất của ba viên pin theo căn bậc hai của số chu kì. Một đường thẳng đi từ góc có nghĩa là định luật căn bậc hai. Các viên ở 35 và 45 °C đi sát đường ấy, còn viên ở 25 °C bẻ cong ra xa. Một lượt của viên 35 °C bị ngắt giữa chừng, và chúng tôi đã bỏ nó ra. Tính từ số liệu của Zhu và những người khác, CC BY 4.0 [@zhu2022].
:::

Ba lời dự báo từ một con số, và cả ba đúng trong vòng 2 mAh. Hãy vui, và hãy cẩn thận. Cho đến 600 chu kì, cả bốn viên ở 35 °C đều mất nhanh hơn căn bậc hai một chút: số mũ là 0,57 đến 0,61 chứ không phải 0,50. Còn các viên ở 25 °C thì không đi theo chút nào: một viên mất 159, 92, 101 rồi 158 mAh. Phần mất của chúng *nhanh lên*. Ở đó có kẻ trộm thứ hai, kim loại lithium của @sec:pwr-no-metal, và nó không tự chặn mình (@sec:led-too-cold). Định luật căn bậc hai nói về một lớp màng. Nó không phải là lời hứa cho một viên pin.

## Ít kẻ lữ hành hơn, hay quãng đường dài hơn? {#sec:pwr-two-ways-to-age}

Một viên pin cũ cho ít hơn vì một trong hai lí do, và hai lí do ấy trông khác nhau.

- *Ít kẻ lữ hành hoặc ít phòng hơn.* Một số lithium bị kẹt lại, hoặc một số hạt đã mất tiếp xúc. Khi ấy pin cạn sớm hơn, kể cả khi bạn lấy ra chậm.
- *Quãng đường dài hơn.* Các điện trở đã lớn lên. Khi ấy pin vẫn có đủ điện tích, và nó chỉ hụt hơi khi bạn lấy ra nhanh.

Một phổ tổng trở giúp phân biệt hai lí do. Một nhóm đã sạc và xả những viên pin nhỏ ở 35 °C, và đo phổ hết lần này đến lần khác [@zhang2020]. @fig:pwr-spectrum-grows có một viên pin, bốn lần.

::: figure fig:pwr-spectrum-grows {fig=p7-13-spectrum-grows width=1}
Phổ của một viên pin nhỏ trong đời nó: số 1, 110, 219 và 327 trong danh sách. Đầu trái đứng yên, còn cung lớn lên. Các con số ở đỉnh là tần số. Số liệu: Zhang và những người khác, 2020, CC BY 4.0 [@zhang2020]; bốn chu kì là do chúng tôi chọn.
:::

::: example ex:pwr-old-and-young (Đọc một phổ cũ)
Đầu trái của đường cong đi từ 0,29 đến 0,31 ôm. Cung lớn từ 0,42 lên 0,98 ôm. Viên pin cho 90 mA. Điện tích của nó giảm từ 40,1 xuống 14,4 mAh. Cái cung có phải là lí do không?

*Phần nào?* Chất lỏng, bức tường và các lá kim loại nằm ở đầu trái, và chúng hầu như không đổi. Các ranh giới nằm trong cung, và cung đã lớn hơn gấp đôi.

*Bao nhiêu vôn?* Hai phần cộng lại đã lớn thêm 0,58 ôm. Ở 90 mA, đó là $0{,}090\times0{,}58 = \qty{0.052}{V}$.

*Chừng ấy có đủ không?* Điện áp của viên pin này dốc. Mất thêm 52 mV thì nó chạm giới hạn dưới sớm hơn một ít. Nhưng viên pin đã mất gần hai phần ba điện tích. Vậy phần lớn chỗ mất không nằm ở mấy phần mười ôm này. *Ít kẻ lữ hành hoặc ít phòng hơn* là lời đoán hợp lí hơn, và phổ không chứng minh được điều đó. Một phần của chỗ mất có thể chỉ là do chậm: trong chính chu kì ấy, 22,4 mAh đã đi vào ở 45 mA, và 14,4 mAh đi ra ở 90 mA.
:::

Vậy phổ trả lời tốt một câu hỏi và để ngỏ câu kia. Đây lại là bài học của @sec:imp-fit-is-no-photo.

| Điều bạn thấy | Ít kẻ lữ hành hơn | Quãng đường dài hơn |
| --- | --- | --- |
| điện tích khi dòng điện rất nhỏ | ít hơn | như trước |
| điện tích khi dòng điện lớn | ít hơn | ít hơn nhiều |
| điện áp trong giây đầu khi có tải | gần như trước | thấp hơn |
| cung của phổ | gần như trước | rộng hơn |
| tốt hơn vào ngày ấm? | không giúp gì | có giúp |

Table: Hai cách già đi. Pin thật có cả hai.

## Ô cửa sổ {#sec:pwr-window}

Một pin lithium-ion sống giữa hai điện áp, thường là khoảng 3 và 4,2 V. Ở ngoài khoảng ấy, mạch điện tử của nó ngắt nó ra [@wikipedialithiumion2026]. Vượt ra ngoài thì chuyện gì xảy ra? Bây giờ bạn nói được vì sao mỗi ranh giới nằm ở chỗ của nó (@fig:pwr-safe-window).

*Phía trên.* Than chì đã đầy, và lithium mới đậu lên nó thành kim loại. Oxide đã mất nhiều lithium hơn mức nó chịu được. Các bộ phận của pin bắt đầu phản ứng với nhau, và việc này toả nhiệt. Pin ấm hơn thì phản ứng nhanh hơn, nên nó có thể tuột khỏi tầm kiểm soát: bên trong có thể nóng trên 500 °C, và chất lỏng cháy [@wikipedialithiumion2026].

*Phía dưới.* Than chì đã trống, và điện thế của nó leo lên. Một oxide của cobalt nhận nhiều lithium hơn số phòng nó có thì biến thành hai chất rắn khác, và chúng không quay lại nữa [@wikipedialithiumion2026].

::: figure fig:pwr-safe-window {fig=p7-13-safe-window width=1}
Ô cửa sổ của một pin lithium-ion có oxide. Ở giữa, các ion đi đi về về. Phía trên và phía dưới, những phản ứng khác bắt đầu, và phần lớn không có đường quay lại. Các ranh giới là của một loại pin thường gặp, và mỗi nhà sản xuất tự đặt ranh giới của mình.
:::

::: pitfall pit:pwr-window (Ô cửa sổ không phải để bạn thử)
Mạch điện tử trong vỏ giữ cho pin ở trong ô cửa sổ của nó, và chỉ mạch ấy làm việc này. Viên pin lithium bị phồng, nóng hoặc hỏng thì không ai sạc, ép, chọc thủng hay mở ra nữa [@usfabattery2026]. Viên pin phồng mà nguội thì để xa mọi thứ cháy được, và người lớn hỏi nhà sản xuất, cửa hàng hoặc nơi thu gom xem phải mang nó đến thế nào [@epabatteryfaq2026]. Nếu nó nóng, có mùi, kêu xì xì hoặc bốc khói thì không ai cầm nó lên: mọi người đi ra ngoài, và bạn gọi số cấp cứu. Ở Việt Nam, khi ấy hãy gọi 114, kể cả khi chưa thấy lửa, và nếu không gọi được thì gọi 113. Pin cũ thì dán băng dính lên hai đầu rồi mang đến nơi thu gom pin [@epabattery2026]. Nuốt phải một viên pin cúc áo là chuyện khẩn cấp ngay lập tức, kể cả khi không có dấu hiệu nào [@poisoncontrolbattery2026]: ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.
:::

::: check chk:why-a-battery-grows-old
1. Một pin trả lại 99,95 phần trăm trong mỗi chu kì. Sau 400 chu kì còn lại bao nhiêu?
2. Một pin theo định luật căn bậc hai đã mất 5 phần trăm sau 100 chu kì. Khi nào nó mất 20 phần trăm?
3. Chiếc điện thoại cũ của bạn tắt phụt ở 30 phần trăm khi bạn mở một bộ phim, mà còn sống thêm một giờ khi bạn chỉ đọc. Đó là cách già đi nào?
4. Hai viên pin có cùng số chu kì. Một viên làm hết trong nửa năm, viên kia trong năm năm. Bạn nghĩ viên nào có lớp màng dày hơn?
:::
