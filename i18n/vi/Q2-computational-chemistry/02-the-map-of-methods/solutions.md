---
title: Lời giải
source: content/Q2-computational-chemistry/02-the-map-of-methods/solutions.md
source_hash: "850f8110"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lev-place
1. A là HF/STO-3G, B là HF/cc-pVQZ, C là MP2/cc-pVDZ, D là MP2/cc-pVQZ, E là CCSD(T)/STO-3G, F là CCSD(T)/cc-pVDZ. Góc trên bên phải để trống.
2. Năng lượng theo MP2 trong bộ cc-pVTZ, ở cấu trúc mà B3LYP tìm ra trong def2-SVP. Bộ hàm lớn hơn được dùng cho năng lượng. Một cấu trúc nằm ở đáy thung lũng, nơi mà một sai số nhỏ về chỗ của các nguyên tử chỉ tốn ít năng lượng.
3. Điểm cuối của một con đường, câu trả lời tốt nhất của một định thức. Con đường đi lên vẫn còn thiếu.
:::

::: answer chk:lev-missing
1. Ba trong số đó. Mỗi electron cảm nhận lực hút của các hạt nhân, mỗi electron cảm nhận đám mây trung bình của các electron khác, và các electron có spin như nhau thì tránh nhau. Hai electron có spin ngược nhau không tránh nhau ở từng khoảnh khắc, và hai đám mây không chạm nhau thì không nghiêng cùng nhau.
2. $0{,}063/4{,}3^2 = 0{,}0034$ kJ/mol. Chương trình in ra 0,00336.
3. Với 20 hàm, $P = 210$ và có $210 \times 211/2 = 22\,155$ tích phân. Với 40 hàm, $P = 820$ và có 336 610 tích phân. Thừa số là 15,2, đã gần 16.
:::

::: answer chk:lev-safe
1. Với ethanol và với nước ở hình dạng của chúng. Trong $\ce{H2}$ ở 300 pm, bốn lần độ dài liên kết, hai định thức tốt gần như nhau. Trong ethene có một nửa bị xoay đi một góc vuông, liên kết thứ hai đã đứt, và tình hình cũng giống như vậy.
2. $0{,}05^2/1{,}0 = 0{,}0025\ E_\mathrm{h}$, tức là 6,6 kJ/mol.
3. Trong MP2, mỗi cú nâng được tính riêng, từ những orbital và mức năng lượng không còn thay đổi. Trong CCSD, độ lớn của mỗi cú nâng phụ thuộc vào độ lớn của những cú khác, nên phải đi vòng cho đến khi chúng khớp với nhau.
:::

::: answer chk:lev-pull
1. B và D, hai đường không có thung lũng. HF là một phương pháp như thế, và B3LYP không có hiệu chỉnh cũng vậy.
2. B3LYP có 20 phần trăm, PBE không có chút nào.
3. Nó chỉ cần chỗ và loại của các nguyên tử. Không tích phân nào, không vòng nào phụ thuộc vào nó.
:::

::: answer chk:lev-finish
1. Bạn có 62 giờ. Việc A mất $10\ \text{min} \times 4^4$, tức là 43 giờ, và việc D mất $2\ \text{h} \times 3^3$, tức là 54 giờ. Cả hai xong kịp. Việc B mất $1\ \text{h} \times 2^7 = 128$ giờ, và việc C mất $0{,}5\ \text{h} \times 3^5$, tức là 122 giờ.
2. Kích thước gấp đôi, và thời gian gấp 16, tức là $2^4$. Luỹ thừa là 4.
3. Với một phân tử nhỏ, những phần có luỹ thừa thấp chiếm phần lớn thời gian: đọc đầu vào, phỏng đoán đầu tiên, lưới điểm. (Còn nhiều câu trả lời tốt khác.)
:::

::: answer chk:lev-defend
1. Lựa chọn thứ hai. Ai cũng dùng một mức lí thuyết thì đó chưa phải là lí do. Mức ấy thiếu lực hút tầm xa, mà cặp phân tử này cần đúng thứ đó, và chưa có trường hợp đã biết nào được thử.
2. Trung bình là 0, độ lớn trung bình là 6 kJ/mol, và trường hợp tệ nhất là −9 kJ/mol.
3. Hai vế có hai bộ hàm khác nhau. Bộ nhỏ hơn nằm cao hơn rất nhiều, và ở vế kia không có gì triệt tiêu phần ấy.
:::

## Những bước đầu tiên

::: solution exr:lev-read-five-names
*(a)* Hartree-Fock trong bộ cc-pVTZ. Cái tên không nói cấu trúc lấy từ đâu.

*(b)* Năng lượng theo CCSD(T) trong cc-pVTZ, ở cấu trúc theo MP2 trong cc-pVDZ.

*(c)* Phiếm hàm PBE có hiệu chỉnh D4, trong bộ def2-SVP.

*(d)* Năng lượng theo B3LYP có D4 trong def2-TZVP, ở cấu trúc của GFN2-xTB.

*(e)* Bộ hàm, và mức lí thuyết của các cấu trúc.
:::

::: solution exr:lev-names-and-times
*(a)* Thứ tự nào cũng là một phỏng đoán tốt, nếu bạn viết nó ra trước khi tính. Nhiều việc có luỹ thừa cao thì dài hơn vẻ ngoài của chúng.

*(b)* Việc 1 mất $5\ \text{min} \times 3^3 = 135$ min, 2,3 giờ. Việc 2 mất $5\ \text{min} \times 3^4 = 405$ min, 6,8 giờ. Việc 3 mất $2\ \text{min} \times 4^5 = 2048$ min, 34 giờ. Việc 4 mất $1\ \text{min} \times 3^7 = 2187$ min, 36 giờ.

*(c)* Việc 4. Sai 1,5 lần về kích thước thành sai $1{,}5^7 = 17$ lần về thời gian. Với việc 1 thì chỉ là $1{,}5^3 = 3{,}4$.
:::

::: solution exr:lev-thirty-functions
*(a)* $P = 30 \times 31/2 = 465$.

*(b)* $465 \times 466/2 = 108\,345$.

*(c)* $8 \times 108\,345 = 866\,760$ byte, chưa đến một megabyte.

*(d)* $30^4/8 = 101\,250$. Con số này thấp hơn 6,5 phần trăm.
:::

::: solution exr:lev-who-sees-it
*(a)* Không. Bộ hàm không giúp được gì, vì một định thức không có chỗ cho lực ấy.

*(b)* Không. Nó cộng các ô nhỏ lại, và mỗi ô chỉ biết vùng quanh mình.

*(c)* Có, nhờ hiệu chỉnh.

*(d)* Có. Nâng cùng lúc một electron trong mỗi đám mây chính là điều cần có.

*(e)* Có. Phần cuối cùng của nó nhìn vào hai chỗ cùng một lúc.

*(f)* Không. Xem (a) và (b): một bộ hàm lớn hơn không bao giờ thêm vào được thứ mà phương pháp đã bỏ đi.
:::

## Một cây bút chì và một chút thời gian

::: solution exr:lev-power-from-two
*(a)* Từ $t_1 = cK_1^p$ và $t_2 = cK_2^p$ suy ra $t_2/t_1 = (K_2/K_1)^p$. Lấy logarit hai vế được $\ln(t_2/t_1) = p\,\ln(K_2/K_1)$, rồi bạn chia.

*(b)* $t_2/t_1 = 166{,}3/57{,}2 = 2{,}91$ và $K_2/K_1 = 202/106 = 1{,}906$. Vậy $p = 1{,}067/0{,}645 = 1{,}65$.

*(c)* Chẳng hạn: các phân tử còn nhỏ, nên những phần có luỹ thừa thấp hơn vẫn đáng kể. Và trong một mạch, những phần ở xa nhau không xen phủ, nên một số tích phân được bỏ qua hoặc tốn ít.

*(d)* Tỉ số của hai thời gian có thể sai một thừa số 1,1/0,9 = 1,22. Sai số của $p$ là $\ln 1{,}22/\ln(K_2/K_1)$. Với (b) thì đó là $0{,}201/0{,}645 = 0{,}31$. Vậy $p$ nằm giữa khoảng 1,3 và 2,0, vẫn cách xa 4.
:::

::: solution exr:lev-guess-the-error
*(a)* Mọi con số bạn đoán đều được tính, miễn là bạn viết ra trước khi đọc tiếp. Hãy so với (b).

*(b)* 98 phần trăm, 12 phần trăm và 9,4 phần trăm. HF/STO-3G gần như không tìm ra chút năng lượng nào.

*(c)* Không phương pháp nào. Một phần trăm là 8 kJ/mol. Ngay cả phương pháp tốt nhất trong chín phương pháp của chúng ta với phản ứng này, MP2/cc-pVTZ, cũng sai 12 kJ/mol.

*(d)* Sai số của một hiệu số không phải là một số phần trăm cố định của hiệu số ấy. Nó phụ thuộc vào những gì thay đổi. Trong phản ứng cháy, mọi liên kết đều thay đổi. Giữa hai hình dạng thì không liên kết nào thay đổi, nhưng lực hút tầm xa thì có. Với khoảng chênh của butane, B3LYP/cc-pVTZ sai 1,2 kJ/mol (@fig:lev-other), gần bằng nửa khoảng chênh.
:::

::: solution exr:lev-mean-and-worst
*(a)* P: trung bình là 27/6 = +4,5, độ lớn trung bình là 4,5, trường hợp tệ nhất là +6. Q: trung bình là −18/6 = −3,0, độ lớn trung bình là 24/6 = 4,0, trường hợp tệ nhất là −18.

*(b)* P là một nhóm hẹp ở bên phải số không. Q là một nhóm hẹp quanh số không và một điểm rất xa về bên trái.

*(c)* P lúc nào cũng cao quá một lượng gần như nhau. Q tốt với phần lớn và sai nặng ở một phản ứng.

*(d)* P an toàn hơn, dù độ lớn trung bình của nó lớn hơn. Bạn có thể trừ 4,5 khỏi mọi kết quả, và khi ấy sai số lớn nhất là 1,5 kJ/mol. Với Q thì không phép trừ nào giúp được. Trước hết hãy tìm xem phản ứng thứ sáu có gì đặc biệt.
:::

::: solution exr:lev-two-paragraphs
*(a)* B3LYP-D4/def2-TZVP//B3LYP-D4/def2-SVP.

*(b)* "Với sản phẩm, vốn có nhiều nguyên tử hơn, bộ hàm nhỏ hơn được dùng." Khi ấy hai vế của phản ứng có hai bộ hàm khác nhau.

*(c)* Bạn cần chỗ của các nguyên tử, điện tích và số electron độc thân, chương trình cùng phiên bản của nó, và lưới điểm. Ở đây thiếu chỗ của các nguyên tử và lưới điểm.
:::

::: solution exr:lev-pairs-of-butane
*(a)* $4 \times 6 + 10 = 34$ electron, 17 cặp.

*(b)* 17 đến 34 eV, tức là khoảng 1600 đến 3300 kJ/mol.

*(c)* Khoảng một phần nghìn.

*(d)* Cả hai hình dạng đều có 17 cặp như nhau trong những liên kết gần như nhau, nên phần năng lượng bỏ sót gần như bằng nhau và triệt tiêu. Phần không triệt tiêu đến từ vài cặp lại gần nhau hơn ở dạng gập.
:::

::: solution exr:lev-exists-but-unknown
*(a)* Trong một thị trấn có 400 người, ít nhất hai người có cùng ngày sinh nhật, vì một năm nhiều nhất chỉ có 366 ngày. Không ai cần biết họ là ai.

*(b)* Nó nói rằng cuộc tìm kiếm có đích: với mỗi chỗ, ba con số là đủ, và không có gì trong tự nhiên cấm một quy tắc chính xác. Nó cũng cho những điều kiện mà mọi phỏng đoán tốt nên tuân theo.

*(c)* Bằng cách thử với những năng lượng đã biết từ thí nghiệm hoặc từ những phương pháp tốt hơn nhiều, trên những phân tử không được dùng để khớp các hằng số của nó.
:::

## Cho một buổi tối dài

::: hint exr:lev-three-gates
Trước hết đếm số lần chạy của mỗi cổng, rồi nhân. Ở (c), mỗi cổng có thừa số riêng.
:::

::: solution exr:lev-three-gates
*(a)* Cổng 1: $200 \times 50 \times 2\ \text{s} = 20\,000$ s, 5,6 giờ. Cổng 2: $600 \times 20\ \text{min} = 200$ giờ. Cổng 3: $20 \times 5\ \text{h} = 100$ giờ. Tất cả khoảng 306 giờ.

*(b)* Một phần tư số ấy, 76 giờ, hơn ba ngày một chút.

*(c)* Các thừa số là $1{,}5^3 = 3{,}4$, $1{,}5^4 = 5{,}1$ và $1{,}5^7 = 17{,}1$. Các cổng mất 19, 1013 và 1709 giờ. Bây giờ cổng 3 đắt nhất.

*(d)* Phải bỏ bớt khoảng 1370 giờ. Chẳng hạn, cho 4 phân tử chứ không phải 10 đi qua cổng 3 thì bớt được 1025 giờ, và cho 2 hình dạng chứ không phải 3 đi qua cổng 2 thì bớt được 338 giờ. Tổng là 1363 giờ, đủ gần rồi. Cái liều: hình dạng đúng có thể là hình dạng thứ ba, và cổng 2 không còn thấy nó.
:::

::: hint exr:lev-rounds-that-swing
Phần dư mới là $(1 - m)$ lần phần dư cũ cộng với $m$ lần thứ mà một vòng trọn vẹn sẽ cho. Ở (d), hãy vẽ độ lớn của cả hai thừa số theo $m$ rồi xem hai đường cắt nhau ở đâu.
:::

::: solution exr:lev-rounds-that-swing
*(a)* Với 0,5, phần dư đổi dấu và giảm một nửa sau mỗi vòng. Với 1, nó đung đưa qua lại mãi mãi. Với 1,2, nó lớn lên, và các vòng chạy ra xa.

*(b)* Hỗn hợp có phần dư $(1 - m)\,r + m\,(-q\,r) = \bigl(1 - m(1 + q)\bigr)\,r$.

*(c)* Độ lớn của $1 - 2{,}2\,m$ phải nhỏ hơn 1, vậy $m$ nằm giữa 0 và $2/2{,}2 = 0{,}91$. Tốt nhất là $m = 1/2{,}2 = 0{,}45$: phần dư hết sau một vòng.

*(d)* Các thừa số là $1 - 1{,}2\,m$ và $1 - 2{,}2\,m$. Khi $m$ nhỏ thì thừa số thứ nhất lớn hơn, khi $m$ lớn thì thừa số thứ hai có độ lớn lớn hơn, với dấu trừ. Chúng có cùng độ lớn khi $1 - 1{,}2\,m = 2{,}2\,m - 1$, vậy $m = 2/3{,}4 = 0{,}59$. Khi ấy mỗi vòng nhân độ lớn của cả hai phần dư với 0,29.
:::

::: hint exr:lev-error-that-grows
Ở (c) và (d), cộng các sai số của vế phải rồi trừ các sai số của vế trái. Chú ý đến dấu: một phân tử có các liên kết ra quá yếu thì nằm quá cao về năng lượng.
:::

::: solution exr:lev-error-that-grows
*(a)* Sai số là $1 + 5n$ kJ/mol, về phía quá yếu.

*(b)* 101 kJ/mol. Với $n$ = 20, năng lượng khoảng $1759 + 19 \times 1220 = 24\,939$ kJ/mol, và 101 là 0,40 phần trăm của nó. Với methane, đó là 6 trên 1759, tức 0,34 phần trăm. Tính ra phần trăm thì phân tử lớn chỉ tệ hơn một chút, còn tính ra kJ/mol thì nó tệ hơn 17 lần.

*(c)* Mỗi phân tử nằm cao quá $1 + 5n$. Vế phải: $2 \times 11 = 22$. Vế trái: $16 + 6 = 22$. Sai số bằng không.

*(d)* Vế phải: $4 \times 6 = 24$. Vế trái: 21. Sai số là +3 kJ/mol.

*(e)* Hai vế càng giống nhau thì các sai số càng triệt tiêu tốt. Ở (c), hai vế có cùng các loại liên kết, cùng số liên kết mỗi loại, và cùng số phân tử có carbon. Ở (d), số phân tử ấy thay đổi.
:::

::: hint exr:lev-stretched-bond
Hãy nghĩ đến $\ce{H2}$ trước. Một cặp, hai chỗ để ở, và cuối cùng mỗi hạt nhân có một electron.
:::

::: solution exr:lev-stretched-bond
*(a)* Gần đáy, hai đường đi sát nhau. Từ khoảng một lần rưỡi độ dài liên kết trở đi, đường cong của HF leo lên trên đường thật, và cứ leo tiếp khi đường thật đã nằm ngang.

*(b)* Một định thức đặt cả hai electron của liên kết vào một đám mây phủ lên cả hai nửa. Vậy một nửa thời gian, nó để cả hai electron ở cùng một nửa phân tử, dù hai nửa cách xa nhau đến đâu. Trên thực tế, mỗi nửa giữ một electron.

*(c)* Điểm cuối cùng của HF nằm ở khoảng +885 kJ/mol, còn đường cong thật của bộ hàm này ở số không. Vậy HF cao quá 885 kJ/mol. Số này lớn hơn cả độ sâu của thung lũng, 536 kJ/mol trong bộ hàm này.

*(d)* Không. Nó tốt hơn HF nhiều ở gần đáy, và nó có thể sai nặng ở chỗ rất xa, vì khởi đầu đã sai. Hãy nói với người ấy rằng cần một khởi đầu có hai định thức trở lên, chủ đề của Tập Q3. Hoặc nói rằng năng lượng của hai nửa tách rời thì dễ tính, nếu chỉ cần độ sâu của thung lũng.
:::

::: hint exr:lev-six-constants
Hãy nghĩ đến một học sinh đã xem đề trước giờ kiểm tra.
:::

::: solution exr:lev-six-constants
*(a)* Con số thứ hai, cho các năng lượng cùng loại, và bên cạnh nó là con số thứ ba để cảnh báo. Con số thứ nhất nhỏ là do chính việc khớp làm cho nó nhỏ.

*(b)* Giữa 5 và 6: các hằng số không chỉ học thuộc lòng 100 con số. Còn 22: phương pháp không có gì dành cho những phân tử chạm vào nhau, và việc khớp không thể thấy điều đó.

*(c)* Sai số của nó với những năng lượng không có trong việc khớp là bao nhiêu? Với 60 hằng số cho 100 con số, một sai số nhỏ khi khớp nói lên rất ít.

*(d)* Các năng lượng chỉ cố định được một tổ hợp của hai hằng số ấy. Phương pháp có ít hơn sáu hằng số thực sự có ý nghĩa, và không nên giải thích giá trị riêng của từng hằng số trong hai hằng số này.
:::
