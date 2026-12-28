---
title: Bài tập
source: content/Q2-computational-chemistry/12-how-wrong-is-it/exercises.md
source_hash: "3062ea63"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý tưởng, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Sai số luôn là số tính được trừ đi giá trị quy chiếu. Ở 298 K, $RT = 2{,}479$ kJ/mol. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:err-eight-ketones {level=1 kind=computation}
Tám ketone của danh sách có các sai số +1,2; +1,5; +1,5; +1,1; +0,4; +0,9; +0,5 và −0,3 kJ/mol.

- *(a)* Hãy tính ME, MAE, RMSE và trường hợp tệ nhất.
- *(b)* Kiểm tra thứ tự của @law:err-order bằng các con số của bạn.
- *(c)* Trừ ME ra khỏi từng sai số. Bây giờ bốn con số là bao nhiêu?
- *(d)* Bảng ghi các giá trị đo được với độ không đảm bảo 2,5 kJ/mol. Điều này làm gì với câu trả lời của bạn ở (c)?
:::

::: exercise exr:err-fair-or-not {level=1 kind=context}
Những phép so sánh nào dưới đây là công bằng (@law:err-same-thing)? Với các phép còn lại, hãy nói chỗ nào sai và sửa thế nào.

- *(a)* Năng lượng $E$ tính được của một phản ứng, với các hạt nhân đứng yên, đặt cạnh một nhiệt đo được ở 298 K.
- *(b)* Số sóng tính được của một lò xo lí tưởng, đặt cạnh dải trong phổ.
- *(c)* Năng lượng tính được của hình dạng thấp nhất của butane, đặt cạnh một giá trị đo được cho khí butane ở 298 K.
- *(d)* Năng lượng của một phương pháp rẻ, đặt cạnh năng lượng của một phương pháp tốt hơn, cho cùng cấu trúc và cùng phản ứng.
- *(e)* Độ dài tính được ở điểm thấp nhất, đặt cạnh một độ dài đo được mà bảng ghi là $R_\mathrm e$.
:::

::: exercise exr:err-two-methods {level=1 kind=data}
@fig:err-problem-two có sai số của hai phương pháp do chúng tôi nghĩ ra, A và B, cho cùng mười phản ứng.

- *(a)* Hãy tính ME và MAE của cả hai.
- *(b)* Bạn chọn phương pháp nào cho một phản ứng thứ mười một cùng loại, và bạn làm gì với kết quả của nó?
- *(c)* Bạn chọn phương pháp nào cho *hiệu* của hai phản ứng như thế?
- *(d)* Bạn phải biết điều gì về mười phản ứng ấy trước khi làm (b)?
:::

::: figure fig:err-problem-two {fig=q2-12-problem-two-methods width=1}
Dành cho @exr:err-two-methods. Mười sai số của hai phương pháp, tính bằng kJ/mol. Các con số là do chúng tôi nghĩ ra.
:::

::: exercise exr:err-factor {level=1 kind=computation}
Năng lượng Gibbs của một phản ứng sai một lượng $d$. Khi đó hằng số sai $e^{|d|/RT}$ lần.

- *(a)* Hãy tính số lần ấy cho 1, 2, 5 và 10 kJ/mol ở 298 K.
- *(b)* Bạn cần một hằng số sai không quá hai lần. Năng lượng phải tốt đến đâu?
- *(c)* Ở nhiệt độ nào thì 5 kJ/mol chỉ còn là hai lần?
- *(d)* Một hằng số tính được lớn quá mười lần. Năng lượng Gibbs tính được là cao quá hay thấp quá?
:::

## Hai ý tưởng, hoặc một đồ thị

::: exercise exr:err-order {level=2 kind=derivation}
Hãy chứng minh @law:err-order cho một danh sách $n$ sai số.

- *(a)* Chứng tỏ $|\mathrm{ME}| \le \mathrm{MAE}$. Hãy bắt đầu với hai sai số, một dương và một âm.
- *(b)* Đặt $a_i = |d_i|$ và gọi $\bar a$ là trung bình của chúng. Hãy khai triển $\frac1n\sum(a_i - \bar a)^2$, một số không thể âm, rồi suy ra $\mathrm{MAE} \le \mathrm{RMSE}$.
- *(c)* Chứng tỏ rằng RMSE không thể lớn hơn trường hợp tệ nhất.
- *(d)* Khi nào thì $\mathrm{MAE} = \mathrm{RMSE}$? Hãy đọc câu trả lời từ dòng bạn viết ở (b).
:::

::: exercise exr:err-gap-of-two {level=2 kind=computation}
Với mỗi hình dạng trong hai hình dạng của một phân tử, một phương pháp có sai số với độ lệch chuẩn 6 kJ/mol.

- *(a)* Độ lệch chuẩn của sai số ở *khoảng chênh* giữa chúng lớn bao nhiêu khi $r = 0$; 0,5; 0,9 và 0,99?
- *(b)* Từ $r$ nào trở đi thì khoảng chênh được biết tốt hơn từng năng lượng?
- *(c)* Nhiều bài báo đưa ra một sai số cho năng lượng của các hình dạng nhỏ hơn mười lần so với sai số của cùng phương pháp cho năng lượng tính đến các nguyên tử. Hãy nêu một lí do có dùng từ "liên kết".
- *(d)* Một phương pháp tốt hơn có 2 kJ/mol cho mỗi hình dạng và $r = 0$. Một phương pháp rẻ có 6 kJ/mol và $r = 0{,}97$. Phương pháp nào cho khoảng chênh tốt hơn?
:::

::: exercise exr:err-acetone {level=2 kind=derivation}
Bạn muốn biết nhiệt tạo thành của acetone, $\ce{(CH3)2CO}$, trong pha khí. (Acetone là chất lỏng dễ bắt lửa, và ở đây nó là một công thức.) @fig:err-problem-paper có một phản ứng tồi cho nó, $\ce{3 C + 6 H + O -> (CH3)2CO}$.

- *(a)* Hãy đếm liên kết của từng loại trong acetone, trong acetaldehyde $\ce{CH3CHO}$ và trong formaldehyde $\ce{H2CO}$.
- *(b)* Hãy dựng từ ba phân tử này một phản ứng có số liên kết của mỗi loại bằng nhau ở hai vế.
- *(c)* Một ngân hàng dữ liệu cho nhiệt tạo thành là −170,7 ± 1,5 kJ/mol với acetaldehyde [@cccbdbethanal2022] và −108,7 ± 0,5 kJ/mol với formaldehyde [@cccbdbmethanal2022], cả hai ở 298,15 K. Máy tính cho bạn nhiệt của phản ứng bạn dựng là $x$. Hãy viết nhiệt tạo thành của acetone thành một công thức có $x$.
- *(d)* Trong câu trả lời của bạn, độ không đảm bảo đến từ hai nhiệt đo được lớn bao nhiêu, không kể sai số của $x$?
- *(e)* Giá trị đo được của acetone là −217,1 kJ/mol [@cccbdbacetone2022]. Máy tính phải tìm ra $x$ nào?
:::

::: figure fig:err-problem-paper {fig=q2-12-problem-paper-reaction width=1}
Dành cho @exr:err-acetone. Một phản ứng tồi, trong đó cả chín liên kết đều mới, và ba phân tử để làm một phản ứng tốt hơn.
:::

::: exercise exr:err-one-bad-line {level=2 kind=data}
Hãy lấy mười sai số của @sec:err-four-numbers. Tổng của chúng là 17,7, tổng các độ lớn là 30,3 và tổng các bình phương là 140. Bây giờ dòng của @fig:err-opening bước vào làm số mười một. Trước khi sửa, sai số của nó là +25,4 kJ/mol, và sau khi sửa là −2,6 kJ/mol.

- *(a)* Hãy tính ME, MAE, RMSE và trường hợp tệ nhất cho mười một sai số, trước và sau khi sửa.
- *(b)* Trong bốn con số, số nào thay đổi nhiều nhất, và số nào ít nhất? Hãy tính theo số lần.
- *(c)* *Trung vị* của các độ lớn là số đứng giữa khi bạn xếp chúng theo thứ tự. Mười độ lớn là 0,4; 0,5; 1,2; 1,5; 2,6; 2,9; 3,4; 4,4; 6,7 và 6,7. Trung vị của mười một số là bao nhiêu, trước và sau khi sửa?
- *(d)* Bạn nhìn vào số nào để *tìm ra* một dòng xấu? Còn số nào để mô tả một phương pháp, khi trong danh sách có thể vẫn còn dòng xấu?
:::

::: exercise exr:err-ions {level=2 kind=estimation views=true}
Một danh sách có 60 phân tử trung hoà và ba ion. Một phương pháp do chúng tôi nghĩ ra có MAE 3 kJ/mol với các phân tử trung hoà và 40 kJ/mol với các ion.

- *(a)* Bằng hình vẽ: hãy vẽ sai số của cả 63 thành các điểm trên một hàng, như bạn hình dung.
- *(b)* Bằng con số: hãy tính MAE của cả danh sách. Hãy tính cả RMSE, và coi mọi sai số trong một nhóm lớn bằng nhau.
- *(c)* Trong hai con số, số nào cảnh báo bạn mạnh hơn?
- *(d)* Có người làm danh sách lớn hơn, với 600 phân tử trung hoà và vẫn ba ion ấy. MAE thay đổi thế nào, và phương pháp có tốt lên không?
- *(e)* Hãy viết cho bài báo một câu nói đúng sự thật về phương pháp này.
:::

::: exercise exr:err-accuracy-words {level=2 kind=context}
**Hãy đọc đoạn văn.** Nó là do chúng tôi nghĩ ra.

"Phiếm hàm này đạt độ chính xác hoá học. Sai số trung bình cho 12 phản ứng chỉ là 0,8 kcal/mol, và độ tương quan với các giá trị đo được là 0,99. Một phản ứng đã được bỏ ra, vì giá trị đo được của nó đáng ngờ. Do đó có thể dùng phương pháp này để thiết kế chất xúc tác."

- *(a)* Hãy tìm năm chỗ mà chương này khiến bạn đặt câu hỏi.
- *(b)* Bạn sẽ hỏi câu nào trước tiên, và vì sao?
- *(c)* Hãy viết lại đoạn văn theo cách bạn muốn đọc nó. Hãy tự nghĩ ra những dữ kiện còn thiếu và đánh dấu chúng.
:::

## Ba sao

::: exercise exr:err-how-many-cases {level=3 kind=estimation}
**Hãy đoán con số trước.** Bạn cần bao nhiêu phản ứng để biết sai số tuyệt đối trung bình của một phương pháp đến một phần mười của chính nó?

- *(a)* Những sai số theo hình chuông có điểm giữa ở số không thì có MAE là $0{,}798\,\sigma$. Các độ lớn $|d|$ có độ lệch chuẩn $\sqrt{1 - 0{,}798^2}\,\sigma$. Hãy tính nó.
- *(b)* Độ không đảm bảo đo chuẩn của MAE với $n$ trường hợp là bao nhiêu, tính thành phần của MAE?
- *(c)* Bạn cần bao nhiêu trường hợp để được một phần mười?
- *(d)* Hai phương pháp có MAE là 3,0 và 3,4 kJ/mol. Bạn cần bao nhiêu trường hợp để phân biệt chúng, nếu hiệu phải bằng hai lần độ không đảm bảo của chính nó? Hãy coi hai danh sách là riêng rẽ.
- *(e)* Thật ra cả hai phương pháp đã được thử trên *cùng* các phản ứng. Vì sao điều này giúp được, và người bạn cũ nào của @sec:err-two-wrong đang làm việc ở đây?
:::

::: exercise exr:err-own-test {level=3 kind=context views=true}
Một phương pháp có tám con số đã được chỉnh theo mười phản ứng. MAE của nó trên mười phản ứng này là 0,3 kJ/mol.

- *(a)* Bằng hình vẽ: hãy vẽ mười điểm và một đường cong có tám số tự do đi qua chúng hoặc gần chúng. Điểm thứ mười một ở đâu?
- *(b)* Bằng con số: bao nhiêu số tự do thì đi qua đúng cả mười phản ứng, dù phương pháp có biết gì về hoá học hay không?
- *(c)* Tác giả lần lượt bỏ từng phản ứng ra, chỉnh lại, rồi thử trên phản ứng đã bỏ ra. Bây giờ MAE là 4 kJ/mol. Trong hai con số, số nào được lên trang đầu?
- *(d)* Người ấy thử 40 dạng của phương pháp, kiểm tra tất cả theo cách ở (c), rồi in ra dạng tốt nhất. Con số ấy còn trung thực không? Còn thiếu gì?
:::

::: exercise exr:err-is-it-a-result {level=3 kind=context}
Bạn tính ra rằng hình dạng A nằm thấp hơn hình dạng B 1,2 kJ/mol. Khoảng cho khoảng chênh này là ±2,0 kJ/mol, cho 95 trong 100 trường hợp.

- *(a)* "A là hình dạng thấp hơn" có phải là một kết quả không? Hãy viết một câu mà bạn bảo vệ được.
- *(b)* Phần của A ở 298 K nằm giữa những giới hạn nào, nếu chỉ có hai hình dạng này và mỗi cái được đếm một lần?
- *(c)* Hãy coi nửa bề rộng là hai lần độ lệch chuẩn của một hình chuông. Xác suất để A là hình dạng thấp hơn là bao nhiêu? Phần của một hình chuông nằm dưới 1,2 độ lệch chuẩn là 0,885.
- *(d)* Một đồng nghiệp nói: "Khoảng này chứa số không, vậy hai cái bằng nhau." Bạn trả lời thế nào?
- *(e)* Bạn có thể làm gì để biến nó thành một kết quả? Hãy nêu hai cách.
:::

::: exercise exr:err-three-witnesses {level=3 kind=data}
Ba phương pháp và một bảng cho năng lượng của sáu phản ứng, tính bằng kJ/mol. Mọi con số là do chúng tôi nghĩ ra.

| Phản ứng | Bảng | Phương pháp P | Phương pháp Q | Phương pháp R |
| ---: | ---: | ---: | ---: | ---: |
| 1 | −52 | −49 | −55 | −51 |
| 2 | −118 | −114 | −121 | −117 |
| 3 | −87 | −75 | −81 | −77 |
| 4 | +14 | +17 | +10 | +15 |
| 5 | −205 | −202 | −209 | −192 |
| 6 | −33 | −29 | −36 | −32 |

- *(a)* Hãy tính 18 sai số.
- *(b)* Phản ứng nào có giá trị quy chiếu đáng ngờ? Phản ứng nào cho thấy một phương pháp yếu? Bạn phân biệt hai trường hợp ấy thế nào?
- *(c)* Bạn chờ đợi giá trị nào cho giá trị quy chiếu đáng ngờ? Hãy cho một khoảng.
- *(d)* P và Q dùng cùng một lưới điểm, cùng các hàm và gần như cùng một công thức. Sự đồng ý của chúng đáng giá bao nhiêu?
- *(e)* Bạn mở bài báo cũ của dòng đáng ngờ và thấy 78 thay vì 87. Quy tắc nào cho bạn biết bây giờ phải làm gì với năm dòng kia?
:::

::: exercise exr:err-with-the-size {level=3 kind=derivation}
Một phương pháp làm cho mỗi liên kết yếu quá một lượng $\varepsilon$ như nhau. Hãy xét các alkane $\ce{C_nH_{2n+2}}$.

- *(a)* Chứng tỏ rằng phân tử có $3n + 1$ liên kết. Sai số của năng lượng tính đến các nguyên tử lớn bao nhiêu?
- *(b)* Lấy $\varepsilon = 1{,}5$ kJ/mol. Hãy so sánh methane với decane, $n = 10$. Một MAE lấy từ các phân tử nhỏ khiến bạn hiểu lầm thế nào?
- *(c)* Hãy xét phản ứng trên giấy $\ce{C_nH_{2n+2} + (n-2) CH4 -> (n-1) C2H6}$. Chứng tỏ rằng hai vế có cùng các liên kết. Bây giờ sai số là bao nhiêu?
- *(d)* Cũng phương pháp ấy còn bỏ sót một lực hút yếu giữa mỗi hai nhóm $\ce{CH2}$ đứng gần nhau. Trong phản ứng ở (c), sai số này có mất đi không? Năng lượng của một mạch dài sai về phía nào?
- *(e)* Với một bảng gồm mười alkane, bạn làm sao tìm ra một phương pháp mắc sai số nào trong hai sai số ấy?
:::
