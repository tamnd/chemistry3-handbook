---
title: Độ đúng và độ chụm
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/index.md
source_hash: 2d0371b0
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây lại là khúc 5 của thanh kim loại ở Chương 3. Một nhà hoá học đã phân tích mười điểm trên khúc ấy. Khi mọi khúc khác cũng đã xong, vòng thứ hai bắt đầu, và điểm nào cũng được phân tích thêm một lần nữa. Tính bằng phần trăm magnesium [@youden1984, Table 6]:

| Điểm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Vòng thứ nhất | 0,069 | 0,071 | 0,068 | 0,071 | 0,066 | 0,068 | 0,071 | 0,069 | 0,070 | 0,068 |
| Vòng thứ hai | 0,066 | 0,062 | 0,066 | 0,066 | 0,065 | 0,066 | 0,067 | 0,067 | 0,065 | 0,068 |

Đọc dọc theo một hàng, bạn thấy độ phân tán đã quen. Bây giờ hãy đọc từng cột từ trên xuống. Ở chín điểm, kết quả thứ hai thấp hơn. Ở điểm thứ mười, hai kết quả bằng nhau, và không ở đâu nó cao hơn.

::: figure fig:tru-opening {fig=f3-04-opening width=1}
Cả 50 điểm, mỗi điểm với hai kết quả. Một đường nối dẫn từ kết quả thứ nhất đến kết quả thứ hai. Trong 38 cặp, kết quả thứ nhất cao hơn, trong 8 cặp là kết quả thứ hai, và trong 4 cặp chúng bằng nhau. Số liệu: [@youden1984, Table 6].
:::

@fig:tru-opening cho thấy khúc 5 không phải là chuyện lạ. Trong 50 đường nối, 38 đường đi xuống. Thế mà hai kết quả của một cặp đến từ cùng một điểm trên cùng một mẩu kim loại, và cùng một phương pháp cho ra cả hai. Bạn nói sao?

1. Đó là ngẫu nhiên. Có 50 cặp thì thế nào cũng có một bên thắng.
2. Kim loại đã mất bớt magnesium giữa hai vòng.
3. Có gì đó trong phép đo đã thay đổi, và không ai nhận ra.

Trong 100 kết quả, không kết quả nào trông sai khi đứng riêng, và vòng thứ hai cũng không có vẻ gì là làm dở. Các kết quả của nó phân tán 0,0030 phần trăm, của vòng thứ nhất là 0,0026. Nhưng trung bình của 50 kết quả đầu là 0,0689 phần trăm, còn của 50 kết quả sau là 0,0667.

Điều này làm hỏng đoạn kết của Chương 3. Ở đó ta đã viết 0,0678 phần trăm lên nhãn, và độ phân tán cho phép một độ không đảm bảo là 0,0003. Giờ thì hai nửa của cùng một công việc cách nhau 0,0022, gấp bảy lần con số ấy. Vậy ta đã muốn nói gì với 0,0003?

Một sai số như nhau trong mọi số đọc thì không để lại dấu vết nào trong độ phân tán. Trong chương này bạn học cách bắt sai số như thế phải lộ ra, và học xem sau đó nên làm gì với nó.

## Mục tiêu

Sau chương này bạn có thể:

- nói một loạt số đọc cho biết gì về độ chụm của chúng, và vì sao chúng không cho biết gì về độ đúng;
- tìm ra một sai số ẩn nhờ một giá trị đã biết, một mẫu trắng, một phương pháp thứ hai hay một thứ tự làm việc mới;
- đếm dấu, và nói xem một kết quả lệch hẳn về một phía có thể là ngẫu nhiên không;
- loại độ trôi đều ra khỏi một loạt lần cân;
- quyết định xem một sai số đã biết thì nên trừ đi, hay nên đưa vào độ không đảm bảo;
- nói một báo cáo đang cho độ phân tán nào: của một giờ, của nhiều ngày hay của nhiều phòng thí nghiệm.

## Bạn đã sẵn sàng chưa?

1. Tìm trung bình và độ lệch chuẩn của 10,1; 10,3 và 10,2 mL. Cách làm ở @sec:a-typical-distance.
2. Độ phân tán thay đổi ra sao khi bạn lấy trung bình của 25 số đọc? Điều này có ở @sec:the-mean-of-many.
3. Bạn muốn biết một loại phân bón có làm cây cải xoong mọc nhanh hơn không. Vì sao bạn cũng cần một chậu không bón?
4. Bạn tung ba đồng xu. Khả năng cả ba cùng hiện một mặt là bao nhiêu? Sơ đồ cây cho các lần tung có ở math3:S13, Chương 9.

Đáp án: trung bình là 10,2 mL và $s$ là 0,1 mL. Độ phân tán nhỏ đi năm lần. Không có chậu thứ hai thì bạn không phân biệt được cái gì do phân bón và cái gì đằng nào cũng xảy ra. Hai trong tám trường hợp có ba mặt giống nhau, nên là 1 trên 4.

## Dự đoán

Một người bạn đặt một đồng xu lên đĩa cân nhà bếp, dưới một tấm bìa, **sau khi** cân đã tự về số không. Bạn chỉ thấy tấm bìa. Người bạn quay màn hình đi, và chỉ quay lại cho bạn xem khi có vật nằm trên tấm bìa. Bạn không có quả cân chuẩn. Bạn chỉ có một quả táo và một cái cốc, và bạn không biết khối lượng của cả hai. Bạn có tìm được khối lượng đồng xu không? Hãy quyết định trước khi đọc tiếp. Câu trả lời ở @sec:how-to-find-a-bias.
