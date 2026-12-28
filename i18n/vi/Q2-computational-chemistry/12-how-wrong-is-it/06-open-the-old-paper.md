---
title: Hãy mở bài báo cũ
source: content/Q2-computational-chemistry/12-how-wrong-is-it/06-open-the-old-paper.md
source_hash: "41b21533"
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ trọng tài vẫn đúng, nếu không kể thanh sai số của nó. Trong mục này nó sai bốn lần. Bạn thấy từng lỗi đã được tìm ra thế nào, và bạn học một quy tắc giữ cho mình trung thực khi nghi ngờ một phép đo.

## Một dòng của một bảng {#sec:err-one-line}

Bạn còn nhớ phần mở đầu của chương này không? Dòng có tên viết tắt HFP đã được đọc thành một phân tử, trong khi nó thuộc về một phân tử khác. Đây là điều mà việc sửa đã làm.

::: example ex:err-one-line (Bước nhảy lớn bao nhiêu?)
*Mục cũ là −3,76 kcal/mol. Phiên bản 0.52 của tệp ghi giá trị đo được là 2,93 ± 0,60 kcal/mol. Thay đổi này làm gì với lời phán xét về một chương trình?*

*Bước nhảy:* $2{,}93 - (-3{,}76) = 6{,}69$ kcal/mol, nhân với 4,184 thành 28,0 kJ/mol.

*Lời phán xét.* Chương trình của tệp cho 2,31 kcal/mol. Trước khi sửa, sai số của nó là $2{,}31 + 3{,}76 = 6{,}07$ kcal/mol, tức là 25,4 kJ/mol. Sau khi sửa, sai số là $2{,}31 - 2{,}93 = -0{,}62$ kcal/mol, tức là −2,6 kJ/mol. Suốt thời gian đó chương trình vẫn đúng.

*So sánh.* Một dòng như thế chỉ làm sai số tuyệt đối trung bình của 643 phân tử dời đi $(25{,}4 - 2{,}6)/643 = 0{,}04$ kJ/mol. Không ai thấy điều đó trong trung bình. Trong trường hợp tệ nhất thì ai cũng thấy.
:::

::: figure fig:err-old-new {fig=q2-12-old-paper-new-paper width=1}
Con đường của một con số từ một bài báo cũ vào các bảng. Ở một chỗ, một tên viết tắt đã bị đọc sai. Ở một chỗ khác, đến hôm nay hai nguồn vẫn chưa khớp nhau.
:::

Câu chuyện còn một đầu dây chưa buộc, và chúng tôi không giấu nó. Bài báo kể về việc sửa nói rằng mục ấy đã được đổi "từ −3,76 kcal/mol thành 2,31 kcal/mol" [@mobley2014]. Nhưng trong tệp, 2,31 là giá trị *tính được*, còn giá trị đo được là 2,93 [@freesolvfile2017]. Có phải trong câu ấy hai cột đã đổi chỗ cho nhau? Hay giá trị đã được đổi hai lần? Câu trả lời nằm trong bài tổng quan cũ mà tệp nêu tên. Nhà xuất bản của nó không cho công cụ của chúng tôi vào, nên chúng tôi chưa đọc. Câu hỏi còn bỏ ngỏ, và bạn có thể là người khép nó lại.

Ở đây học được ba điều. Lỗi được tìm ra vì *có người mở bài báo cũ*. Nó sống sót được vì bảng này chép lại của bảng trước. Và dòng ấy là một điểm nằm xa các điểm khác, nên đã có thể tìm ra nó bằng cách nhìn vào trường hợp tệ nhất.

## Một cái tên sai, và một phân tử hai lần {#sec:err-wrong-name}

Bài báo ấy còn kể những chuyện khác như vậy [@mobley2014]. Một mục mang tên pentan-2-one, còn phân tử lại là pentan-3-one. Nhóm $\ce{C=O}$ đã dời đi một nguyên tử carbon. Hai năng lượng đo được chỉ khác nhau 0,4 kJ/mol, nên không đồ thị nào cho thấy điều đó. Các tên trong nguồn thì có.

Khi người ta gộp vài danh sách cũ lại, có những phân tử vào hai lần, dưới những cái tên hơi khác nhau. Trong một cặp như vậy, hai mục thậm chí có hai giá trị khác nhau. Một chương trình xếp theo tên thì thấy hai phân tử. Một chương trình xếp theo *cấu trúc* thì thấy một.

::: figure fig:err-twice {fig=q2-12-twice-in-one-list width=1}
Một phân tử dưới hai cái tên trong một danh sách. Hình dùng propan-2-ol, còn gọi là isopropanol, và những con số do chúng tôi nghĩ ra. Nếu cấu trúc đứng cạnh tên thì tìm ra ngay dòng bị trùng.
:::

Vậy một bảng cần nhiều hơn một cái tên và một con số. Nó cần một cấu trúc, một nguồn và một lời chú cho mỗi thay đổi. Tệp mà chúng ta dùng có đủ cả ba, và chính vì thế chúng tôi mới kể được những chuyện này.

## Phép tính đúng trước {#sec:err-hydrogen}

Câu chuyện hay nhất thuộc loại này nói về phân tử nhỏ nhất. Kéo $\ce{H2}$ rời ra thì tốn bao nhiêu năng lượng?

Năm 1960, lí thuyết và phép đo khớp nhau, và mọi người vui vẻ. Giá trị đo được là 36 113 cm⁻¹. Rồi Kołos và Wolniewicz làm cho phép tính của mình tốt hơn. Họ thêm vào những hiệu ứng nhỏ đã bị bỏ qua, và sự khớp nhau biến mất. Giá trị của họ là 36 117,4 cm⁻¹ [@doran2026].

Khoảng chênh 4 cm⁻¹ chỉ là 0,05 kJ/mol. Nhưng độ không đảm bảo của phép đo nằm dưới 1 cm⁻¹. Và còn một điểm thứ hai, chính nó làm cho chuyện này nghiêm trọng. Phép tính dùng nguyên lí biến phân (@law:gue-variational). Năng lượng nó cho $\ce{H2}$ có thể cao quá nhưng không bao giờ thấp quá. Vậy năng lượng nó cho việc kéo hai nguyên tử rời ra là một chặn *dưới*: giá trị thật bằng nó hoặc lớn hơn [@mata2017; @pachucki2016]. Phép đo lại nằm dưới chặn ấy.

::: figure fig:err-moved {fig=q2-12-energy-that-moved width=1}
Năng lượng để tách $\ce{H2}$ ra, tính từ mức thấp nhất, viết dưới dạng số sóng. Các giá trị đo được và tính được từ năm 1960 đến nay. Mũi tên cho thấy sự thật phải nằm ở phía nào của giá trị tính được năm 1968.
:::

Ai đã sai? Người ta làm một máy quang phổ lớn hơn và đo lại. Giá trị mới khớp với phép tính. Năm 2009, một cách đo khác cho 36 118,0696 cm⁻¹ [@liu2009]. Ngày nay con số là 36 118,0696646 cm⁻¹, với độ không đảm bảo nằm ở hai chữ số cuối [@doran2026]. Phép tính năm 1968 lệch 0,7 cm⁻¹, còn phép đo cũ lệch 5.

Cuối cùng có một chuyện hơi buồn cười. Khi viết mục này, chúng tôi muốn có giá trị đo cũ kèm độ không đảm bảo của nó. Một bài báo cho 36 113,6 ± 0,6 cm⁻¹ [@mata2017], bài kia cho 36 113,0 ± 0,3 cm⁻¹ [@doran2026]. Cả hai đều dẫn cùng một công trình của Herzberg và Monfils. Ngay trong câu chuyện về những trọng tài cẩn thận, con số cũng đã đổi khác trên đường đi.

## Cùng một phép thử cho những con số làm bạn vừa lòng {#sec:err-same-test}

Bây giờ bạn biết bốn trọng tài đã sai. Đó là một hiểu biết nguy hiểm. Lần tới, khi chương trình của bạn không khớp với một bảng, sẽ có một giọng nói cất lên: "Có lẽ cái bảng sai." Giọng nói ấy nghe dễ chịu. Làm sao giữ cho nó trung thực?

::: law law:err-same-test (Nghi ngờ cả hai phía) {lean="none: một quy tắc làm việc, không phải một mệnh đề toán học"}
Trước khi nhìn vào khoảng chênh, hãy viết ra điều gì sẽ khiến bạn mở bài báo cũ. Rồi dùng cùng một phép thử cho mọi dòng của bảng, kể cả những dòng đồng ý với bạn.
:::

Nếu bạn chỉ kiểm tra những dòng không khớp, bạn sẽ tìm ra những lỗi có thật và sửa chúng, và mỗi lần sửa sẽ làm phương pháp của bạn trông tốt hơn. Những lỗi tình cờ giúp bạn thì ở lại trong bảng. Sau vài vòng, cái bảng đã thành bạn của bạn. Bạn đã gặp cái bẫy này ở F3, khi có người vứt đi một số đọc vì nó không hợp (@pit:odd-silent-repair).

::: figure fig:err-both-sides {fig=q2-12-doubt-on-both-sides width=1}
Hai cách kiểm tra một bảng. Bên trái chỉ mở những điểm nằm xa đường thẳng, bên phải thì cứ mười dòng còn lại mở thêm một dòng.
:::

Đâu là những lí do tốt để nghi ngờ một phép đo?

- *Vài phương pháp khác nhau đồng ý với nhau* mà không đồng ý với cái bảng. Chúng phải khác nhau về loại. Ba chương trình có cùng một điểm yếu chỉ là một nhân chứng.
- *Các hàng xóm không hợp.* Một thành viên của dãy bước ra khỏi hàng, mà hoá học của nó không cho lí do nào.
- *Một định luật bị phá.* Giá trị của $\ce{H2}$ nằm dưới một chặn mà không phép tính nào thuộc loại ấy phá được.
- *Nguồn yếu.* Không có độ không đảm bảo, không có phương pháp, hoặc chỉ có bản chép của một bản chép.

Còn điều gì không phải là lí do tốt? Rằng con số không phải là số bạn đã mong.

## Thanh sai số của alanine {#sec:err-alanine-bar}

*Đây là phần ba của nghiên cứu chạy suốt tập sách này.*

Trong pha khí, alanine có vài hình dạng, và chúng ta muốn biết năng lượng của mỗi hình dạng so với hình dạng thấp nhất. Chúng ta có một phương pháp đủ rẻ để dùng cho tất cả. Chúng ta cũng có một phương pháp tốt hơn nhưng chậm, dùng cho vài hình dạng. Vậy phương pháp tốt hơn là trọng tài, và chúng ta làm như đã làm với 74 phân tử.

Công việc có bốn bước. Hãy tính khoảng chênh của vài hình dạng ấy bằng cả hai phương pháp, với cùng các cấu trúc (@law:err-same-thing). Trừ cho nhau, và bạn có một danh sách ngắn gồm sai số của các *khoảng chênh*, trong đó phần chung của mỗi sai số đã mất rồi. Lấy trung bình và độ phân tán của danh sách này. Sau đó @law:err-next cho khoảng của hình dạng tiếp theo, và với ít trường hợp như thế thì thừa số của Student làm nó rộng ra.

::: remark rem:err-to-come (Một con số còn chưa đến)
Các lần chạy của chúng tôi bằng phương pháp tốt hơn chưa kết thúc. Khi chúng xong, trang này sẽ có thanh sai số. Đến lúc ấy trang này chỉ có công thức làm mà chưa có con số, và không ai nên trích dẫn năng lượng các hình dạng của chúng tôi kèm một thanh sai số.
:::

Trang này sẽ ghi thêm một điều nữa. Thanh sai số ấy là khoảng cách đến một *phép tính* tốt hơn. Phép tính tốt hơn cũng có sai số, và các sóng cùng nhiệt độ lại đem đến sai số của chúng. Vậy thanh ấy chỉ chứa những gì chúng ta đã thử, và trang cuối của nghiên cứu phải nói những gì chúng ta chưa thử.

::: check chk:err-doubt
1. Trong @fig:err-whom-check có bốn khoảng chênh chờ một lời phán xét. Bạn nghi ngờ ai trước, và bạn làm gì tiếp theo?
2. Trong câu chuyện về $\ce{H2}$, vì sao không thể bào chữa cho phép tính bằng câu "nó chỉ là một phép gần đúng"?
3. Một đồng nghiệp nói: "Tôi đã tìm ra ba lỗi trong bảng, và bây giờ phương pháp của tôi là tốt nhất." Bạn hỏi người ấy điều gì?
4. Vì sao nhầm tên giữa pentan-2-one và pentan-3-one không hiện ra trong một đồ thị sai số?
:::

::: figure fig:err-whom-check {fig=q2-12-check-whom-to-doubt width=1}
Bốn khoảng chênh giữa một chương trình và một bảng. Mỗi khoảng chênh có một gợi ý.
:::
