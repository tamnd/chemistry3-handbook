---
title: Những cú va vào thành hộp
source: content/P1-general-chemistry-the-structure-of-matter/13-the-crowd-in-the-box/03-hits-on-a-wall.md
source_hash: 739c2771
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chất khí có một định luật. Cần ít nhất những gì để có được định luật ấy? Hãy lấy một chiếc hộp và bốn mươi quả cầu, rồi ném các quả cầu vào. Đừng nói với chúng về áp suất, về nhiệt độ, hay về Boyle.

Bạn làm được việc này trên giấy. Cho mỗi quả cầu khối lượng của một phân tử nitơ, và tốc độ như của những phân tử ấy ở 300 K. Mục tiếp theo nói các tốc độ này từ đâu ra. Mỗi quả cầu bay thẳng cho đến khi gặp một mặt thành. Ở đó nó nảy lại và không mất chút năng lượng nào. Toàn bộ quy tắc chỉ có thế. Đầu bên phải của hộp là một pit-tông, và bạn ngồi bên cạnh nó để ghi sổ. Với mỗi cú va, bạn ghi lại thời điểm, và pit-tông bị đẩy mạnh đến đâu.

@fig:gas-press-the-box cho thấy hai cuốn sổ như thế. Hãy nhìn cuốn thứ nhất. Các cú va đến không theo trật tự nào, có cú mạnh có cú nhẹ. Trung bình có 200 cú trong một nanô giây, tức là một phần tỉ của một giây. Rồi hãy đẩy pit-tông vào cho đến khi hộp chỉ còn dài một nửa. Các vạch dày lên gấp đôi, và chúng không cao thêm.

::: figure fig:gas-press-the-box {fig=p1-13-press-the-box width=1 interactive=press-the-box}
Bốn mươi quả cầu ở 300 K, trước và sau khi đẩy pit-tông. Mỗi vạch là một cú va trong 100 ps, và chiều cao của vạch là độ mạnh của cú đẩy ấy. Lúc bắt đầu là mô phỏng: vị trí và tốc độ của các quả cầu được gieo ngẫu nhiên. Từ đó trở đi, đường đi của từng quả được tính ra. Hộp cao 20 nm và sâu 3,45 nm.
:::

Đó chính là định luật Boyle, mà không ai đặt nó vào. Bây giờ bạn cũng nói được nó có nghĩa gì. Khi chỉ còn một nửa chỗ, quả cầu chỉ có một nửa quãng đường đến pit-tông, nên nó quay lại nhiều gấp đôi. Nó vẫn nhanh như trước, nên mỗi cú va vẫn mạnh như trước. Số cú va gấp đôi, mỗi cú đẩy như cũ: áp suất gấp đôi.

Còn cuộc bỏ phiếu ở đầu chương? Các quả cầu không phồng lên, và chúng không tì vào nhau. Chúng bay khắp nơi và đập vào thành, và thế là đủ. Chiếc xe đạp của bạn đứng trên những cú va.

## Một quả cầu, hai mặt thành

Những vạch trên một trục thì tốt cho mắt nhìn. Muốn có một công thức, hãy theo dõi một quả cầu, như trong @fig:gas-one-molecule-two-walls.

::: figure fig:gas-one-molecule-two-walls {fig=p1-13-one-molecule-two-walls width=1}
Trái: một quả cầu đi qua đi lại trong hộp, vừa đi vừa lên xuống. Mỗi cú va vào mặt phải cho một cú đẩy. Phải: khi va chạm, vận tốc hướng vào thành đổi chiều, còn vận tốc dọc theo thành giữ nguyên.
:::

:::: derivation der:gas-hits (Từ một quả cầu đến một chất khí) {lean="none: the physics is in the assumptions, and the rest is a product and a sum"}
Hộp có thể tích $V$ và chiều dài $l$, nên mỗi mặt ở hai đầu có diện tích $V/l$. Một quả cầu khối lượng $m$ bay trong đó. Hãy tách vận tốc của nó thành $v_x$ hướng về mặt phải, và $v_y$, $v_z$ dọc theo mặt ấy.

1. *Một cú va.* Ở mặt thành, $v_x$ trở thành $-v_x$. Động lượng là khối lượng nhân vận tốc. Quả cầu có động lượng $mv_x$ hướng vào thành, và bây giờ nó có $-mv_x$. Mặt thành nhận phần chênh lệch, $2mv_x$.
2. *Bao lâu một lần?* Quả cầu phải đi đến mặt trái rồi quay lại, một quãng đường $2l$. Việc đó mất thời gian $2l/v_x$. Trên đường đi, quả cầu có lên xuống thế nào cũng không làm thay đổi gì.
3. *Lực.* Lực là động lượng được trao trong mỗi giây. Trung bình, nó bằng
$$ \frac{2mv_x}{2l/v_x} = \frac{mv_x^2}{l}. $$
4. *Mọi quả cầu.* Với $N$ quả cầu, bạn cộng $N$ số hạng như thế. Viết $\overline{v_x^2}$ cho trung bình của $v_x^2$ trên mọi quả cầu. Lực là $Nm\,\overline{v_x^2}/l$. Áp suất là lực trên mỗi đơn vị diện tích. Hãy chia cho diện tích $V/l$, và chiều dài triệt tiêu:
$$ pV = Nm\,\overline{v_x^2}. $$
5. *Ba hướng.* Với mỗi quả cầu, $v^2 = v_x^2 + v_y^2 + v_z^2$. Đám đông không có lí do gì để thích một hướng hơn, nên ba trung bình bằng nhau, và mỗi cái bằng một phần ba của $\overline{v^2}$:
$$ pV = \tfrac13\,N m\,\overline{v^2}. $$ {#eq:gas-hits}
::::

Hãy nhìn lại bước 3 một lần nữa. Vì sao tốc độ được bình phương? Một quả cầu nhanh gấp đôi thì đập *mạnh* gấp đôi, và nó quay lại cũng *sớm* gấp đôi. Tốc độ được tính hai lần.

Một bạn đọc cẩn thận có hai điều phản đối. Điều thứ nhất: các quả cầu còn gặp nhau trên đường, và khi ấy không quả nào đi trọn vòng của mình. Đúng thế. Nhưng khi hai quả cầu như nhau gặp nhau đối đầu, chúng đổi vận tốc cho nhau. Quả thứ hai đi tiếp từ chỗ quả thứ nhất dừng lại, và mặt thành không nhận ra sự thay thế (@fig:gas-balls-swap). Ở những góc khác, chúng vẫn chia nhau cùng một lượng chuyển động. Vậy các cuộc gặp làm thay đổi quả nào đập vào thành, chứ không làm thay đổi đám đông đẩy mạnh đến đâu, miễn là các quả cầu nhỏ so với kẽ hở giữa chúng. Khi chúng không nhỏ, quy tắc bị sai, và @sec:real-gases trở lại chuyện này.

::: figure fig:gas-balls-swap {fig=p1-13-balls-swap width=1}
Hai quả cầu như nhau, một nhanh và một chậm, vẽ ở những thời điểm cách đều. (a) Chúng gặp nhau, và mỗi quả nhận vận tốc của quả kia. (b) Chúng bay xuyên qua nhau. Hãy chỉ nhìn vào mặt thành: trong cả hai hình, có một quả cầu đến cùng lúc và với cùng tốc độ.
:::

Điều thứ hai: một mặt thành thật thì không nhẵn. Nó làm từ những nguyên tử đang rung, và một phân tử có thể rời đi nhanh hơn hoặc chậm hơn lúc đến. Nếu thành cũng ấm như chất khí thì tính trung bình, các phần được và phần mất ấy bù nhau.

::: example ex:gas-how-fast (Một tốc độ lấy từ cái cân)
Một lít nitơ ở 25 °C và $p = \const[4]{p_std}$ có khối lượng \qty{1.130}{g} [@webbook2026, nitrogen, isobar at 1 bar]. Các phân tử của nó nhanh đến đâu? Trong @eq:gas-hits, $Nm$ là khối lượng của toàn bộ chất khí, và chia cho $V$ thì đó là khối lượng riêng, $\rho = \qty{1.130}{g/L}$. Vậy $\overline{v^2} = 3p/\rho$. Lấy căn, bạn có tốc độ ứng với trung bình của các bình phương:
$$ \sqrt{\frac{3p}{\rho}} = \qty{515}{m/s}. $$
Như thế là năm sân bóng đá trong một giây. Để có nó, bạn cần một cái cân và một áp kế, không cần đồng hồ bấm giờ.
:::

## Vì sao bạn không nghe thấy?

Tay bạn cảm thấy không khí như một sức ép đều đặn, nếu có cảm thấy gì. Còn cuốn sổ bên cạnh pit-tông thì lộp độp. @fig:gas-hits-make-a-line cho thấy cái này trở thành cái kia ra sao.

::: figure fig:gas-hits-make-a-line {fig=p1-13-hits-make-a-line width=1}
Áp suất lên cùng một pit-tông, đo đi đo lại. Mỗi điểm là trung bình trong khoảng thời gian ghi ở dưới. Khi mỗi lần đo kéo dài 10 ps, áp kế nhảy loạn. Khi đo lâu gấp một nghìn lần, nó vẽ ra một đường thẳng. Các cú va là mô phỏng, với bốn mươi quả cầu của chiếc hộp đầu tiên.
:::

Mười picô giây mang đến khoảng hai cú va, và có khi không có cú nào. Mười nanô giây mang đến hai nghìn cú, và những cú mạnh bù cho những cú nhẹ. Bây giờ hãy làm pit-tông to như pit-tông thật. Mặt thành trong hình có 69 nm². Trên mỗi xentimét vuông da của bạn, không khí tạo ra khoảng $3\times10^{23}$ cú va trong mỗi giây, tức là nửa mol. Không áp kế nào và không dây thần kinh nào đếm nhanh được như thế. Còn lại chỉ là một sức đẩy trông hoàn toàn tĩnh lặng.

## Nóng hơn mà ít cú va hơn

Hãy làm nóng chất khí và để pit-tông lùi ra, sao cho áp suất giữ nguyên như cũ. Bây giờ các phân tử có đập vào pit-tông nhiều lần hơn không? Phần lớn mọi người nói có. Nóng là hỗn loạn, và hỗn loạn là nhiều cú va hơn. Hãy tự quyết định trước khi nhìn @fig:gas-same-push-fewer-hits.

::: figure fig:gas-same-push-fewer-hits {fig=p1-13-same-push-fewer-hits width=1 interactive=same-push-fewer-hits}
Cùng bốn mươi quả cầu ấy ở 300 K và ở 600 K, với cùng một áp suất. Hộp nóng dài gấp đôi. Mỗi vạch là một cú va vào pit-tông trong 100 ps, và chiều cao của vạch là độ mạnh của cú đẩy.
:::

Khí nóng tạo ra *ít* cú va hơn. Phải như thế, và nhìn vào cú đẩy thì bạn thấy vì sao. Các quả cầu nóng bay nhanh hơn, nên mỗi cú va mạnh hơn. Nếu chúng còn đến thường xuyên hơn nữa thì áp suất sẽ tăng, và pit-tông sẽ không đứng yên. Nó lùi ra cho đến khi các cú va đủ thưa.

Chúng nhanh hơn bao nhiêu? Theo @eq:gas-ideal-count, vế trái của @eq:gas-hits tăng gấp đôi từ 300 K đến 600 K. Vậy $\overline{v^2}$ tăng gấp đôi, và tốc độ tăng $\sqrt2$ lần, khoảng 1,41. Bảng sau đặt bốn thay đổi cạnh nhau.

| Thay đổi | số cú va trong mỗi giây | độ mạnh của một cú | áp suất |
| --- | --- | --- | --- |
| Một nửa thể tích, cùng $T$ | × 2 | × 1 | × 2 |
| Số phân tử gấp đôi, cùng $V$ và $T$ | × 2 | × 1 | × 2 |
| Nhiệt độ gấp đôi, cùng $V$ | × 1,41 | × 1,41 | × 2 |
| Nhiệt độ gấp đôi, cùng $p$ | × 0,71 | × 1,41 | × 1 |

Còn một hình ảnh sai phải dẹp đi. Chất khí nở ra khi nóng, nhưng các phân tử của nó thì không. Trong @fig:gas-swelling-is-wrong, cả hai hộp chứa cùng mười phân tử có cùng kích thước. Thứ đã tăng lên là tốc độ.

::: figure fig:gas-swelling-is-wrong {fig=p1-13-swelling-is-wrong width=1}
Không khí của cùng một chiếc hộp ở 150 K và ở 600 K, mỗi phân tử có một mũi tên cho vận tốc của nó. Các mũi tên dài gấp đôi, và các phân tử giữ nguyên kích thước. Nếu có lúc bạn thấy một hình vẽ có các phân tử béo hơn trong hộp nóng thì hình ấy sai.
:::

Còn một câu đố chưa giải, và nó khó hơn trước. Độ mạnh của một cú va là $2mv_x$. Một phân tử carbon dioxide có khối lượng gấp mười một lần một nguyên tử helium, nên nó phải đẩy mạnh hơn. Nhưng hai chất khí lại đẩy như nhau. Phải có một thứ gì đó bù cho khối lượng, và bạn đã có đủ mọi mảnh ghép để tìm ra nó.

::: check chk:hits-on-a-wall
1. Bạn tăng gấp đôi chiều dài của hộp và giữ nguyên các quả cầu cùng tốc độ của chúng. Số cú va vào pit-tông thay đổi ra sao, và độ mạnh của một cú va thay đổi ra sao?
2. Một quả cầu bay lên xuống đúng dọc theo mặt pit-tông. Nó góp bao nhiêu vào áp suất lên pit-tông?
3. Một chất khí trong hộp kín được làm nóng từ 300 K lên 1200 K. Các cú va mạnh lên gấp mấy lần, và nhiều lên gấp mấy lần?
4. Có người nói: "Các phân tử trong lốp lúc nào cũng đẩy thành lốp ra, như một chiếc lò xo." Bạn sẽ trả lời thế nào?
:::
