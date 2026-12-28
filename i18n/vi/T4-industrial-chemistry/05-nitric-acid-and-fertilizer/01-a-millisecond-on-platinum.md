---
title: Một phần nghìn giây trên platinum
source: content/T4-industrial-chemistry/05-nitric-acid-and-fertilizer/01-a-millisecond-on-platinum.md
source_hash: fd80179d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ammonia cháy được. Vì thế người ta dễ nghĩ rằng bước đầu tiên thật đơn giản: châm lửa đốt khí rồi hứng lấy oxide của nitơ. Làm như vậy thì bạn được nhiệt, nước và hầu như không được gì khác. Nitơ sẽ trở về không khí, nơi Chương 4 đã lấy nó ra với bấy nhiêu thép và bấy nhiêu khí. Làm sao đốt một phân tử mà vẫn giữ được nitơ của nó?

## Ba lối đi xuống {#sec:ost-net}

Ammonia và oxygen có hơn một lối để đi. Đây là ba lối, mỗi lối viết cho bốn phân tử ammonia:
$$ \ce{4NH3 + 5O2 -> 4NO + 6H2O} $$ {#eq:ost-to-no}
$$ \ce{4NH3 + 4O2 -> 2N2O + 6H2O} $$ {#eq:ost-to-n2o}
$$ \ce{4NH3 + 3O2 -> 2N2 + 6H2O} $$ {#eq:ost-to-n2}

::: figure fig:ost-three-ways {fig=t4-05-three-ways-of-ammonia width=1}
Ba lối đi xuống từ cùng một chỗ. Các con số là nhiệt cho 4 mol ammonia, tính từ các bảng số, với nước ở thể khí.
:::

Hãy nhìn @fig:ost-three-ways. Cả ba lối đều đi xuống, nên cả ba đều cho nhiệt. Lối đến nitơ, N₂, xuống sâu nhất. Nếu phản ứng có thể đợi cho đến khi tìm được chỗ thấp nhất của mình thì chỉ còn nitơ và nước. Mà nhà máy lại muốn dừng ở chỗ *cao nhất* trong ba chỗ, ở nitrogen monoxide (nitơ monooxit), NO.

Bạn đã gặp loại câu hỏi này rồi. Cân bằng nói phản ứng dừng ở đâu nếu nó có thời gian. Chất xúc tác nói lối nào nhanh. Vậy nhà máy cần hai thứ: một chất xúc tác mở lối thứ nhất rộng hơn hẳn hai lối kia, và một cái đồng hồ dừng phản ứng lại trước khi khí tìm được đường đi xuống tiếp.

::: definition def:ost-ostwald-process (Quá trình Ostwald) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Quá trình Ostwald** làm ra nitric acid từ ammonia và không khí qua ba bước: ammonia cháy thành nitrogen monoxide trên platinum nóng, khí đã nguội nhận thêm oxygen và thành nitrogen dioxide, rồi nước biến chất này thành nitric acid.
:::

Wilhelm Ostwald có bằng sáng chế từ năm 1902. Nhưng quá trình này cần ammonia rẻ, và nó chỉ lớn lên khi những nhà máy của Chương 4 chạy, từ năm 1913 trở đi [@wikipediaostwaldprocess2026].

## Vào nhanh, ra nhanh {#sec:ost-fast}

Chất xúc tác là một tấm lưới. Những sợi platinum pha một phần mười rhodium được dệt như một thứ vải mịn, và mấy tấm lưới như thế chồng lên nhau. Khí đi qua ở khoảng 900 °C [@wikipediaostwaldprocess2026]. Trong cả cuốn sách này, không thiết bị phản ứng nào mỏng đến vậy.

Khí ở trên đó bao lâu? Hãy lấy các số tròn của chính chúng tôi. Nếu chồng lưới dày 1 mm và khí nóng đi 1 m mỗi giây thì nó qua hết sau
$$ \frac{\qty{0.001}{}\ \text{m}}{1\ \text{m/s}} = \qty{0.001}{}\ \text{s} , $$
tức một phần nghìn giây. Một bản thiết kế đã công bố có lưới dày hơn và khí nhanh hơn, 2,3 mm và 10 m mỗi giây, và ra 0,2 phần nghìn giây [@alhasan2024]. Lấy số nào thì một cái chớp mắt của bạn cũng dài gấp hơn một trăm lần.

Vì sao phải vội thế? Trên các sợi lưới, NO hình thành nhanh. Nhưng NO chưa phải là cuối đường. Nếu nó ở lại trên platinum nóng, hoặc gặp phải ammonia chưa cháy, thì nitơ hình thành:
$$ \ce{4NH3 + 6NO -> 5N2 + 6H2O} $$ {#eq:ost-spoil}
Ở đây sản phẩm tốt ăn mất nguyên liệu, và cả hai đều mất.

::: figure fig:ost-time {fig=t4-05-time-on-the-net width=1}
Lượng thu được theo thời gian khí ở trên lưới. Đường cong là một mô hình có hai tốc độ do chúng tôi chọn: ammonia thành NO rất nhanh, còn NO thành nitơ thì chậm hơn một trăm lần.
:::

@fig:ost-time cho thấy cả hai mối nguy. Nếu khí đi quá nhanh, một ít ammonia lọt qua mà chẳng chạm vào đâu. Nếu khí đi quá chậm, NO lại mất đi. Ở giữa có một đỉnh, và với hai tốc độ của chúng tôi thì đỉnh nằm ở 0,9 phần nghìn giây và 95 phần trăm. Một nhà máy thật tìm đỉnh của mình bằng cách đo. Nhưng cứ khi nào thứ bạn muốn nằm ở giữa đường chứ không ở cuối đường thì hình dạng ấy lại hiện ra.

Bạn đã gặp đường cong này trong bếp. Hành trong chảo lúc đầu sống, rồi vàng, rồi đen. Không có lúc nào là "xong". Chỉ có cái lúc mà ai đó nhấc chảo ra khỏi bếp.

## Nhiệt không mất tiền {#sec:ost-net-heat}

Ai giữ cho tấm lưới ở 900 °C? Không ai cả. Nó tự giữ.

::: example ex:ost-gauze-heat (Khí nóng lên bao nhiêu?)
*Câu hỏi.* Một mol hỗn hợp ammonia và không khí có 0,10 mol ammonia. Toàn bộ chỗ ấy thành NO. Khí nóng lên bao nhiêu kelvin, nếu nhiệt không đi đâu mất?

*Nhiệt.* @eq:ost-to-no cho 905,5 kJ với 4 mol ammonia, vậy là 226,4 kJ với một mol. Với 0,10 mol thì được 22,6 kJ.

*Lượng khí phải làm nóng.* Chín phân tử ở vế trái của phương trình thành mười ở vế phải. Vậy 0,10 mol ammonia làm khí nhiều thêm 0,025 mol, và 1,025 mol rời tấm lưới. Lấy cho nó 33 J/(mol K), một giá trị tròn cho hỗn hợp như thế ở khoảng giữa ấm và nóng. Mỗi kelvin, khí cần $1{,}025 \times 33 = 33{,}8$ J.

*Bước nhảy.* $22{\,}640/33{,}8 = 669$ K.

*Ý nghĩa.* Muốn lưới có 900 °C thì hỗn hợp phải vào ở khoảng 230 °C. Vậy nó phải ấm, nhưng chưa phải là nóng. Lượng nhiệt mà nhà máy cần cho việc này lấy từ khí ở phía sau lưới.

*Nhìn lại.* Nếu ammonia đi thành nitơ thì được 1266,5 kJ thay cho 905,5, và lưới nhận gấp 1,4 lần lượng nhiệt. Nhà máy nào đang mất NO thì nhìn nhiệt kế là thấy.
:::

Vậy tấm lưới là một ngọn lửa tự nuôi mình, giống như tầng đầu tiên của nhà máy sulfuric acid và như tháp tổng hợp ở @ex:hab-self-heating. Phần của ammonia định ra nhiệt độ. Hãy nhớ điều này. Chúng ta cần nó cho một bài tập ở cuối chương.

Phía sau lưới, khí chưa mất đi chút nhiệt nào. Nó ở 900 °C, và những ống có nước bên trong lấy nhiệt ấy làm ra hơi nước. Hơi nước chạy những cỗ máy ép không khí vào nhà máy.

## Platinum bỏ đi {#sec:ost-platinum}

Chất xúc tác ra khỏi phản ứng y như lúc vào. Câu này đúng khi ta đếm một phản ứng. Nó không đúng với một sợi kim loại nóng sáng suốt nhiều tháng.

::: figure fig:ost-wires {fig=t4-05-gauze-before-and-after width=1}
Các sợi của một tấm lưới, lúc mới và sau 2000 giờ, vẽ theo một đoạn mô tả trong [@kralik2025]. Lớp vỏ sần rộng khoảng 10 micrômét.
:::

Sợi mới thì nhẵn. Sau vài tuần, nó có lớp vỏ sần trông như súp lơ (@fig:ost-wires). Kim loại đã dời chỗ, và nó dời bằng cách nào thì đến nay vẫn chưa ai biết chắc [@wikipediaostwaldprocess2026]. Một tấm lưới dùng được từ một đến sáu tháng [@kralik2025].

Có một ít kim loại chẳng ở lại chút nào. Platinum nhận oxygen, chất oxide ấy bay lên, rồi đi theo khí. Ở nhà máy áp suất cao, một tấn acid tốn 0,25 đến 0,4 g platinum, còn ở nhà máy không nén thì khoảng 0,05 g [@alhasan2024]. Nghe như chẳng đáng gì. Nhưng một nhà máy làm 1000 tấn mỗi ngày dưới áp suất thì mỗi ngày mất đến 400 g, một cục to bằng quả óc chó. Vì vậy phía sau tấm lưới thứ nhất có tấm lưới thứ hai, bằng palladium hoặc vàng, và nó bắt lại một phần những gì bay qua [@wikipediaostwaldprocess2026].

Hãy nhìn tấn acid ấy từ phía bên kia. Nó chứa 222 kg nitơ. Một phần ba gam kim loại đã chạm vào tất cả chỗ đó.

::: figure fig:ost-check-slow {fig=t4-05-check-too-slow width=1}
Ba điểm trên đường cong của @fig:ost-time. Nhà máy làm việc ở A.
:::

::: check chk:a-millisecond-on-platinum
1. Một cái van bị kẹt, và khí đi qua lưới chỉ nhanh bằng một nửa. Nhà máy dời đến điểm nào của @fig:ost-check-slow, B hay C? Nó mất gì?
2. Trong ba lối ở @fig:ost-three-ways, lối nào cho nhiều nhiệt nhất? Vì sao nhà máy không muốn lối ấy, tuy nó bán được hơi nước?
3. Máy bơm ammonia yếu đi, và hỗn hợp có 9 phần trăm ammonia thay cho 10. Lưới nóng lên hay nguội đi?
:::

Ra khỏi tấm lưới là một thứ khí nóng có một phần mười là NO. Nó không có màu. Bây giờ người ta làm nguội nó, và trong ống xảy ra một chuyện mà bạn nhìn thấy được.
