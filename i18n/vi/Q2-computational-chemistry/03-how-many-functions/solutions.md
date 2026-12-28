---
title: Lời giải
source: content/Q2-computational-chemistry/03-how-many-functions/solutions.md
source_hash: "e5c942fe"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bas-bells
1. B có nhiều hình chuông hơn. Đỉnh của nó ở hạt nhân cao hơn, và ở xa nó đi gần đường nét đứt lâu hơn. Ở giữa thì bạn không thấy khác nhau.
2. Mỗi hàm là một bó ba, nên có 21 hình chuông.
3. Các ma trận đếm bó. Một bó có một hàng và một cột, dù bên trong là hai hay mười hình chuông. Các hình chuông tốn thời gian ở chỗ tích phân.
:::

::: answer chk:bas-count
1. Trong 6-31G\*, các nguyên tử nặng có 42 hàm, các nguyên tử hydrogen có 12, cộng lại là 54. Trong cc-pVDZ là 42 và 30, cộng lại là 72. Trong cc-pVTZ là 90 và 84, cộng lại là 174. STO-3G có 15 và 6, cộng lại là 21.
2. Số 3 là một bó ba hình chuông cho mỗi orbital ở ngoài. Số 1 là một hình chuông đơn, thứ hai, cho mỗi orbital ở ngoài. Ngôi sao thêm một bộ loại d vào mỗi nguyên tử nặng.
3. $4 + 3 \times 3 = 13$.
4. 6-31G\*\* và cc-pVDZ. Trong 6-31G\*, chỉ các nguyên tử nặng được loại cao hơn, còn STO-3G chỉ có những gì nguyên tử tự do cần.
:::

::: answer chk:bas-settled
1. Chỉ trong A. Bước cuối của nó là 0,5 phần trăm. Trong B là 9 phần trăm và trong C là 8 phần trăm. Trong D, con số đứng yên, nhưng hai bộ cuối không phải là hai bậc của cùng một cái thang. Chúng là hai bộ cùng cỡ, và việc chúng khớp nhau chẳng nói lên bao nhiêu.
2. Không. cc-pVDZ không nằm trong 6-311++G\*\*, nên không có định luật nào ở đây. Bộ lớn có nhiều hàm hơn và hàm tốt hơn, và vì thế năng lượng của nó thấp hơn.
3. "Với bộ kế tiếp thì nó thay đổi bao nhiêu?" Một con số khớp với phép đo vẫn chưa chứng tỏ được gì, vì sai số của bộ hàm và sai số của phương pháp có thể triệt tiêu nhau.
:::

::: answer chk:bas-star-or-plus
1. Góc của ammonia cần các hàm để nghiêng. Electron thêm vào của chlorine cần các hàm rộng. Liên kết của ethane trong def2-TZVP đã có đủ những gì nó cần. Phản ứng của nước với một điện trường trong cc-pVTZ cần các hàm rộng. Cặp phân tử nước trong 6-31G cần cả hai, và trước hết là các hàm để nghiêng.
2. Xuống, từ 2,63 đến 2,22 D. Đó là hướng về điểm cuối của cái thang.
3. Không có gì kéo đám mây của nó sang một bên, nên đám mây tốt nhất là đám mây tròn. Một hàm loại p sẽ làm nó nghiêng, và trọng số tốt nhất cho hàm ấy là không.
:::

::: answer chk:bas-ghost
1. Với tổng counterpoise, bạn cần 1, 3 và 5: cả cặp, và mỗi phân tử với các hàm của cả hai. Cách trừ thẳng lấy 1, 2 và 4. Lần chạy 6 có hạt nhân của một phân tử và chỉ có hàm của phân tử kia, và chẳng ai cần nó.
2. Với HF thì không. Khi có thêm hàm của bạn mình, năng lượng của một phân tử hạ xuống hoặc giữ nguyên. Vì vậy tổng trừ thẳng luôn thấp bằng hoặc thấp hơn tổng đã hiệu chỉnh.
3. Món vay là 7 kJ/mol. Trung bình là −20,5 kJ/mol. Hai tổng cách nhau 7 nghĩa là bộ hàm này nhỏ so với câu hỏi.
:::

::: answer chk:bas-end
1. A cần cc-pVTZ, và cc-pVQZ là phép thử: nó làm con số thay đổi 1,0. B cần cc-pV5Z. Bước cuối là 1,5, và sau nó có thể vẫn còn thiếu chừng ấy. Vậy hãy dừng ở đó, và viết 1,5 bên cạnh con số của bạn. Ở cc-pVQZ, bạn có thể còn cách điểm cuối 3. C có thể ở lại cc-pVDZ, vì bậc kế tiếp chỉ làm nó thay đổi 0,4.
2. $E_\infty = (64 \times (-109) - 27 \times (-100))/37 = -115{,}6$.
3. Các hàm của một mạch nằm trên cùng những loại nguyên tử như các hàm của propane. Vì vậy sai số của bộ hàm trong propane cho bạn biết phải chờ đợi loại sai số nào, và nó lớn bao nhiêu cho mỗi nguyên tử carbon.
:::

## Những bước đầu tiên

::: solution exr:bas-count-three
*(a)* 8; 20; 29 và 72.

*(b)* Hai nguyên tử nặng và bốn nguyên tử hydrogen: 14; 36; 48 và 116.

*(c)* Ba nguyên tử nặng và tám nguyên tử hydrogen: 23; 58; 82 và 202.

*(d)* Trong cc-pVTZ là $8 \times 14/202 = 55$ phần trăm, trong cc-pVDZ là $8 \times 5/82 = 49$ phần trăm. Trong một hydrocarbon, các nguyên tử hydrogen tốn bằng các nguyên tử carbon hoặc hơn.
:::

::: solution exr:bas-star-or-plus
*(a)* Hàm để nghiêng. *(b)* Hàm rộng. *(c)* Hàm rộng trước đã; 6-31G\* có hàm để nghiêng trên carbon và không có trên hydrogen. *(d)* Không thiếu gì. *(e)* Cả hai: hàm rộng, và cả những loại cao hơn, vì hai đám mây phải nghiêng về phía nhau ở tận ngoài xa. Ở đó món vay cũng lớn.
:::

::: solution exr:bas-which-label
*(a)* Hai hàm: một bó ba hình chuông và một hình chuông đơn. Bốn hình chuông.

*(b)* 6-31G. STO-3G có một hàm. 6-31G\*\* và cc-pVDZ có cả hàm loại p trên hydrogen, mà bảng thì không có.

*(c)* Hình chuông đơn có số mũ 0,16128. Một ion $\ce{H-}$ giữ electron thứ hai rất yếu, và hình chuông này quá hẹp cho electron ấy. Bộ hàm cần một hàm rộng, như trong 6-31++G.
:::

::: solution exr:bas-second-star
*(a)* Một bộ loại p trên mỗi nguyên tử hydrogen, $2 \times 3 = 6$ hàm.

*(b)* $0{,}01350 \times 2625{,}5 = 35{,}4$ kJ/mol.

*(c)* Ngôi sao thứ nhất làm năng lượng hạ $0{,}02514 \times 2625{,}5 = 66{,}0$ kJ/mol, tức 13,2 cho mỗi hàm. Với ngôi sao thứ hai là 5,9 cho mỗi hàm.

*(d)* Không. Moment lưỡng cực thay đổi −0,41 D với ngôi sao thứ nhất và −0,04 D với ngôi sao thứ hai. Ở đây thứ tự giống nhau, nhưng không có định luật nào nói rằng phải như thế.
:::

::: solution exr:bas-methods-paragraph
*(a)* Chẳng hạn: bộ hàm không có hàm rộng, mà ion và cặp phân tử lại cần chúng. Một phương pháp "đã được thử kĩ" vẫn có thể có món vay lớn trong một bộ hàm nhỏ. Bốn chữ số của một moment lưỡng cực chẳng có nghĩa gì nếu bộ kế tiếp làm thay đổi chữ số thứ hai. Và B3LYP không có lực hút tầm xa trong công thức của nó.

*(b)* Hai phân tử của cặp, mỗi phân tử với các hàm của cả hai. Điều này cho thấy món vay lớn bao nhiêu.

*(c)* Chẳng hạn: "Trong def2-TZVPD, năng lượng liên kết là từng này, khi có và khi không có hiệu chỉnh counterpoise, và thay đổi so với bộ nhỏ hơn là từng này."
:::

## Một cây bút chì và một chút thời gian

::: solution exr:bas-one-fit-for-all
*(a)* $\mathrm e^{-g(\zeta r)^2} = \mathrm e^{-(\zeta^2g)r^2}$. Các trọng số giữ nguyên, vì hình chuông nào cũng hẹp đi cùng một số lần.

*(b)* $130{,}709/2{,}22767 = 58{,}68$; $23{,}8089/0{,}40577 = 58{,}68$; $6{,}44361/0{,}10982 = 58{,}67$. Cả ba có cùng một tỉ số.

*(c)* $\zeta = \sqrt{58{,}68} = 7{,}66$. Hạt nhân của oxygen có số điện tích 8, và electron kia của lớp che đi một phần nhỏ.

*(d)* $3{,}42525/2{,}22767 = 1{,}5376$, vậy $\zeta = 1{,}24$. Trong phân tử, đám mây của hydrogen chặt hơn trong nguyên tử tự do. Bộ hàm này được làm cho phân tử.
:::

::: solution exr:bas-two-rungs
*(a)* Bước cuối là 0,015, và còn thiếu 73 phần trăm của nó (@sec:bas-trust). Vậy −0,291 là phỏng đoán tốt.

*(b)* $E_\infty = (64 \times (-0{,}28000) + 27 \times 0{,}26500)/37 = -0{,}29095\ E_\mathrm{h}$.

*(c)* $0{,}01095 \times 2625{,}5 = 28{,}7$ kJ/mol. Bước cuối là 39,4 kJ/mol, vậy vẫn còn thiếu hơn hai phần ba của một bước cuối.

*(d)* $A = (E_3 - E_\infty) \times 27 = 0{,}7005$. Với $X = 5$, công thức cho $-0{,}29095 + 0{,}7005/125 = -0{,}28534\ E_\mathrm{h}$. Giá trị tính được là −0,28530. Như vậy là khớp tốt.

*(e)* $(125 \times (-0{,}28530) + 64 \times 0{,}28000)/61 = -0{,}29086\ E_\mathrm{h}$. Nó cao hơn giới hạn thứ nhất 0,2 kJ/mol. Giới hạn thứ hai tốt hơn, vì nó dựa trên những bậc cao hơn. Việc hai giới hạn khớp nhau đáng giá hơn riêng từng cái.
:::

::: solution exr:bas-jumping-dipole
*(a)* Hàm rộng. Có chúng thì hai bộ của hai họ khác nhau khớp nhau đến 0,002 D, không có chúng thì hai bộ lệch nhau 0,133 D.

*(b)* Lấy 1,985 D làm điểm cuối. Anna còn cách 0,17 D và Ben còn cách 0,04 D.

*(c)* Anna. Năng lượng của cô thấp hơn 4,9 kJ/mol, mà moment lưỡng cực của cô lại kém hơn. Năng lượng không cho bạn biết một con số khác tốt đến đâu.

*(d)* Giá trị đo được chứa cả những gì HF bỏ ra ngoài, và không bộ hàm nào đưa thứ đó vào được. Câu hỏi là bộ hàm tốt đến đâu, và thước đo cho điều này là điểm cuối của cái thang HF. Ben ở gần điểm ấy hơn, nên anh đúng vì một lí do khác.
:::

::: solution exr:bas-too-strong
*(a)* Món vay là 14,5; 5,6 và 2,4 kJ/mol. Trung bình là −23,75; −22,2 và −21,6 kJ/mol.

*(b)* Giữa −22,8 và −20,4 kJ/mol, nếu cả hai tổng tiếp tục đi theo hướng mà chúng đã đi cho đến nay. Tổng trừ thẳng đi lên, tổng counterpoise đi xuống. Trong trung bình, hai chuyển động chống lại nhau, nên cả thảy nó chỉ dời 2,2 kJ/mol, còn tổng trừ thẳng dời 8,2.

*(c)* Trừ thẳng: $(64 \times (-22{,}8) + 27 \times 25{,}0)/37 = -21{,}2$ kJ/mol. Counterpoise: $(64 \times (-20{,}4) + 27 \times 19{,}4)/37 = -21{,}1$ kJ/mol. Chúng khớp nhau trong vòng 0,1 kJ/mol. Ta đã giả định rằng phần còn thiếu của một năng lượng *liên kết* cũng giảm theo lập phương. Quy tắc này được làm cho phần tương quan, mà ở đây trong tổng còn có HF. Việc hai con đường gặp nhau nói đỡ cho giả định ấy, nhưng đó không phải là điều chắc chắn.

*(d)* Trước hết hãy đòi hai phân tử đơn lẻ với các hàm của cả cặp, trong cùng bộ hàm. Khi đó tổng counterpoise cho biết món vay lớn bao nhiêu. Ở đây nó gần bằng một nửa con số. Một lần chạy ở bậc kế tiếp thì đáng giá hơn, và cũng đắt hơn.
:::

::: solution exr:bas-one-rises-one-falls
*(a)* Trong hình vẽ, con đường cũ là một đường nằm trong một xứ rộng hơn có những ngọn đồi. Điểm thấp nhất của cả xứ không thể cao hơn điểm thấp nhất của đường ấy, vì đường ấy thuộc về xứ.

*(b)* Chẳng hạn: "Tôi chọn sắc xám của các ô vuông sao cho bức hình giống cái tách nhất có thể. Có nhiều ô hơn thì lúc nào tôi cũng làm được ít nhất là tốt như trước. Nhưng chiều cao của cái tách trong bức hình thì tôi chưa bao giờ tối ưu hoá. Với ít ô, nó có thể tình cờ đúng, và với nhiều ô hơn thì nó lại tệ đi."

*(c)* Moment lưỡng cực được tính từ cách trộn tốt nhất, sau cuộc tìm kiếm. Nó là một trung bình trên cả đám mây, không phải một giá trị thấp nhất.

*(d)* Nói rằng bạn không biết con số nào là đúng. Trong chương này không có con số nào như thế.
:::

::: solution exr:bas-count-cube
*(a)* $X = 2$: ba s, hai bộ p, một bộ d, 3s2p1d. $X = 3$: 4s3p2d1f. Cả hai khớp với bảng của @sec:bas-count.

*(b)* $\tfrac16 \times 3 \times 4 \times 7 = 14$, $\tfrac16 \times 4 \times 5 \times 9 = 30$, $\tfrac16 \times 5 \times 6 \times 11 = 55$, $\tfrac16 \times 6 \times 7 \times 13 = 91$.

*(c)* $91 + 2 \times 55 = 201$.

*(d)* Cả hai đi theo lập phương. Vậy muốn sai số còn một phần mười, bạn cần khoảng mười lần nhiều hàm hơn, và một bước tăng theo $K^4$ lâu gấp mười nghìn lần. Vì thế @eq:bas-two-rungs được ưa chuộng đến vậy.
:::

## Cho một buổi tối dài

::: hint exr:bas-one-night
Một đêm chứa được bao nhiêu lần 10 s? Căn bậc bốn của con số ấy là thừa số cho $K$.
:::

::: solution exr:bas-one-night
*(a)* Mười giờ là 36 000 s, gấp 3600 lần 10 s. Căn bậc bốn của 3600 là 7,75. Vậy là $7{,}75 \times 72 = 558$ hàm.

*(b)* Ethanol có 345 hàm trong cc-pVQZ và mất $(345/72)^4 \times 10\ \mathrm s = 5300$ s, khoảng một giờ rưỡi. Trong cc-pV5Z nó có $3 \times 91 + 6 \times 55 = 603$ hàm và cần 14 giờ. Vậy đó là cc-pVQZ.

*(c)* cc-pVTZ và cc-pVQZ cho cả hai hình dạng. Bốn lần chạy mất khoảng 3 giờ. Thay đổi của *hiệu số* khi đi từ bộ này sang bộ kia cho bạn biết như thế đã đủ chưa.

*(d)* Trong cc-pVQZ, thời gian dài gấp 81 lần, khoảng 5 ngày. Trong cc-pVTZ, nó là $(174/72)^4 \times 10\ \mathrm s \times 81 = 28\,000$ s, 8 giờ cho một hình dạng. Vậy hãy lấy cc-pVDZ và cc-pVTZ cho phân tử lớn trong hai đêm, và thử cc-pVQZ trên ethanol.
:::

::: hint exr:bas-loan-grows
Hãy so món vay với một con số không tăng theo mạch, chẳng hạn với 2 hay 3 kJ/mol giữa hai hình dạng.
:::

::: solution exr:bas-loan-grows
*(a)* Sức hút là 8, 24 và 80 kJ/mol, còn món vay là 6, 18 và 60 kJ/mol.

*(b)* Món vay luôn bằng 75 phần trăm sức hút. Nhưng người ta không so sức hút với chính nó. Người ta so nó với cái giá của một chỗ gập hoặc với một hình dạng khác, và những thứ này chỉ là vài kJ/mol. Món vay 6 kJ/mol có thể vẫn để nguyên thứ tự của hai hình dạng. Món vay 60 kJ/mol thì đảo ngược nó.

*(c)* Hình dạng gập, khoảng $6 \times 3 = 18$ kJ/mol.

*(d)* Hai nửa liên kết với nhau. Nếu bạn mang một nửa đi, bạn cắt một liên kết, và phần còn lại là một phân tử khác. Bạn có thể lấy một bộ hàm lớn hơn và xem hiệu số của hai hình dạng dời đi thế nào. Hoặc bạn tính hai mạch ngắn hơn, tách rời, nằm cạnh nhau, có và không có nguyên tử ma, và từ đó biết món vay lớn bao nhiêu cho mỗi cặp nhóm.
:::

::: hint exr:bas-another-method
Trong HF, mỗi electron chỉ cảm nhận đám mây trung bình của các electron khác. Trong một phương pháp để cho hai electron tránh nhau thì chúng làm gì? Hãy nhìn @fig:lev-mean-cloud.
:::

::: solution exr:bas-another-method
*(a)* Ở một khoảnh khắc, hai electron của một cặp thường ở hai phía đối nhau của đám mây: trái và phải, gần và xa, hoặc mỗi electron ở một bên của trục. Để mô tả một vùng nhỏ mà một electron để trống cho electron kia, cần những hàm đổi dấu nhiều lần hơn: d, f và g.

*(b)* Bộ hàm được chọn để làm cho một con số nhỏ đi, năng lượng của một định thức. Những hàm chỉ giúp cho phần tương quan thì chẳng có trọng lượng gì trong lựa chọn ấy.

*(c)* Nhất quán về tương quan. Mỗi bậc thêm cùng lúc những hàm mang lại lượng năng lượng tương quan xấp xỉ nhau.

*(d)* Mật độ thì trơn và không có lỗ hổng cho từng electron. Vì vậy người ta chờ đợi rằng một phiếm hàm ít cần các loại cao hơn. Phép thử: lấy phiếm hàm và CCSD(T), mỗi phương pháp trong ba bậc của cùng một họ, cho một phân tử nhỏ. Với cả hai, hãy nhìn thay đổi của một năng lượng phản ứng từ bậc này sang bậc khác.
:::

::: hint exr:bas-find-the-set
Hai ẩn số, nguyên tử nặng và nguyên tử hydrogen, và hai lần đếm. Carbon và oxygen được số hàm như nhau.
:::

::: solution exr:bas-find-the-set
*(a)* Gọi $a$ là số hàm của nguyên tử nặng và $b$ là số hàm của hydrogen. $a + 4b = 34$ và $a + 2b = 24$ cho $b = 5$ và $a = 14$. Đó là 3s2p1d và 2s1p, hoặc một bộ có cùng số hàm: 6-31G\*\*, cc-pVDZ và def2-SVP.

*(b)* Ở hình dạng của chúng tôi, 6-31G\*\* cho −76,0226, cc-pVDZ cho −76,0268 và def2-SVP cho −75,9610 $E_\mathrm{h}$. Vậy nhiều khả năng là 6-31G\*\*. Một hình dạng hơi khác làm năng lượng thay đổi ít hơn nhiều so với 0,004 giữa hai bộ đầu, trừ khi hình dạng ấy tồi.

*(c)* Mỗi nguyên tử nặng thêm một hàm. Chương trình đã lấy sáu hàm loại d chứ không phải năm.

*(d)* Tên của bộ hàm, số hàm, đã dùng năm hay sáu hàm loại d, chương trình cùng phiên bản của nó, và hình dạng.
:::
