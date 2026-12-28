---
title: Hai con số từ một đường thẳng
source: content/O3-physical-organic-chemistry/06-transition-states/02-two-numbers-from-one-line.md
source_hash: 24bf5df3
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm nóng cái bình qua năm nấc và đo năm hằng số tốc độ. Chỉ một trong số đó là đủ để biết độ cao của ngọn đèo. Sao phải đo năm? Vì năm điểm có một *độ dốc*, và độ dốc biết một điều mà không điểm đơn lẻ nào biết.

## Đường thẳng của một chloride {#sec:tsx-the-line}

Tập P4 đã vẽ đường thẳng Eyring cho một chất khí (@eq:pas-line). Hãy vẽ $\ln(k/T)$ theo $1/T$. Độ dốc là $-\Delta H^\ddagger/R$. Độ cao tại $1/T = 0$ là $23{,}76 + \Delta S^\ddagger/R$. Ở đây vẫn đường thẳng ấy phục vụ một người bạn cũ.

::: example ex:tsx-chloride (*tert*-Butyl chloride trong ethanol có nước)
*Điều cần tìm.* Enthalpy và entropy của ngọn đèo, trên đường đi đến cation. (*tert*-Butyl chloride và ethanol là những chất lỏng dễ bắt cháy [@pubchem2026]. Chúng ta chỉ đọc một bảng số.)

*Điều đã có.* Năm hằng số trong ethanol có nước, 80 phần trăm ethanol [@nbs1951]. Hằng số ở 25 °C nằm ở một trang khác và lấy từ một bài báo khác.

| $t$, °C | 8 | 16 | 25 | 35 | 45 |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | $8{,}62 \times 10^{-7}$ | $2{,}72 \times 10^{-6}$ | $9{,}24 \times 10^{-6}$ | $3{,}15 \times 10^{-5}$ | $1{,}04 \times 10^{-4}$ |
| $\ln(k/T)$ | −19,603 | −18,482 | −17,290 | −16,096 | −14,934 |

*Trước hết dùng hai điểm.* Độ dốc từ điểm đầu đến điểm cuối là $(-14{,}934 + 19{,}603)/(0{,}0031432 - 0{,}0035568) = -11\,290$ K. Vậy $\Delta H^\ddagger = 11\,290 \times 8{,}314 = \qty{93.9}{kJ/mol}$.

*Rồi dùng cả năm điểm.* Đường thẳng tốt nhất có độ dốc $-11\,266$ K và độ cao 20,479. Từ đó $\Delta H^\ddagger = 93{,}7 \pm 0{,}4$ kJ/mol và $\Delta S^\ddagger = 8{,}314 \times (20{,}479 - 23{,}760) = -27 \pm 1$ J/(mol K).

*Gộp lại.* Ở 25 °C độ cao là $93{,}7 + 298{,}15 \times 0{,}0273 = \qty{101.8}{kJ/mol}$.

*Nhìn lại.* Một phân tử đang trên đường thành hai, thế mà entropy lại *giảm*. Chúng ta không nghĩ như vậy. Chúng ta sẽ trở lại chuyện này ở @sec:tsx-sign-with-care.
:::

::: figure fig:tsx-eyring-line-of-the-chloride {fig=o3-06-eyring-line-of-the-chloride width=1}
Năm hằng số của *tert*-butyl chloride và đường thẳng của chúng. Độ dốc cho enthalpy. Entropy đến từ độ cao tại $1/T = 0$, nằm rất xa bên trái ngoài hình và cao hơn hẳn phía trên. Số liệu của Cục Tiêu chuẩn Hoa Kỳ [@nbs1951], phép khớp của chúng tôi.
:::

## Chặt và lỏng {#sec:tsx-loose-tight}

Một entropy nói gì về dáng vẻ của ngọn đèo? Hãy nghĩ đến hai người trong một phòng khiêu vũ. Trước điệu nhảy, mỗi người đứng đâu cũng được, quay mặt về phía nào cũng được. Khi họ nắm tay nhau, họ chuyển động như một. Số cách để làm thế ít hơn hẳn. Một ngọn đèo mà ở đó hai chất phải giữ lấy nhau ở đúng khoảng cách và đúng góc thì gọi là *chặt*. Entropy hoạt hoá của nó rất âm. Một ngọn đèo mà ở đó có thứ gì sắp rời ra thì tự do hơn, vì các phần của nó bắt đầu lắc lư và quay. Nó gọi là *lỏng*, và entropy của nó gần bằng 0 hoặc dương.

::: figure fig:tsx-loose-and-tight {fig=o3-06-loose-and-tight width=1}
Hai ngọn đèo. Bên trái, hai chất cùng giữ một nguyên tử carbon, và mọi thứ phải vừa khớp. Bên phải, một liên kết dài ra, và nhóm ở đầu liên kết quay gần như không vướng gì.
:::

::: example ex:tsx-ester (Entropy đòi giá bao nhiêu)
Ethyl benzoate phản ứng với hydroxide trong acetone có nước. (Sodium hydroxide gây bỏng nặng cho da và mắt, còn acetone dễ bắt cháy [@pubchem2026].) Các hằng số là $3{,}02 \times 10^{-4}$, $1{,}27 \times 10^{-3}$, $2{,}87 \times 10^{-3}$ và $9{,}56 \times 10^{-3}$ L/(mol s) ở 0, 15, 25 và 40 °C [@nbs1951].

*Đường thẳng* cho $\Delta H^\ddagger = 58{,}8 \pm 0{,}6$ kJ/mol và $\Delta S^\ddagger = -96 \pm 2$ J/(mol K), với 1 mol/L làm chuẩn.

*−96 có nghĩa gì?* Trong hằng số tốc độ, entropy đứng thành một thừa số $\mathrm{e}^{\Delta S^\ddagger/R} = \mathrm{e}^{-96{,}2/8{,}314} = 9{,}5 \times 10^{-6}$. Một giai đoạn có cùng enthalpy mà không mất chút entropy nào, tính ở 1 mol/L, sẽ nhanh gấp khoảng 100 000 lần.

*Tính vào độ cao.* Ở 25 °C entropy thêm $298 \times 0{,}0962 = \qty{28.7}{kJ/mol}$ vào 58,8. Ngọn đèo cao 87,5 kJ/mol, và một phần ba của nó là trật tự.
:::

::: figure fig:tsx-tight-pass-turn {fig=o3-06-tight-pass-turn interactive=tight-pass-turn width=1}
Ngọn đèo của một giai đoạn S~N~2. **Hãy quay nó.** Nhìn dọc theo đường thẳng của hai nửa liên kết. Còn bao nhiêu chỗ cho một chất đến hơi lệch sang bên?
:::

::: figure fig:tsx-two-become-one-in-numbers {fig=o3-06-two-become-one-in-numbers width=1}
Entropy hoạt hoá từ sáu bộ hằng số tốc độ. Những phản ứng có hai phân tử thành một nằm mãi bên trái. Số liệu của Cục Tiêu chuẩn Hoa Kỳ [@nbs1951] và của Kiselev [@kiselev2013], phép khớp của chúng tôi, chuẩn 1 mol/L.
:::

## Hãy đọc dấu một cách cẩn thận {#sec:tsx-sign-with-care}

Bây giờ trở lại với chloride và con số −27 của nó. Một phân tử tách ra thành hai ion. Theo hình ảnh hai người khiêu vũ thì entropy phải dương. Con số nói ngược lại, và nó lớn hơn hai mươi lần sai số của nó. Vậy có một thứ khác trở nên trật tự hơn.

Đó là dung môi. Trên đèo, nguyên tử carbon gần như là một cation và nguyên tử chlorine gần như là một anion. Các phân tử nước ở gần chúng thôi quay lung tung và xếp hàng, mỗi phân tử hướng đúng đầu của mình về phía điện tích. Phân tử được thêm một chút tự do, nước thì mất đi nhiều tự do, và chúng ta đo *tổng* của cả hai.

::: figure fig:tsx-solvent-stands-in-line {fig=o3-06-solvent-stands-in-line width=1}
Dung môi cũng có tiếng nói. Bên trái là chloride trước giai đoạn này, với nước quay tự do. Bên phải là ngọn đèo, với hai điện tích đang lớn lên. Nước ở gần chúng đứng xếp hàng. Hình vẽ theo mô hình.
:::

> **Entropy hoạt hoá nói được gì.** Nó đếm sự tự do của *mọi thứ* thay đổi giữa điểm đầu và ngọn đèo: các chất tham gia, hình dạng, và dung môi xung quanh. Một con số rất âm hợp với "hai thành một", và cũng hợp với "các điện tích lớn lên trong nước". Cái dấu là một manh mối. Nó không phải một tấm ảnh.

Có một cái bẫy thứ hai. Với hai chất tham gia, con số thay đổi theo trạng thái chuẩn (@sec:pas-standard-state). −96 J/(mol K) cho 1 mol/L sẽ là một con số khác nếu lấy 1 bar. Vậy chỉ so sánh những entropy có cùng trạng thái chuẩn và cùng số chất tham gia.

## Một sai số mặc hai cái áo {#sec:tsx-one-error}

Giả sử một hằng số đo ra cao hơn 2 phần trăm. Đường thẳng quay đi một chút quanh điểm giữa của các điểm. Độ dốc lớn hơn, và đầu xa tại $1/T = 0$ cũng lên cao theo. Vậy một $\Delta H^\ddagger$ quá lớn *luôn luôn* kéo theo một $\Delta S^\ddagger$ quá lớn. P4 đã cho thấy điều này với 300 bản sao bịa ra của một bảng số (@fig:pas-tied). Ở đây chúng ta vẽ nó thành một vùng.

::: figure fig:tsx-errors-lean-together {fig=o3-06-errors-lean-together width=1}
Hai ester trong mặt phẳng của enthalpy và entropy. Mỗi hình elip dài và mảnh chứa chín trong mười kết quả, nếu mỗi hằng số có sai số 2 phần trăm. Cái khung bao quanh elip là điều bạn sẽ tin khi chỉ có hai sai số, nếu bạn không biết rằng chúng đi cùng nhau.
:::

Hãy nhìn elip của ester thường trong @fig:tsx-errors-lean-together. Phần lớn cái khung của nó bỏ trống. Cặp "enthalpy quá cao và entropy quá thấp" nằm trong khung, còn số liệu thì loại nó. Vậy hãy viết hai con số cùng với một con số thứ ba, độ cao $\Delta G^\ddagger$ ở giữa khoảng nhiệt độ của bạn. Con số này biết được chính xác hơn hẳn hai con số kia.

## Khi nào một sự khác nhau là có thật? {#sec:tsx-is-it-real}

::: example ex:tsx-nitro (Bảy có nhiều hơn 0 không?)
Hãy đặt một nhóm nitro vào phía xa của vòng trong ester. Phản ứng với hydroxide nhanh gấp 85 lần ở 25 °C [@nbs1951]. Do enthalpy hay do entropy?

*Hai đường thẳng.* Ester thường có $58{,}8 \pm 0{,}6$ kJ/mol và $-96{,}2 \pm 1{,}9$ J/(mol K). Ester có nhóm nitro có $50{,}0 \pm 0{,}4$ kJ/mol và $-89{,}0 \pm 1{,}4$ J/(mol K).

*Enthalpy.* Nó giảm 8,9 kJ/mol, và sai số của hiệu này là $\sqrt{0{,}55^2 + 0{,}40^2} = 0{,}7$. Vậy hiệu bằng mười ba lần sai số. Nó có thật.

*Entropy.* Nó tăng 7,2 J/(mol K), và sai số là $\sqrt{1{,}9^2 + 1{,}4^2} = 2{,}4$. Vậy là ba lần sai số, từ hai đường thẳng mà mỗi đường chỉ có bốn điểm. Đây là một chữ "có lẽ".

*Nhìn lại.* Chúng ta đã coi hai đường thẳng như hai người lạ. Nhưng cả hai ester được đo ở cùng bốn nhiệt độ. Nếu dùng điều đó, bạn làm tốt hơn được nhiều. Bạn sẽ tự tìm ra cách làm trong bài thực hành với số liệu (@lab:tsx-two-esters).
:::

::: figure fig:tsx-check-real-difference {fig=o3-06-check-real-difference width=1}
Dành cho các câu hỏi. Hai cặp kết quả bịa ra, với các vùng sai số của chúng.
:::

## Một định luật từ hư không {#sec:tsx-false-law}

Có người nghiên cứu mười ester giống nhau. Với mỗi ester, anh tìm $\Delta H^\ddagger$ và $\Delta S^\ddagger$ từ ba nhiệt độ. Anh vẽ con số này theo con số kia, và mười điểm nằm trên một đường thẳng thật đẹp. "Chỗ nào enthalpy tăng thì entropy bù lại!" anh nói. Người ta gọi đó là *sự bù trừ*. Nó có phải là một định luật không?

Đây là mười ester do chúng tôi bịa ra. Cả mười có *cùng* một enthalpy thật. Các độ cao của chúng khác nhau một chút, ngẫu nhiên. Rồi chúng tôi cho mỗi hằng số một sai số 5 phần trăm.

::: figure fig:tsx-false-compensation {fig=o3-06-false-compensation width=1}
Mười ester bịa ra. Bên trái: enthalpy theo entropy. Có một đường thẳng, và nó đến từ các sai số. Bên phải: vẫn mười ester ấy, theo độ cao ở nhiệt độ giữa. Bây giờ quy luật đã biến mất.
:::

Hình bên trái trông như hoá học, mà nó chỉ là nhiễu. Sai số của cả hai con số đến từ một độ dốc, nên chúng nắm tay nhau mà đi. Hình bên phải là phép thử mà Krug, Hunter và Grieger đề nghị năm 1976 [@krug1976]: hãy vẽ enthalpy theo độ cao *ở giữa khoảng nhiệt độ*, vì hai con số này không có chung sai số nào. Nếu ở đó vẫn còn một quy luật, thì nguyên nhân của nó nằm trong các phân tử.

> **Trước khi bạn tin một sự bù trừ.** Hãy hỏi ba điều. Khoảng nhiệt độ rộng bao nhiêu? Sai số của một hằng số lớn bao nhiêu? Và quy luật có còn sống trong hình bên phải không?

::: check chk:tsx-two-numbers
1. Một đường thẳng Eyring có độ dốc $-9000$ K và độ cao 17,0 tại $1/T = 0$. Hãy cho biết $\Delta H^\ddagger$ và $\Delta S^\ddagger$.
2. Một giai đoạn đưa hai chất tham gia vào một vòng, trong một dung môi không có điện tích. Một giai đoạn khác tách một phân tử trung hoà thành hai ion trong nước. Cả hai có entropy hoạt hoá âm. Hãy nêu lí do cho mỗi giai đoạn.
3. Trong hai ô của @fig:tsx-check-real-difference, ở ô nào sự khác nhau là có thật? Hai cái khung chồng lên nhau trong cả hai ô.
4. $\Delta H^\ddagger$ của bạn cao hơn 5 kJ/mol vì một điểm xấu. $\Delta S^\ddagger$ của bạn sai về phía nào, và sai khoảng bao nhiêu ở gần 300 K?
:::
