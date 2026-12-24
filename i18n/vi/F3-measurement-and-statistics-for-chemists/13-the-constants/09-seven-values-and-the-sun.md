---
title: Bảy giá trị và Mặt Trời
source: content/F3-measurement-and-statistics-for-chemists/13-the-constants/09-seven-values-and-the-sun.md
source_hash: 9cc69b48
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do chúng tôi tính bằng một chương trình.

## Câu hỏi

Trong chương này bạn đã tin ba điều vì chúng tôi tính hộ bạn: số nguyên tử đếm được, bảy giá trị cùng tỉ số Birge của chúng, và mười lăm khoảng cách đến Mặt Trời. Ở đây bạn tự làm lấy, với các tệp số liệu. Và bạn hỏi một câu mà phần bài học đã bỏ qua. Tỉ số Birge lớn hơn 1 nhiều thì báo rằng có gì đó sai. Nhưng ít ra trung bình có trọng số có đến gần sự thật không?

Trước hết hãy viết dự đoán của bạn. Hãy gộp mười lăm khoảng cách đến Mặt Trời theo số phiếu, và nới rộng độ không đảm bảo bằng tỉ số Birge. Khi ấy độ dài thật sẽ cách xa ______ lần độ không đảm bảo này.

::: lab lab:con-silicon (Bảy giá trị và Mặt Trời) {kind=data data=bartl-2017,youden-sp672}

**Lấy các bảng.** Chúng nằm trong các tệp của cuốn sách này. Lấy `spheres.csv`, `budget.csv` và `avogadro.csv` từ `data/F3/bartl-2017/extract/`, và `sun.csv` từ `data/F3/youden-sp672/extract/`.

**Phần một, các quả cầu.**

1. **Đếm.** Tệp `spheres.csv` có hai quả cầu, và một quả đã được đo ở hai phòng thí nghiệm. Vậy có ba bộ $M$, $a_\mathrm{Si}$, $V$ và $m$. Hãy tính $N_\mathrm{A}$ cho từng bộ bằng @eq:con-ball. Để ý đơn vị: cạnh tính bằng picômét, còn thể tích bằng xentimét khối.
2. **Cộng bảng thành phần.** Trong `budget.csv`, mỗi cột có sáu dòng và một tổng. Hãy tính tổng từ sáu dòng. Nó có khớp với tổng in trong bảng không?
3. **Một quả cầu, hai phòng thí nghiệm.** Quả cầu Si28kg01a đã đi Nhật Bản và đi Đức. Những dòng nào của bảng thành phần là cùng một phép đo cho cả hai, và những dòng nào thì không? Hãy so sánh hai giá trị $N_\mathrm{A}$ với một độ không đảm bảo gộp chỉ gồm những dòng *không* chung.

**Phần hai, hai cách đo.**

4. **Gộp từng cách đo.** Tệp `avogadro.csv` có chín hàng. Bỏ hàng của CODATA, vì nó không phải là một phép đo riêng. Bỏ cả giá trị quả cầu năm 2011, vì chính hai quả cầu ấy đã được đánh bóng và đo lại cho giá trị năm 2015. Còn lại bảy giá trị. Hãy tính trung bình theo số phiếu, $\chi^2$ và $R_\mathrm{B}$ cho ba quả cầu, rồi làm như thế cho bốn cái cân.
5. **So sánh hai cách đo.** Hai trung bình cách nhau bao nhiêu lần độ không đảm bảo gộp? Và bao nhiêu lần, sau khi bạn đã nới mỗi độ không đảm bảo bằng tỉ số Birge của chính nó?

**Phần ba, Mặt Trời.**

6. **Gộp dần dần.** Đi từ trên xuống trong `sun.csv` theo thứ tự các năm. Sau mỗi kết quả mới, hãy tính trung bình theo số phiếu của mọi kết quả cho đến lúc ấy, độ không đảm bảo của nó và tỉ số Birge. Lấy nửa khoảng cách giữa hai giới hạn làm độ không đảm bảo đo chuẩn.
7. **Hỏi sự thật.** Độ dài của ngày nay là 92,9558 triệu dặm. Sau những năm nào thì trung bình, với độ không đảm bảo đã nới rộng, chứa được nó?
8. **Người bỏ phiếu mạnh nhất.** Kết quả của Millstone Hill có bao nhiêu phiếu, và chín kết quả trước nó có tất cả bao nhiêu phiếu?

:::

## So sánh

Hãy làm phần của bạn trước.

**Các quả cầu.** Ba bộ cho 6,022140511; 6,022140517 và 6,022140540, với đơn vị $10^{23}\ \mathrm{mol^{-1}}$. Trong bài báo, ba chữ số cuối là 513, 516 và 539. Phần chênh nhỏ còn lại do các giá trị đã được làm tròn khi in. Cả ba đều thấp hơn con số đã ấn định: 41, 40 và 36 phần tỉ.

**Bảng thành phần.** Sáu dòng cho 23,0; 14,0 và 13,8. Các tổng được in là 23,0; 14,1 và 14,0. Các dòng đã được làm tròn trước khi in, và chúng tôi không thể nói gì hơn thế.

**Một quả cầu, hai phòng thí nghiệm.** Khối lượng mol, ô mạng và các chỗ trống thuộc về tinh thể. Chúng được đo một lần và cả hai nơi đều dùng. Lớp vỏ, thể tích và khối lượng thì mỗi phòng thí nghiệm tự đo. (Chúng tôi coi chúng là hoàn toàn tách biệt, còn bài báo nói thêm về điều này.) Chỉ với ba dòng ấy, Nhật Bản có 21,9 và Đức 12,0, nên độ không đảm bảo gộp là 25. Hai giá trị cách nhau 1. Nếu so sánh chúng với các thanh đầy đủ thì bạn đã cho phép 27. Ở đây con số này không lớn hơn bao nhiêu. Nhưng khi phần lớn của thanh là phần chung, đó là khác biệt giữa một phép kiểm tra và một lời khen.

**Hai con đường.** Ở dạng ngắn sau 6,02214, các quả cầu cho 0,621(56), với $\chi^2 = 5{,}3$ ở chỗ đáng lẽ là 2. Các cái cân cho 0,835(45), với $\chi^2 = 7{,}8$ ở chỗ đáng lẽ là 3. Cả hai có $R_\mathrm{B} = 1{,}6$. Vậy ngay trong một con đường, các thanh cũng đã quá ngắn. Hai trung bình cách nhau 3,0 lần độ không đảm bảo gộp, và 1,8 lần sau khi nới rộng (@fig:con-data-two-roads). (Nếu các quả cầu của bạn cho 0,654(54) thì giá trị năm 2011 vẫn còn trong danh sách của bạn.)

::: figure fig:con-data-two-roads {fig=f3-13-data-two-roads width=1}
Hai con đường, mỗi con đường được gộp theo số phiếu. Các thanh dày là độ không đảm bảo như đã tính, còn các thanh mảnh được nới rộng bằng tỉ số Birge. Con số đã ấn định nằm giữa hai con đường. Tính từ số liệu của [@bartl2017].
:::

**Mặt Trời.** @fig:con-data-sun-with-votes cho thấy trung bình đã đi ra sao. Trong một thời gian dài nó làm tốt. Sự thật nằm trong thanh đã nới rộng sau năm 1901, khi thanh này dài gấp 15 lần thanh ở cuối, rồi từ năm 1931 đến kết quả thứ nhất của năm 1950. Chẳng hạn, sau bảy kết quả đến năm 1941, trung bình là 92,938(21), với tỉ số Birge 3,8. Rồi ra đa năm 1958 đến. Trung bình tụt xuống 92,878(6), và sự thật bây giờ cách xa 14 lần độ không đảm bảo đã nới rộng. Cuối cùng, với cả mười lăm, nó là 92,915(12), và sự thật cách xa 3,4 lần. Tỉ số Birge là 19.

::: figure fig:con-data-sun-with-votes {fig=f3-13-data-sun-with-votes width=1}
Trung bình theo số phiếu của mọi kết quả đến từng năm, kể từ kết quả thứ ba. (Thanh sau hai kết quả quá dài so với trang giấy.) Mỗi thanh đã được nới rộng bằng tỉ số Birge. Một kết quả, kết quả của Millstone Hill, kéo trung bình đi xa. Tính từ [@youden1984, Table 16].
:::

**Người bỏ phiếu mạnh nhất.** Millstone Hill đưa ra giới hạn 0,001 triệu dặm, nên có một triệu phiếu. Chín kết quả trước đó có tất cả 91 000 phiếu. Chúng không có cơ hội nào. Và đây lại chính là kết quả có phần mơ ước (@sec:con-an-echo).

Dự đoán lúc đầu là để cho điều này. Tỉ số Birge làm tròn việc của nó: ngay từ đầu nó đã nói các thanh sai, và để nói thế nó không cần sự thật. Nhưng nó kéo dài *mọi* thanh lên cùng một số lần. Nó không lấy đi lá phiếu nào của thanh quá ngắn. Trung bình có trọng số tin mỗi tác giả đúng bằng mức người ấy tin chính mình, nên người nhầm về mình nhiều nhất lại điều khiển nó. Khi một giá trị có gần hết số phiếu, đừng tính. Hãy đi hỏi xem giá trị ấy được làm ra thế nào.

## Thay đổi một điều

- Bỏ kết quả của Millstone Hill. Trung bình đi về đâu, và tỉ số Birge bây giờ là bao nhiêu? Bạn có được phép làm thế khi chưa biết sự thật không?
- Cho mỗi kết quả trong mười lăm kết quả một phiếu. Trung bình thường có gần sự thật hơn trung bình có trọng số không?
- Chỉ gộp các kết quả năm 1961. Có ba kết quả, và hai trong số đó hợp nhau. Tỉ số Birge cho bạn biết điều gì, và không cho bạn biết điều gì?
