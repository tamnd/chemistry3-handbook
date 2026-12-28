---
title: Ba cách lấp đầy
source: content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/01-three-ways-to-fill.md
source_hash: b4e194f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong Chương 7, các vùng là những chiếc thang, và chúng ta hỏi các bậc nằm ở đâu. Bây giờ hãy rót electron vào, từ dưới lên, mỗi bậc hai electron. Khi tất cả đã có chỗ, hãy nhìn electron cuối cùng và hỏi đúng một câu: *ngay phía trên nó có bậc nào còn trống không?*

## Vì sao một vùng đầy im lặng {#sec:mse-full-is-silent}

Dòng điện là một đám đông cùng dời về một hướng. Trong một mẩu kim loại không nối với pin, các electron cũng chuyển động, và rất nhanh. Nhưng cứ một electron chạy sang phải thì có một electron khác chạy sang trái, và tổng bằng 0.

Bạn thấy được điều này trong vùng. Dọc theo chuỗi, cứ một làn sóng quay về phía phải thì có một làn sóng quay về phía trái với cùng năng lượng. Cả hai đều có electron. Muốn có dòng điện, vài electron phải đổi từ một làn sóng sang trái thành một làn sóng sang phải. Để làm vậy chúng cần *chỗ trống*, và chỗ trống phải ở gần, vì trên quãng giữa hai nguyên tử, viên pin chỉ đẩy electron một cái rất nhẹ.

Trong một vùng đầy một nửa thì dễ. Ngay trên bậc đầy cuối cùng là bậc kế tiếp, cao hơn một phần triệu electronvolt (@ex:rtb-step). Vài electron dọn sang, và sợi dây có dòng điện.

Trong một vùng đầy thì không có chỗ trống nào. Làn sóng nào sang phải cũng có chủ, làn sóng nào sang trái cũng có chủ, và viên pin kéo bao nhiêu cũng vậy thôi. Các electron không bị kẹt. Electron nào cũng chạy. Chúng chỉ không đổi được *tổng* của chúng.

::: figure fig:mse-bottle {fig=m2-08-glass-of-water-half-full width=1}
Những cái chai đậy kín, làm hình ảnh cho các vùng. Nghiêng chai đầy một nửa thì nước dồn về một bên. Trong chai đầy thì không có gì thay đổi.
:::

Những cái chai trong @fig:mse-bottle nói cùng điều ấy bằng nước. Hình ảnh này có giới hạn. Trong chai, nước dời *qua* khoảng trống, từ trái sang phải. Trong vùng, các electron đổi *làn sóng* của chúng, còn lên và xuống trong hình vẽ là năng lượng chứ không phải một chỗ.

::: check chk:mse-full
1. Một vùng đầy có $10^{20}$ electron, và electron nào cũng chuyển động. Vì sao không có dòng điện?
2. Một vùng có đúng một chỗ trống trong $10^{20}$ chỗ. Nó có dẫn được dòng điện không?
3. "Nghiêng chai" ứng với việc gì trong tinh thể?
:::

## Bốn hình vẽ {#sec:mse-four-pictures}

::: figure fig:mse-three-fillings {fig=m2-08-three-fillings width=1}
Bốn chất rắn ở nhiệt độ thấp nhất. Bậc đậm là bậc đầy. Ở hai hình bên trái, ngay trên vạch đứt nét có chỗ trống. Ở hai hình bên phải, chỗ trống kế tiếp nằm ở phía bên kia vùng cấm.
:::

Vậy có ba cách lấp đầy, và bốn hình vẽ.

- *Đầy một nửa.* Natri mang đến một electron 3s cho mỗi nguyên tử. Vùng có hai chỗ cho mỗi nguyên tử, nên một nửa còn trống. Natri là kim loại, và đồng với bạc cũng vậy, vì chúng có một electron ngoài.
- *Đầy, và chồng lên vùng khác.* Ở đây vùng đầy có bạn đồng hành. Đáy của vùng kế tiếp nằm thấp hơn đỉnh của nó. Electron tràn sang đó, và bây giờ cả hai vùng đều có chỗ trống. Đây cũng là một kim loại.
- *Đầy, có vùng cấm.* Vùng đã đầy, và phía trên nó là một quãng không có chỗ nào. Ở nhiệt độ thấp nhất, một chất như vậy hoàn toàn không dẫn điện.

Phần còn lại do vùng cấm quyết định. Nếu nó nhỏ, nhiệt hay ánh sáng nâng được vài electron qua đó. Nếu nó lớn thì gần như không electron nào qua nổi. Vậy chúng ta cần hai cái tên cho hai vùng ở hai bên vùng cấm.

::: definition def:mse-valence-band (Vùng hoá trị) {concept=valence-band lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Vùng hoá trị** của một chất rắn có vùng cấm là vùng cao nhất đã đầy ở nhiệt độ thấp nhất. Trong phần lớn các chất rắn của chúng ta, nó do các electron của liên kết làm thành.
:::

::: definition def:mse-conduction-band (Vùng dẫn) {concept=conduction-band lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Vùng dẫn** của một chất rắn có vùng cấm là vùng thấp nhất còn trống ở nhiệt độ thấp nhất. Một electron lên được đó thì chung quanh nó đầy chỗ trống.
:::

::: definition def:mse-semiconductor (Chất bán dẫn) {concept=semiconductor lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Chất bán dẫn** là chất rắn có vùng cấm nhỏ đến mức nhiệt hay ánh sáng nâng đủ electron qua đó để có một dòng điện mà bạn đo được. Khi được làm ấm, nó dẫn điện tốt hơn.
:::

Chất rắn có vùng cấm lớn hơn thì gọi là *chất cách điện*. Ranh giới ở đâu? Không có ranh giới nào. Silicon với 1,12 eV thì ai cũng gọi là chất bán dẫn, còn kim cương với 5,47 eV là chất cách điện trong mọi sách cũ. Gallium nitride (gali nitrua) với 3,39 eV không màu như thuỷ tinh, và người ta dùng nó làm chất bán dẫn. "Đủ" và "đo được" còn tuỳ vào đồng hồ của bạn. Giữa kim loại và phần còn lại thì *có* một câu hỏi rạch ròi: có vùng cấm hay không?

## Đếm trước khi vẽ {#sec:mse-count}

Làm sao bạn biết một vùng được lấp thế nào? Hãy đếm electron trong mỗi *ô mạng*, mẩu nhỏ nhất lặp lại. Mỗi vùng có một mức cho mỗi ô, nên nó nhận hai electron của mỗi ô.

::: example ex:mse-count (Bốn chất rắn, bốn phép đếm)
*Natri, magnesium (magie), silicon, muối ăn: chất nào có thể có vùng cấm?*

*Natri.* Ô có một nguyên tử và một electron ngoài. Thế là đầy nửa vùng. Nó *phải* là kim loại.

*Magnesium.* Mỗi nguyên tử có hai electron ngoài. Vừa đủ để lấp đầy một vùng. Nó *có thể* có vùng cấm, hoặc có hai vùng chồng lên nhau.

*Silicon.* Ô của mạng lưới có hai nguyên tử, mỗi nguyên tử bốn electron ngoài. Tám electron lấp đầy bốn vùng. Nó có thể có vùng cấm. Trong @fig:rtb-reading, đó là bốn đường cong đậm.

*Muối ăn.* Một nguyên tử natri và một nguyên tử chlorine (clo) mang đến $1 + 7 = 8$ electron ngoài, và chúng lấp đầy bốn vùng, thuộc về các ion chloride. Nó có thể có vùng cấm.

*Nhìn lại.* Một số lẻ electron trong ô không bao giờ lấp đầy được các vùng, nên theo hình ảnh của chúng ta thì chất rắn ấy là kim loại. Một số chẵn thì để ngỏ cả hai đường. Phép đếm chỉ nói "phải" trong trường hợp thứ nhất. Hãy nhớ điều này cho đến @sec:mse-odd-number, nơi chữ "phải" ấy sai.
:::

## Vì sao magnesium là kim loại {#sec:mse-magnesium}

Magnesium là bài thử. Hai electron cho mỗi nguyên tử lấp vùng 3s đến chỗ cuối cùng. Theo phép đếm chỗ, nó phải im lặng như bức tường. Vậy mà nó là một kim loại xám dẫn điện tốt.

Trước hết hãy nhìn từng nguyên tử rời. Trong một nguyên tử magnesium, mức 3s đã đầy, và mức 3p nằm phía trên, còn trống. Bây giờ hãy đưa các nguyên tử lại gần nhau. Cả hai mức mở ra thành vùng, như trong @fig:rtb-distance. Các orbital p vươn ra xa hơn, nên vùng của chúng mở nhanh hơn. Ở một khoảng cách nào đó, đáy của vùng p chạm đỉnh của vùng s (@fig:mse-magnesium).

::: figure fig:mse-magnesium {fig=m2-08-magnesium-overlaps width=1 interactive=magnesium-overlaps}
Các mức s và p của một kim loại giống magnesium, ở những khoảng cách khác nhau giữa các nguyên tử. Trong kim loại, hai hàng xóm cách nhau 320 pm [@wikipediamagnesium2026]. Mô hình với các số tròn. Trong hình động, bạn tự đưa các nguyên tử lại gần.
:::

Từ đó trở đi, hình ảnh hai vùng với vùng dưới đầy không còn nữa. Các electron cao nhất của vùng s sẽ ngồi cao hơn những chỗ trống thấp nhất của vùng p. Vì vậy chúng dọn sang, cho đến khi hai bên có cùng một mực nước. Bây giờ vùng s hơi vơi, vùng p không còn trống hẳn, và *cả hai* đều dẫn được dòng điện.

Khi ở xa nhau, các nguyên tử magnesium là một thứ hơi, và hơi đứng yên thì không dẫn điện. Chúng ta không thêm gì vào để nó thành kim loại. Các nguyên tử lại gần nhau hơn, chỉ có thế.

::: informal (Hai vùng ở cùng một độ cao?)
Trong hình vẽ theo $k$, hai vùng không cần chạm nhau. Đỉnh của vùng dưới có thể ở một giá trị $k$, và đáy của vùng trên ở một giá trị khác. Với việc lấp đầy thì chỉ có độ cao là đáng kể. Mực nước không hỏi một chỗ nằm ở đâu.
:::

::: check chk:mse-which-conducts
::: figure fig:mse-check-conducts {fig=m2-08-check-which-conducts width=1}
Bốn chất rắn ở nhiệt độ thấp nhất.
:::

1. Hai chất nào trong @fig:mse-check-conducts dẫn được dòng điện ở nhiệt độ thấp nhất?
2. Làm ấm hai chất còn lại thì chất nào dẫn điện trước?
3. Trong hình của chất d có một vùng cấm. Vì sao vùng cấm này không quan trọng?
:::
