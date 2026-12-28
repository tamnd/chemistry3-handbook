---
title: Dưới giới hạn
source: content/E2-environmental-chemistry/13-measuring-a-trace/02-below-the-limit.md
source_hash: d9c98aa9
translator: agent:vi-2026-12
reviewed_by: ""
---

Mẫu trắng của bạn đã sạch hết mức có thể. Nó vẫn không đọc ra 0, và hai lần đọc không ra cùng một số. Mọi điều trong mục này đều từ đó mà ra.

## Ba ngọn đồi {#sec:trc-hills}

Hãy đọc nước sạch nhiều lần, và các số đọc chất lên thành một ngọn đồi. Một mẫu có lượng vết thì có ngọn đồi của riêng nó, lệch một chút sang phải. Tập A1 kẻ một vạch giữa hai ngọn đồi, ở ba lần độ phân tán của mẫu trắng. Cái gì nằm trên vạch thì gọi là "tìm thấy" (@def:cal-detection-limit, @sec:cal-two-errors).

Ở hiện trường có ngọn đồi thứ ba (@fig:trc-three-hills). Đó là ngọn đồi của mẫu trắng hiện trường. Một ít chất bẩn trên đường đi đẩy nó sang phải. Và vì chất bẩn đến thành từng hạt, nó còn rộng ra. Vạch phải dời theo nó. Vậy giới hạn phát hiện không thuộc về cái thiết bị mà ai đó đã mua. Nó thuộc về cả con đường, kể cả găng tay và chiếc xe.

::: figure fig:trc-three-hills {fig=e2-13-three-hills interactive=three-hills width=1}
Ba ngọn đồi: nước sạch ở bàn thí nghiệm, nước sạch đã đi cả chuyến, và mẫu. Trên, một chuyến đi sạch. Dưới, một chuyến đi bẩn với cùng một mẫu. Vạch đứng cao hơn mẫu trắng hiện trường ba lần độ phân tán. Trong bản web, bạn thay đổi lượng chất trong sông và chất bẩn trên đường đi. Các con số là tự nghĩ ra.
:::

Phương pháp đo thuỷ ngân của cơ quan bảo vệ môi trường Hoa Kỳ nói điều này trong một câu. Giới hạn phát hiện của nó thường phụ thuộc vào những gì lọt vào, chứ không phải vào thiết bị [@epamethod16312002].

::: example ex:trc-limit (Một giới hạn từ bảy mẫu trắng)
Bảy mẫu trắng hiện trường cho một thuốc trừ sâu cho các tín hiệu 0,21; 0,35; 0,18; 0,40; 0,27; 0,31 và 0,24. Khi nước có thêm 1 µg/L, tín hiệu tăng 0,85. (Các con số là tự nghĩ ra.) Từ nồng độ nào trở lên thì ta nói "tìm thấy"?

*Trước hết hãy đoán:* Các mẫu trắng nhảy lên xuống khoảng 0,1. Chắc sẽ là vài phần mười µg/L.

*Phép tính:* Trung bình là 0,28. Độ lệch chuẩn là $s = 0{,}078$. Ba lần chừng ấy là 0,235, vậy vạch đứng ở tín hiệu $0{,}28 + 0{,}235 = 0{,}515$. Tính ra nồng độ thì là
$$ c_\mathrm{L} = \frac{3s}{\text{độ dốc}} = \frac{\qty{0.235}{}}{\qty{0.85}{}} = \qty{0.28}{}\ \text{µg/L} . $$ {#eq:trc-limit}

*Điều này có nghĩa là:* trung bình của các mẫu trắng đi vào chỗ đứng của vạch, còn chỉ *độ phân tán* của chúng đi vào giới hạn. Một phòng thí nghiệm có mẫu trắng cao nhưng không bao giờ thay đổi vẫn thấy được những lượng nhỏ. Một nơi có mẫu trắng thấp nhưng nhảy lên xuống thì không (@fig:trc-seven-blanks).
:::

::: figure fig:trc-seven-blanks {fig=e2-13-seven-blanks width=1}
Bảy mẫu trắng của @ex:trc-limit, trung bình của chúng, và vạch ở ba độ lệch chuẩn phía trên. Bên phải là cùng thang ấy tính ra nồng độ, với số 0 ở trung bình của các mẫu trắng. Các con số là tự nghĩ ra.
:::

Vì sao lại là bảy? Với hai hay ba mẫu trắng, bạn biết trung bình, nhưng hầu như chưa biết độ phân tán. Quy trình chính thức của Hoa Kỳ đòi ít nhất bảy mẫu trắng. Nó còn đòi bảy mẫu có một lượng nhỏ đã biết, tất cả đều đi qua toàn bộ phương pháp. Mỗi nhóm cho một giới hạn, và giới hạn lớn hơn mới được tính [@epamdl2016].

## Hai vạch trên một cây thước {#sec:trc-two-lines}

Ở giới hạn phát hiện, bạn nói được "có một thứ gì đó". Bạn chưa nói được là bao nhiêu, vì thanh sai số bằng một phần ba con số. Vì thế phòng thí nghiệm có vạch thứ hai, cao hơn. Từ đó trở lên họ viết một con số. Vạch này là *giới hạn báo cáo* (@fig:trc-two-limits).

::: figure fig:trc-two-limits {fig=e2-13-two-limits width=1}
Hai vạch trên một cây thước, cho thuỷ ngân trong nước theo một phương pháp. Dưới 0,2 ng/L thì không phân biệt được mẫu với nước sạch. Từ 0,5 ng/L trở lên phòng thí nghiệm đưa ra con số. Ở giữa, họ có thể nói rằng có một thứ gì đó. Các giá trị là của phương pháp ấy [@epamethod16312002].
:::

Giới hạn phát hiện đến từ các mẫu trắng của bạn. Giới hạn báo cáo đến từ một thoả thuận. Với cuộc tìm kiếm ở @fig:trc-look-here, cơ quan phụ trách đặt nó sao cho có thể trông đợi ít nhất ba trong bốn phòng thí nghiệm đạt tới, với độ tin cậy 95 phần trăm [@epaucmr2026]. Một phòng thí nghiệm giỏi hơn có thể nhìn xuống thấp hơn, và họ vẫn phải viết "dưới 4". Đó là cố ý. Mọi hàng trong bảng phải có cùng một nghĩa.

Và bây giờ bạn giải được vụ hai phòng thí nghiệm. Nơi thứ nhất báo cáo từ 0,5 µg/L trở lên. Họ đọc được 0,8 ± 0,1. Nơi thứ hai báo cáo từ 1 µg/L trở lên. Nếu họ trung thực, thì "dưới 1" của họ và 0,8 kia khớp nhau. Hai bản báo cáo là một kết quả, viết bằng hai cây thước.

::: example ex:trc-how-small (4 ng/L nhỏ đến đâu?)
Tháng 4 năm 2024, Hoa Kỳ đặt giới hạn 4 ng/L PFOA cho nước uống [@epapfasrule2024]. Cứ một phân tử PFOA thì có bao nhiêu phân tử nước?

*Trước hết hãy đoán:* Hàng triệu? Hãy viết ra luỹ thừa của mười mà bạn nghĩ tới.

*Phép tính:* PFOA có 414 g/mol. Vậy 4 ng là $4\times 10^{-9}/414 = 9{,}7\times 10^{-12}$ mol. Một lít nước có $1000/18{,}0 = 55{,}6$ mol. Tỉ số là
$$ \frac{\qty{55.6}{}}{\qty{9.7e-12}{}} = \qty{5.7e12}{} . $$

*Điều này có nghĩa là:* cứ gần sáu triệu triệu phân tử thì có một. Nếu mỗi giây bạn đếm một phân tử nước, bạn sẽ gặp phân tử PFOA đầu tiên sau 180 000 năm. Nhưng trong lít nước ấy có $5{,}8\times 10^{12}$ phân tử PFOA. "Hầu như không có" và "rất nhiều" đều đúng (@fig:trc-three-views).
:::

::: figure fig:trc-three-views {fig=e2-13-three-views-trace width=1}
Một lượng vết trong ba góc nhìn. Bạn thấy gì: một cốc nước trong. Các hạt làm gì: một phân tử giữa nhiều phân tử đến nỗi không hình nào chứa nổi. Kí hiệu nói gì: một con số, một đơn vị và một giới hạn.
:::

## Khi giới hạn dời chỗ {#sec:trc-limit-moves}

Bây giờ trở lại câu đố ở đầu chương. Trong vòng đầu của cuộc tìm kiếm, từ 2013 đến 2016, PFOA được tìm thấy ở 115 trong 4435 nhà máy nước, tức là 2,6 phần trăm. Trong vòng thứ hai, từ 2023 trở đi, nó được tìm thấy ở 785 nhà máy trong chính số ấy, tức là 17,7 phần trăm. Trên một tờ báo, dòng tít sẽ là: "Số giếng nhiễm độc tăng bảy lần".

::: experiment xp:trc-two-rounds (Một quốc gia, nhìn hai lần)
- **Đã làm gì:** các nhà máy nước công cộng ở Hoa Kỳ gửi mẫu của thứ nước đi đến người dân. Các phòng thí nghiệm tìm PFOA bằng những phương pháp của cơ quan phụ trách. Chúng tôi so sánh 4435 nhà máy có mặt ở cả hai vòng.
- **Đã thấy gì:** trong vòng đầu, với giới hạn báo cáo 20 ng/L, có con số ở 115 nhà máy. Trong vòng thứ hai, với giới hạn 4 ng/L, có con số ở 785.
- **Điều đó nghĩa là gì:** chúng tôi đọc lại vòng thứ hai với giới hạn cũ. Chỉ tính những giá trị từ 20 ng/L trở lên. Khi ấy còn 33 nhà máy, tức là 0,7 phần trăm.
- **Điều nó không thể cho thấy:** vì sao lại ít hơn. Hai vòng lấy mẫu vào những thời điểm khác nhau và một phần ở những chỗ khác nhau. Một số nhà máy có thể đã đóng một cái giếng hoặc lắp bộ lọc.
- **Nguồn:** các tệp của cả hai vòng [@epaucmr2026], và phép đếm của chúng tôi trong `data/E2/two-rounds`.
:::

Vậy với cùng một đôi mắt, lần nhìn thứ hai thấy *ít hơn* lần thứ nhất (@fig:trc-two-rounds). Nước không tệ đi bảy lần. Cặp kính tốt lên năm lần.

::: figure fig:trc-two-rounds {fig=e2-13-limit-of-two-rounds width=1}
Cùng 4435 nhà máy nước ấy. Vòng đầu với giới hạn 20 ng/L, vòng thứ hai với giới hạn 4 ng/L, và vòng thứ hai đọc lại như thể giới hạn của nó vẫn là 20. Chỉ so sánh những thanh đo bằng cùng một cây thước. Đo được, và do chúng tôi đếm [@epaucmr2026].
:::

Cả hai câu đều đúng: "PFOA có ở nhiều nhà máy nước hơn ta tưởng" và "số nhà máy trên 20 ng/L ít hơn trước". Câu sai là câu thứ ba, "PFOA đã lan rộng". Trước khi so sánh hai năm, hãy hỏi giới hạn của từng năm.

## Bạn viết gì {#sec:trc-sentence}

"Không phát hiện" là nửa câu. Người đọc không biết người ta đã nhìn bằng kính lúp hay nhìn từ một đoàn tàu đang chạy. Câu đầy đủ có con số trong đó. @fig:trc-what-to-write có bốn số đọc của phòng thí nghiệm ở @ex:trc-limit.

::: figure fig:trc-what-to-write {fig=e2-13-what-to-write width=1}
Bốn số đọc và câu cho từng số. Giới hạn phát hiện là 0,28 µg/L, và phòng thí nghiệm báo con số từ 0,5 µg/L trở lên. Cột thứ ba là điều bạn viết, và cột cuối là điều bạn không được viết. Các con số là tự nghĩ ra.
:::

Một bản báo cáo dùng được nói sáu điều: đã tìm chất gì, giá trị kèm đơn vị hoặc chữ "dưới" kèm một con số, giới hạn báo cáo, phương pháp, nơi và lúc lấy mẫu, và các mẫu trắng. Các mẫu trắng thường nằm ở trang cuối. Hãy bắt đầu ở đó. Nếu thiếu mẫu trắng hiện trường, hoặc nếu nó không sạch, thì trang đầu không còn quan trọng.

::: check chk:trc-limit
@fig:trc-check-limit cho thấy các số đọc của ba mẫu, mỗi mẫu đọc năm lần, và các vạch của phòng thí nghiệm.

1. Mẫu nào nhận một con số, mẫu nào nhận chữ "tìm thấy", và mẫu nào nhận chữ "dưới"?
2. Với mẫu P, hãy viết câu đầy đủ.
3. Một phương pháp có giới hạn phát hiện 0,3 µg/L. Trong một mẫu có đúng 0,3 µg/L. Phương pháp sẽ bỏ sót nó thường đến mức nào?
4. Một thiết bị mới cho tín hiệu gấp đôi với mọi thứ, kể cả với mẫu trắng. Giới hạn phát hiện thay đổi thế nào?
:::

::: figure fig:trc-check-limit {fig=e2-13-check-limit width=1}
Cho câu tự kiểm tra. Năm số đọc của mỗi mẫu trong ba mẫu, tính ra nồng độ. Vạch dưới là giới hạn phát hiện, vạch trên là giới hạn báo cáo. Các con số là tự nghĩ ra.
:::
