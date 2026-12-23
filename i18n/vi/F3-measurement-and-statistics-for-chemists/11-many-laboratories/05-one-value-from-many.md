---
title: Một giá trị từ nhiều giá trị
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/05-one-value-from-many.md
source_hash: 23efe682
translator: agent:vi-2026-12
reviewed_by: ""
---

Các gói hàng đã quay về, và phải có người viết một con số lên giấy. Số nào? Với các viên thuốc chúng ta có mười một trung bình, từ 103 đến 204 mg/kg. @fig:man-ways-to-a-common-value so ba cách biến chúng thành một con số.

::: figure fig:man-ways-to-a-common-value {fig=f3-11-ways-to-a-common-value width=1}
Ba giá trị chung cho iodine trong các viên thuốc. Trung bình và trung vị dùng cả mười một phòng. Với trung bình có lá phiếu, mỗi phòng trong chín phòng có ba kết quả được một lá phiếu theo $s$ của chính nó. Độ không đảm bảo đã nêu của nó, 0,4, nhỏ hơn cái chấm. Dải màu là giá trị chứng nhận. Tính từ [@phillips2016, Table 2].
:::

*Trung bình* là 135 mg/kg. L137 kéo nó lên. *Trung vị* (@def:odd-median) là 131, sát ngay giá trị chứng nhận. Trong một thí nghiệm có những nhà mà không ai quen, trung vị là lựa chọn đầu tiên tốt.

*Trung bình có lá phiếu* nghe như ý hay nhất. Có những phòng lặp lại tốt hơn hẳn các phòng khác. Chẳng phải họ nên được nói nhiều hơn sao? Chúng tôi cho mỗi phòng một lá phiếu theo độ không đảm bảo của trung bình của nó, $s/\sqrt{3}$, và được 140,4 ± 0,4 mg/kg. Đó là số kém nhất trong ba số. Nó nằm cách giá trị chứng nhận 9,5 mg/kg, và nó nói rằng nó chắc chắn đến 0,4.

Bạn đoán được ai gây ra chuyện này. L118 với $s$ bằng 1,0 nắm 53 trên 100 lá phiếu. Công thức ấy cho phòng lặp lại đều nhất nói to nhất, mà lặp lại đều thì chưa phải là đúng. Vậy trước khi dùng lá phiếu, chúng ta nên biết chúng cần gì.

## Những lá phiếu xứng đáng {#sec:man-votes}

Bây giờ hãy giả sử các độ không đảm bảo là trung thực: mỗi $u$ chứa mọi thứ có thể sai trong nhà của nó. Khi ấy, lá phiếu không bằng nhau là điều tốt nhất bạn có thể làm.

::: derivation der:man-weights (Những lá phiếu tốt nhất cho hai giá trị)
Chúng ta có hai giá trị $x_1$ và $x_2$ của cùng một thứ, với các độ không đảm bảo đo chuẩn $u_1$ và $u_2$. Sai số của chúng không phụ thuộc vào nhau. Giá trị thứ nhất được phần $q$ của số phiếu, giá trị thứ hai được phần còn lại, $1-q$.

1. Giá trị chung là $\bar{x} = q\,x_1 + (1-q)\,x_2$.
2. Mỗi sai số đi vào theo phần của nó, và các bình phương cộng lại:
$$ u^2 = q^2u_1^2 + (1-q)^2u_2^2. $$
3. Sắp theo luỹ thừa của $q$: $u^2 = (u_1^2+u_2^2)\,q^2 - 2u_2^2\,q + u_2^2$. Thêm bớt để có một bình phương đủ:
$$ u^2 = (u_1^2+u_2^2)\left(q - \frac{u_2^2}{u_1^2+u_2^2}\right)^2 + \frac{u_1^2u_2^2}{u_1^2+u_2^2}. $$
4. Một bình phương không bao giờ nhỏ hơn 0. Vậy $u$ nhỏ nhất ở chỗ dấu ngoặc bằng 0, tức là ở $q = u_2^2/(u_1^2+u_2^2)$. Khi ấy tỉ lệ các lá phiếu là
$$ q : (1-q) = u_2^2 : u_1^2 = \frac{1}{u_1^2} : \frac{1}{u_2^2}. $$
5. Phần còn lại là số hạng cuối, và nếu lật ngược nó lên thì được một tổng đơn giản:
$$ \frac{1}{u^2} = \frac{1}{u_1^2}+\frac{1}{u_2^2}. $$ {#eq:man-join}
:::

::: lean der:man-weights
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra cho số giá trị bất kì. Những lá phiếu tỉ lệ với $1/u_i^2$ cho độ không đảm bảo nhỏ nhất, và mọi cách chia phiếu khác cho độ không đảm bảo lớn hơn. Hai điều được đưa vào nguyên như thế: các độ không đảm bảo là trung thực, và không có hai sai số nào phụ thuộc vào nhau.
:::

Khi có hơn hai giá trị, bạn ghép hai giá trị đầu, rồi thêm giá trị thứ ba, và cứ thế. Mỗi giá trị có trọng số $w_i = 1/u_i^2$, đúng trọng số của một điểm trên đường thẳng trong @eq:fit-weights, và
$$ \bar{x} = \frac{\sum w_i x_i}{\sum w_i}, \qquad u = \frac{1}{\sqrt{\sum w_i}}. $$ {#eq:man-weighted-mean}

::: definition def:man-weighted-mean (Trung bình có trọng số) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Trung bình có trọng số** của nhiều giá trị là trung bình với những lá phiếu không bằng nhau, $\sum w_ix_i/\sum w_i$. Với các giá trị có độ không đảm bảo, trọng số là $w_i = 1/u_i^2$. Nếu mọi trọng số bằng nhau thì đó là trung bình thường.
:::

::: example ex:man-weights (Hai cái cân)
Với cùng một vật, một phương pháp cho 10,0(1) g và một phương pháp khác cho 10,4(2) g. Giá trị chung là bao nhiêu?

Độ không đảm bảo thứ hai gấp đôi độ thứ nhất, nên giá trị thứ hai chỉ có một phần tư trọng số. Các lá phiếu là 4 và 1:
$$ \bar{x} = \frac{4\times \qty{10.0}{} + 1\times \qty{10.4}{}}{5} = \qty{10.08}{g}. $$
Độ không đảm bảo có từ @eq:man-join: $1/0{,}1^2 + 1/0{,}2^2 = 125$, và $1/\sqrt{125} = 0{,}09$ g. Chúng ta viết 10,08(9) g.

Có hợp lí không? Kết quả nằm gần giá trị tốt hơn. Độ không đảm bảo của nó nhỏ hơn một chút so với độ nhỏ hơn trong hai độ. Giá trị kém đã giúp được, nhưng không nhiều. Và hai giá trị có hợp nhau: chúng cách nhau 0,4, còn độ không đảm bảo của khoảng cách này là $\sqrt{0{,}1^2+0{,}2^2} = 0{,}22$ g.
:::

Nếu bạn chọn những lá phiếu khác thì sao? @fig:man-best-votes có độ không đảm bảo cho từng cách chọn. Gần điểm thấp nhất, đường cong khá phẳng, nên lá phiếu chia sai một chút thì hại cũng ít.

::: figure fig:man-best-votes {fig=f3-11-best-votes width=1}
Hai cái cân của @ex:man-weights với mọi cách chia phiếu có thể có. Điểm thấp nhất nằm ở 0,8, tức là bốn phiếu trên một phiếu.
:::

## Sáu viện đo lường {#sec:man-six-institutes}

Ai có độ không đảm bảo trung thực, nếu không phải các viện đo lường quốc gia? Vài năm trước, sáu viện đo cùng một loại bùn. Trong bùn có vết của một chất công nghiệp có tên ngắn là PCB 28. Mỗi viện đưa ra giá trị của mình và độ không đảm bảo đo chuẩn của chính mình, tính bằng µg trong 1 kg [@possolo2015, example E10]. Các giá trị ở trong @fig:man-pcb-institutes.

::: figure fig:man-pcb-institutes {fig=f3-11-pcb-institutes width=1}
Sáu viện đo lường quốc gia và một chất trong một loại bùn. Các thanh dài một độ không đảm bảo đo chuẩn về mỗi phía. Đường kẻ với dải hẹp là trung bình có trọng số của chúng cùng độ không đảm bảo. Dữ liệu: [@possolo2015, Exhibit 13].
:::

Ở đây có gì đó không ổn. NMIJ nói 31,9 ± 0,4 còn NRC nói 35,8 ± 0,4. Khoảng cách là 3,9, mà độ không đảm bảo của nó chưa đến 0,6. Hai viện không thể cùng đúng trong phạm vi thanh sai số của mình. @fig:man-votes cho thấy các lá phiếu, và những viện có thanh ngắn nhất nắm phần lớn.

::: figure fig:man-votes {fig=f3-11-votes width=1}
Lá phiếu của sáu viện, vẽ thành bề rộng. Phần của mỗi viện tỉ lệ với $1/u^2$. Tính từ [@possolo2015, Exhibit 13].
:::

Làm sao thấy được một trường hợp như vậy khi bạn chỉ có các con số? Hãy đo mỗi khoảng cách đến giá trị chung bằng đơn vị là $u$ của chính giá trị ấy. Nếu $u$ trung thực, bình phương của số này vào khoảng 1 với một giá trị điển hình. Vậy hãy cộng các bình phương của cả $N$ giá trị,
$$ \chi^2 = \sum \left(\frac{x_i-\bar{x}}{u_i}\right)^2, $$ {#eq:man-chi}
và tổng phải gần $N-1$. (Nó ít hơn $N$ một đơn vị vì lí do mà bạn biết từ @sec:sca-one-less. Giá trị chung được làm ra từ chính các con số ấy.) Kí hiệu này là chữ khi của tiếng Hi Lạp, và tổng này có tên là *[khi bình phương]{.idx}*.

::: definition def:man-birge (Tỉ số Birge) {lean="none: một định nghĩa, không có gì để chứng minh"}
*[Tỉ số Birge]{.idx}* của $N$ giá trị có các độ không đảm bảo $u_i$ là
$$ R_\mathrm{B} = \sqrt{\frac{\chi^2}{N-1}}. $$ {#eq:man-birge}
Nó nói các giá trị phân tán gấp mấy lần mức mà độ không đảm bảo của chính chúng cho phép. Gần 1 thì các độ không đảm bảo khớp với độ phân tán.
:::

Với những thanh bằng nhau, bạn thấy điều này ngay. Nếu mọi $u_i$ đều là cùng một $u$, thì $R_\mathrm{B}$ là $s/u$, độ phân tán bạn thấy chia cho độ phân tán đã hứa. Trong @fig:man-birge-by-eye bạn có thể luyện mắt. Ở bộ thứ nhất, các thanh thì dài mà các chấm hầu như không khác nhau. Điều đó cũng phải làm bạn ngạc nhiên. Có thể người ta đã nêu độ không đảm bảo quá thận trọng, hoặc các phòng đã biết giá trị của nhau.

::: figure fig:man-birge-by-eye {fig=f3-11-birge-by-eye width=1}
Ba bộ, mỗi bộ sáu giá trị với thanh sai số. Trái: chúng phân tán ít hơn mức các thanh nói. Giữa: các thanh trung thực. Phải: sáu viện của @fig:man-pcb-institutes. Hai bộ đầu do chúng tôi đặt ra.
:::

::: example ex:man-pcb (Sáu thanh sai số có trung thực không?)
Sáu giá trị tính bằng µg/kg là 34,30(1,03); 32,90(69); 34,53(83); 32,42(29); 31,90(40) và 35,80(38).

*Giá trị chung.* Các trọng số $1/u^2$ là 0,94; 2,10; 1,45; 11,89; 6,25 và 6,93, cộng lại là 29,6. Trung bình có trọng số là 33,30, và độ không đảm bảo của nó là $1/\sqrt{29{,}6} = 0{,}18$.

*Các bình phương.* Các khoảng cách tính theo đơn vị $u$ là 0,97; $-0{,}58$; 1,48; $-3{,}03$; $-3{,}50$ và 6,58. Bình phương của chúng là 0,9; 0,3; 2,2; 9,2; 12,2 và 43,3. Tổng là $\chi^2 = 68$.

*Tỉ số.* Với sáu giá trị, chúng ta chờ đợi khoảng 5. Vậy $R_\mathrm{B} = \sqrt{68/5} = 3{,}7$.

Các giá trị phân tán gấp gần bốn lần mức mà các thanh cho phép. Vậy 33,30(18) là một câu sai, dù bước nào đi đến nó cũng đúng.
:::

## Làm gì khi các thanh quá ngắn {#sec:man-extra-scatter}

Các viện làm việc cẩn thận, vậy mà độ không đảm bảo của họ vẫn thiếu một thứ. Bạn biết nó trông thế nào: một sai số mà nhà nào cũng có riêng và nhà nào cũng không thấy. Trong thí nghiệm với các viên thuốc, đó là $s_\mathrm{L}$. Ở đây không ai nói được nó là gì. Sách hướng dẫn của NIST gọi nó là *[độ không đảm bảo tối]{.idx}* [@possolo2015, page 43].

Nếu không tìm ra nó, ít nhất bạn có thể cho nó một độ lớn. Hãy thêm cùng một độ phân tán $s_\mathrm{L}$ vào mỗi viện, dưới dạng bình phương: $u_i^2 + s_\mathrm{L}^2$ thay cho $u_i^2$. Hãy tăng nó lên đến khi sáu viện hợp nhau, tức là đến khi $\chi^2$ xuống còn $N-1$. @fig:man-extra-scatter cho bạn tự làm bằng tay.

::: figure fig:man-extra-scatter {fig=f3-11-extra-scatter width=1 interactive=extra-scatter}
Sáu viện, trước và sau. Trái: các thanh như đã nêu. Phải: mỗi viện thêm một độ phân tán 1,4 µg/kg, và bây giờ $\chi^2$ là 5. Tính từ [@possolo2015, Exhibit 13].
:::

Với 1,4 µg/kg, giá trị chung dời đến 33,6 và độ không đảm bảo của nó tăng lên 0,6. NIST tìm độ phân tán thêm vào bằng một công thức khác và báo cáo 33,6 với độ không đảm bảo 0,75 [@possolo2015, page 43]. Hai công thức hợp nhau về giá trị. Chúng khác nhau về độ không đảm bảo, vì sáu phòng là ít nếu muốn tìm ra một độ phân tán (@sec:sca-scatter-of-s).

Dọc đường còn có một chuyện khác. Hãy nhìn các lá phiếu. Theo các thanh đã nêu, NIST có 40 trên 100 lá phiếu. Với độ phân tán thêm vào, nó có 19, và cả sáu gần như bằng nhau. Các nhà càng lệch nhau nhiều, thì việc mỗi nhà lặp lại tốt đến đâu càng ít quan trọng. Đó là chỗ hỏng của các viên thuốc ở đầu phần này. Ở đó, $s$ của mỗi phòng chỉ biết bên trong, còn $s_\mathrm{L}$ thì lớn gấp bốn khi có L137.

| Bạn biết gì về các giá trị | Bạn lấy gì |
| ------------------------------ | ------------- |
| không biết gì về độ không đảm bảo, và có thể có một giá trị lạc hẳn | trung vị |
| tất cả được làm theo cùng một cách | trung bình thường |
| độ không đảm bảo trung thực, và $R_\mathrm{B}$ gần 1 | trung bình có trọng số |
| có độ không đảm bảo, nhưng $R_\mathrm{B}$ lớn hơn 1 nhiều | tìm nguyên nhân; rồi trung bình có trọng số với một độ phân tán thêm vào |

::: check chk:one-value-from-many
1. Hãy ghép 20,0(3) và 21,0(3). Các lá phiếu, giá trị chung và độ không đảm bảo của nó là bao nhiêu?
2. Một giá trị thứ ba có độ không đảm bảo gấp mười lần giá trị tốt nhất. Nó làm giá trị chung thay đổi bao nhiêu?
3. Bốn giá trị cho $\chi^2 = 3{,}1$. Hãy tìm $R_\mathrm{B}$. Bạn nói gì về các thanh sai số?
4. Trong thí nghiệm với các viên thuốc, chín giá trị có trọng số cho $R_\mathrm{B} = 18$. Điều đó nói gì về việc lấy $s/\sqrt{3}$ làm độ không đảm bảo?
:::
