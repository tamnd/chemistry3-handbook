---
title: Bài tập
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/exercises.md
source_hash: 3851599f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hằng số Boltzmann và hằng số khí có ở phần đầu tập sách. Mọi năng lượng tính từ mức thấp nhất. Các phân tử có đánh dấu: chúng ngồi ở những chỗ cố định. Khoảng cách tính bằng kJ/mol thì đi với $RT$, khoảng cách tính bằng kelvin thì đi với $T$.

::: exercise exr:prt-three-states {level=1 kind=computation}
**Đếm trước đã.** Một phân tử trong tinh thể có ba trạng thái của @fig:prt-problem-three, ở 0; 1,0 và 2,5 kJ/mol.

*(a)* Trước khi tính: ở mọi nhiệt độ, cái tổng phải nằm giữa hai con số nào?

*(b)* Tính $q$ và ba tỉ lệ ở 300 K.

*(c)* Năng lượng của một mol ở 300 K là bao nhiêu?

*(d)* Ở 50 K, các tỉ lệ là 91,5; 8,3 và 0,2 %, còn ở 1000 K là 38,1; 33,8 và 28,2 %. Tỉ lệ nào chỉ giảm, và tỉ lệ nào chỉ tăng? Cuối cùng tỉ lệ ở giữa làm gì?
:::

::: figure fig:prt-problem-three {fig=p6-03-problem-three-states width=1}
Một phân tử có ba trạng thái. Các năng lượng tính bằng kJ/mol.
:::

::: exercise exr:prt-limits {level=1 kind=context views=true}
@fig:prt-problem-limits cho thấy cái tổng của bốn phân tử theo nhiệt độ.

*(a)* Một phân tử có hai trạng thái với một khoảng cách. Một phân tử có ba trạng thái cùng năng lượng. Một phân tử có một trạng thái ở dưới và năm ở trên. Một phân tử có cái thang vô tận. Đường nào thuộc về phân tử nào?

*(b)* Mỗi đường bắt đầu ở đâu, và điểm bắt đầu ấy nói gì?

*(c)* Mỗi đường dừng ở đâu?
:::

::: figure fig:prt-problem-limits {fig=p6-03-problem-limits width=1}
Tổng $q$ của bốn phân tử theo $kT$, lấy khoảng cách đầu tiên làm đơn vị.
:::

::: exercise exr:prt-gap-from-hump {level=1 kind=computation}
Nhiệt dung của một muối có một cái bướu với đỉnh ở 12 K.

*(a)* Khoảng cách lớn bao nhiêu, tính bằng kelvin và bằng J/mol?

*(b)* Cái bướu chỉ cao 0,22 $R$. Sao lại thế được, nếu hai trạng thái luôn cho 0,44 $R$?

*(c)* Một muối khác có cái bướu cao 1,02 $R$. Bạn nói gì về mức trên của nó?
:::

::: exercise exr:prt-co-doors {level=1 kind=estimation}
Một phân tử CO đang quay có các mức $J(J+1)\times2{,}77$ K, với $J$ = 0, 1, 2 và cứ thế [@huberherzberg2026]. Mức $J$ có $2J+1$ trạng thái (@law:vib-rotor).

*(a)* Ở 300 K, những mức nào nằm dưới $kT$?

*(b)* Các mức ấy có tất cả bao nhiêu trạng thái? Hãy lấy con số này làm ước lượng của $q$.

*(c)* Tổng đầy đủ là 108,6. Vì sao cách đếm thô như thế lại ra gần đến vậy?

*(d)* Bậc thứ nhất của dao động là 3084 K. Bao nhiêu trạng thái dao động đang mở?
:::

::: exercise exr:prt-ladder-energy {level=2 kind=derivation}
Một cái thang vô tận có $q = 1/(1-\mathrm{e}^{-x})$, với $x = \varepsilon/(kT)$.

*(a)* Tìm năng lượng của một phân tử từ độ dốc của $\ln q$. Bạn phải được @eq:prt-energy-ladder.

*(b)* Với $x$ nhỏ, hãy dùng $\mathrm{e}^x \approx 1 + x + \tfrac12x^2$. Chứng minh rằng năng lượng gần bằng $kT - \tfrac12\varepsilon$.

*(c)* Kiểm tra câu (b) với $x = 0{,}1$.

*(d)* Nhiệt dung của một cái thang nóng là bao nhiêu? Nó có liên quan gì đến độ lớn của bậc?
:::

::: exercise exr:prt-minus-p-ln-p {level=2 kind=derivation}
Một phân tử có một trạng thái ở không và hai trạng thái có năng lượng $\varepsilon$. Nhiệt độ được chọn sao cho thừa số của một trạng thái trên là một nửa.

*(a)* Tìm $q$ và ba tỉ lệ.

*(b)* Tính entropy của một phân tử từ các tỉ lệ, bằng $-k\sum p_i\ln p_i$.

*(c)* Tính lại nó từ $U/T + k\ln q$. Muốn thế bạn cần $\varepsilon/(kT)$. Nó bằng bao nhiêu?

*(d)* Một người bạn chỉ đặt *hai* số hạng vào câu (b), mỗi mức một số hạng, với các tỉ lệ một nửa và một nửa. Bạn ấy được gì, và đã quên điều gì?
:::

::: exercise exr:prt-oxygen-room {level=2 kind=data}
**Đây có phải là một phép thử không?** Các bảng của Cục Tiêu chuẩn Quốc gia Hoa Kì ghi nhiệt dung của oxygen ở 25 °C là 7,016 cal/(mol K), với 4,184 J cho một calo [@wagman1968].

*(a)* Viết nó theo $R$ rồi trừ đi $\tfrac72R$.

*(b)* Tính phần của dao động cho một cái thang có bậc 2239 K ở 298,15 K. Hai số khớp nhau đến đâu?

*(c)* Ở dòng này, các bảng không nói giá trị được đo bằng dây đốt hay tính từ phổ. Sự khớp nhau này có phải là một phép thử cho thừa số Boltzmann không? Bạn phải tìm hiểu thêm điều gì?
:::

::: exercise exr:prt-two-shapes {level=2 kind=computation}
Một phân tử mạch dài có một dạng duỗi và một dạng gập. Dạng gập tốn 3,0 kJ/mol, nhưng có hai cách gập: sang trái và sang phải. (Đây là các con số tròn, đặt ra cho bài này.)

*(a)* Tính $q$ và tỉ lệ các phân tử gập ở 300 K.

*(b)* Ở nhiệt độ nào thì một nửa số phân tử bị gập?

*(c)* Tính năng lượng và entropy của một mol ở 300 K.

*(d)* Hãy cho dạng gập một năng lượng Helmholtz riêng, $\varepsilon - kT\ln g$, tính cho một mol. Nó bằng bao nhiêu ở 300 K, và ở nhiệt độ của câu (b)?
:::

::: exercise exr:prt-box-one {level=2 kind=derivation}
Một nguyên tử helium ở trạng thái thấp nhất trong một cái hộp dài 1,0 nm. Nó chỉ chuyển động dọc theo hộp. Năng lượng của nó là $\varepsilon = h^2/(8mL^2)$ (@eq:box-levels).

*(a)* Bạn đẩy vách vào. Chứng minh rằng vách đẩy lại với lực $2\varepsilon/L$.

*(b)* Tính $\varepsilon/k$ và lực ấy. Khối lượng là 4,0026 u.

*(c)* Một quả bóng có cùng năng lượng bay qua bay lại giữa hai vách. Mỗi giây nó đập vào một vách bao nhiêu lần, và lực đẩy trung bình của nó là bao nhiêu? So sánh với câu (a).

*(d)* Một nhà hoá học nói: "Có lực thì phải có va đập." Bạn trả lời thế nào?
:::

::: exercise exr:prt-balance {level=2 kind=context views=true}
Hãy xem @fig:prt-a-u-ts, có $U$, $TS$ và $A$ của một mol với hai trạng thái.

*(a)* Ở mỗi nhiệt độ, đường nào cao hơn, $U$ hay $TS$? Điều này nói gì về dấu của $A$?

*(b)* Ở đây có hai cách viết $A$: $U - TS$ và $-RT\ln q$. Cách nào cho thấy có hai thứ kéo ngược nhau? Bạn dùng cách nào để tính?

*(c)* Đường của $A$ dốc bao nhiêu khi rất lạnh, và khi rất nóng?

*(d)* Trên 300 K, đường của $U$ gần như nằm ngang mà $A$ vẫn đi xuống. Điều này do đâu?
:::

::: exercise exr:prt-cold-thermometer {level=2 kind=context}
Bạn muốn đo một nhiệt độ gần 1 K. Bạn có một tinh thể mà các phân tử của nó có hai trạng thái cách nhau 2,4 K, và bạn đo được nhiệt dung của nó.

*(a)* Đỉnh của cái bướu ở đâu?

*(b)* Bạn đo được 0,30 $R$. Dùng @eq:prt-hump, hãy chứng tỏ rằng 0,62 K và 1,77 K đều hợp. Làm sao bạn tìm ra cái nào đúng?

*(c)* Nhiệt dung tăng thêm một phần trăm thì nhiệt độ thấp hơn đổi 0,004 K, còn nhiệt độ cao hơn đổi 0,015 K. Phía nào của cái bướu làm nhiệt kế tốt hơn?

*(d)* Vì sao ngay tại đỉnh lại là chỗ dở?
:::

::: exercise exr:prt-spread {level=3 kind=derivation}
Năng lượng của từng phân tử phân tán quanh giá trị trung bình. Gọi năng lượng trung bình là $\langle\varepsilon\rangle$ và trung bình của các bình phương là $\langle\varepsilon^2\rangle$. Bình phương của độ phân tán là $\sigma^2 = \langle\varepsilon^2\rangle - \langle\varepsilon\rangle^2$.

*(a)* Viết $\langle\varepsilon\rangle$ thành thương của hai tổng. Lấy đạo hàm của nó theo $T$, và chứng minh rằng nhiệt dung của một phân tử là
$$ \frac{\sigma^2}{kT^2}. $$

*(b)* Với hai trạng thái và tỉ lệ $p$ ở trạng thái trên, $\sigma^2$ là gì?

*(c)* Kiểm tra cho 1 kJ/mol ở 300 K. Nhiệt dung là 0,0386 $R$.

*(d)* Giải thích cái bướu lần nữa, lần này bằng độ phân tán.
:::

::: exercise exr:prt-two-humps {level=3 kind=data}
Một tinh thể có hai loại phân tử, số lượng bằng nhau. Mỗi loại có hai trạng thái. Bảng cho nhiệt dung của một mol loại này cùng với một mol loại kia. (Các số được tính cho bài này.)

| $T$ tính bằng K | 1 | 1,5 | 2 | 2,5 | 3 | 4 | 5 | 7 |
| ------------ | -----: | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| $C/R$ | 0,089 | 0,283 | 0,407 | 0,439 | 0,420 | 0,336 | 0,257 | 0,168 |

| $T$ tính bằng K | 10 | 15 | 20 | 25 | 30 | 40 | 60 |
| ------------ | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| $C/R$ | 0,171 | 0,321 | 0,429 | 0,453 | 0,430 | 0,341 | 0,199 |

*(a)* Vẽ các điểm theo logarit của $T$. Tìm cả hai khoảng cách.

*(b)* Đỉnh thứ hai cao hơn 0,439 một chút. Vì sao?

*(c)* Một người bạn chỉ đo từ 5 K trở lên rồi lấy diện tích dưới $C/T$. Bạn ấy bỏ sót phần nào trong entropy của cái bướu thứ nhất?

*(d)* Đường cong sẽ trông thế nào nếu cả hai loại có *cùng* khoảng cách?
:::

::: exercise exr:prt-gap-and-pressure {level=3 kind=derivation}
Ở trạng thái trên trong hai trạng thái, một phân tử cần rộng chỗ hơn một chút. Trong một tinh thể dưới áp suất $p$, nó phải đẩy các phân tử khác ra, nên khoảng cách tăng theo áp suất: $\Delta E(p) = \Delta E_0 + p\,\Delta V$.

*(a)* Viết thương của hai tỉ lệ ở áp suất $p$.

*(b)* Lấy logarit của thương ấy, rồi lấy độ dốc theo $p$ ở nhiệt độ không đổi. Bạn đã gặp quy tắc này ở P3 chưa?

*(c)* $\Delta E_0$ là 3,0 kJ/mol và $\Delta V$ là 5 cm³/mol. Ở 300 K, tỉ lệ của trạng thái trên là bao nhiêu khi không có áp suất, và ở 1000 bar? (Đây là các con số tròn, đặt ra cho bài này.)

*(d)* Áp suất đẩy một cân bằng về phía nào? Hãy nói bằng một câu.
:::

::: exercise exr:prt-hidden-hump {level=3 kind=estimation}
Một tinh thể còn nhận nhiệt nhờ chuyển động của tất cả các nguyên tử. Khi lạnh, phần này chừng $1944\,(T/\theta)^3$ tính bằng J/(mol K), trong đó $\theta$ là một nhiệt độ riêng của tinh thể. (Chương 8 tìm ra công thức này. Ở đây hãy coi nó là cho trước.)

*(a)* Đỉnh cái bướu của hai trạng thái cao 3,65 J/(mol K). Ở $T/\theta$ nào thì phần của tinh thể lớn bằng ngần ấy?

*(b)* Một tinh thể có $\theta$ = 150 K. Đỉnh phải ở dưới nhiệt độ nào thì cái bướu còn là phần lớn hơn?

*(c)* Khoảng cách nào ứng với đỉnh ấy? Với một phân tử thì nó lớn hay nhỏ?

*(d)* Đỉnh nằm ở 2 K. Ở đó phần của tinh thể lớn bao nhiêu?
:::

::: exercise exr:prt-wrong-row {level=3 kind=data}
Ai đó đã tính cái tổng của một phân tử có hai trạng thái rồi gõ vào một bảng. Một trong sáu con số có hai chữ số bị đổi chỗ.

| $T$ tính bằng K | 50 | 100 | 150 | 200 | 300 | 400 |
| ------------ | -----: | -----: | -----: | -----: | -----: | -----: |
| $q$ | 1,0183 | 1,1353 | 1,3626 | 1,3679 | 1,5134 | 1,6065 |

*(a)* Bạn không biết khoảng cách. Hãy tìm một đại lượng phải như nhau cho cả sáu, nếu chúng đúng.

*(b)* Con số nào sai? Đúng ra nó phải là bao nhiêu?

*(c)* Nếu ai đó không nhìn kĩ mà lấy ngay độ dốc từ bảng này, họ sẽ tìm được năng lượng bao nhiêu ở 125 K và ở 175 K? Các giá trị đúng là chừng 279 và 402 J/mol.

*(d)* Phân tử cũng có thể có trạng thái thứ ba, ở xa phía trên. Trong một bảng cho các nhiệt độ cao hơn, bạn nhận ra điều đó thế nào?
:::
