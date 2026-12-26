---
title: Proton đi về phía nào?
source: content/O1-organic-chemistry-i/03-where-the-electrons-are/05-which-way-does-the-proton-go.md
source_hash: 002543c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến giờ, acid nào cũng ở trong nước và có con số của riêng nó. Trong tập này, phần lớn các proton đi từ phân tử này sang phân tử khác, với một base mà ai đó đã chọn. Proton có đi không? Để trả lời, bạn cần hai con số và một phép trừ.

## Xuống dốc {#sec:whe-downhill}

Hãy nghĩ đến một cái thang có những acid mạnh nhất ở trên cùng, ngược với cái thang của các halogen. Mỗi bậc là một chỗ cho proton: base có proton trên mình là acid của bậc ấy. Ở bậc cao, proton bị giữ lỏng lẻo. Hãy cho nó một bậc trống ở thấp hơn, nó sẽ đi xuống đó. Trong @fig:whe-downhill, các bậc được vẽ đúng tỉ lệ. Một đơn vị $\mathrm{p}K_\mathrm{a}$ là một bậc 5,7 kJ/mol, như ở @sec:whe-worth.

::: figure fig:whe-downhill {fig=o1-03-downhill-for-a-proton width=1}
Những chỗ cho proton, chiều cao đúng tỉ lệ. Bên trái là acid đang có nó, bên phải là base chưa có nó. Mũi tên liền đi xuống, từ ethanoic acid đến ion hydrogencarbonate. Mũi tên đứt nét thì phải đi lên, từ phenol đến cũng ion ấy.
:::

Vậy quy tắc ngắn là: **proton đi từ acid có số thấp hơn sang base của acid có số cao hơn**. Cuối cùng, thứ bạn thấy nhiều nhất là acid yếu hơn và base yếu hơn. Nhiều đến đâu? Điều đó suy ra từ hai hằng số mà bạn đã biết.

::: derivation der:whe-k-from-two-pka (Hằng số của một lần chuyển proton) {lean="none: thương của hai hằng số và một phép lấy logarit"}
Cho acid $\ce{HA}$ trao proton của nó cho base $\ce{B-}$:
$$ \ce{HA + B- <=> A- + HB}. $$
Acid cũ là $\ce{HA}$ và acid mới là $\ce{HB}$. Hằng số của phản ứng này là
$$ K = \frac{[\ce{A-}][\ce{HB}]}{[\ce{HA}][\ce{B-}]}. $$
Nhân cả trên lẫn dưới với $[\ce{H3O+}]$ rồi sắp lại:
$$ K = \frac{[\ce{H3O+}][\ce{A-}]}{[\ce{HA}]} \times \frac{[\ce{HB}]}{[\ce{H3O+}][\ce{B-}]} = \frac{K_\mathrm{a}(\ce{HA})}{K_\mathrm{a}(\ce{HB})}. $$
Với $K_\mathrm{a} = 10^{-\mathrm{p}K_\mathrm{a}}$, thương trở thành hiệu:
$$ K = 10^{\,\mathrm{p}K_\mathrm{a}(\text{acid mới}) \,-\, \mathrm{p}K_\mathrm{a}(\text{acid cũ})}. $$ {#eq:whe-k}
:::

Nếu acid mới có số cao hơn thì $K$ lớn hơn một. Một cách thử dấu cho nhanh: lần chuyển thuận lợi thì *kết thúc* ở số cao. Base có thể trung hoà, như ammonia, và trong phép suy ra trên không có gì thay đổi.

Trong một cái cốc thì $K$ nghĩa là gì? Giả sử bạn bắt đầu với lượng acid và lượng base bằng nhau, một phần $x$ số proton chuyển sang, và chất lỏng không tham gia. Khi ấy $K = x^2/(1 - x)^2$, và @fig:whe-which-way cho biết $x$ với mỗi hiệu.

::: figure fig:whe-which-way {fig=o1-03-proton-goes-which-way width=1 interactive=proton-goes-which-way}
Bao nhiêu proton chuyển sang khi một acid và một base khởi đầu với lượng bằng nhau. Dưới trục là hiệu của hai con số, acid mới trừ acid cũ. Các điểm là những phản ứng của phần này và phản ứng của ammonia với ethanoic acid. Trong bản web, bạn có thể chọn acid và base.
:::

Đường cong dốc đứng. Với hiệu bằng 0, một nửa số proton chuyển sang. Với 2 đơn vị thì 91 phần trăm, với 4 đơn vị thì 99 phần trăm. Vì vậy khi chọn base, nhà hoá học tìm một base mà acid của nó đứng cao hơn vài đơn vị, rồi coi như phản ứng xảy ra hoàn toàn.

## Một phép thử chỉ cần muối nở {#sec:whe-soda}

::: example ex:whe-phenol-and-soda (Chất nào sủi bọt?)
*Cho biết.* Ion hydrogencarbonate $\ce{HCO3-}$, có trong muối nở, là một base. Nhận một proton, nó trở thành carbon dioxide và nước, và acid này có giá trị 6,35. Ethanoic acid có 4,76 và phenol có 9,99.

*Đoán trước đã.* Cả hai có sủi bọt không?

*Ethanoic acid.* $K = 10^{6{,}35 - 4{,}76} = 10^{1{,}59}$, tức khoảng 40. Proton chuyển sang.

*Phenol.* $K = 10^{6{,}35 - 9{,}99} = 10^{-3{,}64} = 2 \times 10^{-4}$. Từ những lượng bằng nhau, trong một trăm proton chỉ có một hai proton chuyển sang. Như thế là quá ít carbon dioxide để thoát khỏi nước.

*Kiểm tra lại.* Một acid đứng trên bậc của muối nở, acid kia đứng dưới. Hai câu trả lời phải nằm ở hai phía của số 1, và đúng là như vậy.
:::

Nửa đầu của điều này bạn đã biết từ nhà bếp, nơi giấm và muối nở sủi bọt. Các nhà hoá học dùng cặp này làm phép thử, và @fig:whe-soda có các con số. Chất lạ nào làm muối nở sủi bọt thì có nhóm COOH, hoặc là một acid ít nhất cũng mạnh như thế. Phenol thì không sủi. Phenol không phải là chất cho nhà bếp, vì nó làm bỏng da, đi qua da vào cơ thể và gây hại ở đó [@pubchem2026]. Vì vậy phép thử này thuộc về phòng thí nghiệm.

::: figure fig:whe-soda {fig=o1-03-soda-test-by-numbers width=1}
Hai acid và cùng một base. Ở trên, ethanoic acid cho ion hydrogencarbonate proton của nó, và carbon dioxide thoát ra thành khí. Ở dưới, phenol giữ lại gần hết proton của mình.
:::

Chất khí còn làm thêm một việc. Nó thoát đi, nên phản ứng không quay lại được. Một cân bằng bị mất sản phẩm thì cứ đi tiếp, như Tập P2, Chương 5, đã cho thấy. Cũng vì lẽ ấy, ngay cả khi $K$ nhỏ, câu chuyện vẫn chưa hết. Nếu một bước sau lấy ion đi ngay khi nó vừa sinh ra, thì một base "quá yếu" vài đơn vị vẫn làm được việc của mình. Trong hoá hữu cơ, bạn sẽ gặp điều này hết lần này đến lần khác.

## Chọn một base {#sec:whe-choose}

::: example ex:whe-pull-the-alkyne-proton (Base nào lấy được proton của ethyne?)
*Cho biết.* Ethyne có 25. Ion mà nó để lại, $\ce{HC#C-}$, có thể tạo một liên kết mới giữa hai nguyên tử carbon, nên các nhà hoá học muốn có nó. Trong tay ta có hydroxide, acid của nó là nước với 14,00, và ion amide $\ce{NH2-}$, acid của nó là ammonia với 35.

*Hydroxide.* $K = 10^{14 - 25} = 10^{-11}$. Ở đây acid mới là nước, chính là chất lỏng, và con số 14,00 không tính nước vào hằng số: $K = [\ce{HC#C-}]/([\ce{HC#CH}][\ce{OH-}])$. Với 1 mol mỗi chất trong một lít, một trăm tỉ proton mới có một proton chuyển sang. Như thế coi như không có gì.

*Amide.* $K = 10^{35 - 25} = 10^{10}$. Trong một chất lỏng không tham gia, một trăm nghìn proton thì chỉ còn một proton không chuyển sang.

*Điều này chắc đến đâu?* Các giá trị 25 và 35 không được đo trong nước, và chúng có thể sai một đơn vị hay hơn. Dù vậy câu trả lời vẫn chắc, vì còn dư mười đơn vị.
:::

@fig:whe-base-chooser cho thấy cũng lựa chọn ấy với sáu base. Bạn chỉ cần con số của ethyne và một đường kẻ.

::: figure fig:whe-base-chooser {fig=o1-03-base-chooser width=1}
Base nào lấy proton của ethyne? Mỗi base đứng cùng giá trị của acid của nó. Những base mà acid có số cao hơn ethyne thì làm được. Các luỹ thừa của mười là hằng số theo @eq:whe-k.
:::

## Chất lỏng đặt ra giới hạn {#sec:whe-solvent}

Vì sao không ai hỏi về ion amide *trong nước*? Vì nó không sống được ở đó. Nước là một acid với con số 14,00. Với amide và nước, hằng số là $10^{35 - 14} = 10^{21}$, nên mỗi ion amide lấy một proton của phân tử nước gần nhất và để lại một ion hydroxide. Sodium amide làm bỏng da, và gặp nước nó sinh ra một chất khí có thể bắt lửa [@pubchem2026]. Chỉ người được đào tạo mới làm việc với nó, trong phòng thí nghiệm. Ở đầu kia cũng thế. Một acid mạnh hơn $\ce{H3O+}$ rất nhiều, như hydrogen chloride, cho nước proton của nó và không còn nữa. Thứ còn lại là $\ce{H3O+}$. @fig:whe-solvent cho thấy cả hai đầu.

::: figure fig:whe-solvent {fig=o1-03-solvent-sets-the-limit width=1}
Nước đặt ra giới hạn. Không acid nào mạnh hơn $\ce{H3O+}$ nhiều mà còn nguyên vẹn trong nước, và không base nào mạnh hơn $\ce{OH-}$ nhiều mà giữ được như cũ.
:::

Vậy trong nước, acid mạnh nhất còn tồn tại là $\ce{H3O+}$, và base mạnh nhất là $\ce{OH-}$. Base nào mạnh hơn thì cần một chất lỏng không có proton để cho với giá ấy. Ví dụ, ethyne và amide có thể gặp nhau trong ammonia lỏng. Ở đó giới hạn là chính ion amide. Đây là một trong những lí do các nhà hoá học hữu cơ có nhiều chai dung môi đến thế: dung môi quyết định có thể dùng những base nào.

::: pitfall pit:whe-two-waters (Hai con số cho nước)
Có sách in 14,00 cho nước, có sách in 15,7. Con số thứ hai thường gặp trong các sách hoá học hữu cơ. Một bài viết in cả hai số gọi nó là sai [@wikipediawaterproperties2026]. Cả hai tả cùng một thứ nước. Chúng đếm nước theo hai cách.

- Trong dung dịch, nước không phải là một trong các chất tan, và lượng của nó hầu như không đổi. Vì vậy ta không tính nó vào hằng số: $K_\mathrm{a} = [\ce{H3O+}][\ce{OH-}] = 10^{-14{,}00}$. Khi ấy $\ce{H3O+}$ có con số 0.
- Bạn cũng có thể coi nước là thêm một acid tan, với 55,3 mol trong mỗi lít, rồi chia cho số ấy: $10^{-14{,}00}/55{,}3 = 10^{-15{,}74}$. Khi ấy $\ce{H3O+}$ có −1,74.

Mọi acid khác giữ nguyên con số của mình, và cả hai cách cho cùng một hỗn hợp trong cốc. Sách này dùng 14,00 và 0. Đừng lấy mỗi dòng một con số: trộn như thế thì sai 55 lần.
:::

## Hai con số không nói điều gì {#sec:whe-not-said}

Hai con số cho biết đi được bao xa, chúng không nói đi nhanh đến đâu. Proton nằm giữa hai nguyên tử oxygen, hay giữa oxygen và nitơ, thường đi xuống thang nhanh bằng lúc các phân tử kịp gặp nhau. Proton trên carbon thì có thể thong thả. Các con số cũng chỉ là cho nước ở 25 °C. Trong một chất lỏng khác, con số nào cũng khác. *Thứ tự* của các acid trong một họ thì phần lớn vẫn giữ nguyên, vì tất cả cùng dịch đi với nhau. Hãy cẩn thận với cặp mà một acid mang điện tích còn acid kia thì không, như $\ce{NH4+}$ và ethanoic acid. Nước giữ ion rất tốt, và một chất lỏng không làm được thế có thể đảo ngược thứ tự ấy.

::: check chk:whe-direction
1. Phenol, 9,99, gặp ammonia. Ion ammonium có 9,25. Cân bằng nghiêng về phía nào, và $K$ lớn bao nhiêu?
2. Propan-2-one có giá trị 19,3. Những base nào trong @fig:whe-base-chooser lấy được một proton của nó?
3. Một lít nước nhận 0,1 mol hydrogen chloride. Một lít khác nhận 0,1 mol nitric acid, chất có giá trị −1,3. Acid thứ nhất mạnh hơn năm sáu luỹ thừa của mười. Lít nào có pH thấp hơn?
4. Một người bạn thấy trong sách mình ghi 15,7 cho nước, và tính ra $K = 10^{-9{,}3}$ cho hydroxide và ethyne. Bạn thì có $10^{-11}$. Ai đúng?
5. Một nhà hoá học cần một lượng nhỏ của một ion, và base của cô cho $K = 10^{-4}$. Phản ứng ấy có bỏ đi không?
:::
