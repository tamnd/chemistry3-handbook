---
title: Lời giải
source: content/Q2-computational-chemistry/08-water-around-it/solutions.md
source_hash: "d6f8c5ea"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:a-charged-ball
1. Các phần là 47 phần trăm cho hexane (1,9), 84 cho acetic acid (6,2), 96 cho ethanol (24,3) và 99 cho nước (78,4).
2. Ethanol và nước. Hai thanh khác nhau 3 phần trăm độ dài của chúng.
3. Gấp bốn lần, vì trong công thức điện tích đứng dưới dạng bình phương.
4. "Một nửa đến từ 181 pm đầu tiên quanh ion, và chỉ một phần mười đến từ chỗ xa hơn 1,8 nm." Phần đến từ chỗ xa hơn $R$ là $r/R$.
:::

::: answer chk:a-hole-in-a-smooth-sea
1. A và C thuộc về phần điện. B, D và E thuộc về phần lớp đầu. F không thuộc phần nào: nó là sự đổi trạng thái chuẩn.
2. Bằng không với ethanol, vì cả phân tử không có điện tích. Quanh một ion sodium, nó là $-(1 - 1/78{,}4) = -0{,}987$ điện tích nguyên tố.
3. Một nửa lực hút, −32 kJ/mol. Nửa kia đã tiêu để tạo ra phần đáp lại của thành.
4. Cả hai cần một lỗ hổng, và lực hút ở khoảng cách ngắn không trả đủ cho nó. Điều này nằm trong phần lớp đầu.
5. Với $\varepsilon_\mathrm{r} = 1$, phần điện bằng không. Vậy tổng hầu như không đổi với những phân tử vốn có phần điện nhỏ, như methane và butane.
:::

::: answer chk:ten-molecules-in-water
1. Propane và hexane không có đối tác, butan-2-one chỉ nhận liên kết hydrogen ở một phía, còn propan-1-ol vừa nhận vừa cho. Alcohol đáng tin ít nhất: cả hai alcohol trong bảng đều ra cao quá 6,7 kJ/mol.
2. Không ai sai. Bảng kia bắt đầu với khí ở 1 bar: $-20{,}9 + 7{,}96 = -13{,}0$. Cái sai là chữ "solvate hoá" không kèm trạng thái chuẩn.
3. Cùng một nồng độ trong nước và trong không khí.
4. Hiệu số giữa các alcohol. Bốn sai số chỉ khác nhau 2 kJ/mol, nên một hiệu số đúng đến cỡ ấy. Bạn cũng có thể trừ sai số trung bình 6 cho một alcohol thứ năm, và nói rõ là bạn đã làm thế.
:::

::: answer chk:water-by-the-piece
1. *Xếp thứ tự sáu alcohol:* môi trường trơn, vì sai số như nhau với mọi chất. *Hai acid giống nhau:* môi trường trơn, và lấy hiệu số. *Một ion fluoride:* vài phân tử, vì có nhiều điện tích trong một chỗ nhỏ. *Tính trung bình, nước đứng quanh một ion ra sao:* hộp đầy, vì câu hỏi đòi một trung bình. *Một proton đi qua một phân tử nước:* một phân tử, vì chính phân tử này tham gia.
2. Điện tích vẫn thế, còn quả cầu lớn hơn. Phần lợi đi theo $1/r$.
3. Phép tính. Ion không biết chúng ta coi bao nhiêu phân tử là một phần của nó. Vậy mọi thay đổi dọc theo đường ấy là sai số của phương pháp.
4. Hơi có nồng độ thấp hơn 1 mol/L 780 lần, nên cần $RT\ln(1/0{,}00128) = \qty{16.5}{kJ/mol}$ để đưa một phân tử từ chất lỏng vào một chất khí 1 mol/L. Kết quả của cậu ấy thấp quá 16,5 kJ/mol cho mỗi phân tử, và 99 cho sáu phân tử.
:::

::: answer chk:the-slow-reaction
1. Phản ứng thứ nhất nhanh hơn, vì điện tích hiện ra trên đường lên. Phản ứng thứ hai chậm hơn, vì một điện tích trải ra trên hai đầu. Phản ứng thứ ba cũng chậm hơn, và chậm hơn nhiều hơn: hai điện tích biến đi, mà lúc đầu nước giữ cả hai.
2. Trong pha khí, lực đẩy tốn 75 kJ/mol. Trong nước hầu như không còn gì của nó, và điều đó được tính là phần lợi. Dù vậy, ngọn đèo vẫn được lợi ít hơn một ion đứng riêng.
3. "Bạn đã tìm hình dạng trong nước chưa?" Ở một hình dạng thuộc về pha khí, dạng có hai điện tích có thể ra cao quá nhiều.
4. Có. Mỗi thanh nói câu trả lời dịch đi bao nhiêu nếu *chính* chương trình ấy chạy lại. Hai chương trình có hai phương pháp khác nhau, và không lần chạy nào của một chương trình cho thấy được sai số của phương pháp của nó.
:::

## Những bước đầu tiên

::: solution exr:sur-double-charge
*(a)* $68\,580/100 = 686$, vậy −686 kJ/mol.

*(b)* Gấp bốn lần, −2743 kJ/mol.

*(c)* Một phần tư bán kính, 25 pm. Không ion nào nhỏ như thế, trừ một proton trần.

*(d)* Hai quả cầu được lợi $2 \times 686 = 1372$, còn một ion được 2743. Trong một quả cầu mang hai điện tích, mỗi phần của điện tích thứ hai còn gặp trọn điện tích thứ nhất, nên có nhiều rắc rối hơn để lấy đi.
:::

::: solution exr:sur-good-enough-liquid
*(a)* $1 - 1/\varepsilon_\mathrm{r} = 0{,}95$ cho $\varepsilon_\mathrm{r} = 20$.

*(b)* Chỉ ethanol, với 95,9 phần trăm. Hexane có 47 và acetic acid có 84.

*(c)* Dấu ngoặc đi từ 0,9588 đến 0,9872, và $383{,}8 \times 0{,}0284 = \qty{10.9}{kJ/mol}$. Đó là một thừa số $\mathrm{e}^{10{,}9/2{,}479} = 81$.

*(d)* Không. Ba phần trăm của một con số lớn vẫn là một thừa số 81. Và quả cầu không biết rằng ethanol chỉ có một nguyên tử hydrogen để cho, còn hai nguyên tử carbon thì chiếm chỗ. Trong cốc, chỗ khác nhau còn lớn hơn.
:::

::: solution exr:sur-no-dipole
*(a)* Không. Moment lưỡng cực là một con số cho cả phân tử. Còn thành thì đáp lại từng chỗ một, như (b) cho thấy, và mỗi lần đáp lại đều hạ năng lượng xuống.

*(b)* Ở phía trên và phía dưới vòng, phân tử âm, nên ở đó thành dương. Ở rìa thì ngược lại.

*(c)* Bằng không. Cả phân tử benzene không có điện tích.

*(d)* Một phần điện khác không. Các nguyên tử oxygen hơi âm, nguyên tử carbon thì dương, và mỗi nguyên tử đứng trước mẩu thành của riêng mình. *Tổng* của hai lưỡng cực liên kết bằng không, nhưng thành đáp lại từng chỗ một.
:::

::: solution exr:sur-standard-state
*(a)* $8{,}4 + 7{,}96 = 16{,}3$. Chất khí bắt đầu ở 1 bar, và trước hết nó bị nén lại (@eq:sur-bar).

*(b)* Từ 1 mol/L đến 55,3 mol/L tốn thêm $RT\ln 55{,}3 = \qty{9.95}{kJ/mol}$, và $16{,}3 + 9{,}95 = 26{,}3$.

*(c)* +1,9, −6,0 và −16,0 kJ/mol. Chương trình để phân tử đứng yên trong pha khí và trong môi trường, nên nó thuộc về 1 mol/L ở cả hai bên. Chỉ hiệu số thứ nhất là một sai số.
:::

## Hai ý tưởng, hoặc một đồ thị

::: solution exr:sur-two-layers
*(a)* Ví dụ: "Tôi đưa điện tích đến theo từng phần nhỏ. Phần đầu gặp một quả cầu trống và phần cuối gặp một quả cầu đầy. Tính trung bình, một phần gặp một nửa điện tích, nên công cũng bằng một nửa."

*(b)* Một quả cầu có bán kính $R$ và cùng điện tích thì có cùng trường ở phía ngoài $R$. Phần lợi của nó là phần của không gian ở xa hơn $R$, và @eq:sur-born với $R$ nhỏ đi theo tỉ số $r/R$.

*(c)* Không gian ở xa hơn $R$ cho $(1 - 1/\varepsilon_2)/R$, theo (b). Lớp ấy cho điều mà một môi trường có $\varepsilon_1$ sẽ cho từ $r$ trở đi, bớt đi điều nó sẽ cho từ $R$ trở đi: $(1 - 1/\varepsilon_1)(1/r - 1/R)$. Cả hai có cùng thừa số đứng trước.

*(d)* Với $694{,}7 \times 100$ đứng trước:
$$ \qty{694.7}{} \times \left[\qty{0.80}{} \times (\qty{0.5525}{} - \qty{0.2762}{}) + \qty{0.987}{} \times \qty{0.2762}{}\right] = \qty{343}{kJ/mol}. $$
Phần lợi là −343 kJ/mol, nằm trong khoảng của các giá trị đã công bố, còn quả cầu đơn giản có −379.

*(e)* Bán kính. Với hai con số tự do, bạn bắn trúng được bất cứ đích nào, nên sự khớp ở (d) chỉ cho thấy rằng một lớp đầu tiên cứng hơn đẩy kết quả về đúng hướng.
:::

::: solution exr:sur-radius-from-value
*(a)* Fluoride: $68\,580/500{,}8 = 137$ pm và $68\,580/464{,}8 = 148$ pm. Chloride: 184 và 202 pm.

*(b)* Bộ thứ nhất. Nó cần thêm 4 và 3 pm so với tinh thể, còn bộ thứ hai cần thêm 15 và 21.

*(c)* Không. Quả cầu là một mô hình thô, và bán kính trong tinh thể cũng là một lựa chọn. Nếu bạn chọn những số liệu hợp với mô hình của mình, bạn không còn thử được mô hình bằng chúng nữa.

*(d)* Một thay đổi nhỏ của bán kính làm phần lợi thay đổi $68\,580\,\Delta r/r^2$. Với $r = 192$ pm và 4 kJ/mol, bạn được $\Delta r = 4 \times 192^2/68\,580 = \qty{2.2}{pm}$. Đó là 2 phần trăm của một liên kết $\ce{C-H}$. Không ai nói được một lỗ hổng kết thúc ở đâu đến mức 2 pm.
:::

::: solution exr:sur-error-of-k
Các tác giả của mô hình nổi tiếng nhất cho 2,5 đến 4 kJ/mol với các phân tử nhỏ trung hoà.

*(a)* $\mathrm{e}^{15{,}9/2{,}479} = 610$, và 4 kJ/mol là một thừa số 5,0. Vậy tỉ số nằm giữa 120 và 3100.

*(b)* $2{,}479 \times \ln 1{,}5 = \qty{1.0}{kJ/mol}$. Không môi trường trơn nào tốt đến thế.

*(c)* Tính cả ketone nhỏ hơn. Lấy giá trị đo của ketone nhỏ hơn rồi cộng hiệu số *tính ra*. Sai số chung triệt tiêu.

*(d)* Điều đó phụ thuộc vào việc hai sai số có giống nhau không. Cùng một phân tử đứng ở cả hai bên, nên một phần sai số có thể triệt tiêu. Nhưng nước và dầu khác nhau nhiều nhất ở lớp đầu tiên, phần được khớp, và ở đó các sai số không nhất thiết đi cùng một chiều.
:::

::: solution exr:sur-two-forms
*(a)* $\mathrm{e}^{-30{,}4/2{,}479} = 4{,}7\times10^{-6}$. Khoảng một phân tử trong 210 000.

*(b)* Cậu ấy lệch 8,4 kJ/mol, và $\mathrm{e}^{8{,}4/2{,}479} = 30$. Phần của cậu ấy lớn quá 30 lần. Một sai số 8 kJ/mol nằm giữa thanh sai số của một phân tử trung hoà (2,5 đến 4) và của một ion (17). Điều này không lạ, vì cả phân tử thì trung hoà mà lại có hai chỗ mang trọn một điện tích.

*(c)* Nhiều hơn $80 + 30{,}4 = \qty{110.4}{kJ/mol}$.

*(d)* Chương trình đã làm đúng điều được bảo. Nó đi theo độ dốc, và độ dốc dẫn đến dạng kia. Vậy ở hình dạng mà cậu ấy bắt đầu, trong pha khí không có thung lũng nào cho hai điện tích. Điều này không chứng tỏ rằng chẳng ở đâu có một thung lũng như thế. Muốn vậy cậu ấy phải tìm thêm nhiều hình dạng.
:::

::: solution exr:sur-three-or-smooth
*(a)* Bạn thấy nước trong. Không gì trong cốc cho thấy một điện tích. Bạn phải cắm hai sợi dây dẫn vào và đo một dòng điện.

*(b)* Mỗi phân tử nước chĩa một nguyên tử hydrogen về một nguyên tử oxygen của ion. Nguyên tử oxygen của chính nó quay đi, về phía phân tử nước kế tiếp.

*(c)* Chỉ còn ion và nét vẽ lỗ hổng của nó. Nước là một màu xám đều, và phần đáp lại của nó nằm trên thành dưới dạng điện tích dương, phần lớn ở trước hai nguyên tử oxygen.

*(d)* $\Delta G = -68\,580/r$. Không có bán kính nào là duy nhất đúng: một ion có hai đầu và một nhóm methyl thì không phải là quả cầu. Công thức làm mất chỗ của điện tích và hướng của các liên kết hydrogen.

*(e)* Với hiệu số giữa hai acid giống nhau, môi trường trơn là đủ. Với chính ion ấy thì cần vài phân tử. Một lí do bạn viết ra được trước khi bắt đầu: mỗi nguyên tử oxygen nhận được hai liên kết hydrogen trong mặt phẳng của nhóm, vậy bốn phân tử.
:::

::: solution exr:sur-methods-paragraph
*(a)* Mô hình nào? Dung môi nào, hay hằng số điện môi nào? Dung môi có mặt khi tìm hình dạng, hay chỉ cho một năng lượng ở cuối? Có làm gì cho lớp đầu tiên không, và có phân tử nước nào được đặt riêng không?

*(b)* Pha khí cho các hình dạng: trong pha khí, một anion và chất phản ứng với nó có thể ngồi cạnh nhau theo một cách không tồn tại trong nước. Và 6-31G\* không có hàm rộng cho các electron ngoài lỏng lẻo của một anion (Chương 2).

*(c)* Đoạn văn không nói. Phần tự do mất đi khi hai chất gặp nhau, và việc đổi từ 1 bar sang 1 mol/L với 7,96 kJ/mol, đều lớn hơn chỗ khác nhau 2,4 kJ/mol được khen. (Đưa hai chất đến một ngọn đèo trong khí ở 1 bar và ở 1 mol/L khác nhau một bước 7,96.)

*(d)* Ví dụ: "Với phản ứng này, giá trị tính ra khớp với giá trị đo. Chúng tôi chưa kiểm tra xem sai số của năng lượng trong pha khí và sai số của mô hình dung môi có triệt tiêu nhau không."
:::

## Ba sao

::: hint exr:sur-two-ions-meet
Với (b), trước hết hãy đặt hai ion vào chất lỏng ở xa nhau, rồi để chúng đến với nhau ở đó. Với (e), hãy nghĩ xem môi trường trơn không có gì ở giữa hai quả cầu.
:::

::: solution exr:sur-two-ions-meet
*(a)* $-1389{,}4 \times 100/500 = \qty{-277.9}{kJ/mol}$ trong khoảng không, −138,9 ở $\varepsilon_\mathrm{r} = 2$, và −3,5 trong nước.

*(b)* Bước thứ nhất: hai quả cầu đi vào chất lỏng, mỗi quả với $-\tfrac12 (1 - 1/\varepsilon_\mathrm{r})\,N_\mathrm{A}e^2/(4\pi\varepsilon_0 r)$. Hai lần một nửa là một. Bước thứ hai: chúng đến với nhau trong chất lỏng, theo định luật Coulomb với $\varepsilon_\mathrm{r}$. Với ba môi trường: −277,9, $-347{,}3 - 138{,}9 = -486{,}3$, và $-685{,}8 - 3{,}5 = -689{,}4$ kJ/mol.

*(c)* $-689{,}4 + 277{,}9 = \qty{-411.5}{kJ/mol}$. Hai ion đứng riêng được lợi 685,8. Cặp được lợi ít hơn, vì hai điện tích của nó đã làm giúp nhau một phần công việc: nhìn từ xa, chúng gần như chẳng là gì.

*(d)* Trong nước. Kéo hai ion rời nhau từ 500 pm tốn 3,5 kJ/mol ở đó và 138,9 trong chất lỏng béo. Vì vậy muối tách rời trong nước và ở lại với nhau trong dầu.

*(e)* Nó không nói gì. Đường cong thì trơn và không có bậc nào ở khoảng cách vừa đủ một phân tử nước giữa hai ion. Trong nước thật có hai khoảng cách được ưu tiên: chạm nhau, và cặp có một phân tử ở giữa. Môi trường trơn không có phân tử nào để đặt vào đó.
:::

::: hint exr:sur-charge-is-born
Hãy dùng bình phương của điện tích cho mỗi quả cầu, và đừng quên rằng hai điện tích thấy nhau. Chúng cách nhau 400 pm. Trong khoảng không, mỗi quả cầu có $694{,}7 \times 100/200$ cho một điện tích trọn vẹn.
:::

::: solution exr:sur-charge-is-born
*(a)* Nhanh hơn. Lúc đầu không có điện tích nào, và trên ngọn đèo có hai.

*(b)* Hai quả cầu chạm nhau. Ở quả âm, các phân tử nước chĩa một nguyên tử hydrogen vào trong, còn ở quả dương thì chĩa nguyên tử oxygen.

*(c)* Trong khoảng không, mỗi quả cầu có $0{,}64 \times 347{,}3$, và có hai quả. Hai điện tích trái dấu hạ số này xuống $0{,}64 \times 1389{,}4 \times 100/400 = 0{,}64 \times 347{,}3$. Còn lại $0{,}64 \times 347{,}3 = \qty{222.3}{kJ/mol}$, và chất lỏng trả lại phần $1 - 1/\varepsilon_\mathrm{r}$ của nó.

*(d)* 213,1 kJ/mol trong ethanol và 219,5 trong nước. Trong nước, ngọn đèo thấp hơn 6,3 kJ/mol, và đó là một thừa số $\mathrm{e}^{6{,}3/2{,}479} = 13$.

*(e)* Một phần năm. Phần còn lại, 25 kJ/mol, là điều hai chất lỏng làm ngoài một phần đáp lại trơn: các liên kết hydrogen đến ion đang ra đi, và ở đây nước có nhiều để cho hơn ethanol (@sec:sur-hydrogen-bond-lost). Một điện tích lớn hơn trên ngọn đèo sẽ giúp được một chút. Với hai điện tích trọn vẹn ở xa nhau, quả cầu cho nhiều nhất là 20 kJ/mol.
:::

::: hint exr:sur-first-layer
Thể tích của một quả cầu là $\tfrac43\pi r^3$. Hãy tính bằng nm.
:::

::: solution exr:sur-first-layer
*(a)* $\tfrac43\pi\,(0{,}362^3 - 0{,}181^3) = \qty{0.174}{nm^3}$, và $0{,}174/0{,}030 = 5{,}8$. Khoảng sáu phân tử.

*(b)* $189/5{,}8 = \qty{33}{kJ/mol}$.

*(c)* Sáu phân tử đẩy nhau ra, vì tất cả đều quay cùng một phía vào trong. Và mỗi phân tử đã bỏ đi những liên kết hydrogen với hàng xóm của nó trong chất lỏng, còn phân tử trong pha khí thì không có gì để bỏ.

*(d)* 0,128 nm³ và 4,3 phân tử, hoặc 0,227 nm³ và 7,6. Vậy con số này phụ thuộc vào chỗ bạn vẽ đường biên. "Khoảng sáu" là tất cả những gì nói được, và bài báo nào cho một con số cũng phải cho cả khoảng cách của nó.

*(e)* Ví dụ: "Lớp trả một nửa năng lượng chứa khoảng sáu phân tử, và sáu vật có mặt trước mặt sau thì không phải là một môi trường trơn."
:::

::: hint exr:sur-same-on-both-sides
Sai số là giá trị tính ra trừ giá trị đo. Sai số của một hiệu số là hiệu của các sai số.
:::

::: solution exr:sur-same-on-both-sides
*(a)* +2,6, +6,7, +6,2 và +5,8 kJ/mol.

*(b)* Đo được $-18{,}4 + 20{,}9 = 2{,}5$, tính ra $-12{,}6 + 14{,}2 = 1{,}6$. Sai số là −0,9 kJ/mol, một thừa số 1,4 trong một hằng số. Còn từng giá trị đứng riêng thì lệch mười lần hoặc hơn.

*(c)* Đo được −28,6, tính ra −24,5, nên sai số là +4,1. Hai chất không cùng loại.

*(d)* Hiệu số tính ra giữa butan-1-ol và ethanol là +0,7. Vậy dự báo là $-20{,}9 + 0{,}7 = \qty{-20.2}{kJ/mol}$. Giá trị đo là −19,7.

*(e)* Cái hộp biết các phân tử ở đâu. Còn chúng giữ nhau chặt đến đâu thì nó lấy từ các con số của trường lực, và các con số này cũng được khớp (Chương 9). Nhiều chi tiết hơn không làm một con số kém trở nên tốt hơn.
:::

::: hint exr:sur-never-met
Hãy hỏi những phân tử nào đã dự phần vào 40 con số ấy.
:::

::: solution exr:sur-never-met
*(a)* 300 giá trị ấy đã được dùng để chỉnh 40 con số. Sai số nói mô hình uốn theo được đến đâu với các giá trị nó đã thấy. Phân tử của bạn không nằm trong số đó.

*(b)* Giữ lại một phần. Khớp với 240 giá trị, thử với 60 giá trị kia, và làm năm lần, để mỗi giá trị có mặt trong phép thử một lần.

*(c)* Phép thử không có nitrogen. Khi bốc thăm, mỗi phân tử trong phép thử đều có họ hàng trong phần được khớp, nên phép thử cho biết mô hình tốt đến đâu với một phân tử *giống* các phân tử trong danh sách. Phép thử kia cho biết chuyện gì xảy ra với một loại mà mô hình chưa từng gặp.

*(d)* "Độ lớn trung bình của sai số là 2,5 kJ/mol (hãy lấy con số của bạn) cho những phân tử thuộc các loại có trong phần được khớp, và 6 kJ/mol cho một loại bị bỏ ra ngoài." Cả hai con số đều phải có ở đó.

*(e)* Nói cho người đọc biết mô hình không có danh sách nào cho trường hợp này. Sau đó tìm một hai giá trị đo của những phân tử mang hai điện tích rồi thử mô hình trên chúng. Hoặc tính phân tử theo hai cách sai theo hai kiểu khác nhau, chẳng hạn có và không có vài phân tử nước được đặt riêng.
:::
