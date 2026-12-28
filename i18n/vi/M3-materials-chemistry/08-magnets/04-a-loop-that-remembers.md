---
title: Vòng kín biết nhớ
source: content/M3-materials-chemistry/08-magnets/04-a-loop-that-remembers.md
source_hash: d5c0c312
translator: agent:vi-2026-12
reviewed_by: ""
---
"Nó nhớ được một chút" không phải là một con số, mà người làm loa thì cần con số. Vì thế phòng thí nghiệm đặt vật liệu vào một cuộn dây, thay đổi dòng điện thật chậm và ghi lại vật liệu đáp ra sao. Đường cong thu được là tấm hộ chiếu của nam châm.

## Đi một vòng {#sec:dom-one-walk-round}

Cuộn dây cho từ trường $H$. Đáp ứng là độ từ hoá $M$, mà ta viết là $\mu_0M$, tính bằng tesla. Hãy đi theo cái điểm trong @fig:dom-walk-round-the-loop.

Bắt đầu với một từ trường mạnh sang phải. Mọi moment chỉ theo nó, và đáp ứng lớn đến mức tối đa. Bây giờ làm từ trường yếu dần, cho đến 0. Trong một nam châm cứng, đáp ứng hầu như không giảm. Không còn từ trường nào từ bên ngoài mà phần lớn trật tự vẫn còn đó.

Bây giờ đổi chiều dòng điện, để từ trường chống lại nam châm. Lúc đầu gần như không có gì xảy ra. Các vách bị giữ lại, hoặc chẳng có vách nào cả. Rồi trong một khoảng từ trường hẹp, các hạt lần lượt chịu thua. Độ từ hoá rơi xuống 0 rồi đi tiếp sang phía bên kia. Với một từ trường mạnh sang trái, mọi moment chỉ sang trái.

Trên đường về cũng xảy ra như thế, như trong gương. Hai đường đi không trùng nhau. Ở cùng một từ trường, nam châm có hai đáp ứng, và quá khứ quyết định bạn nhận được cái nào.

::: definition def:dom-hysteresis (Hiện tượng trễ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một vật liệu có **hiện tượng trễ** khi đáp ứng của nó với một từ trường phụ thuộc vào những từ trường trước đó. Đường cong khép kín mà nó vẽ ra khi từ trường tăng rồi giảm gọi là vòng kín, hay vòng từ trễ.
:::

::: figure fig:dom-walk-round-the-loop {fig=m3-08-walk-round-the-loop width=1 interactive=walk-round-the-loop}
Đi một vòng quanh vòng kín của một nam châm cứng, với bốn chỗ dừng. Bên cạnh mỗi chỗ dừng là các đômen vào lúc đó. Đây là mô hình, không phải phép đo.
:::

## Ba con số {#sec:dom-three-numbers}

Ba con số kể được gần hết câu chuyện, và vòng kín cho thấy chúng dưới dạng hai chiều dài và một diện tích.

::: figure fig:dom-three-numbers-of-a-loop {fig=m3-08-three-numbers-of-a-loop width=1}
Một vòng kín và ba con số của nó. Chiều cao ở từ trường 0 là phần còn lại. Bề rộng sang trái cho biết phải dùng bao nhiêu để lật nam châm. Diện tích bên trong là nhiệt của một vòng.
:::

**Nó cho bao nhiêu.** Chiều cao của đường cong ở từ trường 0 là *độ từ dư*, $B_\mathrm{r}$. Ở đó, mật độ từ thông chỉ đến từ nam châm. Nó không bao giờ lớn hơn được $\mu_0M_\mathrm{s}$, nên các nguyên tử đặt cho nó một cái trần.

**Lật nó khó đến đâu.** Con số thứ hai mang cái tên chính của trang này.

::: definition def:dom-coercivity (Lực kháng từ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Lực kháng từ** $H_\mathrm{c}$ là từ trường ngược chiều với một nam châm và đưa độ từ hoá của nó về 0, sau khi nam châm đã được từ hoá đầy.
:::

**Một vòng tốn bao nhiêu.** Muốn lật các moment, cuộn dây phải sinh công, và công ấy không trở lại. Nó thành nhiệt trong vật liệu. Với một mét khối và một vòng, đó là diện tích bên trong vòng kín,
$$ w = \oint H\,\mathrm{d}B, $$
và đơn vị khớp nhau: ampe trên mét nhân với tesla là jun trên mét khối. Đi quanh một vòng hẹp thì rẻ. Đi quanh một vòng rộng thì đắt.

Lực kháng từ trải trên một khoảng rất lớn. Một hợp kim mềm đặc biệt có 0,0002 kA/m [@wikipediacoercivity2026]. Một nam châm SmCo₅ có 2000 kA/m [@constantinides2012]. Hai số ấy hơn kém nhau mười triệu lần, trong khi độ từ dư của mọi nam châm dùng được chỉ hơn kém nhau chừng mười lần. Sắt nằm gần đầu mềm, với khoảng 0,16 kA/m cho một mẩu thông thường [@wikipediacoercivity2026].

Bây giờ bạn đọc được cẩn thận câu "nam châm này mạnh". Câu ấy có thể có ba nghĩa. Nó cho nhiều, hoặc nó khó bị lật, hoặc nó có cả hai, và chỉ khi có cả hai nó mới làm được nhiều việc. Sắt thắng ở điều thứ nhất và thua ở điều thứ hai hàng nghìn lần.

## Độ cứng từ đâu ra {#sec:dom-where-hardness-comes-from}

Hai điều làm cho nam châm cứng. Một điều nằm trong ô mạng, điều kia nằm trong các hạt.

*Ô mạng.* Trong sắt, ô mạng là hình lập phương. Lên, sang phải và ra trước đều như nhau, nên moment có sáu hướng rẻ, và đường đi từ hướng này sang hướng kế tiếp không dốc. Hãy nhìn Nd₂Fe₁₄B. Ô mạng của nó là một chiếc hộp cao, rộng 0,88 nm và cao 1,22 nm [@cod1540077]. Nó có một trục không giống trục nào khác. Moment nằm dọc theo trục này thì năng lượng thấp nhất, chỉ lên hoặc chỉ xuống.

::: figure fig:dom-one-easy-axis {fig=m3-08-one-easy-axis width=1}
Ô mạng của Nd₂Fe₁₄B với 68 nguyên tử, nhìn từ phía bên. Trục dài là trục dễ: các moment nằm dọc theo nó, chỉ lên hoặc chỉ xuống.
:::

Lí do là đất hiếm. Trong tinh thể này, một nguyên tử neodymium có ba electron ở lớp con 4f, và đám mây của chúng không tròn. Nó có một tư thế tốt nhất giữa các hàng xóm, như chìa khoá trong ổ. Moment của nguyên tử gắn chặt với đám mây ấy. Khi moment quay, đám mây phải quay, và các hàng xóm đẩy lại. Và vì sự trao đổi khiến moment của sắt đi cùng moment của neodymium, một nguyên tử nằm trong ổ khoá giữ được bảy nguyên tử khác.

Vậy hai loại nguyên tử chia nhau công việc. Sắt cho moment, neodymium giữ hướng. Trong SmCo₅ cũng thế, với cobalt và samarium. Họ của hợp chất này là họ đầu tiên có đất hiếm, và được công bố năm 1967 [@strnat1967].

*Các hạt.* Có một trục dễ vẫn chưa đủ. Một tinh thể Nd₂Fe₁₄B lớn và hoàn hảo hầu như không có lực kháng từ [@coey2020]. Sao lại thế được? Vì chỉ cần một khối nhỏ ở đâu đó quay ngược là đủ. Vách của nó khi ấy chạy được qua cả tinh thể, và không gì chặn nó lại.

::: figure fig:dom-walls-that-get-stuck {fig=m3-08-walls-that-get-stuck width=1}
Bên trái, một tinh thể lớn: vách nào đã xuất phát thì chạy qua hết. Bên phải, những hạt nhỏ có một lớp mỏng chất rắn khác ở biên giới. Ở mỗi hạt, vách phải xuất phát lại từ đầu.
:::

Vì thế, một nam châm tốt không phải là đơn tinh thể. Nó có những hạt nhỏ, rộng vài micrômét, và một lớp mỏng chất rắn khác ở giữa chúng. Bây giờ, một vách đi hết một hạt thì đứng trước biên giới và biến mất ở đó. Hạt kế tiếp phải được lật bằng một từ trường của riêng nó. Hạt càng nhỏ, nam châm càng cứng, như các phép đo cho thấy [@bance2016].

Đây là bài học của Chương 2 gói trong một ví dụ. Ô mạng cho biết điều tốt nhất có thể đạt tới, còn các hạt quyết định bạn được bao nhiêu trong số đó. Với Nd₂Fe₁₄B, ô mạng cho phép một lực kháng từ khoảng 6000 kA/m. Những nam châm tốt đầu tiên có 960 [@sagawa1984]. Khoảng cách giữa hai số ấy là những cạnh, những góc và những khuyết tật, nơi khối đầu tiên quay ngược quá sớm.

::: figure fig:dom-check-hard-or-soft {fig=m3-08-check-hard-or-soft width=1}
Dùng cho câu hỏi thứ nhất dưới đây. Hai vòng kín có cùng chiều cao và bề rộng khác nhau. Trục nằm ngang của mỗi vòng có một thang riêng.
:::

::: check chk:a-loop-that-remembers
1. Trong @fig:dom-check-hard-or-soft, vòng nào thuộc về chốt của một cánh cửa tủ, và vòng nào thuộc về lõi của một máy biến áp có từ trường đổi chiều một trăm lần trong một giây?
2. Một vòng kín là hình chữ nhật, cao 1,0 T về cả hai phía và rộng 200 kA/m về cả hai bên. Một vòng toả bao nhiêu nhiệt trong một xentimét khối?
3. Hai nam châm có cùng ô mạng và cùng công thức. Một chiếc có các hạt 3 µm, chiếc kia 30 µm. Con số nào trong ba con số sẽ khác nhau nhiều nhất?
:::
