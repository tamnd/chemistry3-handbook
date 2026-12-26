---
title: Trung bình không dịch chuyển
source: content/I2-coordination-chemistry/04-the-crystal-field/03-the-middle-does-not-move.md
source_hash: 63b467c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai ở trên, ba ở dưới. Nhưng cao hơn bao nhiêu, và thấp hơn bao nhiêu? Và trên, dưới là so với *cái gì*?

## Cùng lên trước, rồi mới tách ra {#sec:cfs-up-then-apart}

Sáu điện tích đẩy mọi electron của kim loại, ở đám mây nào cũng vậy. Vậy năng lượng của cả năm đều tăng. Vẽ kệ dưới nằm thấp hơn mức của ion tự do là sai.

Để tách riêng hai tác dụng, hãy hình dung cuộc viếng thăm có hai bước. Ở bước thứ nhất, bạn trải đều sáu điện tích lên một mặt cầu có kim loại ở tâm. Mặt cầu không có hướng nào, nên năm đám mây vẫn bằng nhau, và tất cả cùng lên. Ở bước thứ hai, bạn gom điện tích lại thành sáu điểm trên các trục. Đến lúc này các mức mới tách ra.

::: figure fig:cfs-ball {fig=i2-04-ball-of-charge width=1}
Đường đi từ ion tự do đến hình bát diện, qua hai bước. Trước hết cả năm mức cùng lên. Sau đó hai mức lên và ba mức xuống, quanh độ cao vừa có. Bước thứ nhất lớn hơn bước thứ hai nhiều, và không vẽ theo tỉ lệ.
:::

Bước thứ nhất lớn bao nhiêu? Với các điện tích điểm, ta tính được nhờ @law:bon-coulomb. Một electron ở gần hạt nhân và sáu điện tích 1−, mỗi điện tích cách 205 pm:

$$6 \times \qty{1389.35}{kJ/mol} \times \frac{\qty{100}{pm}}{\qty{205}{pm}} = \qty{4066}{kJ/mol}.$$

Còn khoảng cách giữa hai kệ là 102 kJ/mol, với nickel và sáu nước. Tức là một phần bốn mươi. (Hai con số này không hoàn toàn đi với nhau. Số thứ nhất dành cho điện tích 1−, mà cả phân tử nước thì không có điện tích. Ta sẽ trở lại chỗ này.) Từ đây ta chỉ nhìn bước thứ hai, và tính từ độ cao của năm mức bằng nhau khi điện tích còn trải trên mặt cầu. Độ cao ấy là số không của ta.

## Vì sao trung bình đứng yên {#sec:cfs-mean-stays}

Ở bước thứ hai không có gì được đưa thêm vào. Vẫn sáu điện tích ấy, vẫn khoảng cách ấy. Chúng chỉ bị dồn lại vào sáu chỗ. Vậy *tổng* của năm năng lượng sẽ ra sao?

::: derivation der:cfs-two-parts-of-energy (Hai phần của năng lượng) {lean="none: tổng của năm hàm đã biết, và một quy tắc về điện tích hình cầu"}
*Bước 1: năm đám mây hợp thành một quả cầu.* Hãy đặt vào mỗi orbital một electron rồi cộng các đám mây lại. Tổng không có thuỳ nào và không có khoảng trống nào. Nó như nhau theo mọi hướng. Bạn có thể kiểm tra bằng phần mà mỗi đám mây góp vào theo một hướng, với thang đo trong đó cả năm cộng lại bằng 1:

| Hướng | $z^2$ | $x^2-y^2$ | $xy$ | $xz$ | $yz$ | Tổng |
| --- | --- | --- | --- | --- | --- | --- |
| dọc theo z | 1 | 0 | 0 | 0 | 0 | 1 |
| dọc theo x | 1/4 | 3/4 | 0 | 0 | 0 | 1 |
| chính giữa x và y | 1/4 | 0 | 3/4 | 0 | 0 | 1 |
| về phía một đỉnh của khối lập phương | 0 | 0 | 1/3 | 1/3 | 1/3 | 1 |

*Bước 2: quả cầu không quan tâm điện tích nằm ở đâu.* Năng lượng giữa một đám mây hình cầu và một điện tích điểm chỉ phụ thuộc vào khoảng cách của điểm ấy. Vậy tổng hình cầu của năm đám mây có cùng một năng lượng, dù sáu điện tích nằm trên các trục hay trải trên mặt cầu.

*Bước 3: vậy tổng đứng yên.* Năm năng lượng có thể tách nhau ra, nhưng tổng vẫn như cũ, và trung bình cũng thế. Hai orbital lên bao nhiêu thì ba orbital kia phải xuống bấy nhiêu.

*Bước 4: bao xa.* Gọi khoảng cách giữa hai kệ là $\Delta_\mathrm{o}$. Cho hai cái lên một đoạn $a$ và ba cái xuống một đoạn $b$. Khi đó

$$2a = 3b \qquad\text{và}\qquad a + b = \Delta_\mathrm{o}.$$

Từ phương trình thứ nhất, $a = 1{,}5\,b$. Vậy $2{,}5\,b = \Delta_\mathrm{o}$, nên $b = 0{,}4\,\Delta_\mathrm{o}$ và $a = 0{,}6\,\Delta_\mathrm{o}$.
:::

::: figure fig:cfs-balance {fig=i2-04-why-the-mean-stays width=1}
Một đòn cân nằm ngang. Hai quả cân bằng nhau treo ở cánh tay đòn 3, và ba quả treo ở cánh tay đòn 2. Hai nhân ba bằng ba nhân hai. Nếu hai cánh tay đòn bằng nhau thì đòn cân sẽ nghiêng.
:::

Chỉ nhìn đòn cân bạn cũng có thể đoán ra. Bên có ít orbital hơn thì phải đi xa hơn.

::: law law:cfs-mean-stays (Trung bình đứng yên) {lean="none: tổng của năm hàm đã biết, xem phần chứng minh"}
Khi các điện tích, ở một khoảng cách cố định, được gom từ mặt cầu lại thành các điểm thì năm mức d tách ra, còn trung bình của chúng không dịch chuyển. Với sáu điện tích trên các trục:

$$2 \times (+\qty{0.6}{}\,\Delta_\mathrm{o}) + 3 \times (\qty{-0.4}{}\,\Delta_\mathrm{o}) = 0.$$
:::

::: definition def:cfs-crystal-field-splitting (Sự tách mức trong trường tinh thể) {lean="none: tên của một độ chênh năng lượng đo được"}
Các láng giềng của một ion kim loại làm cho các orbital d của nó có năng lượng khác nhau. Điều đó gọi là **sự tách mức trong trường tinh thể**. Khoảng cách giữa hai kệ của hình bát diện là khe năng lượng $\Delta_\mathrm{o}$. Chữ o nhỏ là chữ đầu của octahedron, hình bát diện.
:::

Trong sách cũ, khe này mang tên 10 Dq. Vẫn là con số ấy, và chúng tôi sẽ không dùng tên này nữa.

::: figure fig:cfs-two-up {fig=i2-04-two-up-three-down width=1}
Hình mà bạn sẽ vẽ cả trăm lần. Hai vạch ngắn ở trên, ba vạch ở dưới, và một đường đứt nét cho trung bình. Ngay tại trung bình thì không có orbital nào.
:::

Ở đây cái gì tách ra? Một *nhóm* năm orbital bằng nhau đã thành hai nhóm. Không orbital nào bị cắt đôi. Trước có năm, sau cũng có năm.

## Đặt electron vào {#sec:cfs-add-electrons}

Một electron ở kệ dưới có $-0{,}4\,\Delta_\mathrm{o}$, còn ở kệ trên thì có $+0{,}6\,\Delta_\mathrm{o}$. Muốn tìm năng lượng của vài electron, bạn chỉ việc cộng.

::: figure fig:cfs-add {fig=i2-04-add-the-electrons width=1}
Một, hai và ba electron d ở kệ dưới. Mỗi electron có orbital riêng. Các tổng tính theo đơn vị là khe năng lượng.
:::

::: example ex:cfs-energy-of-d3 (Ba electron của chromium)
*Câu hỏi.* Ion $\ce{[Cr(H2O)6]^3+}$ có khe $\qty{17400}{cm^-1}$ [@libretextscrystalfield2022]. Các electron d của nó nằm thấp hơn trung bình bao nhiêu?

*Đếm.* Chromium(III) là d³. Ba electron, ba chỗ ở dưới: mỗi electron một chỗ.

*Cộng.* $3 \times (-0{,}4) = -1{,}2$ khe.

*Ra con số.* $1{,}2 \times 17\,400 = \qty{20880}{cm^-1}$, và $20{,}88 \times 11{,}96 = 250$ kJ/mol.

*Điều đó nói gì?* Nếu ba electron trải đều trên cả năm orbital thì năng lượng của ion sẽ cao hơn bây giờ 250 kJ/mol. Ở đây dễ lẫn hai thứ khác nhau. *Khe* là 208 kJ/mol. *Phần lợi* của ba electron là 250.
:::

Với một, hai hay ba electron thì không có gì phải nghi ngờ: ta biết chúng đi đâu. Với bốn electron thì có một câu hỏi. Electron thứ tư có thể lên kệ trên, và phải trả một khe. Hoặc nó có thể vào chung với một electron khác ở dưới, và cũng phải trả giá, vì hai electron trong cùng một orbital đẩy nhau. Cách nào rẻ hơn? Điều đó tuỳ độ lớn của khe, và cả Chương 6 chỉ nói về việc này.

## Khe ấy có lớn không? {#sec:cfs-how-large}

::: figure fig:cfs-units {fig=i2-04-gap-in-three-units width=1}
Sáu khe trên một cây thước có ba thang đo. Thang nm chạy ngược chiều và chia không đều. Dải màu là ánh sáng nhìn thấy: ánh sáng đỏ có ít năng lượng, ánh sáng tím có nhiều. Các khe lấy từ hai trang dạy học [@libretextscrystalfield2022; @libretextslancashire2023].
:::

Chỉ nhìn cây thước này bạn đã thấy vì sao phức chất có màu. Các khe trong @fig:cfs-units nằm giữa vùng ánh sáng nhìn thấy, hoặc hơi chệch ra ngoài. Với con mắt, đó là một sự tình cờ may mắn. Nếu khe nào cũng lớn gấp ba thì các ion này sẽ không màu, và chẳng ai làm ra những muối ở Chương 1 vì vẻ đẹp của chúng.

::: example ex:cfs-how-big-is-it (Titanium, với một electron)
*Câu hỏi.* $\ce{[Ti(H2O)6]^3+}$ có khe $\qty{20300}{cm^-1}$ [@libretextscrystalfield2022]. So với một liên kết hoá học thì khe này lớn bao nhiêu?

*Theo kJ/mol.* $20{,}3 \times 11{,}96 = 243$ kJ/mol.

*Theo ánh sáng.* $10^7/20\,300 = 493$ nm. Đó là ánh sáng lam lục.

*So với liên kết.* Muốn tách một mol $\ce{Cl2}$ thành nguyên tử phải tốn 243 kJ. Vậy khe này lớn bằng một liên kết, dù không phải liên kết mạnh. Còn khi một ion kim loại 2+ và hai ion chloride đi từ thể khí vào nước, nhiệt toả ra là từ 2300 đến 2900 kJ/mol. So với số ấy thì khe này nhỏ (@fig:cfs-holds).

*Hãy nhớ cả hai điều.* Đủ lớn cho ánh sáng, và nhỏ so với thứ giữ các phối tử.
:::

## Càng gần càng lớn {#sec:cfs-fifth-power}

Cái gì làm cho khe lớn hay nhỏ? Trong mô hình chỉ có hai cái núm để vặn: điện tích của các điểm và khoảng cách của chúng. Điện tích gấp đôi thì khe gấp đôi. Khoảng cách thì có tác dụng mạnh hơn nhiều.

::: figure fig:cfs-come-near {fig=i2-04-charges-come-near width=1 interactive=charges-come-near}
Sáu điện tích lại gần một ion nickel. Khe cuối cùng, ở 205 pm, là số đo được với sáu nước. Các khe kia được tính từ nó, theo luỹ thừa bậc năm của khoảng cách.
:::

Khe tỉ lệ với $1/R^5$. Khoảng cách còn một nửa thì khe lớn gấp $2^5 = 32$ lần. Cú đẩy chung trong @fig:cfs-ball chỉ tỉ lệ với $1/R$. Sao lại khác nhau đến thế? Với khe năng lượng, điện tích đẩy cả ion mạnh đến đâu không quan trọng. Quan trọng là nó đẩy thuỳ ở ngay trước mặt *mạnh hơn* thuỳ ở bên cạnh bao nhiêu. Nhìn từ xa, hai thuỳ gần như giống nhau, và chỗ hơn kém ấy tắt đi rất nhanh.

::: remark rem:cfs-with-an-integral (Dành cho bạn đọc thích tích phân)
Với sáu điểm mang điện tích $-ze$, lấy tổng trên mọi vị trí của electron thì được
$$\Delta_\mathrm{o} = \frac{5}{3}\,\frac{z e^2}{4\pi\varepsilon_0}\,\frac{\langle r^4\rangle}{R^5}.$$
Ở đây $\langle r^4\rangle$ là trung bình của luỹ thừa bậc bốn của khoảng cách giữa electron và hạt nhân. Đám mây chỉ to hơn một chút là khe đã lớn hơn nhiều. Không chỗ nào trong tập này bạn cần đến công thức ấy, nhưng nó cho thấy luỹ thừa bậc năm từ đâu ra: bốn bậc thuộc về đám mây, và tất cả gộp lại phải có đơn vị của $1/R$.
:::

::: example ex:cfs-one-percent (Khoảng cách đổi một phần trăm)
*Câu hỏi.* Khoảng cách ngắn đi 1 phần trăm. Khe năng lượng thay đổi thế nào?

*Theo luỹ thừa bậc năm.* $1/0{,}99^5 = 1{,}052$. Khe tăng khoảng 5 phần trăm.

*Với nickel và nước.* $1{,}052 \times 8500 = 8940$, tức là thêm $\qty{440}{cm^-1}$, mà chỉ vì 2 pm. Khe năng lượng là một cây thước có gắn kính phóng đại rất mạnh.
:::

::: figure fig:cfs-check-d2 {fig=i2-04-check-energy-of-d2 width=1}
Cho @chk:cfs-d2. Hai electron, đặt theo ba cách.
:::

::: check chk:cfs-d2
@fig:cfs-check-d2 có hai electron d xếp theo ba cách.

1. Năng lượng của P, Q và R là bao nhiêu, tính theo đơn vị là khe?
2. Cách nào là trạng thái cơ bản?
3. Muốn đưa ion từ P sang Q thì cần bao nhiêu năng lượng ánh sáng, tính theo khe?
4. Một bạn vẽ hai kệ ở $+0{,}5$ và $-0{,}5$. Tổng năm mức của bạn ấy là bao nhiêu, và hình vẽ ấy sai ở đâu?
:::
