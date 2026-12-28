---
title: Cân chất keo
source: content/P10-nuclear-and-radiochemistry/02-which-nuclei-last/03-weighing-the-glue.md
source_hash: ef60c5ef
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy hai nguyên tử hydrogen (hiđro) và hai neutron, rồi cân chúng. Sau đó cân một nguyên tử helium-4 (heli). Nó được dựng từ đúng những phần ấy: hai proton, hai neutron, hai electron. Vậy mà helium lại nhẹ hơn. *Phần còn thiếu ở đâu?*

## Một khối lượng bị thiếu {#sec:nls-missing-mass}

Người ta biết các khối lượng này đến rất nhiều chữ số, nhờ đường bay của các ion trong điện trường và từ trường (@sec:nuc-a-scale-for-single-ions). Trong mục này chúng lấy từ một bản đánh giá của năm 2020 [@wang2021b].

| Hạt | Khối lượng, u |
| :--- | ---: |
| hydrogen-1, cả nguyên tử | 1,00782503 |
| neutron | 1,00866492 |
| helium-4, cả nguyên tử | 4,00260325 |

Hai nguyên tử hydrogen và hai neutron cộng lại có $2 \times 1{,}00782503 + 2 \times 1{,}00866492 = 4{,}03297990$ u. Nguyên tử helium ít hơn 0,030377 u. Như vậy là 0,76 phần trăm khối lượng của chính nó. Một gam helium thiếu 7,6 mg, và một cái cân ở trường sẽ cho thấy điều này, nếu bạn cân được các phần trước đó.

::: figure fig:nls-missing-mass {fig=p10-02-the-missing-mass width=1}
Trên đĩa cân bên trái là các phần, trên đĩa cân bên phải là một nguyên tử helium. Hai bên có số electron như nhau. Cái cân này chỉ là tưởng tượng: người ta cân từng nguyên tử qua đường bay của chúng, không phải trên đĩa cân.
:::

::: definition def:nls-missing-mass (Độ hụt khối) {lean="none: một định nghĩa"}
**Độ hụt khối** của một nuclit là khối lượng của các phần tách rời trừ đi khối lượng của chính nó. Các phần là $Z$ nguyên tử hydrogen và $N_\mathrm{n}$ neutron:
$$\Delta m = Z\,m_\mathrm{H} + N_\mathrm{n}\,m_\mathrm{n} - m.$$
:::

Vì sao lại là *nguyên tử* hydrogen, khi ta nói về hạt nhân? Vì $m$ là khối lượng của cả một nguyên tử. Trong đó có $Z$ electron. Khi ấy $Z$ nguyên tử hydrogen cũng mang theo $Z$ electron, và chúng triệt tiêu nhau. Các electron của một nguyên tử nặng liên kết với nguyên tử, và điều này gây thêm một sai số nhỏ. Sai số ấy thấp hơn nhiều so với một phần trăm của các năng lượng ở đây.

Dọc đường không có gì mất đi. Khi các phần đến với nhau, chúng toả năng lượng, dưới dạng tia gamma và chuyển động, và năng lượng ấy đã mang khối lượng đi. Với một đơn vị u, đó là 931,494 MeV [@codata2022].

::: definition def:nls-binding-energy (Năng lượng liên kết hạt nhân) {lean="none: một định nghĩa"}
**Năng lượng liên kết hạt nhân** $E_\mathrm{b}$ là năng lượng bạn phải trả để tách một hạt nhân thành từng proton và từng neutron.
:::

::: law law:nls-binding (Năng lượng từ một độ hụt khối) {lean="none: một hệ thức giữa các khối lượng đã đo"}
$$E_\mathrm{b} = (Z\,m_\mathrm{H} + N_\mathrm{n}\,m_\mathrm{n} - m)\,c^2$$ {#eq:nls-binding}
Mọi khối lượng đều là của cả nguyên tử. Khi khối lượng tính bằng u, hãy nhân với 931,494 MeV/u.
:::

Năng lượng liên kết là một *món nợ*, không phải một cái kho. Một hạt nhân có năng lượng liên kết lớn không chứa năng lượng ấy bên trong, sẵn sàng đưa ra. Nó đã cho đi rồi. Một vật nằm càng sâu dưới giếng thì kéo nó lên càng tốn.

::: example ex:nls-helium (Helium liên kết chặt đến đâu?)
*Ta muốn tìm.* Năng lượng liên kết của helium-4, cho cả hạt nhân và cho mỗi hạt.

*Kế hoạch.* Độ hụt khối, nhân 931,494 MeV/u, chia cho 4.

*Các bước.* Độ hụt khối là 0,030377 u, nên $E_\mathrm{b} = 0{,}030377 \times 931{,}494 = 28{,}30$ MeV. Tính cho mỗi hạt trong bốn hạt, đó là 7,07 MeV.

*Cách thứ hai.* Hạt nhân của hydrogen nặng, hydrogen-2, có năng lượng liên kết 2,22 MeV. Hai hạt nhân như thế có 4,45 MeV. Nếu chúng ghép lại thành helium, các khối lượng cho biết 23,85 MeV thoát ra. Tổng lại là 28,30 MeV.

*Nhìn lại.* Tính cho mỗi hạt, tách helium tốn hơn sáu lần so với tách hydrogen-2 (1,11 MeV). *Hãy nhớ con số lớn này.* Ở @sec:nls-price-list nó giải thích vì sao helium có thể rời khỏi một hạt nhân nặng.
:::

## Đường cong {#sec:nls-curve}

Hãy làm như vậy cho mọi nuclit. Một hạt nhân lớn có năng lượng liên kết lớn, vì nó có nhiều hạt. Để so sánh cho công bằng, ta chia cho số hạt.

::: figure fig:nls-binding-curve {fig=p10-02-binding-curve width=1 interactive=binding-curve}
Năng lượng liên kết trên mỗi hạt, cho các nuclit bền và cho ba nuclit nặng sống lâu, tính từ các khối lượng của bản đánh giá [@wang2021b]. Phần từ 40 đến 80 được vẽ lại bên dưới, theo một thang không bắt đầu từ số không.
:::

Hãy đọc từ bên trái. Đường cong đi lên rất dốc, với một đỉnh nhọn ở helium. Đến oxygen (oxi) nó đạt 8 MeV rồi thành phẳng. Chỗ cao nhất nằm gần số khối 60, thấp hơn 8,8 MeV một chút. Sau đó nó đi xuống chậm, tới 7,57 MeV ở uranium (urani).

Cả hai sườn đều có một lí do mà bạn đã biết.

- *Ở bên trái*, các hạt nhân còn nhỏ. Hầu như hạt nào cũng ngồi ở bề mặt và có ít láng giềng. Một hạt nhân lớn hơn cho mỗi hạt thêm láng giềng, đến một giới hạn.
- *Ở bên phải*, số láng giềng không tăng nữa, nhưng lực đẩy của các proton thì tăng (@ex:nls-push-inside). Nó lấy đi mỗi lúc một nhiều.

Đây là câu trả lời cho câu hỏi ở phần mở đầu. Trong ba hạt nhân, sắt giữ các hạt của mình chặt nhất, với 8,79 MeV cho mỗi hạt. Uranium có 7,57 và helium có 7,07 MeV. Hạt nhân lớn nhất không phải là hạt nhân chắc nhất, và hạt nhân nhỏ nhất cũng không phải.

::: example ex:nls-iron-and-nickel (Ai đứng ở đỉnh?)
*Câu hỏi.* Nhiều sách in rằng sắt-56 là hạt nhân liên kết chặt nhất. Có đúng không?

*Các con số.* Tất cả tính bằng MeV trên mỗi hạt.

| Nuclit | $E_\mathrm{b}/M$ |
| :--- | ---: |
| sắt-56 | 8,7904 |
| nickel-60 | 8,7808 |
| sắt-58 | 8,7923 |
| nickel-62 | 8,7946 |

Đứng ở đỉnh là nickel-62. Khoảng chênh là 0,0042 MeV, một phần hai nghìn. Các khối lượng được biết chính xác hơn thế vài trăm lần, nên thứ tự này là chắc chắn.

*Câu nói kia từ đâu ra?* Hãy hỏi một câu khác: nguyên tử nào có *khối lượng* nhỏ nhất trên mỗi hạt? Với sắt-56 là 0,998838 u, với nickel-62 là 0,998844 u. Lần này sắt-56 thắng. Trong số các hạt của nó có nhiều proton hơn, 26 trên 56 so với 28 trên 62, và một nguyên tử hydrogen thì nhẹ hơn một neutron.

*Nhìn lại.* Có hai câu hỏi, "khó tách ra nhất" và "nhẹ nhất trên mỗi hạt", với hai câu trả lời. Một bách khoa thư cũng kể câu chuyện này [@wikipedianickelsixtytwo2026]. Hãy nói rõ bạn đang hỏi câu nào.
:::

## Ghép lại và tách ra {#sec:nls-join-split}

Trong mọi biến đổi của hạt nhân, một quy tắc cho biết năng lượng. Cộng các khối lượng trước, cộng các khối lượng sau, rồi lấy hiệu.

::: law law:nls-released (Năng lượng toả ra) {lean="none: một hệ thức giữa các khối lượng đã đo"}
$$Q = (m_\text{trước} - m_\text{sau})\,c^2$$ {#eq:nls-released}
$Q$ dương nếu biến đổi toả ra năng lượng. Nếu số proton và số neutron giữ nguyên, $Q$ cũng bằng năng lượng liên kết sau biến đổi trừ đi năng lượng liên kết trước đó.
:::

Một biến đổi chỉ có thể tự xảy ra khi $Q$ dương. Câu này sẽ làm phần lớn công việc của chương. Nhưng nó chỉ là một giấy phép. Nó không nói khi nào biến đổi đến, hay có đến không.

Bây giờ hãy nhìn lại đường cong. Mọi lối đi *lên* đều toả ra năng lượng, và có hai lối lên.

::: figure fig:nls-join-or-split {fig=p10-02-join-or-split width=1}
Hai lối lên đỉnh của đường cong. Từ bên trái, các hạt nhân nhỏ ghép lại. Từ bên phải, một hạt nhân lớn tách ra. Các mũi tên cho biết phần lợi tính cho mỗi hạt.
:::

*Từ bên trái: ghép lại.* Nếu bốn nguyên tử hydrogen thành một nguyên tử helium, 26,73 MeV sẽ thoát ra. Đó là 0,71 phần trăm khối lượng của chúng, và tính cho mỗi hạt thì gấp bảy lần việc tách uranium. Mặt Trời sống nhờ nó (@sec:dec-split-and-join).

*Từ bên phải: tách ra.* Uranium-235 có 7,59 MeV cho mỗi hạt. Các hạt nhân ở khoảng giữa, có 90 đến 145 hạt, có khoảng 8,5 MeV. Nếu một hạt nhân uranium vỡ thành hai mảnh như thế, mỗi hạt được lợi khoảng 0,9 MeV. Với 235 hạt, tổng cộng là khoảng 200 MeV. Chương 11 kể người ta đã tìm ra điều này như thế nào.

Giữa hai lối là đỉnh phẳng. Một hạt nhân sắt hay nickel không có chỗ nào để đi: ghép lại hay tách ra đều không toả năng lượng.

## Gấp một triệu lần ngọn lửa {#sec:nls-million}

Những con số này lớn đến đâu? Hãy so sánh chúng với hoá học, lúc nào cũng tính cho *một nguyên tử*.

::: figure fig:nls-million {fig=p10-02-million-times-fire width=1}
Năng lượng cho một nguyên tử hoặc một sự kiện, tính bằng electronvolt. Mỗi vạch của thang là mười lần.
:::

- Một nguyên tử carbon cháy thành carbon dioxide toả ra 4,1 eV (tức là 393,5 kJ cho mỗi mol).
- Một hạt nhân uranium-238 phóng ra helium toả ra 4,27 *triệu* electronvolt.
- Bốn nguyên tử hydrogen thành helium: 26,7 triệu.
- Một hạt nhân nặng tách ra: khoảng 200 triệu.

Hệ số là khoảng một triệu, và lí do nằm ở các lực. Trong một biến đổi hoá học, các electron dịch chuyển chút ít trong những trường trải ra khắp một nguyên tử. Trong một biến đổi hạt nhân, các hạt dịch chuyển trong một cái giếng hẹp hơn một trăm nghìn lần và sâu hơn một triệu lần.

Cũng vì thế mà hoá học không bao giờ nhận ra một khối lượng bị thiếu. Nếu 12 g carbon cháy, các sản phẩm nhẹ hơn carbon và oxygen 4,4 × 10⁻⁹ g. Không cái cân nào cho thấy điều đó. Trong phòng thí nghiệm, định luật bảo toàn khối lượng không sai. Nó đúng đến chín chữ số.

::: check chk:nls-glue
::: figure fig:nls-check-glue {fig=p10-02-check-glue-from-masses width=1}
Khối lượng của ba hạt, tính bằng u.
:::

1. Từ @fig:nls-check-glue, hãy tính độ hụt khối của oxygen-16, rồi năng lượng liên kết trên mỗi hạt của nó.
2. Điểm này có nằm khớp trên đường cong không?
3. Có người nói: "Oxygen có năng lượng liên kết lớn hơn helium, nên trong nó có nhiều năng lượng hơn để thoát ra." Sai ở đâu?
4. Hai hạt nhân carbon-12, có 7,68 MeV cho mỗi hạt, và một hạt nhân magnesium-24, có 8,26 MeV. Ghép lại thì toả năng lượng hay tốn năng lượng? Bao nhiêu?
:::

*Nhìn lại.* Cái cân cho biết một hạt nhân nằm sâu đến đâu. Helium nằm sâu so với cỡ của nó, nickel-62 nằm sâu nhất tính trên mỗi hạt, và uranium nằm cao hơn một chút. Bây giờ ta dùng chính cái cân ấy cho những láng giềng có *cùng* số khối, và ở đó các khoảng chênh thì nhỏ nhưng quyết định tất cả.
