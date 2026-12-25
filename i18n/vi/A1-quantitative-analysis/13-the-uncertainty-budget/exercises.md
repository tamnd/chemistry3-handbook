---
title: Bài tập
source: content/A1-quantitative-analysis/13-the-uncertainty-budget/exercises.md
source_hash: 639d5638
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên, và hai sao cần hai ý. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có một gợi ý ở phần lời giải. Một máy tính bỏ túi là đủ. Các con số do chúng tôi đặt ra nếu không nói gì khác, và $k$ là 2.

## Những bước đầu tiên

::: exercise exr:ubg-three-sources {level=1 kind=computation}
Một phép chuẩn độ có ba nguồn: chất chuẩn với 0,5 phần trăm, điểm cuối với 1,2 phần trăm và dụng cụ thuỷ tinh với 0,3 phần trăm.

(a) Tổng lớn bao nhiêu?

(b) Kết quả là 250 mg. Độ không đảm bảo đo chuẩn của nó là bao nhiêu miligam, và bạn viết kết quả kèm $U$ thế nào?

(c) Hãy tính ba phần đóng góp. Bạn xem bước nào trước?
:::

::: exercise exr:ubg-from-big-u {level=1 kind=computation}
Hãy đổi mỗi dòng chữ in thành một độ không đảm bảo đo chuẩn, kèm đơn vị. Với hai dòng đầu, hãy cho cả giá trị phần trăm.

(a) Một bình định mức: "100 mL ± 0,08 mL".

(b) Một báo cáo thử nghiệm: "25,0 ± 0,6 mg/L, hệ số phủ 2, khoảng 95 phần trăm".

(c) Một giấy chứng nhận của sodium chloride: "99,835 % ± 0,020 %, $k = 2$" [@srm919b].

(d) Một cuốn sổ ghi: "14,21; 14,29 và 14,25 mL, trung bình 14,25 mL".
:::

::: exercise exr:ubg-which-rules {level=1 kind=data}
@fig:ubg-problem-rules có các nguồn của ba phương pháp, vẽ thành hình vuông, tính bằng phần trăm.

(a) Hãy ước lượng tổng của mỗi phương pháp từ hình vẽ, rồi tính nó.

(b) Trong phương pháp nào thì chia đôi một nguồn có ích nhất? Ở đó tổng giảm bao nhiêu?

(c) Với phương pháp nào, bạn sẽ nói với người đứng đầu phòng thí nghiệm rằng "một thứ mới thì không đủ"?
:::

::: figure fig:ubg-problem-rules {fig=a1-13-problem-which-rules width=1}
Dùng cho @exr:ubg-which-rules. Ba phương pháp, mỗi phương pháp với các nguồn của nó vẽ thành hình vuông. Số trong một hình vuông là độ dài cạnh của nó, tính bằng phần trăm.
:::

## Hai ý cùng một lúc

::: exercise exr:ubg-two-laboratories {level=2 kind=data}
Ba phòng thí nghiệm nhận các viên thuốc của cùng một hộp (@fig:ubg-problem-two). Phòng thí nghiệm A tìm được 496 ± 8 mg, B 487 ± 6 mg và C 484 ± 4 mg.

(a) A và B có khớp nhau không? Hãy tính hiệu và $U$ của nó.

(b) A và C có khớp nhau không? Hai thanh của chúng chạm nhau ở 488 mg. Chạm nhau đã đủ chưa?

(c) Cả ba mua iodine ở cùng một cửa hàng, và nó đến từ cùng một chai. Bạn sẽ thay đổi con số nào, và theo hướng nào?
:::

::: figure fig:ubg-problem-two {fig=a1-13-problem-two-laboratories width=1}
Dùng cho @exr:ubg-two-laboratories. Ba kết quả cho một hộp thuốc, với các thanh cho $k = 2$.
:::

::: exercise exr:ubg-find-the-lie {level=2 kind=data}
@fig:ubg-problem-lie cho thấy trang cuối của một báo cáo về độ cứng của một thứ nước. Có một dòng không thể đúng, dù phòng thí nghiệm đã làm gì đi nữa.

(a) Đó là dòng nào? Bạn không cần máy tính để thấy nó.

(b) Người viết đã tính cái gì thay cho con số đúng?

(c) Hãy tính lại dòng ấy, rồi tính kết quả kèm $U$.
:::

::: figure fig:ubg-problem-lie {fig=a1-13-problem-lie-thirteen width=1}
Dùng cho @exr:ubg-find-the-lie. Bảng thành phần cho một độ cứng của nước. Một con số là lời nói dối.
:::

::: exercise exr:ubg-juice-from-a-line {level=2 kind=data}
Vitamin C trong một thứ nước quả được đo bằng một đường chuẩn. Độ dốc là $B = 0{,}0400$ L/mg, và các điểm có độ phân tán $s = 0{,}0015$. Có $N = 6$ mẫu chuẩn với trung bình 5 mg/L, và $S_{cc} = 70$ mg²/L². Nước quả được pha loãng 100 lần và đọc một lần. Nó nằm ở 4,25 mg/L.

(a) Hãy dùng @eq:cal-read-back để tìm độ không đảm bảo đo chuẩn của 4,25 mg/L, và đổi nó ra phần trăm.

(b) Việc pha loãng có 0,5 phần trăm. Các hộp của thứ nước quả này khác nhau 1,5 phần trăm, như có người đã tìm ra bằng một phương pháp khác tốt hơn. Hãy gộp cả ba cho "lượng vitamin trong một hộp nước quả này", và cho kết quả kèm $U$.

(c) Đường chuẩn có phần đóng góp nào? Có đáng đọc mỗi cốc bốn lần không?

(d) Một người bạn đo mười hộp bằng đường chuẩn *của bạn* và thấy chúng có độ phân tán 1,8 phần trăm. Bạn ấy lấy con số 1,8 này rồi cộng thêm đường chuẩn của câu (a) một lần nữa. Sai ở đâu?
:::

::: exercise exr:ubg-story-to-bones {level=2 kind=context views=true}
Đây là một câu chuyện. "Một ngày chủ nhật tháng Bảy, tôi lấy một chai nước từ giếng của dì tôi. Nó đứng trong ô tô đến thứ ba. Rồi tôi lấy 10 mL bằng một pipette và cho thêm bột trong gói vào. Chất lỏng chuyển sang màu hồng, và dụng cụ so màu hồng ấy với bốn cốc mà tôi đã pha từ một viên nén có nitrate. Tôi đọc hai lần: 41 và 43 mg/L. Vậy cái giếng có 42 ± 1 mg/L."

(a) *Hãy vẽ* dải bảy động từ, và treo mỗi thứ trong câu chuyện dưới động từ của nó.

(b) *Hãy vẽ* bộ xương, với ít nhất năm cái xương lớn.

(c) *Hãy viết các con số.* Con số "± 1" đến từ cái xương nào? Hãy cho hai cái xương một con số mà bạn bảo vệ được, và viết một dấu hỏi ở những cái khác.

(d) Những cái xương nào không thể tìm ra được, dù có đọc chai này một trăm lần?
:::

::: exercise exr:ubg-ratio-of-two {level=2 kind=computation}
Một phòng thí nghiệm đo hai nhãn hiệu trong một ngày với một chai iodine. Nhãn hiệu 1 có 496,0 mg và nhãn hiệu 2 có 478,1 mg. Các nguồn là iodine với 0,30, điểm cuối với 0,60 và dụng cụ thuỷ tinh với 0,10 phần trăm cho cả hai. Các lần lặp lại có 0,40 phần trăm cho nhãn hiệu 1 và 0,60 cho nhãn hiệu 2.

(a) Tỉ số của nhãn hiệu 2 so với nhãn hiệu 1 là bao nhiêu?

(b) Nguồn nào chắc chắn triệt tiêu? Hãy tính độ không đảm bảo đo của tỉ số.

(c) Nhãn hiệu 2 có thật sự ít hơn không?

(d) Cùng một người đã làm mọi điểm cuối trong một buổi chiều. Độ không đảm bảo đo lớn bao nhiêu nếu điểm cuối cũng triệt tiêu? Phòng thí nghiệm có thể thử bằng cách nào xem điều đó có đúng không?
:::

::: exercise exr:ubg-good-enough-for-whom {level=2 kind=context}
Kết quả là 496 ± 8 mg. Ba người hỏi về nó.

- Một người mua muốn biết hộp thuốc có gần đúng như nhãn ghi không.
- Một thanh tra có một quy định: trung bình của một hộp phải có ít nhất 97,5 phần trăm của con số 500 mg trên nhãn.
- Nhà máy muốn thấy ngay khi máy đóng thuốc trôi đi 1 phần trăm.

(a) Kết quả đủ tốt cho ai? Hãy trả lời cho từng người, kèm một con số.

(b) Một trong ba người không cần đến giá trị *tuyệt đối*. Những cái xương nào ra khỏi câu hỏi của người ấy?

(c) Thanh tra gặp một hộp có 489 ± 8 mg. Ông ấy được nói gì, và không được nói gì?
:::

## Cho một buổi tối dài

::: exercise exr:ubg-a-third {level=3 kind=derivation}
Định luật của chương này nói: một nguồn nhỏ hơn một phần ba nguồn lớn nhất thêm vào tổng chưa đến 6 phần trăm.

(a) Hãy chứng tỏ điều đó. Bắt đầu với hai nguồn, $u_1$ và $u_2 = x u_1$, và tìm tổng dưới dạng một bội số của $u_1$.

(b) Còn có những nguồn khác nữa, với tổng các bình phương là $R$. Hãy chứng tỏ rằng khi ấy nguồn nhỏ còn thêm vào ít hơn nữa.

(c) Cần bao nhiêu nguồn, mỗi nguồn bằng một phần ba nguồn lớn nhất, để tổng lớn gấp một lần rưỡi nguồn lớn nhất?

(d) Từ $x$ nào trở xuống thì nguồn nhỏ thêm vào chưa đến 1 phần trăm?
:::

::: exercise exr:ubg-when-to-stop {level=3 kind=derivation}
Một phương pháp có độ phân tán $s$ cho một lượt đo đơn lẻ, và tất cả các nguồn khác gộp lại có $u_0$. Bạn làm $n$ lượt và lấy trung bình.

(a) Hãy viết tổng thành một hàm số của $n$. Ở $n$ nào thì các lần lặp lại nặng bằng tất cả phần còn lại?

(b) Với các viên thuốc, $s = 0{,}90$ phần trăm. Hãy tìm $n$ này khi bạn so các lần lặp lại chỉ với iodine, và khi bạn so chúng với cả ba nguồn khác.

(c) Hãy tìm $n$ đầu tiên mà từ đó trở đi, thêm một viên thuốc chỉ làm tổng nhỏ đi chưa đến 1 phần trăm của chính nó.

(d) Mỗi viên thuốc tốn 10 đô la, còn việc chia đôi điểm cuối tốn 500 đô la một lần. Phòng thí nghiệm muốn mỗi phép phân tích có tổng 0,70 phần trăm. Sau bao nhiêu phép phân tích thì điểm cuối tự trả đủ tiền cho mình? Hãy lấy các con số của những viên thuốc.
:::

::: exercise exr:ubg-salt-in-the-soup {level=3 kind=estimation}
Có người nấu 2 lít súp với một thìa cà phê gạt bằng muối và một viên nước dùng, và bạn ăn một đĩa. Bạn đã ăn bao nhiêu gam muối, và con số ấy chắc đến đâu?

(a) Hãy vẽ bộ xương. Hãy nghĩ đến cái thìa, viên nước dùng, cái nồi và cái đĩa.

(b) Hãy ước lượng mỗi số đưa vào và độ không đảm bảo đo của nó. Một thìa cà phê muối nặng khoảng 6 g, và một viên nước dùng có khoảng 4 g.

(c) Cái thìa và viên nước dùng thì được *cộng*, còn những thứ khác thì được nhân. Bạn gộp chúng thế nào?

(d) Bạn sẽ dùng dụng cụ nào trong bếp để câu trả lời tốt hơn?
:::

::: exercise exr:ubg-blood-test {level=3 kind=data}
Một chất trong máu của một người khoẻ mạnh lên xuống 5 phần trăm từ ngày này sang ngày khác. Phương pháp của phòng thí nghiệm có 3 phần trăm (@fig:ubg-problem-blood). Mùa xuân, một người có 100 đơn vị, và mùa thu có 109. Các con số này do chúng tôi đặt ra, và đây là một bài về các thanh. Ai có một kết quả thật thì hãy nói chuyện với bác sĩ về nó.

(a) Độ không đảm bảo đo chuẩn của hiệu lớn bao nhiêu, tính bằng phần trăm? Hãy lấy cả bốn nguồn.

(b) Con số 109 có phải là dấu hiệu cho thấy điều gì đó đã thay đổi không?

(c) Phòng thí nghiệm mua một dụng cụ có 1 phần trăm thay cho 3. Nó giúp người này được bao nhiêu?

(d) Sự thay đổi phải lớn bao nhiêu thì hai lần xét nghiệm đơn lẻ mới cho thấy được với $k = 2$? Người ấy và bác sĩ có thể làm gì để thấy những thay đổi nhỏ hơn mà không cần dụng cụ mới nào?
:::

::: figure fig:ubg-problem-blood {fig=a1-13-problem-blood-test width=1}
Dùng cho @exr:ubg-blood-test. Một người thay đổi bao nhiêu từ ngày này sang ngày khác, và phương pháp phân tán bao nhiêu, vẽ thành các thanh dài một độ không đảm bảo đo chuẩn.
:::

::: exercise exr:ubg-squared {level=3 kind=derivation views=true}
Một muối tách ra thành hai ion với lượng bằng nhau. Trong dung dịch bão hoà của nó, mỗi ion có nồng độ $c$, và hằng số của muối là $K_\mathrm{sp} = c^2$. Nồng độ được biết đến 2 phần trăm.

(a) *Hãy vẽ* một hình vuông có cạnh $c$, và bên cạnh là một hình có cạnh $c(1 + \delta)$. Những phần nào là mới? Chúng lớn bao nhiêu khi $\delta = 0{,}02$?

(b) *Hãy suy ra* độ không đảm bảo đo tương đối của $K_\mathrm{sp}$. Một người bạn nói: "Hai thừa số, mỗi cái 2 phần trăm, vậy $\sqrt{2^2 + 2^2} = 2{,}8$ phần trăm." Lỗi ở đâu?

(c) *Hãy quay ngược lại.* Một bảng có $K_\mathrm{sp}$ với 10 phần trăm. Bạn biết $c$ chắc đến đâu?

(d) *Hãy nói bằng lời*, không có công thức: khi nào thì hai thừa số cộng thẳng sai lệch của chúng?
:::

::: exercise exr:ubg-promise {level=3 kind=context}
Một cửa hàng muốn in một lời hứa lên hộp thuốc và xin phòng thí nghiệm một câu. Phòng thí nghiệm có kết quả của mình, 496 ± 8 mg cho trung bình, và năm viên thuốc, với độ phân tán 4,5 mg.

(a) "Mỗi viên có ít nhất 490 mg." Hãy lấy các con số như chúng vốn có, và một hình chuông cho các viên thuốc. Trong một trăm viên, khoảng bao nhiêu viên sẽ phá vỡ lời hứa này, nếu trung bình thật là 496 mg?

(b) Hãy cho $U$ của *một viên đơn lẻ* trong hộp này, lấy ra một cách ngẫu nhiên. Bạn gộp hai độ không đảm bảo đo nào?

(c) Hãy viết một lời hứa mà phòng thí nghiệm có thể kí, cho trung bình, và một lời hứa cho một viên đơn lẻ.

(d) Cửa hàng hỏi: "Chúng tôi dùng câu này cho hộp của tháng sau được không?" Động từ nào của dải trả lời câu hỏi này?
:::
