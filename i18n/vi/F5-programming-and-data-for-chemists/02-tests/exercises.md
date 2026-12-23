---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/02-tests/exercises.md
source_hash: 26babcad
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm được cả 15 bài bằng bút chì và một cái máy tính bỏ túi, không bài nào cần máy vi tính. Các khối lượng tính bằng g/mol: H 1,008; C 12,011; N 14,007; O 15,999; Na 22,990; S 32,06; Cl 35,45; Ca 40,078; Cu 63,546. Các chương trình, các bảng và những người bạn là do chúng tôi tự đặt ra cho các bài này, trừ khi có nói khác.

## Những bước đầu tiên

::: exercise exr:tst-celsius {level=1 kind=computation}
Một hàm nhận nhiệt độ tính bằng °C và cho ra kelvin. Quy tắc là $T = t + 273{,}15$.

(a) Hãy viết ba bài kiểm thử, mỗi bài có một đầu vào và đáp án mong muốn. Chọn những đầu vào mà bạn biết đáp án không cần máy tính.

(b) Ai đó đã gõ `273.15 - t`. Trong ba bài của bạn, bài nào vẫn xanh?

(c) Một người khác gõ 273 thay cho 273,15. Dung sai nào đủ hẹp để thấy điều đó ở 25 °C? Hãy viết nó dưới dạng tỉ lệ.

(d) Hàm nên trả lời gì khi nhận −300 °C?
:::

::: exercise exr:tst-near-or-not {level=1 kind=computation}
Quy tắc là "gần, với tỉ lệ một phần mười nghìn". Trong các câu trả lời này, câu nào gần?

| Trường hợp | Nhận được | Mong muốn |
| -- | --: | --: |
| A | 74,09 | 74,092 |
| B | 18,016 | 18,015 |
| C | 249,65 | 249,677 |
| D | 0,0000179 | 0,0000180 |
| E | 0,0001 | 0 |

(a) Tính hiệu và tỉ lệ cho từng trường hợp.

(b) Một người bạn dùng quy tắc khác: "cách nhau dưới 0,01 là gần". Quy tắc của bạn ấy nói khác ở những trường hợp nào? Ở đó ai đúng?
:::

::: exercise exr:tst-read-test {level=1 kind=computation}
Hãy đọc chương trình trong @fig:tst-problem-read. Đó là một bài kiểm thử cho một bộ phân tích cú pháp.

(a) Hãy nói trong một câu bài kiểm thử này so sánh cái gì.

(b) Một bộ phân tích cú pháp cho Na 2, Cl 3 với `NaCl`. Đèn đỏ hay xanh?

(c) Bản sao mang lỗi 1 ở @sec:tst-table chỉ đọc chữ cái đầu của một kí hiệu. Nó cho gì với `NaCl`, và đèn nói gì?

(d) Hãy viết lại dòng có `if` để bài kiểm thử thấy được cả hai.
:::

::: figure fig:tst-problem-read {fig=f5-02-problem-read-test width=0.95}
Dùng cho @exr:tst-read-test. Từ `len` cho số nguyên tố trong danh sách.
:::

::: exercise exr:tst-empty-input {level=1 kind=context}
Một phòng thí nghiệm có danh sách 200 mẫu. Ở dòng 87, ai đó đã quên ghi công thức, và ô ấy trống. Chương trình tính khối lượng cho từng dòng. Ba người viết chương trình có ba ý về việc nó nên làm ở đó: in ra 0,000 g/mol, in một thông báo rồi đi tiếp, hoặc dừng lại.

(a) Trên đường đi qua phòng thí nghiệm, chuyện gì sẽ xảy ra với mỗi danh sách trong ba danh sách ấy?

(b) Bạn chọn cách nào? Hãy viết thông báo.

(c) Hãy viết bài kiểm thử cho nó bằng lời: đầu vào, đáp án mong muốn.
:::

## Thêm một ý nữa

::: exercise exr:tst-two-orders {level=2 kind=derivation}
Trong @fig:tst-order, cùng một tổng cho kết quả khác nhau theo hai thứ tự. Đây là một cái máy nhỏ, và nhờ nó bạn thấy được vì sao. Nó giữ ba chữ số và làm tròn sau mỗi phép cộng.

(a) Trên máy này, hãy cộng 100 + 0,4 + 0,4 + 0,4 từ trái sang phải. Rồi cộng chính những số ấy từ phải sang trái. Tổng thật là bao nhiêu, và thứ tự nào tốt hơn?

(b) Mỗi phép cộng làm tổng thay đổi nhiều nhất một tỉ lệ $u$ của giá trị mà tổng đang có. Mọi số đều dương. Hãy chứng tỏ rằng sau $n$ phép cộng, tổng $S$ sai nhiều nhất khoảng $n \times u \times S$.

(c) Với một `float64`, $u$ là $1{,}1 \times 10^{-16}$. Tính theo tỉ lệ, câu (b) cho phép bao nhiêu với một nghìn số 0,1 ở @fig:tst-add-tenth? Ở đó tổng là 100 và sai số là $1{,}4 \times 10^{-12}$. Có hợp không?

(d) Một phổ khối có một triệu tín hiệu nhỏ và một tín hiệu khổng lồ. Bạn cộng chúng theo thứ tự nào?
:::

::: exercise exr:tst-digits-lost {level=2 kind=estimation}
Một cái đĩa nhỏ nặng 25,4302 g. Khi có một ít cặn khô trong đó, đĩa nặng 25,4317 g. Chữ số cuối của cân là 0,0001 g.

(a) Mỗi khối lượng trong hai khối lượng ấy có bao nhiêu chữ số có nghĩa, và khối lượng của cặn có bao nhiêu?

(b) Một chương trình làm phép trừ và in ra 0.0015000000000000568. Trong đó, chữ số nào từ cái cân mà ra, và các chữ số khác từ đâu?

(c) Bài kiểm thử của bạn mong muốn 0,0015. Từ khả năng của cái cân, hãy ước lượng khối lượng cặn có thể sai một tỉ lệ bao nhiêu. So nó với tỉ lệ mà máy tính thêm vào. Trong hai thứ, thứ nào quyết định kết quả của bạn?

(d) Một đồng nghiệp nói: "Tôi sẽ tính với nhiều chữ số hơn, thế thì kết quả sẽ tốt hơn." Bạn trả lời thế nào?
:::

::: exercise exr:tst-above-twenty {level=2 kind=data}
Cứ hai nguyên tử trong một phân tử thì có một khoảng cách. Có bao nhiêu khoảng cách? Một chương trình tính số cặp là $n!/(2 \times (n-2)!)$. Chương trình thứ hai tính $n(n-1)/2$. Chúng tôi đã chạy cả hai, và đây là kết quả in ra:

| Số nguyên tử $n$ | Chương trình thứ nhất | Chương trình thứ hai |
| --: | --: | --: |
| 3 | 3 | 3 |
| 5 | 10 | 10 |
| 9 | 36 | 36 |
| 14 | 91 | 91 |
| 20 | 190 | 190 |
| 21 | −17 | 210 |
| 22 | 0 | 231 |
| 26 | 0 | 325 |

(a) Hãy chứng tỏ hai công thức là một.

(b) Tác giả của chương trình thứ nhất đã kiểm thử nó với nước, methane (metan), ethanol và benzene: 3, 5, 9 và 12 nguyên tử. Tất cả đều xanh. Người ấy đã quên quy tắc nào của @alg:tst-choose?

(c) Chuyện gì xảy ra ở 21 nguyên tử? Trong các câu trả lời sai, vì sao −17 là câu tốt hơn?

(d) Chương trình thứ hai cũng có thể lộn vòng. Hãy ước lượng ở số nguyên tử nào. Bạn có thấy được một mẩu carbon có chừng ấy nguyên tử không? Một mol có $6{,}0 \times 10^{23}$ nguyên tử và nặng 12 g.
:::

::: exercise exr:tst-charge {level=2 kind=derivation views=true}
Permanganate lấy electron của sắt. Ai đó đã gõ phương trình trong @fig:tst-problem-balance, và một chương trình đã đếm các nguyên tử.

(a) Hãy điền ba ô trống.

(b) Một ion permanganate lấy bao nhiêu electron, nếu cuối cùng manganese (mangan) thành $\ce{Mn^2+}$? Một $\ce{Fe^2+}$ cho bao nhiêu? Hãy sửa phương trình.

(c) Vẽ một $\ce{MnO4-}$ cùng các ion sắt mà nó cần, với một mũi tên cho mỗi electron.

(d) Một dung dịch tím nhỏ giọt vào một dung dịch nhạt màu có sắt. Nếu theo phương trình sai, bạn sẽ nghĩ một giọt permanganate xử lí được một lượng sắt ít hơn thực tế bao nhiêu lần?

<!-- chb:allow Q003 the question shows an ion before and after, and the electron is left out on purpose -->
(e) Hãy chứng tỏ rằng bạn có thể cộng $\ce{Fe^2+ -> Fe^3+}$ vào bất kì phương trình nào bao nhiêu lần tuỳ ý, mà bài kiểm thử số nguyên tử vẫn xanh. Vậy vì sao một chương trình phải kiểm thử cả điện tích?
:::

::: figure fig:tst-problem-balance {fig=f5-02-problem-mass-balance width=0.95}
Dùng cho @exr:tst-charge. Cả bốn nguyên tố đều khớp. Phương trình có đúng không?
:::

::: exercise exr:tst-mean {level=2 kind=context}
Bạn nhờ bốn người bạn viết một hàm cho giá trị trung bình của một danh sách số. Một người viết đúng. Người thứ hai bắt đầu từ số thứ hai của danh sách, nhưng chia cho đủ số các số. Người thứ ba chia cho số ấy bớt đi một. Người thứ tư cộng số nhỏ nhất với số lớn nhất rồi chia cho 2.

(a) Bạn kiểm thử với danh sách 4, 5, 6. Trong bốn hàm, những hàm nào qua được?

(b) Tìm một danh sách có ba số làm đèn đỏ với cả ba hàm sai.

(c) Mỗi hàm cho gì với danh sách chỉ có một số 7?

(d) Hãy nêu hai điều phải đúng với mọi giá trị trung bình, dù các số là gì. Hai điều ấy bắt được những hàm sai nào?

(e) Hàm nên nói gì với một danh sách trống?
:::

::: exercise exr:tst-balance {level=2 kind=data}
Một chương trình lập kế hoạch cho các phần cân, và một sinh viên cân chúng. Rồi một chương trình thứ hai so khối lượng cân được với khối lượng trong kế hoạch. Nó nên có dung sai nào? Để tìm ra, người sinh viên đặt cùng một miếng đồng thau lên cân mười lần. Các số đọc được, tính bằng gam, là:

5,00; 5,01; 4,99; 5,00; 5,02; 4,99; 5,00; 5,01; 4,98; 5,00

(a) Các số đọc lệch khỏi 5,00 nhiều nhất là bao nhiêu? Đó là tỉ lệ nào?

(b) Chương trình đã định 4,99 g phèn xanh. Có người có thể đọc số 9 cuối thành số 4 và cân 4,94 g. Dung sai phải nằm giữa hai tỉ lệ nào, để độ phân tán của cân được qua, còn 4,94 thì không?

(c) Bây giờ kế hoạch ghi 0,10 g, vẫn trên cái cân ấy. Độ phân tán bây giờ là tỉ lệ nào? Bạn nói gì với tác giả của chương trình?
:::

## Việc cho cả một buổi tối

::: exercise exr:tst-smallest-set {level=3 kind=computation}
Với chín đầu vào của @fig:tst-against, bạn cần sáu bài kiểm thử. Nếu được tự chọn đầu vào, bạn cần ít hơn.

(a) Tìm một công thức mà mỗi lỗi từ 1 đến 6 ở @sec:tst-table đều gây hại. Đó nên là công thức của một muối có thật.

(b) Hãy chứng tỏ rằng không công thức đúng nào tìm ra được lỗi 7 hoặc lỗi 8.

(c) Hãy chứng tỏ rằng một dòng chữ sai không thể tìm ra cả hai lỗi ấy. Vậy số bài kiểm thử nhỏ nhất là bao nhiêu?

(d) Trên giấy, người bạn bí mật mang một trong tám lỗi. Bạn cần nhiều nhất bao nhiêu câu hỏi, nếu bắt đầu bằng công thức của mình?

(e) Vì sao với chương trình của riêng mình, bạn vẫn nên giữ sáu bài kiểm thử nhỏ?
:::

::: exercise exr:tst-unseen {level=3 kind=derivation views=true}
Một chất A chuyển chậm thành B, và không có gì khác xảy ra. Một chương trình tính cả hai nồng độ ở mỗi thời điểm. Nó có một bài kiểm thử: tổng của hai nồng độ phải giữ nguyên như lúc đầu. Đèn xanh. Nhưng chương trình đã viết hai cột dưới tên của nhau.

(a) Hãy viết bài kiểm thử thành một phương trình. Hãy chứng tỏ nó vẫn đúng khi A và B đổi chỗ.

(b) Giả sử bài kiểm thử tính một con số $f$ nào đó từ hai nồng độ $a$ và $b$. Muốn thấy hai cái tên bị đổi chỗ thì $f$ phải thế nào? Hãy nêu một $f$ thấy được điều đó.

(c) Vẽ mười phân tử lúc đầu và mười phân tử lúc sau, đúng như chúng có trong bình. Rồi vẽ điều mà cái bảng sai nói. Nếu A màu vàng và B không màu thì bạn sẽ thấy gì trong bình?

(d) Ethanol và dimethyl ether (đimetyl ete) đều có công thức $\ce{C2H6O}$. Một chương trình viết chất này thay cho chất kia trong một phương trình. Trong các bài kiểm thử ở @sec:tst-same, bài nào thấy được? Cái gì có thể thấy được?
:::

::: exercise exr:tst-no-table {level=3 kind=context}
Một người bạn viết một chương trình cho pH của một hỗn hợp. Bạn đưa vào lượng acid của giấm, lượng sodium hydroxide và thể tích, tất cả là những con số trên giấy. Không có bảng đáp án nào. Hãy dùng bốn câu hỏi của @fig:tst-four, và tìm ít nhất sáu bài kiểm thử cho chương trình. Với mỗi bài, hãy viết đầu vào, bạn so sánh cái gì, và một lỗi sẽ làm nó đỏ.

Dùng $\mathrm{p}K_\mathrm{a} = 4{,}76$. @fig:tst-limit giúp bạn được vài bài. Với 0,100 mol acid trong một lít và không có base, hãy tính pH mong muốn.
:::

::: exercise exr:tst-two-witnesses {level=3 kind=context}
Cái gì đã mất đi? Hai sinh viên mỗi người tự viết một chương trình. Cả hai lấy tệp số đọc của một phản ứng, và cả hai tìm được chu kì bán huỷ 8,0 h. Báo cáo viết: "Kết quả đã được một chương trình thứ hai, độc lập, xác nhận." Một năm sau có người làm lại thí nghiệm, và chu kì bán huỷ là 8,0 phút.

(a) Lỗi nằm ở đâu? Hai chương trình dùng chung những phần nào?

(b) Giả sử mỗi sinh viên trượt tay ở một trong mười chương trình. Giả sử mỗi lần trượt dẫn đến một trong 20 con số sai, với tần suất như nhau. Bao lâu một lần thì hai chương trình như thế nhất trí về cùng một con số sai?

(c) Giả sử cứ 100 tệp thì có một tệp mà tiêu đề của bảng bị sai. Khi hai chương trình nhất trí về một con số sai, lí do này hay gặp gấp bao nhiêu lần lí do kia?

(d) Ở đây, cách thứ hai đáng lẽ phải như thế nào? Hãy sửa câu trong báo cáo.
:::

::: exercise exr:tst-six-characters {level=3 kind=estimation}
"Việc gì phải chọn?" một người bạn nói. "Máy tính nhanh lắm. Cứ để nó thử mọi dòng chữ có sáu kí tự."

(a) Một dòng chữ có thể có 26 chữ hoa, 26 chữ thường, mười chữ số, hai dấu ngoặc, dấu chấm và dấu sao. Có bao nhiêu dòng chữ sáu kí tự?

(b) Giả sử một máy tính đọc một triệu dòng chữ trong một giây. Nó mất bao lâu? Còn với tám và với mười kí tự thì bao lâu?

(c) Bạn sẽ so với cái gì? Những lỗi nào ở @sec:tst-table có thể tìm ra bằng cách này mà không cần đáp án cho từng dòng chữ, và những lỗi nào thì không?

(d) Phèn xanh có mười kí tự. Điều đó nói gì về kế hoạch của người bạn?
:::
