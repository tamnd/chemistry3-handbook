---
title: Năng lượng ở đâu
source: content/P10-nuclear-and-radiochemistry/11-splitting/03-where-the-energy-is.md
source_hash: 94a8e519
translator: agent:vi-2026-12
reviewed_by: ""
---

Một neutron bước vào với năng lượng của một phân tử trong không khí ấm. Rồi hai mảnh bay ra xa nhau với năng lượng gấp bảy tỉ lần. *Ai đã trả tiền?* Không phải neutron. Mục này tính sổ, hai lần.

::: figure fig:spt-slow-guest {fig=p10-11-slow-guest-loud-party width=1}
Vị khách và bữa tiệc. Bên trái là năng lượng chuyển động của một neutron chậm, 0,025 eV. Bên phải là của hai mảnh, khoảng 170 triệu eV. Mỗi bậc của thang là một hệ số mười.
:::

## Từ các khối lượng {#sec:spt-from-masses}

Bạn biết quy tắc: khối lượng trước trừ khối lượng sau (@law:nls-released). Với một lần vỡ, nó là

$$Q = \big(m_\mathrm{U} + m_\mathrm{n} - m_1 - m_2 - k\,m_\mathrm{n}\big)\,c^2.$$ {#eq:spt-released}

Ở đây $m_1$ và $m_2$ là khối lượng của hai nguyên tử mới, và $k$ là số neutron tự do. Tất cả đều là khối lượng của cả nguyên tử. 92 electron có mặt ở cả hai bên, vì $Z_1 + Z_2 = 92$.

Một trong những cách uranium-235 (urani) tách ra là

$$\ce{^{235}_{92}U + ^{1}_{0}n -> ^{144}_{56}Ba + ^{89}_{36}Kr + 3 ^{1}_{0}n}.$$

Hãy đếm trước đã. Ở trên: $235 + 1 = 236$ và $144 + 89 + 3 = 236$. Ở dưới: $92 = 56 + 36$. *Không thiếu một hạt nào.*

::: example ex:spt-one-split (Năng lượng của một lần vỡ)
*Câu hỏi.* Lần vỡ này giải phóng bao nhiêu năng lượng, cho một nguyên tử và cho một mol?

*Hãy đoán trước.* Đốt một mol carbon thì được 394 kJ. Ở đây gấp một nghìn lần, một triệu lần, hay hơn nữa?

*Các khối lượng* [@wang2021b], tính bằng u:

| Trước | | Sau | |
| :--- | ---: | :--- | ---: |
| uranium-235 | 235,043928 | barium-144 (bari) | 143,922955 |
| neutron | 1,008665 | krypton-89 | 88,917835 |
| | | 3 neutron | 3,025995 |
| tổng | 236,052593 | tổng | 235,866785 |

*Các bước.* Hiệu là 0,185808 u. Nhân với 931,494 MeV/u, ta được $Q = 173{,}1$ MeV. Tính bằng jun, đó là $173{,}1 \times 1{,}602 \times 10^{-13}\ \mathrm{J} = 2{,}77 \times 10^{-11}$ J. Cho một mol lần vỡ, hãy nhân với $N_\mathrm{A}$: $1{,}67 \times 10^{10}$ kJ/mol.

*Nhìn lại.* Như vậy là gấp 42 triệu lần một mol carbon. Khối lượng thiếu đi là 0,079 phần trăm của toàn bộ. Còn riêng một lần vỡ có $2{,}8 \times 10^{-11}$ J. Chừng ấy nâng được một hạt cát mịn, nặng một micrôgam, lên cao ba milimét. *Một nguyên tử* làm được điều đó.
:::

Năng lượng từ đâu đến? Tất cả các hạt vẫn còn đó. Nhưng trong hai mảnh, chúng được *liên kết chặt hơn* so với trong uranium. Trên đường cong năng lượng liên kết, mỗi hạt đi lên gần một MeV.

::: figure fig:spt-binding {fig=p10-11-binding-curve-from-the-right width=1}
Phía bên phải của đường cong liên kết [@wang2021b], với đường đi từ uranium-235 đến barium-144 và krypton-89. Thang không bắt đầu từ không.
:::

$$144 \times \qty{8.265}{} + 89 \times \qty{8.615}{} - 235 \times \qty{7.591}{} = \qty{1190.2}{} + \qty{766.7}{} - \qty{1783.9}{} = \qty{173.0}{}\ \mathrm{MeV}.$$

Vẫn con số ấy, chỉ khác ở chỗ làm tròn. Phải thế thôi, vì các năng lượng liên kết được tính ra từ các khối lượng.

## Từ sức đẩy của hai điện tích {#sec:spt-two-charges}

Một phép cộng làm hai lần từ cùng một bảng thì không phải là kiểm tra. Vậy đây là một phép kiểm tra đến từ một góc khác, chính phép mà Meitner và Frisch đã làm trên thân cây. Nó không cần khối lượng nào, chỉ cần một điện tích và một kích thước.

Hãy nghĩ đến khoảnh khắc đầu tiên sau khi giọt đã tách. Hai quả cầu có $Z_1$ và $Z_2$ proton chạm vào nhau. Từ đây chỉ còn sức đẩy điện tác dụng, và toàn bộ năng lượng của nó biến thành chuyển động.

::: derivation der:spt-two-charges (Năng lượng của hai quả cầu chạm nhau)
Với hai điện tích $Z_1 e$ và $Z_2 e$ có tâm cách nhau $d$, định luật Coulomb cho năng lượng $Z_1 Z_2 e^2/(4\pi\varepsilon_0 d)$. Hãy đặt các hằng số vào, cho $d = 1$ fm:
$$\frac{(\qty{1.602}{} \times 10^{-19}\ \mathrm{C})^2}{4\pi \times \qty{8.854}{} \times 10^{-12}\ \mathrm{F/m} \times 10^{-15}\ \mathrm{m}} = \qty{2.307}{} \times 10^{-13}\ \mathrm{J} = \qty{1.44}{}\ \mathrm{MeV}.$$
Vậy với $d$ tính bằng femtômét
$$E = \qty{1.44}{}\ \mathrm{MeV} \times \frac{Z_1 Z_2}{d/\mathrm{fm}}.$$ {#eq:spt-two-charges}
Đối với bên ngoài, một quả cầu mang điện tác dụng như thể toàn bộ điện tích của nó nằm ở tâm. Nếu hai quả cầu chạm nhau thì $d$ là tổng hai bán kính.
:::

::: example ex:spt-rough-check (Một phép kiểm tra thô)
*Câu hỏi.* Barium-144 và krypton-89 đẩy nhau ra với năng lượng bao nhiêu, nếu lúc đầu chúng là hai quả cầu chạm nhau?

*Cách làm.* Bán kính của một hạt nhân là khoảng $1{,}2\ \mathrm{fm} \times M^{1/3}$. Đó là 6,3 fm cho barium và 5,4 fm cho krypton, nên $d = 11{,}7$ fm. Khi ấy
$$E = \qty{1.44}{} \times \frac{56 \times 36}{\qty{11.65}{}}\ \mathrm{MeV} = 249\ \mathrm{MeV}.$$

*Nhìn lại.* Độ lớn thì đúng: vài trăm MeV, không phải một và cũng không phải một triệu. Nhưng nó *quá nhiều*, dư gần một nửa. Các khối lượng cho phép 173 MeV, không hơn. Vậy hình ảnh hai quả cầu tròn hẳn là sai. Khi tách ra, các mảnh không tròn. Chúng còn bị kéo dài, tâm của chúng cách nhau xa hơn, và sức đẩy yếu hơn. Với $d = 17$ fm thì phép tính ra đúng. *Một phép kiểm tra lệch đi một nửa có thể dạy ta nhiều hơn một phép vừa khít.*
:::

Bằng cách này, Meitner và Frisch tìm được khoảng 200 MeV, và họ thấy ngay rằng các khối lượng cũng cho chừng ấy [@meitnerfrisch1939]. Hai con đường không biết gì về nhau đã gặp nhau ở một con số. Sau đó không ai còn phải tin lời họ nữa. Ai cũng tính được.

## Nó rời đi dưới dạng nào {#sec:spt-forms}

Con số 173 MeV thuộc về một cặp mảnh, và chỉ thuộc về khoảnh khắc đầu tiên. Có hàng trăm cặp, và các mảnh còn tiếp tục biến đổi rất lâu. Tính trung bình trên mọi lần vỡ của uranium-235 do neutron chậm, các bảng cho như sau [@wikipediauraniumtwothirtyfive2026].

| Dạng | MeV | Khi nào |
| :--- | ---: | :--- |
| chuyển động của hai mảnh | 169,1 | ngay lập tức |
| chuyển động của các neutron tự do | 4,8 | ngay lập tức |
| tia gamma | 7,0 | ngay lập tức |
| hạt beta của các mảnh | 6,5 | về sau |
| tia gamma của các mảnh | 6,3 | về sau |
| phản neutrino | 8,8 | về sau |
| tổng cộng | 202,5 | |

::: figure fig:spt-forms {fig=p10-11-where-the-energy-goes width=1}
202,5 MeV đi đâu, tính bằng MeV cho một lần vỡ. Thanh đặc là ngay lập tức, thanh sọc là về sau, từ các phân rã của các mảnh.
:::

Năm phần sáu là chuyển động của hai mảnh. Chúng lao vào các nguyên tử xung quanh, chậm lại, và cái còn lại là *nhiệt*. Các phản neutrino hầu như không gặp gì. Chúng bay ra ngoài, xuyên qua tường, qua Trái Đất và qua bạn, và không ai lấy lại được phần của chúng.

Hai mảnh của chúng ta có hợp với bảng không? Barium-144 đi tiếp đến neodymium-144, và krypton-89 đi tiếp đến yttrium-89. Các khối lượng nói rằng việc đó cho thêm 12,0 và 11,2 MeV. Vậy 173,1 MeV đến ngay và 23,2 đến sau, tổng cộng 196. Trung bình của bảng là 181 ngay và 22 về sau. Với một cặp trong hàng trăm cặp thì như thế là khớp tốt.

::: example ex:spt-gram-and-coal (Một gam và hai tấn)
*Câu hỏi.* Hãy tưởng tượng mọi nguyên tử trong một gam uranium-235 đều đã vỡ. Bao nhiêu than đá cho cùng lượng nhiệt, nếu một kilôgam than cho 30 MJ?

*Cách làm.* Một gam có $6{,}022 \times 10^{23}/235{,}04 = 2{,}56 \times 10^{21}$ nguyên tử. Với 173,1 MeV cho mỗi nguyên tử, tính theo cặp mảnh đầu tiên của chúng ta, ta được $2{,}56 \times 10^{21} \times 2{,}77 \times 10^{-11}\ \mathrm{J} = 7{,}1 \times 10^{10}$ J, tức 71 GJ. Than đá: $71\,000\ \mathrm{MJ}/30\ \mathrm{MJ/kg} = 2400$ kg.

*Nhìn lại.* Một gam so với 2,4 tấn. Đây là một phép tính về các nguyên tử, không mô tả cỗ máy nào. 30 MJ/kg là một con số tròn mà chúng tôi chọn cho loại than tốt.
:::

::: figure fig:spt-gram-coal {fig=p10-11-gram-and-coal width=1}
Một gam bên cạnh 2,4 tấn. Đống than được vẽ đúng tỉ lệ với người, còn gam kim loại thì không: nó sẽ là một hạt bốn milimét.
:::

::: figure fig:spt-check-neutrons {fig=p10-11-check-count-the-neutrons width=1}
Dùng cho @chk:spt-count. Ba lần vỡ của uranium-235 với một neutron. Mỗi hàng có một chỗ trống.
:::

::: check chk:spt-count
Hãy nhìn @fig:spt-check-neutrons.

1. Điền vào ba chỗ trống.
2. Ở mỗi hàng, trước và sau có bao nhiêu hạt?
3. Có người nói: "Khối lượng đã thành năng lượng, vậy hẳn phải có vài hạt biến mất." Phép đếm của bạn nói gì?
4. Phần lớn năng lượng rời đi dưới dạng nào, và cuối cùng nó là gì?
:::

*Nhìn lại.* Năng lượng không nằm ở vị khách. Nó nằm trong sức đẩy của 92 proton, bị lớp da của giọt giữ lại. Và nó gấp khoảng ba mươi lần những gì một phân rã alpha cho. Cho đến đây chỉ có một câu hỏi quá dễ: chúng ta mới nói về *một* cặp. Có những cặp nào?
