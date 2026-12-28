---
title: Đo một lượng vết
source: content/E2-environmental-chemistry/13-measuring-a-trace/index.md
source_hash: d2b8f5af
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:trc-opening {fig=e2-13-opening-not-detected width=1}
Bản báo cáo về một chai nước, với một dòng được khoanh tròn. Phòng thí nghiệm đã tìm chất ấy và không viết con số nào. Vậy trong nước không có gì sao? Bản báo cáo là tự nghĩ ra.
:::

Một chai nước được lắc đều rồi rót thành hai phần. Hai phần đi đến hai phòng thí nghiệm. Nơi thứ nhất báo 0,8 µg/L. Nơi thứ hai báo "dưới 1". Bạn đã trả tiền cho cả hai, và bây giờ bạn muốn biết ai làm sai.

Không ai sai cả. Cả hai đều làm tốt, và cả hai đều nói thật. Nơi thứ hai không nhìn được xuống thấp như nơi thứ nhất, và nó đã nói rõ điều đó. Rắc rối bắt đầu về sau, khi có người đưa cả hai bản báo cáo vào một bảng. Dòng đầu có một con số. Dòng thứ hai có một từ, mà bảng thì không thích từ. Thế là từ ấy thành số 0 (@fig:trc-opening).

Trong mười hai chương vừa rồi, bạn đã gặp những con số cho một phần triệu gam, trong không khí, trong nước, trong mỡ của một con chim. Chúng ta lấy chúng từ các bảng, như thể chúng tự mọc ra ở đó. Chương này hỏi một con số như thế được làm ra thế nào, và khi nào thì nên tin nó. Câu chuyện bắt đầu trước cả thiết bị, ở ngoài trời, với một cái chai không chứa gì.

Bây giờ hãy nhìn hai con số từ cùng một quốc gia.

::: figure fig:trc-look-here {fig=e2-13-look-here-first width=1}
Hãy nhìn vào đây trước. Người ta tìm một chất, PFOA, trong nước của cùng 4435 nhà máy nước ở Hoa Kỳ, hai lần. Vòng đầu tìm thấy nó ở 115 nhà máy, vòng thứ hai ở 785. Giữa hai lần, chuyện gì đã xảy ra trong nước? Đo được [@epaucmr2026].
:::

PFOA thuộc về một họ lớn gồm những chất có nhiều nguyên tử fluorine, và trong thiên nhiên hầu như không có gì phá được nó. Chương 11 nói về họ này. Ở đây nó chỉ là ví dụ cho một lượng vết, một thứ có mặt chừng vài phần tỉ. Một phần tỉ là $10^{-9}$. Lượng vết có gây hại không, và hại đến đâu, là câu hỏi của Chương 14. Trước hết bạn phải biết có bao nhiêu.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói mỗi loại mẫu trắng bắt được điều gì trên đường từ con sông đến màn hình;
- tính một giới hạn phát hiện, và phân biệt nó với một giới hạn báo cáo;
- đọc "không phát hiện" như một câu có chứa một con số;
- nói vì sao cái thìa và giờ lấy mẫu thường gây sai số lớn hơn thiết bị;
- xử lí một cách trung thực một danh sách có những giá trị dưới giới hạn, và đưa ra một khoảng thay cho một con số giả;
- nói một trăm cảm biến rẻ cùng nhau sửa được điều gì, và điều gì thì không;
- đọc một bản báo cáo từ trang cuối đến trang đầu.

## Bạn đã sẵn sàng chưa?

Bạn cần trung bình và độ lệch chuẩn (@def:sca-standard-deviation), mẫu trắng (@def:tru-blank) và giới hạn phát hiện (@def:cal-detection-limit). Từ tập này, bạn cần quen với những đơn vị rất nhỏ của nó: 1 µg là một phần triệu gam, và 1 ng là một phần tỉ gam.

1. Một lít nước nặng một kilôgam. Nếu nước có 1 µg/L một chất, thì trong mỗi gam nước có bao nhiêu gam chất ấy?
2. Một tín hiệu tăng 0,85 khi nước có thêm 1 µg/L. Tín hiệu tăng 0,17. Vậy có thêm bao nhiêu?
3. Bốn số đọc là 2, 4, 4 và 6. Trung bình của chúng là bao nhiêu? Độ lệch chuẩn của chúng gần 0,5, gần 1,6 hay gần 4?
4. Một cái cân ở cửa hàng chỉ 3 g khi không có gì nằm trên đó. Nếu bạn cân mười lần thì phần nào của sai số biến mất?

Đáp án là: $10^{-9}$ g; 0,2 µg/L; 4 và 1,6; không phải 3 g ấy.

## Dự đoán

Mười mẫu nước trở về từ một phòng thí nghiệm. Năm mẫu có số: 2,1; 3,4; 5,0; 1,2 và 7,9 µg/L. Năm mẫu kia ghi "dưới 1". Một người bạn gõ số 0 cho mỗi mẫu trong năm mẫu ấy, và một người bạn khác gõ số 1.

- Hai giá trị trung bình của họ cách nhau bao nhiêu?
- Ai trong hai người đúng?

Hãy viết cả hai câu trả lời ra. Rồi thêm một câu nữa. Bạn treo một trăm cảm biến rẻ thay cho một cái và lấy trung bình. Kết quả tốt lên bao nhiêu: mười lần, một trăm lần, hay chẳng tốt lên chút nào? Bạn sẽ tìm thấy câu trả lời thứ nhất ở @sec:trc-gaps và câu thứ hai ở @sec:trc-hundred.
