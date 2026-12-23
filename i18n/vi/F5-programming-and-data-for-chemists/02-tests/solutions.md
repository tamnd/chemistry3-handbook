---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/02-tests/solutions.md
source_hash: e71fb67a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eight-green-lamps
1. Bài D. Bản sao cộng các chữ số, nên 10 thành 1 và 22 thành 4. Với `C10H22` nó được C 1, H 4. Ba bài kia không có con số nào hai chữ số.
2. `NaCl` chỉ làm lộ lỗi 1, với N 1 và C 1. `C6H12O6` chỉ làm lộ lỗi 2, với H 2 thay cho H 12.
3. Bạn ấy có thể đã nhân với khối lượng mol ở chỗ phải chia, hoặc dùng một khối lượng mol sai. Trong cả hai trường hợp, 0 g vẫn cho 0 mol.
4. Người bạn sai. Có ba nhóm, mỗi nhóm bốn O, vậy là 12. Bạn ấy được 7 vì tính $4 + 3$: cộng ở chỗ phải nhân.
:::

::: answer chk:nearly-the-same
1. Tính hiệu rồi chia cho số mong muốn. Với A, đó là $0{,}005/18{,}015 = 2{,}8 \times 10^{-4}$, với C là $15/96\,500 = 1{,}6 \times 10^{-4}$. Cả hai đều gần. B lệch một phần năm. Theo quy tắc này D không gần, vì mọi tỉ lệ của 0 đều là 0. Muốn nói $10^{-9}$ có đủ nhỏ hay không thì phải có đơn vị.
2. Một phần hai và một phần tư là những mảnh của máy, và ba phần tư là cả hai mảnh gộp lại. Vậy không có gì phải làm tròn. Một phần mười không phải là một tổng hữu hạn của những mảnh ấy.
3. Một nguyên tử hydrogen là $1{,}008/14\,000$, tức tỉ lệ $7 \times 10^{-5}$. Số mong muốn được biết trong phạm vi 0,05, và đó là $4 \times 10^{-6}$. Dung sai phải nằm giữa hai số ấy, ví dụ $2 \times 10^{-5}$.
4. `int` lớn nhất là khoảng $9{,}2 \times 10^{18}$, và $1{,}7 \times 10^{21}$ lớn hơn gần 200 lần. Con số lộn vòng, và bạn có thể nhận được bất cứ cái gì, có hay không có dấu trừ. Một `float64` thì chứa được nó, với 16 chữ số.
:::

::: answer chk:when-nobody-knows-the-answer
1. Lượng chất tan, C. Đó là $0{,}010\ \mathrm{L} \times 0{,}50\ \mathrm{mol/L} = 0{,}0050$ mol, và trong 50 mL thì thành 0,10 mol/L.
2. Dấu sai của hiệu pH − $\mathrm{p}K_\mathrm{a}$. Ở giữa, hiệu ấy bằng 0, và ở đó dấu không quan trọng.
3. Khối lượng của một muối có `·2H2O` trừ khối lượng của chính muối ấy có `·H2O` phải là 18,015 g/mol. Hoặc: dòng chữ đặt trong ngoặc với số 2 đằng sau phải có khối lượng gấp đôi.
4. Chúng có gì đó chung: cùng một bảng, cùng một công thức từ cùng một cuốn sách, hoặc một đoạn của cùng một chương trình. Bài kiểm thử chỉ thấy những gì hai bên làm khác nhau.
:::

::: answer chk:break-it-on-purpose
1. Bài B, bài duy nhất có dấu sao. Chương trình nói: position 6: found "*", which is no element.
2. Một công thức có con số hai chữ số, như công thức của đường. Trong một con số chỉ có một chữ số, số 9 được nhân với 0.
3. Lấy B. Nó thấy nhiều hơn và chạy nhanh hơn. Rồi lần lượt xem năm lỗi mà B không bắt được, và thêm một bài cho mỗi lỗi.
4. Lấy lỗi cài cuối cùng ra, và chạy các bài kiểm thử một lần nữa. Tất cả phải xanh.
:::

::: answer chk:stories-of-wrong-numbers
1. `run-1`, `run-10`, `run-11`, `run-12`, `run-2`, và cứ thế đến `run-9`. Với những cái tên dài bằng nhau, từ `run-01` đến `run-12`, hai thứ tự là một.
2. Một tổng không hỏi ai thuộc về ai, và các tỉ lệ thì như nhau trong cả hai trường hợp. Một bài kiểm thử so hai cái tên của mỗi cặp thì thấy.
3. Nếu chất đáng lẽ phải mất khối lượng thì nó lại có vẻ tăng, và nhà hoá học sẽ hỏi vì sao. Nếu gần như không có gì thay đổi, hoặc không ai biết nó phải đi về phía nào, thì sẽ không ai hỏi.
4. Ví dụ: "Chương trình mình đưa các bạn hôm thứ Hai có một dấu sai ở bước từ A sang B. Mọi kết quả từ đó đến nay bị ngược chiều. Đây là bản đã sửa, kèm một bài kiểm thử cho thấy lỗi ấy." Hãy nói cái gì sai, nó ảnh hưởng đến cái gì, và phải làm gì.
:::

## Những bước đầu tiên

::: answer exr:tst-celsius
(a) Ví dụ 0 → 273,15; 25 → 298,15; −273,15 → 0. (b) Chỉ 0 °C. (c) Hẹp hơn $5{,}0 \times 10^{-4}$. (d) Một lỗi.
:::

::: solution exr:tst-celsius
(a) Điểm đông của nước, một căn phòng ấm, và nhiệt độ thấp nhất có thể có. Bài cuối là một biên.

(b) Ở 0 thì cộng hay trừ cũng như nhau. Với 25, hàm sai cho 248,15, và với −273,15 nó cho 546,30. Vậy bài kiểm thử với số 0 là bài yếu nhất trong ba bài, dù ta nghĩ đến nó trước tiên.

(c) Nó cho 298 thay cho 298,15. Hiệu là 0,15, và $0{,}15/298{,}15 = 5{,}0 \times 10^{-4}$. Dung sai $10^{-6}$ thấy điều đó, còn dung sai $10^{-3}$ thì không.

(d) Không có nhiệt độ nào dưới −273,15 °C. Hàm nên báo một lỗi có nêu đầu vào. Đây là đầu vào sai của quy tắc 3 trong @alg:tst-choose.
:::

::: answer exr:tst-near-or-not
Gần: A và B. Không gần: C, D, E. Quy tắc của người bạn nói khác ở D và E.
:::

::: solution exr:tst-near-or-not
(a) Các tỉ lệ:

| Trường hợp | Hiệu | Tỉ lệ | Gần? |
| -- | --: | --: | -- |
| A | 0,002 | $2{,}7 \times 10^{-5}$ | có |
| B | 0,001 | $5{,}6 \times 10^{-5}$ | có |
| C | 0,027 | $1{,}1 \times 10^{-4}$ | không |
| D | $1{,}0 \times 10^{-7}$ | $5{,}6 \times 10^{-3}$ | không |
| E | 0,0001 | không có | không |

Trong trường hợp E, mọi tỉ lệ của 0 đều là 0, và chỉ số 0 chính xác mới là gần.

(b) Với D và E, bạn ấy nói "gần". Trong trường hợp D, hai số khác nhau ở chữ số thứ ba, và quy tắc của bạn ấy không thấy được, vì cả hai nhỏ hơn 0,01 rất nhiều. Ở đây tỉ lệ nói đúng. Trong trường hợp E, không quy tắc nào tự nó giúp được. Bạn phải biết đơn vị, và biết một số không được phép lớn đến đâu: 0,0001 mol điện tích là quá nhiều, còn 0,0001 g trên một cái cân nhà bếp thì chẳng là gì.
:::

::: answer exr:tst-read-test
(a) Nó hỏi có đúng là không có lỗi và danh sách có hai nguyên tố hay không. (b) Xanh. (c) Nó cho N 1 và C 1, và đèn xanh. (d) So từng số đếm.
:::

::: solution exr:tst-read-test
(a) Tên các nguyên tố và số đếm của chúng có in ra trong dòng đỏ, nhưng không ai so chúng.

(b) Danh sách có hai nguyên tố, sodium và chlorine (clo). Vậy đèn xanh, và khối lượng sẽ lớn gấp 2,6 lần giá trị đúng.

(c) Nitrogen và carbon cũng là hai nguyên tố. Công thức đáng lẽ làm lộ lỗi 1 lại không làm lộ nó, vì bài kiểm thử hỏi nhầm chỗ.

(d) `if err != nil || atoms["Na"] != 1 || atoms["Cl"] != 1 {`. Một bộ phân tích cú pháp tìm ra thêm nguyên tố thứ ba thì vẫn qua được. Bạn thấy được cả điều đó nếu thêm `|| len(atoms) != 2`.
:::

::: answer exr:tst-empty-input
Không có một đáp án đúng duy nhất. Một thông báo nêu dòng 87, trong khi mọi dòng khác đều xong, giúp phòng thí nghiệm nhiều nhất.
:::

::: solution exr:tst-empty-input
(a) 0,000 trông như một kết quả. Có người tính trung bình cả cột, và số ấy sẽ quá nhỏ. Với thông báo, danh sách đầy đủ trừ một dòng, và có người đi hỏi được mẫu 87 là gì. Chương trình dừng lại cũng trung thực, nhưng 113 dòng tốt phải đợi một dòng xấu.

(b) "dòng 87: công thức trống; đã bỏ qua dòng này". Nó nói ở đâu, tìm thấy gì, và chương trình đã làm gì.

(c) Đầu vào: một danh sách ba dòng, dòng thứ hai trống. Mong muốn: hai khối lượng, và một thông báo nêu dòng 2. Một bài kiểm thử chỉ với dòng chữ trống cũng tốt: mong muốn là một lỗi.
:::

## Thêm một ý nữa

::: answer exr:tst-two-orders
(a) 100 từ bên trái, 101 từ bên phải; tổng thật là 101,2. (c) Nhiều nhất $1{,}1 \times 10^{-13}$; thực tế là $1{,}4 \times 10^{-14}$. (d) Các số nhỏ trước.
:::

::: solution exr:tst-two-orders
(a) Từ bên trái: $100 + 0{,}4 = 100{,}4$, làm tròn thành 100. Chuyện ấy xảy ra thêm hai lần, và cuối cùng là 100. Từ bên phải: $0{,}4 + 0{,}4 = 0{,}8$, rồi 1,2, rồi 101,2, làm tròn thành 101. Ở đây các số nhỏ được lớn lên cùng nhau trước, rồi mới gặp số lớn.

(b) Mọi số đều dương, nên tổng lớn dần qua từng bước, và không tổng nào trên đường đi lớn hơn $S$. Mỗi lần làm tròn sai nhiều nhất $u$ lần tổng lúc ấy, vậy nhiều nhất là $uS$. Có $n$ lần làm tròn. Nếu tất cả lệch về cùng một phía thì sai số là $n \times u \times S$. Ta nói "khoảng", vì mỗi lần làm tròn làm việc với một tổng đã hơi sai sẵn.

(c) $1000 \times 1{,}1 \times 10^{-16} = 1{,}1 \times 10^{-13}$. Sai số là $1{,}4 \times 10^{-12}/100 = 1{,}4 \times 10^{-14}$. Nó hợp, và còn dư chỗ, vì có những lần làm tròn lệch về phía kia.

(d) Các tín hiệu nhỏ trước, tín hiệu khổng lồ sau cùng. Nếu bắt đầu từ tín hiệu khổng lồ thì mỗi tín hiệu nhỏ mất đi những chữ số cuối của mình, một triệu lần.
:::

::: answer exr:tst-digits-lost
(a) Sáu, sáu và hai. (b) Chỉ có 15. (c) Khoảng 13 phần trăm từ cái cân và $4 \times 10^{-14}$ từ máy tính. (d) Thêm chữ số trong máy không đem lại được cái mà cân không thấy.
:::

::: solution exr:tst-digits-lost
(a) 25,4302 và 25,4317 có sáu chữ số. Bốn chữ số đầu giống nhau và biến mất trong phép trừ. 0,0015 có hai chữ số.

(b) Hai chữ số của 15 là từ cái cân. Các số không và 568 ở cuối là sai số làm tròn của máy tính. Nó không giữ chính xác được khối lượng nào trong hai khối lượng.

(c) Mỗi khối lượng có thể sai chừng 0,0001 g. Trường hợp xấu nhất, hai sai số cộng lại thành 0,0002 g, và $0{,}0002/0{,}0015 = 0{,}13$. Máy tính thêm một tỉ lệ $4 \times 10^{-14}$. Vậy cái cân quyết định, hơn máy tính trên một triệu triệu lần. Một bài kiểm thử cho *chương trình* có thể dùng dung sai $10^{-9}$. Còn cái bạn ghi vào sổ là 0,0015 g.

(d) Các chữ số đã mất khi cân hai khối lượng. Bạn có thể lấy nhiều cặn hơn, một cái đĩa nhẹ hơn hoặc một cái cân tốt hơn.
:::

::: answer exr:tst-above-twenty
(b) Đầu vào lớn nhất. (c) Tích không còn vừa trong 64 bit. (d) Ở khoảng $3 \times 10^9$ nguyên tử.
:::

::: solution exr:tst-above-twenty
(a) $n! = n \times (n-1) \times (n-2)!$. Thừa số cuối triệt tiêu, và còn lại $n(n-1)/2$. Nói bằng lời: mỗi nguyên tử trong $n$ nguyên tử có $n-1$ bạn ghép, và mỗi cặp đã được đếm hai lần.

(b) Quy tắc 2: mỗi biên một bài. Bốn phân tử của người ấy đều nhỏ. Câu hỏi "vậy phân tử lớn nhất mà có người sẽ gõ là gì?" đã có thể dẫn đến 21.

(c) $21!$ là $5{,}1 \times 10^{19}$, còn số nguyên lớn nhất có 64 bit là $9{,}2 \times 10^{18}$. Tích lộn vòng và có dấu trừ. Số cặp ít hơn không: ai thấy cũng phải dừng lại. Số 0 ở 22 thì tệ hơn. Trong một tổng của nhiều phân tử, sẽ không ai thấy nó.

(d) Chương trình tính $n(n-1)$ trước khi chia, và số ấy phải nhỏ hơn $9{,}2 \times 10^{18}$. Căn bậc hai là $3{,}0 \times 10^9$. Chừng ấy nguyên tử carbon nặng $3{,}0 \times 10^9/(6{,}0 \times 10^{23}) \times 12\ \mathrm{g} = 6 \times 10^{-14}\ \mathrm{g}$. Bạn không thấy được mẩu này. Vậy ở đây cũng có biên. Nó chỉ nằm xa hơn nhiều.
:::

::: answer exr:tst-charge
(a) +9, +5, không bằng nhau. (b) Năm và một: $\ce{MnO4- + 5 Fe^2+ + 8 H+ -> Mn^2+ + 5 Fe^3+ + 4 H2O}$. (d) Năm lần.
:::

::: solution exr:tst-charge
(a) Trước: $-1 + 2 + 8 = +9$. Sau: $+2 + 3 = +5$.

(b) Trong $\ce{MnO4-}$, manganese có số oxi hoá +7, và cuối cùng là +2. Nó lấy năm electron. Mỗi ion sắt đi từ +2 lên +3 và cho một. Vậy một permanganate cần năm ion sắt. Khi ấy điện tích là $-1 + 10 + 8 = +17$ ở vế trước và $+2 + 15 = +17$ ở vế sau.

(c) Vẽ một ion permanganate ở giữa và năm ion sắt xung quanh. Từ mỗi ion sắt có một mũi tên đi đến manganese. Nếu bạn chỉ vẽ một ion sắt thì bốn mũi tên không có chỗ bắt đầu.

(d) Phương trình sai nói một sắt cho một permanganate, còn phương trình đúng nói năm. Bạn sẽ tính ra lượng sắt ít hơn thực tế năm lần.

(e) Ở cả hai vế, số sắt tăng một, và trong số đếm nguyên tử không có gì khác thay đổi. Vậy bài kiểm thử vẫn xanh với một, hai hay một trăm lần. Điện tích tăng 2 ở vế trái và 3 ở vế phải, nên mỗi lần hiệu của chúng thay đổi 1. Trước khi bắt đầu, chưa có sắt, vế trái có +7 và vế phải +2. Chúng gặp nhau sau đúng năm bước. Các nguyên tử để lại cả một họ phương trình, và điện tích chọn ra một phương trình trong đó.
:::

::: answer exr:tst-mean
(a) Hàm đúng và hàm thứ tư. (b) Ví dụ 1, 2, 6. (c) 7; 0; không có số; 7. (d) Nó nằm giữa số nhỏ nhất và số lớn nhất, và nó tăng 10 nếu mọi số tăng 10. (e) Một lỗi.
:::

::: solution exr:tst-mean
(a) Hàm đúng cho 5. Hàm thứ hai cho $11/3 = 3{,}7$, hàm thứ ba $15/2 = 7{,}5$, và hàm thứ tư $(4 + 6)/2 = 5$. Vậy hàm thứ tư qua được.

(b) Trung bình của 1, 2, 6 là 3. Hàm thứ hai cho $8/3 = 2{,}7$, hàm thứ ba $9/2 = 4{,}5$, và hàm thứ tư 3,5. Danh sách 4, 5, 6 đã quá ngay ngắn. Khi các số cách đều nhau, điểm giữa hai đầu chính là trung bình.

(c) Hàm thứ hai bắt đầu ở sau con số duy nhất và cho 0. Hàm thứ ba chia 7 cho 0. Với một `float64`, Go cho dấu hiệu vô cùng, `+Inf`, và không báo lỗi. Hai hàm kia cho 7. Danh sách có một số là một biên, và nó tìm ra cả hai lỗi lệch một.

(d) 3,7 nhỏ hơn mọi số trong 4, 5, 6, và 7,5 thì lớn hơn. Vậy quy tắc "giữa số nhỏ nhất và số lớn nhất" bắt được hàm thứ hai và hàm thứ ba. Tăng mọi số thêm 10 cũng bắt được chúng: hàm thứ hai tăng 6,7, và hàm thứ ba tăng 15. Hàm thứ tư giữ đúng cả hai quy tắc, và cả quy tắc về thứ tự. Với nó, bạn cần một danh sách mà bạn biết trung bình.

(e) Không có gì thì không có trung bình. Hàm báo một lỗi, chứ không cho số 0.
:::

::: answer exr:tst-balance
(a) 0,02 g, tức tỉ lệ 0,4 phần trăm. (b) Giữa 0,4 và 1,0 phần trăm. (c) 20 phần trăm; chương trình cần một độ lớn cùng với một tỉ lệ.
:::

::: solution exr:tst-balance
(a) Hai số đọc 5,02 và 4,98 lệch 0,02 g. $0{,}02/5{,}00 = 0{,}004$.

(b) $0{,}02/4{,}99 = 0{,}004$ phải được qua. $(4{,}99 - 4{,}94)/4{,}99 = 0{,}010$ thì không. Dung sai 0,7 phần trăm nằm giữa hai số ấy. Mười số đọc là ít, và số thứ mười một có thể lệch xa hơn. Nếu chuyện đó hay xảy ra thì cái cân quá thô để tìm ra lần trượt tay này.

(c) $0{,}02/0{,}10 = 0{,}2$. Độ phân tán của cân không nhỏ đi theo phần cân, nên tỉ lệ lớn lên. Một quy tắc với 0,7 phần trăm sẽ cho phép 0,0007 g, mà cái cân này hoàn toàn không hiện được. Phần cân nhỏ nào cũng sẽ làm đèn đỏ. Hãy nói với tác giả là trong mọi trường hợp nên cho phép 0,02 g, và chỉ dùng tỉ lệ cho những phần cân lớn.
:::

## Việc cho cả một buổi tối

::: hint exr:tst-smallest-set
Hãy ghi lại mỗi quy tắc trong sáu quy tắc cần gì: một kí hiệu có hai chữ cái, một con số có hai chữ số, và cứ thế. Rồi tìm một muối có ion hữu cơ và có nước. Với câu (c), hãy hỏi bản sao mang lỗi 7 nói gì với một dòng chữ còn có cả một dấu ngoặc mở.
:::

::: answer exr:tst-smallest-set
(a) Ví dụ `Ca(CH3COO)2·10H2O`. (c) Ba. (d) Hai.
:::

::: solution exr:tst-smallest-set
(a) Công thức cần một kí hiệu có hai chữ cái (1), một con số có hai chữ số (2), một dấu ngoặc có số đằng sau và có hơn một nguyên tử bên trong (3 và 4), một nguyên tố xuất hiện hai lần trong cùng một mảnh (5), và nước có số đứng trước (6). `Ca(CH3COO)2·10H2O` có tất cả. Danh sách đúng là Ca 1, C 4, H 26, O 14. Mười phân tử nước là do chúng tôi bịa ra cho bài kiểm thử này. Với một bộ phân tích cú pháp thì điều đó không quan trọng.

(b) Trong một công thức đúng, không có gì lạ để bỏ qua, và không dấu ngoặc nào còn mở. Vậy hai dòng ấy của chương trình không bao giờ được dùng đến, và cái gì không dùng đến thì không thể sai.

(c) Lấy một dòng chữ có một kí tự lạ *và* một dấu ngoặc mở. Bản sao mang lỗi 7 bỏ qua kí tự ấy, đi đến cuối, thấy dấu ngoặc còn mở và báo lỗi. Bản sao mang lỗi 8 quên dấu ngoặc, nhưng nó thấy kí tự lạ và cũng báo lỗi. Bài kiểm thử mong muốn một lỗi, và cả hai đèn đều xanh. Vậy mỗi lỗi trong hai lỗi ấy cần một dòng chữ sai của riêng mình, và các lỗi từ 1 đến 6 cần ít nhất một công thức đúng. Như thế là ba, và @fig:tst-answer có một bộ như vậy. Chúng tôi đã chạy nó, và cả tám bản sao đều đỏ.

::: figure fig:tst-answer {fig=f5-02-answer-matrix width=1}
Ba bài kiểm thử cho tám lỗi. Một công thức dài làm việc của bốn công thức ngắn.
:::

(d) Hai. Trước hết hãy hỏi công thức dài. Các bản sao cho những danh sách này:

| Lỗi | Ca | C | H | O |
| -- | --: | --: | --: | --: |
| 1 | 0 | 5 | 26 | 14 |
| 2 | 1 | 4 | 6 | 4 |
| 3 | 1 | 2 | 23 | 12 |
| 4 | 1 | 2 | 23 | 14 |
| 5 | 1 | 2 | 26 | 12 |
| 6 | 1 | 4 | 8 | 5 |
| 7 hoặc 8 | 1 | 4 | 26 | 14 |

Cả sáu danh sách sai đều khác nhau, nên với chúng một câu trả lời là đủ. Nếu danh sách đúng, hãy hỏi `Water`. Bản sao nào trả lời bằng một danh sách thì mang lỗi 7, và bản sao nào nói "lỗi" thì mang lỗi 8.

Hàng của lỗi 4 cần một lời giải thích. Trong bản sao của chúng tôi, con số sau dấu ngoặc nhân oxygen của cả dấu ngoặc, mà ở đó có hai nguyên tử oxygen. Nếu người bạn chỉ gấp đôi chữ O cuối cùng thì câu trả lời là O 13. Nó vẫn khác mọi danh sách kia.

(e) Một đèn đỏ nên chỉ ra chỗ sai. Công thức dài nói "có gì đó không ổn", và bạn cần cái bảng để biết đó là gì. Trong sáu bài nhỏ, bài đỏ gọi được tên quy tắc. Ngoài ra, một chương trình có thể có hai lỗi cùng lúc, và khi ấy các danh sách trong bảng này không giúp được.
:::

::: hint exr:tst-unseen
Hãy viết tổng hai lần, một lần là $a + b$ và một lần với hai tên đổi chỗ. Loại biểu thức nào thay đổi khi bạn đổi chỗ hai chữ?
:::

::: answer exr:tst-unseen
(b) $f(a, b)$ phải khác $f(b, a)$, ví dụ $f = a$ hoặc $f = a - b$, với một đáp án đã biết ở lúc đầu. (d) Không bài nào.
:::

::: solution exr:tst-unseen
(a) Bài kiểm thử nói $a + b = c_0$ ở mọi thời điểm, trong đó $c_0$ là nồng độ lúc đầu. Khi hai tên đổi chỗ, nó nói $b + a = c_0$. Đó vẫn là câu ấy.

(b) Bài kiểm thử chỉ thấy được việc đổi chỗ nếu $f(b, a)$ là một con số khác $f(a, b)$. Tổng thì như nhau, tích cũng vậy, và số lớn hơn trong hai số cũng vậy. Hiệu $a - b$ thì đổi dấu. Cách đơn giản nhất là chính $a$, ở một thời điểm mà bạn biết nó: lúc đầu tất cả đều là A, nên $a = c_0$ và $b = 0$. Đây là câu hỏi thứ ba của @fig:tst-four.

(c) Trong bình: mười chấm vàng lúc đầu, và về sau ví dụ bảy chấm vàng và ba chấm không màu. Trong cái bảng sai: mười chấm không màu lúc đầu, và về sau ba vàng bảy không màu. Trong hình nào cũng có mười phân tử, nên cái tổng hài lòng. Nhưng cái bình trên bàn bạn bắt đầu với màu vàng rồi nhạt dần, còn cái bảng nói ngược lại. Một cái nhìn vào bình là một bài kiểm thử mà tổng không thay thế được.

(d) Nguyên tử, điện tích và khối lượng đều như nhau, nên mọi bài kiểm thử đếm chúng vẫn xanh. Hai chất chỉ khác nhau ở chỗ cái gì liên kết với cái gì. Một bài kiểm thử có thể so các *tên* ở hai vế với một danh sách. Hoặc nó so các cấu trúc viết ra, `CH3CH2OH` và `CH3OCH3`. Bộ phân tích cú pháp làm ra cùng một danh sách từ cả hai, nên việc so sánh phải đến trước bộ phân tích cú pháp.
:::

::: hint exr:tst-no-table
Hãy bắt đầu từ câu hỏi thứ ba. Bạn biết gì nếu không có base, nếu không có acid, nếu không có cả hai, và nếu lượng base bằng một nửa lượng acid?
:::

::: answer exr:tst-no-table
Khi không có base, pH là 2,88. Lời giải có chín bài kiểm thử.
:::

::: solution exr:tst-no-table
Với 0,100 mol acid trong một lít, gọi $x$ là nồng độ của proton. Khi ấy $x^2/(0{,}100 - x) = 10^{-4{,}76}$. Nghiệm là $x = 1{,}31 \times 10^{-3}$ mol/L, và pH là 2,88.

| Câu hỏi | Đầu vào: acid, base (mol), lít | So sánh | Đỏ khi |
| ------- | ---------------- | ---------------- | ---------------- |
| giới hạn | 0,100; 0; 1 | pH 2,88 | lấy nhầm nghiệm |
| giới hạn | 0,100; 0,050; 1 | pH 4,76 | tỉ lệ bị đảo ngược |
| giới hạn | 0; 0,010; 1 | pH 12,00 | base bị bỏ quên |
| giới hạn | 0; 0; 1 | pH 7,00 | chia cho số không |
| giữ nguyên | bất kì | acid cùng ion của nó bằng lượng đã cho vào | một lượng bị mất |
| giữ nguyên | bất kì | điện tích dương bằng điện tích âm | ion sodium bị bỏ quên |
| giữ nguyên | 0,200; 0,100; 2 | cùng pH như với 0,100; 0,050; 1 | lấy lượng chất làm nồng độ |
| thay đổi | 0,100, rồi 0,010; 0,020; 0,030 | mỗi lần pH đều tăng | một dấu sai |
| cách thứ hai | bất kì | đưa pH trở lại vào phương trình của $K_\mathrm{a}$ | vòng lặp dừng quá sớm |

Giá trị 4,76 ở hàng thứ hai chỉ gần đúng, vì một ít phân tử acid tự nhường proton. Vậy bài này cần dung sai chừng 0,01, và bạn nói được lí do. Bạn không cần cả chín. Bốn giới hạn và điện tích đã đủ tìm ra phần lớn những lần trượt tay mà người ta mắc phải ở đây.
:::

::: hint exr:tst-two-witnesses
Hãy lần theo con số 8,0 ngược về bàn tay đã ghi số đọc đầu tiên. Hai lối gặp nhau ở đâu?
:::

::: answer exr:tst-two-witnesses
(a) Trong tệp; đơn vị của thời gian bị sai hoặc bị thiếu. (b) Một lần trong 2000. (c) 20 lần.
:::

::: solution exr:tst-two-witnesses
(a) Con số 8,0 đúng, còn đơn vị thì sai. Các số được đọc mỗi phút một lần, mà tiêu đề của cột ghi giờ, hoặc không ghi gì. Cả hai chương trình đọc cùng một cột. Chúng chung nhau cái tệp, tiêu đề của nó, và tất cả những gì đã xảy ra trước đó. Cái đã mất là đơn vị.

(b) Người thứ nhất trượt tay ở 1 trong 10 chương trình, và người thứ hai cũng vậy. Cả hai cùng trượt trong 1 trên 100 trường hợp. Xác suất để cả hai rơi vào cùng một số trong 20 số là 1/20. Gộp lại là $0{,}1 \times 0{,}1/20 = 1/2000$.

(c) $0{,}01/(1/2000) = 20$. Vậy khi hai chương trình nhất trí mà sai, trước hết hãy xem chúng có gì chung. Việc hai chương trình nhất trí nói nhiều về hai chương trình ấy. Nó không nói gì về cái tệp.

(d) Cách thứ hai phải bắt đầu từ trước chỗ hai lối gặp nhau. Có thể xem sổ ghi của người đã đo, hoặc đo lại một điểm. Một câu trung thực là: "Hai chương trình do hai người viết cho cùng một chu kì bán huỷ từ cùng một tệp. Đơn vị của thời gian chưa được kiểm tra."
:::

::: hint exr:tst-six-characters
Đếm số lựa chọn cho một vị trí, rồi nhân sáu lần. Với câu (c), hãy hỏi bạn biết gì về một dòng chữ mà không cần đếm nguyên tử của nó.
:::

::: answer exr:tst-six-characters
(a) $8{,}3 \times 10^{10}$. (b) 23 giờ, 11 năm và 50 000 năm. (c) Chắc chắn là lỗi 7 và 8; các lỗi khác chỉ khi có cách thứ hai.
:::

::: solution exr:tst-six-characters
(a) Có $26 + 26 + 10 + 2 + 2 = 66$ kí tự, và $66^6 = 8{,}3 \times 10^{10}$.

(b) $8{,}3 \times 10^{10}/10^6 = 8{,}3 \times 10^4$ giây, tức 23 giờ. Thêm hai kí tự thì lâu gấp $66^2 = 4356$ lần: 11 năm cho tám kí tự, và khoảng 50 000 năm cho mười.

(c) Đọc một dòng chữ thì nhanh. Biết đáp án đúng thì chậm. Với $8 \times 10^{10}$ dòng chữ, không ai ngồi đếm nguyên tử. Không cần đếm, bạn biết điều này: một dòng chữ có kí tự hoặc kí hiệu không tồn tại phải bị từ chối, và một dòng chữ có dấu ngoặc không khép cũng vậy. Nhờ đó bạn tìm ra lỗi 7 và 8. Với các lỗi từ 1 đến 6, bạn cần một chương trình thứ hai hoặc một quy tắc thuộc loại thứ hai, như "`(OH)2` có số nguyên tử gấp đôi `(OH)`", và quy tắc này tìm ra lỗi 3 và 4.

(d) `CuSO4·5H2O` nằm trong phần mất 50 000 năm. Thử tất cả thì thất bại từ rất lâu trước khi các công thức trở nên thú vị. Sáu bài kiểm thử đã chọn mất chưa đến một giây. Một lựa chọn có lí do đáng giá hơn một cái máy nhanh.
:::
