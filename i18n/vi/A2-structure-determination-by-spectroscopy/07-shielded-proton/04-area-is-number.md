---
title: Diện tích là số lượng
source: content/A2-structure-determination-by-spectroscopy/07-shielded-proton/04-area-is-number.md
source_hash: 7aa9a054
translator: agent:vi-2026-12
reviewed_by: ""
---

## Vì sao không ai đọc chiều cao {#sec:shi-area}

Chỗ của một tín hiệu kể về các láng giềng. Còn có bao nhiêu proton đã tạo ra nó? Tín hiệu cao nhất không nhất thiết là tín hiệu có nhiều proton nhất. Một tín hiệu có thể là một cây kim nhọn duy nhất, hoặc là một cái lược rộng, và cùng một số proton có thể trông như thế này hay thế kia.

Hãy nghĩ đến cát. Đổ một cốc cát qua cái phễu hẹp, ta có một đống cao và mảnh. Đổ cũng cốc cát ấy từ một bàn tay đang di chuyển, ta có một dải dài và thấp. Chiều cao khác nhau, còn lượng cát thì như nhau. Trong một phổ, "lượng cát" là *diện tích* giữa tín hiệu và đường nền.

::: figure fig:shi-area-by-squares {fig=a2-07-area-by-squares width=1}
Ba tín hiệu trên giấy kẻ ô. Trông chúng khác nhau, vậy mà mỗi tín hiệu phủ 24 ô. Mỗi tín hiệu do ba proton tạo ra. Số tự đặt cho trang này.
:::

Lí do là một phép cộng đơn giản. Mỗi proton trong ống là một nam châm nhỏ, và tất cả mạnh như nhau. Trong cuộn dây, mỗi proton tạo ra cùng một điện áp nhỏ, và các điện áp cộng lại. Số proton gấp đôi thì điện áp gấp đôi. Láng giềng quyết định diện tích nằm *ở đâu* và trải ra *thế nào*. Chúng không quyết định diện tích ấy lớn bao nhiêu.

## Những bậc thang trên phổ {#sec:shi-steps}

Không chương trình nào vẽ ô vuông cho bạn. Nó cộng dồn diện tích từ trái sang phải và vẽ tổng thành một đường cong thứ hai. Trên đoạn trống, đường này nằm ngang. Đến một tín hiệu, nó leo lên. Chiều cao của bậc thang là diện tích.

::: figure fig:shi-integral-steps {fig=a2-07-integral-steps width=1}
Ethyl heptanoate với các bậc thang diện tích. Bậc của tín hiệu cuối cùng được đặt bằng 3. Số đo: bản ghi 550 của BMRB, do Francisca Jofre, Mark Anderson và John Markley làm, 400 MHz, trong $\ce{CDCl3}$ [@bmrb2026]; chúng tôi lấy trung bình trên từng 0,002 ppm và tự cộng các diện tích.
:::

Máy tính không biết có bao nhiêu proton. Nó chỉ biết các tỉ số. Vì vậy bạn chọn một tín hiệu, cho nó một con số, và mọi tín hiệu khác đi theo. Ở đây, tín hiệu ở 0,88 ppm đứng ở chỗ của một $\ce{CH3}$ cuối mạch, nên chúng tôi cho nó số 3. Các tín hiệu kia ra 1,9; 2,1; 2,2 và 9,2. Số hydrogen là số nguyên. Vậy bạn làm tròn: 2, 2, 2, 9 và 3, cộng lại là 18. Công thức $\ce{C9H18O2}$ có 18 hydrogen. Hợp.

Hãy nhìn các số trước khi làm tròn. Chúng sai đến 12 phần trăm. Không phải vì ai cẩu thả. Một phổ thông thường tốt là như vậy. Bạn được làm tròn 1,9 thành 2. Bạn *không* được làm tròn 2,5 thành 2 hay thành 3. Khi ấy có gì đó không ổn: ở đường nền, ở cách chọn con số đầu tiên, ở độ tinh khiết, hoặc ở điều mà @sec:shi-rest sẽ kể.

::: check chk:shi-areas
Một chất có công thức $\ce{C10H14O}$. @fig:shi-check-areas có năm tín hiệu của nó, với diện tích tính theo đơn vị của máy tính.

1. Mỗi tín hiệu có bao nhiêu hydrogen?
2. Một người bạn đặt diện tích nhỏ nhất bằng 1 và thấy vậy là ổn. Vì sao ở đây làm thế là đúng, và khi nào thì sai?
3. Một trong năm tín hiệu biến mất khi người ta cho một giọt nước nặng vào ống. Đó có thể là tín hiệu nào?
:::

::: figure fig:shi-check-areas {fig=a2-07-check-areas width=1}
Năm tín hiệu và năm diện tích. Các diện tích do máy tính cho ra và không có đơn vị. Số tự đặt cho trang này.
:::

## Cho chúng thời gian nghỉ {#sec:shi-rest}

Đây là một phổ thật không chịu ngoan ngoãn. 1,4-Dimethylbenzene có 4 hydrogen trên vòng và 6 trong hai nhóm $\ce{CH3}$. Hai tín hiệu của nó đáng lẽ có diện tích 4 và 6. Chúng tôi cộng diện tích trong bản ghi 834 và tìm được 4 trên 7,6. Những người làm bản ghi viết 4 trên 7, với độ không chắc 0,5 [@bmrb2026].

Mẫu bị bẩn chăng? Hãy nhìn xem phép đo diễn ra thế nào. Máy cho các proton một cú đẩy rồi lắng nghe. Sau đó nó làm lại đúng như vậy, và cộng dồn những gì nghe được. Sau một cú đẩy, các proton mất hàng lối, và chúng cần thời gian để trở lại hàng. Người ta gọi đó là sự hồi phục. Với nhiều proton, thời gian này khoảng một giây [@wikipedianmr2026]. Nếu cú đẩy kế tiếp đến quá sớm thì một phần đám đông còn đang trên đường về và không tham gia. Tín hiệu nhỏ đi.

Nếu mọi proton chậm như nhau thì các tỉ số vẫn đúng. Nhưng không phải thế. Trong một nhóm $\ce{CH3}$, ba hydrogen ngồi sát nhau, và mỗi hydrogen là một nam châm nhỏ quấy rầy hai hydrogen kia. Nhờ vậy chúng về hàng nhanh hơn. Các hydrogen trên vòng của phân tử này có ít láng giềng như thế hơn. Chúng cần lâu hơn, nên mất nhiều hơn.

::: figure fig:shi-not-rested {fig=a2-07-not-rested width=1}
Cùng một phân tử với khoảng nghỉ dài và khoảng nghỉ ngắn. Với 20 s giữa các cú đẩy, cả hai tín hiệu có đủ diện tích. Với 3,5 s, một phần các proton chậm còn trên đường về, và 4 trên 6 thành 2,8 trên 5,4. Tính với thời gian 1,5 s cho các proton nhanh và 3 s cho các proton chậm; hai thời gian này là tự đặt.
:::

Chúng tôi không biết với bản ghi 834 có đúng là chuyện này đã xảy ra không. Hồ sơ ghi rằng máy chờ 2 giây và nghe 1,5 giây rồi mới đẩy tiếp. Vậy đây là một lí do có khả năng đúng, và có thể kiểm tra nó: đo lại với khoảng nghỉ dài hơn. Các tác giả chỉ cần chỗ của các tín hiệu, và các chỗ ấy thì đúng.

::: law law:shi-area-counts (Diện tích đếm proton) {lean="none: một phát biểu về phép đo"}
Diện tích của một tín hiệu tỉ lệ với số proton của nó, nếu proton nào cũng có đủ thời gian nghỉ trước cú đẩy kế tiếp. Theo kinh nghiệm, khoảng nghỉ phải dài gấp năm lần thời gian mà các proton chậm nhất cần.
:::

::: example ex:shi-xylene (Một công thức từ những diện tích không hoàn hảo)
Một hydrocarbon có khối lượng 106,078 u, và $\ce{C8H10}$ là công thức duy nhất trong danh sách. Hai tín hiệu đứng ở 7,07 và 2,31 ppm, và các diện tích là 4 trên 7. Những số hydrogen nào thì hợp?

Hai số $a$ và $b$ phải cộng lại thành 10. Bản ghi cho $a/(a+b) = 4/11 = 0{,}36$. Hãy đi qua từng cặp. Với 3 và 7, tỉ lệ là 0,30, với 4 và 6 là 0,40, với 5 và 5 là 0,50. Tỉ lệ đo được nằm giữa hai cặp đầu, và nó không chọn bên nào.

Bây giờ hỏi câu thứ hai: phân tử có làm được không? Theo chỗ 2,31, tín hiệu thứ hai là $\ce{CH3}$ hoặc $\ce{CH2}$ bên cạnh một vòng. Nếu nó chỉ gồm các nhóm $\ce{CH3}$ thì số của nó là 3, 6 hoặc 9. Vậy 4 và 6 hợp, với hai nhóm $\ce{CH3}$ như nhau. Với 3 và 7, không cách sắp xếp nào trên vòng benzene chỉ cho hai tín hiệu. Sai số của diện tích thì lớn, và cặp 4 và 6 là cặp duy nhất còn lại trong danh sách.
:::

Bạn có để ý chuyện vừa xảy ra không? Diện tích không quyết định. Công thức, chỗ và diện tích *cùng nhau* quyết định.

## Hai chất trong một ống {#sec:shi-mixture}

Trong một hỗn hợp, mỗi phân tử giữ các tín hiệu của mình. Vì vậy diện tích cân được hỗn hợp. Cái bẫy duy nhất là số proton. Một chất có chín proton như nhau nói to gấp ba một chất có ba proton.

::: example ex:shi-mixture (Ba mươi so với bốn mươi lăm)
Một ống chứa hai chất. Chất thứ nhất có một nhóm $\ce{CH3}$ với diện tích 30. Chất thứ hai có ba nhóm $\ce{CH3}$ như nhau với diện tích 45. Chất nào có nhiều hơn, và theo tỉ số nào?

Diện tích lớn hơn là của chất thứ hai. Đừng dừng ở đó. Hãy chia mỗi diện tích cho số proton đã tạo ra nó.

Chất thứ nhất: $30/3 = 10$ cho mỗi proton. Chất thứ hai: $45/9 = 5$ cho mỗi proton.

Vậy cứ một phân tử của chất thứ hai thì có hai phân tử của chất thứ nhất. Hai trong ba phân tử, tức 67 phần trăm, là chất thứ nhất. Thử lại: 20 phân tử của chất thứ nhất và 10 phân tử của chất thứ hai có $20 \times 3 = 60$ và $10 \times 9 = 90$ proton, và $60:90 = 30:45$.
:::

::: figure fig:shi-mixture {fig=a2-07-mixture width=1 interactive=mix-two-substances}
Hỗn hợp hai chất của ví dụ. Phía trên: phổ với hai diện tích. Phía dưới: diện tích chia cho số proton, và đó là tỉ lệ. Trên màn hình, bạn thay đổi hỗn hợp. Số tự đặt cho trang này.
:::

Đây là một cái cân cho phân tử, và nó không cần mẫu tinh khiết nào để so. Nó đếm *phân tử*. Nếu muốn tỉ lệ theo khối lượng, hãy nhân mỗi tỉ lệ với khối lượng mol. Dùng nó thì sai số nhỏ được đến đâu, và muốn vậy phải làm gì, Tập A3 và Tập A11 sẽ kể.
