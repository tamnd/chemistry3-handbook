---
title: Một enzyme cổ bằng RNA
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/02-an-old-enzyme-of-rna.md
source_hash: 65bfb941
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở bước 3 của trang trước, một chuỗi nhảy từ RNA vận chuyển này sang RNA vận chuyển khác. Một hình vẽ với các hạt không nói việc ấy diễn ra thế nào. Đây là các nguyên tử. Bạn đã biết từng mảnh của phản ứng này: một amine, một ester, và một nguyên tử carbon thiếu electron.

## Chuỗi nhảy {#sec:rbs-amine}

Chuỗi ở vị trí P treo trên RNA vận chuyển của nó bằng một liên kết ester. Một enzyme đã tạo ra liên kết này, và ATP đã trả tiền cho nó (@sec:cdn-loading). Bên cạnh, ở vị trí A, là một amino acid với nhóm amino tự do. Nguyên tử nitơ có một cặp electron để cho đi.

::: figure fig:rbs-amine-attacks {fig=b3-09-amine-attacks width=1}
Liên kết mới trong ba hình. Mỗi mũi tên đỏ là lối đi của một cặp electron. Hình bỏ qua việc một H đi từ nitơ sang nguyên tử oxygen ở bên trái ra sao.
:::

Hãy đi theo các mũi tên trong @fig:rbs-amine-attacks.

1. Nitơ tấn công nguyên tử carbon của ester. Cặp electron thứ hai của C=O đi lên nguyên tử oxygen của nó, và oxygen này trở thành âm.
2. Trong một lúc, carbon có bốn liên kết. Rồi điện tích âm quay về và làm lại C=O. Liên kết yếu nhất trong các liên kết kia bị đứt, và đó là liên kết với oxygen của RNA vận chuyển.
3. Bây giờ chuỗi treo trên nitơ. Đây là một amide, tức liên kết peptide của @def:pep-peptide-bond. RNA vận chuyển ở P rỗng và kết thúc bằng một nhóm OH.

Bạn đã thấy điều này trước đây chưa? Đó là vết cắt một protein bởi một enzyme (@sec:enz-four-acts), và ở đây nó chạy ngược. Ở đó một amide trở thành ester, còn ở đây một ester trở thành amide.

Tự nó thì phản ứng đi theo chiều nào? Từ ester sang amide. Ester với RNA vận chuyển là một liên kết giàu, còn amide là một liên kết nghèo. Vậy ribosome không cần ATP hay GTP nào cho bước 3. *Liên kết ấy đã được trả tiền từ lâu, khi amino acid được nạp.* Chúng ta sẽ cộng hoá đơn ở @sec:rbs-price.

## Ai làm việc? {#sec:rbs-old-enzyme}

::: definition def:rbs-peptidyl-transferase-centre (Trung tâm peptidyl transferase) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Trung tâm peptidyl transferase** là chỗ trong nửa lớn của ribosome, nơi chuỗi chuyển sang amino acid kế tiếp.
:::

Một enzyme có một trung tâm hoạt động, và các mạch bên của amino acid đứng quanh đó (@def:enz-active-site). Vậy người ta sẽ đi tìm protein nào của ribosome nối các amino acid. Nửa lớn có 31 protein, nên có nhiều thứ để thử.

Năm 1992, Harry Noller và hai đồng nghiệp thử điều ngược lại. Họ lấy ribosome của một vi khuẩn từ suối nước nóng và tấn công các protein bằng một enzyme, xà phòng và phenol. Hơn 80 % hoạt tính vẫn còn. Khi họ cắt RNA thay vì protein, hoạt tính mất đi. Ribosome của *E. coli* thì không chịu nổi phenol. Vì thế các tác giả viết thận trọng: các kết quả ủng hộ ý rằng RNA có tham gia [@noller1992]. Có phải mọi protein đã ra khỏi ống nghiệm? Bạn đã biết mối ngờ này từ sinh vật trong ao ở @sec:rnp-tube-1982.

Rồi đến cấu trúc của năm 2000. Với hai phân tử nhỏ đặt vào chỗ của hai bên tham gia, người ta thấy được liên kết hình thành ở đâu. Chỉ có RNA chạm vào chúng. Mạch bên gần nhất của một protein ở cách khoảng 18 Å, dài bằng sáu phân tử nước xếp thành hàng [@nissen2000]. Không mạch bên nào làm việc được qua một khoảng cách như thế. Vậy ribosome là một ribozyme (@def:rnp-ribozyme).

Chúng tôi đã tự đếm các nguyên tử trong bản ghi của @fig:rbs-turn.

::: figure fig:rbs-near {fig=b3-09-nothing-but-rna width=1}
Ai đứng gần liên kết mới? RNA màu tím và protein màu xanh lục. Bên trái là 30 Å trong cùng, mỗi chấm nằm ở một chỗ ngẫu nhiên trong vòng của nó. Bên phải là tỉ lệ protein trong các lớp vỏ dày 5 Å. Chúng tôi đếm trong một bản ghi [@pdb4y4p].
:::

Bản thân ribosome có 1260 nguyên tử trong phạm vi 20 Å, và 96 % trong số đó thuộc về RNA của nó. Lời nhắn và các RNA vận chuyển không được tính. Ra xa hơn thì các protein xuất hiện. Chúng ngồi trên bề mặt và vươn những cái đuôi dài vào RNA, như những cây đinh giữ một bức tường đất sét.

Bây giờ là một chi tiết cần nói thật. Trong bản ghi của chúng tôi, nguyên tử gần nhất của một protein không ở cách 18 Å mà ở cách 9 Å. Nó thuộc về cái đuôi của một protein có tên L27. Ribosome của năm 2000 đến từ một sinh vật khác, *Haloarcula marismortui*, còn của chúng tôi đến từ một vi khuẩn. Có phải chính cái đuôi này làm việc? Năm 2015, người ta đã thử điều đó. Họ so sánh ribosome có và không có L27, và liên kết hình thành nhanh như nhau [@maracci2015]. Vậy cái đuôi có thể giúp giữ, nhưng nó không tạo ra liên kết.

::: note {for=teachers}
Câu "không có protein nào trong phạm vi 18 Å" dễ bị coi là một sự thật về mọi ribosome. Đó là một khoảng cách đo được ở một loài, và nó nói về các mạch bên. Lời khẳng định mạnh đứng trên hai chân: cấu trúc, và phép thử xem điều gì xảy ra khi thiếu một protein.
:::

## Nó giỏi đến đâu? {#sec:rbs-ten-million}

Một enzyme tốt có các mạch bên làm một bước nhanh hơn một triệu lần, hay một triệu triệu lần. Một enzyme bằng RNA thì giỏi đến đâu? Năm 2004, Annette Sievers và cộng sự so sánh ribosome với một mô hình đơn giản trong nước: một ester và một amine gặp nhau và tạo thành amide mà không có gì giúp. Ribosome nhanh hơn $2 \times 10^7$ lần [@sievers2004].

::: example ex:rbs-ten-million (Hai mươi triệu tính bằng kJ/mol)
Ngọn đèo trên ribosome thấp hơn bao nhiêu, nếu bước này nhanh hơn $2 \times 10^7$ lần ở 25 °C? Từ @eq:enz-factor ta có
$$ \Delta\Delta G^\ddagger = RT \ln (2 \times 10^7) = \qty{2.479}{}\ \text{kJ/mol} \times \qty{16.8}{} = \qty{41.7}{}\ \text{kJ/mol} . $$

*Tính ngược lại.* Một thừa số mười là 5,71 kJ/mol ở nhiệt độ này. Bảy thừa số mười cho 39,9 kJ/mol, và một thừa số hai cho thêm 1,7 kJ/mol. Cộng lại là 41,7 kJ/mol, đã làm tròn ở chữ số cuối.
:::

::: figure fig:rbs-size {fig=b3-09-size-of-ten-million width=1}
Hai thang đo cho cùng một thứ, ở 25 °C. Phía trên là một bước nhanh hơn bao nhiêu lần. Phía dưới là ngọn đèo thấp hơn bao nhiêu. Số tính được.
:::

@fig:rbs-size cho thấy hai thang chạy với nhau ra sao. Mỗi bậc nhân mười trên thang trên là cùng một bậc nhỏ trên thang dưới. Toàn bộ phần lợi của ribosome còn ít hơn một liên kết tốt giữa hai nguyên tử.

Như thế có nhiều không? Nó bằng phần mà ba mạch bên của một enzyme cắt protein cùng nhau đem lại (@ex:enz-triad-worth), và hơn một chút. Nhưng nó còn xa mức giỏi nhất. Vì sao một cỗ máy cổ như thế và lớn như thế lại không giỏi hơn? Một lí do có thể là nó không cần. Năm việc của một lượt chia nhau 50 ms, và một liên kết nhanh hơn cũng không làm RNA vận chuyển kế tiếp đến sớm hơn chút nào.

## Được giữ đúng chỗ {#sec:rbs-held-in-place}

Con số 42 kJ/mol từ đâu mà có? Các tác giả năm 2004 đã đo tốc độ ở vài nhiệt độ. Từ độ dốc ta có hai phần của ngọn đèo (@sec:pas-line). Một phần là *enthalpy* hoạt hoá: nhiệt cần để bẻ và kéo các liên kết. Phần kia là *entropy* hoạt hoá: trật tự mà các bên tham gia phải tìm ra.

Phần lớn enzyme bằng protein hạ phần thứ nhất. Ribosome thì không. Enthalpy hoạt hoá của nó thậm chí cao hơn trong nước một chút. *Toàn bộ phần lợi $2 \times 10^7$ nằm ở entropy* [@sievers2004].

::: figure fig:rbs-held {fig=b3-09-held-in-place width=1}
Bên trái là hai bên tham gia ở trong nước và trong ribosome. Bên phải là ngọn đèo chia thành hai phần, vẽ phác. Chỉ có chênh lệch giữa các thanh là từ một phép đo.
:::

Hãy nghĩ đến hai người muốn bắt tay nhau trong đám đông vào ban đêm. Bản thân cái bắt tay không tốn công. Tìm ra nhau mới tốn công. Trong nước, một amine và một ester phải gặp nhau, rồi xoay, rồi đứng ở đúng góc. Phần lớn các lần gặp không dẫn đến đâu. Ribosome giữ cả hai đầu bằng nhiều liên kết yếu, cạnh nhau, sao cho nitơ nhìn thẳng vào carbon. Nó không làm cho bước này nóng hơn hay mềm hơn. Nó đã làm xong việc tìm từ trước.

Những người dựng cấu trúc lúc đầu có một ý khác. Một base của RNA đứng ngay cạnh liên kết, và nó có thể nhận lấy H của nitơ, như histidine làm trong một enzyme cắt protein [@nissen2000]. Đó là một ý hay về mặt hoá học, và nó đòi một enthalpy thấp hơn. Phép đo năm 2004 không cho thấy điều đó. Vì vậy các tác giả của công trình này nói rằng ribosome giúp chủ yếu nhờ vị trí, và có lẽ nhờ giữ cho nước ở ngoài [@sievers2004].

Điều này cũng giải thích vì sao ở đây RNA là đủ tốt. RNA chỉ có bốn loại chữ, và không chữ nào là acid mạnh hay base mạnh trong nước ở pH 7. Là một nhà hoá học, nó được trang bị nghèo nàn. Nhưng nó gấp lại được, và nó giữ được một RNA khác bằng các chữ của mình. Với một công việc mà phần lớn là giữ, ta không cần gì hơn thế.

## Ai đã làm ra cái đầu tiên? {#sec:rbs-first-one}

Bây giờ bạn trả lời được câu hỏi của chương. Phần làm ra protein của ribosome không phải là protein. Vậy cái đầu tiên có thể đã có mặt trước mọi protein, dưới dạng một mẩu RNA. Nó có thể đã làm ra các chuỗi ngắn, kém và chậm. Vài chuỗi trong đó dính vào nó và làm nó tốt hơn, và cuối cùng nó khoác hơn năm mươi protein như một chiếc áo.

Hãy nhìn lại hình. Các protein ở bên ngoài, và trái tim là RNA. Đó là điều ta chờ đợi nếu chúng đến sau. Và trái tim này gần như giống nhau ở mọi sinh vật [@wikipediapeptidyl2026].

Nhưng đó là một câu chuyện ăn khớp, chứ không phải một cuốn phim. Chưa ai thấy ribosome đầu tiên. Năm 2024, một nhóm làm ra một RNA nhỏ theo bản vẽ của trung tâm peptidyl transferase, không có protein nào. Nó gấp lại và giữ được hai bên tham gia, nhưng theo hướng sai, và không có liên kết nào hình thành [@wikipediapeptidyl2026]. Vậy một trái tim nhỏ để trần là chưa đủ, ít nhất là trái tim này. Điều gì nói được về thời trước khi có protein là chuyện của @sec:rnp-hen-and-egg.

::: check chk:rbs-what-is-lowered
::: figure fig:rbs-check-lowered {fig=b3-09-check-what-is-lowered width=1}
Một bước không có gì giúp, và với hai trợ thủ khác nhau. Thang ở bên trái đi theo luỹ thừa của mười.
:::

1. Hai trợ thủ trong @fig:rbs-check-lowered nhanh hơn bao nhiêu lần ở 25 °C?
2. Một trợ thủ hạ phần nhiệt của ngọn đèo, và một trợ thủ hạ phần trật tự. Cái nào là cái nào, và bạn thấy điều đó bằng cách nào?
3. Cái nào trong hai cái giống ribosome?
:::
