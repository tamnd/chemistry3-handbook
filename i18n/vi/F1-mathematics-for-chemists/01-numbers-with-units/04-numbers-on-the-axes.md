---
title: Những con số trên trục
source: content/F1-mathematics-for-chemists/01-numbers-with-units/04-numbers-on-the-axes.md
source_hash: da762f32
translator: agent:vi-2026-12
reviewed_by: ""
---

Hình vẽ không chứa nổi một mét vuông trên giây. Mỗi chấm trên đồ thị nằm ở một chỗ trên giấy, và một chỗ trên giấy thì chỉ cách góc hình bao nhiêu xentimét đó. Vậy đồ thị cũng gặp cái khó của bảng số, và cũng thoát ra bằng cách của bảng số. Trục mang những con số thuần tuý, còn tên của trục cho biết đã lấy cái gì chia cho cái gì.

@fig:uni-axis-as-numbers vẽ hệ số khuếch tán của nước thành đồ thị. Hãy đọc điểm ở 40 °C. Nó nằm ở độ cao 3,24, và trục ghi $D/(10^{-9}\,\mathrm{m^2/s})$. Vậy $D/(10^{-9}\,\mathrm{m^2/s}) = 3{,}24$, và $D = 3{,}24 \times 10^{-9}$ m²/s. Trục là tiêu đề của một bảng, đặt bên cạnh hình vẽ.

::: figure fig:uni-axis-as-numbers {fig=f1-01-axis-as-numbers width=1}
Bảng ở @sec:read-the-head vẽ thành đồ thị. Muốn đọc một điểm, hãy viết "tên trục = con số" rồi tìm đại lượng.
:::

Nhiều đồ thị ghi "$D$ ($10^{-9}$ m²/s)" hoặc "$D$ tính bằng $10^{-9}$ m²/s". Viết như thế cũng rõ và không ai hiểu nhầm. Chỉ có "$D$ (×10⁻⁹)" lại là cái bẫy cũ: không có đơn vị, và một câu hỏi bỏ ngỏ.

## Độ dốc có đơn vị {#sec:uni-slope-unit}

Khi nước ấm lên, $D$ tăng nhanh đến mức nào? Hãy lấy hai điểm trên đồ thị, ở 20 °C và ở 40 °C. Độ dốc là đoạn đi lên chia cho đoạn đi ngang:
$$ \frac{\qty{3.240}{} - \qty{2.022}{}}{40 - 20} = \qty{0.0609}{}. $$

Con số này là gì? Đoạn đi lên được đọc trên trục có đơn vị $10^{-9}$ m²/s, đoạn đi ngang được đọc trên trục có đơn vị độ C. Mỗi bước một độ C cũng là một bước một kelvin. Vậy hãy trả lại cả hai đơn vị:
$$ \text{độ dốc} = \frac{\qty{1.218}{} \times 10^{-9}\,\mathrm{m^2/s}}{20\,\mathrm{K}} = \qty{6.09}{} \times 10^{-11}\,\frac{\mathrm{m^2}}{\mathrm{s\,K}}. $$

Cứ thêm một kelvin thì $D$ tăng khoảng $0{,}06 \times 10^{-9}$ m²/s. Đơn vị của độ dốc là *đơn vị của trục đứng chia cho đơn vị của trục ngang*. @fig:uni-slope-with-unit vẽ hai cạnh của tam giác, mỗi cạnh kèm đơn vị của nó.

::: figure fig:uni-slope-with-unit {fig=f1-01-slope-with-unit width=1}
Độ dốc giữa 20 và 40 °C. Đoạn đi lên có đơn vị, đoạn đi ngang cũng có, nên thương của chúng cũng có.
:::

Bạn đã quen với những độ dốc như thế. Độ dốc của đồ thị quãng đường theo thời gian tính bằng m/s, và đó là tốc độ. Khi vẽ độ hấp thụ của một phẩm màu theo nồng độ, độ dốc tính bằng L/mol, và nhờ @ex:uni-absorption bạn biết trong đó có gì: $\varepsilon$ nhân với quãng đường của ánh sáng. Nhiều khi đơn vị là gợi ý nhanh nhất về ý nghĩa của một độ dốc.

## Một trục chạy ngược {#sec:uni-inverse-axis}

Nhà hoá học hay vẽ đồ thị theo $1/T$. @sec:straight-lines-from-curves cho biết lí do: một định luật có $T$ nằm dưới gạch phân số sẽ trở thành đường thẳng. Nhưng ở 25 °C, $1/T = 1/(298{,}15\,\mathrm{K}) = 0{,}003354\,\mathrm{K^{-1}}$, và chẳng ai thích nhiều số 0 như thế bên cạnh một trục. Vì vậy người ta cho trục thêm thừa số một nghìn. Tên của nó là $10^3\,\mathrm{K}/T$.

Cái tên trông lạ, nhưng đúng quy tắc. Lấy đại lượng $1/T$, nhân với $10^3$ rồi chia cho đơn vị $\mathrm{K^{-1}}$ của nó. Chia cho $\mathrm{K^{-1}}$ cũng là nhân với K.

::: example ex:uni-axis (25 °C nằm ở đâu?)
*Trên trục* $10^3\,\mathrm{K}/T$ *có một điểm nằm ở 3,10. Đó là nhiệt độ nào? Và 25 °C nằm ở đâu?*

Viết tên trục bằng con số, rồi tìm $T$:
$$ \frac{10^3\,\mathrm{K}}{T} = \qty{3.10}{}, \qquad T = \frac{1000\,\mathrm{K}}{\qty{3.10}{}} = \qty{322.6}{}\,\mathrm{K}. $$
Đó là 49,4 °C. Với 25 °C, con số là $1000/298{,}15 = 3{,}354$.

*Thử lại:* Điểm 3,10 nằm bên trái điểm 3,354, và nó nóng hơn. Phải như vậy, vì $T$ lớn thì $1/T$ nhỏ.
:::

Trên trục này, nóng ở bên trái và lạnh ở bên phải. Các vạch cũng không cách đều nhau. Trong @fig:uni-inverse-temperature, bạn có thể dời một nhiệt độ dọc theo ba cây thước và nhìn xem cây thước thứ ba thay đổi ra sao.

::: figure fig:uni-inverse-temperature {fig=f1-01-inverse-temperature width=1 interactive=three-rulers}
Ba cây thước cho một nhiệt độ. Hai cây đầu chỉ lệch nhau một đoạn. Cây thứ ba chạy ngược, và các vạch 0, 20, 40 °C... của nó dày dần về phía nóng.
:::

## Một nghìn bị bỏ quên {#sec:uni-lost-thousand}

Bây giờ hãy tính độ dốc trên một trục như thế. Lấy logarit tự nhiên của $D$, tức là phím ln trên máy tính bỏ túi, hay nói cho đúng là logarit của con số $D/(10^{-9}\,\mathrm{m^2/s})$. Chương 2 sẽ nói logarit này là gì, và ở đó @sec:the-logarithm-of-a-quantity cho biết vì sao phải chia. Từ 20 đến 40 °C, nó đi từ 0,704 đến 1,176, còn số trên trục ngang đi từ 3,411 đến 3,193:
$$ \frac{\qty{1.1756}{} - \qty{0.7041}{}}{\qty{3.1934}{} - \qty{3.4112}{}} = -\qty{2.16}{}. $$

Trục đứng giờ không có đơn vị. Vậy $-2{,}16$ có đơn vị gì? Hãy nhìn tên của trục ngang. Đi một đơn vị trên trục ấy là $1/T$ thay đổi $10^{-3}\,\mathrm{K^{-1}}$. Vậy độ dốc theo $1/T$ là
$$ \frac{-\qty{2.16}{}}{10^{-3}\,\mathrm{K^{-1}}} = -\qty{2.16}{} \times 10^{3}\,\mathrm{K}. $$

Đó là một nhiệt độ. Nhân nó với hằng số khí tính bằng J/(mol K), kelvin sẽ bị giản ước:
$$ \qty{2.16}{} \times 10^{3}\,\mathrm{K} \times \qty{8.314}{}\,\frac{\mathrm{J}}{\mathrm{mol\,K}} = \qty{18.0}{}\,\frac{\mathrm{kJ}}{\mathrm{mol}}. $$
Năng lượng này cho biết phân tử đi lang thang nhanh thêm nhiều hay ít khi nhiệt độ tăng, trong khoảng từ 20 đến 40 °C. Ở Tập P2, cũng cách đọc này cho năng lượng hoạt hoá của một phản ứng (@sec:the-line-of-arrhenius).

Quên mất một nghìn, bạn được 18 J/mol. Đó là lỗi hay gặp, nhưng chuông báo kêu rất to. Ở 25 °C, năng lượng $RT$ của chuyển động hỗn loạn là 2479 J/mol. Một ngọn đồi 18 J/mol thì chẳng phải là đồi, và làm nóng nước sẽ hầu như không đổi được $D$. Thế mà bảng nói $D$ tăng thêm hơn một nửa từ 20 đến 40 °C.

::: figure fig:uni-lost-thousand {fig=f1-01-lost-thousand width=1}
Logarit tự nhiên của $D$ với nước theo $10^3\,\mathrm{K}/T$, từ 0 đến 100 °C. Độ dốc giữa 20 và 40 °C là con số −2,16, và tên của trục biến nó thành −2160 K. Đường thẳng qua hai điểm ấy lệch ở cả đầu lạnh và đầu nóng, vậy năng lượng này không giống nhau ở mọi nhiệt độ.
:::

## Nhiệt độ hay độ chênh nhiệt độ? {#sec:uni-temperature-or-difference}

Một bước một độ C là một bước một kelvin. Ta vừa dùng điều đó để tính độ dốc. Nhưng 25 °C không phải là 25 K. Sao cả hai câu cùng đúng được?

@fig:uni-two-rulers cho thấy câu trả lời. Hai thang là cùng một cây thước, chỉ có số 0 đặt ở chỗ khác. Khi bạn hỏi "từ đây đến kia bao xa?", số 0 không có vai trò gì. Khi bạn hỏi "tất cả là bao nhiêu?", số 0 quyết định hết.

::: figure fig:uni-two-rulers {fig=f1-01-two-rulers width=1}
Hai cây thước đo nhiệt độ, các vạch cách nhau như nhau và số 0 ở hai chỗ khác nhau. Từ 25 đến 35 °C là 10 °C, và cũng là 10 K. Còn chính nhiệt độ ấy là 25 °C, hay 298,15 K.
:::

Vì thế, trước khi thay một nhiệt độ vào phương trình, hãy hỏi trong phương trình có gì.

| Trong phương trình | Ví dụ | Bạn thay vào |
| --- | --- | --- |
| độ chênh $\Delta T$ | $q = C\,\Delta T$, độ dốc theo $t$ | °C hay K đều được, con số như nhau |
| chính nhiệt độ $T$ | $pV = nRT$, $\mathrm{e}^{-E/RT}$, $1/T$ | chỉ K |

Còn đơn vị thì sao? Nhiệt dung của nước là 4,18 J/(g K) trong cuốn sách này và 4,18 J/(g °C) trong cuốn sách khác. Hai giá trị là một, vì kelvin ở mẫu số có nghĩa là "cho mỗi bước". Trong $pV = nRT$, kelvin của hằng số khí phải giản ước với kelvin của $T$, và nếu $T$ tính bằng °C thì cả hai còn nguyên. Đơn vị sẽ nhắc bạn, miễn là bạn viết chúng ra.

::: example ex:uni-warm (Thêm mười độ)
*Khí trong một hộp kín được làm nóng từ 25 °C lên 35 °C. Áp suất của nó tăng lên mấy lần?*

Trong $pV = nRT$ là chính $T$. Vậy
$$ \frac{p_2}{p_1} = \frac{T_2}{T_1} = \frac{\qty{308.15}{}\,\mathrm{K}}{\qty{298.15}{}\,\mathrm{K}} = \qty{1.034}{}. $$
Áp suất tăng 3,4 phần trăm.

*Thử lại:* Nếu dùng độ C thì tỉ số là $35/25 = 1{,}4$. Khi đó, một cái hộp nóng lên từ 1 °C đến 35 °C sẽ có áp suất gấp 35 lần, còn bắt đầu từ 0 °C thì không có câu trả lời. Khí không biết con người đã đặt số 0 của thang ở đâu.
:::

@sec:a-number-times-a-unit nói thêm về hai số 0 ấy. Với chúng ta, một câu là đủ: độ chênh thì để độ C cũng được, còn nhiệt độ đem nhân hay chia thì phải tính bằng kelvin.

::: check chk:numbers-on-the-axes
1. Một trục có tên $p/(10^5\,\mathrm{Pa})$, và một điểm nằm ở 0,23. Áp suất là bao nhiêu?
2. Trong đồ thị khối lượng tính bằng g theo thể tích tính bằng mL, độ dốc là 0,79. Đó là đại lượng nào, và đơn vị của nó là gì?
3. Nhiệt độ nào nằm ở vạch 3,00 trên trục $10^3\,\mathrm{K}/T$?
4. Đồ thị của $\ln k$ theo $10^3\,\mathrm{K}/T$ có độ dốc −12,0. Năng lượng là bao nhiêu kJ/mol?
5. Nước được làm nóng từ 20 lên 60 °C. Tăng bao nhiêu kelvin? Nhiệt độ của nó tăng lên mấy lần?
:::
