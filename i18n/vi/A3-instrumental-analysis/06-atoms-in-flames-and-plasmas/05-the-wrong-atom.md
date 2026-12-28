---
title: "title: Nhầm nguyên tử"
source: content/A3-instrumental-analysis/06-atoms-in-flames-and-plasmas/05-the-wrong-atom.md
source_hash: 8682f871
translator: agent:vi-2026-12
reviewed_by: ""
---

Màn hình hiện một pic ở chỗ của kẽm. Báo cáo viết "kẽm". Có phải kẽm không? Máy không bao giờ thấy một nguyên tố. Nó thấy ánh sáng trong một cửa sổ hẹp, và nó đếm tất cả ánh sáng lọt qua đó.

## Hai vạch ở cùng một chỗ {#sec:flm-one-place}

Kẽm có vạch ở 213,856 nm. Đồng có một vạch yếu ở 213,853 nm. Hai vạch cách nhau 0,003 nm, mà cửa sổ của máy trong phương pháp nói trên rộng 0,035 nm [@epametals2001]. Thế là rộng gấp mười hai lần. Cả hai vạch cùng đi qua.

::: figure fig:flm-one-place-fig {fig=a3-06-two-lines-on-one-place width=1 interactive=line-chooser}
Vạch của kẽm và một vạch láng giềng trong cùng một cửa sổ. Bạn có thể chọn láng giềng, làm nó mạnh lên và nhìn tổng. Máy chỉ cho biết tổng. Một mô hình: độ cao do chúng tôi đặt ra, còn vị trí các vạch lấy từ phương pháp và từ một cơ sở dữ liệu [@epametals2001; @kramida2024].
:::

Bây giờ hãy lấy một mẫu nước có nhiều đồng và ít kẽm, chẳng hạn từ một ống nước bằng đồng. Phương pháp có cảnh báo về trường hợp này. Nếu bạn dời cửa sổ thật chậm qua chỗ ấy, bạn chỉ thấy một pic duy nhất ở gần chỗ của kẽm, và không có gì cho bạn biết rằng đó là đồng [@epametals2001].

::: definition def:flm-spectral-interference (Ánh sáng của kẻ khác) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự cản trở phổ** là ánh sáng của một thứ khác nằm trong cửa sổ của vạch đang đọc. Con số trở nên quá lớn, mà trông vẫn như một con số tốt.
:::

Một máy đo phổ tinh hơn thì giúp được, nhưng không phải mãi mãi. Ở 7000 K, chuyển động của các nguyên tử làm vạch của kẽm rộng 1,6 pm, mà hai vạch chỉ cách nhau 3 pm. Vậy hãy hỏi theo một cách khác.

## Hỏi ở một chỗ thứ hai {#sec:flm-second-line}

Một nguyên tố có nhiều vạch. Kẻ láng giềng nấp dưới một vạch khó mà nấp dưới tất cả. Kẽm có một vạch mạnh khác ở 206,200 nm. Vạch này là của ion kẽm [@kramida2024]. Đồng có vạch mạnh ở 324,754 nm.

::: figure fig:flm-second {fig=a3-06-second-line-test width=1}
Hai mẫu nước, mỗi mẫu đọc ở hai vạch của kẽm. Ở mẫu bên trái, hai vạch cho cùng một lượng. Ở mẫu bên phải thì không, và con số nhỏ hơn là ước chừng tốt hơn. Một mô hình với những con số do chúng tôi đặt ra.
:::

::: example ex:flm-copper-under-zinc (Đồng nấp dưới kẽm)
Một mô hình với những con số do chúng tôi đặt ra. Một mẫu nước cho 0,084 mg/L kẽm ở 213,856 nm và 0,030 mg/L ở 206,200 nm. Ở 324,754 nm, nó cho 9,0 mg/L đồng.

*Phép thử thứ nhất.* Hai vạch của kẽm không khớp nhau. Có thứ gì đó thêm ánh sáng vào một trong hai vạch.

*Phép thử thứ hai.* Một dung dịch có 10 mg/L đồng và hoàn toàn không có kẽm đi qua máy. Ở chỗ của kẽm, máy đọc 0,060 mg/L. Vậy mỗi miligam đồng giả làm 0,006 mg kẽm.

*Trừ đi.* $9{,}0 \times 0{,}006 = 0{,}054$, và $0{,}084 - 0{,}054 = 0{,}030$ mg/L. Bây giờ hai vạch khớp nhau.

*Đọc kết quả.* Gần hai phần ba chỗ "kẽm" ấy là đồng. Và phép hiệu chỉnh cũng có sai số riêng: nếu hệ số sai 10 phần trăm thì kết quả sai 0,005 trên 0,030, tức 18 phần trăm.
:::

Nếu hai vạch khớp nhau, điều đó có chứng minh rằng đó là kẽm không? Nó làm cho điều ngược lại khó xảy ra. Một vạch thứ ba sẽ làm cho nó khó xảy ra hơn nữa. Mỗi chương của tập này đều có một câu hỏi thứ hai như vậy.

::: misconception mis:flm-line-is-proof (Một pic ở đúng chỗ là bằng chứng)
**Ý nghĩ:** mỗi nguyên tố có những vạch riêng. Vậy một pic ở chỗ của kẽm chính là kẽm.

**Sự thật:** thứ thuộc về một nguyên tố là *cả bộ vạch*. Một chỗ riêng lẻ có thể thuộc về hai nguyên tố, vì cửa sổ rộng hơn một vạch. Ngoài ra, phải hiểu một vạch là hiệu của hai mức. Trong một nghiên cứu với hơn một nghìn sinh viên đại học, bước này gây ra khó khăn lớn [@ivanjek2015]. Còn về chính ý nghĩ nêu trong khung này thì chúng tôi không biết nghiên cứu nào. @sec:flm-second-line cho thấy phép thử.
:::

## Những nguyên tử đã thành ion {#sec:flm-ions}

Trong ngọn lửa nóng, các nguyên tử natri (sodium) mất electron, và mỗi nguyên tử như thế là một nguyên tử mất đi đối với vạch vàng. Có bao nhiêu nguyên tử mất electron còn tuỳ trong đó có gì khác.

::: definition def:flm-ionization-interference (Người bạn cho electron) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự cản trở do ion hoá** là khi số nguyên tử tự do của một nguyên tố thay đổi vì một nguyên tố khác làm thay đổi số electron tự do trong khí nóng.
:::

::: figure fig:flm-became-ions {fig=a3-06-atoms-that-became-ions width=1}
Cùng một lượng natri trong hai ngọn lửa. Bên phải có nhiều potassium. Nó làm khí đầy electron, và nhiều natri hơn ở lại dạng nguyên tử.
:::

Hãy nghĩ về nó như một cân bằng, $\ce{Na <=> Na+ + e-}$. Potassium (kali) cho đi electron của mình với cái giá thấp hơn natri. Nếu trong ngọn lửa có nhiều potassium thì có nhiều electron tự do. Chúng đẩy cân bằng về bên trái, và nhiều natri hơn ở lại dạng nguyên tử.

Vì thế một mẫu nước có potassium trông như có nhiều natri hơn thực tế. Lối ra không phải là loại bỏ potassium. Các phòng thí nghiệm thêm thật nhiều potassium vào *tất cả* các mẫu và tất cả các dung dịch chuẩn [@harveyac21atoms]. Khi ấy thêm hay bớt một chút không còn quan trọng nữa.

## Một hợp chất không chịu vỡ {#sec:flm-partner}

Phosphate giữ chặt calcium (canxi) trên đường qua ngọn lửa. Một cuốn sách giáo khoa cho các con số: nước có 5 mg/L calcium có độ hấp thụ 0,50. Có thêm 500 mg/L phosphate thì chỉ còn 0,38 [@harveyac21atoms]. Calcium vẫn ở đó và nấp trong một hạt rắn.

Bạn có ba lối ra.

- *Đến chỗ nóng hơn.* Trong plasma, hiệu ứng này nhỏ đến mức không ai phải bận tâm [@harveyac21emission].
- *Cho phosphate một người bạn tốt hơn.* Strontium liên kết với phosphate, và calcium được tự do. Trong ví dụ trên, độ hấp thụ trở lại 0,48 [@harveyac21atoms].
- *Cho dung dịch chuẩn cùng những người bạn ấy.* Nếu các dung dịch chuẩn cũng có đúng lượng phosphate ấy thì chúng cũng mất đi đúng phần ấy.

## Ngọn lửa nuốt ánh sáng của chính mình {#sec:flm-self}

Ánh sáng từ giữa ngọn lửa nóng phải đi qua phần rìa nguội hơn. Ở rìa có các nguyên tử của chính nguyên tố ấy, và gần như tất cả đều ở mức dưới. Chúng lấy đi một phần ánh sáng.

::: definition def:flm-self-absorption (Sự tự hấp thụ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự tự hấp thụ** là phần ánh sáng của một vạch bị mất trên đường đi ra, vì các nguyên tử của chính nguyên tố ấy hấp thụ nó.
:::

::: figure fig:flm-self-fig {fig=a3-06-self-absorption width=1}
Ánh sáng từ giữa ngọn lửa đi qua phần rìa nguội. Vạch mất phần giữa trước tiên, vì các nguyên tử ở rìa hấp thụ mạnh nhất ở đó. Bên phải: vạch khi có ít natri và khi có nhiều natri.
:::

Khi có ít natri thì không mất gì. Khi có nhiều natri thì ánh sáng tăng chậm hơn lượng chất, và đường chuẩn cong xuống. Vì vậy, nếu người ta vẽ một đường thẳng thì một mẫu đậm cho số đọc quá thấp. Trang để đọc của chương này có một đường cong như thế (@sec:flm-lab-numbers).

## Cái hộp nào? {#sec:flm-which-box}

| Điều gì sai | Cái hộp nào | Con số | Một phép thử |
| --- | --- | --- | --- |
| nguyên tố khác có một vạch trong cửa sổ | bộ chọn | quá lớn | một vạch thứ hai |
| các hạt làm tán xạ ánh sáng của đèn | mẫu | quá lớn | ánh sáng rộng, hoặc mẫu trắng có cùng thứ muối ấy |
| nguyên tố nằm trong một hạt không chịu vỡ | mẫu | quá nhỏ | thêm một lượng đã biết, hoặc đến chỗ nóng hơn |
| nhiều hoặc ít ion hơn hẳn so với dung dịch chuẩn | mẫu | quá lớn hoặc quá nhỏ | thêm nhiều potassium vào tất cả |
| nguyên tố nuốt ánh sáng của chính mình | mẫu | quá nhỏ | pha loãng: lượng còn một nửa thì số đọc phải còn một nửa |

::: figure fig:flm-check-name {fig=a3-06-check-name-the-disturbance width=1}
Dùng cho phần tự kiểm tra: bốn trường hợp, mỗi trường hợp có một dấu hiệu.
:::

## Hỏi một đồng xu mà không làm nó hỏng {#sec:flm-coin}

Ngọn lửa và plasma cần một dung dịch. Đồng xu thì có thể hỏi theo cách khác, và nó vẫn nguyên vẹn.

Tia X đánh bật một electron ra khỏi lớp trong cùng của một nguyên tử. Tia X có hại cho sinh vật: chúng có thể làm hỏng tế bào của cơ thể [@eparadiation2026]. Vì vậy máy được đóng kín hoặc có lớp che chắn, và chỉ người được đào tạo mới làm việc với nó. Chỗ trống ở lớp trong không trống mãi. Một electron từ lớp kế tiếp rơi vào, và nguyên tử phát ra một tia X của riêng mình. Hiện tượng này có tên là *huỳnh quang tia X*.

Bạn có thể tính năng lượng của nó. Trong hydrogen, bậc từ mức 2 xuống mức 1 là $\qty{13.6}{eV} \times (1 - \tfrac14) = \qty{10.2}{eV}$, và nó tăng theo bình phương điện tích của hạt nhân (@eq:lin-one-electron). Ở lớp trong vẫn còn một electron, và nó che bớt một đơn vị điện tích. Vậy

$$ E \approx \qty{10.2}{eV} \times (Z-1)^2 . $$ {#eq:flm-moseley}

Đây là định luật Moseley (@law:nuc-moseley), viết cho năng lượng.

::: example ex:flm-coin (Nickel hay đồng?)
Nhiều đồng xu làm bằng đồng và nickel (niken). Hai nguyên tố này đứng cạnh nhau trong bảng tuần hoàn, với $Z = 28$ cho nickel và 29 cho đồng. Tia X có phân biệt được chúng không?

*Nickel:* $10{,}2 \times 27^2 = \qty{7436}{eV}$, tức 7,4 keV.

*Đồng:* $10{,}2 \times 28^2 = \qty{7997}{eV}$, tức 8,0 keV.

*So với giá trị đo.* Đó là 7,478 và 8,048 keV [@nistxray2026]. Công thức đơn giản này thấp hơn 0,6 phần trăm trong cả hai trường hợp.

*Đọc kết quả.* Hai vạch cách nhau 0,57 keV. Một đầu dò phân loại tia X theo năng lượng tách được chúng.
:::

::: figure fig:flm-coin-fig {fig=a3-06-coin-under-x-rays width=0.95}
Điều người ta dự đoán ở một hợp kim của đồng và nickel. Vị trí được tính từ @eq:flm-moseley. Độ cao và bề rộng do chúng tôi đặt ra, một mô hình.
:::

Những vạch này đến từ sâu bên trong nguyên tử. Liên kết là việc của các electron ngoài cùng, nên nickel nằm trong hợp kim hay trong muối thì cũng không khác gì. Không cần phải phá vỡ thứ gì thành nguyên tử trước.

Nhưng tia X chỉ thấy lớp vỏ. Một tia X xuất phát từ sâu trong kim loại thì bị nuốt mất trên đường ra. Đó là một cái bẫy với đồng xu. Theo quy định của Liên minh châu Âu, phần giữa của đồng một euro có ba lớp: hợp kim đồng với nickel ở phía ngoài, nickel nguyên chất ở bên trong. Vành của nó là hợp kim của đồng, kẽm và nickel [@eucoins2014].

::: figure fig:flm-skin {fig=a3-06-x-rays-see-the-skin width=0.95}
Phần giữa của một đồng xu có nhiều lớp, chỉ cắt ra trên hình vẽ. Tia từ lớp ngoài quay ra được. Tia từ lõi bị nuốt mất trên đường. Các lớp không vẽ theo tỉ lệ.
:::

Vậy câu trả lời "75 phần trăm đồng, 25 phần trăm nickel" đúng với lớp vỏ và sai với cả đồng xu. Đồng năm xu của Hoa Kỳ thì làm bằng chính hợp kim ấy từ ngoài vào trong [@usc5112]. Nhìn từ bên ngoài, hai đồng xu giống nhau, với mắt cũng như với tia X.

::: check chk:flm-wrong-atom
1. Gọi tên thứ gây rối trong từng trường hợp của @fig:flm-check-name, và nêu một phép thử cho nó.
2. Hai vạch của kẽm cho 0,50 và 0,49 mg/L, và mỗi số đọc run 0,01. Có láng giềng nào không?
3. Vạch tia X đầu tiên của kẽm, với $Z = 30$, có năng lượng bao nhiêu?
4. Vì sao dây đồng cho cùng một vạch tia X như đồng trong một thứ muối màu xanh?
:::
