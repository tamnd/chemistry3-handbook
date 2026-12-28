---
title: Bằng 0, trừ khi
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/01-zero-unless.md
source_hash: bd723283
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi nói về ánh sáng, ta hãy đẩy xích đu cho một em bé. Bài toán gần như là một, mà ở đây bạn cảm được câu trả lời ngay trong cánh tay mình.

## Một cú đẩy không được gì {#sec:see-push}

Bạn đứng sau xích đu. Mỗi lần em bé đi ra xa bạn, bạn đẩy. Xích đu lên cao dần. Bây giờ hãy làm sai đi. Vẫn đẩy mạnh như thế, nhưng đẩy suốt cả thời gian, cả lúc đi lẫn lúc về. Khi xích đu đi ra xa, cú đẩy cho nó một chút. Khi nó quay về, cũng cú đẩy ấy lấy lại đúng phần đó. Sau trọn một lần đu, tổng bằng 0 (@fig:see-push).

::: figure fig:see-push {fig=f7-09-push-with-and-against width=1}
Hai cách đẩy xích đu. Bên dưới mỗi cách là những gì xích đu được thêm ở từng đoạn đường: dấu cộng ở nơi lực đẩy và đường đi cùng chiều, dấu trừ ở nơi chúng ngược chiều.
:::

Cách đẩy thứ hai không yếu. Nó mạnh đúng bằng cách thứ nhất. Cái làm cho tổng bằng 0 là sự *ghép đôi*. Với mỗi đoạn đường có dấu cộng, lại có một đoạn khác dài bằng nó mang dấu trừ. Bạn không cần biết mình đẩy mạnh bao nhiêu hay em bé nặng bao nhiêu. Bạn chỉ cần tìm ra bạn ghép đôi của từng đoạn.

Cả bí quyết của chương này chỉ có thế. Muốn tìm bạn ghép đôi thì không có gì giỏi hơn các phép của một phân tử.

## Dấu cộng nào cũng có dấu trừ của nó {#sec:see-plus-minus}

Đặt lên bàn một hình vuông có điểm giữa ở 0, các cạnh chạy từ −1 đến 1. Cho mỗi điểm của hình vuông một con số, chẳng hạn $x$ của nó. Các điểm bên phải có số dương, các điểm bên trái có số âm. Bây giờ cộng con số của mọi điểm lại, mỗi số nhân với mẩu diện tích nhỏ của điểm ấy. Tổng này là một tích phân như ở Tập F1 (@def:are-integral), chỉ khác là lấy trên một diện tích thay cho một đoạn thẳng.

Nó bằng bao nhiêu? Hãy dùng cái gương đổi trái với phải. Nó đưa mỗi điểm đến một bạn ghép đôi có cùng con số nhưng trái dấu. Vậy hai điểm ấy triệt tiêu nhau. Và vì điểm nào cũng có một bạn như thế nên tất cả triệt tiêu. Tích phân bằng 0.

::: figure fig:see-partners {fig=f7-09-plus-has-its-minus width=1}
Bốn kiểu trên một hình vuông: màu cam là cộng, màu xanh dương là trừ. Với ba kiểu, có một phép của hình vuông đưa mỗi dấu cộng đến một dấu trừ. Với kiểu thứ tư, không phép nào làm được.
:::

Hãy nhìn các kiểu khác trong @fig:see-partners. Kiểu $xy$ có hai góc mang dấu cộng và hai góc mang dấu trừ, và cái gương giữa trái và phải đổi chỗ chúng cho nhau. Tổng lại bằng 0. Với $x^2 - y^2$ thì gương này không giúp được gì. Nó đưa dấu cộng đến dấu cộng. Nhưng hình vuông còn có những phép khác. Quay nó 90° thì $x^2$ chuyển thành $y^2$. Cả kiểu đổi dấu. Bằng 0! Một phép tốt là đủ. Các phép khác không tìm được gì thì cũng không sao.

Kiểu cuối cùng là $x^2$. Nó dương ở gần như mọi nơi, và ở đây không phép nào giúp được. Tổng không bằng 0.

Một đường cong trên một trục cho thấy cùng điều ấy theo cách của Tập F1 (@fig:see-area). Đường lẻ có phần nằm dưới trục bằng đúng phần nằm trên.

::: figure fig:see-area {fig=f7-09-integral-as-an-area width=1}
Một đường lẻ và một đường chẵn. Cái gương ở 0 đưa các diện tích của đường thứ nhất đến những diện tích trái dấu.
:::

## Một câu {#sec:see-one-sentence}

Có phải lần nào cũng thử hết các phép để tìm một phép tốt không? Không. Bảng đặc biểu đã làm việc ấy rồi. Hãy lấy một kiểu và hỏi nó gồm những gì, như bạn đã làm với các mũi tên trên nguyên tử. Nếu nó đổi dấu ở một phép nào đó, hoặc nếu nó thuộc một cặp mà các phép trộn với nhau, thì nó thuộc một hàng khác hàng toàn số 1. Trong hàng toàn số 1, mọi đặc biểu đều bằng 1. Đó là hàng của những thứ không bị phép nào làm thay đổi.

::: proposition prop:see-zero-unless (Tích phân bằng 0)
**Tích phân bằng 0, trừ khi tích dưới dấu tích phân chứa hàng không bị phép nào làm thay đổi.** **Nếu tích có chứa hàng ấy thì đối xứng không nói gì về độ lớn.**

Tích phân phải lấy trên một vùng mà mọi phép đều đưa về chính nó, như toàn bộ không gian, hoặc hình vuông của mục này. Đây là **quy tắc tích phân bằng 0**.
:::

::: lean prop:see-zero-unless
**Máy tính đã kiểm tra điều này.** Lean kiểm tra câu thứ nhất cho mọi nhóm hữu hạn. Lấy tích ấy và mọi ảnh của nó qua các phép. Nếu số 0 là hàm duy nhất làm được từ chúng mà không phép nào làm thay đổi, thì tích phân của tích ấy bằng 0. Còn điều này được đưa vào như một giả thiết: tích phân của một hàm và của ảnh của nó có cùng giá trị. Chính vì thế mà vùng lấy tích phân phải được đưa về chính nó.
:::

Câu ấy từ đâu ra? Gọi $I$ là tích phân của một kiểu $f$. Hãy làm một phép với kiểu ấy. Vùng lấy tích phân nằm khít lên chính nó, nên không mất gì và không thêm gì, và tích phân vẫn là $I$. Điều này đúng cho từng phép trong $h$ phép. Vậy hãy cộng cả $h$ kiểu đã được đưa đi, rồi chia cho $h$. Tích phân của *kiểu trung bình* này cũng là $I$. Nhưng kiểu trung bình không thay đổi với phép nào, vì làm thêm một phép nữa thì chỉ đổi thứ tự của tổng. Nó là phần của $f$ nằm trong hàng toàn số 1. Nếu $f$ không có phần ấy thì kiểu trung bình bằng 0 ở mọi điểm, và tích phân cũng thế.

Hãy thử với $x^2$. Hình vuông có tám phép trong mặt phẳng của nó. Bốn phép để yên $x^2$, và bốn phép biến nó thành $y^2$. Kiểu trung bình là $\tfrac12(x^2 + y^2)$. Trong đó không có gì triệt tiêu được, nhưng ta chưa tính độ lớn của nó. Ta chỉ biết là cửa đang mở.

::: example ex:see-six-integrals (Sáu tích phân trên một hình vuông)
*Câu hỏi.* Hình vuông chạy từ −1 đến 1 theo cả hai hướng. Trong các tích phân của $x$, $xy$, $x^2 - y^2$, $x^2$, $x^2y^2$ và $xy\,(x^2 - y^2)$, những tích phân nào phải bằng 0?

*Tìm một phép làm đổi dấu.*

| Kiểu | Phép tìm được bạn ghép đôi | Tích phân |
| ------------------ | --------------------------------- | ---------------- |
| $x$ | gương giữa trái và phải | bằng 0 |
| $xy$ | cũng gương ấy | bằng 0 |
| $x^2 - y^2$ | phép quay 90° | bằng 0 |
| $x^2$ | không có, nó chứa $\tfrac12(x^2 + y^2)$ | để ngỏ |
| $x^2y^2$ | không có, không phép nào làm nó thay đổi | để ngỏ |
| $xy\,(x^2 - y^2)$ | gương giữa trái và phải | bằng 0 |

: Sáu kiểu và các bạn ghép đôi của chúng.

*Bây giờ tính hai tích phân để ngỏ.* Theo $x$, diện tích dưới $x^2$ từ −1 đến 1 là $\tfrac23$, còn đường đi theo $y$ dài 2. Vậy $\int x^2 = \tfrac43$. Với $x^2y^2$ thì được $\tfrac23 \times \tfrac23 = \tfrac49$.

*Kiểm tra lại.* Một chương trình cộng bốn triệu hình vuông nhỏ: 1,33333 và 0,44444, còn bốn tích phân kia bằng 0 trong mười chữ số thập phân đầu tiên.

*Một cái bẫy.* Lấy kiểu $x^2 - \tfrac13$. Con số $\tfrac13$ không thay đổi với phép nào, nên kiểu này cũng chứa hàng toàn số 1, và cửa đang mở. Hãy tính: $\tfrac43 - \tfrac13 \times 4 = 0$. Rốt cuộc vẫn bằng 0! Nhưng không phép nào làm ra số 0 ấy. Chính ta đã chọn con số $\tfrac13$ để được như vậy. Cho hình vuông lớn hơn một chút thì tích phân không còn bằng 0. Số 0 do đối xứng thì vẫn là 0 khi bạn đổi kích thước.
:::

## Ba thứ dưới một dấu tích phân {#sec:see-three}

Chuyện này thì có liên quan gì đến ánh sáng? Khi ánh sáng làm rung một phân tử, có ba thứ gặp nhau. Một là trạng thái *lúc đầu* của phân tử. Hai là *cú đẩy* của ánh sáng. Ba là trạng thái *lúc cuối*. Cơ học lượng tử lấy tích của ba thứ ấy rồi lấy tích phân trên toàn bộ không gian:
$$ M = \int (\text{đầu}) \times (\text{đẩy}) \times (\text{cuối}) \; \mathrm{d}\tau . $$ {#eq:see-three}
Phần ánh sáng bị lấy đi tỉ lệ với $M^2$. Tập P5 cho biết vì sao. Ở đây ta chỉ cần cái khung. Nếu $M$ bằng 0 thì với cú đẩy này, ánh sáng không thể đưa phân tử từ trạng thái đầu này đến trạng thái cuối này.

Tích của ba thứ thuộc về tích của ba hàng, và các hàng được nhân theo từng cột, như ở câu 2 đầu chương. (Chương 7 làm việc này kĩ hơn, cho cả các cặp.) Vậy ta hỏi: tích của ba hàng có chứa hàng toàn số 1 không? @fig:see-product đi qua từng bước.

::: figure fig:see-product {fig=f7-09-product-of-three width=1}
Hàng của trạng thái đầu nhân với hàng của cú đẩy nhân với hàng của trạng thái cuối, cho nước. Khi mọi tích đều bằng 1 thì có hàng toàn số 1 ở đó, và cửa mở.
:::

Có một con đường ngắn. Nhân một hàng với chính nó theo từng cột, bạn được các bình phương. Không bình phương nào nhỏ hơn 0, nên tổng của chúng khác 0, và tích có chứa hàng toàn số 1. Nhân hai hàng *khác nhau* thì tổng trên mọi phép bằng 0, vì các hàng vuông góc với nhau (Chương 6). Khi đó trong tích không có hàng toàn số 1. Vậy với hai thừa số, quy tắc là: *tích phân bằng 0, trừ khi cả hai có cùng một hàng.* Với ba thừa số, hãy gộp hai thừa số lại trước.

Trong ba thứ ấy, gần như lúc nào cũng có một thứ đơn giản. Một phân tử ở yên thì ở trạng thái thấp nhất, và với một dao động thì trạng thái ấy là một quả chuông (@sec:vib-bell). Quả chuông cao nhất ở nơi các nguyên tử đứng đúng chỗ của mình, và nó thấp dần như nhau cho mỗi kiểu lệch và kiểu ngược lại. Không phép nào làm nó thay đổi. Nó thuộc hàng toàn số 1 và không làm gì với tích. Khi dao động đi lên một bước, trạng thái là quả chuông nhân với kiểu của dao động ấy, nên nó có hàng của dao động. Còn lại một quy tắc mà bạn có thể nhớ trong đầu: **hàng của cú đẩy phải là hàng của dao động.** Cả hai mục tiếp theo sống nhờ dòng này.

## Chữ không cứng, chữ có mềm {#sec:see-size}

Hãy đọc lại nửa sau của câu ấy. "Nếu tích có chứa hàng ấy thì đối xứng không nói gì về độ lớn." Rất dễ quên nó, vì nghe như một lời ghi thêm cho luật sư. Không phải vậy. Hãy nhìn @fig:see-how-large. Cả hai tích phân ở đó đều được phép khác 0. Một cái lớn. Cái kia nhỏ đến mức không dụng cụ nào tìm ra. Các hàng thì giống hệt nhau.

::: figure fig:see-how-large {fig=f7-09-zero-but-how-large width=1}
Hai tích mà đối xứng cho phép. Bên trái, hai quả chuông nằm chồng lên nhau. Bên phải, chúng ở xa nhau, và tích hầu như không còn gì.
:::

Vậy câu ấy cho hai loại câu trả lời khác nhau. "Bằng 0" là một câu trả lời cứng. Nó không cần độ lớn, không cần lò xo, không cần máy tính, và không phép tính nào tốt hơn làm thay đổi được nó, miễn là hình dạng đúng. "Đối xứng không bắt nó bằng 0" là một câu trả lời mềm. Nó nói: hãy đi mà xem.

::: figure fig:see-check-six {fig=f7-09-check-six-integrals width=1}
Cho phần tự kiểm tra: sáu kiểu trên một hình vuông. Với kiểu nào thì tổng chắc chắn bằng 0?
:::

::: check chk:see-zero
1. Trong @fig:see-check-six, với những kiểu nào thì tích phân phải bằng 0? Hãy nêu một phép cho mỗi kiểu ấy.
2. Trong sáu kiểu, có một kiểu mà phần cộng và phần trừ triệt tiêu nhau dù không phép nào đưa phần này đến phần kia. Đó là kiểu nào? Tổng sẽ ra sao khi bạn cho hình vuông lớn hơn?
3. Trong $\mathrm{C_{2v}}$, trạng thái đầu có hàng toàn số 1 và cú đẩy có hàng $\mathrm{B_1}$. Trạng thái cuối phải có hàng nào để tích phân không buộc phải bằng 0?
4. Có người nói: "Tích phân chứa hàng toàn số 1, nên ánh sáng sẽ bị lấy đi rất mạnh." Bạn trả lời thế nào?
:::
