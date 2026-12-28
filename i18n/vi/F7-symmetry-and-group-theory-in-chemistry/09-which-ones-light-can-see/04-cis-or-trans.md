---
title: Cis hay trans?
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/04-cis-or-trans.md
source_hash: b423fe7b
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhà hoá học thường biết mình đã làm ra *chất gì* mà không biết nó ở *dạng nào*. Một phức chất phẳng có một nguyên tử kim loại ở giữa, hai nguyên tử chlorine và hai phối tử khác. Hai nguyên tử chlorine có thể đứng đối diện nhau (*trans*) hoặc cạnh nhau (*cis*). Hai dạng có cùng các nguyên tử và cùng khối lượng. Không có ảnh chụp phân tử thì làm sao biết? Bạn đếm đến hai.

## Hai liên kết, hai dạng {#sec:see-two-bonds}

Chỉ nhìn hai liên kết từ kim loại M đến các nguyên tử chlorine A. Hai liên kết có hai kiểu: cả hai cùng dài ra, hoặc một dài ra còn một ngắn lại. Mũi tên lưỡng cực làm gì?

::: figure fig:see-two-arrows {fig=f7-09-two-chlorine-arrows width=1}
Hai liên kết ở dạng trans và ở dạng cis. Trong mỗi hình, các mũi tên cho thấy lực kéo của từng liên kết thay đổi ra sao. Trong bốn trường hợp, có một trường hợp chúng triệt tiêu nhau.
:::

Ở dạng trans, hai liên kết nằm trên một đường thẳng. Khi cả hai dài ra, hai thay đổi ngược chiều nhau và triệt tiêu. Khi một dài ra còn một ngắn lại, chúng cộng vào nhau. Một kiểu hiện ra, một kiểu tối. Ở dạng cis, hai liên kết vuông góc với nhau. Hai mũi tên vuông góc không bao giờ triệt tiêu nhau, dù bạn cộng hay trừ chúng. Cả hai kiểu đều hiện ra.

::: example ex:see-two-chlorides (Một dải hay hai)
*Trans, trong nhóm $\mathrm{D_{2h}}$, liên kết dọc theo $x$.* Cả hai liên kết ở yên với $E$, $C_2(x)$, $\sigma(xy)$ và $\sigma(xz)$, và đổi chỗ cho nhau với bốn phép còn lại. Các dao động kéo dãn là $\mathrm{A_g} + \mathrm{B_{3u}}$. Chỉ $\mathrm{B_{3u}}$ là hàng của $x$, $y$ hoặc $z$. Vậy có một dải hồng ngoại, và một dải khác trong ánh sáng Raman.

*Cis, trong nhóm $\mathrm{C_{2v}}$, cả hai liên kết nằm trong mặt phẳng $yz$.* Cả hai ở yên với $E$ và với $\sigma(yz)$. Các dao động kéo dãn là $\mathrm{A_1} + \mathrm{B_2}$. Đó là hàng của $z$ và hàng của $y$. Vậy có hai dải hồng ngoại, và cũng hai dải ấy hiện ra trong ánh sáng Raman.

*Một cặp đã đo.* Một nhóm nhà hoá học ở Ba Lan đã làm ra cả hai dạng của một phức chất platinum và nhìn vào vùng mà các liên kết giữa platinum và chlorine dao động kéo dãn. Một dạng có một dải ở 345 cm⁻¹. Dạng kia có hai dải, ở 343 và 337 cm⁻¹ [@regiec2025].

*Trả lời.* Dạng thứ nhất là trans, dạng thứ hai là cis. Các tác giả cũng nói vậy, và với dạng thứ hai họ còn dùng cả cộng hưởng từ hạt nhân.

*Mô hình tốt đến đâu?* Hai phối tử kia trong phức chất này không phải là từng nguyên tử một. Chúng là những nhóm lớn. Phân tử thật có ít phép hơn $\mathrm{D_{2h}}$ của ta. Ta đã coi mỗi phối tử như một quả cầu. Với hai liên kết vươn ra trên một đường thẳng thì đó là bước đầu tốt, và nó có thể sai một chút.
:::

## Bạn chắc đến mức nào? {#sec:see-how-sure}

Người ta dễ muốn viết "một dải, vậy là trans" rồi đi về nhà. Trước hết hãy nghĩ xem mỗi dạng có thể đánh lừa bạn thế nào.

Giả sử phức chất là trans, có tâm. Nó có thể cho thấy hai dải không? Đối xứng nói rằng dải thứ hai là *0*. Nếu bạn thấy hai dải thì có gì đó sai trong hình dung của bạn: nó không phải là trans, hoặc đó không phải là một chất tinh khiết, hoặc có một chỗ rò của mục sau. Nếu loại được hai khả năng sau thì trans bị bác bỏ.

Bây giờ giả sử nó là cis. Nó có thể chỉ cho thấy một dải không? Rất dễ. Không có gì trong đối xứng cấm điều đó. Một trong hai dải có thể yếu. Hoặc hai dải nằm gần nhau đến nỗi dụng cụ của bạn chỉ vẽ một quả đồi.

::: proposition prop:see-one-way-only (Chỉ một chiều) {lean="none: một quy tắc để rút ra kết luận"}
Một dải *có mặt* thì bác bỏ mọi hình dạng cấm nó, nếu không có chỗ rò nào giải thích được nó. Một dải *vắng mặt* thì tự nó không bác bỏ được gì, vì "được phép" không hứa hẹn độ mạnh nào cả.
:::

Quy tắc này có một mũi tên, và mũi tên đến từ hai nửa của câu ta đã có. Số 0 thì cứng, còn "khác 0" thì mềm.

::: misconception mis:see-missing-proves (Thiếu một dải thì chứng minh được dạng)
**Ý nghĩ ấy:** "Tôi thấy một dải chứ không phải hai, vậy phức chất là trans. Đó là một chứng minh."

**Sự thật:** Một dải thì *khớp* với dạng trans, nhưng không loại được dạng cis. Trong cisplatin, phức chất nổi tiếng nhất trong loại này, hai nguyên tử chlorine đứng cạnh nhau. Một phép đo trên bột của nó thấy *một* dải rộng ở 323 cm⁻¹ [@gwee2019]. Ai chỉ đếm dải thì sẽ gọi nó là trans. Vì sao hai dải có thể trông như một là chuyện của @sec:see-one-broad.

Chúng tôi không biết nghiên cứu nào về lỗi này. Nhà hoá học giỏi cũng mắc nó khi vội.

**Một phép thử cho chính bạn.** Bạn nhìn vào một căn phòng tối và thấy một con mèo. Bạn có biết chắc trong phòng chỉ có một con mèo không?
:::

Vậy nên viết gì vào sổ? Một câu kèm theo mức độ tin cậy, và bước tiếp theo. "Một dải ở 345 cm⁻¹. Khớp với trans. Chưa loại được cis, vì dải thứ hai có thể bị che. Moment lưỡng cực sẽ quyết định: trans không có moment lưỡng cực dọc theo các liên kết này, còn cis thì có, và lớn." Câu này hay hơn câu "đây là trans", kể cả khi cả hai câu đều đúng.

## Carbon monoxide trên một kim loại {#sec:see-carbonyls}

Cách đếm ấy cũng dùng được cho nhiều hơn hai liên kết. Người hay đếm rất thích phân tử carbon monoxide, vì liên kết của nó dao động kéo dãn ở số sóng cao, nơi ít có gì khác, và vì các dải của nó mạnh. (Những hợp chất như vậy là chất độc mạnh. Ở đây bạn chỉ gặp các con số của chúng.) Hãy đặt một mũi tên lên mỗi liên kết của carbon monoxide và hỏi mũi tên nào ở yên (@prop:wig-stretches). Rồi đọc hai cột (@fig:see-carbonyls).

::: figure fig:see-carbonyls {fig=f7-09-carbonyls-counted width=1}
Tám phức chất có carbon monoxide, đã đếm. L là một phối tử khác bất kì, coi như một quả cầu.
:::

Hãy nhìn hai dạng của $\ce{M(CO)4L2}$. Trans có một dải hồng ngoại và cis có bốn. Khoảng cách này rộng, rộng hơn nhiều so với một và hai, và thêm hay bớt một dải yếu cũng không lấp được nó. Bây giờ nhìn dòng của $\ce{M(CO)6}$. Sáu liên kết của carbon monoxide, mà chỉ *một* dải hồng ngoại. Một bạn học sinh đếm liên kết thì sẽ nghĩ có sáu. Đối xứng cao cấm ba trong sáu, là dao động $\mathrm{A_{1g}}$ và cặp $\mathrm{E_g}$. Ba dao động còn lại được phép, nhưng chúng cùng thuộc một hàng, $\mathrm{T_{1u}}$, nên nằm ở một chỗ.

::: check chk:see-forms
1. Một phức chất $\ce{M(CO)4L2}$ có bốn dải hồng ngoại trong vùng của carbon monoxide. Dạng nào bị bác bỏ? Dạng kia đã được chứng minh chưa?
2. Hai liên kết của một dạng cis tạo thành góc 90°. Trong một phân tử khác, góc ấy là 170°. Ở đó, dải nào trong hai dải hồng ngoại sẽ yếu? Hãy nghĩ đến các mũi tên.
3. Trong trans-$\ce{MA2B2}$, một dao động kéo dãn của các liên kết M-A không có mặt trong vùng hồng ngoại. Làm sao tìm được chỗ của nó?
4. Vì sao "tôi thấy hai dải" là một câu mạnh hơn "tôi thấy một dải"?
:::
