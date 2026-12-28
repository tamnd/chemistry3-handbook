---
title: Bài tập
source: content/Q2-computational-chemistry/03-how-many-functions/exercises.md
source_hash: "7b1d8f34"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý tưởng, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Dùng 1 $E_\mathrm{h}$ = 2625,5 kJ/mol. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:bas-count-three {level=1 kind=computation}
Đếm số hàm của từng phân tử trong STO-3G, 6-31G\*, cc-pVDZ và cc-pVTZ.

- *(a)* Ammonia, $\ce{NH3}$
- *(b)* Methanol, $\ce{CH3OH}$
- *(c)* Propane, $\ce{C3H8}$
- *(d)* Bao nhiêu phần số hàm của propane trong cc-pVTZ nằm trên các nguyên tử hydrogen? So với cc-pVDZ.
:::

::: exercise exr:bas-star-or-plus {level=1 kind=context}
Có người nói với bạn một việc và một bộ hàm. Có thiếu gì không? Nếu có thì thiếu gì: hàm để nghiêng hay hàm rộng?

- *(a)* Góc của nước trong 6-31G
- *(b)* Năng lượng mà một nguyên tử chlorine được lợi khi nhận thêm một electron, trong cc-pVTZ
- *(c)* Độ phân cực hoá của methane trong 6-31G\*
- *(d)* Độ dài liên kết của $\ce{N2}$ trong def2-TZVP
- *(e)* Lực hút giữa hai nguyên tử neon trong cc-pVDZ
:::

::: exercise exr:bas-which-label {level=1 kind=context}
@fig:bas-problem-label có một bảng số mũ cho hydrogen, không ghi tên của bộ hàm.

- *(a)* Bộ này cho một nguyên tử hydrogen bao nhiêu hàm, và bao nhiêu hình chuông?
- *(b)* Tên nào hợp: STO-3G, 6-31G, 6-31G\*\* hay cc-pVDZ?
- *(c)* Hình chuông nào rộng nhất? Bộ này có mô tả tốt được một ion $\ce{H-}$ không?
:::

::: figure fig:bas-problem-label {fig=q2-03-problem-label width=0.9}
Dành cho @exr:bas-which-label. Số mũ và trọng số của một bộ hàm cho hydrogen.
:::

::: exercise exr:bas-second-star {level=1 kind=computation}
Lấy 6-31G\* và 6-31G\*\* từ bảng của @sec:bas-ladder-energy.

- *(a)* Ngôi sao thứ hai thêm những hàm nào cho nước, và bao nhiêu hàm?
- *(b)* Năng lượng hạ xuống bao nhiêu kJ/mol?
- *(c)* Ngôi sao thứ nhất đã thêm năm hàm. Tính trung bình, mỗi hàm ấy mang lại bao nhiêu kJ/mol? Còn mỗi hàm của ngôi sao thứ hai?
- *(d)* Câu (c) có cho bạn biết ngôi sao nào quan trọng hơn với một moment lưỡng cực không? Hãy nhìn vào cột cuối.
:::

::: exercise exr:bas-methods-paragraph {level=1 kind=context}
Đoạn văn này do chúng tôi nghĩ ra. "Cấu trúc của hai ion và của cặp phân tử được tính bằng B3LYP/6-31G\*. Năng lượng liên kết của cặp là −31,2 kJ/mol. Không cần hiệu chỉnh nào, vì phương pháp đã được thử kĩ. Các moment lưỡng cực lấy từ chính những lần chạy ấy và được đưa ra với bốn chữ số."

- *(a)* Nêu ba điều mà bạn sẽ chê.
- *(b)* Bạn đòi lần chạy nào trước tiên?
- *(c)* Bạn muốn đọc câu nào thay cho câu thứ ba?
:::

## Một cây bút chì và một chút thời gian

::: exercise exr:bas-one-fit-for-all {level=2 kind=derivation}
Hàm $\mathrm e^{-\zeta r}$ hẹp hơn $\mathrm e^{-r}$ đúng $\zeta$ lần.

- *(a)* Đặt $\zeta r$ vào chỗ của $r$ trong hình chuông $\mathrm e^{-gr^2}$. Chứng tỏ rằng số mũ trở thành $\zeta^2g$.
- *(b)* Ba số mũ của lớp trong của oxygen trong STO-3G là 130,709; 23,8089 và 6,44361. Chia chúng cho các số mũ trong bảng của @sec:bas-why-bells. Bạn thấy gì?
- *(c)* $\zeta$ nào ứng với điều đó?
- *(d)* Ba số mũ của hydrogen trong STO-3G là 3,42525; 0,623914 và 0,168855. Ở đây người ta đã lấy $\zeta$ nào, và vì sao nó không phải là 1?
:::

::: exercise exr:bas-two-rungs {level=2 kind=computation}
Năng lượng tương quan của một phân tử là −0,26500 $E_\mathrm{h}$ trong cc-pVTZ và −0,28000 $E_\mathrm{h}$ trong cc-pVQZ. Các con số là do chúng tôi nghĩ ra.

- *(a)* Đoán trước: điểm cuối gần −0,285; −0,291 hay −0,310 hơn?
- *(b)* Tính nó bằng @eq:bas-two-rungs.
- *(c)* cc-pVQZ còn cách điểm cuối bao xa, tính bằng kJ/mol?
- *(d)* Bậc kế tiếp được tính và cho −0,28530. Đó có phải là điều công thức nói cho $X = 5$ không?
- *(e)* Tính lại điểm cuối từ các bậc 4 và 5. Trong hai giới hạn, bạn tin cái nào hơn?
:::

::: exercise exr:bas-jumping-dipole {level=2 kind=data}
Hai người bạn cãi nhau về moment lưỡng cực của nước tính bằng HF. Cả hai đều dùng "một bộ zeta ba". Anna được 2,159 D từ def2-TZVP, còn Ben được 2,026 D từ cc-pVTZ. Trong def2-TZVPD, một bộ có nhiều hơn def2-TZVP 15 hàm, nó là 1,986 D. Trong aug-cc-pVTZ nó là 1,984 D.

- *(a)* Chữ D ở cuối thêm loại hàm nào? Bạn thấy điều đó trong các con số thế nào?
- *(b)* Anna và Ben còn cách điểm cuối bao xa?
- *(c)* Các năng lượng là −76,05900; −76,05713; −76,06124 và −76,06057 $E_\mathrm{h}$, theo cùng thứ tự. Ai có năng lượng tốt hơn? Điều đó có giúp gì cho moment lưỡng cực không?
- *(d)* Một người bạn thứ ba nói rằng 2,026 D gần giá trị đo được 1,855 D hơn, vậy Ben đúng. Bạn trả lời thế nào?
:::

::: exercise exr:bas-too-strong {level=2 kind=data}
Hai phân tử được tính thành một cặp trong ba bộ hàm của cùng một họ. Bảng này có hai tổng cho năng lượng liên kết, tính bằng kJ/mol. Các con số là do chúng tôi nghĩ ra.

| Bậc $X$ | Trừ thẳng | Counterpoise |
| --- | --- | --- |
| 2 | −31,0 | −16,5 |
| 3 | −25,0 | −19,4 |
| 4 | −22,8 | −20,4 |

- *(a)* Tính món vay và trung bình ở mỗi bậc.
- *(b)* Bạn sẽ tìm điểm cuối ở giữa hai con số nào? Vì sao trung bình dời đi ít như vậy?
- *(c)* Đưa các tổng trừ thẳng của các bậc 3 và 4 vào @eq:bas-two-rungs, rồi đến các tổng counterpoise. Hai ước lượng có khớp nhau không? Bạn đã giả định điều gì?
- *(d)* Một người bạn chỉ có tổng trừ thẳng của bậc 2 và viết "−31,0 kJ/mol". Bạn đòi tiếp thứ gì, và nó sẽ cho biết điều gì?
:::

::: exercise exr:bas-one-rises-one-falls {level=2 kind=context views=true}
Vì sao khi thêm hàm thì năng lượng HF chỉ có thể hạ, còn moment lưỡng cực thì lên xuống được?

- *(a)* Bằng hình: vẽ một thung lũng có cách trộn tốt nhất ở đáy. Thêm một hướng thứ hai mà người ta được phép đi. Cho thấy vì sao điểm thấp nhất không thể cao lên.
- *(b)* Bằng lời, cho một người bạn không biết hoá học lượng tử. Bạn được dùng cái tách ghép từ ô vuông.
- *(c)* Bằng kí hiệu: năng lượng là giá trị thấp nhất trên mọi cách trộn. Còn moment lưỡng cực là gì?
- *(d)* Hãy nêu một con số khác của phân tử có một định luật giống như của năng lượng, hoặc nói rằng bạn không biết con số nào như thế.
:::

::: exercise exr:bas-count-cube {level=2 kind=derivation}
Trong cái thang của Dunning, một nguyên tử từ boron đến neon ở bậc $X$ có $X + 1$ hàm loại s, $X$ bộ p, $X - 1$ bộ d, và cứ thế xuống đến một bộ của loại cao nhất.

- *(a)* Thử quy tắc này cho cc-pVDZ và cc-pVTZ.
- *(b)* Số hàm của một nguyên tử như thế là $n_X = \tfrac16(X+1)(X+2)(2X+3)$. Thử nó cho $X = 2$ đến 5.
- *(c)* Một nguyên tử hydrogen ở bậc $X$ có số hàm bằng một nguyên tử nặng ở bậc $X - 1$. Nước có bao nhiêu hàm trong cc-pV5Z?
- *(d)* Khi $X$ lớn, con số này tăng theo $X^3/3$. Phần còn thiếu của năng lượng tương quan giảm như $1/X^3$. Bạn cần nhiều hàm hơn bao nhiêu lần để làm nó nhỏ đi mười lần? Cái giá là bao nhiêu cho một bước tăng theo $K^4$?
:::

## Cho một buổi tối dài

::: exercise exr:bas-one-night {level=3 kind=estimation}
Trên máy tính của bạn, một năng lượng HF của ethanol trong cc-pVDZ mất 10 s, và thời gian tăng theo $K^4$. Bạn có một đêm mười giờ. Thời gian này do chúng tôi nghĩ ra.

- *(a)* Phân tử được phép có bao nhiêu hàm?
- *(b)* Bộ lớn nhất nào trong cái thang của Dunning chạy xong trước khi trời sáng?
- *(c)* Bạn cần hiệu số của hai hình dạng, nên có hai lần chạy, và bạn cũng muốn biết bộ hàm có đủ lớn không. Bạn chọn hai bộ nào?
- *(d)* Phân tử được thay bằng một phân tử lớn gấp ba. Bây giờ thì sao?
:::

::: exercise exr:bas-loan-grows {level=3 kind=estimation}
Hai alkane không phân nhánh nằm cạnh nhau. Với mỗi cặp nhóm $\ce{CH2}$ chạm nhau, sức hút thật là 4 kJ/mol và món vay trong một bộ hàm nhỏ là 3 kJ/mol. Các con số là do chúng tôi nghĩ ra.

- *(a)* Sức hút và món vay lớn bao nhiêu khi có 2, 6 và 20 cặp nhóm?
- *(b)* Sai số tính theo phần trăm không tăng. Vì sao dù vậy nó vẫn gây phiền hơn cho các mạch dài? Hãy nghĩ đến phần năng lượng giữ cho mạch thẳng, và đến một hình dạng thứ hai mà bạn đem ra so.
- *(c)* Một mạch dài đơn lẻ có thể gập ở giữa, để hai nửa của nó nằm cạnh nhau. Bộ hàm nhỏ thiên vị hình dạng nào, và thiên vị bao nhiêu khi có 6 cặp nhóm?
- *(d)* Vì sao trong câu (c) bạn không dùng được @eq:bas-counterpoise? Nêu hai việc bạn có thể làm.
:::

::: exercise exr:bas-another-method {level=3 kind=context views=true}
Một bộ hàm đã được khớp sao cho các năng lượng HF thấp nhất có thể với một số hàm cho trước. Có người dùng nó với CCSD(T).

- *(a)* Bằng hình: đám mây của một cặp electron ở đâu khi hai electron cách xa nhau? Vẽ chỗ cần có những hàm mà HF không đòi.
- *(b)* Bằng lời: vì sao bộ hàm tốt nhất cho phương pháp này có thể là bộ tồi cho phương pháp khác?
- *(c)* Bằng chữ cái: hai chữ cc trong cc-pVTZ hứa điều gì?
- *(d)* Một phiếm hàm chỉ dùng mật độ. Nó có cần các hàm loại f và g nhiều như CCSD(T) không? Hãy nói bạn chờ đợi điều gì, và bạn sẽ thử nó thế nào bằng sáu lần chạy.
:::

::: exercise exr:bas-find-the-set {level=3 kind=data}
Một kết quả in ra đã cũ bị mất trang đầu. Nó ghi "34 basis functions" (34 hàm cơ sở) cho methane, $\ce{CH4}$, và ở phía dưới ghi "24 basis functions" cho nước.

- *(a)* Những bộ nào trong chương này khớp với cả hai con số? Có ba bộ.
- *(b)* Cũng kết quả ấy có năng lượng HF của nước: −76,0227 $E_\mathrm{h}$. Hình dạng thì không được in. Bộ nào có nhiều khả năng nhất?
- *(c)* Một kết quả thứ hai có 35 hàm cho methane và 25 cho nước. Chuyện gì đã xảy ra ở đó? Hãy đọc lại đoạn cuối của @sec:bas-count.
- *(d)* Báo cáo phải ghi những gì để không ai phải làm thám tử như thế nữa?
:::
