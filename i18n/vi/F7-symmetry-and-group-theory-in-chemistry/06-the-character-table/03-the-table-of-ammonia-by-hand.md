---
title: Tự tay lập bảng của ammonia
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/03-the-table-of-ammonia-by-hand.md
source_hash: 4bb20c7a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một tờ giấy và kẻ một cái bảng trống. Viết $E$, $2C_3$ và $3\sigma_\mathrm{v}$ lên đầu các cột. Để ngỏ số hàng, vì bạn chưa biết có bao nhiêu hàng. Bây giờ lại che trang sách của @fig:chr-opening. Bạn có bốn dụng cụ, và ba trong số đó bạn đã biết rồi.

## Bốn dụng cụ {#sec:chr-four-tools}

::: example ex:chr-table-of-c3v (Lập bảng, từng hàng một)
*Dụng cụ 1: số một và các dấu.* "Không có gì thay đổi" lúc nào cũng là một cách xử sự có thể có. Vậy hàng thứ nhất là 1; 1; 1. Rồi hãy tìm một dấu biết nhân với nhau như các phép. Dấu của thể tích là một dấu như thế: phép quay giữ nguyên bàn tay phải, phép gương thì không. Nó cho 1; 1; −1. Còn dấu nào nữa không? Ở Chương 4, một phép quay là tích của hai phép gương, và cả ba phép gương nằm trong một lớp. Vậy chúng có cùng một dấu, và hai dấu giống nhau nhân lại thành dấu cộng. Không có hàng dấu thứ ba.

*Dụng cụ 2: hỏi $x$, $y$ và $z$.* Mũi tên $z$ lại cho hàng toàn số 1. Hai mũi tên $x$ và $y$ cho 2; −1; 0, và cặp này không cắt được (@sec:mtx-cut). Ta có một hàng mới.

*Dụng cụ 3: một hàng nhân với một hàng dấu lại là một hàng.* Nhân 2; −1; 0 với 1; 1; −1, từng ô một. Bạn được 2; −1; 0. Trong bảng này, dụng cụ ấy không mang lại gì mới. Trong những bảng lớn hơn, nó đỡ cho bạn một nửa công việc.

*Dụng cụ 4: cái còn thiếu.* Có thiếu hàng nào không? Ở đây, bình phương của các số đứng đầu sẽ giúp ta. Chúng phải cộng lại bằng số phép: $1^2 + 1^2 + 2^2 = 6$. Số sáu đã đầy, và bảng đã đủ.
:::

::: figure fig:chr-grow {fig=f7-06-first-row-second-row width=1}
Cái bảng lớn dần. Hai hàng đầu chỉ cần 1 và −1. Các dấu hỏi dành cho hàng đến từ $x$ và $y$.
:::

::: figure fig:chr-third {fig=f7-06-third-row-from-xy width=1}
Hàng thứ ba lấy từ các ma trận của Chương 5: mỗi lớp một phép, và tổng đường chéo của nó.
:::

Hãy nhấc tay ra. Chín con số của cuốn sách là của bạn: 1; 1; 1, rồi 1; 1; −1, rồi 2; −1; 0. Người làm hoá học gọi ba hàng này là $\mathrm{A_1}$, $\mathrm{A_2}$ và $\mathrm{E}$. Các chữ cái được giải thích ở @sec:chr-names. Hãy cẩn thận với hàng thứ ba. *Hàng* $\mathrm{E}$ viết chữ đứng, còn *phép* $E$ viết chữ nghiêng. Hai thứ không liên quan gì đến nhau, và thật tiếc là chúng dùng chung chữ này. Ta sẽ viết "hàng $\mathrm{E}$" và "phép $E$".

Trong ví dụ này có hai điều mới chỉ nói ra mà chưa chứng tỏ: quy tắc về các bình phương ở dụng cụ 4, và việc không còn hàng nào nữa. Ta sẽ đến với cả hai. Trước hết là một phép thử, vì cái bảng tự tay làm ra có thể có chỗ lỡ tay.

## Vuông góc, thử bằng tay {#sec:chr-right-angles}

Hai mũi tên vuông góc với nhau khi tích vô hướng của chúng bằng không. Một hàng của bảng là một dãy số, mà mũi tên cũng vậy. Hãy lấy tích vô hướng của hai hàng, *tính trên các phép*. Các lớp có 1, 2 và 3 phép, vậy những số này đứng ở phía trước.

$$ \mathrm{A_1} \text{ với } \mathrm{A_2}: \quad 1\cdot(1)(1) + 2\cdot(1)(1) + 3\cdot(1)(-1) = 1 + 2 - 3 = 0 $$
$$ \mathrm{A_1} \text{ với } \mathrm{E}: \quad 1\cdot(1)(2) + 2\cdot(1)(-1) + 3\cdot(1)(0) = 2 - 2 + 0 = 0 $$
$$ \mathrm{A_2} \text{ với } \mathrm{E}: \quad 1\cdot(1)(2) + 2\cdot(1)(-1) + 3\cdot(-1)(0) = 2 - 2 + 0 = 0 $$

Cả ba đều bằng không. Các hàng vuông góc với nhau từng đôi một. Bây giờ hãy lấy mỗi hàng với chính nó, và bạn được bình phương độ dài của nó:

$$ \mathrm{A_1}: \ 1 + 2 + 3 = 6, \qquad \mathrm{A_2}: \ 1 + 2 + 3 = 6, \qquad \mathrm{E}: \ 1\cdot 4 + 2\cdot 1 + 3\cdot 0 = 6 . $$

Lần nào cũng là sáu, đúng bằng số phép.

::: figure fig:chr-sums {fig=f7-06-right-angle-sums width=1}
Sáu tổng của bảng ammonia. Hãy tự tính chúng một lần bằng bút chì của bạn.
:::

::: proposition prop:chr-right-angles (Các hàng vuông góc với nhau) {lean="none: ở đây chỉ kiểm tra cho một bảng; phần chứng minh ở trang không bắt buộc"}
Lấy tổng trên mọi phép của tích hai đặc biểu. Với hai hàng khác nhau, tổng này bằng không. Với một hàng và chính nó, tổng này là $h$, số phép. Điều này đúng cho mười lăm bảng của tập sách này. Một ít nhóm, chẳng hạn $\mathrm{C_3}$ chỉ gồm các phép quay, cần số phức mới được như vậy (@sec:chr-optional).
:::

*Điều này đã kiểm tra cho bảng của ammonia.* Kiểm tra một bảng chưa phải là chứng minh cho những nhóm khác. Nói "vậy thì lúc nào cũng thế" rồi đi tiếp thì dễ lắm. Chúng tôi không nói thế. Phần chứng minh nằm ở trang không bắt buộc, @sec:chr-optional, và trang ấy cũng cho biết số phức có vai trò gì ở đây. Muốn đọc nó, bạn cần bổ đề về trung bình, còn phần sau của tập sách thì không cần đến chứng minh ấy. Trong phần còn lại của tập, mỗi khi lập một bảng mới, ta sẽ kiểm tra nó theo đúng cách này.

::: figure fig:chr-arrows {fig=f7-06-rows-as-arrows width=1 interactive=rows-as-arrows}
Ba hàng vẽ thành ba mũi tên trong không gian. Mỗi lớp là một trục. Dọc theo trục ấy, mũi tên đi một đoạn bằng đặc biểu nhân căn bậc hai của cỡ lớp, và như thế cỡ của các lớp đã được tính vào. Mũi tên nào cũng dài $\sqrt6$.
:::

Phép thử này dùng để làm gì? Nó tìm ra lỗi. Hãy đổi một số trong bảng, chẳng hạn đổi số 0 thành 1, và một trong các tổng không còn bằng không nữa. Hai lỗi cùng lúc có thể che cho nhau, nhưng một lỗi thì không trốn được. Chỉ nửa phút là bắt được một lỗi in trong sách.

## Có thiếu hàng nào không? {#sec:chr-no-more}

Hãy nhìn @fig:chr-arrows. Không gian có ba trục vì ammonia có ba lớp. Trong đó có ba mũi tên vuông góc với nhau. Bạn sẽ đặt mũi tên thứ tư vào đâu, để nó vuông góc với cả ba? Không còn chỗ nào. Vậy hễ quy tắc vuông góc đúng, thì *một cái bảng không thể có nhiều hàng hơn số lớp*.

::: figure fig:chr-no-fourth {fig=f7-06-no-fourth-row width=1}
Góc phòng có ba cạnh vuông góc với nhau. Không còn hướng nào cho cái que thứ tư.
:::

Có thể ít hơn không? Không. Bảng nào cũng có số hàng bằng số cột. Điều này ta chỉ nêu ra. Nó đúng cho mọi nhóm hữu hạn, nếu cho phép các hàng dùng số phức. Phần chứng minh nằm ở Math 3.0 (math3:A8), và chương trình của chúng tôi đã kiểm tra điều này cho mười lăm bảng của tập sách.

Quy tắc thứ hai nói về cột thứ nhất. Với phép $E$, tổng đường chéo là số hướng của hàng ấy: 1, 1 và 2 với ammonia.

::: proposition prop:chr-squares-add-to-h (Các bình phương cộng lại bằng số phép) {lean="none: nêu ra; đã kiểm tra cho mười lăm bảng"}
Một cái bảng có số hàng bằng số lớp. Bình phương các số ở cột thứ nhất của nó cộng lại bằng $h$. Điều này cũng đúng cho mười lăm bảng của tập sách này, và với những nhóm như $\mathrm{C_3}$ thì chỉ đúng khi dùng số phức.
:::

*Điều này được nêu ra và kiểm tra, chưa được chứng minh.* Dù vậy nó vẫn là một dụng cụ mạnh. Bạn biết số phép và số lớp, vậy là bạn biết cột thứ nhất trước khi bắt đầu. Bốn lớp và bốn phép, như ở nước? Bốn bình phương cộng lại bằng bốn thì chỉ có thể là 1, 1, 1 và 1.

::: figure fig:chr-six {fig=f7-06-six-is-one-one-four width=0.85}
Sáu phép, ba hàng: một khung sáu ô chứa vừa một hình vuông một ô, thêm một hình một ô nữa, và một hình vuông bốn ô.
:::

## Ba mươi sáu chỗ {#sec:chr-thirty-six}

Tổng đường chéo vứt đi nhiều con số. Với mỗi phép, cặp mũi tên có bốn số, mà ta chỉ giữ tổng của hai số. Những số kia làm gì? Hãy nhìn tất cả.

::: example ex:chr-all-thirty-six (Sáu dãy, mỗi dãy sáu số)
*Các dãy.* Lấy các ma trận của $x$ và $y$ ở @fig:mtx-ammonia-six. Đi qua sáu phép, mỗi lần chép ra số ở phía trên bên trái. Đó là dãy "11", tức hàng thứ nhất và cột thứ nhất. Làm như vậy với ba chỗ còn lại. Thêm dãy toàn số 1 và dãy các dấu. Bạn có sáu dãy, mỗi dãy sáu số.

*Một đôi, tính bằng tay.* Lấy "11" và "22":
$$ (1)(1) + (-\tfrac12)(-\tfrac12) + (-\tfrac12)(-\tfrac12) + (1)(-1) + (-\tfrac12)(\tfrac12) + (-\tfrac12)(\tfrac12) = 1 + \tfrac14 + \tfrac14 - 1 - \tfrac14 - \tfrac14 = 0 . $$

*Còn độ dài.* "11" với chính nó: $1 + \tfrac14 + \tfrac14 + 1 + \tfrac14 + \tfrac14 = 3$. Đó là $6/2$, số phép chia cho số hướng.

*Mọi đôi.* Chương trình đã tính cả mười lăm đôi và sáu độ dài. Đôi nào cũng cho số không. Hai dãy có một hướng có bình phương độ dài là $6$, còn bốn dãy của cặp mũi tên thì có 3.
:::

::: figure fig:chr-places {fig=f7-06-thirty-six-places width=1}
Sáu phép, sáu dãy, ba mươi sáu số. Hai dãy bất kì vuông góc với nhau.
:::

Sáu dãy vuông góc trong một không gian của sáu phép: không gian này cũng đầy rồi. Và ở đây bạn thấy các bình phương từ đâu ra. Một hàng có hai hướng mang đến $2 \times 2$ dãy, một hàng có một hướng mang đến một dãy. $1 + 1 + 4 = 6$.

Sách gọi điều này là *định lí trực giao lớn*. *Chúng ta chỉ mới kiểm tra nó cho ammonia.* Bước đi đến mọi nhóm cũng nằm ở trang không bắt buộc.

::: figure fig:chr-marks {fig=f7-06-proved-or-checked width=1}
Những gì chương này chứng minh, những gì nó kiểm tra, và những gì nó chỉ nêu ra.
:::

## Ai đã tìm ra các con số {#sec:chr-frobenius}

Các con số này được tìm ra ở Berlin năm 1896, và không phải vì các phân tử. Georg Frobenius nghiên cứu các nhóm vì chính các nhóm. Trong bức thư gửi Richard Dedekind ngày 26 tháng 4 năm 1896, ông cho biết đặc biểu của vài nhóm gồm những phép đổi chỗ [@mactutorfrobenius2026]. Một trong số đó là nhóm gồm cả 24 cách đổi chỗ bốn vật. Nó có cùng bảng các phép với methane, vì các phép của methane đổi chỗ bốn nguyên tử hydrogen. Vậy là bảng của methane đã nằm trên giấy trước khi có ai hỏi đến.

Ngày 16 tháng 7 năm 1896, bài viết của ông về đặc biểu được trình bày ở Viện Hàn lâm tại Berlin. Bài ấy không nói gì đến biểu diễn, tức là những bộ ma trận ở @def:mtx-representation. Mãi đến năm sau, ông mới chỉ ra rằng các số của mình là tổng đường chéo của chúng [@mactutorfrobenius2026]. Con đường của chương này, trước hết là ma trận rồi mới đến các tổng, là con đường dễ hơn mà ông không có.

::: misconception mis:chr-by-heart (Bảng đặc biểu phải học thuộc lòng)
**Ý nghĩ ấy:** "Ammonia chín số, bát diện một trăm số. Tôi chẳng bao giờ nhớ nổi."

**Sự thật:** Không ai phải nhớ. Những bảng nhỏ thì bạn lập được trong vài phút, còn những bảng lớn thì bạn biết chúng in ở đâu. Cái nên nhớ là bốn dụng cụ ở @sec:chr-four-tools và phép thử ở @sec:chr-right-angles. Có chúng, bạn còn nói được *vì sao* một con số đứng ở chỗ của nó.

Chúng tôi không biết nghiên cứu nào đã đếm xem bao nhiêu người học làm như vậy. Đó là lỗi mà một trang sách in sẵn hay dẫn ta tới.
:::

::: figure fig:chr-error-heart {fig=f7-06-error-characters-by-heart width=1}
Hai cách để biết một cái bảng: một tờ giấy đầy số, hoặc bốn dụng cụ và một cây bút chì.
:::

::: figure fig:chr-missing {fig=f7-06-check-missing-number width=0.85}
Cho phần tự kiểm tra: bảng của một nhóm khác cũng có sáu phép. Một con số bị che.
:::

::: check chk:chr-by-hand
1. Tìm con số bị che trong @fig:chr-missing. Tổng nào cho bạn biết nó? Hãy thử lại bằng một tổng thứ hai.
2. Trong bảng của ammonia, có người đã viết 2; 1; 0 cho hàng $\mathrm{E}$. Những tổng nào không còn đúng?
3. Một nhóm có tám phép trong năm lớp. Cột thứ nhất của bảng gồm những số nào?
4. Câu nào sau đây được chứng minh trong chương này cho mọi nhóm? (a) Mỗi phép đều để yên trung bình của mọi phép. (b) Có bao nhiêu lớp thì có bấy nhiêu hàng. (c) Các hàng của ammonia vuông góc với nhau.
:::
