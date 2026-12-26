---
title: Từ lithium đến hòn đá
source: content/Q1-quantum-chemistry/06-spin-and-pauli/05-from-lithium-to-stone.md
source_hash: 927d4bf6
translator: agent:vi-2026-12
reviewed_by: ""
---

Thế giới sẽ trông thế nào nếu các electron không ngại ở chung? Hãy cho chúng dấu cộng trong đúng một trang sách, và giữ nguyên mọi thứ khác: điện tích, khối lượng và các định luật chuyển động.

## Lithium lẽ ra có thể có {#sec:spi-lithium-that-could-be}

Bây giờ cả ba electron của lithium vào 1s. Chúng đẩy nhau, nên mỗi electron cảm thấy một điện tích nhỏ hơn điện tích của hạt nhân một chút. Chương 8 chỉ cách tìm đám mây tốt nhất cho helium, và phép tính ấy dùng được cho một số electron bất kì trong một orbital. Ở đây ta chỉ dùng kết quả của nó. Với $N$ electron trong một hàm 1s quanh điện tích $Z$,
$$ \zeta = Z - \tfrac{5}{16}(N - 1), \qquad E = -N\zeta^2 \times \qty{13.606}{}\ \mathrm{eV} . $$ {#eq:spi-all-in-1s}
Con số $\zeta$ là điện tích mà đám mây dường như cảm thấy, và ngọn đồi của đám mây nằm ở $52{,}9\ \mathrm{pm}/\zeta$.

::: example ex:spi-lithium-that-could-be (Ba electron trong 1s)
Với lithium, $\zeta = 3 - 0{,}625 = 2{,}375$, và $E = -3 \times 2{,}375^2 \times 13{,}606 = -230{,}2$ eV. Ngọn đồi nằm ở 22 pm. Hãy lấy đi một electron. Với hai electron, $\zeta = 2{,}6875$ và $E = -196{,}5$ eV. Vậy electron thứ nhất có giá $230{,}2 - 196{,}5 = 33{,}7$ eV.

Đo được là 5,39 eV cho electron thứ nhất và 203,49 eV cho cả ba [@kramida2024]. Hãy thử cũng công thức ấy ở nơi mọi electron *thật sự* ở trong 1s: với helium nó cho 77,5 eV, và đo được là 79,0 eV. Vậy công thức đúng đến 2 % ở nơi ta được phép dùng nó. Với lithium, nó sai 13 % ở tổng và sai sáu lần ở electron thứ nhất (@fig:spi-two-lithiums).
:::

::: figure fig:spi-two-lithiums {fig=q1-06-two-lithiums width=1}
Lithium lẽ ra có thể có và lithium thật. Bên trái: giá của electron thứ nhất, tính cho các electron mang dấu cộng và đo được. Bên phải: hình dạng các đám mây, cùng một thang đo. Mỗi quả cầu chứa chín phần mười đám mây của nó. Đám mây 1s và đám mây 2s là các hàm sơ lược, mỗi hàm có một số mũ.
:::

Trong cái tổng ấy có nhiều điều hơn là một chỗ không khớp. Trong Chương 7 bạn sẽ thấy rằng một hàm đoán ra không bao giờ cho năng lượng thấp hơn năng lượng đúng. Nếu các electron của lithium ở chung được trong 1s, năng lượng đúng sẽ phải ở $-230{,}2$ eV hoặc *thấp hơn*. Đo được thì nó ở $-203{,}5$ eV. Vậy chúng không ở chung được.

## Một bảng tuần hoàn không có hàng {#sec:spi-table-without-rows}

Hãy đi tiếp dọc theo các nguyên tố, và luôn cho mọi electron vào 1s. Electron thứ nhất có giá 13,6 eV ở hydrogen, 23,1 ở helium, 33,7 ở lithium, 45,5 ở beryllium, và cứ thế lên đến 333 eV ở argon. Ngọn đồi dời vào trong, từ 53 pm đến 4 pm. Nguyên tử nào cũng nhỏ hơn nguyên tử trước nó và giữ electron chặt hơn (@fig:spi-table-without-pauli). Không có gì lặp lại. Không nguyên tử nào có một electron ngoài dễ lấy đi, và không nguyên tử nào có một chỗ trống chờ một electron. Vậy không có nhóm, không có hàng, không có kim loại, không có muối. Chỉ có một loại nguyên tố, mười tám lần, lần sau chặt hơn lần trước một chút.

::: figure fig:spi-table-without-pauli {fig=q1-06-table-without-pauli width=1}
18 nguyên tố đầu tiên của một thế giới mà ở đó các electron không ngại ở chung. Con số là giá của electron thứ nhất, tính bằng eV, theo @eq:spi-all-in-1s. Vòng tròn cho thấy kích thước của đám mây. Các chỗ là của bảng tuần hoàn thật, nhưng không có gì lặp lại.
:::

Bây giờ hãy nhìn các giá đo được (@fig:spi-ionization-in-a-row). Chúng tăng lên, rồi rơi xuống, sau helium, sau neon và sau argon (lần rơi sau argon không có trong hình). Mỗi lần rơi là một electron thấy mọi trạng thái rẻ đã đầy và phải mở một mức mới ở xa hơn. Mức $n$ có $n^2$ orbital (Chương 5), và mỗi orbital nhận hai electron. Vậy có 2 chỗ với $n = 1$ và 8 chỗ với $n = 2$. Hai hàng đầu của bảng tuần hoàn dài 2 và 8.

::: figure fig:spi-ionization-in-a-row {fig=q1-06-ionization-in-a-row width=1}
Các năng lượng ion hoá thứ nhất từ hydrogen đến argon. Chấm: đo được [@kramida2024]. Nét đứt: các electron mang dấu cộng, tính ra. Hai bên khớp nhau ở hai nguyên tố đầu, rồi không bao giờ khớp nữa.
:::

Hàng thứ ba có 8 nguyên tố chứ không phải 18. Riêng cái dấu không giải thích được điều đó; bạn còn cần biết rằng trong các nguyên tử sau argon, 3d đắt hơn 4s. Trong P1 đó là cái thang của các mức (@sec:pul-ladder), và P5 cho biết các lí do.

## Vì sao hòn đá cứng {#sec:spi-stone}

Hãy ấn bàn tay lên mặt bàn. Nó không lún vào. Riêng các điện tích không giải thích được điều này. Lấy hai nguyên tử helium làm ví dụ. Ở nhiệt độ phòng, hai nguyên tử thật bay qua nhau mà không tạo thành phân tử. Chúng tôi đã tính xem chúng sẽ làm gì nếu cả bốn electron ở chung được trong một orbital quanh cả hai hạt nhân, như hai electron của hydrogen. Chúng sẽ liên kết với nhau bằng chừng 25 eV, mạnh gấp năm lần hai nguyên tử hydrogen, và hai hạt nhân chỉ cách nhau 44 pm. Một đám đông lớn hơn còn lún vào nhau sâu hơn nữa.

Chúng không làm thế, vì các đám mây không thể cứ nằm chồng lên nhau. Trong helium, hoặc trong một ion của một muối, các trạng thái gần hạt nhân đã đầy. Khi hai đám mây đầy bị ép vào một căn phòng, căn phòng ấy có quá nhiều electron cho trạng thái thấp nhất của nó, và một số phải leo lên trạng thái cao hơn (@fig:spi-squeezed-stone). Bàn tay của bạn sẽ phải trả cái giá ấy.

::: figure fig:spi-squeezed-stone {fig=q1-06-squeezed-stone width=1}
Hai căn phòng đầy bị ép vào một. Bốn electron không vừa trong trạng thái thấp nhất, nên hai electron phải leo lên. Các mức là của một cái hộp phẳng dài 0,3 nm, tính ra.
:::

Một cái hộp cho biết cái giá ấy lớn cỡ nào. Hãy lấy hai căn phòng dài 0,3 nm, cỡ một nguyên tử, mỗi phòng có hai electron ở mức thấp nhất. Trong một căn phòng như thế, mức thấp nhất là $0{,}376/0{,}3^2 = 4{,}18$ eV. Tất cả bốn electron có $4 \times 4{,}18 = 17$ eV. Bây giờ cho cả bốn vào *một* căn phòng như thế. Hai electron ở lại mức 1 và hai electron phải lên mức 2, đắt gấp bốn lần: $(2 \times 1 + 2 \times 4) \times 4{,}18 = 42$ eV. Hoá đơn là 25 eV. Một liên kết chỉ trả 2 đến 5 eV. Đây là một mô hình có một chiều và tường cứng, còn trong nguyên tử thật, khi bạn ấn, các đám mây chỉ chồng lên nhau ở rìa. Nhưng nó cho thấy vì sao lực đẩy bắt đầu đột ngột đến thế. Chồng lên nhau thêm một chút, và cái giá vượt xa mọi thứ mà hoá học có thể trả.

Vậy hòn đá cứng vì hai lí do, và bạn cần cả hai. Lực hút của các điện tích giữ các nguyên tử của nó lại với nhau. Cái dấu giữ cho chúng không lún vào nhau.

## Thêm electron, thêm chỗ {#sec:spi-more-room}

Một hòn đá là một chuyện, một quả núi là chuyện khác. Hãy cho $N$ electron vào *cùng một* cái hộp. Không có quy tắc thì tất cả ngồi ở mức 1, và năng lượng là $N$ lần $E_1$. Có quy tắc thì chúng lấp các mức theo từng cặp, và tổng của các bình phương cho
$$ E = 2\,(1^2 + 2^2 + \ldots)\,E_1 = \frac{N(N + 1)(N + 2)}{12}\,E_1 \qquad (N \text{ chẵn}). $$ {#eq:spi-many-in-a-box}
Hãy kiểm tra: với $N = 2$ nó là $2E_1$, và với $N = 4$ nó là $10E_1$, như trong căn phòng bị ép. Với mười electron, nó là $110E_1$ thay cho $10E_1$ (@fig:spi-energy-grows-faster).

::: figure fig:spi-energy-grows-faster {fig=q1-06-energy-grows-faster width=0.9}
Năng lượng của $N$ electron không có điện tích trong một cái hộp phẳng, có quy tắc và không có quy tắc. Tính ra.
:::

Muốn giữ cho năng lượng của mỗi electron thấp, bạn phải cho các electron một cái hộp lớn hơn khi số electron tăng lên. Vật chất làm đúng như vậy. Hai lít nước chiếm chỗ gấp đôi một lít, và bạn chưa bao giờ ngạc nhiên về điều đó. Với các electron mang dấu cộng thì không như thế. Càng gom nhiều lại, tất cả càng liên kết chặt hơn. Điều này đã được chứng minh cho những đám đông lớn gồm hạt nhân và electron, lần đầu bởi Dyson và Lenard năm 1967 và 1968, rồi đơn giản hơn bởi Lieb và Thirring năm 1975 [@wikipediastabilityofmatter2026]. Các chứng minh ấy dài, và ở đây ta chỉ nhắc tên chúng.

Vậy là một cái dấu: nó giữ hai electron cùng spin ở xa nhau, nó cho bảng tuần hoàn các hàng, và nó cho hòn đá kích thước.

::: check chk:spi-stone
1. Một nguyên tố có các năng lượng ion hoá 8,3; 25,2; 37,9; 259 và 340 eV. Có bao nhiêu electron ở ngoài orbital 1s? Đó là nguyên tố nào?
2. Nếu phải nói trong hai câu, cái gì chặn bàn tay bạn trên mặt bàn (@fig:spi-check-stone)? Không được dùng từ "rắn".
3. Sáu electron ở trong một cái hộp, ở trạng thái thấp nhất. Năng lượng là bao nhiêu, tính bằng $E_1$? Nếu không có quy tắc thì là bao nhiêu?
4. Trong một thế giới mà các electron không ngại ở chung, helium có khác đi không?
:::

::: figure fig:spi-check-stone {fig=q1-06-check-stone width=0.85}
Cho câu 2. Một ngón tay, mặt bàn, và hình phóng to chỗ hai bên chạm nhau.
:::
