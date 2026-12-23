---
title: Hai mươi bốn học sinh và một loại giấy
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/08-twenty-four-students.md
source_hash: 8a474025
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có chương trình bảng tính. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" do chúng tôi tính bằng một chương trình.

## Câu hỏi

Bạn đã biết B. G. và bốn xấp giấy của em. Lớp của em còn 23 bạn nữa. Tất cả đo cùng một cuốn sách, và mỗi người đo bốn xấp. Vậy sau 96 kết quả, tờ giấy dày bao nhiêu? Và ai không khớp với ai: các kết quả của một học sinh có khác nhau nhiều như kết quả của hai học sinh không?

Hãy viết điều bạn chờ đợi trước khi mở bảng: một học sinh khác với bạn mình ______ hơn khác với chính mình, vì ______.

::: lab lab:val-paper (Hai mươi bốn học sinh và một loại giấy) {kind=data data=youden-sp672}

**Lấy bảng.** Đó là tệp `data/F3/youden-sp672/extract/paper.csv` trong các tệp của cuốn sách này, được gõ lại từ [@youden1984, Table 2]. Mỗi dòng trong 24 dòng có chữ cái của một học sinh và bốn kết quả của em, tính bằng milimét.

**Phần một, nhìn.**

1. **Tìm số lạc loài.** Trong 96 con số có một số nằm xa tất cả những số khác. Đó là số nào? Hãy bỏ nó ra khỏi mọi việc sau đây, và ghi lại rằng bạn đã bỏ nó và vì sao. Bây giờ bạn còn 95 kết quả.
2. **Từng học sinh.** Tính trung bình của mỗi học sinh, và khoảng trải của em, tức là kết quả lớn nhất trừ kết quả nhỏ nhất.
3. **Sắp xếp.** Xếp các học sinh theo trung bình và vẽ hình: mỗi học sinh một cột chấm.
4. **So sánh.** Khoảng trải điển hình trong một học sinh lớn bao nhiêu? Trung bình thấp nhất và trung bình cao nhất cách nhau bao xa? Khoan tính thêm. Mắt bạn nói gì?

**Phần hai, trộn chúng.** Trong 24 trung bình, số cao nhất và số thấp nhất lúc nào cũng khác nhau, kể cả khi không ai có thói quen gì. Vì vậy ta hỏi: khi đó chúng sẽ cách nhau bao xa?

5. **Xáo trộn.** Đặt 95 kết quả vào một cột, và đặt một cột số ngẫu nhiên bên cạnh. Sắp xếp theo các số ngẫu nhiên. Bây giờ cắt cột ấy thành từng nhóm bốn số, từ trên xuống. Nhóm cuối có ba số (@fig:val-lab-cards). Đó là 24 "học sinh" chưa từng có trên đời, và không ai trong số họ có thói quen gì.
6. **Làm lại.** Tính 24 trung bình và khoảng cách từ số thấp nhất đến số cao nhất. Xáo lại, và làm như thế mười lần. Viết mười khoảng cách ấy cạnh khoảng cách thật.

::: figure fig:val-lab-cards {fig=f3-01-lab-cards width=1}
Bước 5, chỉ với vài hàng trong 95 hàng. Bên trái là các kết quả như trong bảng, mỗi kết quả có số ngẫu nhiên của nó và chữ cái của học sinh. Bên phải, các số ngẫu nhiên đã xếp theo thứ tự, còn các chữ cái thì lẫn lộn. Cứ sau bốn hàng thì cắt một lần, nên nhóm cuối còn ba. Các số ngẫu nhiên là mô phỏng. Dữ liệu: [@youden1984, Table 2].
:::

**Phần ba, một kết quả.**

7. **Trung bình.** Tính trung bình của 24 trung bình.
8. **Độ không đảm bảo của nó.** Chương 3 giải thích công thức này, và ở đây bạn được mượn trước: lấy độ lệch chuẩn của 24 trung bình bằng `STDEV.S` rồi chia cho $\sqrt{24}$.
9. **Cách kia.** Làm như thế với 95 kết quả và $\sqrt{95}$. Bạn được một số nhỏ hơn. Bạn tin số nào trong hai số? Hãy viết ra lí do rồi mới đọc tiếp.
10. **Viết ra.** Viết bề dày của một tờ giấy với độ không đảm bảo của nó và với số chữ số đúng.

:::

## So sánh

Hãy làm phần của mình trước.

**Số lạc loài.** Đó là kết quả cuối cùng của học sinh U, 0,0466 mm. Tất cả các số khác nằm giữa 0,0655 và 0,0864 mm.

**Bên trong và giữa các học sinh.** Khoảng trải trong một học sinh đi từ 0,0013 mm (U, không tính số lạc loài) đến 0,0099 mm (J). Trung bình của 24 khoảng trải là 0,0047 mm. Trung bình của các học sinh đi từ 0,0700 mm (D) đến 0,0817 mm (P), tức là cách nhau 0,0117 mm. @fig:val-lab-rows có tất cả.

::: figure fig:val-lab-rows {fig=f3-01-lab-rows width=1}
Cả lớp, xếp theo trung bình. Chấm: từng kết quả. Vạch ngắn: trung bình của mỗi học sinh. Dữ liệu: [@youden1984, Table 2].
:::

**Đã trộn.** Mười lần xáo đầu tiên của chúng tôi cho 0,0056; 0,0073; 0,0086; 0,0117; 0,0074; 0,0049; 0,0070; 0,0068; 0,0083 và 0,0075 mm. Chín số trong đó nhỏ hơn nhiều so với 0,0117 mm của cả lớp. Số thứ tư thì lớn bằng. Bạn làm gì với một danh sách như thế? Chúng tôi có thể cho chương trình chạy lại từ một con số khác và cho bạn xem mười số đẹp hơn, nhưng như vậy là chọn lấy bằng chứng vừa ý mình. Mười lần xáo thì quá ít, chỉ có thế thôi. Vì vậy chúng tôi cho chương trình xáo 400 000 lần. Khoảng cách điển hình là 0,0075 mm, và cứ 1000 lần thì có khoảng 3 lần nó là 0,0117 mm hoặc hơn. Lần xáo thứ tư của chúng tôi là một trường hợp hiếm gặp. @fig:val-lab-shuffled-class có cả lớp và ba lần xáo đầu tiên.

::: figure fig:val-lab-shuffled-class {fig=f3-01-lab-shuffled-class width=0.85}
24 trung bình của cả lớp (trên cùng), và 24 trung bình của những học sinh mô phỏng, chỉ là một hỗn hợp của tất cả 95 kết quả. Đây là ba lần xáo đầu tiên của chương trình của chúng tôi. Mỗi vạch là một trung bình. Dữ liệu: [@youden1984, Table 2].
:::

Vậy với lớp học này, ngẫu nhiên là một lời giải thích kém. Có vẻ như các học sinh thật sự khác nhau nhiều hơn mức mà bốn kết quả của chính các em cho biết. D và P, mỗi em có bốn con số, và em nào cũng có thể tin các số của mình. Từ các số của riêng mình, không em nào thấy được rằng mình đứng ở rìa của cả lớp.

**Vì sao?** Bảng không nói. Có lẽ vài em ép mạnh hơn những em khác. Có lẽ vài em nhìn thước từ bên cạnh, hoặc đo từ đầu thước đã mòn. Phần lớn cả lớp không đọc đến phần mười milimét mà đến phần tư, và hai ba em chỉ đọc số nguyên [@youden1984, page 30]. Điều ấy làm các bước lớn hơn, nhưng không thể là nguyên nhân chính. Một phần tư milimét để lại $0{,}25/\sqrt{12} = 0{,}07$ mm cho cả xấp, và với một tờ trong xấp 170 tờ thì đó là 0,0004 mm.

**Một kết quả.** Trung bình của 24 trung bình là 0,0771 mm. Độ lệch chuẩn của chúng là 0,0032 mm, và chia cho $\sqrt{24}$ thì được 0,0006 mm. Với 95 kết quả thì sẽ là $0{,}0038/\sqrt{95} = 0{,}0004$ mm. Con số ấy lạc quan quá. Công thức này dành cho những kết quả không liên quan gì đến nhau, mà bốn kết quả của một học sinh thì có chung thói quen của em. Có 95 con số, nhưng chỉ có 24 người. Vì vậy ta viết
$$ \qty{0.0771}{mm} \pm \qty{0.0006}{mm}. $$

Bây giờ hãy nhìn kết quả mà một mình B. G. đã có: $0{,}0770 \pm 0{,}0006$ mm. Kết quả ấy cũng như thế, mà chỉ tốn một phần hai mươi tư công sức. Vậy cả lớp đã làm mất thì giờ chăng? Học sinh D làm theo đúng cách ấy và được trung bình 0,0700 mm. Từ phía mình, em không có cách nào biết rằng mình không phải là B. G.

Và cả 24 người không biết điều gì? Nếu mọi cây thước của họ đều hơi ngắn, cả lớp khớp với nhau và cùng nhau sai. Thêm học sinh cũng không giúp được gì. Đó là đề tài của Chương 4.

## Thay đổi một điều

- Dùng *trung vị* thay cho trung bình: xếp cả 96 kết quả, kể cả số lạc loài, rồi lấy điểm giữa của hai số đứng chính giữa. Chúng tôi được 0,07735 mm, và 0,0775 mm nếu bỏ số lạc loài. Số lạc loài làm trung vị thay đổi bao nhiêu, và làm trung bình thay đổi bao nhiêu?
- Bỏ học sinh D ra và xáo lại. Cả lớp có còn trải rộng hơn các hỗn hợp của nó không? Bạn học được gì về việc kết quả phụ thuộc nhiều đến đâu vào một người?
- Đo giấy của một cuốn sách của bạn theo cách của B. G., bốn xấp với bốn số tờ khác nhau. Nhờ một người thứ hai làm như thế. Hai trung bình của hai người có cách nhau xa hơn khoảng trải của chính bạn không?
