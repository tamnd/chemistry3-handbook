---
title: Chỗ mà nó dừng lại
source: content/Q1-quantum-chemistry/12-huckel-theory/06-where-it-ends.md
source_hash: b078e4b6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mô hình gói gọn trong một tờ giấy thì đã bỏ đi nhiều thứ. Mục này lập danh sách, đưa một thứ trở lại, rồi chỉ ra điều gì vẫn đứng vững mà không cần đến con số nào.

## Những gì đã bỏ đi {#sec:huc-what-is-left-out}

@fig:huc-left-out có ba chỗ thiếu lớn.

*Lực đẩy giữa các electron.* Trong mô hình, hai electron ở cùng một nguyên tử không tốn gì cả. Bạn đã thấy cái giá: moment lưỡng cực của azulene lớn quá sáu lần, và $\beta$ từ ánh sáng không khớp với $\beta$ từ nhiệt. Chương 13 đưa lực đẩy vào.

*Cái khung.* Trong mô hình nó đứng yên. Trong thực tế, một vòng sẽ giãn ra hay vặn đi nếu như thế có lợi. Vòng tám nguyên tử carbon thôi không phẳng nữa và thành hình cái chậu (@sec:rng-too-little-hydrogen).

*Những cặp nguyên tử kề không như nhau.* Một liên kết ngắn có sự ghép mạnh hơn một liên kết dài, còn cái bảng thì chỉ biết "có" và "không".

::: figure fig:huc-left-out {fig=q1-12-what-is-left-out width=1}
Ba điều mà cái bảng các số không và số một không biết: hai electron ở cùng một nguyên tử đẩy nhau, cái khung có thể cong đi, và một liên kết dài ghép yếu hơn một liên kết ngắn.
:::

Chỗ thiếu thứ tư là độ xen phủ, và chỗ này thì bây giờ chúng ta lấp được. Hãy cho độ xen phủ của hai nguyên tử kề nhau bằng $s$ thay vì bằng không. Khi ấy ma trận của các độ xen phủ là $\mathsf 1 + s\,\mathsf A$, với *cùng* cái bảng $\mathsf A$ ấy. Vậy các hàm vẫn y nguyên như cũ, và chỉ các mức dịch chuyển:
$$ E = \alpha + \frac{x}{1 + s\,x}\,\beta', \qquad \beta' = \beta - s\,\alpha. $$ {#eq:huc-overlap}
Với $s$ = 0,25, các mức của benzene đi từ 2, 1, −1 và −2 đến 1,33; 0,80; −1,33 và −4,00. Các mức đầy lại gần nhau hơn, còn các mức trống bay vọt lên. Bây giờ các electron đẩy các nguyên tử ra xa làm mất nhiều hơn phần mà các electron liên kết mang về. Bạn có thể tính lại các phần lợi, mỗi phần một dòng. Benzene vẫn được lợi, $1{,}07\beta'$. Còn hình vuông, mà mô hình đơn giản cho là bằng không, thì *bị thiệt* $0{,}53\beta'$ so với hai liên kết đôi riêng rẽ. Thứ tự của các mức, các cặp, các hệ số và cách xếp electron không thay đổi. Đó là điều chúng tôi muốn nói khi gọi đây là một bước táo bạo: Hückel đã bỏ đi một thứ lớn mà hầu như không động đến đáp án.

## Dấu sao trên các nguyên tử {#sec:huc-stars}

Bây giờ hãy cất các con số đi. Hãy lấy một cây bút chì và hình vẽ của một phân tử. Đánh dấu sao vào một nguyên tử bất kì. Các nguyên tử kề nó không có sao, các nguyên tử kề những nguyên tử ấy lại có sao, và cứ thế. Nếu bạn đi hết mà không có dấu sao nào nằm cạnh dấu sao, và không có hai nguyên tử không sao nào kề nhau, thì phân tử ấy là một **hydrocarbon luân phiên** (@fig:huc-stars-on-atoms). Mạch nào cũng làm được như thế, và phân tử nào chỉ có những vòng với số đỉnh chẵn cũng vậy. Một vòng năm thì không.

::: figure fig:huc-stars-on-atoms {fig=q1-12-stars-on-atoms width=1}
Hãy đánh dấu sao cách một nguyên tử một lần. Với naphthalene và với mạch nhánh có bốn nguyên tử thì được. Trong azulene, dù bạn làm thế nào thì cuối cùng cũng có hai nguyên tử kề nhau giống nhau, vì các vòng có số đỉnh lẻ.
:::

Trò chơi này có ích gì? Hãy lấy một hàm thoả mãn quy tắc, với con số $x$, và đổi dấu ở mọi nguyên tử có sao. Ở một nguyên tử *không* có sao, mọi nguyên tử kề đã đổi dấu, nên tổng của các nguyên tử kề bây giờ bằng $-x$ lần hệ số. Ở một nguyên tử *có* sao, các nguyên tử kề vẫn như trước, nhưng chính nguyên tử ấy đã đổi dấu, và thừa số lại là $-x$. Vậy danh sách mới cũng thoả mãn quy tắc, với $-x$.

::: law law:huc-pairing (Quy tắc ghép cặp) {concept=alternant-hydrocarbon evidence=lab:huc-what-is-beta lean="none: chứng minh bằng các dấu có trong bài; dự định cho giai đoạn Lean"}
Trong một phân tử luân phiên, các mức đi thành cặp, $\alpha + x\beta$ và $\alpha - x\beta$. Hai hàm của một cặp có cùng bình phương ở mỗi nguyên tử. Nếu số nguyên tử có sao nhiều hơn số nguyên tử không sao là $k$, thì ít nhất $k$ mức nằm đúng ở $\alpha$. Và nếu mỗi nguyên tử góp một electron thì mỗi nguyên tử có đúng một electron của đám mây.
:::

Câu cuối cùng là lí do vì sao bản đồ điện tích của naphthalene trống trơn. Nó cũng là lí do vì sao hai hàm ở đường biên của naphthalene trông giống nhau, và vì thế nó không có màu của azulene. Một cây bút chì và hai phút, và một nửa màu xanh lam ấy đã được giải thích. Charles Coulson và Stanley Rushbrooke công bố quy tắc này năm 1940 [@coulson1940].

::: figure fig:huc-pairs-around-alpha {fig=q1-12-pairs-around-alpha width=1}
Các mức của naphthalene và của azulene. Bên trái, mỗi mức ở dưới $\alpha$ có một bạn cặp ở trên, cách $\alpha$ như nhau. Bên phải thì không mức nào có.
:::

## Hai electron và hai số không {#sec:huc-two-zeros}

::: example ex:huc-four-with-two-zeros (Ba nguyên tử quanh một nguyên tử)
*Một nguyên tử carbon có ba nguyên tử carbon khác ở xung quanh, và mỗi nguyên tử trong bốn nguyên tử góp một electron vào đám mây. Các mức là gì, và các electron đi vào đâu?*

*Dấu sao.* Đánh dấu sao vào ba nguyên tử phía ngoài. Nguyên tử ở giữa không có sao. Ba trừ một là hai, nên có ít nhất hai mức nằm ở $\alpha$.

*Các mức.* Hai mức còn lại là một cặp. Quy tắc của các nguyên tử kề cho các nguyên tử phía ngoài là $c_\text{giữa} = x\,c_\text{ngoài}$, và cho nguyên tử ở giữa là $3c_\text{ngoài} = x\,c_\text{giữa}$. Vậy $x^2 = 3$, và $x = \pm 1{,}732$.

*Xếp electron.* Hai electron vào mức 1,732. Hai electron còn lại có hai chỗ như nhau ở $\alpha$. Với phân tử này không thể có hình vẽ nào có hai liên kết đôi, và bây giờ bạn thấy vì sao: hai electron không tìm được bạn cặp.
:::

Trong một nguyên tử, hai electron ở hai mức bằng nhau chiếm mỗi electron một mức, với spin song song. Phân tử này, trimethylenemethane, cũng làm như vậy. Người ta đã bắt được nó trong một chất thuỷ tinh đông lạnh ở −196 °C, và ở trạng thái thấp nhất nó có hai spin song song [@wikipediatrimethylenemethane2026].

Nhưng hãy nhìn hình vuông. Nó cũng có hai electron và hai mức ở $\alpha$, thế mà nó thành hình chữ nhật, với mọi spin đều ghép cặp. @fig:huc-two-electrons-two-zeros cho thấy chỗ khác nhau. Trong phân tử có ba nhánh, hai hàm có những nguyên tử chung. Nếu các spin song song thì hai electron không bao giờ gặp nhau ở đó, và như thế có lợi. Trong hình vuông, bạn có thể chọn hai hàm sao cho chúng *không* có nguyên tử nào chung. Đằng nào các electron cũng không gặp nhau, và spin song song hầu như không mang lại gì. Vậy là hình vuông được tự do đi theo lối thoát kia.

::: figure fig:huc-two-electrons-two-zeros {fig=q1-12-two-electrons-two-zeros width=1}
Hai phân tử có bốn nguyên tử, bốn electron và hai mức ở $\alpha$. Trong phân tử ở trên, hai hàm ở $\alpha$ có những nguyên tử chung. Trong phân tử ở dưới, chúng không có nguyên tử nào chung.
:::

## Con số này không nói điều gì? {#sec:huc-what-this-number-does-not-say}

Máy tính của bạn sẽ cho $8{,}000\beta$ với benzene, có thêm bao nhiêu số không tuỳ ý bạn. Nó không nói điều gì?

- Nó không nói một phân tử *bền* đến đâu. Nó so sánh một đám mây với một đám mây khác. Cyclobutadiene biến mất sau một giây không phải vì con số của nó xấu. Nó biến mất vì có một phân tử thứ hai đi ngang qua.
- Nó không nói gì về một phân tử không phẳng.
- Nó không cho màu sắc nào, và không cho điện tích nào mà bạn được phép in ra kèm đơn vị.

Vậy bạn tin được điều gì? *Thứ tự* của các mức, *dấu* của các hàm, chỗ mà điện tích đi đến, liên kết nào ngắn, số electron không có bạn cặp. Những điều này đến từ cái bảng ai ngồi cạnh ai, và cái bảng ấy đúng. Hãy dùng Hückel cho câu hỏi "cái nào", và đừng bao giờ dùng cho câu hỏi "bao nhiêu".

::: check chk:huc-where-it-ends
1. Bạn đánh dấu sao được cho những phân tử nào: một mạch bảy nguyên tử, một vòng ba có đuôi, một vòng tám, bốn vòng sáu thành một dãy?
2. Gốc benzyl có bảy nguyên tử carbon và bảy electron trong đám mây. Không cần tính: mức cao nhất có electron của nó nằm ở đâu, và mỗi nguyên tử có bao nhiêu electron?
3. Vì sao các *hàm* không thay đổi khi độ xen phủ được đưa trở lại?
4. Bạn sẽ hỏi mô hình này câu nào trong các câu sau? Bước sóng mà một phẩm màu mới nhận vào; liên kết ngắn nhất trong một vòng phẳng; nhiệt đốt cháy của naphthalene; nguyên tử carbon có nhiều electron nhất trong azulene.
:::
