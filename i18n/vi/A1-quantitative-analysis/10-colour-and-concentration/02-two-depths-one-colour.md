---
title: Hai độ sâu, một màu
source: content/A1-quantitative-analysis/10-colour-and-concentration/02-two-depths-one-colour.md
source_hash: 40a89f12
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn không có đèn, không có đầu dò và không có bảng hệ số nào. Bạn có đôi mắt. Con mắt là một dụng cụ tồi cho câu hỏi "bao nhiêu". Nó là một dụng cụ tốt cho câu hỏi "có khác nhau không?". Bạn có thể đo bằng một dụng cụ chỉ biết nói *bằng nhau* không?

## Bằng nhau là bằng nhau {#sec:bee-equal}

Hãy quay lại hai cái cốc. Từ trên xuống, bạn nhìn qua toàn bộ chiều cao của trà, đến tận tờ giấy trắng. Trà đậm có $c_1$ và độ sâu $l_1$, còn trà loãng có $c_2$ và $l_2$. Chúng trông giống nhau khi chúng cho cùng một ánh sáng đi qua, tức là khi độ hấp thụ của chúng bằng nhau. Đó là cùng một loại phân tử, nên $\varepsilon$ cũng như nhau, và nó rơi ra khỏi phép tính:

$$ \varepsilon c_1 l_1 = \varepsilon c_2 l_2 \qquad \Longrightarrow \qquad \frac{c_2}{c_1} = \frac{l_1}{l_2} . $$ {#eq:bee-two-depths}

::: example ex:bee-depths (Đọc cốc trà)
Trà đậm đứng cao 30 mm và trà loãng 48 mm, và chúng trông giống nhau. Tỉ phần của trà loãng là bao nhiêu?

$c_2/c_1 = 30/48 = 0{,}625$. Nếu bạn đã pha trà loãng từ 100 g trà đậm thì bây giờ trong bình có 160 g: 60 g nước đã được thêm vào. Hãy kiểm tra chiều: cùng một màu mà sâu hơn thì có ít trà hơn. Đúng vậy.
:::

@fig:bee-same-molecules nói vì sao. Một chùm ánh sáng hẹp đi xuống qua mỗi cốc. Trên quãng đường ngắn, các phân tử đứng sát nhau, trên quãng đường dài thì xa nhau. Chùm sáng gặp cùng một số phân tử.

::: figure fig:bee-same-molecules {fig=a1-10-same-molecules-in-the-way width=1}
Một chùm sáng đi qua một cốc thấp và qua một cốc cao. Mỗi chùm gặp 24 phân tử, và một photon không thể biết chúng đứng cách nhau bao xa.
:::

Có hai điều ở @eq:bee-two-depths tốt hơn vẻ ngoài của chúng. Thứ nhất, bạn không cần biết *một con số nào* về trà. Bạn thậm chí không biết những phân tử nào làm nó có màu nâu, và có nhiều loại như thế. Chừng nào bạn chỉ thêm nước, tất cả chúng đều loãng đi theo cùng một thừa số.

Thứ hai, định luật nói về ánh sáng một màu, còn ánh sáng từ cửa sổ thì có mọi màu. Vì sao nó vẫn dùng được? Vì bạn không tính từ một ánh sáng. Bạn so sánh. Nếu $c \cdot l$ như nhau trong cả hai cốc thì $\varepsilon c l$ như nhau cho ánh sáng đỏ, cho ánh sáng xanh lục, và cho ánh sáng xanh lam. Mỗi màu đi qua hai cốc nhiều như nhau, dù $\varepsilon$ của nó là bao nhiêu. Vậy hỗn hợp các màu là như nhau, và không con mắt nào, không máy ảnh nào tìm ra được một khác biệt. Một cái máy biến ánh sáng thành một con số thì phải dùng một màu (@sec:bee-slit). Một con mắt nói "bằng nhau" thì không phải làm thế.

Mặt kia của đồng xu này là một lời cảnh báo: nếu hai cốc khớp nhau về độ sẫm nhưng một cốc đỏ hơn, thì trong chúng *không* có cùng một thứ. Phương pháp này có sẵn một lời cảnh báo ở bên trong.

## Cái máy có hai ống {#sec:bee-comparator}

Vào thế kỉ mười chín người ta đã đưa ý này vào một dụng cụ bằng đồng thau và thuỷ tinh. Jules Duboscq, một người làm dụng cụ quang học ở Paris, đã để lại tên mình cho nó. Hai cái chén đựng hai chất lỏng. Một thanh thuỷ tinh trong có đầu phẳng nhúng vào mỗi chén, và ánh sáng đi từ một tấm gương qua chất lỏng rồi lên theo thanh. Khi bạn vặn một cái núm, chén đi lên hoặc đi xuống, và lớp chất lỏng dưới thanh mỏng đi hoặc dày lên (@fig:bee-comparator). Các lăng kính ở trên cùng đưa hai ánh sáng vào một con mắt, thành hai nửa của một hình tròn. Bạn vặn cho đến khi đường ranh ở giữa biến mất.

::: figure fig:bee-comparator {fig=a1-10-comparator width=1}
Một máy so màu theo kiểu Duboscq, vẽ dưới dạng mặt cắt. Bạn vặn núm cho đến khi hai nửa hình tròn bằng nhau. Hai thang đo cho các độ sâu, và @eq:bee-two-depths làm nốt phần còn lại.
:::

Một bảo tàng ở Đại học Queensland có một cái máy ra đời muộn hơn, làm ở Hoa Kỳ, với một ngọn đèn dưới các ống. Lớp chất lỏng trong đó có thể dày đến 50 mm, và thang đo đọc được đến 0,1 mm [@uqduboscq]. Vậy cây thước tốt đến 0,2 phần trăm. Con mắt thì không. Đây là một kiểu mà bạn đã biết từ Chương 1: số chỉ có nhiều chữ số hơn phép đo.

Trong @fig:bee-match, bạn là bàn tay trên cái núm.

::: figure fig:bee-match {fig=a1-10-match-the-depth interactive=match-the-depth width=1}
Ống bên trái đựng một dung dịch đã biết, dày 20 mm. Ống bên phải đựng dung dịch chưa biết. Hãy dịch nó cho đến khi hai nửa hình tròn giống nhau. Trong bản in bạn thấy ba vị trí: quá mỏng, bằng nhau, quá dày. Trong bản web bạn chọn một trong sáu dung dịch chưa biết và thay đổi độ sâu. Các màu được tính cho phẩm màu xanh lam.
:::

## Con mắt thấy được đến đâu {#sec:bee-eye}

"Bằng nhau" thì tốt đến mức nào? Giả sử mắt bạn nhận ra khi một nửa hình tròn có ít ánh sáng hơn nửa kia 5 phần trăm. (Con số 5 phần trăm này do chúng tôi đặt ra. Con số của riêng bạn đến từ bài thực hành ở @sec:bee-lab-question.) Điều này có nghĩa gì cho nồng độ?

Điều đó tuỳ thuộc hai cốc sẫm đến đâu, và lí do là cây thước ở @fig:bee-ruler. Ánh sáng ít hơn 5 phần trăm nghĩa là độ hấp thụ nhiều hơn $-\log_{10} 0{,}95 = 0{,}022$, ở mọi chỗ trên thước. Nếu cốc có $A = 1$ thì 0,022 là 2 phần trăm của nó. Nếu cốc có $A = 0{,}1$ thì là 22 phần trăm. Cả hai lần con mắt đều làm tốt như nhau. Nhưng một màu nhạt có ít độ hấp thụ, nên trên đó một bước bằng như thế là một phần lớn của toàn bộ (@fig:bee-eye).

::: figure fig:bee-eye {fig=a1-10-eye-says-equal width=1}
Phía dưới: độ sâu có thể lệch bao xa trước khi một con mắt thấy được, nếu mắt nhận ra 5 phần trăm ánh sáng ít hơn. Đường cong được tính ra. Phía trên: ba cặp có độ sâu khác nhau 10 phần trăm. Ở cặp nhạt không ai tìm ra đường ranh.
:::

Vậy hãy so những màu sẫm chứ đừng so những màu nhạt, bức hình nói thế. Nhưng cũng đừng so những màu đen: con mắt cần một ít ánh sáng, và đường cong không biết điều đó. Quy tắc của các phòng thí nghiệm ngày xưa cũng sẽ là quy tắc của bạn: chọn độ dày sao cho màu dễ thấy, và làm lần so ấy nhiều lần, đi từ trên xuống và đi từ dưới lên.

Người ta đã làm việc như thế trong một thời gian dài. Lịch sử có một câu đố nhỏ ở trong. Bảo tàng ở Queensland nói rằng dụng cụ được phát minh năm 1870. Khi tìm, chúng tôi cũng gặp những năm sớm hơn, và chúng tôi không mở được bài báo nào của Duboscq. Vì vậy @fig:bee-in-time để ngỏ năm ấy. Từ những năm 1930 và 1940 trở đi, một tế bào quang điện có dòng điện chạy qua đã thay chỗ con mắt [@harveyac21spec]. Con mắt có một đức tính lớn mà các máy mới đã đánh mất. Nó không thể nói "0,4137". Nó chỉ có thể nói "bằng nhau", và chưa từng có ai tin nó đến bốn chữ số.

::: figure fig:bee-in-time {fig=a1-10-colorimeters-in-time width=1}
Năm cách đọc một màu, theo thứ tự chúng ra đời. Các năm của định luật và của những máy điện đầu tiên lấy từ [@harveyac21spec]. Năm của máy so màu được để ngỏ, như trong bài đã nói.
:::

::: check chk:bee-which-tea
@fig:bee-check-tea cho thấy bốn cặp cốc trà, nhìn từ bên hông. Con số trong mỗi cốc là tỉ phần trà đậm của nó.

1. Những cặp nào trông giống nhau khi nhìn từ trên xuống?
2. Trong cặp không khớp, nhìn từ trên xuống thì cốc nào sẫm hơn, và bạn sẽ làm gì để chúng bằng nhau?
3. Có người rót 50 mL nước vào một cái cốc có 100 mL trà. Cốc có thành thẳng đứng. Nhìn từ trên xuống thì màu của nó thay đổi thế nào?
:::

::: figure fig:bee-check-tea {fig=a1-10-check-which-tea width=1}
Dùng cho phần kiểm tra. Các cốc bằng nhau và có thành thẳng đứng.
:::
