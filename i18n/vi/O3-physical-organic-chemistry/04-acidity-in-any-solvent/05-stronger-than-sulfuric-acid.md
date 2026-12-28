---
title: Mạnh hơn sulfuric acid
source: content/O3-physical-organic-chemistry/04-acidity-in-any-solvent/05-stronger-than-sulfuric-acid.md
source_hash: def7e2df
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đầu của thang vẫn còn để ngỏ. Giả sử trong chai hầu như không có nước, và gần như cả chất lỏng là acid. pH được làm ra cho các dung dịch loãng trong nước. Ở đây ta dùng gì?

Đây không phải những acid dành cho nhà bếp hay lớp học. Ngay cả sulfuric acid thông thường cũng gây bỏng nặng da và mắt [@njsulfuricacid2016]. Mục này đọc một cái thang và kể một đoạn lịch sử, và không làm gì hơn thế.

::: figure fig:sup-danger {fig=o3-04-danger-of-strong-acid width=1}
Các biển báo trên một cái chai như thế nói gì: nó ăn da và kim loại, và hơi của nó hại phổi.
:::

## Nơi pH dừng lại {#sec:sup-beyond-ph}

Trong một dung dịch loãng, proton nằm trên nước, và quanh mỗi proton có nhiều nước đến mức nó không để ý thấy những proton khác. Khi ấy nồng độ $\ce{H3O+}$ cho biết acid làm được gì. Trong sulfuric acid đặc, phần lớn nước đã bị dùng hết. Các proton nằm ở những chủ nhà kém hơn, trên chính sulfuric acid, và một chủ nhà như thế chuyền proton đi dễ hơn nhiều. Vì vậy sức cho proton tăng nhanh hơn hẳn lượng acid [@wikipediahammettacidity2026]. Nồng độ không còn cho bạn biết acid làm được gì.

Vậy hãy thôi đếm proton và đi hỏi một nhân chứng. Hãy cho vào acid một lượng rất nhỏ của một base yếu, yếu đến mức trong nước nó không bao giờ nhận proton. Rồi xem bao nhiêu phần của nó đã nhận được một proton. Nếu base ấy có hai màu, một màu khi có proton và một màu khi không, thì mắt bạn hay một máy đo phổ đọc được cái phần ấy.

## Từ hai màu đến một con số {#sec:sup-h-zero}

::: definition def:sup-acidity-function (Hàm acid) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho B là một base yếu không mang điện tích, và cho $\mathrm{p}K_{\ce{BH+}}$ là con số của acid $\ce{BH+}$ trên thang của nước. **Hàm acid** $H_0$ của một chất lỏng là
$$ H_0 = \mathrm{p}K_{\ce{BH+}} + \lg\frac{[\ce{B}]}{[\ce{BH+}]}. $$ {#eq:sup-h-zero}
Trong các dung dịch loãng trong nước, $H_0$ chính là pH. $H_0$ càng thấp thì chất lỏng cho proton đi càng giỏi.
:::

Người đứng sau cái tên là Louis Hammett, người đề xuất hàm này năm 1932 cùng Alden Deyrup [@hammett1932]. Ông cũng là Hammett của phương trình Hammett ở Chương 7, nhưng đó là một công trình khác. Một bên nói về các acid, bên kia nói về những vị khách trên một cái vòng.

Hãy đọc lại @eq:sup-h-zero. Để có $H_0$, bạn phải biết $\mathrm{p}K_{\ce{BH+}}$, một con số *trên thang của nước*, của một base không nhận proton nào ở trong nước. Nghe có vẻ luẩn quẩn. Hammett đã thoát ra bằng cách nào? Bằng một chuỗi.

::: derivation der:sup-h0 (Một chuỗi phẩm màu) {lean="none: một lập luận với một giả thiết về các hoạt độ mà không chứng minh nào thay thế được"}
Lấy hai base, 1 và 2. Với mỗi base, viết tỉ số mà màu cho thấy là $I = [\ce{BH+}]/[\ce{B}]$.

*Bước thứ nhất.* Base 1 đủ mạnh để có một nửa mang proton trong một acid loãng trong nước. Ở đó pH đã biết, và tỉ số cho $\mathrm{p}K_1 = \mathrm{pH} + \lg I_1$.

*Bước thứ hai.* Chuyển sang một acid mạnh hơn, trong đó cả hai base đều lộ ra cả hai màu của mình. Chất lỏng này làm gì với một proton thì ta chưa biết. Gọi điều đó là $H_0$. Với hai base thì nó như nhau:
$$ \lg I_1 = \mathrm{p}K_1 - H_0, \qquad \lg I_2 = \mathrm{p}K_2 - H_0. $$
Lấy hiệu, và cái chưa biết đi mất:
$$ \mathrm{p}K_2 = \mathrm{p}K_1 + \lg I_2 - \lg I_1. $$ {#eq:sup-chain}

*Bước thứ ba.* Bây giờ $\mathrm{p}K_2$ đã biết, trên thang của nước. Đưa base 2 vào một acid còn mạnh hơn, cùng với một base 3. Và cứ thế, đi xuống dọc theo thang.

*Chỗ yếu.* Bước thứ hai nói rằng chất lỏng đối xử với hai base như nhau. Nói cho chặt, tỉ số các hệ số hoạt độ của $\ce{BH+}$ và B ở hai base bằng nhau. Với các base cùng một họ thì điều này khá đúng. Với những base có cấu tạo khác nhau thì nó hỏng, và khi ấy mỗi họ cho một thang riêng. Vậy $H_0$ thuộc về một loại base cũng như thuộc về một chất lỏng.
:::

::: figure fig:sup-overlap {fig=o3-04-indicators-overlap width=1}
Một mô hình với năm phẩm màu bịa ra. Mỗi phẩm đổi màu trong khoảng hai đơn vị rồi trao cái thang cho phẩm tiếp theo. Ở nơi cả hai đường cong nằm giữa 0 và 100 phần trăm thì so được hai phẩm màu ấy.
:::

Những phẩm màu đầu tiên là các aniline mang những nhóm hút electron, và các nhóm ấy làm chúng thành những base mỗi lúc một kém [@wikipediahammettacidity2026]. @fig:sup-overlap cho thấy nguyên tắc bằng các con số bịa ra.

## Cái thang cho thấy gì {#sec:sup-read-h-zero}

::: figure fig:sup-h-scale {fig=o3-04-h-zero-scale width=1}
Từ pH của các acid loãng xuống đến những acid mạnh nhất. Các giá trị là của chất lỏng tinh khiết ở nhiệt độ phòng, chất nào cũng gây bỏng da và mắt [@pubchem2026], và lấy từ một bài viết chung [@wikipediahammettacidity2026].
:::

Trifluoroacetic acid tinh khiết có −2,7, methanesulfonic acid tinh khiết có −7,9 và sulfuric acid tinh khiết có −11,9. (Tất cả đều gây bỏng nặng da và mắt [@pubchem2026].) Cái thước của các phòng thí nghiệm ngày xưa dừng ở đó.

::: example ex:sup-h0 (Benzoic acid trong vai một base)
*Benzoic acid là một acid. Trong một acid mạnh hơn nhiều, nó nhận một proton vào nguyên tử oxygen của nhóm C=O, và ion ấy có con số −7,8 trên thang của nước [@reich2024]. Trong sulfuric acid tinh khiết, với $H_0 = -11{,}9$, bao nhiêu phần của nó có proton?*

*Lời giải.* Từ @eq:sup-h-zero, $\lg([\ce{B}]/[\ce{BH+}]) = H_0 - \mathrm{p}K_{\ce{BH+}} = -11{,}9 + 7{,}8 = -4{,}1$. Vậy tỉ số giữa $\ce{BH+}$ và B là $10^{4{,}1}$, tức là 13 000 trên 1. Gần như phân tử nào cũng có proton.

*Kiểm tra.* Trong một chất lỏng có $H_0 = -7{,}8$ thì đó là một nửa. Ta ở thấp hơn chỗ ấy bốn đơn vị, nên đáp án phải gần mười nghìn trên một.
:::

Trên trang web, bạn có thể kéo $H_0$ và theo dõi cái phần ấy (@fig:sup-share).

::: figure fig:sup-share {fig=o3-04-share-against-h-zero width=1 interactive=share-against-h-zero}
Phần benzoic acid đã nhận một proton, theo $H_0$. Trong hai đơn vị về mỗi phía của −7,8, nó đi từ 1 đến 99 phần trăm. Sách in cho thấy $H_0 = -9$.
:::

::: pitfall pit:sup-not-a-ph (Âm mười hai không phải là một pH)
Nếu −12 là một pH thì trong một lít phải có $10^{12}$ mol $\ce{H3O+}$. Một lít nước chỉ chứa 55 mol phân tử. Con số ấy nói một điều khác: chất lỏng này đặt proton lên một base yếu giỏi như thể nó là cái dung dịch không thể có kia [@wikipediahammettacidity2026]. $H_0$ đo điều mà chất lỏng *làm*, không đo cái có trong đó.
:::

## Dưới âm mười hai {#sec:sup-superacids}

::: definition def:sup-superacid (Siêu acid) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Siêu acid** là acid có $H_0$ thấp hơn $H_0$ của sulfuric acid tinh khiết.
:::

Chữ này là của James Conant, người dùng nó năm 1927, còn ranh giới ở sulfuric acid là của Ronald Gillespie, năm 1971 [@wikipediasuperacid2026]. Những acid như thế phá huỷ ngay da và nhiều vật liệu, hơi của chúng hại phổi, và chỉ phòng thí nghiệm có người được đào tạo mới có chúng. Những acid mạnh nhất có giá trị dưới −20. Hai nguồn của chúng tôi không thống nhất về việc thang đi xuống đến đâu. Một danh sách các giá trị dừng ở khoảng −28 [@wikipediahammettacidity2026], còn thông cáo báo chí của một giải Nobel nói đến những acid mạnh gấp $10^{18}$ lần sulfuric acid tinh khiết [@nobelchemistry1994]. Như thế là khoảng −30. Ở nơi khó tìm được nhân chứng cuối cùng thì cái thang nhoè đi.

Điều gì làm chúng mạnh đến thế? Bạn đã biết câu trả lời rồi. Đó là anion. Nếu anion hầu như không nhận lại proton thì proton gần như tự do.

::: figure fig:sup-idle-anion {fig=o3-04-why-an-anion-that-does-nothing width=1}
Cùng một điện tích, trừ một, trên một ion nhỏ và trên một ion to. Trong ion to, nó trải trên nhiều nguyên tử, và không nguyên tử nào có đủ để giữ chặt một cation.
:::

Một ion to, có điện tích trải trên nhiều nguyên tử fluorine hoặc oxygen, là người bạn kém của tất cả mọi người [@wikipediawca2026]. Nó chẳng được việc gì, và đó chính là chỗ dùng của nó. Chương 14 quay lại với nó.

## Những cation ở lại {#sec:sup-cations-stay}

Với các nhà hoá học hữu cơ, câu chuyện về những acid này có một chương lớn. Một số phản ứng đi qua *carbocation*, một phân tử có dấu cộng trên một nguyên tử carbon ([[carbocation]]). Từ những năm 1920, Christopher Ingold và Edward Hughes ở Anh và Hans Meerwein ở Đức đã có lí do tốt để nghĩ như vậy. Nhưng chưa ai nhìn thấy một cation đơn giản nào. Chúng sống từ một phần mười tỉ giây đến một phần triệu giây, rồi một phân tử bên cạnh có cặp electron riêng bắt lấy chúng [@nobelchemistry1994]. Nhà hoá học chỉ lập luận được từ các dấu vết.

Đầu những năm 1960, George Olah đặt câu hỏi theo chiều ngược lại. Nếu không có phân tử nào như thế ở bên cạnh thì sao? Trong một siêu acid ở nhiệt độ thấp, mọi cặp electron riêng đều đã bị chiếm. Ở đó các cation ở lại, bao lâu tuỳ ông muốn, và ông ghi được phổ NMR của chúng như của mọi phân tử khác. Năm 1994, ông nhận giải Nobel "for his contributions to carbocation chemistry", nghĩa là vì những đóng góp cho hoá học của carbocation.

::: figure fig:sup-cations {fig=o3-04-cations-that-stay width=1}
Một cation, hai môi trường. Bên trái, nó sống nhiều nhất một phần triệu giây. Bên phải, nơi chẳng ai có cặp electron để cho, nó ở lại, và một cỗ máy nhìn được nó.
:::

Một cuộc cãi nhau kết thúc nhờ thế. Suốt ba mươi năm, các nhà hoá học tranh luận về hình dạng của một cation nhỏ: đó là một ion có cầu nối, hay hai ion đổi sang nhau nhanh đến mức không thấy được? Khoảng năm 1980, ở nhiệt độ rất thấp, các phổ phù hợp với cầu nối [@nobelchemistry1994]. Chương 14 kể câu chuyện này như một vụ án, với đủ các nhân chứng.

Cation trong acid mạnh *không* nói điều gì? Nó nói rằng một ion như thế có thể tồn tại, và có hình dạng nào. Nó không nói rằng một phản ứng nào đó trong alcohol hay trong nước đi qua ion ấy. Để biết điều đó, bạn cần các công cụ của những chương khác.

::: figure fig:sup-check-h0 {fig=o3-04-check-ph-or-h-zero width=1}
Bốn chất lỏng, cho @chk:sup-h0. Chất nào có pH?
:::

::: check chk:sup-h0
1. Với những chất lỏng nào trong @fig:sup-check-h0 thì pH là đủ, và những chất nào cần $H_0$?
2. Trong một acid mạnh, một phẩm màu có $\mathrm{p}K_{\ce{BH+}} = -4$ mang proton ở mọi phân tử mà bạn nhìn thấy, còn một phẩm màu có −9 thì không phân tử nào mang. Bạn biết gì về $H_0$?
3. Vì sao hai phẩm màu cạnh nhau trong chuỗi đều phải hiện cả hai màu của mình trong *cùng* một chất lỏng?
4. Hai họ base cho −11,9 và −12,6 với một chất lỏng. Có phải một trong hai phòng thí nghiệm đã làm sai không?
:::
