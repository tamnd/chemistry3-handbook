---
title: Một con số cho hai cuốn sổ
source: content/P2-general-chemistry-reactions-and-energy/04-why-does-anything-happen/05-gibbs.md
source_hash: 1cc5523a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cầm một túi lạnh trong tay. Muốn biết muối trong túi có tan được không, bạn cần hai entropy. Entropy thứ nhất là của muối và nước, và bảng của @sec:why-standard-entropies có nó. Entropy thứ hai là của mọi thứ quanh cái túi: bàn tay bạn, không khí, mặt bàn ở dưới. Không bảng nào có entropy của bàn tay bạn. Trong mục này bạn sẽ thấy rằng bạn không cần đến nó.

## Môi trường nhận ra điều gì {#sec:why-gibbs-energy}

Môi trường không biết trong túi có chuyện gì. Nó chỉ nhận ra một điều, là nhiệt mà nó mất hay được. Theo @eq:why-surroundings nhiệt này là $-\Delta H$, mà $\Delta H$ là đại lượng của cái túi. Vậy cả hai phần của tổng đều viết được bằng các đại lượng của hệ.

::: derivation der:why-gibbs (Entropy tổng cộng, nhìn từ phía hệ) {lean="none: phép biến đổi đại số trên một dòng"}
Trước và sau biến đổi, hệ có cùng nhiệt độ $T$ và cùng áp suất, và môi trường của nó cũng vậy. Hệ trao đổi nhiệt với môi trường và đẩy không khí ra, và nó không kéo động cơ nào. Thay @eq:why-surroundings vào @eq:why-total:
$$ \Delta S_\mathrm{total} = \Delta S - \frac{\Delta H}{T}. $$
Từ đây trở đi, $\Delta S$ không có chỉ số là độ biến thiên entropy của hệ. Nhân với $-T$:
$$ -T\,\Delta S_\mathrm{total} = \Delta H - T\,\Delta S. $$
Vế phải là độ biến thiên của một đại lượng duy nhất của hệ, $G = H - TS$, ở nhiệt độ không đổi:
$$ \Delta G = \Delta H - T\,\Delta S. $$ {#eq:why-gibbs}
Nhiệt độ tính theo kelvin là một số dương. Vậy entropy tổng cộng tăng khi $\Delta G$ nhỏ hơn không.
:::

Đại lượng $G$ là **năng lượng Gibbs**. Sách giáo khoa gọi nó là năng lượng tự do Gibbs. Việc nhân với $-T$ không thay đổi gì về vật lí. Nó cho $\Delta G$ đơn vị của năng lượng, để bạn đặt được nó bên cạnh $\Delta H$, và nó đổi chiều: entropy tổng cộng đi lên thì $G$ đi xuống. Ở nhiệt độ và áp suất không đổi, có ba trường hợp.

- $\Delta G < 0$: biến đổi có thể tự xảy ra.
- $\Delta G = 0$: hai chiều cân bằng nhau, như nước đá và nước ở 0 °C.
- $\Delta G > 0$: biến đổi không tự xảy ra. Biến đổi ngược lại thì có thể.

Hãy thử với nước đá. Nó nhận vào \qty{6007}{J/mol} và được thêm \qty{21.99}{J/(mol K)}. Ở 25 °C, tích $T\,\Delta S$ là 6556 J/mol. Con số này lớn hơn 6007, và $\Delta G$ bằng −550 J/mol. Ở −10 °C nó là 5787 J/mol, nhỏ hơn 6007, và $\Delta G$ bằng +220 J/mol. Trong @fig:why-gibbs-lines, bạn thấy cả hai trường hợp là khoảng cách giữa hai đường.

::: figure fig:why-gibbs-lines {fig=p2-04-gibbs-lines width=1 interactive=gibbs-lines}
Một mol nước đá tan. Độ biến thiên enthalpy là một đường nằm ngang, còn $T\,\Delta S$ tăng theo nhiệt độ. Khoảng cách giữa hai đường là $\Delta G$. Ở bên trái chỗ cắt nhau tại 0 °C nó dương, ở bên phải nó âm. Cả $\Delta H$ và $\Delta S$ đều được coi là không đổi.
:::

Đây là kết quả của @sec:why-surroundings viết bằng một đơn vị khác. Ở đó, tổng tại 25 °C là +1,84 J/(mol K). Nhân nó với $-T$, bạn lại có −550 J/mol. Nếu có lúc nào bạn ngờ một dấu của $\Delta G$, hãy quay về với hai entropy.

Cái tên này có thể dẫn bạn đến một hình dung sai. $\Delta G$ không phải là một thứ nhiệt thứ hai mà bạn đo được bằng một nhiệt kế trong túi. Nhiệt ấy là $\Delta H$. Năng lượng Gibbs là entropy của tất cả mọi thứ, viết bằng jun và đổi dấu.

## Vì sao muối trong túi lạnh tự tan {#sec:why-cold-pack}

Vòng tròn nhỏ trên $\Delta G^\circ$ có nghĩa như trên $\Delta H^\circ$. Chất khí có áp suất 1 bar, chất lỏng và chất rắn thì tinh khiết, và hạt tan có 1 mol trong một lít.

::: example ex:why-cold-pack (Một thứ muối tan ra và làm lạnh)
Ammonium nitrate tan trong nước:
$$ \ce{NH4NO3(s) -> NH4+(aq) + NO3-(aq)}. $$
Các enthalpy tạo thành trong [@wagman1968] cho
$$ \Delta H^\circ = (\qty{-132.51}{} - \qty{207.36}{} + \qty{365.56}{})\ \unit{kJ/mol} = \qty{25.69}{kJ/mol}, $$
và các entropy cho
$$ \Delta S^\circ = (\qty{113.4}{} + \qty{146.4}{} - \qty{151.08}{})\ \unit{J/(mol K)} = \qty{108.7}{J/(mol K)}. $$
Hãy đổi jun sang kilôjun trước khi trừ. Ở 25 °C
$$ T\,\Delta S^\circ = \qty{298.15}{K} \times \qty{0.1087}{kJ/(mol K)} = \qty{32.41}{kJ/mol}, $$
$$ \Delta G^\circ = \qty{25.69}{kJ/mol} - \qty{32.41}{kJ/mol} = \qty{-6.72}{kJ/mol}. $$
Muối tự tan, và với mỗi mol nó lấy 25,69 kJ từ nước và từ bàn tay bạn.
:::

@fig:why-cold-pack-ledger cho thấy sổ thu chi. Các ion của tinh thể có chỗ cố định. Trong nước chúng đi khắp nơi, và có nhiều cách hơn hẳn để làm việc đó. Phần được thêm này bù cho phần entropy mà bàn tay bạn mất.

::: figure fig:why-cold-pack-ledger {fig=p2-04-cold-pack-ledger width=0.8}
Sổ thu chi của túi lạnh, tính bằng kJ/mol ở 25 °C. Cột thứ nhất đi lên một đoạn $\Delta H^\circ$. Cột thứ hai bắt đầu từ đó và đi xuống một đoạn $T\,\Delta S^\circ$. Nó dừng ở dưới số không, tại $\Delta G^\circ$.
:::

## Nước được tạo thành {#sec:why-water-forms}

Các bảng cũng cho $\Delta_\mathrm{f}G^\circ$, năng lượng Gibbs tạo thành từ các đơn chất. Bạn dùng nó như dùng $\Delta_\mathrm{f}H^\circ$ ở Chương 3, và nó bằng không với một đơn chất ở dạng thường gặp. Vậy có hai con đường đến $\Delta G^\circ$, và bạn có thể kiểm tra đường này bằng đường kia.

::: example ex:why-water-forms (Hai con đường đến một con số)
Hydrogen và oxygen tạo thành nước:
$$ \ce{H2(g) + 1/2 O2(g) -> H2O(l)}. $$
Con đường thứ nhất: $\Delta H^\circ = \qty{-285.83}{kJ/mol}$, và các entropy cho
$$ \Delta S^\circ = (\qty{69.91}{} - \qty{130.68}{} - \qty{102.57}{})\ \unit{J/(mol K)} = \qty{-163.34}{J/(mol K)}. $$
Chất khí biến mất, nên hệ mất entropy. Ở 25 °C
$$ T\,\Delta S^\circ = \qty{298.15}{K} \times \qty{-0.16334}{kJ/(mol K)} = \qty{-48.70}{kJ/mol}, $$
$$ \Delta G^\circ = \qty{-285.83}{kJ/mol} + \qty{48.70}{kJ/mol} = \qty{-237.13}{kJ/mol}. $$
Con đường thứ hai: bảng có $\Delta_\mathrm{f}G^\circ(\ce{H2O(l)}) = \qty{-237.13}{kJ/mol}$ [@wagman1968]. Hai đơn chất có giá trị không, nên đây chính là $\Delta G^\circ$ của phản ứng.
:::

Túi lạnh thu nhiệt còn ngọn lửa hydrogen toả nhiệt, vậy mà cả hai biến đổi đều tự xảy ra. $\Delta H$ của chúng trái dấu nhau, và $\Delta S$ cũng thế. Chỉ có $\Delta G$ là âm ở cả hai.

Bây giờ đến một câu hỏi mới. Phản ứng cho 285,83 kJ. Một động cơ có biến được toàn bộ thành công không? Nếu được thì không có nhiệt nào đến với môi trường, và môi trường không được thêm entropy. Nhưng mỗi mol nước mất 163,34 J/K, nên tổng sẽ đi xuống. Định luật thứ hai cấm điều đó. Vậy môi trường phải nhận ít nhất một lượng nhiệt $T \times \qty{163.34}{J/(mol K)}$, tức là 48,70 kJ/mol. Phần còn lại được tự do sinh công: 237,13 kJ/mol. Nói chung, công nhiều nhất mà một biến đổi có thể sinh ra ở nhiệt độ và áp suất không đổi, không kể việc đẩy không khí ra, là $-\Delta G$. @fig:why-water-ledger cho thấy hai phần ấy.

::: figure fig:why-water-ledger {fig=p2-04-water-ledger width=1}
Số phận của 285,83 kJ khi một mol nước được tạo thành ở 25 °C. Trong ngọn lửa, tất cả thành nhiệt. Trong chiếc máy tốt nhất có thể có, 237,13 kJ thành công, và 48,70 kJ vẫn đi sang môi trường dưới dạng nhiệt. Không máy nào lấy được nhiều hơn.
:::

Một ngọn lửa không sinh công chút nào. Một pin nhiên liệu cho chính phản ứng ấy diễn ra với một sợi dây dẫn ở giữa, và lấy được một phần của 237,13 kJ dưới dạng công điện. Chương 11 dựng một pin và đo $\Delta G$ bằng một vôn kế.

## Cơ thể giữ được hình hài nhờ đâu {#sec:why-living}

Một hạt giống thành cái cây, và một đứa trẻ lớn lên. Không khí, nước và thức ăn thành tế bào. Carbon trong gỗ của cái cây trước kia là carbon dioxide trong không khí. Bây giờ các nguyên tử của nó bị buộc vào những phân tử lớn nằm yên một chỗ, nên chúng có ít cách hơn ở thể khí rất nhiều. Vậy entropy của các nguyên tử ấy đã giảm. Có người nói rằng sự sống phá vỡ định luật thứ hai. Họ quên môi trường.

Hãy làm phép tính cho một ngày của chính bạn. Giả sử bạn ăn lượng thức ăn có 8400 kJ, khối lượng của bạn không đổi, và bạn ngồi trong một căn phòng ở 20 °C. Thế thì rốt cuộc 8400 kJ ấy rời bạn dưới dạng nhiệt, và căn phòng được thêm

$$ \Delta S_\mathrm{surr} = \frac{\qty{8.40e6}{J}}{\qty{293.15}{K}} = \qty{28.7}{kJ/K}. $$

Như thế có nhiều không? Hãy so nó với một biến đổi dữ dội. Một cơ thể có khoảng 40 kg nước, tức là 2220 mol. Nếu toàn bộ số nước ấy đông thành nước đá, nó sẽ mất $2220 \times \qty{21.99}{J/K} = \qty{48.8}{kJ/K}$. Cứ hai ngày, căn phòng của bạn được thêm nhiều hơn thế. @fig:why-living-balance có hai con số ấy.

Một sinh vật không phải là một chiếc hộp kín. Nó lấy thức ăn vào và toả nhiệt ra, và entropy tổng cộng lúc nào cũng tăng. Khi không còn thức ăn, biến đổi đi theo chiều kia: các phân tử lớn vỡ thành những phân tử nhỏ, vốn có nhiều cách hơn.

::: figure fig:why-living-balance {fig=p2-04-living-balance width=1}
Một người ăn 8400 kJ mỗi ngày và giữ nguyên khối lượng. Nhiệt đem lại cho căn phòng 28,7 kJ/K mỗi ngày. Thanh thứ hai là entropy mà 40 kg nước sẽ mất nếu nó đông lại, 48,8 kJ/K.
:::

## Dấu của ΔG không cho biết điều gì {#sec:why-gibbs-limits}

Hydrogen và oxygen có thể ở chung trong một bình của phòng thí nghiệm ở nhiệt độ phòng, và không ai thấy nước tạo thành. Vậy mà chỉ một tia lửa là hỗn hợp nổ, nên đây không phải là chiếc bình để trong nhà. Giá trị −237 kJ/mol không châm lửa cho các khí. $\Delta G$ so điểm cuối với điểm đầu, và nó không nói gì về con đường ở giữa, cũng không nói đi hết đường ấy mất bao lâu. Vì thế danh sách ở trên viết "có thể". Chương 6 nói về thời gian.

Giới hạn thứ hai là vòng tròn nhỏ. $\Delta G^\circ$ dành cho các chất tinh khiết, cho các khí ở 1 bar và cho 1 mol trong một lít. Nước trong túi lạnh của bạn lúc đầu không có ion nào, và hơi nước trong không khí có áp suất thấp hơn 1 bar rất nhiều. Khi đó $\Delta G$ khác với $\Delta G^\circ$, và ở gần số không thì ngay cả dấu cũng có thể đổi. Chương 5 có phần hiệu chỉnh.

::: check chk:gibbs
1. Một biến đổi có $\Delta H = \qty{10}{kJ/mol}$ và $\Delta S = \qty{50}{J/(mol K)}$. Ở 100 K nó có tự xảy ra không? Còn ở 300 K?
2. Nước bay hơi: $\Delta H^\circ = \qty{44.01}{kJ/mol}$ và $\Delta S^\circ = \qty{118.9}{J/(mol K)}$. Hãy tính $\Delta G^\circ$ ở 25 °C. Cái dấu dường như nói rằng khăn ướt không bao giờ khô. Sai ở đâu?
3. Một bạn nói: "Nước trong tủ đông mất entropy khi thành nước đá, nên $\Delta G$ của nó phải dương." Bạn ấy quên phần nào?
4. Một chiếc pin có $\Delta H = \qty{-180}{kJ/mol}$ và $\Delta G = \qty{-200}{kJ/mol}$. Làm sao nó sinh được nhiều công hơn năng lượng mà phản ứng cho ra?
:::
