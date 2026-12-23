---
title: Đo entropy
source: content/P2-general-chemistry-reactions-and-energy/04-why-does-anything-happen/04-measuring-entropy.md
source_hash: 4ea2402d
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai đếm được các cách sắp xếp trong một cốc nước. Nhưng bạn có thể làm ấm nước, và mỗi jun đi vào ở một nhiệt độ đã biết thêm vào một lượng entropy đã biết. Vậy ta đo entropy như bạn đo nước trong một cái xô mà chính bạn đổ đầy: bắt đầu từ lúc xô rỗng rồi cộng dồn những gì đổ vào. Muốn thế ta cần hai thứ, một cái xô rỗng và một phép cộng cẩn thận.

## Điểm bắt đầu là không kelvin {#sec:why-from-zero}

Hãy làm lạnh một tinh thể. Các gói năng lượng của nó rời đi, gói này nối gói kia, và cứ bớt một gói thì số cách lại nhỏ đi. Ở 0 K, gói cuối cùng đã đi mất. Nếu tinh thể là hoàn hảo, mỗi nguyên tử ngồi đúng chỗ của mình, và chỉ có một cách như thế. Với $W = 1$, entropy là $k_\mathrm{B}\ln 1 = 0$.

::: law law:why-third-law (Định luật thứ ba của nhiệt động lực học) {evidence=lab:why-ice-entropy lean="none: một định luật của thiên nhiên"}
Entropy của một tinh thể hoàn hảo tiến về không khi nhiệt độ của nó tiến về 0 K.
:::

Nhờ vậy thang entropy có một số không thật sự. Enthalpy không có gì giống thế. Ở Chương 3 ta phải tự chọn số không cho $\Delta_\mathrm{f}H^\circ$, và ta đã trao nó cho các đơn chất. Ở nhiệt độ phòng, entropy của sắt không bằng không, và bảng số liệu nói rõ điều đó.

## Cộng dồn nhiệt {#sec:why-adding-up}

Bạn làm lạnh một mẩu nước đá hết mức có thể, treo nó trong chân không để không có nhiệt nào khác vào được, rồi làm nó ấm lên bằng một dây đốt điện nhỏ. Bạn biết năng lượng của dây đốt, và một nhiệt kế trong nước đá cho biết độ tăng. Năng lượng cho một mol và một kelvin là [nhiệt dung mol]{.idx} $C_{p,\mathrm{m}}$, tính bằng J/(mol K). Đó là nhiệt dung của Chương 3, tính cho một mol. Năm 1936, William Giauque và John Stout làm việc này với nước đá từ 15 K lên đến nhiệt độ nóng chảy [@giauque1936]. Chúng tôi không đọc được bảng của họ, vì bài báo không mở. Thay vào đó, chúng tôi dùng một công thức được làm cho khớp với phép đo của nhiều phòng thí nghiệm, trong đó có của họ [@iapws2009; @feistel2006]. @fig:why-ice-heat-capacity vẽ nó ra.

::: figure fig:why-ice-heat-capacity {fig=p2-04-ice-heat-capacity width=0.8}
Nhiệt dung của nước đá, theo công thức của [@iapws2009]. Các chấm là giá trị của công thức, cách nhau mười kelvin, không phải các phép đo riêng lẻ. Ở một nhiệt độ, giá trị của công thức có thể sai khoảng 2 phần trăm. Dưới 15 K đường cong được vẽ đứt nét: ở đó công thức đi theo một định luật của lí thuyết, $C_{p,\mathrm{m}} \propto T^3$.
:::

Gần 0 K, nước đá hầu như không nhận nhiệt. Các nguyên tử của nó nhận năng lượng thành từng gói có cỡ cố định, và trong cái lạnh thì một gói quá lớn, không kiếm đâu ra. Kim cương cứng đến mức các gói của nó lớn ngay cả ở nhiệt độ phòng.

Bây giờ hãy cộng dồn. Lấy bước từ 200 K đến 210 K. Ở giữa bước này $C_{p,\mathrm{m}}$ là \qty{28.89}{J/(mol K)}, nên nước đá nhận \qty{288.9}{J/mol}. Theo @eq:why-heat-over-t, entropy của nó tăng $\qty{288.9}{J/mol}/\qty{205}{K} = \qty{1.41}{J/(mol K)}$. Đó là dải sẫm màu trong @fig:why-cp-over-t. Chiều rộng của dải là bước nhiệt độ, còn chiều cao là $C_{p,\mathrm{m}}/T$. Nếu đặt mọi dải cạnh nhau và làm chúng mỏng bao nhiêu tuỳ thích, thì tổng của chúng là diện tích dưới đường cong:

$$ S(T) - S(0) = \int_0^{T} \frac{C_{p,\mathrm{m}}}{T}\,\mathrm{d}T. $$ {#eq:why-area}

Nếu $C_{p,\mathrm{m}}$ không đổi suốt từ $T_1$ đến $T_2$ thì bạn không cần vẽ. Diện tích ấy là

$$ \Delta S = C_{p,\mathrm{m}} \ln \frac{T_2}{T_1}. $$ {#eq:why-warming}

::: figure fig:why-cp-over-t {fig=p2-04-cp-over-t width=1}
Entropy của nước đá là một diện tích. Một dải mười kelvin thêm vào 1,41 J/(mol K), và tất cả các dải đến 273 K thêm vào 37,95. Cái góc dưới 15 K, nơi lí thuyết đứng thay cho phép đo, có 0,30.
:::

::: example ex:why-water-from-below (Nước ở 25 °C, đi từ dưới lên)
Ba bước dẫn từ nước đá gần 0 K đến nước ở 25 °C. Nước đá ấm lên đến nhiệt độ nóng chảy, và bước này cho diện tích \qty{37.95}{J/(mol K)}. Nó tan, cho \qty{21.99}{J/(mol K)}, như ở @ex:why-ice. Nước ấm lên với $C_{p,\mathrm{m}} = \qty{75.29}{J/(mol K)}$ [@wagman1968], và theo @eq:why-warming bước này cho
$$ \qty{75.29}{J/(mol K)} \times \ln\frac{\qty{298.15}{K}}{\qty{273.15}{K}} = \qty{6.59}{J/(mol K)}. $$
Tổng là
$$ \qty{37.95}{J/(mol K)} + \qty{21.99}{J/(mol K)} + \qty{6.59}{J/(mol K)} = \qty{66.53}{J/(mol K)}. $$
:::

@fig:why-entropy-steps đi tiếp đến hơi nước. Một chất khí có chỗ rộng hơn chất lỏng rất nhiều, nên cũng có nhiều cách hơn rất nhiều, và bước nhảy ở nhiệt độ sôi là bước lớn nhất.

::: figure fig:why-entropy-steps {fig=p2-04-entropy-steps width=0.8}
Entropy của một mol nước ở áp suất thường, từ 0 K đến 400 K. Nó tăng dần khi nước ấm lên, và nhảy lên ở chỗ nước đá tan và ở chỗ nước sôi. Bước nhảy ở 373 K cao gấp năm lần bước nhảy ở 273 K. Nó được tính từ nhiệt ở 25 °C, với các nhiệt dung coi như không đổi. Đường cong không bắt đầu từ số không, và mấy trang sau nói vì sao.
:::

## Có gì đó còn thiếu {#sec:why-ice-keeps}

Một kết quả đáng tin hơn khi có một con đường thứ hai cũng dẫn đến nó. Với nước thì có, và nó đi từ trên xuống. Hơi nước là một chất khí gồm các phân tử riêng lẻ. Ánh sáng mà chúng hấp thụ cho biết cỡ của các gói mà chúng dùng để quay và dao động, và từ các cỡ ấy người ta tính được số cách. Ở đây entropy đến từ một phép đếm, và không ai phải đọc nhiệt kế. A. R. Gordon làm việc này năm 1934, và con số của ông là \qty{188.81}{J/(mol K)} cho hơi nước ở 25 °C và 1 bar [@feistel2006, section 3; changed from calories and from 1 atm].

::: example ex:why-water-from-above (Nước ở 25 °C, đi từ trên xuống)
Hơi nằm trên mặt nước ở 25 °C chỉ có áp suất \qty{3.170}{kPa} [@iapws1992]. Vậy trước hết hơi nước giãn ra từ 1 bar, tức là 100 kPa, đến áp suất này. Như ở @ex:why-two-flasks, chỗ rộng hơn thì entropy lớn hơn:
$$ R \ln\frac{\qty{100}{kPa}}{\qty{3.170}{kPa}} = \qty{28.70}{J/(mol K)}. $$
Sau đó nó thành nước và toả \qty{44.01}{kJ/mol} ở 298,15 K, nên nó mất \qty{147.61}{J/(mol K)}. Phần còn lại là
$$ \qty{188.81}{J/(mol K)} + \qty{28.70}{J/(mol K)} - \qty{147.61}{J/(mol K)} = \qty{69.90}{J/(mol K)}. $$
:::

Đi từ dưới lên ta được 66,53, đi từ trên xuống được 69,90. Hai con số đáng ra phải khớp, vậy mà chúng lệch nhau \qty{3.37}{J/(mol K)}. Dây đốt điện và nhiệt kế có giải thích được điều đó không? Giauque và Stout cho rằng tổng của họ có độ không đảm bảo khoảng \qty{0.2}{J/(mol K)} [@feistel2006, section 4.2], và khoảng lệch lớn gấp chừng 15 lần. Hoặc hãy lấy 2 phần trăm của @fig:why-ice-heat-capacity và cho mọi giá trị cùng sai về một phía. Khi đó diện tích dịch đi 0,76, vẫn chưa bằng một phần tư khoảng lệch. Con đường từ dưới lên chỉ đếm những gì nước đá nhận vào trên đường đi. Nếu ở 0 K nước đá vẫn còn nhiều hơn một cách sắp xếp, thì phép cộng bỏ sót điều đó.

Năm 1935, Linus Pauling nói ra nước đá giữ lại cái gì [@feistel2006, section 3]. Trong nước đá, quanh mỗi nguyên tử oxygen có bốn nguyên tử oxygen khác, và trên mỗi đường nối hai nguyên tử oxygen có một nguyên tử hydrogen. Nó nằm gần đầu này hơn đầu kia. Mỗi nguyên tử oxygen có hai nguyên tử hydrogen ở gần, là của riêng nó, và hai nguyên tử ở xa. Nhiều hoạ tiết tuân theo quy tắc này, và @fig:why-residual-entropy cho thấy một mảnh của một hoạ tiết.

::: figure fig:why-residual-entropy {fig=p2-04-residual-entropy width=1}
Nguyên tử oxygen màu đỏ, nguyên tử hydrogen màu trắng. (a) Mỗi đường nối có một nguyên tử hydrogen, và mỗi nguyên tử oxygen có hai trong số đó ở gần. Trong nước đá thật, bốn đường nối chỉ về bốn đỉnh của một tứ diện, nhưng phép đếm vẫn thế. (b) Trong 16 cách đặt các nguyên tử lên bốn đường nối, sáu cách này có hai gần và hai xa.
:::

::: derivation der:why-residual (Entropy mà nước đá giữ lại) {lean="none: một ước lượng, coi các nguyên tử oxygen là độc lập với nhau"}
Lấy $N$ phân tử nước trong nước đá. Mỗi phân tử có bốn đường nối và chung mỗi đường với một phân tử bên cạnh, nên có $2N$ đường nối. Một nguyên tử hydrogen có hai chỗ trên đường nối của nó. Nếu không có quy tắc thì được $2^{2N} = 4^N$ cách.

Bây giờ hãy nhìn vào một nguyên tử oxygen. Bốn đường nối của nó có $2^4 = 16$ hoạ tiết, và sáu trong số đó tuân theo quy tắc. Vậy với mỗi nguyên tử trong $N$ nguyên tử, ta giữ lại phần $6/16$:
$$ W = 4^N \left(\tfrac{6}{16}\right)^N = \left(\tfrac{3}{2}\right)^N. $$
Với một mol, entropy là
$$ S = R \ln\tfrac{3}{2} = \qty{3.37}{J/(mol K)}. $$ {#eq:why-residual}
:::

Đây chính là phần entropy còn thiếu. Phép đếm này coi các nguyên tử oxygen như thể chúng không phụ thuộc vào nhau. Một phép đếm kĩ hơn cho 3,41 [@iapws2009]. Vậy nước đá của phòng thí nghiệm không phải là tinh thể hoàn hảo của định luật thứ ba. Khi nước đông lại, các nguyên tử hydrogen kẹt ở một trong rất nhiều hoạ tiết, và trong cái lạnh chúng không di chuyển được để đổi sang hoạ tiết khác. Entropy như thế được gọi là [entropy dư]{.idx}.

Đây có phải là một phép thử công bằng cho $S = k_\mathrm{B}\ln W$ không? Phép cộng của riêng chúng ta thì chưa hẳn độc lập. Những người làm ra công thức cho nước đá cũng đưa cho nó entropy của nước lỏng lấy từ một bảng, nên công thức đã biết trước một phần câu trả lời [@feistel2006, table 5]. Nhưng năm 1974, một phòng thí nghiệm khác đo lại nhiệt, và giữa tổng từ dưới lên của họ với phép đếm từ trên xuống thì thiếu $3{,}4 \pm 0{,}2$ [@feistel2006, section 3]. Phép đếm của Pauling không cần dây đốt nào. Bạn vẽ các chấm lên các đường nối, đếm đến sáu, và được 3,37. Đó là một lí do mạnh để tin vào việc đếm số cách.

## Đọc bảng số liệu {#sec:why-standard-entropies}

Entropy của một mol chất ở áp suất 1 bar là [entropy chuẩn]{.idx} $S^\circ$ của nó. Các bảng cho giá trị này ở 25 °C, đã tính cả phần dư. Với nước, các bảng cho \qty{69.91}{J/(mol K)} [@wagman1968] và, trong một bảng năm 1989, $69{,}95 \pm 0{,}03$ [@cox1989].

@fig:why-standard-entropies có một quy luật mà bạn dùng được không cần bảng. Một chất khí có entropy lớn hơn nhiều so với một chất rắn hay chất lỏng gồm các hạt tương tự. Một phân tử lớn có entropy lớn hơn một phân tử nhỏ, vì nó có nhiều cách dao động và quay hơn. Một chất rắn cứng như kim cương thì có ít.

::: figure fig:why-standard-entropies {fig=p2-04-standard-entropies width=1}
Entropy chuẩn ở 25 °C, tính bằng J/(mol K) [@wagman1968]. Các chất khí có nhiều nhất. Trong mỗi nhóm, entropy tăng dần từ trên xuống dưới, và kích thước cùng khối lượng của các hạt cũng thế, trừ vài ngoại lệ.
:::

Với một phản ứng, bạn lấy entropy của các sản phẩm trừ đi entropy của các chất phản ứng, mỗi giá trị nhân với hệ số của nó trong phương trình, như với enthalpy ở Chương 3. Ở đây các đơn chất không biến mất khỏi phép tính, vì entropy của chúng không bằng không.

::: example ex:why-limestone-entropy (Một thứ đá cho ra khí)
Nung vôi nghĩa là nung đá vôi cho đến khi nó phân huỷ. Khoáng vật của đá vôi là calcite, và cr nghĩa là tinh thể:
$$ \ce{CaCO3(cr, \text{calcite}) -> CaO(cr) + CO2(g)}. $$
Với các giá trị của @fig:why-standard-entropies, entropy thay đổi một lượng
$$ \Delta S^\circ = (\qty{39.75}{} + \qty{213.74}{} - \qty{92.9}{})\ \unit{J/(mol K)} = \qty{160.6}{J/(mol K)}. $$
Phần lớn là của chất khí. Khi thấy vế phải có nhiều mol khí hơn vế trái, bạn có thể đoán $\Delta S^\circ > 0$ trước khi mở bảng nào ra.
:::

Có một lời cảnh báo cho các ion trong nước. Bạn không thể đo một ion mà không có ion đi cùng, nên bảng cho $\ce{H+}$ giá trị không và so các ion khác với nó. Vì thế trong bảng $\ce{Mg^2+}$ có $-138{,}1$. Dấu trừ đến từ phép so sánh này, và từ phần nước mà ion giữ yên quanh nó. Không chất tinh khiết nào có entropy dưới không.

::: check chk:measuring-entropy
1. Một mol nước ấm lên từ 25 °C đến 100 °C. Entropy của nó tăng bao nhiêu?
2. Enthalpy tạo thành của sắt bằng không, còn entropy chuẩn của nó là 27,28 J/(mol K). Vì sao chỉ một trong hai bằng không?
3. Hãy đoán dấu của $\Delta S^\circ$ cho $\ce{N2(g) + 3 H2(g) -> 2 NH3(g)}$. Sau đó tính nó với 191,61; 130,68 và 192,45 J/(mol K).
4. Một tinh thể gồm các thanh nhỏ. Mỗi thanh có thể nằm theo hai hướng, và trong cái lạnh nó không quay được. Một mol tinh thể ấy giữ lại bao nhiêu entropy ở 0 K, nếu các hướng là ngẫu nhiên?
:::
