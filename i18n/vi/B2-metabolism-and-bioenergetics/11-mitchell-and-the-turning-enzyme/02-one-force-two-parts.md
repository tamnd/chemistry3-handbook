---
title: Một lực đẩy, hai phần
source: content/B2-metabolism-and-bioenergetics/11-mitchell-and-the-turning-enzyme/02-one-force-two-parts.md
source_hash: 300e6e0a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai lí do để trở về {#sec:mtc-two-reasons}

Một H⁺ đứng ở bên ngoài. Vì sao nó lại muốn vào? Nó có hai lí do, và hai lí do ấy khác loại nhau.

*Đám đông.* Ở bên ngoài, mỗi lít có nhiều H⁺ hơn ở bên trong. Đó là một độ chênh pH.

*Điện tích.* H⁺ mang điện dương. Chuỗi đã chở điện tích dương ra ngoài, nên bên trong mang điện âm. Đó là một điện áp.

Hai thứ này có vẻ khó cộng. Một thứ là một số không có đơn vị, thứ kia tính bằng vôn. Cộng một đám đông với một điện áp thế nào đây? Cũng như cộng hai hoá đơn tính bằng hai thứ tiền. Bạn hỏi mỗi hoá đơn *đáng giá* bao nhiêu.

:::: remark rem:mtc-electrochemical (Nhìn lại P7)
Một hạt vi mô mang điện có một phần hoá học và một phần điện, và cái đáng kể là tổng của chúng. Với H⁺ ở một nơi có điện thế $\varphi$, tổng ấy là $\tilde\mu = \mu + F\varphi$ (@def:sit-electrochemical-potential). Nếu bức tường có một lối thông, H⁺ đi về phía có $\tilde\mu$ thấp hơn. Hôm nay bạn chỉ cần chừng ấy của P7.
::::

::: definition def:mtc-proton-motive-force (Lực đẩy proton) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Lực đẩy proton** $\Delta p$ là hiệu thế điện hoá của H⁺ giữa hai phía của một bức tường, chia cho hằng số Faraday:
$$ \Delta p = \frac{\tilde\mu_\text{ngoài} - \tilde\mu_\text{trong}}{F} . $$
Đó là một điện áp. Nó dương khi H⁺ bị đẩy *vào trong*. Một mol H⁺ đi vào làm được một công nhiều nhất là $F\Delta p$.
:::

## Đặt lên cùng một trục {#sec:mtc-one-axis}

::: derivation der:mtc-energy-of-a-proton (Đám đông và điện áp trong một con số) {lean="none: tính đại số với thế điện hoá của P7"}
Phần hoá học của một ion trong nước là $\mu = \mu^{\circ} + RT \ln [\ce{H+}]$. pH là một logarit cơ số mười, nên $\ln [\ce{H+}] = -2{,}303\,\mathrm{pH}$. Do đó

$$ \tilde\mu = \mu^{\circ} - \qty{2.303}{}\,RT\,\mathrm{pH} + F\varphi . $$

Lấy bên ngoài trừ bên trong. $\mu^{\circ}$ như nhau ở hai phía nước nên mất đi:

$$ \tilde\mu_\text{ngoài} - \tilde\mu_\text{trong} = F(\varphi_\text{ngoài} - \varphi_\text{trong}) + \qty{2.303}{}\,RT\,(\mathrm{pH}_\text{trong} - \mathrm{pH}_\text{ngoài}) . $$

Chia cho $F$. Viết $|\Delta\psi|$ cho điện áp, với bên trong âm, và $\Delta\mathrm{pH}$ cho pH bên trong trừ pH bên ngoài.
:::

Cái thu được là câu quan trọng nhất của chương này:

$$ \Delta p = |\Delta\psi| + \frac{\qty{2.303}{}\,RT}{F}\,\Delta\mathrm{pH} . $$ {#eq:mtc-size}

Hệ số đứng trước pH là tỉ giá quy đổi. Ở 37 °C, nó là 61,5 mV, và ở 25 °C là 59,2 mV. *Một đơn vị pH đáng giá khoảng 60 mV.* Nếu chỉ giữ một con số từ trang này, hãy giữ con số ấy.

::: example ex:mtc-size (Các proton đẩy mạnh chừng nào?)
Một ti thể đang làm việc có 150 mV giữa hai mặt của bức tường trong, với bên trong âm. pH ở bên ngoài là 7,3 và ở bên trong là 7,8. Lực đẩy lớn chừng nào, và một mol H⁺ đáng giá bao nhiêu? Lấy 37 °C.

*Ước lượng.* Nửa đơn vị pH đáng giá khoảng 30 mV. Vậy câu trả lời phải ở gần 180 mV.

*Lời giải.* $\Delta p = 150 + 61{,}5 \times 0{,}5 = 181$ mV. Tính ra năng lượng, đó là

$$ F\Delta p = \qty{96.485}{} \times \qty{0.1808}{} = \qty{17.4}{}\ \text{kJ/mol} . $$

*Kiểm tra.* Hãy tính theo cách thứ hai, không dùng vôn. Đám đông ở bên ngoài lớn gấp $10^{0{,}5} = 3{,}16$ lần, và $RT\ln 3{,}16 = 2{,}579 \times 1{,}151 = 2{,}97$ kJ/mol. Điện tích đáng giá $96{,}485 \times 0{,}150 = 14{,}47$ kJ/mol. Tổng là 17,4 kJ/mol.
:::

Đây rồi, con số 17,4 mà ở Chương 10 bạn đã phải tin là đúng. Số 150 mV và nửa đơn vị là những giá trị tròn do chúng tôi chọn, và chúng không ra từ cùng một phép đo. Chúng nằm đúng chỗ. Một bài viết tổng quát cho riêng điện áp là 170 mV, và nó tính với lực đẩy 173,5 mV cho một con vật [@wikipediachemiosmosis2026].

::: figure fig:mtc-one-force {fig=b2-11-one-force-two-parts width=1 interactive=mix-the-two-parts}
Hai phần trên cùng một trục, cho một ti thể, cho bồn acid và cho một chiếc lá dưới ánh sáng. Các con số của chiếc lá là một mô hình. Trên trang web, bạn tự dời điện áp và hai giá trị pH, và giá trị của một mol H⁺ thay đổi theo.
:::

Hãy nhìn ba thanh của @fig:mtc-one-force. Ở ti thể, phần lớn sức đẩy là *điện áp*. Ở bồn acid, tất cả là pH. Ở chiếc lá dưới ánh sáng, phần lớn là pH, vì các ion khác di chuyển và lấy mất điện áp [@wikipediachemiosmosis2026]. Bánh xe trong tường không hỏi han gì. Nó nhận cái tổng.

Trong một tế bào thật, người ta còn thấy được hai phần ấy bù cho nhau. Một nhóm đã so sánh hai dòng tế bào chuột. Ở một dòng, điện áp *cao hơn*, còn độ chênh pH thì *nhỏ hơn*. Tổng thì như nhau ở cả hai [@tyrakis2017].

::: example ex:mtc-acid-bath (Bồn acid tính bằng con số)
Bên trong các bọng có pH 4, và nước bên ngoài có pH 8. Chúng tôi lấy 25 °C và không có điện áp. Một mol H⁺ đáng giá bao nhiêu?

*Lời giải.* Bốn đơn vị pH, mỗi đơn vị 59,2 mV, là 237 mV. Đó là $96{,}485 \times 0{,}2366 = 22{,}8$ kJ/mol.

*Kiểm tra.* Đám đông ở bên trong lớn gấp $10^4$ lần, và $RT \ln 10^4 = 2{,}479 \times 9{,}21 = 22{,}8$ kJ/mol.

*Hãy nhìn kết quả.* Số này *lớn hơn* ở một ti thể đang làm việc. Cái bồn không phải là một bản bắt chước yếu ớt. Nó đẩy mạnh hơn cả thứ thật.
:::

Bạn có để ý là hai phía đã đổi chỗ không? Ở cái bồn, acid nằm *bên trong* bọng, và H⁺ đi ra. Ở chiếc lá cũng thế. Bánh xe quay theo hướng của sức đẩy, và nó được lắp vào tường với cái đầu ở phía mà H⁺ đi tới.

## Năm mươi nghìn là đủ {#sec:mtc-few-make-much}

Chuỗi phải bơm bao nhiêu H⁺ thì mới tạo ra một điện áp như thế? Hãy viết ra một lời đoán. Rồi chúng ta đếm.

::: example ex:mtc-few-protons (Bao nhiêu proton làm ra điện áp?)
Một ti thể nhỏ có bức tường trong rộng 5 µm² bao quanh 0,5 µm³ nước. Một bức tường lipid nhận khoảng 1 µC cho mỗi xentimét vuông và mỗi vôn [@bionumberscharge2026]. Bao nhiêu điện tích làm ra 160 mV? Và ở pH 7,8 có bao nhiêu H⁺ tự do ở bên trong?

*Lời giải.* 5 µm² là $5 \times 10^{-8}$ cm². Điện lượng là $10^{-6} \times 5 \times 10^{-8} \times 0{,}16 = 8{,}0 \times 10^{-15}$ C. Một H⁺ có $1{,}60 \times 10^{-19}$ C, vậy đó là $5 \times 10^{4}$ điện tích.

Ở pH 7,8, một lít có $1{,}6 \times 10^{-8}$ mol H⁺ tự do. Trong $0{,}5 \times 10^{-15}$ L có $7{,}9 \times 10^{-24}$ mol, tức là khoảng 5 ion.

*Kiểm tra.* Đơn vị: µC/cm²·V nhân cm² nhân V là µC. Còn năm ion trong một ti thể thì sao? Ở pH 7, cả một µm³ nước có 60. Ở pH 7,8, đám đông chỉ còn một phần sáu, và căn phòng rộng bằng một nửa. Còn lại năm.
:::

::: figure fig:mtc-few-make-much {fig=b2-11-few-make-much width=1}
Một cái bọng nhỏ và các điện tích của nó. Thêm năm mươi nghìn H⁺ ở một phía là đủ cả điện áp. Trong nước ở bên trong, lúc này chỉ có năm H⁺ tự do.
:::

Năm H⁺ tự do! Vậy 50 000 kia ở đâu ra? Từ các *hệ đệm* và từ chính nước. Gần như H⁺ nào ở bên trong cũng ngồi trên một phosphate, một nhóm acid hay một protein nào đó. Khi một H⁺ tự do bị bơm đi, một H⁺ khác được thả ra. "H⁺ tự do" là một bức ảnh chụp nhanh, và cái kho đằng sau nó thì lớn.

Bây giờ bạn thấy được vì sao ở ti thể điện áp làm phần lớn công việc. Điện áp chỉ cần ít điện tích. Còn muốn dời pH, chuỗi phải chở đi tất cả số H⁺ mà các hệ đệm trả lại. *Vôn thì rẻ, còn pH thì đắt.* Chỉ khi các ion khác chạy cùng và lấy mất điện áp thì một độ chênh pH lớn mới dựng lên được.

## Một điện trường mà không khí không chịu nổi {#sec:mtc-field}

::: example ex:mtc-field (Trong đó mạnh chừng nào?)
160 mV nghe như chẳng là gì. Một cục pin nhỏ có gấp mười lần. Nhưng bức tường dày bao nhiêu?

*Lời giải.* Khoảng 5 nm. Điện trường là điện áp chia cho khoảng cách:
$$ \frac{\qty{0.160}{}\ \mathrm{V}}{5 \times 10^{-9}\ \mathrm{m}} = \qty{3.2}{} \times 10^{7}\ \mathrm{V/m} . $$

*Kiểm tra.* Đó là 32 triệu vôn cho một mét. Không khí bị đánh thủng ở khoảng 3 triệu vôn cho một mét, và khi ấy một tia lửa phóng qua [@wikipediadielectric2026]. Bức tường trong bạn chịu được gấp mười lần.
:::

::: figure fig:mtc-field {fig=b2-11-field-in-a-thin-wall width=1}
Điện áp của một bức tường dày 5 nm, bên cạnh điện áp mà không khí chịu được trên cùng khoảng cách ấy.
:::

Lớp dầu của bức tường chịu được. Nhưng một protein ở trong một điện trường như thế thì cảm thấy nó. Một điện tích ở giữa tường bị đẩy bằng một lực mà không điện tích nào trong cốc nước biết đến. Hãy nhớ điều này cho mục sau, nơi một cỗ máy có các điện tích *ở giữa*.

## Một thì không đủ {#sec:mtc-one-not-enough}

Một mol H⁺ đáng giá 17,4 kJ, và một mol ATP tốn khoảng 50 kJ. Vậy một H⁺ không làm ra được một ATP. Hai cũng không, vì 34,8 còn quá ít. Ba thì vừa đủ, với 52.

Đến đây nhà hoá học bí. Ba H⁺ sẽ phải đến đúng cùng một lúc và *cùng nhau* đẩy ra một ATP. Có mấy khi ba hạt vi mô gặp nhau ở cùng một chỗ, cùng một lúc? Cần một cỗ máy nhận từng hạt một và *để dành*. Người lên dây cót đồng hồ làm đúng như thế. Ở đây, cái gì là lò xo?

::: check chk:mtc-force
@fig:mtc-check-force có ba tế bào tự đặt ra, với điện áp và hai giá trị pH của chúng, ở 37 °C.

1. Tế bào nào có lực đẩy lớn nhất?
2. Tế bào nào lấy phần lớn nhất của lực đẩy từ pH?
3. Ở một trong ba tế bào, pH làm việc *ngược lại* điện áp. Đó là tế bào nào, và ở đó một H⁺ sẽ đi hướng nào?
:::

::: figure fig:mtc-check-force {fig=b2-11-check-force width=1}
Dành cho @chk:mtc-force. Điện áp cho với bên trong âm.
:::
