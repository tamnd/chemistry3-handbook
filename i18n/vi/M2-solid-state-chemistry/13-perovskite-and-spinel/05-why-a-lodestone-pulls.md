---
title: Vì sao đá nam châm hút
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/05-why-a-lodestone-pulls.md
source_hash: bb54e7c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Có những cục quặng sắt đen nhấc được đinh mà trước đó không cần chạm vào nam châm nào. Người ta gọi chúng là đá nam châm, và những chiếc la bàn đầu tiên được làm từ chúng [@wikipedialodestone2026]. Quặng này là magnetite, $\ce{Fe3O4}$, một spinel đảo. Hơn hai nghìn năm sau những ghi chép đầu tiên, vẫn còn một câu hỏi bỏ ngỏ. Vì sao nó hút *yếu hơn* mức mà số sắt của nó cho phép?

## Đếm các electron độc thân {#sec:pvk-count-spins}

Một công thức có ba ion sắt. Hai ion là Fe³⁺, mỗi ion có năm electron độc thân, một ion là Fe²⁺ có bốn (@def:spn-high-low). Mỗi electron độc thân là một nam châm nhỏ có moment bằng một magneton Bohr, $\mu_\mathrm{B} = \qty{9.274e-24}{A.m^2}$.

Nếu tất cả chỉ về cùng một phía, một công thức sẽ có $5+5+4 = 14$ magneton. Lực hút đo được của một mẩu lớn chỉ ứng với khoảng 4. Mười magneton biến đâu mất!

Chúng có thể đi đâu? Chúng có thể chỉ về mọi hướng, một cách ngẫu nhiên. Nhưng khi đó sẽ chẳng còn lại gì, hoặc gần như chẳng còn gì. Con số 4 quá gọn để là ngẫu nhiên.

Hãy nhìn lại các chỗ. Trong magnetite, 8 chỗ nhỏ và 16 chỗ lớn của ô mạng được lấp, và các chỗ nhỏ chỉ chứa Fe³⁺. Bây giờ hãy đặt ra một giả thiết: *mọi moment ở các chỗ nhỏ chỉ về một phía, và mọi moment ở các chỗ lớn chỉ về phía ngược lại* (@fig:pvk-arrows-of-magnetite).

::: figure fig:pvk-arrows-of-magnetite {fig=m2-13-arrows-of-magnetite width=1}
Các moment của một đơn vị công thức magnetite. Hai Fe³⁺ ngồi ở hai loại chỗ khác nhau, và moment của chúng triệt tiêu nhau. Phần còn lại là moment của Fe²⁺.
:::

::: example ex:pvk-moment (Moment của magnetite)
*Câu hỏi.* Giả thiết ấy cho moment bao nhiêu, với một công thức, với một mét khối và với một kilôgam?

*Với một công thức.* Ở các chỗ lớn $5+4 = 9$, ở chỗ nhỏ 5. Vậy $9-5 = 4$ magneton.

*Với một mét khối.* Ô mạng có 8 đơn vị công thức và cạnh 839,58 pm [@cod9000926]:
$$ M = \frac{8\cdot4\cdot\qty{9.274e-24}{A.m^2}}{(\qty{8.3958e-10}{m})^3} = \qty{5.0e5}{A/m} . $$

*Với một kilôgam.* Chia cho khối lượng riêng, 5197 kg/m³: 96,5 A m²/kg.

*So sánh.* Một bài báo về magnetite cho 92 A m²/kg với một mẩu lớn [@kerroum2020]. Đó là 3,8 magneton cho một công thức. Chúng ta tính ra 4 từ một hình vẽ các mũi tên.

*Kết quả nói gì.* Hai Fe³⁺ không góp gì cho nam châm. Tất cả phần còn lại đến từ Fe²⁺, một ion sắt trong ba.
:::

Nếu đã đọc Tập I2, bạn có thể thắc mắc về con số 4. Ở đó, một phức chất có bốn electron độc thân có 4,9 magneton (@law:spn-spin-only). Cả hai đều đúng. 4,9 là độ dài của một moment xoay tự do. 4 là phần của nó dọc theo hướng chung, và trong một nam châm chỉ phần này được tính (@sec:spn-not-like-a-nail).

## Một nam châm có hai phe {#sec:pvk-two-sides}

Louis Néel giải thích điều này năm 1948, và ông đặt tên cho nó [@wikipediaferrimagnetism2026].

::: definition def:pvk-ferrimagnet (Chất feri từ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chất rắn có **tính feri từ** nếu các moment của nó chia thành hai nhóm chỉ ngược chiều nhau và không mạnh bằng nhau. Phần chênh lệch là cái ta thấy từ bên ngoài.
:::

Hãy so bốn loại trong @fig:pvk-magnets-of-four-kinds. Trong một mẩu sắt, mọi moment chỉ về cùng một phía. Trong manganese oxide (mangan oxit), $\ce{MnO}$, hai nhóm bằng nhau triệt tiêu nhau ở nhiệt độ thấp, và không chiếc đinh nào được nhấc lên, dù mỗi ion là một nam châm mạnh. Magnetite đứng giữa hai loại ấy. Và trên một nhiệt độ nào đó, không loại nào còn trật tự gì nữa.

::: figure fig:pvk-magnets-of-four-kinds {fig=m2-13-magnets-of-four-kinds width=1}
Bốn hàng moment và tên của chúng. Chỉ hàng thứ nhất và hàng thứ ba hút được chiếc đinh.
:::

Vì sao hai nhóm quay ngược chiều nhau? Hai ion sắt trong một oxide không chạm nhau. Ở giữa chúng có một ion oxide, và các electron của nó mang lời nhắn đi. Hãy lấy một cặp electron trong một orbital p của oxygen. Nếu sắt ở bên trái lấy một phần nhỏ của electron có spin lên, thì electron có spin xuống còn lại cho sắt ở bên phải. Điều này hiệu quả nhất khi chỗ nối thẳng, vì khi đó cả hai cùng với tới một orbital p.

Trong magnetite, chỗ nối từ một chỗ nhỏ qua oxygen đến một chỗ lớn có góc 124°, còn chỗ nối giữa hai chỗ lớn có góc 92°, gần với góc vuông. Vậy lời nhắn thứ nhất mạnh hơn. Mỗi chỗ lớn có các chỗ nhỏ làm hàng xóm và quay ngược chiều với chúng. Điều mà các chỗ lớn nói với nhau thì yếu hơn, và không được tính đến. Bạn đã tính những góc như thế trong @sec:pvk-measured. Ở đây, một góc quyết định cả một nam châm.

## Nhiệt, miền và tia sét {#sec:pvk-heat-regions}

::: figure fig:pvk-cold-against-hot {fig=m2-13-cold-against-hot width=1}
Hình phác độ từ hoá của một chất feri từ theo nhiệt độ. Hai nhóm cùng mất dần trật tự, và ở nhiệt độ Curie phần chênh lệch bằng 0.
:::

Nhiệt làm rung lắc các moment. Ở nhiệt độ Curie, trật tự không còn, và tinh thể thôi hút. Với magnetite, đó là 858 K, hay 585 °C [@wikipediacurietemperature2026]. Bạn đã biết một kết thúc như thế: barium titanate mất điện áp ở 120 °C (@sec:pvk-four-forms). Hai câu chuyện có cùng một dáng.

| Spinel | Các ion | Nhiệt độ Curie, K [@wikipediacurietemperature2026] |
| ----------- | ---------------- | -----: |
| $\ce{Fe3O4}$ | Fe²⁺, Fe³⁺ | 858 |
| $\ce{NiFe2O4}$ | Ni²⁺, Fe³⁺ | 858 |
| $\ce{CuFe2O4}$ | Cu²⁺, Fe³⁺ | 728 |
| $\ce{MgFe2O4}$ | Mg²⁺, Fe³⁺ | 713 |
| $\ce{MnFe2O4}$ | Mn²⁺, Fe³⁺ | 573 |

Vậy vì sao không phải cục magnetite nào cũng nhấc được đinh? Một tinh thể chia thành nhiều miền, và ở mỗi miền các moment chỉ về một hướng khác. Từ bên ngoài, chúng triệt tiêu nhau. Một từ trường mạnh làm những miền có hướng thuận lớn lên. Trong magnetite, thay đổi ấy có thể còn lại khi từ trường đã hết. Cái gì đã cho đá nam châm từ trường của nó? Có lẽ là tia sét đánh xuống đất ngay bên cạnh [@wikipedialodestone2026].

Và thế là một trong những câu hỏi lâu đời nhất có một câu trả lời có chứa một chỗ ngồi. Đá nam châm hút được là nhờ điều này: spinel có *hai loại* hốc. Nếu mọi ion sắt ngồi ở một loại, hai nhóm có thể mạnh bằng nhau, và chẳng ai làm được la bàn từ nó.

::: check chk:why-a-lodestone-pulls
1. Kẽm không có electron độc thân. Trong $\ce{ZnFe2O4}$, kẽm ngồi ở các chỗ nhỏ. Những chỗ nào có moment, và vì sao tinh thể này không thể là một chất feri từ như magnetite?
2. Nickel ferrite là spinel đảo, và Ni²⁺ có hai electron độc thân. Một công thức còn lại bao nhiêu magneton?
3. Có người vẽ cả ba mũi tên của magnetite về cùng một phía. Người ấy được con số nào, và phép đo nào nói là không phải?
:::
