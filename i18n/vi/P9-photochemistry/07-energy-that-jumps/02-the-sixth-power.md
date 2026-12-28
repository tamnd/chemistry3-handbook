---
title: Luỹ thừa sáu
source: content/P9-photochemistry/07-energy-that-jumps/02-the-sixth-power.md
source_hash: 7fcdbb87
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy treo hai con lắc dài bằng nhau trên một sợi dây chùng và đẩy con lắc thứ nhất. Sau một lúc nó đứng yên, còn con lắc thứ hai đung đưa. Không ai ném gì từ con lắc này sang con lắc kia. Sợi dây đã mang một lực kéo nhỏ, hết lần này đến lần khác, đúng nhịp.

Hai phân tử làm một điều tương tự, và sợi dây của chúng là một điện trường.

## Hai ăng-ten nhỏ {#sec:rul-antennas}

Một phân tử kích thích có khả năng phát sáng có một đám mây electron đu đưa được. Đó là moment lưỡng cực chuyển mức của nó (@def:jmp-transition-dipole). Quanh một điện tích đu đưa có một trường, và trường ấy đu đưa theo cùng nhịp. Một phân tử ở gần cảm thấy nó. Nếu phân tử ấy có một bước chuyển cùng nhịp, lần nào nó cũng được đẩy đúng lúc, và nó có thể lấy năng lượng sang.

::: figure fig:rul-antennas {fig=p9-07-two-small-antennas width=1}
Hai ăng-ten nhỏ. Trường của bên cho mạnh ở sát nó và giảm nhanh. Bên nhận đứng trong trường gần này. Những sóng sẽ bay đi thành ánh sáng dài hàng trăm nanômét, dài hơn nhiều so với bề ngang của cả hình. Hình vẽ minh hoạ.
:::

Bạn biết những cặp như thế ở trong nhà. Cuộn dây trong bàn chải đánh răng điện nằm cách một cuộn dây khác trong đế của nó vài milimét. Năng lượng sang được, và không sóng vô tuyến nào phải bay qua phòng. Đem bàn chải sang phòng bên thì nó không được sạc. Gần một ăng-ten có một trường không bao giờ rời nó. Ở đó trường ấy mạnh hơn sóng rất nhiều, và nó hết sớm hơn rất nhiều.

Sớm đến đâu? Năng lượng giữa hai lưỡng cực giảm theo luỹ thừa ba của khoảng cách (@eq:sti-two-dipoles). Nhưng ta cần một tốc độ, tức là một cơ hội cho mỗi giây. Một cơ hội đi theo *bình phương* của thứ gây ra nó (@sec:jmp-square). Luỹ thừa ba, lấy hai lần, là luỹ thừa sáu.

::: figure fig:rul-third-power-twice {fig=p9-07-third-power-twice width=1}
Vì sao là luỹ thừa sáu. Ở khoảng cách gấp đôi, lực kéo giữa hai lưỡng cực còn một phần tám. Tốc độ đi theo bình phương của nó, và đó là một phần sáu mươi tư.
:::

Đây không phải là một chứng minh. Suy ra cho đầy đủ thì cần lí thuyết lượng tử của hai phân tử, và chúng tôi không trình bày ở đây. Theodor Förster đã làm việc ấy, và ông công bố nó năm 1948 [@forster1948]. Kết quả thì ngắn.

:::: law law:rul-forster (Định luật Förster) {evidence=xp:rul-tuned-overlap lean="none: một định luật của tự nhiên, từ lí thuyết lượng tử của hai lưỡng cực"}
Một phân tử kích thích có thể trao năng lượng của mình cho một phân tử bên cạnh mà không cần photon và không cần chạm vào nhau, qua trường giữa hai moment lưỡng cực chuyển mức. Đó là **sự truyền năng lượng Förster**. Hằng số tốc độ của nó giảm theo luỹ thừa sáu của khoảng cách $r$ giữa hai bên:

$$ k_\mathrm{T} = \frac{1}{\tau_0}\left(\frac{R_0}{r}\right)^6 . $$ {#eq:rul-rate}

Ở đây $\tau_0$ là thời gian sống của bên cho khi không có bên nhận, và $R_0$ là một khoảng cách thuộc về cặp ấy.
::::

Hãy nhìn dạng của định luật. Nó so sánh. Phía trước là $1/\tau_0$, tổng của mọi lối ra cũ. Phía sau là một con số thuần tuý cho biết lối mới nhanh hơn bao nhiêu lần. Ở $r = R_0$ con số ấy là một. Khi đó cú nhảy nhanh bằng tất cả các lối còn lại cộng lại, và một nửa số phân tử đi theo nó.

::: definition def:rul-forster-distance (Khoảng cách Förster)
**Khoảng cách Förster** $R_0$ của một cặp là khoảng cách mà ở đó một nửa năng lượng nhảy sang. Với phần lớn các cặp mà người ta dùng, nó nằm giữa 2 và 10 nm [@mathur2023].
:::

Có ba lời nhắc về kí hiệu này. Nó không phải là kích thước của một phân tử. Nó thuộc về một *cặp*: cùng một bên cho sẽ có $R_0$ khác khi đi với một bên nhận khác. Và nó không liên quan gì đến độ dài liên kết từng được gọi là $R_0$ trong P5.

Trong tiếng Anh sự kiện này thường được gọi là FRET. Chữ F là Förster. Có người đọc nó thành "fluorescence" (sự huỳnh quang), và đó là một cái bẫy, vì sự huỳnh quang chính là thứ *không* nhảy.

## Từ một tốc độ đến một phần {#sec:rul-share}

Bây giờ là cuộc chạy đua. Cú nhảy là thêm một cánh cửa, và ta biết cửa ấy rộng bao nhiêu.

::: derivation der:rul-share (Phần nhảy sang ở một khoảng cách) {lean="none: đặt một tốc độ vào một phần"}
**Ta muốn gì.** Phần $\Phi_\mathrm{T}$ của các phân tử bên cho bị kích thích trao năng lượng của mình đi, khi bên nhận đứng ở khoảng cách $r$.

**Bước 1.** Phần ấy là hằng số tốc độ của cú nhảy chia cho tổng của tất cả (@eq:rul-share-of-rates).

**Bước 2.** Đặt @eq:rul-rate vào. Mỗi số hạng đều có hệ số $1/\tau_0$, và nó biến mất:
$$ \Phi_\mathrm{T} = \frac{(R_0/r)^6}{1 + (R_0/r)^6} . $$

**Bước 3.** Nhân cả trên và dưới với $(r/R_0)^6$:
$$ \Phi_\mathrm{T} = \frac{1}{1 + (r/R_0)^6} . $$ {#eq:rul-share}

**Kiểm tra.** Với $r = 0$ phần ấy là một, với $r = R_0$ nó là một nửa, và với $r$ lớn nó tiến về 0.
:::

Chỉ có tỉ số $r/R_0$ là đáng kể. Thời gian sống đã biến khỏi công thức, vì nó có mặt như nhau trong tốc độ của cú nhảy và trong tốc độ của các đối thủ.

::: example ex:rul-near-and-far (Gần và xa)
*Câu hỏi.* Phần nhảy sang lớn bao nhiêu ở 0,5; 0,8; 1; 1,25 và 2 lần khoảng cách Förster?

*Đoán trước đã.* Ở một nửa khoảng cách, cú nhảy phải thắng dễ dàng. Ở khoảng cách gấp đôi, nó phải thua.

*Cách làm.* Lấy luỹ thừa sáu của tỉ số, cộng một, rồi lật ngược con số.

| $r/R_0$ | 0,5 | 0,8 | 1 | 1,25 | 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $(r/R_0)^6$ | 0,0156 | 0,262 | 1 | 3,81 | 64 |
| phần $\Phi_\mathrm{T}$ | 0,985 | 0,79 | 0,50 | 0,21 | 0,015 |

Table: Phần nhảy sang ở năm khoảng cách.

*Nhìn lại.* Từ 0,8 đến 1,25, khoảng cách tăng thêm hơn một nửa của chính nó một chút. Phần nhảy sang giảm từ 79 xuống 21 trong một trăm. Ở gần hơn nữa và xa hơn nữa thì hầu như không có gì xảy ra.
:::

Hãy lấy dự đoán của bạn ra. Ở khoảng cách gấp đôi, phần ấy là $1/65$, chưa đến một phần năm mươi. Nếu bạn nói "một phần tư", bạn đã nghĩ đến ánh sáng trải rộng ra. Nếu bạn nói "một phần mười sáu", bạn đã có một luỹ thừa, nhưng quá nhỏ. Nếu bạn nói $1/64$, bạn đã quên rằng bên cho còn những lối ra khác. Bạn gần đúng rồi.

::: figure fig:rul-curve {fig=p9-07-sixth-power-curve width=1 interactive=sixth-power-curve}
Phần nhảy sang theo khoảng cách, cho một cặp có $R_0$ = 5,85 nm. Tính bằng @eq:rul-share, một mô hình. Trên trang web, bạn di chuyển bên nhận và chọn khoảng cách Förster.
:::

## Tất cả hoặc không gì cả, với một con dốc ở giữa {#sec:rul-all-or-nothing}

::: figure fig:rul-all-or-nothing {fig=p9-07-all-or-nothing width=1}
Đường cong có ba phần. Dưới 0,7 $R_0$ gần như toàn bộ năng lượng nhảy sang, và trên 1,4 $R_0$ gần như không có gì. Chỉ ở khoảng giữa thì phần nhảy sang mới cho bạn biết khoảng cách. Một mô hình.
:::

Luỹ thừa sáu là một thứ khắt khe. Phần 0,9 ứng với 0,69 $R_0$, và phần 0,1 ứng với 1,44 $R_0$. Tất cả những gì nằm giữa "gần như luôn luôn" và "hầu như không bao giờ" vừa trong một hệ số hai của khoảng cách. Điều đó tốt hay xấu?

Với ai muốn trao năng lượng đi thì đó là điều tốt. Một cái cây có thể đặt các sắc tố của mình cạnh nhau và chắc chắn rằng năng lượng sang được. Hai phân tử cách nhau 20 nm sẽ không quấy rầy nhau chút nào.

Với ai muốn có một cái thước thì vừa tốt vừa xấu. Một con dốc đứng cho một số đo sắc nét. Nhưng một cái thước như thế có chỗ bắt đầu và chỗ kết thúc, như một cái thước gỗ. Phần 0,99 chỉ nói "gần", và không nói gì hơn.

::: example ex:rul-clock (Đọc một cái đồng hồ)
*Câu hỏi.* Protein mTurquoise2 phát sáng với thời gian sống 4,0 ns [@fpbasemturquoise2026]. Thời gian sống của nó thành bao nhiêu khi có một bên nhận ở khoảng cách $R_0$? Và ở một nửa $R_0$?

*Cách làm.* Ở $R_0$, cú nhảy có hằng số tốc độ $1/\tau_0 = 0{,}25\ \mathrm{ns^{-1}}$. Tổng là 0,50, và thời gian sống là 2,0 ns.

Ở $R_0/2$, cú nhảy nhanh gấp $2^6 = 64$ lần các lối còn lại: $16\ \mathrm{ns^{-1}}$. Tổng là 16,25, và thời gian sống là 0,062 ns, tức 62 ps.

*Nhìn lại.* Bản thân cú nhảy không mất một thời gian cố định nào. Nó là một cơ hội cho mỗi khoảnh khắc, như các lối khác. Ở $R_0/2$, bên cho chờ trung bình 62 ps, rồi gần như lần nào năng lượng cũng đi mất.
:::

::: figure fig:rul-check-double {fig=p9-07-check-double-the-distance width=1}
Cho @chk:rul-double. Bốn người đã vẽ phần nhảy sang giảm theo khoảng cách ra sao. Cả bốn đều đồng ý rằng nó là một nửa ở $R_0$.
:::

::: check chk:rul-double
1. Trong bốn đường cong của @fig:rul-check-double, đường nào đúng? Hãy thử nó ở $2R_0$ và ở $R_0/2$.
2. Một người đã vẽ $\left(R_0/r\right)^6/2$. Công thức này hỏng ở đâu, và vì sao bạn thấy được điều ấy mà không cần phép đo nào?
3. Trong một ống, $\Phi_\mathrm{T}$ = 0,50. Khoảng cách được làm nhỏ đi 10 phần trăm. Phần mới là khoảng 0,55; 0,65 hay 0,95?
:::
