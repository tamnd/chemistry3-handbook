---
title: Những hạt nhân mới đầu tiên
source: content/P10-nuclear-and-radiochemistry/10-making-nuclei/01-the-first-new-nuclei.md
source_hash: e7ef2245
translator: agent:vi-2026-12
reviewed_by: ""
---

Suốt nhiều thế kỉ, người ta cố biến nguyên tố này thành nguyên tố khác. Họ nung, trộn và hoà tan. Một ngọn lửa cho mỗi nguyên tử chưa đến một electronvôn. Thứ giữ một hạt nhân lại với nhau thì phải đếm bằng hàng triệu electronvôn. *Họ gõ đúng nhà, nhưng gõ bằng một chiếc lông vũ.*

## Lại hai phép cộng {#sec:mkn-two-sums}

Người đầu tiên vào được bên trong là Ernest Rutherford. Năm 1919, ông tường thuật điều xảy ra khi các hạt alpha bay qua khí nitrogen (nitơ): thỉnh thoảng có một hạt nhân hydrogen (hiđro) bay ra rất nhanh, tức một proton [@wikipedianuclearreaction2026]. Nó không thể đến từ hạt alpha, vì hạt alpha là helium (heli). Nó đi ra từ nitrogen.

Cái gì còn ở lại? Ông không nhìn thấy được. Nhưng hai phép cộng thì biết. Tổng số proton và tổng số khối trước và sau đều như nhau (@law:dec-two-sums):

$$ {}^{14}_{7}\mathrm{N} + {}^{4}_{2}\mathrm{He} \to {}^{17}_{8}\mathrm{O} + {}^{1}_{1}\mathrm{p} . $$ {#eq:mkn-nitrogen}

Ở dưới, $7 + 2 = 8 + 1$. Nguyên tố số 8 là oxygen (oxi). Ở trên, $14 + 4 = 17 + 1$. Vậy đó là oxygen-17, một loại oxygen hiếm và hoàn toàn không phóng xạ.

::: definition def:mkn-nuclear-reaction (Phản ứng hạt nhân) {lean="none: một định nghĩa"}
Trong một **phản ứng hạt nhân**, một hạt hoặc một hạt nhân gặp một hạt nhân, và những hạt nhân hay những hạt khác đi ra. Tổng số proton và tổng số khối trước và sau đều như nhau.
:::

Một phân rã không cần bạn đồng hành, một phản ứng hạt nhân thì cần. Cái này tự rơi, cái kia bị đẩy. Cả hai đều theo cùng hai phép cộng ấy. @fig:mkn-sums cho thấy chúng dưới dạng một cuốn sổ.

::: figure fig:mkn-sums {fig=p10-10-sums-in-a-reaction width=1}
Phản ứng năm 1919 dưới dạng một cuốn sổ. Proton là hình tròn đặc, neutron là hình tròn rỗng. Chín proton đi vào và chín đi ra. Chín neutron đi vào và chín đi ra. Chúng chỉ được xếp lại theo cách khác.
:::

Hãy so với một phương trình hoá học. Ở đó, bạn đếm số nguyên tử của mỗi nguyên tố, và không nguyên tử nào đổi tên. Ở đây, các nguyên tố thay đổi, và bạn đếm những thứ làm nên chúng.

::: example ex:mkn-lithium (Họ đã tách cái gì?)
*Câu hỏi.* Năm 1932, John Cockcroft và Ernest Walton cho các proton nhanh bay vào lithium-7 (liti). Từ mỗi cú va đi ra hai hạt cùng một loại, và không có gì khác. Đó là hạt gì?

*Hãy đoán trước.* Bảy với một là tám, và tám thì chia đôi được.

*Cách làm.* Ở trên, $7 + 1 = 8$, vậy mỗi hạt có số khối 4. Ở dưới, $3 + 1 = 4$, vậy mỗi hạt có 2 proton. Đó là helium-4: hai hạt alpha,
$$ {}^{7}_{3}\mathrm{Li} + {}^{1}_{1}\mathrm{p} \to 2\,{}^{4}_{2}\mathrm{He} . $$

*Nhìn lại.* Báo chí thời ấy viết rằng nguyên tử đã bị tách đôi. Đây là phản ứng đầu tiên mà con người dùng một cỗ máy để cho viên đạn tốc độ của nó [@wikipedianuclearreaction2026].
:::

## Lá nhôm không chịu dừng {#sec:mkn-did-not-stop}

Mọi phản ứng ấy đều xong ngay lập tức. Một hạt va vào, một hạt bay ra, thế là hết. Chuyện vẫn vậy cho đến đầu năm 1934.

Irène Joliot-Curie và Frédéric Joliot làm việc ở Paris với một nguồn hạt alpha mạnh. Họ cho các hạt rơi lên nhôm và đếm positron, những hạt nhẹ mang điện tích dương. Rồi nguồn được lấy đi. Các positron vẫn tiếp tục. Trong khoảng ba phút, số của chúng giảm còn một nửa, và trong ba phút tiếp theo lại còn một nửa nữa [@nobeljoliotcurie1935].

Một cú va không cư xử như thế. Một chiếc *đồng hồ* mới cư xử như thế (@law:clk-exponential), như ở @fig:mkn-still-clicking. Trong nhôm có một thứ mà trước đó không có, một thứ tự mình phân rã.

::: figure fig:mkn-still-clicking {fig=p10-10-still-clicking width=1}
Số đếm trong mỗi nửa phút, trước và sau khi lấy nguồn đi. Nếu positron chỉ do các cú va sinh ra thì máy đếm sẽ im ngay (nét đứt). Thực ra số đếm giảm còn một nửa sau mỗi 2,5 phút. Đường cong là một mô hình với chu kì bán rã của ngày nay, và các số đếm là tự nghĩ ra.
:::

Đó là thứ gì? Nhôm và một hạt alpha có cả thảy $13 + 2 = 15$ proton và số khối $27 + 4 = 31$. Người ta đã biết hai lối ra. Một proton rời đi, và silicon (silic) ở lại:
$$ {}^{27}_{13}\mathrm{Al} + {}^{4}_{2}\mathrm{He} \to {}^{30}_{14}\mathrm{Si} + {}^{1}_{1}\mathrm{p} . $$ {#eq:mkn-silicon}
Hoặc một neutron rời đi. Khi ấy cả 15 proton đều ở lại, và nguyên tố số 15 là phosphorus (photpho):
$$ {}^{27}_{13}\mathrm{Al} + {}^{4}_{2}\mathrm{He} \to {}^{30}_{15}\mathrm{P} + {}^{1}_{0}\mathrm{n} . $$ {#eq:mkn-phosphorus}

Silicon-30 thì bền và nằm trong mọi hạt cát. Phosphorus-30 thì không nằm ở đâu cả. Toàn bộ phosphorus của Trái Đất là phosphorus-31. Hạt nhân thiếu một neutron có quá nhiều proton, và nó sửa điều đó bằng một positron:
$$ {}^{30}_{15}\mathrm{P} \to {}^{30}_{14}\mathrm{Si} + \mathrm{e^+} + \nu . $$
Chữ $\nu$ nhỏ là một neutrino. Nó mang đi năng lượng, và không mang gì mà bạn phải đếm.

Vậy cả hai lối đều kết thúc ở cùng silicon-30. Một lối đi thẳng đến đó. Lối kia dừng chân vài phút dọc đường, và ở chỗ dừng chân, nguyên tố là *phosphorus*.

## Bằng chứng của nhà hoá học {#sec:mkn-chemists-proof}

Đến đây mới chỉ là một câu chuyện, treo trên hai phép cộng. Nó có đúng không? Hai người có một ý mà không nhà vật lí nào cần, còn nhà hoá học nào cũng thích. *Nếu nó là phosphorus, nó phải cư xử như phosphorus.*

Hãy nghĩ xem lượng ấy ít đến mức nào. Joliot nói đến chưa bằng một phần triệu của một phần tỉ gam, "nhiều nhất là vài triệu nguyên tử" [@nobeljoliot1935].

::: example ex:mkn-ten-to-the-minus-sixteen (Một phần mười của chừng ấy kêu to đến đâu?)
*Câu hỏi.* Trong $10^{-16}$ g phosphorus-30 có bao nhiêu nguyên tử, và mỗi giây có bao nhiêu nguyên tử trong đó phân rã? Chu kì bán rã là 2,50 min [@iaealivechart2026].

*Hãy đoán trước.* Một mol có $6 \times 10^{23}$ nguyên tử trong 30 g. Vậy $10^{-16}$ g hẳn vẫn là một đám đông.

*Cách làm.* Số nguyên tử là
$$ N = \frac{10^{-16}\ \mathrm{g}}{\qty{29.98}{}\ \mathrm{g/mol}} \times \qty{6.022}{} \times 10^{23}\ \mathrm{mol^{-1}} = \qty{2.0}{} \times 10^{6} . $$
Hằng số phân rã là $0{,}6931/(150\ \mathrm{s})$ = 0,00462 mỗi giây. Vậy @eq:clk-activity cho
$$ \mathcal{A} = \lambda N = \qty{0.00462}{}\ \mathrm{s^{-1}} \times \qty{2.0}{} \times 10^{6} = 9300\ \mathrm{Bq} . $$

*Nhìn lại.* Không chiếc cân nào cảm nhận được $10^{-16}$ g. Nhưng 9300 phân rã trong một giây thì làm máy đếm kêu rộn ràng. *Những nguyên tử sống ngắn thì ít mà kêu to.* Vài triệu nguyên tử là gấp vài lần lượng này, vậy hai điều Joliot nói khớp với nhau.
:::

Bây giờ đến bằng chứng (@fig:mkn-proof). Lá nhôm được hoà tan trong một acid, và một chất khí bay lên: hydrogen. Nếu độ phóng xạ thuộc về nhôm, nó phải ở lại trong chất lỏng cùng với phần nhôm còn lại. Nó không ở lại. Nó đi cùng chất khí [@nobeljoliot1935]. Phosphorus có thể đi với hydrogen thành một chất khí, còn nhôm thì không.

Họ có khoảng sáu phút cho tất cả việc ấy. Sau sáu phút, 19 phần trăm phosphorus-30 còn lại. Đây là công việc của một phòng thí nghiệm phóng xạ, do những người đã nhiều năm làm việc với các nguồn như thế.

::: figure fig:mkn-proof {fig=p10-10-a-chemists-proof width=1}
Ý tưởng của bằng chứng. Nhôm ở lại trong chất lỏng. Độ phóng xạ đi cùng chất khí. Vậy thứ phóng xạ không phải là nhôm.
:::

::: check chk:mkn-new-or-dirty
"Có lẽ ngay từ đầu trong nhôm đã có một lượng vết của thứ gì đó phóng xạ." Ở @fig:mkn-check-dirty, bạn thấy bốn phát hiện.

1. Những phát hiện nào chống lại ý này?
2. Phát hiện nào cho bạn biết rằng nguyên tố mới là phosphorus hoặc một thứ giống nó, chứ không chỉ là "không phải nhôm"?
3. Bạn sẽ hỏi đến phát hiện nào trước tiên, và vì sao?
:::

::: figure fig:mkn-check-dirty {fig=p10-10-check-new-or-dirty width=1}
Dùng cho @chk:mkn-new-or-dirty. Bốn phát hiện và ba ý. Các dấu là để bạn tự đánh.
:::

## Những gì đến sau đó {#sec:mkn-fifty}

Hai người gọi các hạt nhân mới của mình là radio-phosphorus, radio-nitrogen và radio-nhôm. Tháng 12 năm sau, họ đứng ở Stockholm. Đến lúc ấy, những người khác đã dùng proton, hạt deuteron và neutron, và Joliot đếm được hơn năm mươi nuclit phóng xạ mới. Như vậy là nhiều hơn số mà người ta từng tìm thấy trong vỏ Trái Đất [@nobeljoliot1935].

Có hai con số đã thay đổi, và phải nói ra ở đây. Bài diễn thuyết năm 1935 cho chu kì bán rã ba phút với phosphorus, và mười một phút với nitrogen làm từ boron (bo) [@nobeljoliotcurie1935]. Giá trị ngày nay là 2,50 và 9,96 phút [@iaealivechart2026]. Không ai gian dối cả. Một chu kì bán rã đọc ra từ các tiếng lách tách thì đi kèm một độ không chắc (@def:sur-counting-statistics).

::: misconception mis:mkn-whatever-is-hit (Cái gì bị bắn trúng cũng thành phóng xạ)
*Vì sao người ta nghĩ vậy.* Những ví dụ nổi tiếng đều phóng xạ, và chữ "bức xạ" nghe như một thứ dính lại.

*Sai ở đâu* (@sec:mkn-two-sums). Một phản ứng tạo ra *một* hạt nhân nào đó. Hạt nhân ấy có thể bền. Oxygen-17 năm 1919, hai hạt nhân helium năm 1932 và silicon-30 năm 1934 đều bền. Và phần lớn bức xạ chẳng gây ra phản ứng hạt nhân nào: nó xê dịch các electron, và chúng lại trở về.

*Một phép thử.* Viết hai phép cộng, rồi tra hạt nhân mới. Nếu nó bền thì không có gì kêu tiếp.
:::
