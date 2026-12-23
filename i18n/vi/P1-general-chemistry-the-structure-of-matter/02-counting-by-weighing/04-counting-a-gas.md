---
title: Đếm một chất khí
source: content/P1-general-chemistry-the-structure-of-matter/02-counting-by-weighing/04-counting-a-gas.md
source_hash: fac99faf
translator: agent:vi-2026-12
reviewed_by: ""
---

Không khí trong phòng bạn nặng bao nhiêu? Hãy đoán trước khi đọc tiếp: chừng bằng một lá thư, một túi bột mì, hay một người lớn?

Bạn không thể rót không khí lên cân nhà bếp. Nhưng mục này sẽ giúp bạn cân nó bằng một cây thước, và đếm luôn số phân tử của nó.

## Một lít của sáu chất khí

Một phòng thí nghiệm lấy một cái bình đúng một lít, nạp lần lượt từng chất khí rồi cân khí trong bình. Lần đo nào cũng ở cùng nhiệt độ, 25 °C, và cùng áp suất, \qty{1}{bar}, gần bằng áp suất không khí ở mực nước biển. @fig:mol-one-litre ghi các khối lượng ở bên trái [@webbook2026].

::: figure fig:mol-one-litre {fig=p1-02-one-litre width=1}
Một lít của sáu chất khí ở 25 °C và \qty{1}{bar}. Bên trái: khối lượng. Bên phải: lượng chất tính bằng mol, tức khối lượng chia cho khối lượng mol. Các khối lượng tính theo những phương trình mà NIST đã khớp với số đo [@webbook2026].
:::

Các khối lượng chẳng theo quy tắc đơn giản nào. Một lít hydrogen nặng 0,081 g, một lít carbon dioxide nặng 1,784 g, gấp 22 lần. Vậy hãy làm điều mà chương này lúc nào cũng làm: đi đến mol.

::: example ex:mol-two-litres (Một lít khí nhẹ nhất, một lít khí nặng nhất)
Khối lượng mol của $\ce{H2}$ là 2,016 g/mol, của $\ce{CO2}$ là 44,009 g/mol. Vậy
$$ n(\ce{H2}) = \frac{\qty{0.0813}{g}}{\qty{2.016}{g/mol}} = \qty{0.0403}{mol}, \qquad n(\ce{CO2}) = \frac{\qty{1.784}{g}}{\qty{44.009}{g/mol}} = \qty{0.0405}{mol}. $$
Hai khối lượng hơn kém nhau 22 lần, còn hai lượng chất chỉ lệch nhau nửa phần trăm.
:::

Hãy thử với bốn khí còn lại. Phía bên phải của hình cho thấy bạn sẽ được gì: lần nào cũng 0,040 mol. Cái bình không quan tâm bên trong có khí gì. Nó chứa cùng một số phân tử.

::: law law:mol-avogadro (Định luật Avogadro) {evidence=xp:mol-gay-lussac lean="none: một điều rút ra từ thực nghiệm, đúng đến khoảng một phần trăm với các khí trong không khí"}
Ở cùng nhiệt độ và cùng áp suất, những thể tích bằng nhau của hai chất khí có số phân tử bằng nhau.
:::

@fig:mol-avogadro-boxes là bức tranh nên nhớ. Muốn đếm một chất khí thì cần thể tích, muốn biết nó nặng bao nhiêu thì cần thể tích *và* khối lượng mol.

::: figure fig:mol-avogadro-boxes {fig=p1-02-avogadro-boxes width=1}
Ba hộp bằng nhau, cùng nhiệt độ và cùng áp suất, mỗi hộp có tám phân tử. Các phân tử vẽ to hơn thật rất nhiều. Khối lượng ghi cho hộp một lít.
:::

## Vì sao phân tử to hay nhỏ cũng thế

Đáng lẽ điều này phải làm bạn ngạc nhiên. Trong @fig:mol-one-mole-of-six-things, một mol đường là khối to còn một mol sắt là khối nhỏ. Trong chất rắn, các phân tử chạm vào nhau, nên phân tử to cần nhiều chỗ hơn.

Trong chất khí, chúng không chạm nhau. Lấy nitơ, phần lớn của không khí. Trong nitơ lỏng, mỗi phân tử có một chỗ riêng, là khối lập phương cạnh 0,39 nm. Trong khí ở phòng bạn, chỗ ấy là khối lập phương cạnh 3,5 nm, dài gấp chín lần. Thể tích của nó lớn gấp $9 \times 9 \times 9$ lần, tức hơn 700 lần. Thể tích của một chất khí gần như toàn là chỗ trống, mà chỗ trống thì phân tử nhỏ hay phân tử to cũng như nhau. @fig:mol-room-for-one-molecule vẽ cả hai khối.

::: figure fig:mol-room-for-one-molecule {fig=p1-02-room-for-one-molecule width=0.8}
Chỗ trung bình của một phân tử nitơ, khi là chất lỏng và khi là chất khí. Hai khối và phân tử vẽ theo cùng một tỉ lệ. Trong chất khí thật, các phân tử không xếp theo trật tự nào, và có những phân tử ở gần nhau hơn nhiều so với những phân tử khác.
:::

Vì sao chúng phải bằng nhau gần đến thế? Muốn trả lời thì phải nói đến phân tử chuyển động, và Chương 13 sẽ trả lời. Ở đây ta nhận định luật như người ta đã tìm ra nó, từ các phép đo.

## Hai thể tích và một thể tích

Người ta tìm ra nó khi chưa có bảng khối lượng mol nào. Bước đầu tiên là cho các khí phản ứng với nhau và chỉ đo thể tích.

::: experiment xp:mol-gay-lussac (Các chất khí gặp nhau theo số nguyên)
Joseph Louis Gay-Lussac in những tỉ lệ này năm 1809. 100 phần oxygen dùng hết 200 phần hydrogen. 100 phần hydrogen chloride (hiđro clorua) dùng hết 100 phần ammonia. 100 phần carbon monoxide, thứ khí chết người không màu không mùi, dùng hết 50 phần oxygen, và thay vào chỗ chúng là 100 phần carbon dioxide. Tính theo khối lượng thì các con số không đơn giản: muối trắng tạo từ hydrogen chloride và ammonia có 38,35 phần trăm ammonia [@gaylussac1809].
:::

Số nguyên là dấu hiệu của những thứ đếm được. Hai năm sau, Amedeo Avogadro nêu lí do: thể tích chính là số đếm, và một phân tử gặp một, hai hoặc ba phân tử khác. Rồi ông gặp một điều khó, mà là một điều khó rất hay. Nước, khi còn là hơi, có thể tích gấp *hai lần* thể tích oxygen [@avogadro1811].

Hãy đếm với sáu phân tử trong mỗi thể tích. Sáu phân tử oxygen làm ra mười hai phân tử nước. Phân tử nước nào cũng cần một ít oxygen, vậy sáu phải hoá thành mười hai. @fig:mol-gay-lussac-volumes có câu trả lời.

::: figure fig:mol-gay-lussac-volumes {fig=p1-02-gay-lussac-volumes width=1}
Hai thể tích hydrogen và một thể tích oxygen làm ra hai thể tích hơi nước. Hộp nào cũng có sáu phân tử. Hãy đếm những quả cầu đỏ ở hai bên mũi tên.
:::

Mỗi phân tử oxygen phải tách làm đôi. Vậy nó có ít nhất hai nguyên tử, và chất khí ấy là $\ce{O2}$ chứ không phải $\ce{O}$. Avogadro đọc ra điều này từ các thể tích, rất lâu trước khi có ai nhìn được một phân tử. Ông không loại được khả năng bốn hay sáu nguyên tử. Các thể tích chỉ cho biết số ấy là số chẵn.

## Thể tích của một mol

Nếu một lít có 0,0403 mol thì một mol cần bao nhiêu lít? Hãy đảo con số: $1/0{,}0403 = 24{,}8$ L.

::: definition def:mol-molar-volume (Thể tích mol) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Thể tích mol** của một chất là thể tích ứng với mỗi mol chất ấy,
$$ V_\mathrm{m} = \frac{V}{n}. $$ {#eq:mol-molar-volume}
Với chất khí ở 25 °C và \qty{1}{bar}, ta dùng $V_\mathrm{m} = \qty{24.79}{L/mol}$.
:::

Nó lại là một thứ giá, lần này là số lít cho mỗi mol: $V = n\,V_\mathrm{m}$ và $n = V/V_\mathrm{m}$. Con số 24,79 là của khí lí tưởng, trong đó các phân tử hoàn toàn không hút đẩy nhau. Chương 13 sẽ tính ra nó. Các khí thật ở rất gần: hydrogen có 24,80 L/mol, nitơ 24,78, carbon dioxide 24,67. Ammonia có 24,53, ít hơn một phần trăm, vì các phân tử của nó hút nhau [@webbook2026].

Chừng ấy to cỡ nào? @fig:mol-molar-volume-cube đặt khối ấy cạnh một quả bóng đá.

::: figure fig:mol-molar-volume-cube {fig=p1-02-molar-volume-cube width=0.85}
Một mol của bất kì khí nào ở 25 °C và \qty{1}{bar} cũng chiếm đầy một khối lập phương cạnh 29,2 cm. Khối nhỏ là một mol nitơ lỏng, 35 mL. Quả bóng có cỡ theo đúng luật bóng đá [@ifab2026]. Cả ba vẽ theo cùng một tỉ lệ.
:::

::: pitfall pit:mol-22-4 (22,4 lít)
Nhiều sách ghi 22,4 L cho một mol khí. Con số ấy đúng, nhưng cho một ngày khác: 0 °C và áp suất 1,013 bar. Trong phòng ấm, khí chiếm nhiều chỗ hơn. Vậy thể tích mol bao giờ cũng gắn với một nhiệt độ và một áp suất, và bạn phải ghi chúng bên cạnh. Cái không đổi là số đếm.
:::

Con đường nét đứt trên bản đồ bây giờ đã thông. Trong @fig:mol-map-builder, bạn có thể đi hết các ngả.

::: figure fig:mol-map-builder {fig=p1-02-mole-map-builder width=1 interactive=mole-map-builder}
Tấm bản đồ có ghi số, cho 5,00 g carbon dioxide. Con đường nào cũng bắt đầu hoặc kết thúc ở lượng chất. Khí ở 25 °C và \qty{1}{bar}.
:::

## Không khí trong phòng bạn

Bây giờ đến cây thước. Hãy đo phòng của bạn. Chúng tôi lấy một phòng dài 5 m, rộng 4 m và cao 2,5 m.

::: example ex:mol-room (Không khí trong một căn phòng nặng bao nhiêu?)
Thể tích là $5 \times 4 \times 2{,}5 = 50$ m³, tức 50 000 L. Lượng khí là
$$ n = \frac{V}{V_\mathrm{m}} = \frac{\qty{50000}{L}}{\qty{24.79}{L/mol}} = \qty{2.0e3}{mol}. $$
Không khí là hỗn hợp, phần lớn là $\ce{N2}$ và $\ce{O2}$, và một mol không khí nặng 28,97 g [@williams2024]. Vậy
$$ m = n\,M = \frac{\qty{50000}{L}}{\qty{24.79}{L/mol}} \times \qty{28.97}{g/mol} = \qty{5.8e4}{g}. $$
:::

Đó là 58 kg, bằng một người lớn. Bạn đoán có gần không? Phần đông nghĩ không khí chẳng là gì, vì nó không đè lên cái cân đứng ngay trong nó.

Còn trong người bạn có bao nhiêu? Một hơi thở nhẹ của người lớn chừng nửa lít. Trong một nghiên cứu trên bốn người, trung bình là 0,52 L [@west1975].

::: example ex:mol-breath (Một hơi thở)
Với $V = \qty{0.50}{L}$, số phân tử là
$$ N = \frac{V}{V_\mathrm{m}}\,N_\mathrm{A} = \frac{\qty{0.50}{L}}{\qty{24.79}{L/mol}} \times \const[4]{N_A} = \qty{1.2e22}{}. $$
Trong phổi không khí ấm hơn, nên nửa lít có ít hơn vài phần trăm. Điều đó không làm thay đổi gì ở đoạn sau.
:::

Hãy so với toàn bộ không khí. Nó có khối lượng $5{,}1\times10^{18}$ kg [@williams2024]. Cũng hai con đường ấy cho $1{,}8\times10^{20}$ mol, tức $8{,}7\times10^{21}$ hơi thở. Vậy số phân tử trong một hơi thở *nhiều hơn* số hơi thở trong cả bầu không khí.

Hãy đi theo một hơi mà ai đó đã thở ra cách đây hai nghìn năm. Giả sử gió đã trải đều các phân tử của nó khắp bầu không khí. Khi đó mỗi hơi thở của bạn có trung bình 1,4 phân tử trong số ấy, như trong @fig:mol-scale-of-a-breath. Đây là một ước lượng. Cây cỏ, đất đá và biển hút oxygen với carbon dioxide vào rồi trả lại những phân tử khác, vậy hãy chỉ tính nitơ. Nó chiếm hơn ba phần tư không khí một chút, và như thế còn chừng một phân tử trong mỗi hơi thở.

::: figure fig:mol-scale-of-a-breath {fig=p1-02-scale-of-a-breath width=1}
Bốn mươi hơi thở hôm nay. Mỗi chấm là một phân tử của một hơi thở xưa, đã tản ngẫu nhiên khắp bầu không khí, trung bình 1,4 phân tử cho mỗi hơi. Hình mô phỏng. Chừng một phần tư số hơi thở không có phân tử nào. Các phân tử khác, $1{,}2\times10^{22}$ trong mỗi ô, không được vẽ.
:::

::: check chk:counting-a-gas
1. Một quả bóng bay chứa 5,0 L helium ở 25 °C và \qty{1}{bar}. Helium ấy nặng bao nhiêu? Cùng thể tích ấy, không khí nặng bao nhiêu?
2. Một lít của một chất khí không màu, không mùi nặng 1,13 g ở 25 °C và \qty{1}{bar}. Tìm khối lượng mol của nó. Nó có thể là những khí nào?
3. Thứ nào chiếm nhiều chỗ hơn, một gam hydrogen hay một gam carbon dioxide? Gấp bao nhiêu lần?
4. Một thể tích nitơ và ba thể tích hydrogen làm ra hai thể tích ammonia. Hãy vẽ các hộp, mỗi hộp bốn phân tử. Một phân tử ammonia có bao nhiêu nguyên tử?
5. Một cô bạn nói: "Một mol nước có thể tích 24,79 L." Bạn trả lời thế nào?
:::
