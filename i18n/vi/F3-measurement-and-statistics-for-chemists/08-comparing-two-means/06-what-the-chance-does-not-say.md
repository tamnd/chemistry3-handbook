---
title: Khả năng ấy không nói điều gì
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/06-what-the-chance-does-not-say.md
source_hash: e60f57cc
translator: agent:vi-2026-12
reviewed_by: ""
---

"$P = 0{,}003$. Vậy khả năng hai thứ thuốc như nhau là 0,3 phần trăm." Bạn có thể đọc những câu kiểu này trên báo, và cả trong các tạp chí khoa học tốt. Bảy tác giả đã gom 25 cách hiểu sai như thế, và câu này là số 1 của họ [@greenland2016].

Hãy trở lại @def:two-p-value và nhìn vào chữ "nếu". Bạn đã lấy một thế giới trong đó các nhãn không tạo ra khác biệt nào. Trong thế giới ấy, bạn đếm xem một chênh lệch như của bạn xuất hiện bao nhiêu lần. Vậy $P$ là một khả năng *bên trong* thế giới ấy. Nó không thể cho biết khả năng bạn đang sống ở đó là bao nhiêu.

Chuyện này giống như mưa và đường ướt. Nếu trời mưa thì đường ướt, với khả năng gần 100 phần trăm. Nếu đường ướt thì có thể trời đã mưa, hoặc có người vừa rửa xe. Hai câu có cùng những từ ấy và có hai câu trả lời khác nhau.

## Một nghìn công thức {#sec:two-thousand-recipes}

Hai khả năng ấy có thể khác nhau đến mức nào? Hãy đếm trong một trường hợp mà ta biết sự thật.

::: example ex:two-hits (Bao nhiêu lần trúng là giả?)
Một phòng thí nghiệm thử 1000 công thức cho một chất xúc tác. Giả sử 100 công thức tốt hơn chất xúc tác cũ, còn 900 thì không. Mỗi công thức được so với chất cũ, và công thức nào có $P$ dưới 0,05 là một lần "trúng". Các phép thử đủ lớn để tìm ra 80 trên 100 cải tiến thật.

1. Trong 100 công thức tốt, 80 trở thành lần trúng.
2. Trong 900 công thức kia, cứ 100 thì 5 trở thành lần trúng do may rủi. Đó là 45.
3. Tổng cộng có 125 lần trúng, và 45 trong số đó là giả. Đó là 36 phần trăm.

Lần trúng nào cũng có $P$ dưới 0,05. Nhưng hơn một phần ba số lần trúng là sai (@fig:two-thousand-dots).
:::

::: figure fig:two-thousand-dots {fig=f3-08-thousand-dots width=1}
Một nghìn công thức, mỗi công thức là một ô vuông nhỏ. Có màu: 125 lần trúng, trong đó 80 là thật và 45 thì không. Nhạt: 20 công thức tốt mà phép thử đã bỏ sót. Xám: 855 công thức còn lại.
:::

Nếu 500 trong 1000 công thức là tốt, sẽ có 400 lần trúng thật và 25 lần giả, tức 6 phần trăm. Lần nào $P$ cũng như nhau. Điều bạn nên tin còn phụ thuộc vào điều gì đã có khả năng xảy ra trước phép thử, và $P$ không biết điều đó. Vì vậy một lời khẳng định lạ lùng cần nhiều hơn một giá trị $P$ nhỏ.

## Hai mươi phép thử trên số không {#sec:two-twenty-tests}

Giới hạn 5 phần trăm có nghĩa là tính trung bình có một lần báo động nhầm trong hai mươi phép thử, khi không có gì cả. @fig:two-twenty-tests có hai mươi phép thử như thế do máy tính làm. Cả bốn mươi nhóm đều đến từ một hình chuông. Một phép thử có $P = 0{,}03$.

::: figure fig:two-twenty-tests {fig=f3-08-twenty-tests width=0.9}
Giá trị $P$ của hai mươi phép thử, mỗi phép thử có hai nhóm năm số đọc từ cùng một hình chuông. Đường nét gạch là giới hạn ở 0,05. Mô phỏng; chúng tôi chọn một ván có một lần báo động.
:::

Khả năng để cả hai mươi đều im lặng là $0{,}95^{20} = 0{,}36$. Vậy với khả năng 64 phần trăm, bạn gặp ít nhất một lần báo động. Nếu bạn thử hai mươi tính chất của một hợp kim mới rồi chỉ báo cáo tính chất có $P = 0{,}03$ thì bạn báo cáo lần báo động và giấu đi mười chín lần kia. Hãy nói bạn đã làm bao nhiêu phép thử. Nếu bạn muốn một giới hạn an toàn cho tất cả $m$ phép thử gộp lại, hãy dùng $0{,}05/m$ cho mỗi phép thử.

Chuyện tương tự xảy ra khi bạn thêm số đọc cho đến lúc $P$ xuống dưới 0,05, hoặc khi bạn bỏ hết số đọc này đến số đọc khác. Mỗi lần nhìn lại là một phép thử nữa.

## Không thấy không có nghĩa là bằng nhau {#sec:two-not-seen}

Cách hiểu sai lớn thứ hai là về các giá trị lớn. "$P = 0{,}4$, vậy không có khác biệt." @law:two-gap đã nói rồi: một chênh lệch mà độ phân tán giải thích được vẫn có thể là thật. Với hai số đọc trong mỗi nhóm, hầu như không bao giờ có $P$ nhỏ, trừ khi chênh lệch gấp nhiều lần độ phân tán. Làm việc kém không phải là bằng chứng cho sự bằng nhau.

Ngay cả một phép thử hoàn hảo cũng có thể che mất một khác biệt nếu bạn hỏi sai câu hỏi. Ví dụ sau có 45 mẫu, nhiều hơn phần lớn các phép thử.

::: example ex:two-milk (Hai phương pháp cho chất béo trong sữa)
Người ta phân tích 45 mẫu sữa mẹ, mẫu nào cũng bằng cả hai phương pháp. Một phương pháp tách chất béo bằng một enzyme rồi đo glycerol, và phương pháp kia là cách làm cũ của Gerber. Các kết quả tính bằng g trên 100 mL [@possolo2015, example E31].

1. Đây là các cặp. Trung bình của 45 hiệu là $-0{,}0002$, và $s$ của chúng là 0,087.
2. $u = 0{,}087/\sqrt{45} = 0{,}013$, $t = -0{,}02$, và $P = 0{,}99$.
3. Khoảng ở mức 95 phần trăm là $\pm 0{,}026$. Tính trung bình, hai phương pháp khớp nhau trong khoảng 1 phần trăm lượng chất béo.

Phương pháp này thay được phương pháp kia không? Hãy nhìn @fig:two-milk-fat trước đã. Trong 15 mẫu ít béo nhất, phương pháp thứ nhất cho cao hơn trung bình 0,029. Trong 15 mẫu nhiều béo nhất, nó cho thấp hơn 0,041. Các chấm nằm theo một đường nghiêng, và hai đầu bù cho nhau trong trung bình.
:::

::: figure fig:two-milk-fat {fig=f3-08-milk-fat width=1}
Hiệu của hai phương pháp cho 45 mẫu sữa, vẽ theo trung bình của cả hai. Các vạch ngắn là trung bình của 15 mẫu ít béo nhất, 15 mẫu ở giữa và 15 mẫu nhiều béo nhất. Dữ liệu: [@possolo2015, Exhibit 45].
:::

Phép thử có một câu hỏi: trung bình của các hiệu có bằng không không? Nó đã trả lời câu ấy rất tốt. Một người mẹ có sữa nhiều béo thì có câu hỏi khác. Hãy vẽ các hiệu ra trước khi thử trung bình của chúng.

## Thấy được không có nghĩa là lớn {#sec:two-seen-is-not-large}

Cách hiểu sai thứ ba coi một giá trị $P$ nhỏ là một tác dụng lớn. Hãy nhớ rằng $u$ giảm theo $\sqrt{N}$. Khi có đủ số đọc, chênh lệch nào cũng có $P$ nhỏ.

Hai cái máy rót 500 mL vào chai, và mỗi máy phân tán 1 mL. Có người cân 2000 chai của mỗi máy và thấy chênh lệch 0,1 mL. Khi đó $u = \sqrt{1/2000 + 1/2000} = 0{,}032$ mL, $t = 3{,}2$ và $P = 0{,}002$. Chênh lệch là thật, và nó là hai giọt trong một chai (@fig:two-big-n-small-gap). Không ai phải sửa máy vì chuyện đó.

::: figure fig:two-big-n-small-gap {fig=f3-08-big-n-small-gap width=1}
Hai cái máy có chênh lệch 0,1 mL. Trái: lượng nước trong từng chai. Hai hình chuông có chung 96 phần trăm diện tích. Phải: trung bình của 2000 chai với một độ không đảm bảo đo chuẩn về mỗi phía, trên một trục kéo giãn khoảng mười sáu lần. Tính bằng máy tính, với các máy tưởng tượng.
:::

@fig:two-interval-and-verdict có trường hợp này ở hàng đầu, và bốn trường hợp khác. Trường hợp nào cũng có một lời phán và một khoảng. Lời phán bỏ trường hợp 2 và 3 vào cùng một ngăn, dù trường hợp 2 đã cho thấy chênh lệch là nhỏ, còn trường hợp 3 chẳng cho thấy gì. Khoảng thì tách được hai trường hợp ấy.

::: figure fig:two-interval-and-verdict {fig=f3-08-interval-and-verdict width=1}
Năm lần so sánh hai máy rót (các con số là tưởng tượng). Các thanh là khoảng ở mức 95 phần trăm. Trong vùng xám, đến 1 mL về mỗi phía, một chênh lệch không đáng kể với ai. Lời phán ở bên phải chỉ biết số không có nằm trong khoảng hay không.
:::

## Nên viết gì {#sec:two-what-to-write}

Vậy bạn viết gì vào một bản báo cáo? Ba điều, theo thứ tự này: chênh lệch với đơn vị của nó, khoảng của nó, và cái gì đã được so với cái gì bằng bao nhiêu số đọc. $P$ có thể đứng ở cuối.

::: remark rem:two-report (Một bản báo cáo dùng được)
"Với thuốc 2, mười bệnh nhân ngủ lâu hơn 1,6 h mỗi đêm so với thuốc 1 (từ 0,7 đến 2,5 h ở mức 95 phần trăm; mười cặp, $P = 0{,}003$)."

Hãy cho $P$ bằng một con số, đừng viết "dưới 0,05". Chỉ với những giá trị rất nhỏ thì "dưới 0,001" là đủ, vì không ai tin được phần đuôi xa của một đường cong đến mức ấy [@greenland2016, misinterpretation 12].
:::

Có thể bạn đã để ý rằng chương này nhường từ "có ý nghĩa" cho người khác. Trong thống kê, nó có nghĩa là "$P$ nằm dưới giới hạn mà ta đã chọn". Trong lời nói hằng ngày, nó có nghĩa là "quan trọng". Phần lớn người đọc nghe ra nghĩa thứ hai. Hãy bỏ từ ấy đi, và cho con số.

Còn chính cái giới hạn thì sao? 5 phần trăm là một thói quen. Giá trị $P$ bằng 0,049 và giá trị bằng 0,051 nói cùng một điều. Với một nguyên tố mới, bạn sẽ đòi nhỏ hơn 0,05 rất nhiều. Để quyết định mua thứ trà nào trong hai thứ, 0,2 là đủ.

::: check chk:what-the-chance-does-not-say
1. "$P = 0{,}02$, vậy kết quả sẽ được tìm thấy lại trong 98 trên 100 lần lặp." Thật ra 0,02 nói điều gì?
2. Phép thử một cái lọc mới cho $P = 0{,}30$, và khoảng của chênh lệch là từ $-2$ đến $+7$ mg/L. Chênh lệch 5 mg/L sẽ là một thành công lớn. Bạn báo cáo gì?
3. Trong một phòng thí nghiệm, 14 trong 20 công thức mới là tốt. Phép thử tìm ra 80 trên 100 công thức tốt và báo động nhầm 5 lần trên 100. Bạn chờ đợi khoảng bao nhiêu lần trúng, và bao nhiêu trong số đó là giả?
4. Bạn đã thử mười kim loại trong nước để tìm chênh lệch, và một kim loại có $P = 0{,}03$. Giới hạn nào là an toàn cho cả mười phép thử gộp lại?
:::

Một khoảng rộng là kết quả tệ nhất của một thí nghiệm, vì nó để ngỏ mọi điều. Trước số đọc đầu tiên, ta có biết được là nó sẽ rộng như thế không?
