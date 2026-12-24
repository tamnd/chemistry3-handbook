---
title: Hằng số trong công việc của chính bạn
source: content/F3-measurement-and-statistics-for-chemists/13-the-constants/06-a-constant-in-your-own-work.md
source_hash: 9e09039e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có một ống tiêm chứa 50 mL khí, và bạn muốn biết trong đó có bao nhiêu khí. Bạn đọc thể tích, áp suất và nhiệt độ. Sau đó bạn cần $R$, và bảng đưa cho bạn mười chữ số. Bạn chép bao nhiêu chữ số? Và từ nay, $R$ có thuộc về bảng thành phần của bạn không?

## Đưa nó vào bảng thành phần {#sec:con-in-the-budget}

::: example ex:con-gas-in-a-syringe (Hằng số khí có phải là chuyện của tôi không?)
Ống tiêm có 50,0(5) mL khí ở 101,3(2) kPa và 295,0(5) K. Trong đó có bao nhiêu mol, và dòng nào của bảng thành phần quyết định?

*Giá trị.* Thể tích là $50{,}0\times10^{-6}$ m³, vậy
$$ n = \frac{pV}{RT} = \frac{\qty{101.3e3}{}\times\qty{50.0e-6}{}}{\qty{8.314463}{}\times\qty{295.0}{}} = \qty{2.065e-3}{}\ \text{mol}. $$

*Bảng thành phần.* Cả bốn đại lượng đứng trong một tích, nên ta cần các độ không đảm bảo tương đối. Thể tích có 1,00 phần trăm, áp suất 0,20, nhiệt độ 0,17, còn $R$ có 0. Căn bậc hai của tổng các bình phương là 1,03 phần trăm.

*Kết quả.* 2,065(21) mmol.

*Nhìn lại.* Thể tích làm nên gần như toàn bộ độ không đảm bảo. Muốn có kết quả tốt hơn, bạn cần một ống tiêm tốt hơn. Không có giá trị nào của $R$ tốt hơn nữa, mà có thì cũng chẳng giúp được gì.
:::

::: figure fig:con-constant-in-a-budget {fig=f3-13-constant-in-a-budget width=1}
Bảng thành phần của khí trong ống tiêm. Hằng số khí có một dòng, và dòng ấy không có độ dài.
:::

Dù vậy, hãy cứ viết dòng có số 0 ra. Nó cho thấy bạn đã nghĩ tới chuyện này. Và một ngày nào đó, hằng số ở dòng này có thể là một khối lượng mol hay một khối lượng riêng, và khi ấy nó không bằng 0.

## Bao nhiêu chữ số? {#sec:con-how-many-digits}

Một con số chính xác vẫn có thể mang sai số vào kết quả của bạn: đó là sai số do chính bạn gây ra khi cắt ngắn nó. $R$ cắt còn 8 thì sai 4 phần trăm. Cắt còn 8,3 thì sai 0,17 phần trăm, và từ đó mỗi chữ số lại làm nó tốt hơn (@fig:con-which-digits).

::: figure fig:con-which-digits {fig=f3-13-which-digits width=1}
Cái giá của việc cắt ngắn hằng số khí. Hãy tìm đường ứng với loại công việc của bạn. Một cách cắt là đủ tốt khi thanh của nó kết thúc cách đường này trọn một bước về bên trái. Mỗi bước trên thang đo gấp mười lần bước trước.
:::

Sai số này không giống các sai số khác. Nó không phân tán. Nó đẩy mọi kết quả trong ngày về cùng một phía, và không trung bình nào xoá được nó. Vì thế nó phải nhỏ đến mức không ai cần nghĩ tới.

::: algorithm alg:con-digits (Bao nhiêu chữ số của một hằng số)
1. Tìm độ không đảm bảo tương đối lớn nhất trong số liệu của chính bạn.
2. Lấy một phần mười của nó.
3. Chép các chữ số cho đến khi phần bị cắt đi nhỏ hơn số này.
4. Chép thêm một chữ số nữa, vì việc đó không tốn gì.
5. Chỉ làm tròn ở cuối cùng, và chỉ làm tròn kết quả.
:::

Với ống tiêm, một phần mười của 1,03 phần trăm là 0,1 phần trăm. 8,3 thì chưa đủ, còn 8,31 thì đủ. Thêm một chữ số nữa, bạn lấy 8,314. Với một phép cân trên cái cân tốt, một phần mười là 10 phần triệu, và ở đó 8,314 lại quá ngắn: nó lệch 56. Máy tính hay chương trình có sẵn mọi chữ số, và dùng hết chúng không tốn gì. Quy tắc này dành cho ngày bạn phải gõ tay.

Vì sao lại là một phần mười? Một dòng bằng một phần mười dòng lớn nhất chỉ làm tổng dài thêm nửa phần trăm của chính nó, vì ta cộng các bình phương. Đó là quy tắc của @sec:the-largest-line-rules, dùng theo chiều ngược lại: ở đây ta *tạo ra* một dòng có thể quên đi.

## Khi nào một hằng số là đáng kể? {#sec:con-when-it-matters}

@fig:con-doubts-on-one-axis đặt vài hằng số đo được và vài dụng cụ lên cùng một thang đo. Một hằng số là đáng kể đối với bạn khi chấm của nó nằm gần chấm của dụng cụ bạn dùng, hoặc ở bên phải chấm ấy.

::: figure fig:con-doubts-on-one-axis {fig=f3-13-doubts-on-one-axis width=1}
Độ không đảm bảo tương đối của các hằng số, màu xanh, và của các dụng cụ của nhà hoá học, màu nâu. Từ mỗi đường kẻ sang đường kế tiếp là một trăm lần. Số liệu: [@mohr2025], và các nguyên tử khối của @sec:the-sure-and-the-unsure.
:::

Khối lượng của electron được biết rõ hơn 300 000 lần so với một gam đo trên cái cân tốt. Ngay cả $G$, đứa trẻ hư của các bảng, cũng được biết rõ hơn gam ấy. Chỉ có một chấm xanh đáng để bạn lo: lithium. Khối lượng mol của nó tuỳ thuộc vào nơi cái chai được đưa đến từ đâu, và nó chưa chắc đến 0,25 phần trăm. Một pipet tốt còn hơn thế. Vậy nếu bạn pha dung dịch của một muối lithium cho công việc chính xác, dòng lớn nhất trong bảng thành phần có thể là một con số lấy từ bảng.

## Những con số chỉ trông giống hằng số {#sec:con-only-look-like}

"Khối lượng riêng của nước là 1,00 g/mL." Nhiều người mang con số này theo như thể nó là một hằng số. Ở 4 °C, nó đúng đến 3 phần trong 100 000. Ở 20 °C, nước có 0,9982 g/mL, và ở 30 °C chỉ còn 0,9957 [@nistfluid2026]. Nếu bạn kiểm tra một pipet bằng cách cân nước, đây là một dòng 0,2 hoặc 0,4 phần trăm, và pipet của bạn tốt hơn thế.

Vì vậy, trước khi chép một con số, hãy hỏi nó thuộc loại nào:

- *Chính xác theo định nghĩa.* $N_\mathrm{A}$, $R$, $F$, tốc độ ánh sáng. Nó không có độ không đảm bảo và không có năm.
- *Do thoả thuận.* Áp suất chuẩn $p^\circ$ = \const{p_std}, hay giá trị chuẩn cho gia tốc của một vật rơi, $g_\mathrm{n}$ = \const{g_n}. Nó chính xác vì nó được chọn, và nó không nói gì về áp suất trong phòng bạn hay lực hút ở nơi bạn sống.
- *Đo được, và ở đâu cũng như nhau.* $G$, khối lượng của electron, khối lượng mol của carbon-12. Nó có độ không đảm bảo, và bảng sau có thể có giá trị khác.
- *Đo được, và mỗi trường hợp một khác.* Khối lượng riêng của nước, nhiệt độ sôi của ethanol, thể tích của một mol khí, khối lượng mol của lithium. Thiếu các điều kiện đi kèm thì nó chưa đầy đủ.

Phần lớn những lỗi làm nhầm với hằng số xảy ra ở nhóm cuối, chứ không phải vì chép quá ít chữ số. @fig:con-four-kinds-of-numbers nói cần viết gì bên cạnh mỗi loại số.

::: figure fig:con-four-kinds-of-numbers {fig=f3-13-four-kinds-of-numbers width=1}
Mỗi loại một con số, và bên dưới là những gì phải đi kèm khi bạn chép nó. Với nước có hai giá trị, vì một giá trị là không đủ. Số liệu: [@mohr2025] và [@nistfluid2026].
:::

## Ghi rõ năm {#sec:con-name-the-year}

Bạn có thể dùng các bảng năm 2022 cho một kết quả hôm nay. Mười năm nữa, có người sẽ đọc nó và muốn biết nó còn đúng không. Người ấy có thể tính lại với các hằng số mới, nhưng chỉ khi bạn đã ghi mình dùng những gì. Một dòng là đủ: "Hằng số: CODATA 2022. Nguyên tử khối: IUPAC, đọc năm 2026."

Nó cũng giúp bạn không trộn lẫn các bảng. Ở @sec:con-a-net, các hằng số trong một bảng kéo lẫn nhau. Nếu bạn lấy khối lượng của electron từ bảng này và hằng số khối lượng nguyên tử từ bảng khác, bạn có thể làm đứt một sợi dây vốn còn tốt ở cả hai bảng. Vậy hãy lấy tất cả từ cùng một năm.

Còn nếu có bảng mới? Hãy so bước của hằng số với độ không đảm bảo của chính bạn. Hầu như lần nào nó cũng nhỏ hơn nhiều, và khi ấy kết quả của bạn giữ nguyên. Nếu không nhỏ hơn, bạn cũng không cần quay lại bàn thí nghiệm. Hãy nhân với thương giữa hằng số mới và hằng số cũ, rồi ghi năm mới bên cạnh.

::: check chk:a-constant-in-your-own-work
1. Bạn đo một chất khí với độ không đảm bảo 0,02 phần trăm. Lấy $R = 8{,}314$ có đủ không?
2. Người ta kiểm tra một pipet 10 mL bằng cách cân nước ở 30 °C. Có người chia khối lượng cho 1,000 g/mL. Sai số lớn bao nhiêu, và về phía nào?
3. Mỗi thứ sau đây thuộc loại nào: điện tích của electron, atmôtphe chuẩn, nhiệt độ nóng chảy của sắt, khối lượng của proton?
4. Kết quả của bạn dựa vào một hằng số đã dời đi 3 lần độ không đảm bảo của nó từ bảng này sang bảng kế tiếp. Bạn có phải làm lại thí nghiệm không?
:::
