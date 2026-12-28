---
title: Lời giải
source: content/Q2-computational-chemistry/12-how-wrong-is-it/solutions.md
source_hash: "09a1f44a"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:err-judge
1. A và D công bằng. B so một năng lượng $E$ với một năng lượng Gibbs. C so một lò xo lí tưởng với một dải phổ. E có hai nhiệt độ. F có một phân tử trong pha khí ở một bên và một chất lỏng ở bên kia.
2. $d = -3$. Hãy đổi dấu mọi con số trước khi chép vào danh sách của bạn.
3. Chương trình trả lời cho một lò xo lí tưởng, nên $d = 2450 - 2358{,}6 = +91$ cm⁻¹. Đặt cạnh dải phổ thì nó trông như +120.
4. Phép đo biết thiên nhiên với mọi hiệu ứng nhỏ của nó, và chỉ phép đo mới cho thấy được cả một lí thuyết đã bỏ sót điều gì. Phép tính thì có thể có cùng một cấu trúc đứng yên như phép tính của bạn, nên khoảng chênh là sai số của phương pháp và không là gì khác.
:::

::: answer chk:err-numbers
1. ME $= 0$, MAE $= 10/4 = 2{,}5$, RMSE $= \sqrt{34/4} = 2{,}9$, và trường hợp tệ nhất là 4.
2. Người thứ nhất cộng nhiều phân tử lại, nên các sai số trái dấu triệt tiêu nhau, và người ấy cần ME. Người thứ hai có một phân tử và cần trường hợp tệ nhất, hoặc độ lớn mà 95 trong 100 sai số không vượt qua. Người thứ ba muốn biết một sai số thường gặp nên lấy MAE.
3. Mọi sai số cùng một dấu, là dấu cộng. Phương pháp lúc nào cũng cao quá. Nếu các sai số còn gần bằng nhau nữa thì hãy trừ đi 5,0, hoặc chỉ dùng phương pháp cho các hiệu.
4. Sai số của cả hai phương pháp cho từng phân tử trong 15 phân tử. Hãy xem hiệu của hai độ lớn ở mỗi phân tử và độ phân tán của các hiệu ấy. Hai số trung bình không đủ để quyết định, vì mỗi số có độ không đảm bảo khoảng 0,6.
:::

::: answer chk:err-cancels
1. $12 - 9 = +3$ kJ/mol, và $12 - (-9) = +21$ kJ/mol.
2. B có liên kết bằng nhau: hai $\ce{C-C}$ và mười hai $\ce{C-H}$ ở mỗi vế. A biến một $\ce{C=C}$ thành hai $\ce{C-C}$. C làm đứt $\ce{H-H}$ và một $\ce{C-O}$. Hãy sửa C bằng cách thay $\ce{H2}$ bằng $\ce{H2O}$: $\ce{CH3OCH3 + H2O -> 2 CH3OH}$ có sáu $\ce{C-H}$, hai $\ce{C-O}$ và hai $\ce{O-H}$ ở mỗi vế.
3. $\sqrt{16 + 16 - 2 \times 0{,}5 \times 16} = 4$ kJ/mol, bằng với một phân tử. Ở $r = 0{,}5$ thì không được gì và cũng không mất gì.
4. Ethanol và ethyl acetate. Sai số của chúng là +6,7 và −3,4, còn hiệu sai 10,1 kJ/mol, nhiều hơn từng chất.
:::

::: answer chk:err-list
1. Các alkane nói được về một alkane dài hơn, nhưng hãy xem sai số có lớn lên theo cỡ không. Các phân tử trung hoà không nói gì về một ion. Các cặp phân tử tựa vào nhau không nói gì về một con đèo. Các amine nói được về một amine mới.
2. "Sai số là bao nhiêu với những phân tử không góp phần vào phép khớp?" Nếu không có danh sách như thế, hãy lần lượt bỏ từng phân tử ra và lần nào cũng khớp lại.
3. $(30 \times 6{,}0 - 10 \times 2{,}8)/40 = +3{,}8$ kJ/mol. Chương trình vẫn thế, mà sai số trung bình đã tăng gần gấp ba.
4. Vì phân tử được bỏ ra lại là một alkane. Phép thử cho thấy các alkane đoán trước một alkane tốt đến đâu, và nó không bao giờ gặp một alcohol.
:::

::: answer chk:err-interval
1. Theo thứ tự trong hình: độ không đảm bảo của trung bình, độ lệch chuẩn của danh sách, độ không đảm bảo của phép đo, phần ngẫu nhiên trong một lần chạy, và khoảng cho một phân tử mới. Chỉ cái cuối cùng dùng được ngay. Cái thứ hai dùng được nếu bạn nhân nó với khoảng hai.
2. $t = 2{,}3$ cho mười trường hợp, nên $2{,}26 \times 1{,}5 \times \sqrt{1{,}1} = 3{,}6$. Trừ đi sai số trung bình: $-30{,}0 + 2{,}0 = -28{,}0 \pm 3{,}6$ kJ/mol.
3. Chỉ một chút. Thừa số $t\sqrt{1 + 1/n}$ đi từ 2,37 xuống 1,96, còn $s$ gần như giữ nguyên. Vậy 3,6 thành khoảng 2,9 kJ/mol. Trung bình được biết tốt hơn nhiều, nhưng phân tử tiếp theo vẫn phân tán.
4. Khoảng ấy giả định rằng phân tử mới ra từ cùng cái túi với các phân tử cũ. Một alcohol có nhóm $\ce{O-H}$, mà không alkane nào có. Công thức không thể biết điều này.
:::

::: answer chk:err-doubt
1. A: cái bảng. Ba phương pháp khác nhau đồng ý với nhau, và nguồn thì yếu. Hãy mở nguồn, và làm như vậy với vài dòng khớp nhau nữa. B: phương pháp rẻ, vì phương pháp tốt hơn đứng về phía cái bảng. C: không ai. Khoảng chênh nhỏ hơn thanh sai số. D: phép so sánh. Hai con số là của một chất khí và của một chất lỏng. Hãy sửa chuyện này trước.
2. Vì các phép gần đúng của nó chỉ có thể đẩy năng lượng của phân tử về một phía. Dù còn thiếu gì đi nữa, năng lượng thật để tách $\ce{H2}$ ra phải bằng giá trị tính được hoặc lớn hơn. Giá trị đo được lại nhỏ hơn.
3. "Bạn có kiểm tra cả những dòng khớp với phương pháp của bạn không, và bao nhiêu dòng?"
4. Hai năng lượng đo được khác nhau 0,4 kJ/mol. Số ấy nhỏ hơn nhiều so với sai số thường gặp của chương trình, và nhỏ hơn thanh sai số của phép đo.
:::

## Những bước đầu tiên

::: solution exr:err-eight-ketones
*(a)* Tổng là 6,8, nên ME $= 0{,}85$. Tổng các độ lớn là 7,4, nên MAE $= 0{,}93$. Các bình phương cộng lại được 8,46, nên RMSE $= \sqrt{8{,}46/8} = 1{,}03$. Trường hợp tệ nhất là 1,5 kJ/mol.

*(b)* $0{,}85 \le 0{,}93 \le 1{,}03 \le 1{,}5$. Cả bốn số ở gần nhau, vì chỉ có một sai số khác dấu và không sai số nào lớn hơn hẳn phần còn lại.

*(c)* Bây giờ các sai số là +0,35; +0,65; +0,65; +0,25; −0,45; +0,05; −0,35 và −1,15. ME $= 0$, MAE $= 0{,}49$, RMSE $= 0{,}58$, và trường hợp tệ nhất là 1,15.

*(d)* Các sai số còn lại nhỏ hơn 2,5 kJ/mol rất nhiều. Vậy danh sách không nói được bao nhiêu trong đó thuộc về chương trình. Nếu thanh sai số của bảng là đúng, và cả tám chất cùng chung nó, thì ME 0,85 cũng có thể thuộc về cái bảng.
:::

::: solution exr:err-fair-or-not
*(a)* Không công bằng. Trong nhiệt ở 298 K còn có năng lượng điểm không và chuyển động của các phân tử. Hãy cộng chúng vào giá trị tính được.

*(b)* Không công bằng. Dải phổ thấp hơn số sóng của một lò xo lí tưởng. Hãy so với giá trị đo được cho lò xo lí tưởng, nếu người ta đã đo vài dải.

*(c)* Không công bằng. Chất khí có mọi hình dạng cùng một lúc. Hãy tính tất cả chúng rồi lấy trung bình theo phần của mỗi hình dạng.

*(d)* Công bằng. Nó cho thấy sai số của phương pháp rẻ với cấu trúc này, nhưng chỉ đúng đến mức mà phương pháp tốt hơn đúng.

*(e)* Công bằng. Cả hai đều là điểm thấp nhất của đường cong.
:::

::: solution exr:err-two-methods
*(a)* A: ME $= 0$ và MAE $= 3{,}0$. B: ME $= +6{,}0$ và MAE $= 6{,}0$ kJ/mol.

*(b)* Chọn B, rồi trừ 6,0 khỏi kết quả của nó. Các sai số còn lại nằm từ −1 đến +1, với MAE 0,4. Với A thì không có gì để trừ đi.

*(c)* Lại là B. Số +6,0 có mặt trong cả hai phản ứng và mất đi trong hiệu. Các sai số của A có dấu khác nhau, và gặp trường hợp xấu thì cộng lại thành 10.

*(d)* Rằng phản ứng thứ mười một cùng loại với mười phản ứng ấy. Và người ta không được dùng mười phản ứng ấy để làm ra phương pháp.
:::

::: solution exr:err-factor
*(a)* 1,5; 2,2; 7,5 và 56 lần.

*(b)* $RT\ln 2 = 2{,}479 \times 0{,}693 = 1{,}7$ kJ/mol.

*(c)* $T = 5000/(8{,}314 \times 0{,}693) = 868$ K. Khi nóng thì cũng sai số ấy bớt nặng hơn.

*(d)* Thấp quá, 5,7 kJ/mol. Năng lượng Gibbs của các sản phẩm thấp hơn nghĩa là hằng số lớn hơn.
:::

## Hai ý tưởng, hoặc một đồ thị

::: solution exr:err-order
*(a)* Với hai sai số trái dấu, trong tổng thì một phần của số này triệt tiêu một phần của số kia, còn trong tổng các độ lớn thì không có gì triệt tiêu. Nói chung, độ lớn của một tổng không bao giờ lớn hơn tổng các độ lớn, $|\sum d_i| \le \sum |d_i|$. Hãy chia cho $n$.

*(b)* $\frac1n\sum (a_i - \bar a)^2 = \frac1n\sum a_i^2 - 2\bar a\,\frac1n\sum a_i + \bar a^2 = \frac1n\sum a_i^2 - \bar a^2 \ge 0$. Số hạng đầu là RMSE² và $\bar a$ là MAE. Vậy $\mathrm{MAE}^2 \le \mathrm{RMSE}^2$, và cả hai đều dương.

*(c)* Mỗi $d_i^2$ nhiều nhất là bằng bình phương của trường hợp tệ nhất. Vậy trung bình của chúng cũng thế.

*(d)* Khi mọi $(a_i - \bar a)^2$ bằng không. Khi đó mọi sai số có cùng độ lớn, và chỉ dấu của chúng có thể khác nhau.
:::

::: solution exr:err-gap-of-two
*(a)* $s = 6\sqrt{2(1-r)}$ cho 8,5; 6,0; 2,7 và 0,85 kJ/mol.

*(b)* Từ $r = 0{,}5$ trở đi.

*(c)* Hai hình dạng của một phân tử có cùng các liên kết, chỉ xoay khác đi. Vậy gần như toàn bộ sai số có mặt trong cả hai năng lượng, và $r$ gần 1. Trong năng lượng tính đến các nguyên tử thì mọi liên kết đều đứt, và không có gì triệt tiêu.

*(d)* Phương pháp tốt hơn cho $2\sqrt2 = 2{,}8$, còn phương pháp rẻ cho $6\sqrt{0{,}06} = 1{,}5$ kJ/mol. Với câu hỏi này, phương pháp rẻ thắng.
:::

::: solution exr:err-acetone
*(a)* Acetone: một $\ce{C=O}$, hai $\ce{C-C}$, sáu $\ce{C-H}$. Acetaldehyde: một $\ce{C=O}$, một $\ce{C-C}$, bốn $\ce{C-H}$. Formaldehyde: một $\ce{C=O}$, hai $\ce{C-H}$.

*(b)* $\ce{2 CH3CHO -> (CH3)2CO + H2CO}$. Mỗi vế có hai $\ce{C=O}$, hai $\ce{C-C}$ và tám $\ce{C-H}$.

*(c)* Theo @law:hea-hess, $x = \Delta_\mathrm f H(\text{acetone}) + (-108{,}7) - 2 \times (-170{,}7)$. Vậy $\Delta_\mathrm f H(\text{acetone}) = x - 232{,}7$ kJ/mol.

*(d)* Acetaldehyde có mặt hai lần, và đó là *cùng* một con số đo được. Vậy độ không đảm bảo của nó tính hai lần: $\sqrt{(2 \times 1{,}5)^2 + 0{,}5^2} = 3{,}0$ kJ/mol. Máy tính tốt nhất thế giới cũng không làm số này nhỏ đi được.

*(e)* $x = -217{,}1 + 232{,}7 = +15{,}6$ kJ/mol.
:::

::: solution exr:err-one-bad-line
*(a)* Trước khi sửa: ME 3,9; MAE 5,1; RMSE 8,4; trường hợp tệ nhất 25,4. Sau khi sửa: ME 1,4; MAE 3,0; RMSE 3,7; trường hợp tệ nhất 6,7 kJ/mol.

*(b)* Trường hợp tệ nhất thay đổi nhiều nhất, 3,8 lần. Sau đó đến ME với 2,9 lần và RMSE với 2,3 lần. MAE thay đổi ít nhất, 1,7 lần.

*(c)* Trước khi sửa, số thứ sáu trong mười một số là 2,9, và sau khi sửa là 2,6. Trung vị hầu như không để ý đến dòng xấu.

*(d)* Trường hợp tệ nhất tìm ra nó. Để mô tả phương pháp khi có thể vẫn còn dòng xấu, hãy lấy trung vị của các độ lớn, và nói rõ như vậy.
:::

::: solution exr:err-ions
*(a)* Một đống dày gần số không, và ba điểm lẻ loi ở xa.

*(b)* MAE $= (60 \times 3 + 3 \times 40)/63 = 4{,}8$ kJ/mol. RMSE $= \sqrt{(60 \times 9 + 3 \times 1600)/63} = 9{,}2$ kJ/mol.

*(c)* RMSE. Nó gấp đôi MAE, và đó là dấu hiệu của vài sai số lớn.

*(d)* Nó giảm xuống $(1800 + 120)/603 = 3{,}2$ kJ/mol. Phương pháp vẫn như trước. Chỉ có danh sách đã thay đổi.

*(e)* Chẳng hạn: "Sai số tuyệt đối trung bình là 3 kJ/mol với 60 phân tử trung hoà và 40 kJ/mol với ba ion; đừng dùng phương pháp này cho các ion."
:::

::: solution exr:err-accuracy-words
*(a)* Người ta cho sai số *trung bình*, không cho sai số tuyệt đối trung bình hay trường hợp tệ nhất. Độ tương quan không nói gì về độ lớn của các sai số. Chỉ có 12 phản ứng, và không ai nói đó là những phản ứng nào. Một phản ứng đã được bỏ ra, mà sai số của nó không được nêu. Không có gì nói về các phản ứng có chất xúc tác, và chữ "do đó" nhảy qua chuyện ấy. Chỗ thứ sáu là cụm từ "độ chính xác hoá học", vốn có nghĩa là hằng số sai đến năm lần.

*(b)* Không có một câu trả lời đúng duy nhất. Chúng tôi sẽ hỏi về phản ứng đã bị bỏ ra. Nếu sai số của nó lớn thì mọi con số khác của đoạn văn đều thay đổi.

*(c)* Chẳng hạn: "Với 13 phản ứng của những phân tử hữu cơ nhỏ [*danh sách tự nghĩ ra*], sai số trung bình là +1,2, sai số tuyệt đối trung bình là 1,9 và trường hợp tệ nhất là +6,0 kcal/mol [*tự nghĩ ra*]. Trường hợp tệ nhất là phản ứng có giá trị đo được đáng ngờ; không có nó thì các con số là 0,8; 1,6 và 3,1 [*tự nghĩ ra*]. Chưa thử phản ứng nào có kim loại."
:::

## Ba sao

::: hint exr:err-how-many-cases
Ở (d), hãy cộng bình phương của hai độ không đảm bảo, rồi cho hiệu 0,4 bằng hai lần căn của tổng ấy.
:::

::: solution exr:err-how-many-cases
*(a)* $\sqrt{1 - 0{,}637} = 0{,}603$, tính theo đơn vị $\sigma$.

*(b)* $0{,}603\,\sigma/\sqrt n$ chia cho $0{,}798\,\sigma$ là $0{,}755/\sqrt n$.

*(c)* $0{,}755/\sqrt n = 0{,}1$ cho $n = 57$. Nhiều danh sách thử trong các bài báo ngắn hơn thế.

*(d)* Các độ không đảm bảo là $0{,}755 \times 3{,}0/\sqrt n$ và $0{,}755 \times 3{,}4/\sqrt n$, gộp lại là $3{,}42/\sqrt n$. Hai lần số này phải bằng 0,4, nên $\sqrt n = 17$ và $n \approx 290$.

*(e)* Một phản ứng khó với phương pháp này thì cũng hay khó với phương pháp kia. Các sai số đi cùng nhau, và trong hiệu của hai độ lớn ở *từng phản ứng*, một phần lớn mất đi. Vì thế chỉ cần ít trường hợp hơn nhiều. Đó là người bạn dùng cùng một cái thước dây cho cả hai bên.
:::

::: hint exr:err-own-test
Một đường thẳng có hai số tự do và đi qua đúng hai điểm bất kì.
:::

::: solution exr:err-own-test
*(a)* Đường cong uốn qua cả mười điểm, hay gần như vậy. Điểm thứ mười một có thể nằm ở bất cứ đâu, và đường cong đung đưa ở giữa các điểm.

*(b)* Mười. Với tám số thì tác giả không còn cách đó xa. Vậy 0,3 kJ/mol nói về tám con số nhiều hơn là về hoá học.

*(c)* Số 4 kJ/mol. Số kia có thể đứng bên cạnh, kèm tên của nó: "trên các phản ứng dùng để khớp".

*(d)* Không còn nữa. Người ấy đã *chọn* bằng mười phản ứng, 40 lần, và cái tốt nhất trong 40 cái có một phần là may mắn. Người ấy cần một danh sách thứ hai không góp phần vào việc chọn (@law:err-two-lists).
:::

::: hint exr:err-is-it-a-result
Phần của A là $1/(1 + e^{-g/RT})$, trong đó $g$ là mức A nằm thấp hơn B.
:::

::: solution exr:err-is-it-a-result
*(a)* Chẳng hạn: "Theo phương pháp này, A nằm thấp hơn B 1,2 ± 2,0 kJ/mol (95 trong 100 trường hợp), nên thứ tự của hai hình dạng chưa được phân định."

*(b)* Khoảng chênh $g$ nằm từ −0,8 đến +3,2 kJ/mol. Khi đó phần của A nằm từ 42 đến 78 phần trăm. Ở 1,2 thì nó là 62 phần trăm.

*(c)* Độ lệch chuẩn là 1,0, nên số không nằm cách điểm giữa 1,2 độ lệch chuẩn. A là hình dạng thấp hơn với xác suất khoảng 0,89.

*(d)* Khoảng ấy cũng chứa 1, 2 và 3 kJ/mol. Số không chẳng có gì đặc biệt trong đó. "Chúng tôi không phân biệt được hai cái" là đúng, còn "chúng bằng nhau" là một lời khẳng định chưa ai kiểm tra.

*(e)* Dùng một phương pháp tốt hơn cho cả hai hình dạng. Hoặc tìm một danh sách các cặp hình dạng giống hai hình dạng này, và dùng nó để biết sai số trung bình cùng một độ phân tán nhỏ hơn cho những khoảng chênh như thế.
:::

::: hint exr:err-three-witnesses
Hãy đọc các sai số theo hàng và theo cột.
:::

::: solution exr:err-three-witnesses
*(a)* Phương pháp P: +3, +4, +12, +3, +3, +4. Phương pháp Q: −3, −3, +6, −4, −4, −3. Phương pháp R: +1, +1, +10, +1, +13, +1.

*(b)* Phản ứng 3 có giá trị quy chiếu đáng ngờ. Cả ba phương pháp lệch nhiều hơn thường lệ khoảng 9, và về cùng một phía. Ở phản ứng 5 thì chỉ có R lệch, còn hai phương pháp kia vẫn như thường. Vậy ở đó R yếu. Một lỗi của bảng hiện ra trong một *hàng*, còn một lỗi của phương pháp hiện ra trong một *ô*.

*(c)* Hãy trừ sai số thường gặp của mỗi phương pháp. P: $-75 - 3{,}4 = -78{,}4$. Q: $-81 + 3{,}4 = -77{,}6$. R: $-77 - 1 = -78$. Vậy chúng ta chờ đợi −78, với một khoảng chừng ±1 kJ/mol.

*(d)* Chỉ hơn một nhân chứng một chút. Hai chương trình có cùng một điểm yếu thì mắc cùng một sai số. Ở đây R là phương pháp được tính như tiếng nói thứ hai.

*(e)* @law:err-same-test. Hãy mở các bài báo đứng sau những dòng kia nữa, hoặc sau vài dòng mà bạn bốc thăm *trước khi* nhìn vào sai số của chúng.
:::

::: hint exr:err-with-the-size
Mỗi nguyên tử carbon có bốn liên kết. Nếu bạn cộng tất cả lại thì các liên kết $\ce{C-C}$ được đếm hai lần.
:::

::: solution exr:err-with-the-size
*(a)* Mạch có $n - 1$ liên kết loại $\ce{C-C}$ và $2n + 2$ liên kết loại $\ce{C-H}$, tổng cộng là $3n + 1$. Tất cả chúng đều đứt trên con đường đến các nguyên tử, nên năng lượng để tách phân tử nhỏ quá một lượng $(3n + 1)\,\varepsilon$.

*(b)* Methane: $4 \times 1{,}5 = 6$ kJ/mol. Decane: $31 \times 1{,}5 = 47$ kJ/mol. Một danh sách phân tử nhỏ cho một MAE có lẽ là 10, còn phân tử dài thì sai gần gấp năm lần thế.

*(c)* Ở vế trái có $3n + 1 + 4(n - 2) = 7n - 7$ liên kết, trong đó $n - 1$ là $\ce{C-C}$. Ở vế phải có $7(n - 1)$, trong đó $n - 1$ là $\ce{C-C}$. Hai vế bằng nhau, nên sai số $\varepsilon$ mất đi hoàn toàn.

*(d)* Không. Các nhóm của một mạch dài ở gần nhau, còn trong các phân tử nhỏ ở vế bên kia thì không có những cặp như thế. Phương pháp bỏ sót một thứ giữ mạch lại với nhau. Vậy mạch ra năng lượng cao quá và liên kết yếu quá, và càng dài thì càng như vậy.

*(e)* Hãy vẽ sai số của phản ứng ở (c) theo $n$. Nếu phương pháp chỉ mắc sai số thứ nhất, các điểm nằm trên một đường nằm ngang ở số không. Nếu nó mắc sai số thứ hai, chúng rời xa số không, $n$ càng lớn thì càng xa. Ở đây chúng đi xuống: mạch dài đứng ở vế trái và ra cao quá, nên năng lượng phản ứng tính được thấp quá.
:::
