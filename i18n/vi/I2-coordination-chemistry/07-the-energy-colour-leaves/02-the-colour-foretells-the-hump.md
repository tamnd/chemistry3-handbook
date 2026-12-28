---
title: Màu báo trước cái bướu
source: content/I2-coordination-chemistry/07-the-energy-colour-leaves/02-the-colour-foretells-the-hump.md
source_hash: b0d4e485
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @sec:cfs-add-electrons bạn đã cộng năng lượng của ba electron, và lúc ấy trông như chuyện ghi sổ. Bây giờ nó sẽ có ích.

## Những chỗ ngang nhau {#sec:hmp-even}

Muốn nói ai đó được lợi thì phải nói là so với cái gì. Chúng ta so với một ion cũng có sáu láng giềng ấy nhưng không có kệ. Electron của nó ngồi trên năm chỗ cao bằng nhau, đúng ở mức trung bình. Ta gọi đó là *những chỗ ngang nhau*.

::: figure fig:hmp-even-seats {fig=i2-07-even-seats width=1}
Tám electron của nickel(II). Bên trái là năm chỗ ngang nhau. Bên phải là hai kệ do sáu phối tử tạo ra. Sáu electron mỗi electron đi xuống 0,4 khe, còn hai electron đi lên 0,6.
:::

Trong @fig:hmp-even-seats, sáu electron mỗi electron được lợi 0,4, còn hai electron mỗi electron phải trả 0,6. Cộng lại là $6 \times 0{,}4 - 2 \times 0{,}6 = 1{,}2$ khe tiền lời.

::: definition def:hmp-stabilization (Năng lượng bền hoá bởi trường tinh thể) {lean="none: a sum of measured gaps with counted electrons"}
**Năng lượng bền hoá bởi trường tinh thể** là phần năng lượng mà các electron d của một ion nằm thấp hơn khi ở trên hai kệ, so với khi ở trên năm chỗ ngang nhau tại mức trung bình. Với hình bát diện có $a$ electron ở dưới và $b$ electron ở trên, nó bằng
<!-- chb:allow I001 các số trong công thức là số thập phân có dấu phẩy, công thức giống hệt bản tiếng Anh -->
$$(0{,}4\,a - 0{,}6\,b)\,\Delta_\mathrm{o}.$$
:::

Chúng ta viết nó thành số dương khi các electron nằm thấp hơn. Nhiều sách lại ghi dấu trừ. Trước khi chép một bảng, hãy xem cuốn sách ấy dùng cách nào.

::: pitfall pit:hmp-gap-and-gain (Khe chưa phải là phần lợi)
Khe là khoảng cách giữa hai kệ. Năng lượng bền hoá là phần lợi của tất cả các electron d cộng lại. Với nickel, khe là 102 kJ/mol còn năng lượng bền hoá là 122. Với manganese(II), khe cũng là 102, còn năng lượng bền hoá bằng không.
:::

## Ion nào không được lợi gì {#sec:hmp-count}

Bây giờ hãy đi dọc theo hàng, từ không electron đến mười, luôn luôn với spin cao. Ba electron đầu lần lượt ngồi xuống dưới. Mỗi electron đem về 0,4, nên tổng tăng dần: 0,4, 0,8, 1,2. Electron thứ tư phải lên trên, electron thứ năm cũng vậy. Mỗi electron lấy đi 0,6: còn 0,6, rồi 0. Từ electron thứ sáu, mọi chuyện lặp lại từ đầu.

::: figure fig:hmp-stabilization {fig=i2-07-stabilization-of-d0-to-d10 width=1}
Năng lượng bền hoá với sáu phối tử và spin cao, tính theo khe. Từ 5 đến 10, bức tranh của đoạn 0 đến 5 hiện ra thêm một lần nữa.
:::

Hai cái bướu. Để có chúng, ta chưa hề nhìn đến một con số nhiệt nào, chỉ cần hai số 0,4 và 0,6 cùng một quy tắc xếp chỗ.

::: law law:hmp-zero-for-0-5-10 (Không, năm và mười) {lean="none: a sum over a filling, done by hand in the text"}
Khi spin cao, ion có 0, 5 hoặc 10 electron d có năng lượng bền hoá bởi trường tinh thể bằng không. Điều này đúng với sáu láng giềng giống nhau và cả với bốn, dù khe rộng bao nhiêu.
:::

Vì sao với khe nào cũng phải thế? Có năm electron độc thân thì mỗi orbital trong năm orbital giữ đúng một electron. Có orbital đi lên, có orbital đi xuống, còn mức trung bình thì không nhúc nhích. Với mười electron cũng vậy, khi mỗi orbital giữ hai. Còn khi không có electron nào thì chẳng có ai để được lợi.

Đó là câu trả lời cho câu hỏi ở trang mở đầu. Calcium(II) không có electron d nào, manganese(II) có năm, kẽm(II) có mười. Trong hàng, chỉ ba ion ấy có các kệ được xếp đều. Kệ thì chúng có, nhưng chúng không được lợi gì từ kệ. Vì thế đường kẻ đi qua ba ion này.

## Nickel, từ màu của nó {#sec:hmp-nickel}

Cho đến lúc này, các độ cao trong @fig:hmp-stabilization vẫn tính theo khe. Mà khe là thứ bạn đo được bằng ánh sáng (@law:hue-which-band). Vậy hãy lấy màu mà thay vào.

::: figure fig:hmp-green {fig=i2-07-green-gives-a-heat width=1}
Từ màu lục đến một nhiệt lượng, trong bốn bước. Các dải của nickel(II) với nước lấy từ một bảng [@libretextslancashire2023].
:::

::: example ex:hmp-nickel-from-green (Một nhiệt lượng từ một màu)
*Câu hỏi.* Dải thứ nhất của $\ce{[Ni(H2O)6]^2+}$ nằm ở $\qty{8500}{cm^-1}$. So với những chỗ ngang nhau, ion nằm thấp hơn bao nhiêu?

*Dải nào?* Với tám electron d, dải thứ nhất chính là khe.

*Đếm.* Sáu electron ở dưới và hai ở trên: $6 \times 0{,}4 - 2 \times 0{,}6 = 1{,}2$ khe.

*Nhân.* $1{,}2 \times 8500 = \qty{10200}{cm^-1}$.

*Đổi đơn vị.* $\qty{1000}{cm^-1}$ là 11,96 kJ/mol, nên ta có $10{,}2 \times 11{,}96 = 122$ kJ/mol.

*Kết quả nói gì.* Nhiệt kế nói 126. Màu nói 122.
:::

Hãy dừng lại ở đây một lát. Con số 8500 đến từ một máy chiếu ánh sáng qua dung dịch màu lục. Con số 126 đến từ một cuốn sách về nhiệt, trong đó có người đã đo xem phải tốn bao nhiêu nhiệt để làm nickel sôi, để giật electron khỏi nguyên tử của nó và để hoà tan các muối của nó. Hai bên chẳng ai biết ai. Thế mà họ khớp nhau trong bề rộng của một nét bút chì.

Vậy trong phần dự đoán, lựa chọn thứ hai là đúng: chừng 100 kJ/mol. Con số của bạn gần đến đâu?

::: derivation der:hmp-hump-from-colour (Vì sao bướu phải là năng lượng bền hoá) {lean="none: rests on a model and on measured numbers"}
*Bước 1: tách nhiệt ra.* Hãy hình dung đường vào nước gồm hai bước. Trước tiên ion nhận sáu phân tử nước, nhưng electron d vẫn ngồi ở những chỗ ngang nhau. Sau đó các electron mới dọn sang hai kệ.

*Bước 2: chặng đầu thì trơn tru.* Khi các chỗ ngang nhau, ion là một quả cầu tròn mang điện. Từ kim loại này sang kim loại kế tiếp chỉ có kích thước đổi, và mỗi lần đổi một chút. Vậy nhiệt của chặng đầu phải nằm trên một đường trơn.

*Bước 3: chặng sau thì đã biết.* Nó cho $(0{,}4\,a - 0{,}6\,b)\,\Delta_\mathrm{o}$, tính từ cách xếp chỗ và từ khe.

*Bước 4: có ba ion chỉ có chặng đầu.* Với 0, 5 và 10 electron, chặng sau không cho gì cả. Điểm của ba ion ấy cho thấy đường trơn.

*Bước 5: trừ.* Phần mà một điểm nằm cao hơn đường qua ba điểm ấy chính là chặng sau.
:::

Trong những bước này, bước nào yếu nhất? Hãy xem lại bước 2. "Trơn" chỉ là một niềm hi vọng. Ta biết đường ấy ở đúng ba chỗ, còn ở giữa thì ta kẻ thẳng vì không có ý nào hay hơn. Cây bút chì không có lí thuyết. Hãy nhớ điều này đến bài thực hành số liệu, ở đó một đường kẻ khác sẽ cho những cái bướu khác.

## Bốn ion còn lại {#sec:hmp-others}

Khớp một lần thì có thể là may. Đây là bốn ion còn lại.

::: example ex:hmp-iron-cobalt-copper (Sắt, cobalt và đồng)
*Câu hỏi.* Các khe với sáu nước là 10 400, 9300 và $\qty{12400}{cm^-1}$ [@libretextscrystalfield2022; @raiguel2026]. Hãy đoán trước các bướu.

*Sắt(II), sáu electron.* Bốn ở dưới, hai ở trên: $4 \times 0{,}4 - 2 \times 0{,}6 = 0{,}4$ khe. $0{,}4 \times 10\,400 = 4160$, tức 50 kJ/mol. Đọc từ đường kẻ: 62.

*Cobalt(II), bảy electron.* Năm và hai: 0,8 khe. $0{,}8 \times 9300 = 7440$, tức 89 kJ/mol. Đọc được: 81. (Với bảy electron, dải thứ nhất không phải là khe. Khe phải được tính từ hai dải, và chúng tôi lấy 9300 đúng như trong bảng.)

*Đồng(II), chín electron.* Sáu và ba: 0,6 khe. $0{,}6 \times 12\,400 = 7440$, tức 89 kJ/mol. Đọc được: 92.

*Kết quả nói gì.* Chỗ sai lớn nhất là 12 kJ/mol. Thứ tự thì đúng, chỉ có cobalt và đồng ra bằng nhau, trong khi đường kẻ cho chúng cách nhau 11.
:::

::: example ex:hmp-chromium-two (Chromium(II), ở bướu bên kia)
*Câu hỏi.* Khe của $\ce{[Cr(H2O)6]^2+}$ là $\qty{13900}{cm^-1}$ [@libretextscrystalfield2022]. Nó báo trước điều gì?

*Đếm.* Bốn electron với spin cao: ba ở dưới và một ở trên. $3 \times 0{,}4 - 0{,}6 = 0{,}6$ khe.

*Nhân.* $0{,}6 \times 13\,900 = 8340$, tức 100 kJ/mol. Đọc được: 111.

*Kết quả nói gì.* Ở đây cũng khớp. Nhưng với chromium và đồng thì nên dè dặt. Bát diện của cả hai đều có hai khoảng cách dài, và khi ấy "khe" là một từ dùng cho cái có nhiều hơn hai kệ. @sec:hmp-measured sẽ trở lại chuyện này.
:::

::: figure fig:hmp-compare {fig=i2-07-foretold-and-read width=1}
Đoán trước từ màu, và đọc từ đường kẻ, tính bằng kJ/mol.
:::

Trong @fig:hmp-compare có năm cặp cột, và không cặp nào lệch nhau quá 12 kJ/mol. Với một phép tính viết vừa trên lề tờ báo thì thế là giỏi. Nó không hoàn hảo, và cũng không nên hoàn hảo. Khe được đo khi nước đã nằm yên quanh ion, nhiệt thì gồm mọi chuyện xảy ra khi ion đi vào nước, còn đường kẻ là một nét bút chì. Nếu cả năm cùng khớp đến chữ số cuối, chúng tôi đã phải đi tìm xem mình sai ở đâu.

::: figure fig:hmp-foretold {fig=i2-07-two-humps-foretold width=1}
Cả hàng, đoán trước từ các khe. Dưới mỗi điểm là khe tính bằng $\unit{cm^-1}$. Với scandium và titanium, chúng tôi không có khe cho sáu nước ở điện tích 2+.
:::

@fig:hmp-foretold có một thứ mà bảng nhiệt không có: một điểm cho vanadium. Khe của nó với nước là $\qty{12600}{cm^-1}$. Bướu của nó phải cao nhất trong tất cả.

::: figure fig:hmp-check-vanadium {fig=i2-07-check-hump-of-vanadium width=1}
Nửa bên trái của hàng. Chỗ của vanadium còn trống.
:::

::: check chk:hmp-vanadium
Hãy nhìn @fig:hmp-check-vanadium. Vanadium(II) có ba electron d.

1. Tại ba electron, đường bút chì cao bao nhiêu? Nó đi lên 54,2 kJ/mol cho mỗi electron, bắt đầu từ 2468,7 ở calcium.
2. Khe báo trước một cái bướu cao bao nhiêu?
3. Vậy điểm ấy phải nằm ở đâu?
4. Một trang mạng cho vanadium 2777 kJ/mol, và không nói con số lấy từ đâu [@lancashirecfse2026]. Nó cách câu trả lời của bạn bao xa? Bạn muốn biết thêm điều gì trước khi nói ai đúng?
:::
