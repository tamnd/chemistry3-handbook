---
title: Oxygen và carbon dioxide
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/05-oxygen-and-carbon-dioxide.md
source_hash: e1f3e47f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba bậc cầu thang và một đường cong: với chừng ấy, bạn tính được nhiệt dung của một chất khí từ ánh sáng của nó. Bây giờ ta hỏi một sợi dây đốt xem điều đó có đúng không.

## Hai chất khí trong một thiết bị {#sec:stp-1952}

Năm 1952, Joseph Masi và Benjamin Petkof ở Cục Tiêu chuẩn Quốc gia Hoa Kỳ công bố nhiệt dung của carbon dioxide ở bốn nhiệt độ [@masi1952]. Chất khí chảy đều qua một sợi dây đốt bằng điện. Từ công suất, lưu lượng khí và độ tăng nhiệt độ, họ tìm ra $C_p$. Họ làm thế ở ba áp suất rồi kẻ một đường lùi về áp suất không, nơi chất khí là khí lí tưởng. Trước đó, họ thử thiết bị với oxygen.

Họ cũng nói rõ độ không chắc chắn. Ở một áp suất, sai số không quá 0,1 %, và ở áp suất không thì không quá 0,15 %. Không hằng số nào của ta đến từ thiết bị này. Các bậc đến từ ánh sáng, còn các nhiệt dung đến từ dây đốt.

## Oxygen {#sec:stp-oxygen}

Phân tử oxygen bay và quay: $\tfrac32R + R$. Khi ấm lên, chất khí đẩy không khí ra, và đó là thêm một $R$ nữa (@eq:acc-cp-cv). Vậy $C_p$ là $\tfrac72R$ và phần dao động. Ở Chương 3, ta đã tạm tin $\tfrac72R$. Bây giờ mỗi phần của nó đều có lí do.

::: example ex:stp-oxygen (Oxygen ở điểm nóng chảy của nước đá)
Ở $T = \qty{273.15}{K}$, liên kết có $x = 2239/273{,}15 = 8{,}197$. Khi ấy $\mathrm{e}^{-x} = 2{,}755\times10^{-4}$, và dao động nhận
$$ x^2\,\mathrm{e}^{-x} = \qty{67.2}{}\times\qty{2.755}{}\times10^{-4} = \qty{0.0185}{}, $$
tính theo $R$. (Phần dưới vạch phân số của @eq:stp-vib-heat bằng 1, đúng đến ba chữ số.) Vậy
$$ \frac{C_p}{R} = \qty{3.5}{} + \qty{0.0185}{} = \qty{3.5185}{}. $$

*Nhìn lại.* Họ đo được 3,5185. Bốn chữ số giống nhau sau dấu phẩy là nhờ may. Sai số của phép đo có thể đến 0,005.
:::

| Nhiệt độ, K | 243,15 | 273,15 | 323,15 |
| -------------------------- | ------: | ------: | ------: |
| tính tay, theo $R$ | 3,5085 | 3,5185 | 3,5471 |
| đo được, theo $R$ | 3,5123 | 3,5185 | 3,5494 |

Table: Nhiệt dung $C_p$ của oxygen. Các giá trị đo được lấy từ [@masi1952].

::: figure fig:stp-oxygen {fig=p6-05-oxygen-against-1952 width=1}
Oxygen. Đường liền là $\tfrac72R$ cộng cái thang của liên kết, tính từ phổ. Các điểm là số đo [@masi1952], và vạch sai số của chúng ứng với 0,15 %. Trục không bắt đầu từ không.
:::

Cả ba khớp nhau trong độ không chắc chắn (@fig:stp-oxygen). Và hãy để ý xem bây giờ điều gì được thử. Nếu chuyển động quay cho $\tfrac12R$ chứ không phải $R$, đường ấy sẽ nằm tít dưới mép hình.

## Bốn chuyển động của carbon dioxide {#sec:stp-co2-motions}

Carbon dioxide có ba nguyên tử trên một đường thẳng. Nó có bao nhiêu kiểu dao động? Hãy đếm những con số bạn cần để nói các nguyên tử ở đâu. Ba nguyên tử cần $3\times3 = 9$. Chỗ của cả phân tử lấy đi ba số, và hướng của đường thẳng lấy đi hai. Vậy còn lại $9 - 3 - 2 = 4$ cho dao động.

::: law law:stp-count-motions (Có bao nhiêu kiểu dao động) {lean="none: một phép đếm toạ độ"}
Phân tử có $N$ nguyên tử thì có $3N-5$ kiểu dao động khi các nguyên tử nằm trên một đường thẳng, và $3N-6$ kiểu khi không nằm như thế.
:::

::: figure fig:stp-co2-motions {fig=p6-05-motions-of-co2 width=1}
Bốn kiểu dao động của $\ce{CO2}$, với số sóng của chúng [@cccbdbcarbon2022]. Dao động uốn có thể đi lên xuống hoặc ra trước ra sau, nên tính hai lần.
:::

Hai trong bốn kiểu là kéo dãn: hoặc hai oxygen cùng đi ra, hoặc carbon đi về phía một oxygen. Hai kiểu kia là cùng một dao động uốn, theo hai hướng (@fig:stp-co2-motions). Dao động uốn thì mềm. Bậc của nó, 667 cm⁻¹, nhỏ hơn một phần ba bậc của dao động kéo dãn nhanh.

::: figure fig:stp-co2-shakes {fig=p6-05-co2-shakes width=1 interactive=co2-shakes}
Vị trí của ba nguyên tử trong một lần dao động, cho từng kiểu. Trong hình động, bạn chọn kiểu dao động và nhiệt độ, rồi đọc xem nó nhận bao nhiêu nhiệt.
:::

## Một cột số tính bằng bút chì {#sec:stp-co2-hand}

::: example ex:stp-carbon-dioxide (Carbon dioxide ở điểm nóng chảy của nước đá)
Ba bậc là 959,7 K (hai lần), 1917,9 K và 3379,7 K. Với $T = \qty{273.15}{K}$, dao động uốn có $x = 3{,}513$ và $\mathrm{e}^x = 33{,}56$. Vậy một dao động uốn nhận
$$ \frac{x^2\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2} = \frac{\qty{12.34}{}\times\qty{33.56}{}}{\qty{32.56}{}^2} = \qty{0.3907}{}. $$
Cũng theo cách ấy, dao động kéo dãn chậm với $x = 7{,}02$ nhận 0,0441, và dao động kéo dãn nhanh với $x = 12{,}4$ nhận 0,00065. Bay, quay và đẩy không khí ra cho $\tfrac72$. Tất cả là
$$ \frac{C_p}{R} = \qty{3.5}{} + 2\times\qty{0.3907}{} + \qty{0.0441}{} + \qty{0.00065}{} = \qty{4.326}{}. $$

*Nhìn lại.* Họ đo được 4,324. Hai dao động uốn chở 95 % toàn bộ nhiệt của dao động. Không có các dao động kéo dãn thì ta được 4,281, lệch 1 %.
:::

| Nhiệt độ, K | 243,15 | 273,15 | 323,15 | 363,15 |
| ------------------------------ | ------: | ------: | ------: | ------: |
| hai dao động uốn | 0,626 | 0,781 | 1,006 | 1,152 |
| kéo dãn chậm, 1333 cm⁻¹ | 0,023 | 0,044 | 0,094 | 0,143 |
| kéo dãn nhanh, 2349 cm⁻¹ | 0,000 | 0,001 | 0,003 | 0,008 |
| tính tay, kể cả $\tfrac72$ | 4,149 | 4,326 | 4,603 | 4,803 |
| đo được | 4,148 | 4,324 | 4,604 | 4,804 |

Table: Nhiệt dung $C_p$ của carbon dioxide, tính theo $R$. Các giá trị đo được lấy từ [@masi1952].

::: figure fig:stp-co2-parts {fig=p6-05-co2-in-parts width=1}
Các phần trong $C_p$ của carbon dioxide, chồng lên nhau, từ 200 đến 400 K. Phần bay, phần quay và phần đẩy không khí không thay đổi. Chỉ có phần dao động lớn lên, và gần như toàn bộ là dao động uốn.
:::

## Tốt đến đâu? {#sec:stp-misfit}

@fig:stp-co2-1952 đặt các điểm lên đường ấy. Bạn không nhìn ra chỗ lệch. Vậy hãy nhìn thẳng vào chỗ lệch trong @fig:stp-misfit.

::: figure fig:stp-co2-1952 {fig=p6-05-co2-against-1952 width=1}
Carbon dioxide. Đường liền tính từ ba số sóng, còn các điểm là số đo [@masi1952]. Không có gì được chỉnh cho khớp.
:::

::: figure fig:stp-misfit {fig=p6-05-size-of-the-misfit width=1}
Số tính trừ số đo, tính bằng phần trăm, cho cả hai khí. Dải xám là độ không chắc chắn mà các tác giả đưa ra.
:::

Cả bảy con số nằm trong dải 0,15 %. Bốn con số của carbon dioxide lệch nhiều nhất 0,05 %. Vậy phép đếm có đúng đến 0,05 % không? Không. Ta đã bỏ qua việc liên kết dãn ra khi phân tử quay, và việc các bậc nhỏ dần. Ta cũng bỏ qua việc các chuyển động của $\ce{CO2}$ làm phiền nhau đôi chút. Trong bài báo, hai người khác đã tính cũng các nhiệt dung ấy từ phổ, chi tiết hơn. Ở 90 °C, một người được 4,800, người kia được 4,799 [@masi1952], còn ta được 4,803. Vậy sai số của chính ta là chừng 0,1 %. *Ta nằm gần dây đốt hơn họ là nhờ may.*

**Đây có phải là một phép thử không?** Có, và là một phép thử tốt. Các mức đến từ ánh sáng, thừa số Boltzmann đến từ phép đếm, và nhiệt đến từ dây đốt. Một thừa số sai trong cái thang sẽ lộ ra ngay. Quay quanh ba trục thay vì hai cũng sẽ lộ ra.

::: check chk:stp-which-motion
@fig:stp-check-motion vẽ lượng nhiệt mà dao động uốn, dao động kéo dãn chậm và dao động kéo dãn nhanh nhận từ 0 đến 2000 K, không ghi tên. Đường cong nào là của chuyển động nào? Đường cong nào thay cho hai chuyển động?
:::

::: figure fig:stp-check-motion {fig=p6-05-check-which-motion width=1}
Phần nhiệt dung của các chuyển động của $\ce{CO2}$ theo nhiệt độ, tính theo $R$.
:::
