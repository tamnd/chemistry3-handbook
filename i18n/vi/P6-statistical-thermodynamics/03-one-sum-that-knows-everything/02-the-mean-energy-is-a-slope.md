---
title: Năng lượng trung bình là một độ dốc
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/02-the-mean-energy-is-a-slope.md
source_hash: 3cb3b157
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có các tỉ lệ. Vậy bạn tìm được năng lượng trung bình của một phân tử, như tìm điểm trung bình của một lớp học. Sau đó ta bỏ các tỉ lệ đi, chỉ giữ những cái tổng trên dải giấy, và tìm lại đúng năng lượng ấy lần thứ hai.

## Đường dài: từ các tỉ lệ {#sec:prt-from-shares}

Muốn có trung bình, bạn nhân mỗi giá trị với tỉ lệ của nó rồi cộng lại. Với năng lượng, đó là
$$ U = N\sum_i p_i\,\varepsilon_i $$ {#eq:prt-mean}
cho $N$ phân tử. Ta tính năng lượng từ mức thấp nhất, nên $U$ là phần năng lượng cao hơn trạng thái mà mọi phân tử đều ở dưới cùng. Phần năng lượng mẫu vẫn có ngay cả ở trạng thái ấy thì ta bỏ ra ngoài. Không lượng nhiệt đo được nào cho bạn biết về nó.

::: figure fig:prt-mean-from-shares {fig=p6-03-mean-from-shares width=1}
Năng lượng trung bình của các mức 0, 1 và 3, từng dòng một. Thừa số, tỉ lệ, rồi tỉ lệ nhân với năng lượng. Cột cuối cộng lại được 1,000 đơn vị.
:::

@fig:prt-mean-from-shares làm điều đó cho cái thang 0, 1, 3 trong bốn dòng. Trung bình ra đúng một đơn vị cho mỗi phân tử. Phải thế thôi, vì ở @sec:bol-one-unit ta đã *cho* đám đông một đơn vị cho mỗi phân tử, và từ đó tìm ra thừa số 0,794. Bây giờ ta đi ngược lại, từ thừa số đến năng lượng, và vòng tròn khép kín.

Với hai trạng thái, tổng chỉ có một số hạng khác không. Ở 300 K và 1 kJ/mol, năng lượng của một mol là $0{,}401\times\qty{1000}{J} = 401$ J.

## Đường ngắn: từ dải giấy {#sec:prt-from-slope}

Bây giờ hãy lấy tay che các tỉ lệ đi. Bạn có một danh sách $q$ ở vài nhiệt độ, ngoài ra không có gì.

::: derivation der:prt-energy (Năng lượng nằm ở đâu trong cái tổng) {lean="none: phép tính vi phân, đạo hàm của một tổng các hàm mũ"}
1. Khi ấm lên, một số hạng thay đổi thế nào? Mức vẫn ở chỗ cũ, chỉ $T$ thay đổi:
$$ \frac{\partial}{\partial T}\,g_i\,\mathrm{e}^{-\varepsilon_i/(kT)} = \frac{\varepsilon_i}{kT^2}\;g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}. $$
Số hạng nào cũng tăng, và tăng tỉ lệ với năng lượng của mình. Số hạng của mức thấp nhất thì không tăng chút nào.
2. Cộng tất cả các số hạng rồi chia cho $q$. Bên phải là các tỉ lệ của @eq:prt-share:
$$ \frac1q\,\frac{\partial q}{\partial T} = \frac{1}{kT^2}\sum_i p_i\,\varepsilon_i. $$
3. Vế trái là đạo hàm của $\ln q$. Tổng ở vế phải là năng lượng trung bình của một phân tử. Vậy
$$ \sum_i p_i\,\varepsilon_i = kT^2\,\frac{\partial \ln q}{\partial T}. $$ {#eq:prt-energy-one}
:::

::: law law:prt-energy (Năng lượng từ cái tổng) {lean="none: suy luận ngay trước, cho một mẫu có N phân tử hoặc cho cả một mẫu"}
Với $N$ phân tử không cảm thấy nhau, ở thể tích cố định,
$$ U = NkT^2\left(\frac{\partial \ln q}{\partial T}\right)_V. $$ {#eq:prt-energy}
:::

Hãy nhìn lại bước 1, vì toàn bộ bí mật nằm ở đó. Lấy một cánh cửa và xem nó mở rộng đến đâu. Khi ấm lên một chút, nó mở thêm bao nhiêu *phần của chính nó*? Với một cửa đắt, phần ấy lớn, dù cửa có thể vẫn gần như đóng. Với một cửa rẻ, phần ấy nhỏ. Cửa không tốn gì thì đã mở sẵn và không nhúc nhích. Vậy tốc độ mở của các cửa cho biết giá của chúng. Tờ hoá đơn chỉ có một con số thì vô vọng. Có hoá đơn cho mỗi nhiệt độ thì không.

Bạn có thể nói điều này bằng phần trăm. Khi mẫu ấm lên một phần trăm, $q$ tăng $U/(NkT)$ phần trăm. Ở 300 K, một mol của ta có $U = 401$ J còn $RT = 2494$ J. Vậy $q$ tăng 0,16 %.

::: figure fig:prt-slope {fig=p6-03-slope-of-ln-q width=1}
Logarit của $q$ cho hai trạng thái theo nhiệt độ, với tiếp tuyến ở 300 K. Độ dốc là $5{,}36\times10^{-4}$ cho mỗi kelvin. Nhân với $RT^2$, ta được năng lượng của một mol.
:::

::: example ex:prt-three-ways-to-one-energy (Ba con đường đến 401 jun)
Hai trạng thái cách nhau 1 kJ/mol, và $T = \qty{300}{K}$. Ta muốn tìm năng lượng của một mol.

*Từ các tỉ lệ.* Tỉ lệ ở trên là 0,4011, nên $U = 0{,}4011\times\qty{1000}{J/mol} = \qty{401.1}{J/mol}$.

*Từ dải giấy.* Ở 299 K, logarit của $q$ là 0,512 113, và ở 301 K là 0,513 185. Độ dốc là
$$ \frac{\qty{0.513185}{} - \qty{0.512113}{}}{\qty{2}{K}} = \qty{0.000536}{1/K}, $$
và $U = \qty{8.3145}{J/(mol.K)}\times(\qty{300}{K})^2\times\qty{0.000536}{1/K} = \qty{401}{J/mol}$.

*Từ đạo hàm.* Với $x = \varepsilon/(kT) = 0{,}4009$, công thức của ví dụ sau cho $\qty{1000}{J/mol}/(\mathrm{e}^{0{,}4009}+1) = \qty{401.1}{J/mol}$.

*Nhìn lại.* Con đường thứ hai chỉ dùng hai cái tổng. Nhưng nó lấy hiệu của hai con số gần bằng nhau. Nếu chỉ có ba chữ số, 0,512 và 0,513, bạn sẽ tìm được 374 J. Muốn lấy độ dốc từ một bảng thì cần nhiều chữ số.
:::

::: figure fig:prt-two-roads {fig=p6-03-two-roads-to-the-energy width=1}
Hai con đường đi từ các mức đến năng lượng ở 300 K. Đường trên đi qua các tỉ lệ. Đường dưới đi qua các tổng ở 299 và 301 K.
:::

@fig:prt-two-roads đặt cả hai con đường vào một hình. Đường trên đơn giản thế, vậy cần đường dưới làm gì? Vì với một chất khí có nhiều phân tử, không ai liệt kê được các tỉ lệ, thế mà ta sẽ tìm được cái tổng bằng một công thức. Và vì máy tính hay bảng số thường chỉ cho bạn $\ln q$.

## Hai trạng thái và một cái thang {#sec:prt-two-energies}

Hãy đặt các tổng của mục đầu tiên vào @eq:prt-energy, bạn được hai công thức còn trở lại trong nhiều chương.

::: example ex:prt-energies (Năng lượng của hai trạng thái và của một cái thang)
*Hai trạng thái.* Ở đây $q = 1 + \mathrm{e}^{-x}$ với $x = \varepsilon/(kT)$. Tỉ lệ ở trên là $\mathrm{e}^{-x}/(1+\mathrm{e}^{-x})$. Nhân cả tử và mẫu với $\mathrm{e}^{x}$, ta được năng lượng trung bình của một phân tử
$$ \frac{\varepsilon}{\mathrm{e}^{\varepsilon/(kT)} + 1}. $$ {#eq:prt-energy-two}
*Một cái thang.* Tổng là $1/(1-\mathrm{e}^{-x})$. Logarit của nó là $-\ln(1-\mathrm{e}^{-x})$, và độ dốc cho
$$ \frac{\varepsilon}{\mathrm{e}^{\varepsilon/(kT)} - 1}. $$ {#eq:prt-energy-ladder}
*Nhìn lại.* Hai công thức chỉ khác nhau một dấu. Với $\ce{I2}$ ở 298 K, cái thang có năng lượng $\varepsilon/1{,}80$, tức là 171 K nếu chia cho $k$. @exr:prt-ladder-energy nhờ bạn tự làm bước lấy độ dốc.
:::

Khi lạnh, $\mathrm{e}^x$ rất lớn, và số 1 bên cạnh chẳng đáng kể. Khi ấy thang và hai trạng thái là như nhau: gần như không ai ở trên, và ai ở trên thì ngồi ở bậc thứ nhất. Khi nóng, $\mathrm{e}^x$ gần bằng 1. Khi ấy cái dấu quyết định tất cả. Hai trạng thái được nhiều nhất là $\varepsilon/2$. Còn thang thì chia cho một con số gần bằng không, và năng lượng của nó tăng mãi.

::: figure fig:prt-climbs-to-half {fig=p6-03-energy-climbs-to-half width=1}
Năng lượng trung bình của hai trạng thái theo nhiệt độ, với khoảng cách 1 kJ/mol. Đường đứt là một nửa khoảng cách.
:::

@fig:prt-climbs-to-half có đường cong của hai trạng thái. 100 K đầu tiên đưa 231 J vào một mol. 100 K thứ hai đưa vào 123 J, và 100 K thứ ba là 47 J. Mẫu đã no, dù chỉ mới đầy một nửa. Trong @fig:prt-move-the-gap, bạn có thể thay đổi khoảng cách và nhìn ba đường cong cùng lúc.

::: figure fig:prt-move-the-gap {fig=p6-03-move-the-gap width=1 interactive=move-the-gap}
Tổng, năng lượng và nhiệt dung của hai trạng thái với các khoảng cách 0,5; 1 và 2 kJ/mol. Khoảng cách càng lớn thì mỗi đường cong càng dịch sang phải.
:::

::: pitfall pit:prt-zero (Mốc không của bạn ở đâu?)
Giả sử bạn tính mọi năng lượng từ một tầng nhà khác, và mỗi năng lượng lớn thêm $c$. Khi ấy mỗi thừa số bị nhân với $\mathrm{e}^{-c/(kT)}$, và $q$ cũng vậy. Các tỉ lệ vẫn thế (@exr:bol-add-constant). Năng lượng của mỗi phân tử lớn thêm đúng $c$. Nhiệt dung thì không nhận ra gì. Vậy trước khi so sánh hai giá trị $q$ lấy từ hai cuốn sách, hãy hỏi mốc không của họ ở đâu. Mốc của ta là mức thấp nhất. Khi ấy $q$ không bao giờ nhỏ hơn 1, và nó có nghĩa là số cửa mở.
:::

::: check chk:prt-hot-limit
@fig:prt-check-hot cho thấy năng lượng trung bình của ba phân tử theo nhiệt độ. Cả ba có cùng bậc thứ nhất. Một phân tử có hai trạng thái, một có ba trạng thái ở 0, 1 và 2 bậc, và một có cái thang vô tận. Đường nào của phân tử nào, và mỗi đường dừng ở đâu?
:::

::: figure fig:prt-check-hot {fig=p6-03-check-hot-limit width=1}
Năng lượng trung bình của ba phân tử, tính bằng bậc, theo $kT$ cũng tính bằng bậc.
:::
