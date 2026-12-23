---
title: Bài tập
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/exercises.md
source_hash: 7e1340e8
translator: agent:vi-2026-12
reviewed_by: ""
---

Số sao đếm số bước. Một sao cần một ý của chương trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và vài số liệu. Với ba sao, bạn phải tự tìm đường, và phần lời giải có một gợi ý. Trước khi tính bất cứ thứ gì, hãy vẽ các số đọc thành những chấm trên một đường. Các chấm thường đã có câu trả lời, và con số khi đó chỉ cho biết nhiều đến đâu. Các giới hạn của $G$ có trong bảng ở @sec:odd-grubbs-test.

## Những bước đầu tiên

::: exercise exr:odd-seven-titres {level=1 kind=computation}
Bảy lần chuẩn độ một loại giấm cần 18,42; 18,45; 18,39; 18,44; 14,83; 18,41 và 18,46 mL. Hãy tìm trung bình, trung vị và MAD. Sau đó nhà hoá học nhìn vào mẩu giấy máy đã in, và thể tích thứ năm là 18,43 mL. Chuyện gì đã xảy ra? Hãy sửa giá trị ấy, kèm một lời chú, và tính lại ba con số. Con số nào trong ba con số đã nói thật từ trước?
:::

::: exercise exr:odd-name-the-cause {level=1 kind=context views=true}
@fig:odd-problem-four-pages có bốn trang của một quyển sổ. Mỗi trang có một giá trị nằm xa và một lời chú. Hãy gọi tên nguyên nhân ở mỗi trang. Giá trị nào được phép sửa, giá trị nào được phép bỏ, và giá trị nào phải ở lại? Với (c) và (d), hãy nói ánh sáng hay chì đã làm gì.
:::

::: figure fig:odd-problem-four-pages {fig=f3-10-problem-four-pages width=1}
Cho @exr:odd-name-the-cause. Bốn trang, mỗi trang một giá trị nằm xa. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:odd-four-heaps {level=1 kind=context views=true}
Cả bốn đám trong @fig:odd-problem-four-heaps đều có chín số đọc và trung bình bằng 5. Trung vị và MAD của chúng, theo một thứ tự khác, là 5 và 3, 6 và 1, 5 và 1, 4 và 1. Cặp nào thuộc về đám nào? Hãy thử bằng mắt trước khi đếm. Với mỗi đám, hãy kể một câu chuyện trong phòng thí nghiệm có thể đã tạo ra nó.
:::

::: figure fig:odd-problem-four-heaps {fig=f3-10-problem-four-heaps width=1}
Cho @exr:odd-four-heaps. Hình tam giác đánh dấu trung bình.
:::

::: exercise exr:odd-titre-off {level=1 kind=computation}
Bốn thể tích chuẩn độ là 21,36; 21,41; 21,38 và 21,55 mL. Số cuối trông có vẻ sai. Hãy tính $G$ và so với giới hạn. Nhà hoá học chuẩn độ lần thứ năm và được 21,39 mL. Hãy tính lại $G$. Số đọc thứ năm đã làm gì, và bây giờ có được bỏ 21,55 không?
:::

::: exercise exr:odd-class-paper {level=1 kind=data}
Trong Chương 1, một lớp 24 học sinh đo bề dày của giấy, mỗi em bốn lần [@youden1984]. 96 kết quả có trung bình 0,0768 mm và $s = 0{,}00487$ mm. Số nhỏ nhất là 0,0466 mm, và em học sinh ghi số ấy có ba kết quả kia là 0,0759; 0,0766 và 0,0772 mm. Hãy tính $G$ của 0,0466, trước hết trong cả lớp với 96 số (giới hạn là 3,37), rồi trong bốn số của riêng em. $G$ nào cho bạn biết nhiều hơn? Lỗi viết nhầm nào có thể đã tạo ra nó?
:::

## Hai ý cùng một lúc

::: exercise exr:odd-leaves-the-crowd {level=2 kind=derivation}
Bốn kết quả đầu tiên của bột mì là 2,9; 3,1; 3,4 và 3,4 µg/g. Có thêm kết quả thứ năm, và nó lớn hơn. Từ giá trị nào trở đi thì trung bình của năm số nằm trên cả bốn số kia? @fig:odd-problem-fifth-reading cho bạn đoán. Rồi hãy làm cho một bộ bất kì. Số lớn nhất trong $n$ số đọc nằm cao hơn trung bình của chúng một khoảng $a$. Một số đọc thêm vào phải cao hơn số lớn nhất bao nhiêu?
:::

::: figure fig:odd-problem-fifth-reading {fig=f3-10-problem-fifth-reading width=0.8}
Cho @exr:odd-leaves-the-crowd. Trung bình và trung vị của năm kết quả. Bốn kết quả đứng yên, và kết quả thứ năm di chuyển. Dữ liệu: [@possolo2015, example E22].
:::

::: exercise exr:odd-twenty-seven {level=2 kind=derivation}
Hãy trở lại con xúc xắc của @sec:odd-count-it, với các số đọc $-1$, 0 và $+1$ và giá trị thật 0. Lần này bạn báo cáo số đứng giữa của ba lần gieo. @fig:odd-problem-27-medians có nó cho cả 27 bộ. Hãy kiểm tra ba ô tuỳ bạn chọn. Số đứng giữa lệch bao xa, tính bằng căn của trung bình các bình phương? Hãy xếp nó vào một hàng với trung bình của cả ba, hai số tốt nhất và một lần gieo duy nhất.
:::

::: figure fig:odd-problem-27-medians {fig=f3-10-problem-27-medians width=0.8}
Cho @exr:odd-twenty-seven. Số đứng giữa của ba lần gieo. Các hàng là lần gieo thứ hai và các cột là lần thứ ba.
:::

::: exercise exr:odd-three-coins {level=2 kind=estimation}
Các nhà thống kê đã cân 2000 đồng xu một euro mới. Trung bình là 7,5212 g với $s = 0{,}0344$ g, và bài báo của họ nêu ba giá trị bất thường, 7,201; 7,656 và 7,752 g [@shkedy2006]. Trên hình chuông, 2,7 trên 1000 số đọc nằm cách trung bình hơn 3 độ lệch chuẩn, 0,47 trên 1000 hơn 3,5, và 0,063 trên 1000 hơn 4. Bạn chờ đợi bao nhiêu đồng xu tốt nằm ngoài mỗi biên ấy? Đồng nào trong ba đồng ở @fig:odd-problem-three-coins cần một câu chuyện riêng?
:::

::: figure fig:odd-problem-three-coins {fig=f3-10-problem-three-coins width=1}
Cho @exr:odd-three-coins. Ba đồng xu, và hình chuông với trung bình và $s$ của cả 2000 đồng. Dữ liệu: [@shkedy2006].
:::

::: exercise exr:odd-one-in-ten {level=2 kind=computation}
Một phòng thí nghiệm đọc cùng một dung dịch chuẩn hai mươi lần. Các kết quả trải đều đặn như một hình chuông có thể đều. Chúng nằm ở 50 mg/L cộng và trừ 0,06; 0,19; 0,32; 0,45; 0,60; 0,76; 0,93; 1,15; 1,44 và 1,96 mg/L. Quy tắc của phòng là cứ mười số thì bỏ một số xa nhất, nên hai số ở hai đầu bị bỏ (@fig:odd-problem-one-in-ten). Hãy tính $s$ trước và sau. Trung bình thay đổi thế nào? Quy tắc này làm hại ai, và phòng thí nghiệm thấy gì nếu dùng quy tắc lần thứ hai?
:::

::: figure fig:odd-problem-one-in-ten {fig=f3-10-problem-one-in-ten width=1}
Cho @exr:odd-one-in-ten. Hai mươi số đọc, và những gì còn lại của chúng. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:odd-after-lunch {level=2 kind=data}
Sáu lần chuẩn độ một mẫu cho 25,12; 25,16 và 25,13 mL vào buổi sáng, và 25,42; 25,44 và 25,41 mL sau bữa trưa (@fig:odd-problem-after-lunch). Hãy tính trung bình, $s$ và $G$. Phép thử Grubbs nói gì? Bạn có báo cáo trung bình không? Hãy nêu ba điều có thể thay đổi trong một bữa trưa, và với mỗi điều, hãy nói một lần chuẩn độ vào sáng hôm sau sẽ cho thấy gì.
:::

::: figure fig:odd-problem-after-lunch {fig=f3-10-problem-after-lunch width=0.8}
Cho @exr:odd-after-lunch. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:odd-rule-for-drops {level=2 kind=context}
Một nhà hoá học đi tìm khối lượng của một giọt nước. Chị sẽ cho 20 giọt rơi vào một cái cốc nhỏ trên cân, và làm như vậy mười lần. Hãy viết cho chị một tờ quy tắc về các giá trị nằm xa trước khi chị bắt đầu: ít nhất ba quy tắc, và quy tắc nào cũng phải qua được phép thử của @sec:odd-rule-first. Rồi viết một quy tắc nghe thì hay mà không qua được.
:::

::: exercise exr:odd-one-set-in-ten {level=2 kind=estimation}
Một phòng thí nghiệm đo mười bộ số trong một ngày, và không ai làm nhầm. Mỗi bộ đi qua phép thử Grubbs với giới hạn ở mức 5 phần trăm. Trong bao nhiêu ngày thì có ít nhất một số đọc tốt bị đánh dấu? Hãy đoán trước. Rồi đổi giới hạn để chuyện này chỉ xảy ra một ngày trong hai mươi ngày. Bạn phải trả giá gì cho điều đó?
:::

::: exercise exr:odd-pond {level=2 kind=estimation}
Một cái ao có mười một phần bằng nhau, mỗi phần 1000 m³ nước. Người ta lấy một mẫu ở mỗi phần (@fig:odd-problem-pond). Tính bằng µg chì trong một lít, các mẫu có 2,4; 3,1; 2,8; 3,6; 2,2; 2,9; 3,3; 2,6; 3,0; 2,7 và 60. Trong ao có bao nhiêu chì? Hãy tính bằng trung bình và bằng trung vị. Cách nào đúng, và cách kia tốt hơn cho câu hỏi nào? Bạn làm gì trước khi in một trong hai con số?
:::

::: figure fig:odd-problem-pond {fig=f3-10-problem-pond width=0.8}
Cho @exr:odd-pond. Cái ao nhìn từ trên xuống, với số µg chì trong một lít ở mỗi chỗ. Các con số do chúng tôi đặt ra.
:::

## Cho một buổi tối dài

::: exercise exr:odd-two-far-ones {level=3 kind=derivation}
Trong $N$ số đọc, $N - 2$ số bằng nhau, và hai số kia nằm ở cùng một chỗ, cách đó một khoảng $d$. Hãy chứng tỏ rằng $G^2 = \dfrac{(N-1)(N-2)}{2N}$, dù $d$ là bao nhiêu. Hãy tính nó cho $N = 10$ và so với giới hạn. Từ $N$ nào trở đi thì phép thử mới thấy được hai số ấy? (Giới hạn cho 16, 17 và 18 số đọc là 2,586; 2,620 và 2,652.)
:::

::: exercise exr:odd-always-one-u {level=3 kind=derivation}
Trung bình của bột mì là 4,28 với $u = 1{,}08$ µg/g, và khi không có 28,95 thì nó là 3,21. Hiệu là 1,07, gần đúng bằng một $u$. Có phải tình cờ không? Cho $N - 1$ số đọc bằng nhau và một số nằm cách đó một khoảng $d$. Hãy tính độ dời của trung bình và độ không đảm bảo đo chuẩn của trung bình. Điều đó nói gì về một người báo cáo "4,28 ± 1,08" mà không bao giờ nhìn các chấm?
:::

::: exercise exr:odd-river {level=3 kind=context}
Một cảm biến trong dòng sông ghi lượng oxygen mỗi giờ. Khi có ánh sáng, cây cỏ trong nước tạo ra oxygen, còn trong bóng tối thì chúng và mọi sinh vật khác chỉ dùng nó. Chương trình của cảm biến coi mọi giá trị dưới 4 mg/L là hỏng và xoá đi (@fig:odd-problem-river). Cuối một tuần ấm áp, nhiều cá chết, và bản báo cáo nói rằng oxygen có trung bình 7,3 mg/L và không bao giờ xuống dưới 4. Chuyện gì đã sai? Hãy viết một quy tắc tốt hơn cho chương trình. Làm sao bạn biết được một giá trị thấp là hỏng hay là thật?
:::

::: figure fig:odd-problem-river {fig=f3-10-problem-river width=1}
Cho @exr:odd-river. Ba ngày của oxygen. Các giờ từ 18 đến 6 có màu xám, và các vòng là những giá trị mà chương trình xoá. Đường cong do chúng tôi đặt ra.
:::

::: exercise exr:odd-two-kinds-of-coins {level=3 kind=computation}
Một cái hộp có mười một đồng xu 2,50 g và chín đồng nhìn y hệt mà nặng 3,11 g. Hãy tính trung bình, $s$, trung vị và MAD. Hai đồng loại thứ nhất được đổi lấy hai đồng loại thứ hai. Hãy tính lại bốn con số. Con số nào đã nhảy? Trong chương này trung vị được khen vì nó đứng vững. Vì sao ở đây nó không đứng vững, và bạn làm gì thay vào đó?
:::

::: exercise exr:odd-until-two-agree {level=3 kind=derivation}
"Hãy chuẩn độ cho đến khi hai số hợp nhau" là quy tắc ở nhiều trường. Hãy chơi quy tắc ấy với con xúc xắc: gieo cho đến khi một số nào đó, $-1$, 0 hoặc $+1$, ra hai lần, rồi báo cáo số ấy. Trung bình phải gieo bao nhiêu lần? Đáp số lệch bao xa, tính bằng căn của trung bình các bình phương? Hãy so với một lần gieo duy nhất. Những lần gieo kia đã mua được gì?
:::
