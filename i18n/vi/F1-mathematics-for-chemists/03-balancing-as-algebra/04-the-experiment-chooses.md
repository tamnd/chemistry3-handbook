---
title: Thí nghiệm lựa chọn
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/04-the-experiment-chooses.md
source_hash: 7ab20496
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại với nhà hoá học có cái bình tím và bốn phương trình. Cái bảng để hai số tự do, và nó làm thế là đúng: cả bốn phương trình đều giữ đủ mọi nguyên tử. Cô còn có thể hỏi gì nữa, và hỏi ai?

## Hai đáp án khác nhau ở chỗ nào {#sec:bal-difference}

Hãy bắt đầu bằng một việc trông như trò chơi. Lấy phương trình thứ hai của @fig:bal-four-equations trừ đi phương trình thứ nhất, từng chất một:

| | $\ce{KMnO4}$ | $\ce{H2O2}$ | $\ce{H2SO4}$ | $\ce{K2SO4}$ | $\ce{MnSO4}$ | $\ce{O2}$ | $\ce{H2O}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| thứ hai | −2 | −3 | −3 | 1 | 2 | 4 | 6 |
| thứ nhất | −2 | −1 | −3 | 1 | 2 | 3 | 4 |
| hiệu | 0 | −2 | 0 | 0 | 0 | 1 | 2 |

Potassium, manganese và lưu huỳnh đã biến mất. Phần còn lại tự nó là một phản ứng (@fig:bal-what-differs):

$$ \ce{2H2O2 -> O2 + 2H2O}. $$

::: figure fig:bal-what-differs {fig=f1-03-what-differs width=1}
Ba chất có số khác nhau ở phương trình thứ nhất và thứ hai. Trong khung là phần mà phương trình thứ hai có thêm: hai $\ce{H2O2}$ vào, một $\ce{O2}$ và hai $\ce{H2O}$ ra.
:::

Hydrogen peroxide làm việc này ngay trong chai của nó, không cần permanganate nào. Nó phân huỷ thành oxygen và nước, chậm khi để trong tối và nhanh khi có chất xúc tác. Phương trình thứ ba trừ phương trình thứ hai cũng cho đúng như thế, và phương trình thứ tư trừ phương trình thứ ba cũng vậy (@fig:bal-family).

::: figure fig:bal-family {fig=f1-03-family width=0.95}
Các đáp án ứng với hai $\ce{KMnO4}$, trục ngang là peroxide và trục đứng là khí oxygen. Tất cả nằm trên một đường thẳng. Trong bốn điểm ở đầu chương, từ một điểm đến điểm kế tiếp là một bước $\ce{2H2O2 -> O2 + 2H2O}$.
:::

Đây không phải là ngẫu nhiên. Nếu hai cột đều cho không trong bảng thì hiệu của chúng cho $0 - 0 = 0$, nên nó cũng cân bằng. Bây giờ hai số tự do của mục trước đã có ý nghĩa rõ ràng. Một số đếm xem permanganate phản ứng bao nhiêu lần. Số kia đếm xem ở bên cạnh đó peroxide tự phân huỷ bao nhiêu lần, không cần permanganate nào giúp.

::: derivation der:bal-permanganate (Mọi phương trình của bình tím)
Gọi $s$ là số $\ce{K2SO4}$ và $h$ là số $\ce{H2O2}$ đi vào. Ta lần theo từng nguyên tố, mỗi nguyên tố chỉ cần một dòng.

Potassium: mỗi $\ce{K2SO4}$ cần hai $\ce{KMnO4}$, vậy có $2s$ phân tử ấy đi vào. Manganese: chúng cho $2s$ $\ce{MnSO4}$. Lưu huỳnh: các sản phẩm chứa $s + 2s = 3s$ nguyên tử lưu huỳnh, vậy có $3s$ $\ce{H2SO4}$ đi vào.

Hydrogen: $2h$ nguyên tử đến cùng peroxide và $6s$ đến cùng acid. Nước lấy từng đôi một, nên có $h + 3s$ $\ce{H2O}$.

Oxygen: $8s$ nguyên tử đến cùng permanganate, $2h$ cùng peroxide, $12s$ cùng acid. Các sulfate lấy $4s + 8s$ và nước lấy $h + 3s$. Phần còn lại là khí:
$$ 8s + 2h + 12s - 12s - (h + 3s) = 5s + h. $$
Hai nguyên tử làm nên một $\ce{O2}$, vậy có $\tfrac12(5s + h)$ phân tử. Cả cột, theo thứ tự của bảng trừ, là
$$ \nu = s\,(-2,\ 0,\ -3,\ 1,\ 2,\ \tfrac52,\ 3) + h\,(0,\ -1,\ 0,\ 0,\ 0,\ \tfrac12,\ 1). $$ {#eq:bal-permanganate}
Với $s = 1$ và $h = 1, 3, 5, 7$, bạn được bốn phương trình ở đầu chương. Mọi phương trình cân bằng khác đều có $s$ và $h$ của riêng mình.
:::

@eq:bal-permanganate có hai phần, và mỗi phần là một phản ứng. Phần thứ hai là peroxide tự phân huỷ. Phần thứ nhất không có peroxide: permanganate và acid làm ra oxygen từ các nguyên tử của permanganate. Cái bảng cho phép pha trộn hai phần theo bất kì tỉ lệ nào. Trong bình thì tỉ lệ là bao nhiêu?

## Đi theo các electron {#sec:bal-electrons}

Ở đây hoá học phải nói một điều không có trong bảng. Chỉ cần biết hai điều là đủ.

Thứ nhất: khí oxygen sinh ra từ peroxide, không từ chất nào khác. Phân tử $\ce{H2O2}$ có sẵn hai nguyên tử oxygen liên kết với nhau. Nó cho đi hai hydrogen, và phần còn lại là $\ce{O2}$. Thứ hai: manganese từ $\ce{MnO4-}$ trở thành $\ce{Mn^2+}$, còn bốn nguyên tử oxygen đi vào nước.

Vậy ta có thể viết hai nửa phản ứng, mỗi điều một nửa. Nửa phản ứng có electron, và electron xếp vào bảng của ta chẳng khó gì. Nó là một hạt không có nguyên tử nào và có điện tích $-1$.

::: derivation der:bal-electrons (Năm electron và hai electron)
Hãy lập bảng cho manganese, có thêm một cột cho electron, $\ce{e-}$:

| | $\ce{MnO4-}$ | $\ce{H+}$ | $\ce{e-}$ | $\ce{Mn^2+}$ | $\ce{H2O}$ |
| --- | --- | --- | --- | --- | --- |
| Mn | 1 | 0 | 0 | 1 | 0 |
| O | 4 | 0 | 0 | 0 | 1 |
| H | 0 | 1 | 0 | 0 | 2 |
| điện tích | −1 | 1 | −1 | 2 | 0 |

Năm chất, bốn hàng, và không hàng nào là tổng của các hàng khác. Có một số tự do. Một $\ce{MnO4-}$ cho một $\ce{Mn^2+}$, và bốn nguyên tử oxygen của nó cho bốn $\ce{H2O}$. Bốn phân tử nước ấy cần tám $\ce{H+}$. Cuối cùng là điện tích. Giả sử có $x$ electron đi vào. Khi đó
$$ -1 + 8 - x = 2, \qquad x = 5. $$
Nửa phản ứng của peroxide ngắn hơn. Một $\ce{H2O2}$ cho một $\ce{O2}$ và hai $\ce{H+}$. Vế trái không có điện tích, nên vế phải cần hai electron:
$$ \ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}, \qquad \ce{H2O2 -> O2 + 2H+ + 2e-}. $$
Khi xong, không có electron nào nằm lại trong bình. Peroxide cho bao nhiêu thì manganese phải nhận bấy nhiêu. Với $a$ lần nửa thứ nhất và $b$ lần nửa thứ hai, $5a = 2b$. Bộ số nguyên nhỏ nhất là $a = 2$ và $b = 5$: có mười electron chuyển sang.
:::

::: figure fig:bal-electron-count {fig=f1-03-electron-count width=1}
Năm phân tử peroxide cho mỗi phân tử hai electron. Hai ion permanganate nhận mỗi ion năm. Cho mười và nhận mười.
:::

::: lean der:bal-electrons
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng không còn electron nào thừa đúng khi nửa phản ứng thứ nhất chạy $2m$ lần và nửa thứ hai chạy $5m$ lần, với $m$ là một số nguyên. Vậy hai và năm là bộ số nhỏ nhất. Nó cũng đã kiểm tra rằng @eq:bal-permanganate chứa mọi phương trình cân bằng của bình tím. Hai nửa phản ứng được đưa vào nguyên như đã có. Việc khí oxygen đến từ peroxide là hoá học, và không chứng minh nào chỉ ra được điều đó.
:::

Vậy hai permanganate dùng hết năm peroxide. Hãy cộng hai nửa phản ứng, hai lần nửa thứ nhất và năm lần nửa thứ hai. Các electron giản ước hết, và mười trong mười sáu $\ce{H+}$ cũng thế:

$$ \ce{2MnO4- + 5H2O2 + 6H+ -> 2Mn^2+ + 5O2 + 8H2O} $$ {#eq:bal-violet}

Đây là phương trình thứ ba trong bốn phương trình, đã bỏ potassium và sulfate ra, vì chúng ở lại trong nước như cũ. Nhiều sách cân bằng nó bằng hai nửa phản ứng này [@purdue2013]. Bây giờ bạn biết các nửa phản ứng đem lại điều gì. Chúng không phải là một cách khác để đếm vẫn những nguyên tử ấy. Chúng đem lại một dữ kiện, và dữ kiện ấy nói về tự nhiên chứ không nói về các con số: khí oxygen từ đâu mà ra.

::: pitfall pit:bal-ghost-electrons (Các nửa phản ứng đã chứng minh được điều đó chưa?)
Chưa. Chính ta đã đưa vào điều rằng $\ce{O2}$ sinh ra từ $\ce{H2O2}$. Ai nghĩ rằng một phần khí đến từ permanganate thì sẽ viết những nửa phản ứng khác và được một phương trình khác, mà electron của họ cũng khớp. Toán học cho thấy từ một ý tưởng thì suy ra được gì. Nó không cho thấy ý tưởng ấy đúng.
:::

## Hỏi cái bình {#sec:bal-titration}

Vậy hãy thử. Bốn phương trình nói khác nhau về một điều đo được: một lượng peroxide cho trước dùng hết bao nhiêu permanganate. Màu tím giúp ta. Chừng nào trong bình còn peroxide, giọt permanganate nào rơi vào cũng mất màu. Giọt đầu tiên giữ được màu hồng báo cho ta biết đã xong. Đó là một phép chuẩn độ.

::: example ex:bal-titration (Bốn phương trình, bốn số chỉ của burette)
Đây là một bài tính trên giấy về công việc trong phòng thí nghiệm. Một bình có \qty{10.0}{mL} dung dịch hydrogen peroxide \qty{0.100}{mol/L}, và sulfuric acid lấy dư. Burette chứa permanganate \qty{0.0200}{mol/L}. Phải cho vào bao nhiêu permanganate thì màu hồng ở lại?

Trong bình có $10{,}0 \times 0{,}100 = \qty{1.00}{mmol}$ peroxide. Nếu $k$ peroxide đi với hai permanganate thì burette phải cho $2/k$ mmol. Thể tích là
$$ V = \frac{2/k\ \text{mmol}}{\qty{0.0200}{mmol/mL}} = \frac{100}{k}\ \text{mL}. $$

| Phương trình | $k$ | Permanganate, mL |
| --- | --- | --- |
| thứ nhất | 1 | 100 |
| thứ hai | 3 | 33,3 |
| thứ ba | 5 | 20,0 |
| thứ tư | 7 | 14,3 |

Các số chỉ cách nhau nhiều mililít, mà burette thì đọc được đến vài phần trăm mililít. Một lần chuẩn độ là đủ để phân biệt bốn phương trình (@fig:bal-titration-choice).
:::

::: figure fig:bal-titration-choice {fig=f1-03-titration-choice width=1}
Điều mà mỗi phương trình trong bốn phương trình nói về burette. Các lượng lấy theo ví dụ. Các phòng thí nghiệm dùng phương trình thứ ba, năm peroxide cho hai permanganate.
:::

Các phòng thí nghiệm vẫn đo hydrogen peroxide thường ngày bằng cách này, với tỉ lệ năm trên hai. Nếu phương trình thứ nhất mới là phương trình thật thì mọi kết quả như thế đều sai năm lần, và hẳn đã có người nhận ra.

Một cái bình thật cũng có thể cho một con số nằm giữa các điểm. Một ít peroxide có thể tự phân huỷ, chẳng hạn vì bụi hay vì một vết sắt. Khi đó peroxide hao nhiều hơn năm trên hai, và tỉ lệ đo được là 5,1 hay 5,3. Cái bảng cũng cho phép điều này. Số tự do thứ hai là để dành cho việc ấy.

Bây giờ ta vẽ được cả hai số tự do cùng một lúc. Trong @fig:bal-plane, mỗi điểm là một phương trình cân bằng. Trục ngang cho biết có bao nhiêu permanganate đi vào, trục đứng cho biết bao nhiêu peroxide. Cái bảng cho phép mọi điểm. Burette đo một tỉ lệ, năm trên hai, và một tỉ lệ là một đường thẳng qua gốc. Vậy thí nghiệm chọn ra một đường thẳng trong mặt phẳng. Viết ra điểm nào trên đường ấy thì lại là chuyện sở thích, và bộ số nguyên nhỏ nhất là hai và năm.

::: figure fig:bal-plane {fig=f1-03-plane-of-answers width=1 interactive=plane-of-answers}
Các phương trình cân bằng của bình tím. Các điểm rỗng có nửa phân tử $\ce{O2}$. Trên đường xanh lục, mỗi $\ce{O2}$ đều từ một $\ce{H2O2}$ mà ra. Bốn phương trình ở đầu chương được đánh dấu, và chỉ phương trình thứ ba nằm trên đường ấy.
:::

## Phản ứng cộng được với nhau {#sec:bal-hess}

Nếu các cột cộng được với nhau thì mọi thứ thuộc về một cột cũng cộng được. Nhiệt của một phản ứng là một thứ như thế.

::: example ex:bal-hess (Một lượng nhiệt không ai đo trực tiếp được)
Carbon cháy thành carbon monoxide. Mỗi mol carbon toả ra bao nhiêu nhiệt? Khi đo, bao giờ cũng có một ít $\ce{CO2}$ sinh ra cùng. Nhưng có hai lượng nhiệt khác dễ đo, mỗi lượng tính cho một mol chất cháy:
$$ \ce{C + O2 -> CO2}, \quad \qty{-393.5}{kJ/mol}; \qquad \ce{2CO + O2 -> 2CO2}, \quad \qty{-283.0}{kJ/mol}. $$
Hãy viết các cột cho một mol, theo thứ tự $\ce{C}$, $\ce{O2}$, $\ce{CO}$, $\ce{CO2}$. Carbon cháy là $(-1, -1, 0, 1)$. $\ce{CO}$ cháy là $(0, -\tfrac12, -1, 1)$. Trừ đi:
$$ (-1, -1, 0, 1) - (0, -\tfrac12, -1, 1) = (-1, -\tfrac12, 1, 0). $$
Đó là phản ứng ta muốn: một C và nửa $\ce{O2}$ cho một $\ce{CO}$, tất cả đều tính theo mol. $\ce{CO2}$ ở giữa đã giản ước. Vậy hãy trừ các lượng nhiệt cũng như thế: $-393{,}5 - (-283{,}0) = \qty{-110.5}{kJ/mol}$ (@fig:bal-heat-steps).
:::

::: figure fig:bal-heat-steps {fig=f1-03-heat-steps width=1}
Từ carbon đến carbon dioxide bằng một mũi tên hay bằng hai. Cả hai đường kết thúc ở cùng một mức, nên mũi tên không ai đo trực tiếp được là hiệu của hai mũi tên kia.
:::

::: figure fig:bal-adding-reactions {fig=f1-03-adding-reactions width=1}
Các cột được cộng theo từng hàng, và nhiệt cũng cộng theo. Đỏ: phần giản ước.
:::

Đây là định luật Hess, và Tập P2 có một mục nói về nó (@sec:hess). Theo ngôn ngữ của chương này, định luật chỉ là một câu: phản ứng là các cột, mà cột thì nhân được và cộng được.

::: check chk:bal-iron
<!-- chb:allow Q003 the friend's equation has a wrong charge, and the reader looks for it -->
Ion iron(II) trong acid cũng làm permanganate mất màu. Các hạt là $\ce{Fe^2+}$, $\ce{MnO4-}$, $\ce{H+}$, $\ce{Fe^3+}$, $\ce{Mn^2+}$ và $\ce{H2O}$. Một người bạn viết $\ce{Fe^2+ + MnO4- + 8H+ -> Fe^3+ + Mn^2+ + 4H2O}$. Các nguyên tử có khớp không? Điện tích thì sao? Hãy tìm các số đúng nhờ năm electron, và cho biết ở đây có cần thí nghiệm lựa chọn không.
:::
