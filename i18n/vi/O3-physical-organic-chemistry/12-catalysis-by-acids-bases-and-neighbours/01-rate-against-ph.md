---
title: Tốc độ theo pH
source: content/O3-physical-organic-chemistry/12-catalysis-by-acids-bases-and-neighbours/01-rate-against-ph.md
source_hash: 5703b82d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hoà tan một thìa glucose vào nước. Dung dịch trông như đã xong xuôi, nhưng chưa đâu. Vòng của phân tử đường mở ra rồi khép lại, và một trong các nhóm của nó quay từ phía này sang phía kia. Bạn đã biết phản ứng này từ tập về động học, và bạn biết rằng acid giúp nó, còn base giúp nó nhiều hơn hẳn (@sec:hel-mutarotation).

Ở đó ta đã cộng ba lối đi qua dãy đồi. Trong chương này, mỗi lối mang tên của kẻ mang proton, và sẽ có nhiều hơn ba lối.

::: figure fig:nbr-three-views {fig=o3-12-three-views-catalyst width=1}
Đường trong nước theo ba cách nhìn: điều bạn thấy, một proton trên đường từ một acid đến nguyên tử oxygen của đường, và định luật dưới dạng một tổng. Trong hình ở giữa, A là phần còn lại của một acid bất kì.
:::

## Một tổng cho mọi con đường {#sec:nbr-sum}

Hãy nhìn phần giữa của @fig:nbr-three-views. Một proton đến với phân tử đường. Ai đã mang nó đến? Có lẽ là $\ce{H3O+}$. Nhưng sao lại không phải một acid khác, một acid vẫn còn giữ proton? Mỗi acid trong bình đều có thể là kẻ mang. Vì vậy ta cộng thêm một số hạng cho mỗi acid.

::: law law:nbr-sum-of-roads (Tổng các con đường) {evidence=lab:nbr-glucose-roads lean="none: tổng của những con đường không quấy rầy nhau, đã thử bằng các điểm đo"}
Nếu một phản ứng trong nước có thể đi chỉ với nước, với H⁺, với OH⁻ và với mỗi acid HA trong bình, và các con đường không quấy rầy nhau, thì
$$ k_\mathrm{obs} = k_0 + k_{\mathrm{H}^+}[\mathrm{H}^+] + k_{\mathrm{OH}^-}[\mathrm{OH}^-] + \sum k_\mathrm{HA}[\mathrm{HA}]. $$ {#eq:nbr-sum}
$k_\mathrm{obs}$ là điều đồng hồ cho biết. Các hằng số thuộc về một phản ứng ở một nhiệt độ. Một base B cũng có thể có một số hạng cùng loại, $k_\mathrm{B}[\mathrm{B}]$.
:::

Hằng số đầu có đơn vị 1/s, các hằng số khác có đơn vị L/(mol s). Ở Tập O2, các chữ là $k_\mathrm{N}$, $k_\mathrm{A}$ và $k_\mathrm{B}$ thay cho $k_0$, $k_{\mathrm{H}^+}$ và $k_{\mathrm{OH}^-}$ của ta (@sec:acy-three-constants). Đó vẫn là ba hằng số ấy. Các nhà hoá học viết theo cả hai cách.

Trong mục này ta bỏ số hạng cuối, và chỉ giữ nước, H⁺ và OH⁻. Đến mục sau nó sẽ trở lại.

::: figure fig:nbr-three-roads {fig=o3-12-three-roads-one-curve width=1}
Logarit của hằng số tốc độ theo pH cho một phản ứng mô hình. Mỗi con đường riêng rẽ là một đường thẳng, và đường cong là tổng của chúng. Ba hằng số của nó là bịa ra: $k_0 = 10^{-6}$ trên giây, $k_{\mathrm{H}^+} = 10^{-2}$ và $k_{\mathrm{OH}^-} = 1$ L/(mol s).
:::

Trong @fig:nbr-three-roads, đường cong bám theo đường thẳng nào cao nhất. Vì vậy một phần có độ dốc −1 cho biết trên ngọn đèo có thêm một proton mà không ai tìm thấy trong công thức của đường. Một phần có độ dốc +1 cho biết ở đó thiếu một proton, hoặc có thêm một ion hydroxide đã đến. Phần nằm ngang không nói điều nào cả. Đây lại là định luật của Chương 1: phương trình tốc độ đếm các nguyên tử trên ngọn đèo (@law:evi-composition). Nó không nói chúng đứng ở đâu.

## Ở đâu nó bền lâu nhất? {#sec:nbr-lowest}

Giữa hai nhánh có một chỗ thấp nhất. Bạn đã thấy một công thức cho chỗ ấy (@eq:hel-bottom). Sau đây là lí do vì sao phải như thế, và không cần đến đạo hàm.

::: derivation der:nbr-lowest-ph (pH chậm nhất)
1. Gọi con đường acid là $a = k_{\mathrm{H}^+}[\mathrm{H}^+]$ và con đường base là $b = k_{\mathrm{OH}^-}[\mathrm{OH}^-]$.
2. Đi sang phải một đơn vị pH. Khi đó $a$ nhỏ đi mười lần và $b$ lớn lên mười lần. *Tích* của chúng giữ nguyên: $ab = k_{\mathrm{H}^+}k_{\mathrm{OH}^-}K_\mathrm{w}$.
3. Với hai số dương, $(a+b)^2 = (a-b)^2 + 4ab$. Phần thứ hai cố định. Vì vậy tổng nhỏ nhất khi phần thứ nhất bằng 0, tức là khi $a = b$.
4. Viết $a = b$ với $[\mathrm{OH}^-] = K_\mathrm{w}/[\mathrm{H}^+]$ rồi lấy logarit:
$$ \mathrm{pH}_\mathrm{slowest} = \tfrac12\left(\mathrm{p}K_\mathrm{w} + \lg\frac{k_{\mathrm{H}^+}}{k_{\mathrm{OH}^-}}\right). $$ {#eq:nbr-slowest}
5. Ở đó hằng số tốc độ bằng $k_0 + 2\sqrt{k_{\mathrm{H}^+}k_{\mathrm{OH}^-}K_\mathrm{w}}$.
:::

Dòng 5 đáng để nhìn lại lần nữa. Con đường nước $k_0$ không có mặt trong công thức của *vị trí*, nhưng nó quyết định thung lũng sâu đến đâu. Nếu nó lớn, đáy thung lũng là một đồng bằng rộng.

::: example ex:nbr-glucose (pH chậm nhất của glucose)
Hudson cho ba hằng số của hiện tượng quay hỗ biến của glucose ở 25 °C, tính theo phút và với logarit cơ số mười [@hudson1907]: $k_0 = 0{,}0096$, $k_{\mathrm{H}^+} = 0{,}258$ và $k_{\mathrm{OH}^-} = 9750$.

*Vị trí.* Với $K_\mathrm{w} = 1{,}0 \times 10^{-14}$, ta có
$$ \mathrm{pH} = \tfrac12\left(\qty{14.00}{} + \lg\frac{\qty{0.258}{}}{9750}\right) = \tfrac12(\qty{14.00}{} - \qty{4.58}{}) = \qty{4.71}{}. $$

*Một vị trí khác.* Hudson dùng $K_\mathrm{w} = 1{,}4 \times 10^{-14}$, và với số này thì được 4,64. Ở Tập P4 bạn đã đọc 4,6 cho nó.

*Số nào đúng?* Hãy nhìn hằng số ở đáy: $0{,}0096 + 2\sqrt{0{,}258 \times 9750 \times 10^{-14}} = 0{,}0096 + 0{,}00001$. Ở đó hai chất giúp sức cộng lại chỉ làm một phần nghìn công việc. Từ pH 3,4 đến pH 6,0, tốc độ thay đổi chưa đến 1 phần trăm. Nhìn đồng hồ thì không ai biết được đáy nằm ở 4,64 hay ở 4,71.
:::

::: figure fig:nbr-glucose-valley {fig=o3-12-slowest-ph-of-glucose width=1}
Các hằng số tốc độ đo được của glucose ở gần 25 °C và tổng của ba con đường. Dữ liệu: Bảng 2 của [@hudson1907], với logarit cơ số mười. Dải màu cho thấy chỗ mà tốc độ chỉ cách giá trị thấp nhất trong vòng 1 phần trăm.
:::

Vậy công thức cho vị trí với hai chữ số thập phân, còn dải màu trong @fig:nbr-glucose-valley nói rằng hai chữ số ấy không có nhiều ý nghĩa. Nếu muốn một chất để được lâu, bạn không cần đúng pH ấy. pH nào trên đồng bằng cũng được.

## Dựng một đường cong {#sec:nbr-builder}

::: figure fig:nbr-builder {fig=o3-12-ph-curve-builder width=1 interactive=ph-curve-builder}
Ba hằng số và đường cong của chúng. Trên giấy: đường cong của @fig:nbr-three-roads, và vẫn đường cong ấy khi mỗi hằng số lớn lên một trăm lần. Trên màn hình, bạn tự đặt ba hằng số. Các con số là một mô hình.
:::

Hãy lấy bản động của @fig:nbr-builder và tự giao cho mình ba nhiệm vụ. Dựng một chữ V không có đáy phẳng. Dựng một chữ L chỉ biết đến acid. Rồi dựng một thung lũng có đáy ở pH 7. Muốn vậy, *hai* hằng số nào phải bằng nhau? Hằng số thứ ba không quan trọng.

::: figure fig:nbr-shapes {fig=o3-12-shapes-of-ph-curves width=1}
Bốn hình dạng, đều từ các hằng số bịa ra. Ba hình đầu là tổng của các con đường. Hình thứ tư không phải là một tổng: một nhóm trong phân tử mất proton ở pH 4, và chỉ dạng không có proton mới phản ứng.
:::

Hình dạng thứ tư của @fig:nbr-shapes là mới. Ở bên trái, đường cong đi lên với độ dốc 1, như thể OH⁻ giúp sức. Rồi nó cong *xuống* thành một phần nằm ngang. Một tổng các con đường không bao giờ làm được như thế. Trong một tổng, đường cao nhất thắng, nên một con đường mới chỉ có thể bẻ đường cong lên. Khi một đường cong cong xuống, có thứ gì đó đã dùng hết. Ở đây đó là proton của một nhóm acid ngay trong phân tử. Khi pH cao hơn p$K_\mathrm{a}$ của nhóm này, gần như mọi phân tử đã mất proton ấy, và chẳng còn gì để được thêm.

Hãy nhớ hình dạng thứ tư này. Nó trở lại ở Mục 4 cùng với aspirin.

## Trước khi bạn đi tiếp {#sec:nbr-check-one}

::: figure fig:nbr-check-curve {fig=o3-12-check-read-the-curve width=1}
Ba phản ứng mô hình, lg $k$ theo pH.
:::

::: check chk:nbr-curve
1. Mỗi phản ứng trong ba phản ứng của @fig:nbr-check-curve có những con đường nào? Phản ứng nào có đáy phẳng?
2. pH chậm nhất của phản ứng B nằm ở đâu? Nó nói gì về $k_{\mathrm{H}^+}$ và $k_{\mathrm{OH}^-}$?
3. Phản ứng C cong xuống ở gần pH 6. Điều đầu tiên bạn hỏi về phân tử là gì?
4. Mọi điểm của một đường cong được đo trong dung dịch đệm có tổng cộng 0,1 mol/L acid và base. Cái gì có thể ẩn trong "đáy phẳng"?
:::

Câu cuối trông như một câu hỏi nhỏ. Cả mục sau chỉ nói về nó.
