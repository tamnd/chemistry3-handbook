---
title: Một đường cong và một cái vạch
source: content/B3-molecular-biology-for-chemists/12-pcr/04-a-curve-and-a-line.md
source_hash: 62329873
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chất màu chỉ phát sáng trong mạch kép làm cho ta thấy các bản chép trong lúc chúng tăng lên. Sau mỗi chu kì, một máy dò ghi lại một con số, là ánh sáng. Cái thu được là một đường cong, và phần lớn những gì người ta nói về "giá trị PCR" là một điểm trên đường cong ấy.

## Ba phần của một đường cong {#sec:pcr-three-parts}

::: figure fig:pcr-parts {fig=b3-12-parts-of-a-curve width=1}
Ánh sáng của một ống trong bốn mươi chu kì, cùng các con số vẽ hai lần. Bên trái là thang thường, bên phải là ánh sáng trên mức nền theo thang logarit. Do Boggy và Woolf đo [@boggy2010], một ống có 5000 bản lúc đầu.
:::

*Không thấy gì.* Trong hơn hai mươi chu kì, đường cong nằm phẳng. Suốt thời gian ấy các bản chép vẫn nhân đôi. Chỉ là chúng còn quá ít để sáng hơn thứ ánh sáng mà chất màu và cái ống dù sao cũng phát ra. Ánh sáng này là *nền*.

*Tăng.* Rồi ánh sáng leo lên, và trên thang logarit nó leo theo một đoạn thẳng. Chỉ ở đây bạn mới đo được hiệu suất. Đoạn ấy ngắn: khoảng năm chu kì.

*Cuối phẳng.* Rồi đường cong uốn lại và dừng. Độ cao của đoạn cuối gần như không nói gì về lúc đầu. Trong bộ số liệu này, một ống bắt đầu với nhiều hơn 100 000 lần đã kết thúc với chưa đến gấp đôi ánh sáng.

Đây là một cái bẫy cho con mắt. Thang thường dường như cho thấy "không có gì xảy ra, rồi nó bắt đầu". Không có gì bắt đầu cả. *Ở chu kì 5 và ở chu kì 25, cái ống làm cùng một việc, và ở chu kì 25 thì bạn thấy được việc ấy.*

## Điểm vượt vạch {#sec:pcr-crossing-point}

So sánh hai ống bằng cách nào? Không phải ở đoạn cuối, vì ở đó ống nào cũng đã trở nên gần giống nhau. Hãy kẻ một vạch ngang qua phần mà mọi ống đều đang tăng. Rồi hỏi từng ống: bạn vượt vạch ở chu kì nào?

::: definition def:pcr-quantification-cycle (Chu kì định lượng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chu kì định lượng** $C_\mathrm{q}$ là chu kì mà ở đó ánh sáng của một ống, sau khi trừ đi nền, vượt qua một cái vạch đã chọn. Nó được đọc cả ở giữa các chu kì, nên nó có phần thập phân. Nhiều bài báo viết $C_\mathrm{t}$ cho nó.
:::

Một ống bắt đầu với nhiều hơn thì vượt vạch *sớm hơn*. $C_\mathrm{q}$ nhỏ nghĩa là nhiều. Đây là hòn đá vấp chân đầu tiên, và nói to nó lên một lần thì có ích.

Ở cái vạch, ống nào cũng chứa cùng một số bản chép, $N_\mathrm{q}$. Vậy hãy thay nó vào @eq:pcr-growth:
$$ N_\mathrm{q} = N_0\,(1 + y)^{C_\mathrm{q}} . $$ {#eq:pcr-at-the-line}
Chúng ta muốn $N_0$, và chúng ta có $C_\mathrm{q}$. Giữa hai con số ấy còn hai con số nữa: hiệu suất $y$, và $N_\mathrm{q}$, phụ thuộc vào chỗ ai đó đã kẻ cái vạch. *Vậy một điểm vượt vạch tự nó không phải là một lượng.*

## Từ số chu kì đến một tỉ số {#sec:pcr-cycles-into-a-ratio}

Với hai ống, một trong hai con số chưa biết biến mất. Hãy viết @eq:pcr-at-the-line cho ống A và ống B, với cùng cái vạch và cùng hiệu suất, rồi chia cho nhau:
$$ \frac{N_{0,\mathrm{A}}}{N_{0,\mathrm{B}}} = (1 + y)^{\,C_\mathrm{q,B} - C_\mathrm{q,A}} . $$ {#eq:pcr-ratio}

Bây giờ đến điều bạn đã đoán. Một ống vượt vạch sớm hơn ống kia ba chu kì. Với hiệu suất 1, nó đã có nhiều gấp $2^3 = 8$ lần. Đó là câu trả lời mà đa số người ta học. Nhưng với hiệu suất 0,9, nó có nhiều gấp $1{,}9^3 = 6{,}9$ lần, và với 0,8 thì chỉ 5,8 lần. Vậy "6" không phải là đoán tồi, còn "8" thì đúng trong trường hợp tốt nhất và không bao giờ quá nhỏ.

::: example ex:pcr-ten-times (Nhiều gấp mười)
Thừa số mười là bao nhiêu chu kì? Hãy đặt 10 cho tỉ số trong @eq:pcr-ratio và lấy logarit:
$$ \Delta C_\mathrm{q} = \frac{1}{\log_{10}(1 + y)} . $$
Với $y = 1$, đó là $1/0{,}301 = 3{,}3$ chu kì, và với $y = 0{,}9$ là $1/0{,}279 = 3{,}6$ chu kì.
:::

Một tỉ số như thế chắc đến đâu? Số chu kì nằm ở số mũ, nên những sai số nhỏ ở đó lớn lên.

::: example ex:pcr-ratio-with-error (Một tỉ số kèm sai số)
Hai ống khác nhau $3{,}0 \pm 0{,}2$ chu kì, và hiệu suất là $0{,}93 \pm 0{,}03$. Giá trị tốt nhất là $1{,}93^{3{,}0} = 7{,}2$.

*Đầu thấp* là $1{,}90^{2{,}8} = 6{,}0$ và *đầu cao* là $1{,}96^{3{,}2} = 8{,}6$. Vậy câu nói trung thực là "khoảng bảy lần, trong khoảng từ sáu đến chín". Hai phần mười chu kì trên đường cong trông chẳng là gì. Chúng là một phần bảy của kết quả.
:::

::: figure fig:pcr-check-three {fig=b3-12-check-three-cycles width=1}
Ba ống với cùng hỗn hợp và cùng cái vạch. Các đường cong được vẽ cho trang này với hiệu suất 0,9.
:::

::: check chk:pcr-three-cycles
1. Trong @fig:pcr-check-three, ống nào lúc đầu có nhiều nhất?
2. Nó có nhiều gấp bao nhiêu lần ống ở giữa?
3. Có người dời cái vạch lên cao. Điều gì xảy ra với ba điểm vượt vạch, và với các hiệu số của chúng?
4. Có người đọc ánh sáng ở chu kì cuối và nói: "Cả ba có như nhau." Bạn trả lời gì?
:::

## Một cái thang gồm những ống đã biết {#sec:pcr-ladder}

Tìm hiệu suất bằng cách nào? Một cách là dùng cái thang. Hãy lấy những ống biết trước lượng ban đầu, mỗi ống nhiều gấp mười ống trước, và đọc các điểm vượt vạch. Theo @eq:pcr-at-the-line, chúng nằm trên một đường thẳng,
$$ C_\mathrm{q} = a - \frac{\log_{10} N_0}{\log_{10}(1 + y)} . $$ {#eq:pcr-ladder}
Độ dốc là $-3{,}32$ khi mọi mạch đều được chép, và dốc hơn khi có mạch bị lỡ.

::: figure fig:pcr-ladder {fig=b3-12-ladder-of-known-glasses width=1}
Mười hai ống, từ 5000 đến 500 triệu bản, mỗi nấc hai ống. Các điểm vượt vạch của các tác giả [@boggy2010] với đường thẳng khớp nhất.
:::

Độ dốc trong @fig:pcr-ladder là $-3{,}51$. Vậy $\log_{10}(1 + y) = 1/3{,}51 = 0{,}285$, và hiệu suất là 0,93. Trông ổn cả. Nhưng còn cách thứ hai: lấy một đường cong và xem từ chu kì này sang chu kì sau nó tăng gấp bao nhiêu [@untergasser2021]. Với chính mười hai ống ấy, cách này cho trung bình 1,84 chứ không phải 1,93. Từng đường cong thì trải từ 1,65 đến 2,10, mà hơn 2 thì không thể có. Cách nào đúng? Bạn sẽ gặp câu hỏi này trong @lab:pcr-real-curves, và nó không có câu trả lời nhanh.

Có một điều về cái thang đáng biết. Bạn phải tin rằng mỗi nấc là một nấc đúng mười lần. Một phòng thí nghiệm đã xem lại 69 cái thang do một robot làm. Các nấc nằm giữa 8 và 9,9 lần, và không cái thang nào có các nấc mười lần như mong muốn [@ruijter2025]. Các đường cong không cho thấy điều đó. Chúng chỉ cho ra một hiệu suất sai.

## Vì sao đường cong phẳng lại {#sec:pcr-flat-end}

Ba mươi chu kì biến một thành $10^9$, và sáu mươi chu kì sẽ biến nó thành $10^{18}$. Sau 154 chu kì, các bản chép sẽ nặng bằng Trái Đất. Vậy phải có gì đó chặn chúng lại, và có ba thứ làm việc ấy.

*Các thành phần cạn dần.* Mỗi mạch mới lấy đi một đoạn mồi khỏi nước. Khi một ống bắt đầu với $10^{13}$ đoạn mồi mỗi loại và 1000 khuôn, chúng đủ cho 33 chu kì hoàn hảo, không hơn.

*Các bản chép tìm thấy nhau.* Lúc đầu, một mạch vừa tách ra gặp một đoạn mồi trước, vì mỗi mạch có nhiều triệu đoạn mồi quanh nó. Về sau số bản chép nhiều bằng số đoạn mồi. Bây giờ một mạch thường gặp mạch bạn dài của nó, và đoạn mồi đến quá muộn. Điều này bắt đầu khi số bản chép mới chỉ bằng khoảng một phần trăm số đoạn mồi [@ruijter2025].

*Enzyme mệt.* Ngay cả một enzyme của suối nước nóng cũng mất đi một ít trong mỗi làn sóng.

::: figure fig:pcr-goes-flat {fig=b3-12-why-it-goes-flat width=1}
Mô hình của một ống với 1000 khuôn và $10^{13}$ đoạn mồi mỗi loại. Tỉ lệ các mạch gặp đoạn mồi trước tiên giảm xuống khi có nhiều bản chép. Số tự đặt ra, tính cho trang này.
:::

Vậy @eq:pcr-growth là một định luật có điểm dừng. Nó đúng khi thứ gì cũng còn dồi dào. Phần phẳng thuộc về một câu chuyện khác, và không ai nên đọc ra một lượng từ đó.

## Những bản chép có lỗi {#sec:pcr-copies-with-mistakes}

Polymerase của suối nước nóng không có lần nhìn thứ hai: nó không lấy ra được một chữ sai mà nó vừa viết. Lần đo đầu tiên cho một lỗi trong khoảng 9000 chữ [@wikipediataqpolymerase2026]. Như thế có nhiều không?

::: example ex:pcr-true-copies (Bao nhiêu bản chép không có lỗi?)
Hãy lấy những bản chép dài 300 chữ. Enzyme sai một lần trong 9000 chữ, nên $e = 1/9000$. Một mạch mới không có lỗi mới với xác suất
$$ q = (1 - e)^{300} = \qty{0.967}{} . $$

*Đừng viết $q^{30}$ cho ba mươi chu kì.* Sau mỗi chu kì, một nửa số mạch là mạch cũ và không đi qua enzyme. Chỉ nửa mới mới có thể có lỗi mới. Vậy trong mỗi chu kì, tỉ lệ không lỗi được nhân với $(1 + q)/2$, và sau ba mươi chu kì hoàn hảo nó là
$$ \left(\frac{1 + q}{2}\right)^{30} = \qty{0.61}{} . $$
Một enzyme cẩn thận với một lỗi trong 100 000 chữ cho 0,956.
:::

Cứ mười bản chép thì bốn bản có lỗi ở đâu đó. Nghe có vẻ tệ, nhưng hãy hỏi một câu khác: bao nhiêu bản chép sai *ở một chữ cho trước*? Một mạch trung bình đã qua mười lăm lần chép. Đó là $15/9000$, một bản trong 600. Mọi bản khác có chữ đúng ở đó. Khi bạn đọc cả đám đông cùng một lúc, mỗi chữ thắng cuộc bỏ phiếu của mình với 600 trên 1. Khi bạn nhặt ra một bản duy nhất và chỉ đọc bản ấy, bạn có thể không may. Chương 13 cần đến khác biệt này.
