---
title: Hai bạn ghép khác nhau
source: content/I3-organometallic-chemistry/13-exchange-of-partners/05-two-different-partners.md
source_hash: cbf69bf3
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến đây ta đã hỏi sự ngẫu nhiên, và sự ngẫu nhiên cho nhiều nhất là một nửa. Với liên kết đôi, có thể khắc phục điều này bằng một chất khí bay đi hoặc bằng nhiều bạn ghép rẻ. Bây giờ ta muốn nối hai nhóm carbon bằng một liên kết *đơn*, R và R′, và ta muốn R−R′ chứ không muốn gì khác. Một kim loại có làm được không?

## Sự ngẫu nhiên sẽ cho gì {#sec:mts-chance}

::: example ex:mts-chance-is-not-enough (Ghép đôi ngẫu nhiên)
*Câu hỏi.* Hai nhóm A và B, nhiều như nhau, được thả tự do và ghép đôi một cách ngẫu nhiên. Bạn được bao nhiêu A−B? Nếu B nhiều gấp mười lần thì sao?

*Những lượng bằng nhau.* Bốn trường hợp là AA, AB, BA, BB. Vậy 25 % A−A, 50 % A−B, 25 % B−B.

*Mười B cho một A.* Một A gặp một B trong $10/11 = 91\ \%$ số đôi của nó. Vậy gần như mọi A đều vào được A−B. Nhưng trong mười B chỉ một vào được. Phần lớn B kết thúc thành B−B, và phải tách nó ra rồi vứt bỏ.

*Trả lời.* Nhiều nhất là 50 % với những lượng bằng nhau, hoặc một đống chất thải với những lượng không bằng nhau.
:::

Trong một điệu nhảy của các liên kết đôi, phần thải có thể được đem nhảy lại: B=B quay về cái túi. Một liên kết đơn B−B thì không mở lại trên một kim loại như thế. Cái gì đã nối với nhau một cách ngẫu nhiên là mất hẳn.

Vậy kim loại phải *biết* ai là ai. Làm sao nói cho một kim loại biết sự khác nhau giữa hai nhóm carbon gần như giống hệt nhau?

## Hai bạn ghép với hai cái nhãn {#sec:mts-two-labels}

Bằng cách cho mỗi nhóm một bạn đồng hành khác.

::: figure fig:mts-two-partners {fig=i3-13-two-partners-two-metals width=1}
Ai mang đến cái gì. Nhóm carbon này đến cùng một halogen, nhóm kia đến cùng một kim loại của các nhóm chính. Kim loại ở giữa nhận mỗi nhóm bằng một giai đoạn khác.
:::

Một nhóm đến trong liên kết với một halogen, R−X. Bạn biết một kim loại giàu làm gì với một liên kết như thế: nó chen mình vào, và cả R lẫn X đều nằm trên kim loại (@def:oxa-oxidative-addition). Nhóm kia đến trong liên kết với một kim loại, R′−M, trong đó M là magnesium, kẽm, thiếc hoặc boron. Bạn cũng biết điều gì xảy ra ở đây: nhóm ấy đi sang một kim loại kém phân cực hơn, và halogen đi theo chiều ngược lại. Đó là phản ứng [[transmetalation|chuyển kim loại]] của Chương 9 (@law:slk-to-the-less-polar).

::: definition def:mts-cross-coupling (Phản ứng ghép chéo) {lean="none: tên của một họ phản ứng"}
Trong một **phản ứng ghép chéo**, một kim loại xúc tác nối hai nhóm carbon khác nhau bằng một liên kết mới. Một nhóm do một halide R−X hoặc một họ hàng của nó mang đến, nhóm kia do một hợp chất với kim loại hoặc với boron, R′−M, mang đến. Tổng cộng là

$$\ce{R-X + R'-M -> R-R' + M-X}.$$
:::

Kim loại ở giữa phần nhiều là palladium, và trong một số trường hợp là nickel.

::: proposition prop:mts-three-steps-of-a-coupling (Ba giai đoạn của một phản ứng ghép chéo) {lean="none: một cơ chế, một mô hình dựa trên các phép đo"}
1. *Cộng oxi hoá.* R−X mở ra trên palladium(0). Số đếm và số oxi hoá tăng thêm hai.
2. *Chuyển kim loại.* R′ đi từ M sang palladium, và X đi sang M. Số đếm và số oxi hoá giữ nguyên.
3. *Tách khử.* R và R′, nằm cạnh nhau trên palladium, rời đi dưới dạng R−R′. Số đếm và số oxi hoá giảm đi hai, và palladium(0) lại có mặt.
:::

::: figure fig:mts-wheel {fig=i3-13-wheel-of-palladium width=1}
Bánh xe của palladium. L là một phosphine. Ở mỗi trạm có ghi số đếm và số oxi hoá. Những gì đi vào và những gì đi ra được ghi cạnh các mũi tên.
:::

Hãy đi một vòng và đếm. Palladium ở nhóm 10. Với hai phosphine, nó có $10 + 4 = 14$. Với R và X, nó có $10 + 4 + 1 + 1 = 16$, và nó là một hình vuông phẳng, hình dạng thường thấy của palladium(II). Khi R′ vào chỗ của X, một láng giềng mang 1 thay cho một láng giềng khác cũng mang 1, và số đếm vẫn là 16. Khi hai nhóm cùng rời đi, nó lại là 14.

::: figure fig:mts-count {fig=i3-13-count-round-palladium width=1}
Số đếm và số oxi hoá đi quanh bánh xe. Ở giai đoạn 2, không số nào thay đổi.
:::

Và đây là điểm mấu chốt. Hãy nhìn xem mỗi trạm *nhận* gì. Palladium(0) không có X để cho đi, nên nó không thể nhận R′ từ M. Nó chỉ nhận bạn ghép có halogen. Palladium(II) với R và X thì nghèo, và một lần cộng oxi hoá thứ hai sẽ cần đến palladium(IV). Nó chỉ nhận bạn ghép có kim loại. Mỗi trạm có một cánh cửa cho vị khách này và không có cửa cho vị khách kia. Khi cả hai nhóm đã ở trên kim loại, thì có mặt mỗi loại một nhóm, và chỉ khi đó chúng mới rời đi được.

::: figure fig:mts-chance-wheel {fig=i3-13-chance-against-wheel width=1}
Hai cách nối A với B, với những lượng bằng nhau của cả hai. Bên trái: những đôi ngẫu nhiên. Bên phải: một bánh xe trong đó mỗi trạm chỉ nhận một loại khách. Phía bên phải là trường hợp lí tưởng. Những cái bình thật cũng cho một ít A−A và B−B.
:::

Đó là điều ngược lại với phản ứng hoán vị. Ở kia, mỗi lượt là một lần tung đồng xu, và hỗn hợp là nhân chứng. Ở đây, thứ tự của các giai đoạn làm việc phân loại.

Cái gì đẩy cả bánh xe? Lần này thì có cái để được lợi. Halogen rời carbon để đến một kim loại giữ nó chặt hơn, như magnesium hay kẽm, và một muối $\ce{M-X}$ hình thành. Trong bài giảng của mình, Negishi nói rằng nhờ thế mà những phản ứng ghép chéo này xuôi dốc trong phần lớn các trường hợp [@negishilecture2010]. Đó là dòng sông của @sec:slk-downhill, và palladium đã dựng một cái cối xay trên dòng sông ấy.

## Ai tìm ra giai đoạn nào {#sec:mts-who}

Mỗi giai đoạn trong ba giai đoạn đã được biết riêng rẽ trước khi có ai nhìn thấy bánh xe.

::: figure fig:mts-nobel {fig=i3-13-nobel-2005-and-2010 width=1}
Hai giải thưởng trên một trục thời gian. Phía trên trục là việc đổi các nửa, phía dưới là các phản ứng ghép chéo [@nobelchemistry2005background; @nobelchemistry2010background].
:::

Năm 1968, Richard Heck cho các nhóm phenyl trên palladium đi vào liên kết đôi của ethene. Styrene hiện ra, và palladium còn lại dưới dạng kim loại. Cùng năm ấy, những người khác thấy rằng palladium(0) mở được liên kết giữa một vòng benzene và một halogen. Năm 1971, T. Mizoroki báo cáo rằng iodobenzene và các alkene nối với nhau nhờ một chất xúc tác palladium. Năm 1972, Heck ghép hai điều ấy lại, và bánh xe khép kín [@nobelchemistry2010background]. Phản ứng của ông có giai đoạn thứ nhất của chúng ta, nhưng không có giai đoạn thứ hai. Nhóm trên palladium đi vào một alkene, và một hydrogen beta quay về. Đó là hai giai đoạn của Chương 8 (@def:mig-migratory-insertion, @def:mig-beta-elimination).

Năm 1970, Akio Yamamoto có một nguyên tử nickel với hai nhóm ethyl. Khi ông làm ấm nó, hoặc cho nó một láng giềng kéo electron, butane rời đi. Đó là giai đoạn 3 đứng riêng, trên một phức có thể cầm trong tay. Năm 1972, Makoto Kumada và Kohei Tamao viết ra bánh xe với cả ba giai đoạn cho nickel và magnesium. Shun-Ichi Murahashi đến với palladium năm 1975, Ei-ichi Negishi với kẽm năm 1977, T. Migita và John Stille với thiếc năm 1977 và 1978, và Akira Suzuki với boron năm 1979 [@nobelchemistry2010background].

Giải thưởng năm 2010 được trao cho Heck, Negishi và Suzuki. Vì sao kẽm và boron lại đáng giá đến thế, khi magnesium đã làm được việc này từ trước? Vì magnesium tấn công nhiều nhóm khác trong phân tử, còn kẽm và boron không đụng đến chúng. Bạn biết lí do từ Chương 9: chúng kém phân cực hơn. Và boron của Suzuki cần một base. Một nguyên tử boron có ba láng giềng giữ nhóm carbon của nó quá chặt. Với một láng giềng thứ tư, nó mang một dấu trừ, và khi đó nhóm carbon đi sang palladium [@suzukilecture2010].

::: figure fig:mts-check-step {fig=i3-13-check-which-step width=1}
Cho @chk:mts-which-step. Bốn thay đổi ở một kim loại. Các tên gọi bị bỏ trống.
:::

::: check chk:mts-which-step
Mỗi hàng trong @fig:mts-check-step cho thấy một kim loại trước và sau một giai đoạn. L là một phosphine.

1. Hãy gọi tên mỗi giai đoạn.
2. Với mỗi giai đoạn, hãy nói số đếm và số oxi hoá thay đổi thế nào.
3. Giai đoạn nào trong bốn giai đoạn không thuộc về một phản ứng ghép chéo?
4. Trong một bình có R−X và palladium, hoàn toàn không có R′−M. Bánh xe dừng ở trạm nào?
:::

Cần nói rõ một ranh giới. Mục này cho biết *vì sao* một bánh xe như thế chạy được. Còn một nhà hoá học chọn các bạn ghép cho một phân tử nào đó ra sao thì đó là nghệ thuật của một tập khác, O8, và không bài tập nào của chương này hỏi đến.
