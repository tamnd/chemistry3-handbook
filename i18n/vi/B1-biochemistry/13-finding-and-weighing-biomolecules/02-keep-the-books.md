---
title: Ghi sổ
source: content/B1-biochemistry/13-finding-and-weighing-biomolecules/02-keep-the-books.md
source_hash: 4838819e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cửa hàng mỗi năm chỉ đếm tiền một lần thì biết quá muộn rằng mình bị mất trộm vào tuần nào. Một quá trình tinh chế cũng giống một cửa hàng. Bước nào cũng mất một thứ gì đó, và phần lớn là rác, đúng như mong muốn. Nhưng làm sao bạn biết thứ đã mất không phải là T? Dung dịch nào trông cũng như nước. Sau mỗi bước, bạn cần hai con số: có bao nhiêu protein, và có bao nhiêu T.

## Bao nhiêu? Hãy hỏi ánh sáng {#sec:wgh-how-much}

Phần lớn protein không có màu đối với mắt chúng ta. Nhưng hai trong hai mươi mạch bên nuốt một thứ ánh sáng ta không thấy được, trong vùng tử ngoại gần 280 nm. Đó là các vòng phẳng của tryptophan và tyrosine. Hãy cho ánh sáng 280 nm đi qua dung dịch, và độ hấp thụ cho biết có bao nhiêu vòng chắn đường (@eq:sol-beer-lambert).

::: figure fig:wgh-light-280 {fig=b1-13-light-at-280 width=1}
Bên trái, một protein nuốt ánh sáng tử ngoại ra sao: lysozyme 1 g/L trong 1 cm. Đường cong được tính ra từ các đường cong đo được của những amino acid có vòng phẳng [@omlctryptophan2026]. Bên phải, hai cột cho cùng protein ấy và hai cột cho DNA ở nồng độ bằng một phần mười [@wikipedianucleicacidquantitation2026]. DNA nuốt nhiều hơn ở 260 nm, và protein nuốt nhiều hơn ở 280 nm.
:::

Một mol protein nuốt bao nhiêu ánh sáng? Bạn có thể *đếm* ra điều đó. Người ta đã tìm được ba con số bằng cách so sánh 80 protein có lượng đã biết [@pace1995]. Mỗi tryptophan cho 5500 L/(mol cm), mỗi tyrosine cho 1490 và mỗi liên kết disulfide cho 125. Tryptophan làm phần lớn công việc, dù nó là loại hiếm nhất trong hai mươi loại. Một protein không có tryptophan hay tyrosine nào thì gần như vô hình với phương pháp này.

::: example ex:wgh-absorbance (Số gam từ một chỗ lõm trong ánh sáng)
Lysozyme của trứng gà có 6 tryptophan, 3 tyrosine và 4 liên kết disulfide, và khối lượng của nó là 14 305 g/mol. Một dung dịch trong cuvet dày 1 cm có độ hấp thụ 0,80 ở 280 nm. Trong một lít có bao nhiêu protein?

*Lời giải.* Một mol trong một lít sẽ có

$$ 6 \times 5500 + 3 \times 1490 + 4 \times 125 = 37\,970 \ \text{L/(mol cm)}. $$

Một dung dịch 1 g/L có $1/14\,305$ mol/L, nên độ hấp thụ của nó là $37\,970/14\,305 = 2{,}65$. Ta đo được 0,80, và $0{,}80/2{,}65 = 0{,}30$. Trong một lít có 0,30 g.

*Kiểm tra.* Độ hấp thụ 0,80 cho 16 phần trăm ánh sáng đi qua. Đó là một chỗ tốt trên thang, không gần như tất cả mà cũng không gần như không có gì.
:::

Có hai cái bẫy. Cái thứ nhất là DNA. Nó cũng nuốt ánh sáng ở 280 nm, và một ít DNA trông như nhiều protein. Vì vậy người ta đo hai lần, ở 260 và ở 280 nm. Trong một dung dịch protein sạch, con số thứ hai lớn hơn (@fig:wgh-light-280). Cái bẫy thứ hai là hỗn hợp. Trong nồi súp, chẳng ai biết vòng nào thuộc về ai. Với một hỗn hợp, phương pháp này chỉ cho một ước lượng.

## Bao nhiêu? Hãy hỏi một chất màu {#sec:wgh-dye}

Cách kia là một chất màu chuyển từ nâu sang xanh lam khi nó ngồi lên một protein. Ánh sáng mà nó hấp thụ mạnh nhất dời từ 465 sang 595 nm [@wikipediabradfordassay2026]. Chất màu có điện tích âm, và nó bám chắc nhất vào các điện tích dương của arginine và lysine. Vì vậy nó không cần tryptophan, và chỉ cần một máy rẻ tiền cho ánh sáng nhìn thấy được.

::: figure fig:wgh-dye-line {fig=b1-13-dye-and-line width=0.95}
Chất màu với một protein đã biết: một đường cong lại. Các vòng tròn rỗng là các lượng đã biết và dấu chéo là mẫu của ta. Một protein thứ hai, có ít điện tích dương hơn, sẽ cho một đường khác. Mọi con số đều tự đặt ra cho trang này.
:::

Không ai tính độ xanh từ công thức của chất màu. Người ta lấy sáu ống nhỏ có những lượng *đã biết* của một protein rẻ tiền nào đó, xem mỗi ống xanh đến đâu, rồi kẻ đường (@fig:wgh-dye-line). Sau đó người ta đặt mẫu bên cạnh và đọc đường ấy theo chiều ngược lại. Độ hấp thụ 0,45 ứng với 0,60 g/L.

Hãy nhìn đầu trên. Đường cong lại, vì chất màu cạn dần. Ở đó một sai sót nhỏ của độ xanh gây ra một sai sót lớn của số gam. Nếu mẫu của bạn rơi vào trên ấy, đừng đọc nó. Hãy pha loãng rồi đo lại.

Và hãy nhìn đường thứ hai. "0,60 g/L" có nghĩa là "xanh như 0,60 g/L của protein *đã biết*". Hai phòng thí nghiệm trung thực dùng hai protein đã biết khác nhau thì được hai câu trả lời. Điều đó không hại gì, miễn là bạn dùng cùng một protein từ bước đầu đến bước cuối.

## Hoạt động mạnh đến đâu? Hãy đếm việc nó làm {#sec:wgh-how-active}

Bây giờ ta biết có bao nhiêu protein. Trong đó có bao nhiêu là T?

T là một enzyme, và nó làm một việc trên một phân tử nhỏ. Không protein nào khác trong nồi súp làm việc ấy. Vậy hãy để nó làm, và đếm. Một *đơn vị* là lượng enzyme làm biến đổi một micromol phân tử nhỏ của nó trong một phút, ở một nhiệt độ và một pH mà người ta ghi bên cạnh con số [@wikipediaenzymeunit2026]. Nồi súp của ta có 10 000 đơn vị. Con số này không nói có bao nhiêu miligam T. Nhưng nếu sau một bước còn lại 8800 đơn vị thì còn lại 88 phần trăm T. Để ghi sổ, thế là đủ.

Hãy chia hai con số cho nhau, và bạn có con số có ích nhất của chương này.

::: definition def:wgh-specific-activity (Hoạt độ riêng) {lean="none: một định nghĩa"}
**Hoạt độ riêng** $a$ của một dung dịch protein là hoạt độ của nó chia cho khối lượng của *tất cả* protein có trong đó. Người ta viết nó theo đơn vị trên miligam. Khi các protein khác ra đi và enzyme ở lại, $a$ tăng. Khi toàn bộ protein là enzyme đang làm việc, $a$ đã đạt giá trị cao nhất và không tăng nữa.
:::

## Sổ sách của nồi súp {#sec:wgh-books-soup}

::: example ex:wgh-books (Năm dòng trong một cuốn sổ)
Lại là nồi súp của @sec:four-sieves, theo thứ tự điện tích, dầu, bạn cặp, kích thước. Hai cột đo được là hai cột đầu. Hãy tính các cột còn lại cho bước cuối cùng.

| Sau | protein, mg | hoạt độ, đơn vị | $a$, đơn vị/mg | tinh khiết hơn mấy lần | hiệu suất |
| ----------- | -----: | -----: | -----: | -----: | -----: |
| nồi súp | 5000 | 10 000 | 2,0 | 1 | 100 % |
| 1 điện tích | 1657 | 8800 | 5,3 | 2,7 | 88 % |
| 2 dầu | 742 | 7740 | 10,4 | 5,2 | 77 % |
| 3 bạn cặp | 34,8 | 6810 | 196 | 98 | 68 % |
| 4 kích thước | 20,0 | 6000 | ? | ? | ? |

Table: Sổ sách của quá trình tinh chế. Các con số tự đặt ra cho trang này.

*Lời giải.* Hoạt độ riêng là $a = 6000/20{,}0 = 300$ đơn vị/mg. Trong nồi súp nó là 2,0, vậy protein tinh khiết hơn $300/2{,}0 = 150$ lần. *Hiệu suất* hỏi xem còn lại bao nhiêu T: $6000/10\,000 = 60$ phần trăm.

*Kiểm tra.* Trong nồi súp, T là 0,6 phần trăm của protein. Một dung dịch tinh khiết hơn 150 lần có $0{,}6 \times 150 = 90$ phần trăm T. Đó là hàng cuối của bảng ở @sec:wgh-which-order.
:::

::: figure fig:wgh-books {fig=b1-13-books-of-a-purification width=1}
Vẫn cuốn sổ ấy, vẽ thành hình. Bên trái, số đơn vị giảm từ từ. Bên phải, số đơn vị trên miligam tăng lên, trên một thang mà mỗi vạch bằng mười lần vạch dưới nó. Một bước tốt mất ít ở bên trái và được nhiều ở bên phải.
:::

Hãy đọc hình này như một người kế toán. Mỗi bước tốn 12 phần trăm T, và đó là cái giá. Ta đã mua được gì? Hai bước đầu làm T tinh khiết hơn chừng 2,7 và 2,0 lần. Bước thứ ba làm nó tinh khiết hơn 19 lần. Bước cuối chỉ cho hệ số 1,5, nhưng nó lấy đi thứ mà các bước kia không lấy được.

Vì sao không đi tiếp với cái rây thứ năm và thứ sáu? Vì lần nào cái giá cũng như nhau. Mười bước với 88 phần trăm để lại $0{,}88^{10} = 28$ phần trăm T. *Một con đường ngắn tốt hơn một con đường hoàn hảo.* Và không bước nào được lợi gì khi các protein xung quanh giống nhau ở tính chất mà nó hỏi đến.

## Khi sổ sách không khớp {#sec:wgh-books-do-not-close}

Sổ sách có ích nhất vào một ngày xấu. Giả sử sau một bước, một nửa số đơn vị biến mất. Có ba chỗ để tìm, và mỗi chỗ đòi một việc khác nhau.

- *T đã chảy qua.* Khi ấy các đơn vị nằm trong những ống mà bạn định đổ đi. Vì vậy không ai đổ thứ gì đi trước khi đã đếm các đơn vị.
- *T vẫn còn ngồi trên các hạt.* Khi ấy các đơn vị sẽ ra khi bạn đổi chất lỏng thêm một lần nữa.
- *T đã mất cuộn gấp.* Khi ấy nó vẫn còn đó dưới dạng protein, nhưng nó không làm việc, và không ống nào có những đơn vị bị thiếu.

Trường hợp thứ ba lộ ra ở $a$. Nếu T mất đi cùng với các protein khác, $a$ có thể giữ nguyên hoặc thậm chí tăng. Nếu T ở lại trong ống nhưng nằm đó với chuỗi đã mở, số miligam vẫn còn mà số đơn vị thì mất, và $a$ *giảm*. Một bước làm $a$ giảm là một lời cảnh báo: có lẽ quá ấm, có lẽ sai pH, có lẽ một phân tử nhỏ trợ giúp T đã bị rửa trôi.

Số đơn vị cũng có thể *tăng* sau một bước, lên đến 120 phần trăm. Không ai làm ra thêm T cả. Có thứ gì đó trong nồi súp đã cản nó làm việc, và cái rây đã lấy thứ đó đi.

::: check chk:keep-the-books
1. Hãy nhìn @fig:wgh-check-books. Trong ba bước, bước nào làm enzyme tinh khiết hơn với hệ số lớn nhất? Bước nào không đáng cái giá của nó?
2. Một protein không có tryptophan và không có tyrosine. Trong hai cách đo lượng của nó, bạn còn dùng được cách nào?
3. Sau một bước, bạn còn một nửa số miligam và toàn bộ số đơn vị. $a$ đã ra sao?
4. Có người nói: "Hiệu suất của tôi là 95 phần trăm, nên protein của tôi tinh khiết." Sai ở đâu?
:::

::: figure fig:wgh-check-books {fig=b1-13-check-books width=0.95}
Cho câu hỏi kiểm tra 1. Lượng protein và hoạt độ lúc bắt đầu và sau mỗi bước trong ba bước. Các con số tự đặt ra cho trang này.
:::
