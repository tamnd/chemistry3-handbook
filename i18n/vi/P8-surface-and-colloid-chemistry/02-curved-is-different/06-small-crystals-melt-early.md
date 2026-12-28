---
title: Tinh thể nhỏ tan sớm
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/06-small-crystals-melt-early.md
source_hash: d6b0661f
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước trong cốc đông ở 0 °C. Nước trong một cái lỗ rộng 3 nm vẫn lỏng ở −40 °C. Đó là cùng một thứ nước. Cái lỗ làm gì với nó?

## Lại cái hoá đơn ấy {#sec:crv-same-bill}

Một tinh thể cũng có bề mặt. Ở chỗ nước đá gặp nước, mỗi mét vuông tốn $\gamma_\mathrm{sl}$, trong đó s là chất rắn (solid) và l là chất lỏng (liquid). Vậy một tinh thể nhỏ có năng lượng Gibbs lớn hơn một tinh thể lớn, theo cùng quy tắc như một giọt nhỏ. Với một tinh thể tròn bán kính $r$ trong chính chất nóng chảy của nó, phần thêm là $2\gamma_\mathrm{sl}V_\mathrm{m}/r$ cho mỗi mol.

Điều này làm gì với nhiệt độ nóng chảy? Ở nhiệt độ nóng chảy bình thường $T_\mathrm{m}$, chất rắn và chất lỏng có cùng năng lượng Gibbs. Dưới nhiệt độ ấy, chất rắn thấp hơn. P3 Chương 6 cho khoảng cách ấy với một mol: đó là nhiệt nóng chảy $\Delta H$ nhân với phần mà nhiệt độ đã xuống thấp hơn, $\Delta H\,(T_\mathrm{m}-T)/T_\mathrm{m}$. Gần $T_\mathrm{m}$ thì khoảng cách này nhỏ. Vì thế một cái giá thêm nhỏ cũng đủ ăn hết nó. Tinh thể nhỏ tan chảy ở nhiệt độ mà khoảng cách ấy vừa đủ trả cho bề mặt của nó:

$$ \Delta H\,\frac{T_\mathrm{m}-T}{T_\mathrm{m}} = \frac{2\gamma_\mathrm{sl}V_\mathrm{m}}{r}. $$ {#eq:crv-melting-bill}

::: theorem thm:crv-gibbs-thomson (Nhiệt độ nóng chảy của một tinh thể nhỏ) {lean="none: một cân bằng của hai năng lượng Gibbs; nhiệt nóng chảy được coi là cố định"}
Một tinh thể tròn bán kính $r$ trong chất nóng chảy của nó tan chảy dưới nhiệt độ nóng chảy bình thường
$$ T_\mathrm{m}-T = \frac{2\gamma_\mathrm{sl}V_\mathrm{m}T_\mathrm{m}}{\Delta H\,r}. $$ {#eq:crv-gibbs-thomson}
Đây là **hiệu ứng Gibbs-Thomson**. Nhiệt nóng chảy $\Delta H$ được coi là như nhau ở cả hai nhiệt độ.
:::

Độ dịch tỉ lệ với $1/r$, giống như áp suất trong một giọt. Và nó lớn khi nhiệt nóng chảy nhỏ, vì khi ấy khoảng cách mở ra chậm.

## Nước đá trong một cái lỗ {#sec:crv-ice-in-a-hole}

Khó mà giữ được một tinh thể nước đá 3 nm trong nước và ngắm nó. Cho nước đá một cái khuôn thì dễ. Các nhà hoá học làm được silica đầy những lỗ thẳng, tất cả cùng một bề rộng vài nanômét. Hãy đổ nước vào các lỗ, làm lạnh, rồi làm ấm thật chậm. Một nhóm đã làm thế với các lỗ từ 2,5 đến 4,4 nm. Một nhiệt lượng kế cảm nhận được nhiệt mà nước đá lấy vào khi tan chảy [@jahnert2008].

::: figure fig:crv-melting-against-size {fig=p8-02-melting-against-size width=1}
Nước đá tan chảy trong những lỗ thẳng của silica. Các điểm là đo được. Đường nét đứt chỉ có các con số của nước đá và nước. Đường đậm bỏ ra một lớp 0,60 nm ở sát thành, lớp này không bao giờ đông. Số liệu từ [@jahnert2008].
:::

::: example ex:crv-ice-in-a-hole (Một cái lỗ 3,91 nm)
Mặt chung giữa nước đá và nước có giá 31,7 mJ/m² [@jahnert2008]. Nhiệt độ nóng chảy là 273,15 K, nhiệt nóng chảy 6,01 kJ/mol, và thể tích mol 18,02 cm³/mol. Nước đá trong một cái lỗ rộng 3,91 nm tan chảy ở nhiệt độ nào?

*Hằng số.* $\dfrac{2\gamma_\mathrm{sl}V_\mathrm{m}T_\mathrm{m}}{\Delta H} = \dfrac{2\times0{,}0317\times1{,}802\times10^{-5}\times273{,}15}{6010} = \qty{5.19e-8}{K.m}$, tức 51,9 K nm.

*Lần thử đầu.* Lỗ có bán kính 1,955 nm. Độ dịch là $51{,}9/1{,}955 = \qty{26.5}{K}$, nên nước đá phải tan chảy ở 246,6 K.

*Đo được.* Nó tan chảy ở 233,3 K, thấp hơn mức bình thường 39,9 K. Lần thử đầu lệch một phần ba.

*Lần thử thứ hai.* Các phân tử ở sát thành bám vào silica và không nhập vào tinh thể. Nếu lớp này dày 0,60 nm, tinh thể chỉ còn $1{,}955 - 0{,}60 = \qty{1.355}{nm}$. Bây giờ độ dịch là $51{,}9/1{,}355 = \qty{38.3}{K}$, và nước đá tan chảy ở 234,9 K. Kết quả này cách số đo 1,6 K.
:::

Lớp ở sát thành không phải là mẹo để ép các con số cho khớp. Một lớp dày hai phân tử có cùng bề dày trong cả bốn loại lỗ ở @fig:crv-melting-against-size, và một bề dày duy nhất đưa cả bốn điểm về gần đường. Trong những lỗ 2,5 nm, nhiệt lượng kế không tìm thấy nhiệt độ nóng chảy nào. Ở đó hầu như không còn chỗ cho một tinh thể, và nước cứng lại từng bước chứ không phải ở một nhiệt độ.

::: figure fig:crv-ice-in-a-hole {fig=p8-02-ice-in-a-hole width=1}
Một cái lỗ hẹp cắt dọc theo chiều dài. Nước ở sát thành vẫn lỏng. Nước đá ở giữa là một cái que có đầu tròn, và bán kính của đầu tròn quyết định khi nào nó tan chảy.
:::

Cỡ của độ dịch rất dễ nhớ. Với nước đá, nó là khoảng 50 K chia cho bán kính tính bằng nanômét. Bán kính 5 nm cho chừng mười kelvin, và bán kính 50 nm cho một kelvin. Đất, đá, xi măng và vải có những lỗ cỡ này. Vậy vào một ngày −2 °C, một phần nước trong đất vẫn lỏng. Nó di chuyển được, và nó nuôi nước đá ở những chỗ rộng. T2 và các chương sau của tập này sẽ gặp lại thứ nước ấy.

Kim loại cũng vậy. Trong những năm 1970, Buffat và Borel thấy rằng những hạt vàng nhỏ nóng chảy ở nhiệt độ thấp hơn hẳn nhiệt độ nóng chảy của một miếng lớn, vì có quá nhiều nguyên tử của chúng nằm ở bề mặt [@front2022]. Định luật $1/r$ mô tả điều này chừng nào hạt còn có vài nghìn nguyên tử. Với một cụm năm mươi nguyên tử, bán kính và sức căng bề mặt không còn mấy ý nghĩa, và mỗi cụm có nhiệt độ nóng chảy của riêng nó.

## Mặt ướt của nước đá {#sec:crv-wet-face}

::: figure fig:crv-ice-with-a-wet-face {fig=p8-02-ice-with-a-wet-face width=1}
Những lớp ngoài cùng của nước đá tiếp xúc với không khí, dưới 0 °C. Các phân tử ở trên cùng đã rời chỗ của chúng và chuyển động như phân tử của chất lỏng. Vẽ bằng tay, không phải tính toán.
:::

Có một loại tinh thể nước đá không hề cong mà vẫn có một phần đã chảy: bất cứ miếng nước đá nào trong không khí. Hãy hỏi ở mặt trên của nó, cái gì rẻ hơn. Mặt khô của nước đá với không khí có một mặt chung. Mặt ướt có hai, nước đá với nước và nước với không khí. Nếu hai mặt cộng lại tốn ít hơn một mặt kia, nước đá tự phủ cho mình một lớp nước ở dưới nhiệt độ nóng chảy. Lớp này vẫn mỏng, vì mỗi lớp nước thêm vào phải trả khoảng cách ở @eq:crv-melting-bill.

Michael Faraday đề nghị một lớp như thế vào thế kỉ mười chín. Ngày nay ánh sáng nhìn được riêng những lớp ngoài cùng, và nó cho thấy lớp thứ nhất của nước đá đã mất trật tự ở nhiệt độ thấp hơn 0 °C rất nhiều. Lớp thứ hai theo sau ở gần −16 °C. Ở −2 °C lớp ướt dày bao nhiêu thì đến nay vẫn còn tranh cãi. Các kiểu đo khác nhau cho từ 2 nm đến hơn 45 nm [@sanchez2017ice].

Lớp mỏng này là một phần của câu trả lời cho một câu hỏi cũ. Nước đá trơn, và trọng lượng của người trượt băng không phải là lí do. P3 Chương 9 đã làm phép tính ấy: áp suất dưới lưỡi giày trượt hạ nhiệt độ nóng chảy chưa đến một phần mười độ. Nước đá không cần người trượt băng mới có mặt ướt.

::: check chk:crv-gibbs-thomson
1. Bán kính của một tinh thể còn một nửa. Độ dịch của nhiệt độ nóng chảy thay đổi thế nào?
2. Với các lỗ, lần thử đầu cho độ dịch quá nhỏ. Hãy nói trong một câu vì sao tinh thể thật nhỏ hơn cái lỗ.
3. Một tinh thể muối nằm trong dung dịch của chính nó, không phải trong chất nóng chảy. Bạn nghĩ tinh thể nhỏ sẽ tan tốt hơn hay kém hơn tinh thể lớn?
4. Một bức tường đá ẩm ở −3 °C. Nước còn lỏng ở những lỗ nào, lỗ rộng hay lỗ hẹp? Ranh giới ở đâu?
:::
