---
title: Nếu bạn đã học môn này một lần
source: content/Q1-quantum-chemistry/00-front/04-q1-if-you-had-it-once.md
source_hash: 990ba3db
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã thi đậu môn hoá học lượng tử. Có một trang đầy tiên đề. Có một chữ $\hat H$, và nó đứng ở cả hai vế của gần như mọi thứ. Bạn đã học thuộc các hàm của cái hộp, và bốn con số $n$, $\ell$, $m$ và $m_s$. Rồi có người hỏi bạn orbital *là* gì, và bạn chỉ có câu "vùng có nhiều khả năng tìm thấy electron".

Không phải chỉ có mình bạn. Hai trang này dành cho bạn.

## Người ta hay lạc ở đâu {#sec:q1-where-lost}

Đã có người nghiên cứu điều này. Trong các bài báo dưới đây, có bài chúng tôi chỉ đọc phần tóm tắt, và ghi chú của các chương cho biết đó là bài nào.

- **Các hành tinh vẫn ở trong đầu.** Sau một khoá hoá học lượng tử, một số trong 19 sinh viên vẫn kể với người phỏng vấn về những electron chạy trên đường tròn [@stefani2009]. @sec:col-how-long tính xem một hành tinh như thế sống được bao lâu.
- **Orbital là một cái hộp, và electron sống trong đó.** Ở miền bắc Hi Lạp, người ta hỏi 192 học sinh lớp cuối cấp orbital là gì. Câu trả lời của 102 em bị xếp là hiểu sai, và 38 câu trả lời khớp với khoa học [@zarkadis2024]. Orbital là một hàm (@sec:hat-count-states).
- **Hạt đi qua được bức tường thì mất năng lượng.** Khi hỏi thẳng, phần lớn sinh viên biết là không. Khi cũng điều ấy nấp trong một câu hỏi dài hơn, chỉ 58 % trong số 177 sinh viên trả lời đúng [@mckagan2008]. @sec:box-far-side vẽ đúng cái đường giúp được bạn.
- **Năng lượng thay đổi từ chỗ này sang chỗ kia.** Khoảng 15 % trong số 226 sinh viên gán cho electron những năng lượng khác nhau ở những phần khác nhau của một cái giếng [@zhu2012]. Electron có một năng lượng, và cái thay đổi là động năng (@sec:box-step).
- **Giá trị trung bình là một kết quả đo.** Mỗi lần đo cho một trong các mức, và không bao giờ cho giá trị trung bình (@sec:ope-one-energy). Cũng trong cuộc khảo sát ấy, 18 % không thấy rằng trung bình của nhiều lần đo và cái diện tích có toán tử là cùng một con số.
- **Mũi tên là electron.** Cả 36 sinh viên đều vẽ mũi tên thứ nhất hướng lên, và coi đó là quy tắc [@nugroho2023]. Mũi tên là một hướng do *bạn* chọn (@sec:spi-two-numbers).
- **Liên kết là một lò xo, đứt thì nhả năng lượng ra.** Một liên kết muốn đứt thì phải *tốn* năng lượng. @sec:ion-two-costs có bản tính toán cho liên kết nhỏ nhất.

Hãy nhìn lại danh sách ấy. Trong bảy điều, không điều nào là lỗi tính tích phân. Ở điều nào cũng có một từ đã được học cùng với công thức mà thiếu bức tranh của nó. Vì vậy sách này làm hai việc chậm hơn khoá học của bạn. Sách tính một trường hợp bằng con số trước khi có quy tắc. Và sách để bạn vẽ một nghiệm trước khi giải ra nó.

## Hàm sóng là gì {#sec:q1-what-a-function-is}

Đây là câu trả lời mà chưa ai cho bạn, nói trước một chút. Hàm sóng là một danh sách. Với mỗi vị trí, danh sách có một con số, và con số ấy có dấu hoặc, nói cho đúng hơn, có hướng. Hàm sóng không phải là một vật ở trong phòng. Hàm sóng là những gì bạn biết về electron trước khi nhìn, tất cả, trong một đường cong.

Bạn có thể hỏi danh sách ấy. Hãy bình phương các con số, và bạn có xác suất cho từng vị trí. Hãy xem đường cong uốn nhanh đến đâu, và bạn có động năng. Hãy so nó với một đường cong khác, và bạn có xác suất để một phép đo tìm thấy trạng thái kia. Mỗi câu hỏi như vậy là một diện tích, và bạn đếm được các ô vuông của nó.

Orbital là một danh sách như thế cho *một* electron. Một phân tử có mười electron không có mười danh sách. Nó có một danh sách dài, và mười orbital là một cách hay để viết danh sách ấy ra gần đúng. Nếu bạn chỉ giữ lại một dòng của cuốn sách này, hãy giữ dòng ấy. Chương 14 sẽ quay lại với điều này (@sec:mis-honest).

## Mười tuần, mỗi ngày nửa giờ {#sec:q1-ten-weeks}

Kế hoạch trong @fig:q1-week-plan đi con đường ngắn nhất qua những ý mà người ta hay đánh mất. Mỗi tuần có một câu hỏi và ba đến năm mục. Hôm nay bạn đọc một mục, với bút chì trong tay, và hôm sau trả lời các câu hỏi ở cuối mục ấy. Vào ngày cuối tuần, hãy trả lời câu hỏi của tuần mà không mở sách.

::: figure fig:q1-week-plan {fig=q1-00-week-plan width=1}
Kế hoạch cho mười tuần. Các con số ở giữa là số mục: 2.4 là mục thứ tư của Chương 2.
:::

Hãy bỏ qua mọi mục không có trong kế hoạch, và các bài tập hai sao và ba sao. Những trang về các ý nghĩ sai thì ngắn và hợp để đọc trên xe buýt. Trong tuần thứ mười, bạn làm một phần của cột mốc, hai vòng từ tấm thẻ. Sau đó, hãy đọc các chương khác tuỳ thích: phân tử đang rung, nguyên tử trong một trường, những cái vòng với sáu electron.

Thế còn các tiên đề? Bạn sẽ thấy năm tiên đề trên một trang ở cuối Chương 3 (@sec:ope-page). Đến lúc ấy bạn đã dùng qua cả năm, và không điều nào làm bạn bất ngờ nữa. Điều thứ sáu cần hai electron, nên dòng của nó để trống cho đến Chương 6.

Rồi hãy gấp sách lại và nhìn cái ghế của bạn. Giờ thì bạn nói được điều gì đang đỡ mình.
