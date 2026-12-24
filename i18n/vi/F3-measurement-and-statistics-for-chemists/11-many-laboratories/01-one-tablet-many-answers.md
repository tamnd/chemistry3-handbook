---
title: Một viên thuốc, nhiều câu trả lời
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/01-one-tablet-many-answers.md
source_hash: 015532b2
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:man-iodine-by-laboratory cho thấy tất cả các kết quả. Mỗi phòng thí nghiệm có một hàng, và các hàng xếp theo thứ tự của trung bình.

::: figure fig:man-iodine-by-laboratory {fig=f3-11-iodine-by-laboratory width=1}
Iodine trong một loại bột, 30 kết quả từ 11 phòng thí nghiệm. Dải màu là giá trị chứng nhận của NIST với khoảng cho 95 phần trăm, 130,9 ± 6,5 mg/kg. Dữ liệu: [@phillips2016, Table 2 and page 6].
:::

Trước hết hãy nhìn một hàng. Các chấm đứng sát nhau, ở L118 thì sát đến mức chạm nhau. Rồi hãy nhìn từ hàng này sang hàng khác. Có những nhóm không hề gặp nhau. L115 và L118 đều lặp lại chính mình trong vòng 3 mg/kg, mà giữa kết quả cao nhất của phòng này và kết quả thấp nhất của phòng kia vẫn hở 14 mg/kg. L137 đứng xa tất cả.

Một cuộc thử như vậy có tên riêng.

::: definition def:man-trial (Thí nghiệm liên phòng) {lean="none: một từ chỉ một kế hoạch làm việc, không có gì để chứng minh"}
Trong một **thí nghiệm liên phòng**, nhiều phòng thí nghiệm đo cùng một đại lượng trong cùng một vật liệu. Không phòng nào biết kết quả của các phòng kia trước khi tất cả đã báo cáo.
:::

Có hai lí do để làm việc này. Nếu mọi phòng phải theo cùng một phương pháp đã viết sẵn, thí nghiệm thử phương pháp. Nếu mỗi phòng dùng cách của mình, như ở đây, nó thử các phòng thí nghiệm. Người đọc báo cáo cũng học được từ nó, và chương này dành cho việc ấy.

## Có đúng là cùng một thứ bột không? {#sec:man-same-powder}

Trước khi trách các phòng thí nghiệm, hãy hỏi về những cái chai. Nếu một chai có nhiều iodine hơn, thì phòng nhận chai ấy đo được cao là đúng. @fig:man-way-of-a-sample đi theo bột từ nơi làm ra nó đến bản báo cáo.

::: figure fig:man-way-of-a-sample {fig=f3-11-way-of-a-sample width=1}
Đường đi của một mẫu, từ một đống lớn đến nhiều báo cáo. Ở mũi tên nào cũng có thể có chuyện. Hai mũi tên đầu là việc của người gửi, và người gửi có thể thử chúng.
:::

Ai gửi mẫu thì phải lo cho các chai bằng nhau. Mọi viên đều lấy từ một mẻ lớn, và các chai được đổ đầy từ mẻ ấy. Rồi người ta bốc thăm lấy ra vài chai để phân tích. Với một giá trị chứng nhận, NIST thử ít nhất sáu mẫu và lấy hai phần từ cùng một gói, để độ không đảm bảo đã nêu chứa cả chỗ khác nhau giữa các gói [@phillips2016, page 4]. Với các viên của chúng ta, đó là 6,5 mg/kg. Vậy hai chai có thể lệch nhau vài mg/kg. Nhưng L118 và L137 cách nhau 63 mg/kg. Không phải tại bột. Chuyện xảy ra trong các phòng thí nghiệm.

## Mỗi phòng thí nghiệm mang theo điều gì {#sec:man-what-a-house-brings}

Từ phòng này sang phòng khác thì cái gì khác đi? Cái cân, các bình, đôi tay. Dung dịch có lượng iodine đã biết mà người ta đem máy ra so. Cách lấy iodine ra khỏi bột. Trong thí nghiệm này có phòng dùng acid nóng, có phòng dùng vi sóng, có phòng dùng một dung môi, và cuối đường là bốn loại máy [@phillips2016, page 7].

Iodine làm cho việc này khó. Trong acid, một phần của nó có thể biến thành hydrogen iodide, một chất khí, và ra khỏi bình. Nó có thể bám vào thành của một số bình. Và vết của mẫu này có thể ở lại trong máy rồi ra cùng với mẫu sau. Bản báo cáo nêu cả ba điều [@phillips2016, page 7].

Bây giờ hãy nghĩ đến một phòng thí nghiệm mà lần nào một phần mười iodine cũng bay đi cùng với acid. Cả ba kết quả của phòng này đều thấp hơn một phần mười, và chúng hợp nhau. Đó là cú đẩy chung cho mọi số đọc, trong @sec:sca-shared-push. Một phòng thí nghiệm không thấy được cú đẩy của chính mình. Khi đặt nhiều phòng cạnh nhau, bạn thấy những cú đẩy như thế lớn đến đâu. @fig:man-three-views có ý này trong ba hình.

::: figure fig:man-three-views {fig=f3-11-three-views-trial width=1}
Một thí nghiệm liên phòng theo ba cách nhìn. (a) Một loại bột vào nhiều chai. (b) Mỗi phòng có một đám đông riêng, và mỗi đám đông có điểm giữa riêng. Mọi kết quả đều là mô phỏng. (c) Bình phương của cả độ phân tán là tổng của hai bình phương. Phần sau sẽ suy ra điều này.
:::

Chuyện gì đã xảy ra ở L137? Phòng này cũng đo mẫu thứ hai của thí nghiệm, một loại thức ăn khô cho mèo. Nó tìm được 30,5 mg/kg, còn giá trị của NIST là 3,2.

::: example ex:man-l137 (Một hệ số, hay một khoảng lệch?)
Một lỗi đơn giản có giải thích được cả hai kết quả của L137 không?

*Một hệ số sai*, chẳng hạn khi pha loãng, nhân mọi kết quả với cùng một số. Ở các viên thuốc, kết quả gấp $204{,}3/130{,}9 = 1{,}56$ lần giá trị của NIST, còn ở thức ăn cho mèo gấp $30{,}5/3{,}23 = 9{,}4$ lần. Hai số này không bằng nhau.

*Một khoảng lệch*, chẳng hạn iodine từ một cái bình bẩn, thêm cùng một lượng vào mọi kết quả. Ở các viên thuốc, nó sẽ là $204{,}3 - 130{,}9 = 73$ mg/kg, và ở thức ăn cho mèo là $30{,}5 - 3{,}2 = 27$ mg/kg. Hai số này cũng không bằng nhau.

Vậy không phải điều này cũng không phải điều kia, hoặc là cả hai cùng lúc, hoặc là chuyện khác. Bản báo cáo không nêu lí do, và chúng tôi không biết. Nhưng hãy nhìn các lần lặp lại: 202, 204 và 207. Người ta đã cân ra ba phần, và nguyên nhân chưa biết ấy có trong cả ba.
:::

::: check chk:one-tablet-many-answers
1. Một nhà máy mỗi ngày gửi một mẫu đến phòng thí nghiệm của chính mình, trong một tháng. Đó có phải là thí nghiệm liên phòng không?
2. Một người gửi mẫu đổ đầy 40 chai từ một thùng lớn mà không trộn. Khi ấy thí nghiệm có thể cho thấy gì?
3. Trong một thí nghiệm mà mọi phòng dùng cùng một phương pháp đã viết sẵn, mười phòng tìm được ít hơn 12 phần trăm. Tất cả hợp nhau. Bạn kết luận gì?
4. L139 tìm được 101, 112 và 97 mg/kg trong các viên thuốc, và 2,8 mg/kg trong thức ăn cho mèo. NIST có 130,9 và 3,23. Một hệ số có giải thích được cả hai không, hay một khoảng lệch?
:::
