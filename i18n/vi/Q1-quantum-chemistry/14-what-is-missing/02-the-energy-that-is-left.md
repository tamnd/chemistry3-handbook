---
title: Phần năng lượng còn thiếu
source: content/Q1-quantum-chemistry/14-what-is-missing/02-the-energy-that-is-left.md
source_hash: 2bd08baf
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần mà phương pháp bỏ sót cần có một cái tên và một con số. Cái tên thì đã cũ. Con số thì nhìn cách này là nhỏ, nhìn cách kia là lớn.

## Một cái tên cho phần còn thiếu {#sec:mis-definition}

Nguyên tử nào và phân tử nào cũng có ba năng lượng.

- Năng lượng của một định thức tốt nhất, với nhiều hàm đến mức thêm hàm cũng không làm gì thay đổi. Đó là *giới hạn* của phương pháp, và @sec:scf-never đã cho thấy ta đến đó bằng cách nào.
- Năng lượng chính xác của cũng phương trình ấy, không có thuyết tương đối.
- Năng lượng trong tự nhiên, có cả thuyết tương đối và mọi thứ khác.

Quyết định đầu tiên của Chương 13, một đám mây trung bình cho mỗi electron, gây ra khoảng cách giữa số thứ nhất và số thứ hai. Vì vậy khoảng cách này được đặt tên.

::: definition def:mis-correlation-energy (Năng lượng tương quan) {concept=correlation-energy lean="none: hiệu của hai năng lượng"}
**Năng lượng tương quan** của một nguyên tử hay một phân tử là
$$ E_\mathrm{corr} = E_\mathrm{exact} - E_\mathrm{HF} . $$ {#eq:mis-correlation-energy}
Ở đây $E_\mathrm{exact}$ là năng lượng chính xác không có thuyết tương đối, và $E_\mathrm{HF}$ là năng lượng thấp nhất mà một định thức đạt được với bất kì bộ hàm nào. $E_\mathrm{corr}$ không bao giờ dương. Chúng ta thường gọi độ lớn của nó là *phần còn thiếu*.
:::

Vì sao nó không bao giờ dương? Định thức tốt nhất là một hàm trong số tất cả các hàm, và nguyên lí biến phân đặt năng lượng chính xác bên dưới mỗi hàm ấy (@law:gue-variational).

::: example ex:mis-helium-rest (Phần còn thiếu của helium)
*Câu hỏi.* Phần còn thiếu của một nguyên tử helium là bao nhiêu, tính bằng hartree, bằng electronvolt, và so với toàn phần?

*Các con số.* Giới hạn của một định thức là $-2{,}8617\ E_\mathrm{h}$, và năng lượng chính xác là $-2{,}9037\ E_\mathrm{h}$ (@sec:hli-correlation).

*Phép tính.*
$$ E_\mathrm{corr} = -\qty{2.9037}{} + \qty{2.8617}{} = -\qty{0.0420}{}\ E_\mathrm{h} = -\qty{1.14}{}\ \text{eV} . $$
So với toàn phần thì đó là $0{,}0420/2{,}9037 = 1{,}4$ phần trăm.

*Có hợp lí không?* Với $\ce{H2}$, phần còn thiếu là $0{,}041\ E_\mathrm{h}$ (@sec:scf-never). Đó cũng là một cặp electron trong một chỗ hẹp, và hai con số gần như bằng nhau.
:::

Từ *tương quan* được chọn khéo. Hai điều có tương quan khi biết điều này thì biết thêm được đôi chút về điều kia. Đường phố ướt và những chiếc ô đang mở là như thế. Trong định thức, chỗ của hai electron khác spin không có tương quan, còn trong tự nhiên thì có.

## Hãy đếm các cặp {#sec:mis-count-pairs}

Helium có một cặp, và phần còn thiếu là 1,1 eV. Neon có năm cặp, và phần còn thiếu là 10,7 eV. Có quy tắc nào không?

::: figure fig:mis-rest-for-each-pair {fig=q1-14-rest-for-each-pair width=1}
Phần còn thiếu của các nguyên tử từ helium đến neon theo một nửa số electron, tính bằng chùm tương tác với một bộ hàm lớn. Hai đường thẳng có độ dốc 1 và 2 eV cho mỗi cặp.
:::

Có một quy tắc, và nó thô (@fig:mis-rest-for-each-pair). *Mỗi cặp tốn từ 1 đến 2 eV*. Một cặp đứng riêng có chừng 1,1 eV. Trong một nguyên tử đông đúc như neon, mỗi electron còn phải tránh cả electron của các cặp khác, và khi ấy phần của mỗi cặp tăng lên đến 2,1 eV.

Hình này có hai chi tiết đáng nhìn kĩ. Từ helium sang lithium, phần còn thiếu hầu như không tăng, vì electron thứ ba ở xa hai electron kia. Từ lithium sang beryllium, nó nhảy lên 1,35 eV. Electron mới làm thành cặp thứ hai, và cặp này có các orbital 2p trống ở ngay gần. Chương 13 đã hứa sẽ trở lại với beryllium, và ta trở lại ở @sec:mis-must-decide.

Các electron cùng spin cũng có một phần còn thiếu nhỏ. Nhưng dấu trừ đã giữ chúng xa nhau sẵn rồi, không mất gì cả (@sec:spi-hold-one). Vì vậy phần lớn của phần còn thiếu thuộc về các electron khác spin.

## Một phần trăm là một liên kết {#sec:mis-one-percent}

Bây giờ đến câu hỏi lúc đầu. Phần còn thiếu của $\ce{N2}$ lớn bao nhiêu? Phân tử có 14 electron, tức bảy cặp. Theo quy tắc, ta dự đoán từ 7 đến 14 eV. Một con số tốt hơn đến từ những điều bạn đã biết.

Mỗi nguyên tử nitơ (nitrogen) có phần còn thiếu 5,1 eV. Liên kết đáng giá 9,9 eV, mà một định thức chỉ có 5,2 eV khi bộ hàm lớn. Vậy 4,7 eV thiếu ở đây phải là phần còn thiếu mà phân tử có thêm. Phần còn thiếu của $\ce{N2}$ vì thế là khoảng
$$ 2 \times \qty{5.1}{} + \qty{4.7}{} = 15\ \text{eV} . $$

Còn toàn phần là bao nhiêu? Phân tử có $-109{,}5\ E_\mathrm{h}$, tức 2981 eV. Vậy phần còn thiếu là 0,5 phần trăm. Một học sinh được 99,5 phần trăm số điểm trong kì thi sẽ không hỏi về nửa điểm bị mất. Nhưng liên kết chỉ là 0,33 phần trăm của cũng năng lượng toàn phần ấy, và phần còn thiếu lớn gấp rưỡi liên kết (@fig:mis-one-percent-is-a-bond).

::: figure fig:mis-one-percent-is-a-bond {fig=q1-14-one-percent-is-a-bond width=1}
Bên trái là toàn bộ năng lượng của $\ce{N2}$, phần còn thiếu là một dải mỏng. Bên phải chỉ có dải ấy, cao gấp 200 lần, đặt cạnh liên kết trên cùng thang đo.
:::

Cả nghề này khổ vì chuyện ấy. Phân tử nặng trĩu những năng lượng mà chẳng ai hỏi tới. Phần lớn năng lượng dùng để giữ các electron bên trong ở cạnh hạt nhân. Hoá học sống trong một phần trăm cuối cùng, và các sai số cũng sống ở đó. Việc này giống như tìm cân nặng của ông thuyền trưởng bằng cách cân cả con tàu, một lần có ông và một lần không có ông.

## Vì sao nó không triệt tiêu {#sec:mis-does-not-cancel}

Cân con tàu hai lần thì cũng được, nếu cả hai lần cái cân sai như nhau. Với một độ dài thì đúng là như thế, bạn đã thấy rồi. Với một liên kết thì không.

Hãy đếm các cặp của $\ce{N2}$ và của hai nguyên tử. Một nguyên tử nitơ có hai cặp, ở 1s và ở 2s, và ba electron độc thân cùng spin ở 2p. Khi hai nguyên tử gặp nhau, ba electron độc thân của nguyên tử này làm thành ba cặp với ba electron của nguyên tử kia. Phân tử có bảy cặp, còn hai nguyên tử cộng lại có bốn (@fig:mis-rest-does-not-cancel). Ba cặp mới tốn 4,7 eV, tức 1,6 eV cho mỗi cặp.

::: figure fig:mis-rest-does-not-cancel {fig=q1-14-rest-does-not-cancel width=1}
Hai nguyên tử nitơ và phân tử, theo một định thức và theo sự thật. Phân tử có nhiều hơn ba cặp, nên nó hạ xuống nhiều hơn khi ta đưa phần còn thiếu vào.
:::

Hãy thử như vậy với các phân tử khác.

| Phân tử | Số cặp mới | Phần thiếu trong liên kết | Cho mỗi cặp mới |
| --- | --- | --- | --- |
| $\ce{H2}$ | 1 | 1,1 eV | 1,1 eV |
| $\ce{HF}$ | 1 | 2,0 eV | 2,0 eV |
| $\ce{CO}$ | 2 | 3,7 eV | 1,9 eV |
| $\ce{N2}$ | 3 | 4,9 eV | 1,6 eV |
| $\ce{F2}$ | 1 | 3,3 eV | 3,3 eV |

Cột thứ ba là liên kết đo được trừ liên kết ở @ex:mis-four-bonds, tính trước khi làm tròn. (Với $\ce{CO}$, hãy đếm lại: nguyên tử carbon có hai electron độc thân, nguyên tử oxygen có hai, và như vậy được hai cặp mới.) Bốn phân tử theo quy tắc. Fluorine thì không. Nó có một cặp mới mà thiếu 3 eV. Ở đó hẳn phải có chuyện gì khác nữa, và @sec:mis-fluorine sẽ nói.

Vậy bạn nói trước được khi nào một định thức làm việc tốt. Hãy so hai trạng thái có *số cặp bằng nhau* và các cặp cùng kiểu, thì phần lớn của phần còn thiếu biến mất. Hãy tách một cặp ra, thì nó ở lại.

::: example ex:mis-which-cancels (Hai phản ứng)
*Câu hỏi.* Trong hai năng lượng này, một định thức cho năng lượng nào tốt hơn?
$$ \ce{C2H6 -> 2 CH3} \qquad\text{hay}\qquad \ce{CH4 + CD4 -> CH3D + CD3H} $$

*Đếm.* Ở phản ứng thứ nhất, bên trái có chín cặp. Mỗi mảnh có bốn cặp và một electron độc thân. Một cặp bị tách, nên hãy nghĩ sẽ có sai số từ 1 đến 2 eV. Sai số tính được là 1,3 eV. Ở phản ứng thứ hai, mỗi liên kết bên trái có một liên kết cùng kiểu ở bên phải. Các cặp thậm chí không nhận ra có gì thay đổi. Sai số bằng không.

*Ở giữa* là những phản ứng như $\ce{C2H6 + H2 -> 2 CH4}$. Cả hai bên đều có mười cặp, nhưng một $\ce{C-C}$ và một $\ce{H-H}$ biến thành hai $\ce{C-H}$. Sai số tính được là 0,13 eV. Thế là tốt hơn 1,3 eV mười lần, mà với nhiều câu hỏi thì vẫn còn quá lớn.
:::

::: check chk:mis-rest
1. Một phân tử nước có năm cặp. Hãy đoán phần còn thiếu của nó, tính bằng eV, theo quy tắc. Rồi so với 10,2 eV, con số mà các phép tính cẩn thận cho ra.
2. Hãy nhìn @fig:mis-check-rest. Với mỗi câu hỏi trong năm câu, hãy cho biết một định thức có phải là người cố vấn đáng tin không.
3. Vì sao năng lượng tương quan được định nghĩa với năng lượng chính xác *không có* thuyết tương đối, chứ không phải với năng lượng đo được?
4. Một chương trình tìm ra năng lượng tương quan $+0{,}01\ E_\mathrm{h}$. Bạn nói gì?
:::

::: figure fig:mis-check-rest {fig=q1-14-check-rest width=0.95}
Dành cho câu 2. Năm điều mà một nhà hoá học có thể muốn biết.
:::
