---
title: Nhiệt độ đếm cái gì?
source: content/P1-general-chemistry-the-structure-of-matter/13-the-crowd-in-the-box/04-what-temperature-counts.md
source_hash: 0acde651
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có hai định luật cho một chiếc hộp. Định luật thứ nhất đến từ cân, đồng hồ đo áp suất và nước ấm. Định luật thứ hai đến từ bốn mươi quả cầu và một cuốn sổ ghi các cú va. Hãy đặt chúng cạnh nhau:

$$ pV = Nk_\mathrm{B}T \qquad\text{và}\qquad pV = \tfrac13\,Nm\,\overline{v^2}. $$

Hai vế trái giống nhau. Định luật thứ nhất biết nhiệt độ mà không biết gì về những phân tử đang bay. Định luật thứ hai biết các phân tử bay thế nào mà không biết gì về nhiệt độ. Nếu cả hai cùng nói về một chất khí thì cái này phải là bản dịch của cái kia.

:::: derivation der:gas-temperature (Nhiệt kế cho biết điều gì)
1. *Cùng một chiếc hộp.* Cả hai vế phải đều bằng $pV$, nên chúng bằng nhau. Đây là @eq:gas-ideal-count đặt cạnh @eq:gas-hits:
$$ \tfrac13\,Nm\,\overline{v^2} = Nk_\mathrm{B}T. $$
2. *Một phân tử.* Số $N$ có ở cả hai vế. Hãy chia cho nó. Phần còn lại nói về một phân tử: $\tfrac13 m\,\overline{v^2} = k_\mathrm{B}T$.
3. *Một năng lượng bạn đã biết.* Động năng của một quả cầu là $\tfrac12 mv^2$. Để có thừa số một phần hai, hãy nhân cả hai vế với $\tfrac32$:
$$ \tfrac12 m\,\overline{v^2} = \tfrac32\,k_\mathrm{B}T. $$ {#eq:gas-kinetic}
::::

Hãy đọc vế phải thật chậm. Ở đó có một hằng số và nhiệt độ. Không có áp suất, không có kích thước của hộp, và nhất là *không có tên chất khí nào*. Ở cùng một nhiệt độ, phân tử của mọi chất khí đều có động năng trung bình như nhau khi bay. Đó là thứ mà nhiệt kế đặt trong chất khí đếm: năng lượng bay của các phân tử, lấy trung bình trên cả đám đông. Các chất khí cũng có thể ở chung một hộp. Khi ấy mỗi khí có áp suất riêng phần của mình, như thể nó ở đó một mình, nên các bước trên đúng cho từng khí. Trong @fig:gas-two-gases-one-temperature, năm chất khí cho thấy cả hai mặt của điều này.

::: figure fig:gas-two-gases-one-temperature {fig=p1-13-two-gases-one-temperature width=1}
Năm chất khí ở 25 °C. Các tốc độ ứng với trung bình của $v^2$, và chúng khác nhau. Năng lượng bay của mỗi phân tử thì như nhau ở cả năm khí.
:::

::: example ex:gas-speeds (Nitơ trong phòng bạn)
Ở $T = \qty{298.15}{K}$, năng lượng bay trung bình của một phân tử là
$$ \tfrac32 \times \const[7]{k_B} \times T = \qty{6.17e-21}{J}. $$
Để tìm tốc độ, hãy rút $\overline{v^2}$ từ @eq:gas-kinetic rồi lấy căn. Một mol phân tử có khối lượng $M = N_\mathrm{A}m$, và $R = N_\mathrm{A}k_\mathrm{B}$, nên $3k_\mathrm{B}T/m = 3RT/M$. Với nitơ, $M = \qty{28.014}{g/mol}$,
$$ \sqrt{\frac{3 \times \const[4]{R} \times T}{M}} = \qty{515}{m/s}. $$
Mục trước đã có đúng tốc độ này từ một cái cân và một áp kế, mà không cần nhiệt kế.
:::

::: lean der:gas-temperature
**Máy tính đã kiểm tra điều này.** Tốc độ này ứng với trung bình của $v^2$, và nó không phải là tốc độ trung bình. Lean đã kiểm tra rằng tốc độ trung bình của một đám đông không bao giờ vượt quá $\sqrt{3k_\mathrm{B}T/m}$. Chỉ cần có hai phân tử khác tốc độ là nó đã thấp hơn. @eq:gas-kinetic được đưa vào nguyên như thế, và chứng minh không dùng gì đến hình dạng của đám đông. @fig:gas-three-speeds cho thấy cả hai tốc độ của nitơ.
:::

Với một mol, năng lượng bay là $\tfrac32RT$, tức là 3,72 kJ ở 25 °C. Như thế đủ để nâng một túi nặng một kilôgam lên cao 380 m. Mỗi mol không khí trong phòng bạn lúc nào cũng mang năng lượng ấy, và bạn không nhận ra gì, vì nó đi theo mọi hướng cùng một lúc.

Có ba điều cần nói thêm để quy tắc này được dùng cho đúng. Các phân tử còn quay và rung, và năng lượng ấy không nằm trong $\tfrac32k_\mathrm{B}T$. Ở đây chỉ tính chuyển động bay. Quy tắc nói về *trung bình* của một đám đông, nên một phân tử riêng lẻ không có nhiệt độ. Và theo công thức thì ở 0 K mọi chuyển động bay chấm dứt. Không chất khí nào đi được xa đến thế. Tất cả đều hoá lỏng hoặc hoá rắn trước đó, và trong chất rắn vẫn còn một chút rung động ngay cả khi gần 0 K.

## Câu đố về phân tử nặng

Một phân tử carbon dioxide có khối lượng gấp 11,0 lần một nguyên tử helium, vậy mà hai chất khí đẩy như nhau. Bây giờ bạn gỡ được câu đố này.

Các năng lượng bằng nhau, nên phân tử nặng phải chậm hơn. Trong $\tfrac12mv^2$, khối lượng lớn gấp 11,0 lần được bù bằng $v^2$ nhỏ đi 11,0 lần. Vậy tốc độ nhỏ đi $\sqrt{11{,}0} = 3{,}32$ lần. Cú đẩy của một lần va là $2mv_x$: khối lượng làm nó lớn lên 11,0 lần, và tốc độ làm nó nhỏ đi 3,32 lần. Còn lại là một cú đẩy mạnh gấp 3,32 lần. Nhưng phân tử chậm cũng cần thời gian gấp 3,32 lần để bay đến mặt thành rồi quay lại. Nó đập mạnh hơn, và nó đến thưa hơn, theo cùng một hệ số. Mặt thành không thấy khác gì. @fig:gas-heavy-and-light-hits cho thấy hai cuốn sổ ghi các cú va.

::: figure fig:gas-heavy-and-light-hits {fig=p1-13-heavy-and-light-hits width=1}
Cùng số phân tử, cùng chiếc hộp và cùng nhiệt độ, trong cùng một khoảng thời gian ngắn. Mỗi vạch là một cú va với cú đẩy trung bình, và cú đẩy của helium được tính là 1. Hãy xếp chồng mọi vạch của một cuốn sổ lên nhau: cả hai chồng đều cao 40. Các thời điểm được gieo ngẫu nhiên.
:::

Như thế câu hỏi cuối trong phần Dự đoán ở đầu chương đã có lời đáp. Helium nhanh hơn. Lên mặt thành thì hai chiếc hộp đẩy như nhau.

## Như thế là nhanh đến đâu?

Tốc độ hàng trăm mét trong một giây thật khó tin đối với thứ không khí nằm yên trong phòng. @fig:gas-ladder-of-speeds đặt các tốc độ ấy bên cạnh những tốc độ bạn quen thuộc.

::: figure fig:gas-ladder-of-speeds {fig=p1-13-ladder-of-speeds width=1}
Các tốc độ trên một cây thước mà mỗi vạch dài gấp mười lần vạch dài trước nó. Phía dưới đường thẳng là các phân tử ở 25 °C. Tốc độ âm thanh được cho với không khí ở 15 °C [@noaa1976, Table III]. Một vật rời mặt đất với tốc độ 11,2 km/s, trên đường không gặp không khí, sẽ rời Trái Đất mãi mãi [@nasaearth2024].
:::

Hãy nhìn âm thanh. Nó đi với tốc độ 340 m/s, khoảng 0,7 lần tốc độ của các phân tử không khí. Đó không phải là ngẫu nhiên. Âm thanh là tin báo về một cú đẩy, và người đưa tin duy nhất là các phân tử. Tin không thể đi nhanh hơn người mang nó. Trong helium, người đưa tin chạy nhanh, nên âm thanh cũng nhanh. Vì thế giọng nói nghe rất lạ khi cổ họng đầy helium. Đừng thử: một lá phổi đầy helium thì không có oxygen.

Ở đầu bên phải là tốc độ để rời Trái Đất. Hydrogen còn kém xa tốc độ ấy. Nhưng @eq:gas-kinetic chỉ cho một giá trị ở khoảng giữa. Nếu trong đám đông có vài phân tử nhanh hơn hẳn những phân tử khác thì một số trong đó có thể thoát đi. Hãy nhớ điều này khi đọc sang mục sau.

## Phân tử nhanh, mùi hương chậm

Có người mở một lọ nước hoa ở đầu kia căn phòng, cách bạn năm mét. Các phân tử bay hàng trăm mét trong một giây. Vậy sau một phần trăm giây bạn có ngửi thấy không? Bạn biết là không. Cái gì đã giữ các phân tử lại?

Chính là những phân tử khác. Trước hết, giữa chúng có bao nhiêu chỗ trống?

::: example ex:gas-distance (Từ một phân tử đến phân tử kế bên)
Ở $T = \qty{298.15}{K}$ và $p = \const[4]{p_std}$, tính trung bình mỗi phân tử có riêng cho mình thể tích $V/N = k_\mathrm{B}T/p$. Hãy coi thể tích ấy là một hình lập phương. Cạnh của nó là
$$ \sqrt[3]{\frac{\const[7]{k_B} \times T}{p}} = \qty{3.45}{nm}. $$
Nếu coi là một quả cầu thì phân tử không khí có đường kính khoảng 0,365 nm [@noaa1976, p. 4]. Vậy các phân tử láng giềng ở cách nhau chín đến mười lần đường kính. @fig:gas-one-cube-each vẽ hình lập phương và phân tử theo cùng một tỉ lệ.
:::

::: figure fig:gas-one-cube-each {fig=p1-13-one-cube-each width=0.8}
Chỗ của một phân tử không khí. Quả cầu xanh lam là phân tử, còn các quả cầu nhạt chỉ để đo cạnh: xếp được chín quả cạnh nhau, và còn thừa một kẽ hở nhỏ. Trong chất khí thật, các phân tử không nằm ở giữa những hình lập phương như thế. Chúng ở bất kì chỗ nào.
:::

Nghe thì rộng rãi. Nhưng khi bay, một phân tử quét ra một lối đi xuyên qua đám đông, và sớm muộn gì cũng có phân tử khác đứng trong lối ấy. Trong không khí ở mực nước biển, nó bay được 66 nm, khoảng 180 lần kích thước của chính nó. @fig:gas-a-lane-through-the-crowd vẽ lối đi ấy theo đúng tỉ lệ. Rồi nó va vào một phân tử khác và bay sang hướng mới. Việc này xảy ra 6,9 tỉ lần trong một giây [@noaa1976, Table II]. @fig:gas-smell-is-slow theo dõi một phân tử qua 400 cú va.

::: figure fig:gas-smell-is-slow {fig=p1-13-smell-is-slow width=0.8}
Đường đi mô phỏng của một phân tử không khí. Nó đã qua 400 cú va và đã bay 26,5 µm. Mũi tên cho thấy rốt cuộc nó đi được bao xa: 1,5 µm.
:::

::: figure fig:gas-a-lane-through-the-crowd {fig=p1-13-a-lane-through-the-crowd width=1}
Một lát không khí dày 3,45 nm, với các phân tử và các khoảng trống theo cùng một tỉ lệ. Các vị trí là mô phỏng. Lối đi rộng bằng hai phân tử, vì tâm của mọi phân tử khác không được lọt vào đó. Những phân tử nằm phía trước hoặc phía sau lối đi không được vẽ.
:::

Sau mỗi cú va, phân tử quên mất mình đang đi đâu. Một cuộc đi lảo đảo như thế dẫn được bao xa? Đó là cuộc đi theo đồng xu trong @sec:grains-that-never-rest, bây giờ theo mọi hướng. Giả sử mỗi chặng bay có chiều dài $l$. Sau một chặng, khoảng cách là $l$. Chặng tiếp theo đi theo một hướng bất kì: có khi ra xa chỗ xuất phát, có khi quay về. Hãy nghĩ đến bình phương của khoảng cách. Mỗi chặng cộng thêm vào đó $l^2$, và cả một số hạng dương hay âm với khả năng như nhau. Tính trung bình, số hạng này bằng không, và chỉ $l^2$ ở lại. Sau $n$ chặng, bình phương của khoảng cách là $nl^2$, và khoảng cách là

$$ \sqrt{n}\;l. $$ {#eq:gas-walk}

Với 400 cú va, đó là $20 \times 66\ \text{nm} = 1{,}3$ µm. Điều này đúng khi mọi chặng bay dài bằng nhau. Trong hình thì chúng dài ngắn khác nhau, như trong chất khí thật. Khi ấy vài chặng dài có phần rất lớn trong các bình phương, trung bình của các bình phương tăng gấp đôi, và khoảng cách là 1,9 µm. Phân tử trong hình đi được ít hơn thế một chút.

Để đi năm mét của bạn, phân tử cần $\sqrt n = 5\ \text{m}/66\ \text{nm}$, khoảng 75 triệu. Vậy $n$ là bình phương của số ấy, $5{,}7\times10^{15}$ cú va, và với 6,9 tỉ cú va trong một giây thì mất hơn chín ngày. Khi các chặng dài ngắn khác nhau, bình phương tăng nhanh gấp đôi, và chỉ cần một nửa thời gian ấy. Vẫn là nhiều ngày. Một phân tử nước hoa thì lớn, nên còn chậm hơn nữa.

Nhưng chừng một phút sau là bạn đã ngửi thấy mùi nước hoa. Vậy các phân tử không đi bộ. Chúng đi nhờ xe. Không khí trong phòng không bao giờ đứng yên. Khí ấm bốc lên từ người bạn và từ ngọn đèn, và người ta đi lại. Một luồng gió 10 cm trong một giây là rất nhẹ, mà nó mang cả đám đông đi hết năm mét trong 50 giây. Đoạn ngắn cuối cùng thì các phân tử đi bộ. Trong một chiếc ống kín, nơi không khí đứng yên, cách tính tương tự cho chừng mười phút với 10 cm, và gần trọn một ngày với một mét. @fig:gas-walk-or-ride có cả hai cách đi.

::: figure fig:gas-walk-or-ride {fig=p1-13-walk-or-ride width=1}
Một phân tử không khí đi được bao xa, khi đi bộ và khi có luồng gió 10 cm trong một giây. Mỗi bậc trên hai thang là một hệ số nhân. Chuyến đi bộ được tính dọc theo một chiếc ống kín. Muốn đi xa gấp mười, luồng gió cần thời gian gấp mười, còn đi bộ thì cần gấp một trăm.
:::

::: check chk:what-temperature-counts
1. Một quả bóng bay chứa neon và một quả khác chứa argon, cả hai ở 20 °C. Nguyên tử nào có năng lượng bay trung bình lớn hơn? Nguyên tử nào nhanh hơn?
2. Bạn làm nóng một chất khí từ 300 K lên 1200 K. Năng lượng bay trung bình tăng lên mấy lần, và tốc độ tăng lên mấy lần?
3. Sulfur hexafluoride, $\ce{SF6}$, có khối lượng mol 146 g/mol. Các phân tử của nó chậm hơn phân tử hydrogen khoảng bao nhiêu lần?
4. Trong một khoảng thời gian nào đó, một phân tử đã ra xa chỗ xuất phát 1 µm. Tính trung bình, trong thời gian dài gấp 100 lần thì nó đi được bao xa?
:::
