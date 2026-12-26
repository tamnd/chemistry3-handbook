---
title: G dọc con đường
source: content/P3-chemical-thermodynamics/12-the-balance-point/01-g-along-the-road.md
source_hash: a474b5f1
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta cần một phản ứng để suy nghĩ cùng. Hãy lấy carbon monoxide và hơi nước:
$$ \ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}. $$ {#eq:ext-shift}
Tập P2 đã gặp nó trong một nhà máy làm ra hydrogen (@ex:far-shift). Nó hợp với ta vì cả bốn chất đều là chất khí, mỗi chất góp một phân tử, và các bảng biết rõ cả bốn. Trong nghề, tên của nó là phản ứng khí than ướt, theo tên thứ khí mà hơi nước sinh ra trên than nóng đỏ.

Carbon monoxide không có mùi, và nó làm chết người [@epaco2026]. Vì vậy, không bao giờ đốt than trong nhà, trong ga ra hay trong lều, còn ở đây thì chất khí này chỉ có trên giấy.

Một mol carbon monoxide và một mol hơi nước ở trong một xi lanh dưới một pit-tông. Nhiệt độ được giữ ở 1000 K và áp suất ở 1 bar, nên nhiệt và công thể tích được đi qua ranh giới, còn vật chất thì không. Một chất xúc tác ở bên trong để cho phản ứng chạy theo cả hai chiều. Trạng thái của chính nó không thay đổi, nên nó không góp gì vào cuốn sổ. Ta coi các khí là lí tưởng.

## Một con số cho cả hỗn hợp {#sec:ext-road}

Cần bao nhiêu con số để mô tả hỗn hợp này? Có bốn lượng chất. Nhưng khi một mol $\ce{CO}$ mất đi thì một mol hơi nước cũng mất theo, và có thêm một mol $\ce{CO2}$ cùng một mol $\ce{H2}$. Vậy một con số là đủ. Đó là độ tiến triển của phản ứng $\xi$, mà Tập P2 đã định nghĩa bằng các số tỉ lượng (@def:eqp-extent):
$$ n_\mathrm{B} = n_{\mathrm{B},0} + \nu_\mathrm{B}\,\xi. $$ {#eq:ext-amounts}
Ở đây $n_{\mathrm{B},0}$ là lượng của chất B lúc đầu. $\nu_\mathrm{B}$ bằng −1 với $\ce{CO}$ và $\ce{H2O}$, và +1 với $\ce{CO2}$ và $\ce{H2}$.

Hãy nghĩ $\xi$ là một chỗ trên con đường. Ở đầu bên trái, $\xi = 0$, chỉ có $\ce{CO}$ và hơi nước. Ở đầu bên phải, tại 1 mol, chỉ có $\ce{CO2}$ và hydrogen. Mọi hỗn hợp mà xi lanh có thể chứa đều là một điểm ở giữa hai đầu ấy, và không có hỗn hợp nào khác. @fig:ext-road-of-extent cho thấy năm điểm như thế.

::: figure fig:ext-road-of-extent {fig=p3-12-road-of-extent width=1}
Năm điểm trên con đường từ một mol $\ce{CO}$ cùng một mol hơi nước đến một mol $\ce{CO2}$ cùng một mol hydrogen. Tổng luôn là 2 mol.
:::

Câu hỏi "phản ứng đi theo chiều nào?" bây giờ là một câu hỏi về con đường. Từ chỗ này, mặt đất thấp hơn ở bên trái hay ở bên phải?

## Độ dốc {#sec:ext-slope}

Mặt đất là năng lượng Gibbs của tất cả những gì ở trong xi lanh. Ta viết nó là $G_\mathrm{sys}$, tính bằng kilôjun, để không ai tưởng đó là giá trị cho mỗi mol. Chương 7 có phương trình cho độ biến thiên của nó khi các lượng chất thay đổi.

::: derivation der:ext-slope (Độ dốc của năng lượng Gibbs dọc một phản ứng)
Hệ kín, nhiệt độ và áp suất của nó không đổi. Trong hệ chỉ có thể xảy ra một phản ứng. Công duy nhất là công của áp suất.

*Bước 1.* Bắt đầu từ @eq:pot-dg. Vì $\mathrm{d}T = 0$ và $\mathrm{d}p = 0$, chỉ còn các số hạng có lượng chất:
$$ \mathrm{d}G_\mathrm{sys} = \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$

*Bước 2.* Không có vật chất nào đi qua ranh giới, nên các lượng chất chỉ thay đổi do phản ứng. Trong @eq:ext-amounts, các $n_{\mathrm{B},0}$ là những số cố định. Vậy một bước nhỏ trên con đường cho
$$ \mathrm{d}n_\mathrm{B} = \nu_\mathrm{B}\,\mathrm{d}\xi. $$

*Bước 3.* Đưa bước 2 vào bước 1. Số hạng nào cũng có cùng một $\mathrm{d}\xi$, nên ta đưa nó ra ngoài:
$$ \mathrm{d}G_\mathrm{sys} = \Bigl(\sum_\mathrm{B}\nu_\mathrm{B}\,\mu_\mathrm{B}\Bigr)\,\mathrm{d}\xi. $$

*Bước 4.* Chia cho $\mathrm{d}\xi$. Khi đó vế trái là độ dốc của $G_\mathrm{sys}$ dọc con đường, và ta gọi nó là $\Delta G$:
$$ \Delta G = \left(\frac{\partial G_\mathrm{sys}}{\partial \xi}\right)_{T,p} = \sum_\mathrm{B}\nu_\mathrm{B}\,\mu_\mathrm{B}. $$ {#eq:ext-slope}

*Bước 5.* Một hệ kín ở nhiệt độ và áp suất không đổi chỉ có thể tự làm $G$ của nó giảm (Chương 6). Vậy $\Delta G\,\mathrm{d}\xi < 0$ với mọi bước xảy ra. Ở chỗ $\Delta G$ âm, $\mathrm{d}\xi$ dương và phản ứng đi sang phải. Ở chỗ $\Delta G$ dương, nó đi sang trái. Ở chỗ $\Delta G$ bằng không, không có bước nhỏ nào theo chiều nào làm $G_\mathrm{sys}$ giảm.
:::

::: lean der:ext-slope
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:ext-slope cho một hỗn hợp khí lí tưởng, với số chất bất kì, khi chưa khí nào hết. Các cái giá trong hỗn hợp thay đổi dọc con đường, và Lean thấy rằng tất cả những thay đổi ấy cộng lại không thêm gì. Với các hỗn hợp khác, nó không kiểm tra gì. Ở đó, độ dốc dựa vào @eq:pot-dg, như ở bước 1.
:::

Với phản ứng của chúng ta, tổng này có bốn số hạng:
$$ \Delta G = \mu(\ce{CO2}) + \mu(\ce{H2}) - \mu(\ce{CO}) - \mu(\ce{H2O}). $$
Nói bằng lời, $\Delta G$ là giá của các sản phẩm trừ đi giá của các chất phản ứng, tất cả tính theo giá trong *hỗn hợp này*.

Dấu $\Delta$ cần một lời cảnh báo. Nó trông như hiệu giữa cuối và đầu con đường, nhưng không phải thế. Nó là độ dốc tại một điểm. Bạn cũng có thể đọc nó như một độ biến thiên thật, nếu xi lanh lớn đến mức một mol phản ứng không làm hỗn hợp thay đổi. P2 đã nghĩ về nó theo cách ấy. Đơn vị hợp với cả hai cách: $G_\mathrm{sys}$ tính bằng kJ, $\xi$ tính bằng mol, nên $\Delta G$ tính bằng kJ/mol. Mol ở đây là một mol của phản ứng như ta đã viết. @fig:ext-slope-along-the-road đặt con đường và độ dốc của nó cái trên cái dưới.

::: figure fig:ext-slope-along-the-road {fig=p3-12-slope-along-the-road width=1}
Ở trên, năng lượng Gibbs của xi lanh ở 1000 K và 1 bar dọc con đường, đếm từ bốn khí chưa trộn. Ở dưới, độ dốc của nó. Độ dốc bằng không ở chỗ đường cong thấp nhất. Tính từ các bảng JANAF [@janaf1998].
:::

Ở bên trái, độ dốc âm và mặt đất thấp dần sang phải. Rồi độ dốc tăng lên, đi qua số không, và sau điểm ấy mặt đất cao dần. Trong hình dưới không có gì mới. Nó chứa cùng những sự thật như hình trên, kể lại dưới dạng độ dốc.

## Hai giá gặp nhau {#sec:ext-two-prices}

Chương 7 có hai căn phòng và một chất. Vật chất đi sang phòng có giá thấp hơn, giá của nó ở đó tăng lên, và cuối cùng hai giá bằng nhau. Một phản ứng cũng là câu chuyện ấy, với hai nhóm chất thay cho hai căn phòng. Ở đây, một mol $\ce{CO}$ cùng một mol $\ce{H2O}$ có thể trở thành một mol $\ce{CO2}$ cùng một mol $\ce{H2}$.

Các giá là bao nhiêu? Với mỗi khí, ta có $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln(p_\mathrm{B}/p^\circ)$. Các giá khởi đầu $\mu^\circ_\mathrm{B}$ cần một số không chung. Các bảng đặt số không ở các nguyên tố: carbon dưới dạng than chì, $\ce{H2}$ và $\ce{O2}$ ở 1 bar, tất cả ở nhiệt độ đang xét. Chọn như vậy thì $\mu^\circ_\mathrm{B}$ là năng lượng Gibbs tạo thành. Ở 1000 K, các bảng JANAF có −200,275 kJ/mol cho $\ce{CO}$, −192,590 cho hơi nước và −395,886 cho $\ce{CO2}$. Hydrogen là một nguyên tố và có số không [@janaf1998].

Tại điểm $\xi = \qty{0.1}{mol}$, xi lanh chứa 0,9 mol mỗi chất phản ứng và 0,1 mol mỗi sản phẩm, tổng cộng 2 mol. Vậy các áp suất riêng phần là 0,45 và 0,05 bar. Với $RT = \qty{8.314}{kJ/mol}$ ở 1000 K,
$$ \mu(\ce{CO}) + \mu(\ce{H2O}) = -\qty{200.275}{} - \qty{192.590}{} + 2 \times \qty{8.314}{} \times \ln \qty{0.45}{} = \qty{-406.1}{kJ/mol}, $$
$$ \mu(\ce{CO2}) + \mu(\ce{H2}) = -\qty{395.886}{} + 0 + 2 \times \qty{8.314}{} \times \ln \qty{0.05}{} = \qty{-445.7}{kJ/mol}. $$
Các sản phẩm rẻ hơn 39,6 kJ/mol. Vậy ở đây $\Delta G = \qty{-39.6}{kJ/mol}$, và phản ứng đi sang phải.

Đi tiếp trên con đường thì hai giá ấy ra sao? @fig:ext-two-potentials-meet theo chúng đến đầu bên kia.

::: figure fig:ext-two-potentials-meet {fig=p3-12-two-potentials-meet width=1}
Tổng thế hoá học ở mỗi bên của phản ứng, dọc con đường ở 1000 K và 1 bar. Các chất phản ứng rẻ đi khi chúng hiếm dần, còn các sản phẩm đắt lên. Khoảng chênh giữa hai đường là $\Delta G$. Hai đường gặp nhau ở 0,545 mol.
:::

Phản ứng càng đi tiếp thì $\ce{CO}$ và hơi nước càng hiếm, và giá của chúng giảm. $\ce{CO2}$ và hydrogen tích lại, và giá của chúng tăng. Ở 0,545 mol, cả hai bên cùng có giá −417,5 kJ/mol. Không còn lợi gì nữa, đi theo chiều nào cũng vậy. Đó là cân bằng.

Hãy đến từ đầu bên kia, với $\ce{CO2}$ và $\ce{H2}$ tinh khiết: bạn đi trên cùng con đường ấy từ bên phải. Bạn đến cùng một điểm. Vậy cân bằng không nhớ nó đã đến từ đâu.

::: example ex:ext-which-way (Hỗn hợp này đi theo chiều nào?)
Một chất khí ở 1000 K có $\ce{CO}$ và hơi nước, mỗi khí 0,1 bar, cùng $\ce{CO2}$ và hydrogen, mỗi khí 0,4 bar. Hệ là chất khí này trong một xi lanh kín có chất xúc tác, và @eq:ext-shift có thể chạy trong đó. Nó đi theo chiều nào?

Giá của hai bên là
$$ \mu(\ce{CO}) + \mu(\ce{H2O}) = -\qty{392.865}{} + 2 \times \qty{8.314}{} \times \ln \qty{0.1}{} = \qty{-431.2}{kJ/mol}, $$
$$ \mu(\ce{CO2}) + \mu(\ce{H2}) = -\qty{395.886}{} + 2 \times \qty{8.314}{} \times \ln \qty{0.4}{} = \qty{-411.1}{kJ/mol}. $$
Vậy $\Delta G = -411{,}1 - (-431{,}2) = \qty{+20.0}{kJ/mol}$. Số này dương, và phản ứng như đã viết đi sang trái: $\ce{CO2}$ và hydrogen biến trở lại thành $\ce{CO}$ và hơi nước.

*Cách thứ hai.* Hãy viết ngược phương trình rồi hỏi lại. Với $\ce{CO2 + H2 <=> CO + H2O}$, mọi số tỉ lượng đều đổi dấu, nên $\Delta G = \qty{-20.0}{kJ/mol}$, và phản ứng này đi sang phải. Đó vẫn là một sự việc dưới một cái tên khác. $\Delta G$ thuộc về một phương trình, và bạn phải nói đó là phương trình nào.
:::

## Đất bằng và chiếc xe mắc kẹt {#sec:ext-stuck}

Độ dốc cho biết một hỗn hợp đi về đâu *nếu nó đi được*. Hãy lấy chất xúc tác ra khỏi xi lanh và làm lạnh các khí xuống 25 °C. Độ dốc ở đầu con đường còn lớn hơn trước, thế mà vẫn không có gì xảy ra. $\ce{CO}$ và hơi nước đứng cạnh nhau hàng năm trời. Chiếc xe đang ở trên dốc, nhưng bánh xe bị khoá.

Vậy một hỗn hợp không thay đổi có thể ở một trong hai trạng thái. Nó có thể ở điểm thấp nhất, nơi độ dốc bằng không. Hoặc nó có thể mắc kẹt ở đâu đó trên dốc. Nhìn từ ngoài, hai trạng thái giống nhau. Làm sao phân biệt được? Hãy cho nó một chất xúc tác, hoặc bắt đầu từ đầu bên kia của con đường. Một hỗn hợp cân bằng thì ở yên, và ta đến được nó từ cả hai phía. Một hỗn hợp mắc kẹt thì dời đi, hoặc mỗi phía dừng lại ở một chỗ riêng.

Tập P4 bàn về những bánh xe bị khoá. Trong chương này, ta chỉ hỏi điểm thấp nhất ở đâu.

::: check chk:g-along-the-road
1. @fig:ext-check-which-way cho thấy $G_\mathrm{sys}$ dọc một phản ứng nào đó, với ba dấu. Tại mỗi dấu, phản ứng đi theo chiều nào, và ở dấu nào thì $|\Delta G|$ lớn nhất?
2. Trong xi lanh của mục này, $\xi$ là 0,9 mol. Các sản phẩm có giá −409,2 kJ/mol và các chất phản ứng −442,7 kJ/mol. $\Delta G$ bằng bao nhiêu, và điều gì xảy ra?
3. Có người viết "$\Delta G$ bằng không khi cân bằng, vậy các sản phẩm và các chất phản ứng có cùng năng lượng Gibbs tạo thành". Sai ở đâu?
4. Một cuốn sách đã đứng trên giá một trăm năm, và giấy của nó vẫn là giấy. Cuốn sách có cân bằng với oxygen trong không khí không? Sự việc thường gặp nào cho bạn câu trả lời?
:::

::: figure fig:ext-check-which-way {fig=p3-12-check-which-way width=0.85}
Dùng cho câu 1. Năng lượng Gibbs dọc một phản ứng, với ba điểm.
:::
