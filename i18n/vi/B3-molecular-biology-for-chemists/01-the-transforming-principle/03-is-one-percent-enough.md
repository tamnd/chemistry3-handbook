---
title: Một phần trăm có đủ không?
source: content/B3-molecular-biology-for-chemists/01-the-transforming-principle/03-is-one-percent-enough.md
source_hash: 53b661b9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà hoá học giỏi đọc bài báo năm 1944 và nói: "DNA của các anh tinh khiết 99 phần trăm. Tôi tin. Và gen nằm trong phần trăm cuối cùng." Người này chỉ bướng bỉnh thôi sao? Alfred Mirsky làm việc ở cùng viện, và ông nói thẳng ra: tác dụng có thể đến từ một chút protein còn sót lại [@cobb2016]. Hãy đếm đã, rồi hẵng cười.

## Đếm phần còn sót {#sec:tfp-count-the-rest}

::: example ex:tfp-one-percent (Phần trăm cuối cùng)
Một cái cốc chứa $\qty{1}{\micro g}$ DNA. Một phần trăm của nó là protein, loại 30 000 g/mol. Đó là bao nhiêu phân tử protein?

Protein có khối lượng $\qty{1e-8}{g}$. Vậy
$$ N = \frac{\qty{1e-8}{g}}{\qty{30000}{g/mol}} \times \qty{6.022e23}{mol^{-1}} = \qty{2.0}{} \times 10^{11} . $$

*Hai trăm tỉ.* Còn trong cốc có bao nhiêu phân tử DNA? Cứ cho rằng một sợi có 5000 cặp, mỗi cặp 617 g/mol. Khi ấy một micrôgam có
$$ N = \frac{\qty{1e-6}{g}}{5000 \times \qty{617}{g/mol}} \times \qty{6.022e23}{mol^{-1}} = \qty{2.0}{} \times 10^{11} . $$
Hai con số bằng nhau. Một phần trăm theo *khối lượng* ở đây là một chọi một theo *số lượng*, vì so với một sợi như thế thì protein nhẹ lắm.
:::

Đó là ý của người phản bác. Giả sử có một triệu tế bào trong cốc. Khi ấy cứ mỗi tế bào có 200 000 phân tử của cái protein chưa biết kia. Một enzyme làm việc của mình cả nghìn lần trong một giây, và một phân tử có thể đủ để khởi động một chuyện gì đó. Còn gen thì chỉ cần một bản trong tế bào. Vậy nghi ngờ ấy là chính đáng. *Phần trăm khối lượng là cái thước sai khi một phân tử đã làm được việc.*

::: figure fig:tfp-rest {fig=b3-01-the-rest-of-one-percent width=1}
Bên trái là một trăm chấm cho khối lượng, và một chấm trong đó là protein. Bên phải cũng là cái cốc ấy, tính theo số phân tử: cứ mỗi sợi DNA lại có một phân tử protein.
:::

Phải đi bao xa thì người phản bác mới im lặng? Hãy nhìn @fig:tfp-how-pure. Mỗi bước sang phải lấy đi từ chín phần mười trở lên của phần còn sót, mà vẫn còn lại hàng tỉ phân tử. Không độ tinh khiết nào trên đồ thị này kéo được con số ấy xuống một.

::: figure fig:tfp-how-pure {fig=b3-01-how-pure-is-pure width=1}
Số phân tử của một protein 30 000 g/mol trong một micrôgam DNA. Trên thang bên trái, mỗi vạch gấp mười lần vạch ngay dưới nó. Tính ra cho trang này.
:::

## Cân hai nguyên tố {#sec:tfp-two-elements}

Rốt cuộc người ta tìm ra chút protein còn sót bằng cách nào? Một cách cũ là đo hai nguyên tố. Protein có khoảng 16 phần trăm nitơ và không có phosphorus. DNA có cả hai.

::: example ex:tfp-nitrogen-and-phosphorus (Bao nhiêu nitơ cho mỗi phosphorus)
Lấy một DNA có 40 phần trăm G và C. Một cặp A với T có $5 + 2 = 7$ nguyên tử nitơ, và một cặp G với C có $5 + 3 = 8$. Mỗi cặp có hai nguyên tử phosphorus. Vậy ứng với mỗi nguyên tử phosphorus có
$$ \frac{\qty{0.6}{} \times 7 + \qty{0.4}{} \times 8}{2} = \qty{3.70}{} $$
nguyên tử nitơ. Tính bằng gam, đó là $3{,}70 \times 14{,}01/30{,}97 = 1{,}67$ trên 1.

*Khi có lẫn protein.* DNA này có 16,8 phần trăm nitơ và 10,0 phần trăm phosphorus. Trộn 95 phần của nó với 5 phần protein. Nitơ là $0{,}95 \times 16{,}8 + 0{,}05 \times 16 = 16{,}8$ phần, còn phosphorus là $0{,}95 \times 10{,}03 = 9{,}53$ phần. Tỉ số là 1,76.
:::

::: figure fig:tfp-ratio {fig=b3-01-nitrogen-to-phosphorus width=1}
Số gam nitơ ứng với mỗi gam phosphorus trong các hỗn hợp DNA và protein. Tính ra cho DNA có 40 phần trăm G và C.
:::

Năm phần trăm protein dời tỉ số từ 1,67 lên 1,76. Một phòng thí nghiệm cẩn thận nhìn ra điều đó. Còn một phần trăm? Nó dời tỉ số lên 1,69, tức là khoảng một phần trăm của chính tỉ số ấy. Bạn cũng thấy đúng ngần ấy khi DNA có 48 phần trăm G và C chứ không phải 40. Vậy phép thử này tìm ra được một mẫu bẩn, nhưng nó không nói được rằng phần trăm cuối cùng là sạch. Phép thử nào cũng có một cái sàn như thế. *Khi một phép thử không tìm thấy gì, điều nó cho bạn biết là nó nhạy đến đâu.* Đó là ý của mấy chữ dè dặt "trong giới hạn của các phương pháp".

## Một câu hỏi hay hơn {#sec:tfp-better-question}

Còn một lối ra khác, và bạn đã biết nó từ Tập B1. Đừng hỏi mẫu tinh khiết đến đâu. Hãy hỏi *hoạt độ* thay đổi ra sao khi mẫu ngày càng tinh khiết (@sec:wgh-how-active). Nếu phần còn sót làm việc ấy thì mỗi bước lấy bớt phần còn sót cũng lấy bớt công việc. Khi đó mẫu tinh khiết nhất lại là mẫu yếu nhất. Nếu DNA làm việc ấy thì sau mỗi bước, một gam mẫu lại mạnh hơn, cho đến khi nó dừng ở một mức không đổi.

Rollin Hotchkiss đi tìm chính phần còn sót. Ông bẻ DNA có hoạt tính thành các đơn vị của nó và tìm amino acid. Ông có tìm thấy nitơ của amino acid, đủ cho 0,5 phần trăm protein. Rồi ông tìm ra nó từ đâu đến. Tất cả đều là glycine, và glycine ấy đến từ adenine, vì adenine rã ra một chút khi DNA bị bẻ thành các đơn vị. Đến năm 1949, ông nói được rằng protein nhiều nhất là 0,02 phần trăm [@witkin2005]. Trong micrôgam của chúng ta, đó vẫn là $4 \times 10^{9}$ phân tử. Nhưng chất lỏng vẫn làm việc như trước, với lượng nghi can ít hơn năm mươi lần so với một phần trăm.

Cuộc tranh cãi có chấm dứt không? Với nhiều người thì có, nhưng không phải với tất cả. Năm 1961, một bài viết trên một tạp chí hàng đầu vẫn cho rằng gen có thể là protein [@cobb2016]. Điều làm người ta đổi ý không phải là một phép thử hoàn hảo. Đó là một kiểu thí nghiệm thứ hai, với một sinh vật khác và một kiểu sai khác.

::: check chk:tfp-the-ratio
::: figure fig:tfp-check-ratio {fig=b3-01-check-the-ratio width=1}
Lại là đường trong @fig:tfp-ratio, với ba mẫu nằm trên đó.
:::

1. Hãy đọc trên @fig:tfp-check-ratio xem mẫu B có bao nhiêu protein.
2. Mẫu A có tỉ số của DNA tinh khiết. Nó có thể chứa nửa phần trăm protein không?
3. Mẫu C là RNA tinh khiết có 40 phần trăm G và C. Vì sao phép thử này tưởng nó là DNA?
:::
