---
title: Bài tập
source: content/P3-chemical-thermodynamics/03-the-heat-tables/exercises.md
source_hash: c9329882
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài có một gợi ý trong phần lời giải. Bài nào cũng chỉ cần bút chì và máy tính bỏ túi. Không bài nào đòi bạn đốt thứ gì.

Các giá trị sau dùng cho cả trang. $\Delta_\mathrm{f}H^\circ$ ở 25 °C, tính bằng kJ/mol: $\ce{CO2(g)}$ −393,51, $\ce{CO(g)}$ −110,53, $\ce{H2O(l)}$ −285,83, $\ce{H2O(g)}$ −241,83, $\ce{NH3(g)}$ −45,94, $\ce{CH4(g)}$ −74,81. $RT = 2{,}479$ kJ/mol.

## Những bước đầu tiên

::: exercise exr:tab-three-fuels {level=1 kind=computation}
Hãy đi từ bình kín sang bình hở, hoặc ngược lại. Nước ở đây đều là nước lỏng.

1. Naphthalene, $\ce{C10H8(s) + 12O2(g) -> 10CO2(g) + 4H2O(l)}$, với $\Delta U = -5156$ kJ/mol.
2. Đường, $\ce{C12H22O11(s) + 12O2(g) -> 12CO2(g) + 11H2O(l)}$, với $\Delta U = -5652$ kJ/mol.
3. Ethanol, $\ce{C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)}$, với $\Delta H = -1366{,}8$ kJ/mol.
:::

::: exercise exr:tab-crisps {level=1 kind=context}
Một gói khoai tây lát chiên giòn, nhãn hiệu do chúng tôi đặt ra, có trong 100 g: chất béo 33 g, carbohydrate 52 g, protein 6 g, chất xơ 4 g. Các hệ số ở @fig:tab-label.

1. Trên gói phải ghi bao nhiêu kcal và bao nhiêu kJ?
2. Bao nhiêu phần năng lượng đến từ chất béo?
3. Một bình thép sẽ tìm thấy nhiều hơn, ít hơn, hay vẫn thế? Hãy xem @fig:tab-body và cho một con số với protein.
:::

::: exercise exr:tab-missing-side {level=1 kind=computation}
Trong @fig:tab-problem-net có một cạnh không ghi số. Đó là phản ứng của methane với hơi nước, dùng để sản xuất hydrogen trong những nhà máy lớn. Hãy tìm nó bằng hai đường, một lần qua các khí đã cháy và một lần qua carbon dioxide cùng với hydrogen. Hai kết quả có khớp nhau không?
:::

::: figure fig:tab-problem-net {fig=p3-03-problem-net-with-a-hole width=0.9}
Cho @exr:tab-missing-side. Bốn trạm có cùng những nguyên tử, năm cạnh đã đo và một chỗ trống. Tính bằng kJ/mol, nước đều ở thể hơi.
:::

::: exercise exr:tab-cp-lines {level=1 kind=data views=true}
@fig:tab-problem-cp có nhiệt dung của chất phản ứng và của sản phẩm, cho một phản ứng do chúng tôi đặt ra. Ở 300 K phản ứng toả 50 kJ/mol. Hãy vẽ tay xem $\Delta H$ đi thế nào từ 300 K đến 900 K. Đánh dấu chỗ dốc nhất và chỗ nằm ngang. Ngoài số −50 lúc đầu, bạn không cần con số nào.
:::

::: figure fig:tab-problem-cp {fig=p3-03-problem-cp-lines width=0.85}
Cho @exr:tab-cp-lines. Chất phản ứng (đứt nét) và sản phẩm (liền nét) của một phản ứng do chúng tôi đặt ra.
:::

## Hai ý cùng một lúc

::: exercise exr:tab-sugar-rise {level=2 kind=estimation}
Bạn đốt 1,0 g đường trong nhiệt lượng kế của Dickinson. Trước hết hãy nhẩm độ tăng bằng những số tròn. Rồi tính. Muốn nhiệt độ tăng 3 K thì bạn lấy bao nhiêu đường? Vì sao không ai lấy 20 g?
:::

::: exercise exr:tab-unknown {level=2 kind=data}
Một mẫu 0,600 g cháy trong một nhiệt lượng kế có $C = 14\,280$ J/K. Dây mồi cho 45 J. @fig:tab-problem-unknown có các số đo. Hãy tìm độ tăng đã hiệu chỉnh và nhiệt của một gam. Đó là chất nào: đường (16,5 kJ/g), benzoic acid (26,4 kJ/g) hay naphthalene (40,2 kJ/g)?
:::

::: figure fig:tab-problem-unknown {fig=p3-03-problem-unknown-sample width=0.95}
Cho @exr:tab-unknown. Đây là các số đo mô phỏng. Thời điểm $t_\mathrm{m}$ đã được đánh dấu.
:::

::: exercise exr:tab-unknown-levels {level=2 kind=data views=true}
Hãy biến kết quả của @exr:tab-unknown thành một sơ đồ các mức năng lượng cho một mol, có ghi phương trình. Vẽ một mũi tên liền nét cho $\Delta U$ và một mũi tên thứ hai cho $\Delta H$. Trên một trang giấy mà $\Delta U$ dài 10 cm, chỗ chênh giữa hai mũi tên dài bao nhiêu?
:::

::: exercise exr:tab-water-500 {level=2 kind=computation}
Hydrogen và oxygen tạo thành hơi nước. Hãy tính $\Delta H$ ở 500 K với các nhiệt dung ở 298 K: hơi nước 33,59, hydrogen 28,84 và oxygen 29,38 J/(mol K). Bảng JANAF ghi −243,83 kJ/mol. Ở đây cách đơn giản có đủ tốt không? Vì sao nó tốt hơn so với trường hợp ammonia?
:::

::: exercise exr:tab-sum-error {level=2 kind=derivation}
Một giá trị $x$ biết được với sai số $s$.

1. Chứng tỏ rằng sai số của $7x$ là $7s$.
2. Bảy giá trị *khác nhau* $x_1, \dots, x_7$ đều có sai số $s$, và các sai số không liên quan gì đến nhau. Chứng tỏ rằng sai số của tổng là $\sqrt{7}\,s$.
3. Thay 0,13 kJ/mol vào. Carbon dioxide của benzoic acid thuộc trường hợp nào?
:::

::: exercise exr:tab-net-to-table {level=2 kind=data views=true}
Hãy lập một bảng từ @fig:tab-net. Với mỗi nút, ghi công thức, thể, $\Delta_\mathrm{f}H^\circ$ và những sợi mà nó treo vào. Tự tính các giá trị trong ô viền nét đứt, đừng đọc chúng từ hình. Nút nào treo vào nhiều sợi nhất?
:::

::: exercise exr:tab-pellets {level=2 kind=context}
Trên một bao viên nén gỗ, nhãn hiệu do chúng tôi đặt ra, có ghi 4,8 kWh cho mỗi kilôgam, và mỗi lít nặng 0,65 kg. Nhiên liệu kia là methane. Trong cả hai trường hợp, hơi nước đều bay ra ống khói.

1. 1 kg methane cho bao nhiêu kWh?
2. Bao nhiêu kilôgam và bao nhiêu lít viên nén thay được 1 kg methane? Ở 1 bar và 25 °C, chỗ methane ấy là bao nhiêu lít?
3. "Khí đốt là nhiên liệu tốt hơn." Bạn sẽ hỏi lại điều gì?
:::

::: exercise exr:tab-three-students {level=2 kind=data}
Ba học sinh tính nhiệt của $\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(g)}$. Các bạn có hai bảng. Bảng 1 tính từ các đơn chất, Bảng 2 tính từ các nguyên tử tự do.

| kJ/mol | $\ce{CH4}$ | $\ce{O2}$ | $\ce{CO2}$ | $\ce{H2O(g)}$ |
| --- | --- | --- | --- | --- |
| Bảng 1 | −74,81 | 0 | −393,51 | −241,83 |
| Bảng 2 | −1663,48 | −498,36 | −1608,55 | −927,00 |

Anh dùng Bảng 1 và được −802,4. Bình dùng Bảng 2 và được −802,4. Chi để thất lạc một trang, nên lấy methane từ Bảng 1 và phần còn lại từ Bảng 2. Chi được bao nhiêu? Con số ấy âm, đúng như phải thế với một ngọn lửa. Không có hai bạn kia, làm sao Chi nhận ra chỗ sai?
:::

::: exercise exr:tab-jump {level=2 kind=computation}
*Hai con đường.* Nhiệt của $\ce{H2(g) + 1/2 O2(g) -> H2O(g)}$ ở 373 K là bao nhiêu?

1. Đi cả quãng với hơi nước, từ −241,83 ở 298 K, dùng các nhiệt dung của @exr:tab-water-500.
2. Đi với nước lỏng từ −285,83 ở 298 K, lấy 75,3 J/(mol K) cho chất lỏng, lên đến 373 K. Rồi cộng nhiệt hoá hơi, 40,65 kJ/mol.
3. Hai kết quả lệch nhau 0,2 kJ/mol. Kết quả thứ nhất dựa vào giả thiết nào về hơi nước mà kết quả thứ hai không cần?
:::

## Cho một buổi tối dài

::: exercise exr:tab-hydrogen-flame {level=3 kind=computation}
Ngọn lửa hydrogen trong không khí nóng đến đâu, nếu không có gì vỡ? Với mỗi mol hydrogen, lấy 1,88 mol nitrogen. Lượng nhiệt mà một mol nhận vào kể từ 25 °C, tính bằng kJ/mol, là [@janaf1998]:

| Nhiệt độ | $\ce{H2O(g)}$ | $\ce{N2}$ |
| --- | --- | --- |
| 2000 K | 72,79 | 56,14 |
| 2500 K | 99,11 | 74,30 |
| 3000 K | 126,55 | 92,72 |

Hãy so giá trị của bạn với 2520 K và 2379 K trong bài báo đứng sau @fig:tab-three-temps. Mỗi mol hydrogen cho ít nhiệt hơn hẳn methane. Vậy vì sao ngọn lửa của nó vẫn nóng hơn?
:::

::: exercise exr:tab-forgotten-wire {level=3 kind=data}
Ở lần đốt trong @lab:tab-dickinson, dây mồi và nitric acid cho 10,8 trong 9313,6 calo. Giả sử có người quên chúng. Nhiệt của một mol benzoic acid sai bao nhiêu? Còn $\Delta_\mathrm{f}H^\circ$ thì sai bao nhiêu, tính bằng kJ/mol và bằng phần trăm? Hãy nói trong một câu vì sao phần trăm ở số thứ hai lớn hơn nhiều như thế.
:::

::: exercise exr:tab-how-exact {level=3 kind=estimation}
Bạn muốn biết $\Delta_\mathrm{f}H^\circ$ của ammonia đến 0,35 kJ/mol bằng cách đốt nó. Độ tăng trong nhiệt lượng kế của bạn là 3 K. Nếu mọi thứ khác đều hoàn hảo, bạn phải biết độ tăng chính xác đến đâu? Dickinson đọc được 0,0001 K. Vậy cái khó có nằm ở nhiệt kế không? Hãy nêu hai cái khó khác.
:::

::: exercise exr:tab-newton {level=3 kind=derivation}
Quy tắc cho $t_\mathrm{m}$ từ đâu ra? Hãy lấy định luật làm nguội của Newton: nhiệt rò vào với tốc độ làm nhiệt kế chạy $k(T^* - T)$. Ở đây $k$ và $T^*$ là hằng số, còn $T$ là nhiệt độ của nước. Đường thứ nhất kết thúc ở $t_1$ và $T_1$, đường cuối bắt đầu ở $t_2$ và $T_2$.

1. Viết toàn bộ sự thay đổi do rò nhiệt giữa $t_1$ và $t_2$ thành một tích phân.
2. Hai đường thẳng cho $r_1(t_\mathrm{m} - t_1) + r_2(t_2 - t_\mathrm{m})$, với các độ dốc $r_1 = k(T^* - T_1)$ và $r_2 = k(T^* - T_2)$. Chứng tỏ rằng biểu thức này bằng tích phân của bạn nếu hai mảng xám trong @fig:tab-room bằng nhau.
3. Một sợi đốt cho nhiệt đều nhau ở mỗi giây. $t_\mathrm{m}$ ở đâu?
4. Sau khi đốt một mẫu, nhiệt độ tăng theo $T = T_1 + \Delta T\,(1 - \mathrm{e}^{-at})$. Chứng tỏ rằng $t_\mathrm{m}$ là lúc đã đi được 63 phần trăm độ tăng.
:::
