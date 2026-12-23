---
title: Đường cong tính bằng vôn
source: content/A1-quantitative-analysis/08-redox-titration/03-the-curve-in-volts.md
source_hash: db1f76c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt một sợi dây platinum vào bình, và bên cạnh nó một điện cực thứ hai có thế cố định. Giữa hai điện cực là một vôn kế. Bản thân platinum không tham gia. Nó chỉ chạm vào các ion, và electron có thể đi vào nó rồi đi ra. Trong lúc burette chảy, con số trên vôn kế leo lên, lúc đầu thì chậm. Rồi nó nhảy vọt.

Tập P2 có phương trình đứng sau con số này (@law:ele-nernst). Ở đây phương trình ấy vẽ ra một đường cong.

## Bốn ion và một con số {#sec:rdx-one-number}

Trong burette có cerium(IV), và trong bình có sắt(II), cả hai trong acid mạnh. Đây lại là việc của một phòng thí nghiệm có người hướng dẫn, còn ở đây nó là một hình vẽ. Mỗi ion sắt chuyển một electron cho mỗi ion cerium:
$$ \ce{Fe^2+ + Ce^4+ -> Fe^3+ + Ce^3+} $$ {#eq:rdx-iron-cerium}

Chẳng bao lâu trong bình có bốn loại ion, và chúng tạo thành hai cặp (@fig:rdx-two-pairs). Cặp sắt có một thế, và cặp cerium cũng vậy. Vôn kế chỉ thế nào?

::: figure fig:rdx-two-pairs {fig=a1-08-two-pairs-one-solution width=1}
Một góc của cái bình khi đi được nửa đường đến điểm cuối. Số ion sắt đã nhường electron bằng số ion chưa nhường. Mọi cerium đều đã lấy một electron, chỉ trừ một vết nhỏ mà không hình vẽ nào cho thấy được. Nước và các ion của acid không được vẽ.
:::

Cả hai, vì hai thế ấy bằng nhau. Nếu thế của cerium cao hơn thì cerium vẫn còn lấy electron của sắt. Việc đó tiếp diễn cho đến khi hai thế gặp nhau. Trong một cái bình được khuấy, việc này chỉ mất một lát, và sau đó cả chất lỏng có một con số duy nhất. Giống như hai cái đồng hồ trong một căn phòng cùng chỉ một giờ. Bạn được phép đọc cái nào dễ đọc hơn.

Vậy cái nào dễ đọc hơn? Mỗi cặp tuân theo Nernst. Với một cặp trao đổi một electron ở 25 °C thì
$$ E = E^{\circ\prime} + \qty{0.05916}{V}\, \log\frac{[\text{dạng lấy}]}{[\text{dạng nhường}]}. $$ {#eq:rdx-nernst}

Trước điểm cuối, bạn biết cả hai dạng của sắt: phần đã phản ứng và phần còn lại. Sau điểm cuối, bạn biết cả hai dạng của cerium. Vậy hãy đọc đồng hồ sắt trước điểm cuối và đồng hồ cerium sau điểm cuối.

::: definition def:rdx-formal-potential (Thế điều kiện) {lean="none: một định nghĩa của một đại lượng đo được, không có gì để chứng minh"}
**Thế điều kiện** $E^{\circ\prime}$ của một cặp là thế của nó khi hai dạng có cùng nồng độ tổng, trong một dung dịch mà mọi thứ khác bên trong đều được nêu rõ.
:::

Vì sao cần một từ mới, khi đã có thế điện cực chuẩn? Vì các ion trong bình không tự do. Chúng đứng trong acid 1 mol/L, chúng giữ lấy những ion khác, và chúng cảm thấy điện tích của nhau. Thế điện cực chuẩn thuộc về một dung dịch gọn gàng mà không ai có. Thế điều kiện được đo trong hỗn hợp thật và nuốt trọn mọi chuyện đó. Trong perchloric acid 1 mol/L, sắt có 0,767 V, gần với 0,769 V của nó trong bảng, còn cerium có 1,70 V [@harvey94]. Trong một acid khác thì các con số cũng khác. Vì thế, một thế điều kiện không kèm tên của acid thì không có giá trị gì.

## Bảy điểm và một cú nhảy {#sec:rdx-leap}

::: example ex:rdx-curve (Sắt với cerium)
Trong bình có 50,0 mL sắt(II) 0,100 mol/L, và trong burette có cerium(IV) 0,100 mol/L. Điểm cuối ở 50,0 mL. Trong tỉ số của @eq:rdx-nernst, thể tích của bình triệt tiêu, nên chỉ cần mililít là đủ.

- **10,0 mL,** một phần năm quãng đường: 10 phần sắt đã phản ứng và 40 phần thì chưa. $E = 0{,}767 + 0{,}05916 \log(10/40) = \qty{0.731}{V}$.
- **25,0 mL,** nửa đường: tỉ số bằng một, logarit của nó bằng không, và $E = \qty{0.767}{V}$.
- **49,9 mL:** $E = 0{,}767 + 0{,}05916 \log(49{,}9/0{,}1) = \qty{0.927}{V}$.
- **50,0 mL,** điểm tương đương: mỗi cặp chỉ còn một vết của một dạng, và không ai biết thẳng được vết ấy. Nhưng khi mỗi bên có một electron thì thế là trung bình của hai thế, $(0{,}767+1{,}70)/2 = \qty{1.234}{V}$. @exr:rdx-equivalence-potential hỏi bạn vì sao.
- **50,1 mL:** bây giờ thừa 0,1 phần cerium(IV), bên cạnh 50 phần cerium(III). $E = 1{,}70 + 0{,}05916 \log(0{,}1/50) = \qty{1.540}{V}$.
- **100,0 mL:** tỉ số lại bằng một, lần này là của cerium, và $E = \qty{1.70}{V}$.
:::

Từ 49,9 đến 50,1 mL, hai phần mười mililít, thế nhảy 0,61 V. Trong bốn mươi mililít trước đó, nó chỉ nhích 0,2 V. @fig:rdx-curve có cả đường cong.

::: figure fig:rdx-curve {fig=a1-08-volts-against-volume width=1}
Thế của 50,0 mL sắt(II) trong lúc cerium(IV) chảy từ burette xuống, cả hai 0,100 mol/L, trong perchloric acid 1 mol/L. Tính ra, không phải đo. Các đường nét đứt là hai thế điều kiện.
:::

Bạn biết hình dạng này. Hãy giở lại phép chuẩn độ một acid yếu bằng một base mạnh ở Chương 5. Ở đó, pH tại nửa đường là $\mathrm{p}K_\mathrm{a}$ của acid. Ở đây, thế tại nửa đường là thế điều kiện của chất phân tích (@fig:rdx-half-way). Trong cả hai trường hợp, hai dạng của một thứ đứng một đối một, và một logarit bằng không. Chỉ khác là ở đây cặp thứ hai cũng cho bạn con số của nó, tại thể tích gấp đôi.

::: figure fig:rdx-half-way {fig=a1-08-same-half-way-point width=1}
Hai đường cong là một ý tưởng. Bên trái, acetic acid nhường proton, và bên phải, sắt(II) nhường electron. Ở những điểm được đánh dấu, dạng này nhiều bằng dạng kia. Cả hai đều được tính ra.
:::

## Chúng phải cách nhau bao xa? {#sec:rdx-distance}

Hãy đẩy hai cặp trong @fig:rdx-jump lại gần nhau và nhìn cú nhảy. Khi chúng cách nhau 0,93 V, cú nhảy là 0,61 V. Với 0,60 V thì nó là 0,28 V. Với 0,30 V thì không còn vách đứng nào nữa, chỉ còn một con dốc, và phản ứng thậm chí không đi đến cùng: ở điểm tương đương, cứ 1000 ion sắt thì 3 ion vẫn còn electron của mình.

::: figure fig:rdx-jump {fig=a1-08-jump-by-distance interactive=jump-by-distance width=1}
Cú nhảy lớn lên theo khoảng cách giữa hai cặp. Trong bản in, bạn thấy bốn khoảng cách, còn trên màn hình thì bạn dời cặp phía trên. Tính cho mỗi bên một electron.
:::

Vì vậy, trước khi chuẩn độ bất cứ thứ gì, hãy lấy hai thế và trừ cho nhau. Nếu còn lại ít hơn khoảng 0,4 V thì hãy tìm một chất chuẩn độ khác.

## Một chất màu mất electron {#sec:rdx-dye}

Không có vôn kế thì bạn cần một màu. Chất chỉ thị oxi hoá khử là một chất màu có cặp của riêng nó: khi có electron, nó mang một màu, và khi không có thì mang màu khác. Nó đổi màu ở gần thế của chính nó, trên một khoảng chừng 0,06 V về mỗi phía nếu có một electron được chuyển đi. Vì vậy thế của chất màu phải nằm trên vách đứng.

::: figure fig:rdx-dye {fig=a1-08-dye-that-loses-electrons width=1}
Hai chất màu trên đường cong của sắt và cerium. Ferroin, với 1,147 V, đổi từ đỏ sang xanh nhạt ngay trên vách đứng. Diphenylamine sulfonic acid, với 0,85 V, đổi trước vách đứng. Các dải là màu thật, gần đúng.
:::

Ferroin có 1,147 V [@harvey94], và trong @fig:rdx-dye, toàn bộ chỗ đổi màu của nó nằm trong vách đứng. Sai lệch nhỏ hơn một giọt rất nhiều. Chất màu kia có 0,85 V. Ở thế này, theo @eq:rdx-nernst, 96 trong 100 ion sắt đã phản ứng, và đó là ở 48,1 mL. Chỗ đổi màu của nó còn bắt đầu sớm hơn nhiều. Trong phép chuẩn độ này, bạn sẽ dừng sớm hai mililít hoặc hơn.

Tinh bột có phải là một chất màu như thế không? Không. Nó không quan tâm đến thế. Nó trả lời chính iodine, và chỉ ở nơi có iodine. Vì lí do đó, nó dùng được trong mọi phép chuẩn độ có iodine, và không dùng được trong phép nào khác.

::: check chk:rdx-read-volts
@fig:rdx-check-volts là một đường cong không có tên. Chất phân tích và chất chuẩn độ, mỗi chất chuyển một electron.

1. Điểm tương đương ở đâu?
2. Thế điều kiện của hai cặp là bao nhiêu?
3. Một trong hai cặp là sắt trong perchloric acid. Nó ở trong bình hay trong burette?
4. Một chất màu có 1,05 V có dùng được không?
:::

::: figure fig:rdx-check-volts {fig=a1-08-check-read-volts width=1}
Dùng cho phần kiểm tra. Một đường cong tính ra, với các thế có phần do chúng tôi đặt ra.
:::
