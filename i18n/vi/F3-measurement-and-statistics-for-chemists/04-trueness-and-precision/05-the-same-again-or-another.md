---
title: Lại như cũ, hay đổi đi?
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/05-the-same-again-or-another.md
source_hash: 9f17ab41
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai sinh viên tìm lượng acid trong cùng một chai nước táo, tính bằng gam trên lít. (Các con số là do chúng tôi đặt ra.) Cả hai chuẩn độ năm lần.

| Sinh viên | Năm kết quả, g/L | Trung bình | $s$ |
| ----- | ---------------- | --- | --- |
| Ana | 6,41; 6,43; 6,42; 6,40; 6,44 | 6,42 | 0,016 |
| Ben | 6,36; 6,47; 6,42; 6,31; 6,49 | 6,41 | 0,075 |

Độ phân tán của Ana nhỏ hơn gần năm lần. Cô ấy làm tốt hơn Ben chăng? Trước hết hãy hỏi họ đã làm thế nào. Ana pha dung dịch bazơ vào thứ Hai rồi dùng nó chuẩn độ năm lần trước bữa trưa. Ben chuẩn độ mỗi ngày một lần trong tuần, và sáng nào anh cũng pha một dung dịch bazơ mới. Cái cân và cái bình dùng để pha dung dịch này có những sai số nhỏ của riêng chúng, và trong các kết quả của Ben thì mỗi ngày chúng lại mới. Ana chỉ có một dung dịch. Dung dịch ấy sai chỗ nào thì chỗ sai ấy có mặt trong cả năm kết quả của cô, và @sec:sca-shared-push đã cho ta biết rằng $s$ không chứa nó. @fig:tru-one-flask-or-five vẽ hai kế hoạch.

::: figure fig:tru-one-flask-or-five {fig=f3-04-one-flask-or-five width=0.85}
Năm kết quả có gì chung. Mọi kết quả của Ana, tính bằng g/L, treo vào một bình dung dịch bazơ. Mỗi kết quả của Ben có một bình riêng.
:::

Vậy cả hai con số đều đúng, và chúng trả lời hai câu hỏi khác nhau. $s$ của Ana cho biết một lần chuẩn độ lặp lại chính nó tốt đến đâu trong một buổi sáng. $s$ của Ben cho biết cả phương pháp lặp lại chính nó tốt đến đâu từ ngày này sang ngày khác.

## Ba cỡ phân tán {#sec:tru-three-sizes}

Nếu chai nước táo ấy đi đến năm phòng thí nghiệm thì sao? Mỗi phòng có người của mình, cân của mình và chai bazơ của mình. Họ báo cáo 6,21; 6,48; 6,62; 6,35 và 6,54 g/L, với $s = 0{,}16$ g/L. Ở @fig:tru-three-sizes-of-scatter bạn thấy cả ba nhóm. Không ai làm nhầm gì cả, thế mà độ phân tán tăng mười lần từ trên xuống dưới.

::: figure fig:tru-three-sizes-of-scatter {fig=f3-04-three-sizes-of-scatter width=0.9}
Một chai nước táo và một phương pháp. Giữa hai kết quả càng có nhiều thứ được phép thay đổi thì chúng càng phân tán rộng. Thanh dưới mỗi nhóm vươn ra một độ lệch chuẩn về mỗi phía của trung bình. Các con số là do chúng tôi đặt ra.
:::

Từ điển quốc tế có tên cho hai đầu của dãy này và cho cả khúc giữa [@jcgm2012, 2.20 to 2.25].

::: definition def:tru-conditions (Độ lặp lại, và những từ rộng hơn) {lean="none: định nghĩa của từ ngữ, không có gì để chứng minh"}
**Độ lặp lại** của một phương pháp là độ chụm của nó khi không ai cố ý thay đổi điều gì: cùng một quy trình, một người, một bộ dụng cụ và một nơi, và giữa các số đọc chỉ có một khoảng thời gian ngắn.

[Độ chụm trung gian]{.idx} của nó là độ chụm ở một nơi trong một thời gian dài hơn. Dung dịch mới, lần hiệu chuẩn mới, một người khác hay một cái cân khác có thể tham gia vào.

[Độ tái lập]{.idx} của nó là độ chụm khi nơi làm, người làm và dụng cụ đều khác.
:::

Mỗi cái trong ba cái ấy là một độ lệch chuẩn. Bạn tính nó như ở Chương 3, và chỉ có kế hoạch của công việc là khác. Một trường hợp có thật cho thấy hai đầu. NIST gửi cùng một thứ sô-cô-la đến nhiều phòng thí nghiệm và hỏi trong đó có bao nhiêu cadmium, một kim loại độc [@barber2020, Table 2-2]. Phòng D012 tìm được 0,0749; 0,0750 và 0,0771 mg/kg, còn phòng D015 tìm được 0,068; 0,067 và 0,065. Trong mỗi phòng các kết quả nằm sát nhau, vậy mà hai phòng không gặp nhau. Chương 11 tháo rời những bảng như thế.

## Giữ chặt, hay để cho thay đổi {#sec:tru-hold-or-change}

Bạn lấy 25 mL nước táo bằng một pipet thuỷ tinh. Cái pipet này nhả ra 25,1 mL, dư 0,4 phần trăm, và không ai biết điều đó. Suốt tuần bạn dùng đúng cái pipet ấy, và suốt tuần các kết quả của bạn cao quá 0,4 phần trăm. Một buổi sáng không cho thấy điều đó, năm ngày cũng không, vì ngày nào cũng là cái pipet ấy.

Bây giờ mỗi ngày hãy lấy một cái pipet khác trong ngăn kéo. Cái này nhả dư một chút, cái sau nhả thiếu một chút (@fig:tru-one-pipette-all-week). Các kết quả của bạn phân tán nhiều hơn trước, và trông như bạn đã trở nên cẩu thả. Nhưng trung bình của chúng giờ lại gần giá trị thật hơn, và $s$ cho bạn biết sai số của các pipet lớn bao nhiêu.

::: figure fig:tru-one-pipette-all-week {fig=f3-04-one-pipette-all-week width=1}
Năm ngày với một cái pipet, và năm ngày với năm cái pipet. Đường đứt nét là giá trị thật, đường nâu đỏ là trung bình. Các con số là do chúng tôi đặt ra.
:::

Đó là quy tắc đứng sau ba cỡ phân tán. Cái bạn giữ chặt có thể giấu một độ chệch. Cái bạn để cho thay đổi sẽ hiện ra thành độ phân tán. Vậy độ chệch và độ phân tán của một phương pháp không cố định một lần cho mãi mãi. Khi bạn để nhiều thứ thay đổi hơn, bạn chuyển sai số từ độ chệch, thứ không ai nhìn thấy, sang độ phân tán, thứ mà ai cũng đo được.

Thế thì có nên lúc nào cũng thay đổi mọi thứ không? Không. Nếu bạn muốn so sánh hai thứ nước táo, hãy giữ chặt mọi thứ giữ được. Khi ấy cái pipet có mặt trong cả hai kết quả, và sai số của nó gần như biến mất khỏi hiệu. Nếu bạn muốn báo cáo lượng acid của một thứ nước táo, hãy để mọi thứ thay đổi, hoặc thử riêng từng dụng cụ một. (Một pipet thuộc hạng nào thì được phép sai bao nhiêu, điều đó in ngay trên nó, và Chương 5 sẽ dùng đến.)

::: example ex:tru-five-days (Năm lần trong một buổi sáng, hay mỗi ngày một lần trong năm ngày)
Từ hai sinh viên ta biết được các phần. Trong một buổi sáng, độ phân tán là 0,016 g/L. Giữa các ngày là 0,075 g/L, và số này cũng chứa một phần của buổi sáng. Phần của riêng ngày là
$$ s_\mathrm{day} = \sqrt{(\qty{0.075}{g/L})^2 - (\qty{0.016}{g/L})^2} = \qty{0.073}{g/L}. $$
Bây giờ dùng @eq:sca-shared-part. Trung bình của năm lần chuẩn độ trong một buổi sáng chứa trọn phần của ngày:
$$ \sqrt{(\qty{0.073}{g/L})^2 + \frac{(\qty{0.016}{g/L})^2}{5}} = \qty{0.073}{g/L}. $$
Trung bình của mỗi ngày một lần trong năm ngày chỉ chứa một phần năm bình phương của nó:
$$ \sqrt{\frac{(\qty{0.073}{g/L})^2 + (\qty{0.016}{g/L})^2}{5}} = \qty{0.033}{g/L}. $$
Vậy năm ngày tốt hơn một buổi sáng hơn hai lần, với cùng số lần chuẩn độ. Nếu Ana ghi $0{,}016/\sqrt{5} = 0{,}007$ g/L làm độ không đảm bảo của trung bình, con số ấy đã nhỏ quá mười lần.
:::

## Mẫu nào cũng làm hai lần {#sec:tru-duplicates}

Nhiều phòng thí nghiệm phân tích mỗi mẫu hai lần. Một cặp như thế, một [mẫu kép]{.idx}, nói được ít về độ phân tán. Nhưng qua một tháng thì có nhiều cặp, và mỗi cặp thuộc về một mẫu khác. Ta có rút được một $s$ từ những cặp mà giá trị thật đều khác nhau không? Ở @fig:tru-pairs-of-many-samples đã thấy được lối đi: hãy nhìn các hiệu chứ đừng nhìn các kết quả.

::: figure fig:tru-pairs-of-many-samples {fig=f3-04-pairs-of-many-samples width=0.85}
Mười hai mẫu mô phỏng, mỗi mẫu phân tích hai lần. (a) Hai kết quả của một mẫu nằm sát nhau, còn các mẫu nằm xa nhau. (b) Kết quả thứ nhất trừ kết quả thứ hai, trên một thang rộng gấp năm lần. Các mẫu đã biến mất, và cái còn lại là độ phân tán quanh số không.
:::

::: derivation der:tru-duplicates (Một độ lệch chuẩn từ nhiều cặp)
Mỗi kết quả đơn lẻ phân tán với độ lệch chuẩn $\sigma$. Có $N$ cặp, và $d$ là kết quả thứ nhất của một cặp trừ kết quả thứ hai.

1. Trong $d$, giá trị thật của mẫu triệt tiêu. Cái còn lại là hiệu của hai sai số.
2. Hai sai số không biết gì về nhau, nên theo @eq:sca-squares-add bình phương của chúng cộng lại, trong một hiệu cũng vậy. Do đó $d$ có độ lệch chuẩn $\sqrt{\sigma^2 + \sigma^2} = \sqrt{2}\,\sigma$.
3. Nếu giữa kết quả thứ nhất và kết quả thứ hai không có gì thay đổi, trung bình của $d$ là số không. Khi ấy trung bình của $d^2$ là $2\sigma^2$.
4. Từ $N$ cặp, giá trị tốt nhất của ta cho $\sigma$ là
$$ s = \sqrt{\frac{d_1^2 + d_2^2 + \dots + d_N^2}{2N}}. $$ {#eq:tru-duplicates}
:::

::: lean der:tru-duplicates
**Máy tính đã kiểm tra điều này.** Lean để cho giá trị thật của các mẫu tuỳ ý khác nhau, và kiểm tra rằng tổng bình phương các hiệu, chia cho $2N$, tính trung bình là $\sigma^2$. Có ba điều được đưa vào nguyên như thế. Mỗi kết quả phân tán với cùng một $\sigma$. Giữa kết quả thứ nhất và kết quả thứ hai không có gì thay đổi. Và hai kết quả của một cặp không phụ thuộc vào nhau. Cái bẫy sau đây phá vỡ điều cuối cùng.
:::

::: example ex:tru-duplicates (50 cặp của thanh kim loại)
Ta lại tính theo phần nghìn của một phần trăm. Bình phương của 50 hiệu cộng lại được 896, vậy
$$ s = \sqrt{\frac{896}{2 \cdot 50}} = \qty{2.99}{}. $$
Nhưng ở đây bước 3 không đúng. Trung bình của $d$ không phải là số không, nó là 2,20. Vậy 2,99 chứa cả độ phân tán lẫn độ dời. Nếu ta bỏ độ dời ra trước, ta dùng độ lệch chuẩn của 50 hiệu, tức 3,65:
$$ s = \frac{\qty{3.65}{}}{\sqrt{2}} = \qty{2.58}{}. $$
Một lần phân tích đơn lẻ phân tán 0,0026 phần trăm trong một vòng, và 0,0030 phần trăm nếu bạn không biết nó đến từ vòng nào.
:::

Bây giờ đến cái bẫy. Công thức nhận mọi cặp, kể cả những cặp không phải là lặp lại thật. Nếu bạn cân một phần, hoà tan nó, rồi đọc màu của dung dịch hai lần, thì hai kết quả ấy có chung lần cân, cái bình và dung dịch. Chúng khớp nhau rất đẹp, và @fig:tru-duplicates-lie cho thấy điều đó đáng giá bao nhiêu.

::: figure fig:tru-duplicates-lie {fig=f3-04-duplicates-lie width=1}
Hiệu mô phỏng của các cặp với 20 thứ nước táo, tính bằng g/L. Bên trái, hai lần chuẩn độ làm liền nhau; bên phải, giữa chúng là một tuần và một dung dịch bazơ mới. Độ phân tán trong một buổi sáng và từ ngày này sang ngày khác lấy của hai sinh viên.
:::

Một cặp chỉ cho thấy những gì đã mới ở lần thứ hai. Vậy hãy bắt đầu mẫu kép càng sớm trong công việc càng tốt, với một phần mới lấy từ chai. Tốt nhất là nhờ người khác trộn nó vào giữa các mẫu dưới một cái tên khác. Nếu bạn biết kết quả trước là 6,42 thì bạn sẽ đọc vạch chia hơi thiên về con số ấy, mà không hề nhận ra.

## Hỏi gì ở một báo cáo {#sec:tru-ask-a-report}

Một cái nhãn hay một bài báo ghi "6,42 ± 0,02 g/L". Trước khi dùng con số thứ hai, hãy hỏi hai điều. Đó là độ phân tán của một kết quả đơn lẻ, hay là độ không đảm bảo của một trung bình? Câu hỏi này bạn đã biết từ Chương 3. Câu hỏi mới là: những gì đã được phép thay đổi?

| Báo cáo nói gì | $s$ của nó chứa gì | Cái gì vẫn còn trốn được |
| -------------- | -------------- | -------------- |
| năm số đọc liền nhau | việc đọc | mẫu, dung dịch, ngày, phương pháp |
| năm phần, một buổi sáng | việc đọc và các phần | dung dịch, ngày, phương pháp |
| mỗi ngày một phần trong năm ngày | cả dung dịch và ngày | dụng cụ không bao giờ đổi, phương pháp |
| mỗi phòng một phần trong năm phòng thí nghiệm | gần như tất cả | điều mà phương pháp làm sai ở mọi nơi |

Hãy nhìn dòng cuối. Ngay cả năm phòng thí nghiệm cũng không hứa hẹn độ đúng. Nếu tất cả đều lấy nitơ từ không khí thì tất cả đều cân luôn cả argon.

Và khi chính bạn viết báo cáo, hãy thêm nửa câu làm cho $s$ của bạn dùng được: "năm phần, một buổi sáng, một dung dịch bazơ". Nó tốn của bạn mươi chữ, và thiếu nó thì không ai phân biệt được Ana với Ben.

::: check chk:the-same-again-or-another
1. Một y tá đo huyết áp của bạn ba lần trong năm phút, và các giá trị khớp nhau. Bác sĩ của bạn đòi giá trị của bảy buổi sáng. Mỗi người thấy độ phân tán nào?
2. Bạn muốn biết trong hai hãng giấm, hãng nào nhiều acid hơn. Bạn dùng một cái pipet cho cả hai, hay hai cái khác nhau? Vì sao?
3. Năm mẫu được phân tích hai lần. Các hiệu là 0,02; $-0{,}01$; 0,03; $-0{,}02$ và 0,00 g/L. Hãy tìm $s$ của một kết quả đơn lẻ.
4. Một người bán ghi rằng máy đo đường huyết của mình có "độ lặp lại 2 phần trăm". Người ấy không nói điều gì?
:::
