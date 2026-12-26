---
title: Bốn điện tích, hai cách đứng
source: content/I2-coordination-chemistry/04-the-crystal-field/04-four-charges-two-ways.md
source_hash: fe78ffac
translator: agent:vi-2026-12
reviewed_by: ""
---

Không phải lúc nào cũng có sáu điện tích. Trong @sec:wer-two-to-nine đã có những ion với bốn láng giềng. Bốn điểm có thể đứng quanh kim loại theo hai cách đáng kể: ở các đỉnh của một hình tứ diện, hoặc trong một hình vuông phẳng. Với mỗi cách, mô hình cho một bức tranh khác, và chẳng bức nào hoàn toàn mới. Bạn dựng được cả hai từ những thứ đã có trong tay.

## Nửa khối lập phương {#sec:cfs-half-a-cube}

Hình tứ diện khó vẽ trên các trục. Có một mẹo: đặt nó vào trong một khối lập phương.

::: figure fig:cfs-cube {fig=i2-04-cube-with-half-its-corners width=1}
Bên trái là tám điện tích ở các đỉnh của một khối lập phương. Bên phải, cứ hai đỉnh kề nhau thì một đỉnh bỏ trống, và bốn điện tích còn lại làm thành một hình tứ diện. Các trục x, y và z đi qua tâm các mặt, nên không điện tích nào nằm trên trục.
:::

Bây giờ hãy hỏi lại câu hỏi cũ. Đám mây nào nhắm vào điện tích? Trong hình bát diện, các điện tích đứng trên trục. Ở đây chúng đứng ở các đỉnh, xa các trục hết mức có thể. Những đám mây có thuỳ *trên* trục thì nhắm vào giữa một mặt trống. Như thế hẳn là rẻ.

Còn ba đám mây có thuỳ nằm giữa các trục? Chúng nhắm vào giữa một cạnh. Đó cũng không phải là một đỉnh. Nhưng gần đỉnh hơn.

::: figure fig:cfs-angles {fig=i2-04-no-cloud-aims-well width=1}
Một thuỳ lệch khỏi đỉnh gần nhất bao nhiêu. Bên trái là một đám mây của nhóm ba, nhìn từ bên cạnh: thuỳ lệch 35,3°. Bên phải là một đám mây của nhóm hai: thuỳ lệch 54,7°.
:::

Vậy không cái nào nhắm trúng. Nhóm ba lệch 35,3° và nhóm hai lệch 54,7°. Chỉ một hình vẽ này đã giải thích hai điều cùng một lúc.

- *Thứ tự bị lật ngược.* Nhóm ba nhắm gần các điện tích hơn, nên nhóm ba lên. Nhóm hai xuống.
- *Khe nhỏ hơn.* "Lệch ít" và "lệch nhiều hơn" không khác nhau bằng "nhắm vào" và "nhắm vào khoảng giữa". Và ở đây chỉ có bốn điện tích thay cho sáu.

## Bốn phần chín {#sec:cfs-four-ninths}

Nhỏ hơn bao nhiêu? Năm đám mây được dựng từ các bình phương như $x^2 - y^2$. Khả năng gặp electron ở một chỗ thì đi theo bình phương của biểu thức ấy, nên các luỹ thừa bậc bốn $x^4$, $y^4$ và $z^4$ xuất hiện. Ta chỉ cần có thế.

::: derivation der:cfs-four-ninths (Từ sáu điện tích trên trục đến bốn điện tích ở đỉnh)
*Bước 1: mỗi hướng một con số.* Một điện tích đứng theo hướng $(x, y, z)$, tức là đường thẳng có độ dài 1 kẻ từ kim loại. Với hướng ấy, lấy
$$q = x^4 + y^4 + z^4 - \tfrac{3}{5}.$$

*Bước 2: sao phải trừ $\tfrac35$?* Lấy trung bình của $x^4 + y^4 + z^4$ trên mọi hướng của một mặt cầu, bạn được đúng $\tfrac35$. Điện tích trải đều trên mặt cầu thì không tạo ra khe nào. Vậy ta bớt đi phần mà mặt cầu vốn có, và chỉ tính chỗ hơn kém. Thiếu bước này, kết quả sẽ sai.

*Bước 3: sáu điện tích trên trục.* Với một điện tích, $q = 1 - \tfrac35 = \tfrac25$. Với cả sáu, $6 \times \tfrac25 = \tfrac{12}{5}$.

*Bước 4: một đỉnh của khối lập phương.* Ở đây $x^2 = y^2 = z^2 = \tfrac13$. Vậy $x^4 + y^4 + z^4 = 3 \times \tfrac19 = \tfrac13$, và $q = \tfrac13 - \tfrac35 = -\tfrac{4}{15}$. Dấu trừ nói rằng thứ tự bị lật ngược. Độ lớn bằng hai phần ba của $\tfrac25$.

*Bước 5: bốn đỉnh.* $4 \times (-\tfrac{4}{15}) = -\tfrac{16}{15}$. Với cùng khoảng cách và cùng điện tích thì tỉ số là
$$-\tfrac{16}{15} : \tfrac{12}{5} = -\tfrac{4}{9} = -\qty{0.444}{}.$$

*Bước 6: cả khối lập phương.* Tám đỉnh cho gấp đôi, $-\tfrac89 = -0{,}889$.
:::

::: lean der:cfs-four-ninths
**Máy tính đã kiểm tra điều này.** Lean kiểm tra các phép cộng từ bước 3 đến bước 6: $\tfrac{12}{5}$, $-\tfrac{16}{15}$, và các tỉ số $-\tfrac49$ và $-\tfrac89$. Việc con số $q$ thay cho sức đẩy của một điện tích lên năm đám mây thì đưa vào làm giả thiết. Giá trị trung bình $\tfrac35$ của bước 2 cũng vậy.
:::

Còn một con đường thứ hai dẫn đến cùng những con số ấy, dài hơn và không cần mẹo: lấy từng đám mây trong năm cái, cộng lực đẩy của từng điện tích lên nó, rồi so sánh. Chúng tôi đã làm việc này bằng máy tính cho chương này. Kết quả là −0,444 và −0,889.

Bạn có thể nhớ nó là hai lần hai phần ba. Có bốn điện tích thay cho sáu, tức là $\tfrac23$. Mỗi điện tích đứng ở một chỗ chỉ có tác dụng bằng $\tfrac23$. Và $\tfrac23 \times \tfrac23 = \tfrac49$.

::: law law:cfs-tetrahedron (Bốn đỉnh của khối lập phương) {lean="none: một quy tắc, lí do nằm trong phần chứng minh ở trên"}
Với cùng những điện tích ở cùng khoảng cách, các mức d của hình tứ diện lật ngược so với hình bát diện, và khe là

$$\Delta_\mathrm{t} = \tfrac49\,\Delta_\mathrm{o}.$$

Không phức chất thật nào buộc phải theo con số này, vì phối tử thật không đứng ở cùng một khoảng cách khi có bốn và khi có sáu.
:::

::: figure fig:cfs-turned-over {fig=i2-04-tetrahedron-turns-it-over width=1}
Hình bát diện và hình tứ diện trên cùng một thang đo. Trung bình của hai bên là cùng một đường. Ở hình tứ diện, nhóm ba nằm ở +0,18 và nhóm hai ở −0,27, tính theo khe của hình bát diện.
:::

Ở đây trung bình cũng đứng yên. Có ba mức đi lên, nên chúng lên ít hơn: $3 \times 0{,}178 - 2 \times 0{,}267 = 0$. Hãy để ý các tên: $\mathrm{t_2}$ và $\mathrm{e}$, không có chữ g nhỏ. Chữ g dành cho những hình vẫn trông như cũ khi ta đưa mỗi điểm qua tâm sang phía bên kia. Hình tứ diện thì không như vậy.

::: pitfall
"Trong hình tứ diện, nhóm ba nhắm *vào* các phối tử." Chúng chỉ nhắm gần hơn. Không orbital d nào chỉ thẳng vào một đỉnh của khối lập phương. Khe của hình tứ diện nhỏ cũng vì thế.
:::

## Cobalt, xanh và hồng {#sec:cfs-cobalt}

::: figure fig:cfs-cobalt {fig=i2-04-cobalt-chloride-four width=1}
Hai ion cobalt(II) có cùng bảy electron d. Bên trái là bốn chloride trong hình tứ diện [@cod2107224], bên phải là sáu nước trong hình bát diện [@cod2204139]. Bên dưới là các khe đo được [@libretextscrystalfield2022].
:::

::: example ex:cfs-cobalt-four-against-six (Có phải bốn phần chín không?)
*Câu hỏi.* $\ce{[CoCl4]^2-}$ có khe 3300, còn $\ce{[Co(H2O)6]^2+}$ có khe $\qty{9300}{cm^-1}$. Hai số này có kiểm tra được quy tắc không?

*Tỉ số.* $3300/9300 = 0{,}35$.

*So sánh.* Quy tắc nói 0,44. Cũng gần, và ta dễ muốn nói "đại khái là đúng" rồi đi tiếp.

*Đừng vội.* Quy tắc nói về *cùng* một phối tử ở *cùng* một khoảng cách. Ở đây là chloride so với nước, và 227 pm so với 206 đến 210 pm. Ngoài hình dạng, còn hai thứ nữa đã đổi. Hai con số chỉ khớp nhau ở một điểm: với bốn láng giềng thì khe nhỏ hơn nhiều. Muốn kiểm tra thật sự, phải có bốn và sáu phối tử cùng loại ở cùng khoảng cách.
:::

Khe nhỏ dẫn đến một điều mà bạn có thể cất đi để dùng sau. Trong hình tứ diện, bước lên kệ trên rất rẻ. Không electron nào phải chen vào chung chỗ với một electron khác để tránh bước ấy. Chương 6 sẽ dùng đến điều này.

## Hai điện tích ra đi {#sec:cfs-two-go-away}

Bây giờ đến hình vuông. Hãy bắt đầu từ hình bát diện rồi cho hai điện tích đi xa dần, cái ở trên và cái ở dưới. Bốn cái ở lại trong mặt phẳng của x và y. Hãy nhìn năm đám mây và đoán xem mỗi cái sẽ thế nào.

- Những đám mây có thuỳ gần z bớt bị đẩy. Chúng đi xuống. Trước hết là $\mathrm{d}_{z^2}$, và một chút nữa là $\mathrm{d}_{xz}$ và $\mathrm{d}_{yz}$.
- Những đám mây nằm bẹt trong mặt phẳng vẫn có đủ bốn điện tích của mình. So với *trung bình* thì chúng đi lên.

::: figure fig:cfs-pull {fig=i2-04-pull-two-away width=1 interactive=pull-two-away}
Năm mức khi hai điện tích đi xa dần theo z. Ở mép trái, cả sáu đứng ở khoảng cách 1. Trung bình được giữ ở số không. Cột "đã đi hẳn" là các giá trị cho hình vuông. Tính với điện tích điểm và một đám mây của nickel(II); đây là mô hình, không phải số đo.
:::

Hai cái kệ đã thành bốn mức. Hãy theo cặp màu tím từ bên trái. Nó tách ra ngay lập tức, vì $\mathrm{d}_{z^2}$ và $\mathrm{d}_{x^2-y^2}$ chỉ bằng nhau chừng nào z còn giống x và y. Khi hai điện tích ở xa gấp 1,13 lần những cái kia thì $\mathrm{d}_{z^2}$ đã xuống thấp hơn $\mathrm{d}_{xy}$.

::: figure fig:cfs-square {fig=i2-04-square-in-four-levels width=1}
Từ hình bát diện đến hình vuông, tính bằng điện tích. Mức trên cùng đứng một mình. Khoảng cách xuống mức kế tiếp lại đúng bằng một $\Delta_\mathrm{o}$.
:::

Trong hình này có hai điều chắc chắn và một điều không.

*Chắc chắn:* $\mathrm{d}_{x^2-y^2}$ ở trên cùng, một mình. *Chắc chắn:* nó nằm trên $\mathrm{d}_{xy}$ đúng một $\Delta_\mathrm{o}$. Hai đám mây này đều nằm bẹt trong mặt phẳng và có cùng hình dạng, nên hai điện tích trên z đẩy chúng như nhau. Khi hai điện tích ấy đi mất, cả hai bớt đi như nhau, và khoảng cách giữ nguyên.

*Không chắc chắn:* thứ tự của các mức dưới. Với đám mây mà chúng tôi đã chọn, $\mathrm{d}_{z^2}$ ra thấp nhất. Với một đám mây cỡ khác, $\mathrm{d}_{xz}$ và $\mathrm{d}_{yz}$ có thể nằm thấp hơn nó. Trong sách, bạn sẽ gặp cả hai thứ tự. Không thứ tự nào là định luật.

::: figure fig:cfs-nickel-flat {fig=i2-04-nickel-cyanide-flat width=1}
Một hình vuông phẳng có thật: $\ce{[Ni(CN)4]^2-}$ trong tinh thể, nhìn từ trên xuống và nhìn từ bên cạnh. Không nguyên tử nào của ion lệch khỏi mặt phẳng quá 4 pm [@cod1527717]. Ion này có mặt ở đây chỉ vì hình dạng của nó; các muối của nó là chất độc.
:::

Nickel(II) có tám electron d. Bốn mức ở dưới, mỗi mức nhận hai, thế là tám. Mức trên cùng bỏ trống. Vậy một hình vuông, với một mức trên cùng cao và lẻ loi, rất hợp với một ion có tám electron, và phức chất phẳng hay gặp nhất ở d⁸: nickel(II), palladium(II), platinum(II). Đây là một gợi ý chứ không phải một chứng minh. Khi nào điều đó đủ, và khi nào nickel(II) lại thích sáu láng giềng hơn, thì còn phải biết giá của một cặp electron, nên câu hỏi ấy chờ đến Chương 6.

::: figure fig:cfs-check-levels {fig=i2-04-check-which-shape-which-levels width=1}
Cho @chk:cfs-levels. Ba kiểu xếp, đều với cùng những điện tích ở cùng khoảng cách. Đường đứt nét là trung bình.
:::

::: check chk:cfs-levels
@fig:cfs-check-levels có một hình bát diện, một hình tứ diện và một hình vuông, không ghi tên.

1. Cái nào là hình nào? Hãy nêu một dấu hiệu cho mỗi cái.
2. Ở hình nào thì mức cao nhất nằm xa trung bình nhất?
3. Trong kiểu A, hai mức dưới là những orbital nào?
4. Hãy cộng nhẩm năm mức của A, không dùng con số. Vì sao ba mức trên phải nằm gần trung bình hơn hai mức dưới?
:::
