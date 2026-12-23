---
title: Một mẫu tự biết mình
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/06-a-sample-that-knows-itself.md
source_hash: b0f5232c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một thí nghiệm liên phòng cho thấy các phòng lệch nhau bao xa. Nó không cho thấy sự thật ở đâu, vì các nhà có thể cùng mắc một sai số. Và bạn không thể gọi điện cho hai mươi phòng khác mỗi khi nghi ngờ việc của mình. Có cách nào để tự thử, trong căn phòng của bạn, vào một ngày thứ ba bình thường không?

Có, và bạn đã dùng nó từ trang đầu của chương này. Các viên thuốc của thí nghiệm có sẵn một giá trị mà NIST đã biết từ trước. Bạn có thể mua đúng thứ bột ấy.

::: definition def:man-reference-material (Mẫu chuẩn) {lean="none: định nghĩa của một vật, không có gì để chứng minh"}
**Mẫu chuẩn** là một chất hay một hỗn hợp giống nhau trong mọi chai và không thay đổi khi cất trên giá. Một số đại lượng trong nó đã được biết đủ rõ để dùng nó mà thử một phương pháp.

Nếu nó đi kèm một *giấy chứng nhận*, nêu từng giá trị với độ không đảm bảo và nói giá trị ấy được tìm ra như thế nào, thì nó là một [mẫu chuẩn được chứng nhận]{.idx}.
:::

@fig:man-reference-material cho thấy một chai như vậy.

::: figure fig:man-reference-material {fig=f3-11-reference-material width=1}
Một cái chai và tờ giấy của nó. Năm dòng trên giấy là năm câu mà bạn nên hỏi về mọi mẫu đã biết. Các con số là của iodine trong các viên thuốc [@phillips2016, pages 4 and 6].
:::

Tờ giấy đáng giá hơn thứ bột. Trên đó phải có năm điều: trong chai có gì, người ta chắc chắn đến đâu, đã đo bằng cách nào, bạn phải cân ra bao nhiêu, và cất nó ra sao. "Đã đo bằng cách nào" là phần cốt lõi. Với một giá trị chứng nhận, NIST dùng hai phương pháp hoạt động theo những cách khác nhau, hoặc kết quả từ các phòng thí nghiệm khác, hoặc cả hai [@phillips2016, page 4]. Hai phương pháp có ít điểm chung thì cũng có ít sai số chung.

## Phép thử {#sec:man-the-test}

Bạn dùng một chai như vậy thế nào? Bạn đối xử với nó như với mọi mẫu khác, từ bước đầu đến bước cuối (@sec:tru-known-value). Cuối cùng bạn có giá trị $x$ của mình với độ không đảm bảo $u$, còn tờ giấy cho $x_0$ với độ không đảm bảo $u_0$. Nếu mọi thứ ổn, khoảng cách giữa hai giá trị không lớn hơn độ không đảm bảo của chính nó bao nhiêu,
$$ |x - x_0| \le 2\sqrt{u^2 + u_0^2}. $$ {#eq:man-known-bottle}
Số 2 là cho khoảng 95 trên 100 trường hợp. Giấy chứng nhận thường in một khoảng cho 95 phần trăm. Khi ấy $u_0$ vào khoảng một nửa của nó. @fig:man-known-bottle-test cho thấy phép thử với hai phòng thí nghiệm.

::: example ex:man-known-bottle (Hai phòng làm phép thử)
Các viên thuốc có $x_0 = 130{,}9$ mg/kg với $\pm 6{,}5$ cho 95 phần trăm, nên $u_0 = 3{,}3$ mg/kg.

*L118* tìm được 141,0. Giả sử phòng này coi độ phân tán của ba kết quả là toàn bộ độ không đảm bảo, $u = 1{,}0/\sqrt{3} = 0{,}6$ mg/kg. Khoảng cách là 10,1, còn giới hạn là $2\sqrt{0{,}6^2+3{,}3^2} = 6{,}7$ mg/kg. Phòng này không đạt.

*L123* tìm được 131,3 với $u = 10{,}7/\sqrt{3} = 6{,}2$ mg/kg. Khoảng cách là 0,4, còn giới hạn là $2\sqrt{6{,}2^2 + 3{,}3^2} = 14$ mg/kg. Phòng này đạt.

Bây giờ L118 làm gì? Phòng này đã biết thêm một điều mà bao nhiêu lần lặp lại cũng không nói được: mình đo dư khoảng 10 mg/kg. Nó có thể đi tìm nguyên nhân. Hoặc nó có thể thành thật nói rằng độ không đảm bảo của mình lớn hơn 0,6. Điều nó không được làm là từ nay cứ trừ 10 ở mọi kết quả mà không biết số 10 ấy từ đâu ra.
:::

::: figure fig:man-known-bottle-test {fig=f3-11-known-bottle-test width=0.95}
Phép thử của @ex:man-known-bottle bằng hình. Dải màu là giá trị chứng nhận với độ không đảm bảo đo chuẩn, 3,3 mg/kg. Mỗi thanh là một độ không đảm bảo đo chuẩn của một phòng, tính từ các lần lặp lại của chính nó. Thanh dài thì dễ đạt, nhưng chẳng có gì đáng tự hào. Dữ liệu: [@phillips2016, Table 2 and page 6].
:::

Hình này còn cho thấy một điểm yếu của phép thử. Ai hứa ít thì dễ đạt. L123 có thể sai 14 mg/kg mà vẫn đạt. Vậy một chai đã biết cho bạn hay mình có giữ lời hứa không. Nó không cho bạn hay lời hứa ấy có đủ tốt cho khách hàng không.

## Một điểm số {#sec:man-score}

Với khách hàng thì có một cái thước khác. Hãy định *trước thí nghiệm* một phòng tốt được phép lệch bao xa, một bề rộng $\sigma$. Khi ấy *điểm số* của một phòng là khoảng cách của nó tính theo đơn vị này:
$$ z = \frac{x - x_0}{\sigma}. $$ {#eq:man-score}
Dưới 2, ở phía nào cũng vậy, không ai hỏi gì. Từ 2 đến 3 là lời cảnh báo. Trên 3 thì phòng ấy phải đi tìm nguyên nhân. Bề rộng lấy từ đâu? NIST lấy từ khoảng trên giấy chứng nhận của mình [@phillips2016, page 4]. Một chương trình thử nghiệm thực phẩm lớn ở Vương quốc Anh lấy từ quy tắc Horwitz, có sửa ở hai đầu [@horwitz2006, page 1107]. Với các viên thuốc, đó là 7,7 phần trăm của 131, nên $\sigma = 10$ mg/kg. @fig:man-score có các điểm số.

::: figure fig:man-score {fig=f3-11-score width=0.95}
Điểm số của mười một phòng, với bề rộng do quy tắc Horwitz cho, 10 mg/kg. Các đường kẻ đứng ở 2 và ở 3. Tính từ [@phillips2016, Table 2 and page 6].
:::

Tám phòng nằm bên trong. L139 và L103 có điểm số $-2{,}8$ và $-2{,}6$, còn L137 có 7,3. Ở đây bề rộng quyết định. Nếu thay số 10 bằng khoảng chứng nhận 6,5 mg/kg, thì điểm số của L139 và L103 cũng xuống dưới $-3$. Vậy đừng bao giờ đọc một điểm số mà không đọc $\sigma$ của nó.

## Tại phương pháp, hay tại nhà? {#sec:man-method-or-house}

Khi mọi phòng dùng cùng một phương pháp, một thí nghiệm liên phòng cộng với một chai đã biết có thể phân biệt hai chỗ mà sai số có thể nằm. Hãy nhìn @fig:man-method-against-laboratory. Sáu phòng đo cùng một mẫu đã biết bằng hai phương pháp.

::: figure fig:man-method-against-laboratory {fig=f3-11-method-against-laboratory width=1}
Sáu phòng thí nghiệm mô phỏng, một mẫu đã biết, hai phương pháp. Mỗi chấm là trung bình của một phòng, và một đường mảnh nối hai chấm của cùng một nhà. Đường màu xanh lục là giá trị đã biết.
:::

Với phương pháp A, các phòng phân tán, nhưng phân tán quanh giá trị đã biết. Đó là sai số của từng nhà. Với phương pháp B, chúng rất hợp nhau, và tất cả đều thấp. Đó là sai số của phương pháp, và nó theo phương pháp vào từng nhà. Nếu không có giá trị đã biết, bạn đã chọn B.

Vì thế dòng cuối của bảng trong @sec:man-one-report có một điều kiện. Trung bình của nhiều phòng chỉ đến gần sự thật khi sai số của chúng không cùng một hướng.

## Trở về một kilôgam {#sec:man-chain}

Tờ giấy biết bằng cách nào? NIST phải cân các mẫu của mình trên một cái cân, và đã có người thử cái cân ấy bằng các quả cân. Các quả cân ấy lại được so với những quả tốt hơn. Cứ hỏi tiếp, bạn đi ngược lên một sợi xích, và @fig:man-chain-to-the-kilogram vẽ sợi xích ấy cho cái cân trong bếp nhà bạn.

::: figure fig:man-chain-to-the-kilogram {fig=f3-11-chain-to-the-kilogram width=1}
Từ một cái cân nhà bếp trở về kilôgam, với quả cân 100 g. Mỗi bước được thử bằng bước ở trên nó. Con số cho biết một quả cân thuộc hạng này được phép lệch bao nhiêu [@oimlr1112004, Table 1]. Ở trên những quả cân tốt nhất là các chuẩn của một quốc gia, và hằng số Planck (@sec:usi-fix-the-number).
:::

Mỗi quả cân trong sợi xích tốt hơn khoảng ba lần so với quả mà nó thử. Thế là đủ. Tính theo bình phương của các độ không đảm bảo, một chuẩn tốt hơn ba lần chỉ thêm $\sqrt{1 + 1/9} = 1{,}05$, tức là 5 phần trăm, vào độ không đảm bảo của bước sau. Sợi xích có một cái tên, [tính liên kết chuẩn]{.idx}: từ kết quả của bạn có một con đường không đứt đoạn đến định nghĩa của đơn vị, và độ không đảm bảo của từng bước đều đã biết.

Nhà hoá học cần hai sợi xích như thế. Một sợi đi đến kilôgam. Sợi kia đi đến một chất tinh khiết, vì cái cân không phân biệt được iodine với muối. Mẫu chuẩn mang cả hai đến bàn của bạn, trong một cái chai.

::: check chk:a-sample-that-knows-itself
1. Bạn tìm được 0,081(3) mg/kg cadmium trong sô cô la của NIST. Giấy chứng nhận ghi 0,0734 ± 0,0077 cho 95 phần trăm. Bạn có đạt không?
2. Một phòng thí nghiệm tuần nào cũng tự thử bằng cùng một mẫu đã biết. Vì sao phòng ấy không lấy trung bình các kết quả năm ngoái của chính mình làm giá trị đã biết?
3. Một phòng tìm được 124 mg/kg trong các viên thuốc. Hãy cho điểm số của nó với $\sigma = 10$ và với $\sigma = 6{,}5$.
4. Bạn có một cái cân nhà bếp mà không có quả cân. Bạn có thể dùng mẫu đã biết nào?
:::
