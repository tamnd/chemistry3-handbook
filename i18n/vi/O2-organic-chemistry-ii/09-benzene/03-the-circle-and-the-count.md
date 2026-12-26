---
title: Hình tròn và phép đếm
source: content/O2-organic-chemistry-ii/09-benzene/03-the-circle-and-the-count.md
source_hash: 7a23186a
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu là con số tốt cho một vòng. Vậy bốn thì sao? Còn tám? Nếu bí mật chỉ là "các liên kết đôi trong một vòng khép kín", thì vòng bốn nguyên tử carbon có hai liên kết đôi cũng phải nằm thấp. Và vòng tám nguyên tử có bốn liên kết đôi thì phải còn tốt hơn nữa.

Các nhà hoá học đã tin một điều gần như thế suốt thời gian dài, và họ cố tạo ra cả hai. Vòng tám cạnh ra đời trước Thế chiến thứ nhất. Nó cư xử như một alkene bình thường [@wikipediacyclooctatetraene2026]. Vòng bốn cạnh thì khó có được hơn nhiều. Hễ hai phân tử gặp nhau là nó rơi vào những phân tử lớn hơn, và người ta chỉ nghiên cứu được nó khi nhốt nó lại ở dưới \qty{35}{K}, lạnh hơn nitơ lỏng rất nhiều [@wikipediacyclobutadiene2026].

Sáu thì được, còn bốn và tám thì không. Lí do nằm ở các mức của electron, và bạn có thể tìm ra các mức này bằng một cái compa.

## Một góc ở dưới cùng {#sec:bnz-corner-down}

Bạn cần một kết quả của hoá học lượng tử. Trong Tập Q1, nó được suy ra từ ma trận của vòng (@law:huc-ring). Ở đây ta dùng nó như một dụng cụ, và dụng cụ ấy vừa trên một miếng lót cốc.

::: law law:bnz-polygon (Hình tròn có một góc ở dưới) {lean="none: a drawing rule for the levels of a ring; it follows from law:huc-ring of Volume Q1"}
Vẽ một hình tròn và đặt cái vòng vào trong đó thành một đa giác đều, *có một góc ở dưới cùng*. Mỗi góc là một mức của đám mây. Tâm hình tròn là năng lượng α của một orbital p không có bạn. Bán kính là $2\beta$.
:::

Ở đây β là năng lượng mà hai láng giềng được lợi khi chia nhau một electron. Đó là một số âm, nên mức ở $\alpha + 2\beta$ nằm *thấp hơn* α. Trong các hình vẽ, ta đếm từ tâm theo đơn vị β và bỏ α ra ngoài: dưới cùng là 2, tâm là 0, và trên cùng sẽ là −2.

::: figure fig:bnz-corner-down {fig=o2-09-corner-down width=1}
Các vòng có từ ba đến tám góc, vòng nào cũng nằm trong cùng một hình tròn và có một góc ở dưới cùng. Độ cao của một góc là năng lượng của một mức. Các góc cao bằng nhau là các mức có cùng năng lượng.
:::

Cả sáu đa giác trong @fig:bnz-corner-down có gì chung? Có một góc ở dưới cùng, góc ấy luôn có mặt và luôn đứng một mình. Phía trên nó, các góc đi thành *cặp*, trái và phải cao bằng nhau. Chỉ vòng có số góc chẵn mới có thêm một góc đứng một mình, ở trên cùng.

Bây giờ hãy điền electron. Mức thấp nhất nhận hai. Mỗi cặp mức nhận bốn. Vậy một vòng *đầy trọn một tầng* với 2, với 2 + 4 = 6, với 2 + 4 + 4 = 10, và cứ thế tiếp. Đó là các số 2, 6, 10, 14.

::: example ex:bnz-levels (Sáu góc và bốn góc)
*Hãy tìm các mức của vòng sáu cạnh và của vòng bốn cạnh, rồi điền vào mỗi nguyên tử carbon một electron.*

*Sáu góc.* Một góc ở dưới cùng, tại 2. Hai góc kế tiếp nằm xa thêm 60 độ theo hình tròn, và độ cao của chúng là $2\cos 60° = 1$. Rồi đến hai góc ở $2\cos 120° = -1$, và góc cuối ở trên cùng, tại −2. Các mức là 2, 1, 1, −1, −1, −2.

*Điền sáu electron.* Hai electron vào mức 2, và bốn electron vào hai mức ở 1. Cả sáu nằm dưới tâm, và cặp mức đã đầy (@fig:bnz-six-levels).

*Bốn góc.* Các mức là 2, 0, 0, −2. Hai mức ở giữa nằm *đúng tại* tâm.

*Điền bốn electron.* Hai electron vào mức 2. Hai electron kia gặp hai mức cùng năng lượng, nên mỗi electron lấy một mức và đứng một mình, với cùng một spin. Hai mức đầy một nửa: đó là hình ảnh của một hạt sẵn sàng phản ứng với bất cứ thứ gì.

*Kiểm tra.* Tổng của mọi mức phải bằng 0, vì mức này được lợi bao nhiêu thì mức kia mất bấy nhiêu. Với sáu góc: $2 + 1 + 1 - 1 - 1 - 2 = 0$. Với bốn góc: $2 + 0 + 0 - 2 = 0$.
:::

::: figure fig:bnz-six-levels {fig=o2-09-six-levels-six-electrons width=1}
Các mức của benzene cùng sáu electron của chúng. Cả ba mức đã đầy nằm dưới đường chấm, tức năng lượng của một orbital p không có bạn.
:::

Hãy chơi với @fig:bnz-polygon-levels. Lấy từng vòng, đưa từng electron vào, và tìm những con số mà ở đó mọi thứ đều đầy và không có gì đầy một nửa.

::: figure fig:bnz-polygon-levels {fig=o2-09-polygon-levels width=1 interactive=polygon-levels}
Các mức tìm từ hình tròn, có các electron. Trên màn hình, bạn chọn vòng và số electron, rồi đọc năng lượng của đám mây theo đơn vị β. Trên giấy là vòng sáu cạnh có sáu electron.
:::

## Hai β cho một vòng khép kín {#sec:bnz-two-beta}

Benzene được lợi bao nhiêu, tính theo đơn vị β? Hãy cộng lại.

::: derivation der:bnz-two-beta (Tám so với sáu) {lean="none: sums of the levels of a model; the levels come from law:bnz-polygon"}
*Cái vòng.* Hai electron ở 2 và bốn electron ở 1 cho
$$ 2 \times 2 + 4 \times 1 = 8. $$
Vậy đám mây của benzene có năng lượng $6\alpha + 8\beta$.

*Ba liên kết đôi chưa từng gặp nhau.* Một liên kết đôi có hai orbital p và hai mức, ở 1 và ở −1. Hai electron của nó nằm ở 1, nên nó có $2\alpha + 2\beta$. Ba liên kết đôi có $6\alpha + 6\beta$.

*Hiệu* là
$$ 8\beta - 6\beta = 2\beta. $$ {#eq:bnz-two-beta}
Vì β âm, cái vòng nằm thấp hơn.
:::

Hai β chính là khoảng hụt của trang đầu, nhìn từ phía bên kia. Đưa số đo 150 kJ/mol vào, thì một β sẽ là 75 kJ/mol. Đừng mang con số này sang các câu hỏi khác! Từ màu sắc, người ta tìm ra một β lớn hơn nhiều. Mô hình bỏ qua nhiều thứ, và mỗi phép đo trả giá cho điều đó theo cách riêng (@sec:huc-what-beta-hides). Thứ ta giữ lại là *dấu* và *kiểu xếp*.

## Cái vòng thất bại {#sec:bnz-four-fails}

Bây giờ hãy làm như thế với bốn electron trong vòng bốn cạnh (@fig:bnz-four-levels). Tổng là $2 \times 2 + 2 \times 0 = 4$. Hai liên kết đôi riêng rẽ cũng có $2 \times 2 = 4$. Phần lợi bằng 0.

::: figure fig:bnz-four-levels {fig=o2-09-four-levels-four-electrons width=1}
Các mức của một hình vuông bốn nguyên tử carbon, trên giấy. Hai electron cuối đứng một mình, trong hai mức có năng lượng của một orbital p không có bạn. Cái vòng chẳng được lợi gì.
:::

Bằng 0 nghe có vẻ vô hại. Nhưng một mạch *hở* bốn nguyên tử carbon có hai liên kết đôi thì có 4,47, vậy mạch tốt hơn vòng. Khép mạch lại thì phải trả giá. Hãy so với sáu nguyên tử: mạch có 6,99 còn vòng có 8. Ở đó, khép mạch là có lợi.

::: figure fig:bnz-ring-or-chain {fig=o2-09-ring-against-chain width=1}
Một mạch được hay mất bao nhiêu khi khép thành vòng, theo đơn vị β, với một electron cho mỗi nguyên tử carbon. Trên đường kẻ thì vòng tốt hơn, dưới đường kẻ thì mạch tốt hơn.
:::

@fig:bnz-ring-or-chain cho thấy một đường gấp khúc: 6 đi lên, 10 và 14 đi lên, 4 đi xuống. (Vòng tám cạnh đứng cao hơn đường kẻ một chút, vậy mà vẫn không được. Nếu một vòng phẳng gần như không được lợi gì, thì chỉ một rắc rối nhỏ cũng đủ làm nó cong đi, và lát nữa bạn sẽ thấy rắc rối ấy.)

Một phân tử làm gì khi dạng hình vuông không cho nó lợi lộc gì? Nó rời hình vuông. Cyclobutadiene là một *hình chữ nhật*, có hai liên kết ngắn và hai liên kết dài (@fig:bnz-rectangle).

::: figure fig:bnz-rectangle {fig=o2-09-cyclobutadiene-is-a-rectangle width=1}
Hai vòng đã chọn khác nhau. Vòng sáu cạnh có sáu liên kết bằng nhau. Vòng bốn cạnh có hai liên kết ngắn và hai liên kết dài, nên hai hình vẽ của nó là hai phân tử, và giữa chúng là mũi tên phản ứng.
:::

Hãy nhìn các mũi tên trong hình này, vì chúng nói một điều dễ bỏ sót. Với benzene, ↔ nối hai hình vẽ của *một* phân tử. Với cyclobutadiene, các nguyên tử trong hai hình vẽ nằm ở những chỗ khác nhau. Đó là hai phân tử, và ⇌ là dấu đúng. Vậy hình dung của Kekulé năm 1872, hai dạng đổi qua đổi lại, rốt cuộc lại đúng, cho một cái vòng mà ông chưa từng thấy.

Còn vòng tám cạnh? Một vòng phẳng tám góc có các góc 135°. Nguyên tử carbon có ba bạn thì hợp nhất với 120°, nên vòng có lí do để cong, và các electron không cho nó lí do nào để nằm phẳng. Nó cong thành hình cái bồn tắm, với các góc 126,1° [@wikipediacyclooctatetraene2026]. Hãy xoay nó trong @fig:bnz-tub.

::: figure fig:bnz-tub {fig=o2-09-bent-ring-of-eight width=1 interactive=bent-ring-of-eight}
Cyclooctatetraene, một vòng tám cạnh có bốn liên kết đôi. Nó có dáng một cái bồn tắm. Các orbital p của hai liên kết đôi láng giềng chỉ về những hướng khác nhau, lệch nhau 58°. Trên màn hình, bạn xoay nó, và có thể đặt một vòng phẳng bên cạnh.
:::

Trong cái bồn, các orbital p của một liên kết đôi bị vặn so với các orbital p của liên kết đôi kế bên. Với các góc 126,1° trong vòng, góc vặn là 58°, và mất khoảng một nửa sự xen phủ. Vậy có bốn liên kết đôi bình thường, dài và ngắn xen kẽ, và chúng làm những gì liên kết đôi vẫn làm. Chúng cũng cho ra đủ nhiệt khi gặp hydrogen, và bạn sẽ làm việc với lượng nhiệt này trong phần bài tập.

## Bốn câu hỏi {#sec:bnz-four-questions}

Bây giờ đã đủ mọi thứ. Hãy đặt cho trường hợp tốt một cái tên.

::: definition def:bnz-aromaticity (Tính thơm) {lean="none: a definition, with nothing to prove"}
**Tính thơm** là độ bền thêm của một vòng orbital p phẳng và khép kín, có các electron lấp đầy mọi mức ở dưới tâm hình tròn và không để mức nào đầy một nửa. Một phân tử hay ion có vòng như thế được gọi là *thơm*.
:::

::: law law:bnz-four-questions (Bốn câu hỏi cho một vòng) {lean="none: a working rule for molecules; the count in question 4 is law:huc-four-n-plus-two of Volume Q1"}
Một vòng là thơm nếu bạn trả lời được "có" bốn lần.

1. Có một *vòng khép kín* không?
2. Vòng có *phẳng* không, hoặc có thể phẳng không?
3. *Mỗi* nguyên tử của vòng có một orbital p đứng thẳng trên vòng không?
4. Trong các orbital p này có $4n + 2$ electron không, với $n = 0, 1, 2, \ldots$, tức là 2, 6, 10, 14 và cứ thế tiếp?
:::

Các số trong câu 4 là những số bạn đã tìm ra bằng hình tròn. Hãy hỏi theo thứ tự này, và dừng lại ở câu trả lời "không" đầu tiên. @fig:bnz-path vẽ các câu hỏi thành bốn cái cổng.

::: figure fig:bnz-path {fig=o2-09-four-questions-path width=1}
Bốn cái cổng. Vòng nào qua hết mọi cổng thì thơm. Ở mỗi cổng, một phân tử bị trả về, và nó đứng dưới cái cổng nơi nó phải dừng.
:::

Nhiều người đếm trước, vì đếm thì dễ. Khi ấy vòng bảy cạnh có ba liên kết đôi trông như thơm, vì nó có sáu electron. Nhưng một nguyên tử carbon của nó có bốn liên kết đơn và không có orbital p nào để góp. Vòng electron bị cắt ở đó. Câu hỏi thứ ba chặn nó lại.

Nếu ta giúp nó thì sao? Hãy lấy một nguyên tử hydrogen khỏi nguyên tử carbon này, *cùng với cặp electron của liên kết*. Bây giờ nguyên tử carbon có một orbital p trống. Vòng đã khép kín, có bảy chỗ, sáu electron và một điện tích dương. Đó là ion của Doering và Knox (@sec:huc-ions-of-rings), và các muối của nó cất giữ được.

Ở vòng năm cạnh thì ngược lại (@fig:bnz-ions). Cyclopentadiene có hai liên kết đôi và một nguyên tử carbon có bốn liên kết đơn. Hãy lấy đi một nguyên tử hydrogen *không kèm* cặp electron, tức là lấy một proton. Cặp electron ở lại trong một orbital p. Bốn cộng hai là sáu.

::: figure fig:bnz-ions {fig=o2-09-rings-with-a-charge width=1}
Hai vòng trở nên thơm nhờ một điện tích. Vòng năm cạnh cho đi một proton và giữ lại cặp electron. Vòng bảy cạnh cho đi một nguyên tử hydrogen cùng cặp electron. Cả hai kết thúc với sáu electron.
:::

Điều này hiện ra trong một con số. So với các liên kết C−H, cyclopentadiene là một acid mạnh. Số p$K_\mathrm{a}$ của nó là 16, gần bằng của nước [@wikipediacyclopentadiene2026]. Một nguyên tử hydrogen bình thường ở liên kết đôi, như trong ethene, có 44 (@sec:whe-orbital). Đó là 28 luỹ thừa của mười, và việc đếm được sáu góp một phần lớn vào đó.

::: example ex:bnz-ring-of-three (Vòng nhỏ nhất)
*Vòng ba nguyên tử carbon mang điện tích dương, $\ce{C3H3+}$, có thơm không?*

*Vòng khép kín?* Có, ba nguyên tử carbon.

*Phẳng?* Ba điểm luôn nằm trên một mặt phẳng. Có.

*Mỗi nguyên tử một orbital p?* Hai nguyên tử thuộc về liên kết đôi, và nguyên tử thứ ba có một orbital p trống, vì nó mang điện tích dương. Có.

*Phép đếm.* Chỉ có hai electron của liên kết đôi. Với $n = 0$, quy tắc đòi 2. Có.

*Kiểm tra bằng hình tròn.* Một tam giác có một góc ở dưới có các mức 2, −1 và −1. Hai electron ở 2 cho 4, còn liên kết đôi có một láng giềng trống mà nó không chạm tới thì có 2. Phần lợi là $2\beta$, bằng của benzene. (Với *thêm hai electron*, ion mang dấu trừ sẽ phải đặt chúng ở −1, phía trên tâm. Ở đó không có lợi gì.)
:::

::: check chk:bnz-test
1. Hãy thử sáu vòng trong @fig:bnz-check-rings bằng bốn câu hỏi. Với mỗi câu trả lời "không", hãy nói câu hỏi nào đã cho nó.
2. Một vòng phẳng *chín* nguyên tử carbon phải có bao nhiêu electron thì mới thơm, nếu nó mang một điện tích, dương hoặc âm? Đó là điện tích nào trong hai loại?
3. Vòng tám cạnh có thể nhận hai electron và thành $\ce{C8H8^{2-}}$, một ion phẳng. Hãy giải thích bằng hình tròn.
4. Một người bạn đếm electron của vòng tám cạnh và nói: "Tám là số chẵn, nên electron nào cũng có bạn, nên mọi thứ đều ổn." Vế nào của câu này sai?
:::

::: figure fig:bnz-check-rings {fig=o2-09-check-test-six-rings width=1}
Dùng cho câu hỏi 1. Sáu vòng, vài vòng mang điện tích.
:::
