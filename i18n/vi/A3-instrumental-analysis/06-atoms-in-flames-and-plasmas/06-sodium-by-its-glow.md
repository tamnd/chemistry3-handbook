---
title: "title: Đo natri bằng ánh sáng của nó"
source: content/A3-instrumental-analysis/06-atoms-in-flames-and-plasmas/06-sodium-by-its-glow.md
source_hash: 93eddcdc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chỉ dành cho phòng thí nghiệm có người được đào tạo.** Trang này kể người ta thấy gì khi một phòng thí nghiệm đo natri (sodium) trong nước máy bằng ánh sáng của một ngọn lửa. Trang bỏ qua các bước làm, các lượng và các cài đặt, nên không đủ để làm công việc ấy. Chưa có ai làm bài thực hành này cho cuốn sách. Các số đọc do chúng tôi đặt ra. Hướng dẫn làm việc và kế hoạch an toàn là của phòng thí nghiệm.

::: lab lab:flm-sodium-in-water (Natri trong nước máy, đo bằng ánh sáng của nó) {kind=supervised data=invented-glow-readings}
**Bài này cho thấy gì.** Màu vàng của @fig:flm-three-views trở thành một con số, và con số ấy cần một đường cong chứ không phải một đường thẳng.

**Ai làm.** Nhân viên được đào tạo của phòng thí nghiệm. Khách và học sinh đứng xem ở ngoài vạch, có một người làm việc ở đó đứng cạnh.

::: safety {ghs=GHS02,GHS04}
- **Nguy hiểm:** ngọn lửa cháy sau một tấm chắn, và phần đỉnh của nó còn nóng rất lâu sau khi tắt. Không ai với tay qua phía trên ngọn lửa, và tóc xoã cùng tay áo rộng phải tránh xa nó.
- **Nguy hiểm:** khí này cháy được, và một chỗ rò có thể làm cả phòng đầy hỗn hợp nổ. Nếu có người ngửi thấy mùi khí, không ai chạm vào công tắc nào. Tất cả rời khỏi phòng, và nhân viên làm theo kế hoạch của họ.
- **Nguy hiểm:** các bình khí có áp suất cao. Một cái bình bị gãy van có thể bay đi với lực rất lớn, làm người bị thương hoặc thiệt mạng [@wikipediagascylinder2026]. Bình được xích vào tường, và khách không chạm vào.
- **Mang:** kính bảo hộ suốt thời gian ở đó, kể cả người chỉ đứng xem.
- **Khi khẩn cấp:** làm mát vết bỏng bằng nước mát đang chảy trong 20 phút [@nhsburns2026], và nhân viên gọi người giúp. Số điện thoại cấp cứu dán cạnh máy điện thoại.
- **Vứt bỏ và dọn dẹp:** phần nước chảy ra ở ống thoát của máy đi vào một thùng chứa của phòng thí nghiệm.
:::

**Người ta thấy gì.** @fig:flm-page-sodium vẽ cái máy nhìn từ xa. Ngọn lửa nhỏ, xanh lam và gần như không sáng. Một cái ống mảnh nhúng vào một cốc nước. Khi trong cốc là nước sạch, ngọn lửa hầu như không đổi. Khi trong cốc là nước máy, ngọn lửa ngả vàng trong vòng một hai giây, và vàng mãi chừng nào ống còn ở trong cốc. Khi ống trở lại cốc nước sạch, màu vàng nhạt dần rồi hết.

::: figure fig:flm-page-sodium {fig=a3-06-page-sodium-by-its-glow width=1}
Cái máy, nhìn từ chỗ của khách, với các biển báo "dễ cháy" và "khí có áp suất cao". Hình vẽ không ghi kích thước.
:::

**Làm gì với các con số.** Sáu dung dịch chuẩn và một mẫu nước máy đã đi qua ngọn lửa. Các con số do chúng tôi đặt ra.

| Natri, mg/L | 0 | 5 | 10 | 20 | 40 | 80 | nước máy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số đọc | 3 | 58 | 106 | 183 | 291 | 414 | 150 |

1. Vẽ các điểm lên giấy kẻ ô, và vẽ một đường cong trơn đi qua chúng.
2. Đọc lượng natri của nước máy từ đường cong của bạn.
3. Có người chỉ dùng các dung dịch chuẩn 0 và 5 cùng một đường thẳng. Người ấy được bao nhiêu?
4. Dung dịch chuẩn "0" không có natri, vậy mà số đọc là 3. Số ấy có thể từ đâu ra? Nêu hai thứ.
5. Phòng thí nghiệm trộn nước máy với một phần nước sạch bằng nó. Bạn dự đoán số đọc nào?
:::

## So sánh {#sec:flm-lab-numbers}

*Đường cong.* Nó cong xuống. Từ 0 đến 5 mg/L, số đọc tăng 11 cho mỗi miligam, còn từ 40 đến 80 thì tăng 3. Đây là phần ánh sáng bị nuốt của @def:flm-self-absorption.

*Nước máy.* Số đọc 150 nằm giữa 106 và 183. Một đoạn thẳng nối hai điểm này cho $10 + 10 \times 44/77 = 15{,}7$ mg/L. Một đường cong trơn cho ít hơn một chút, chừng 15,4 mg/L, vì nó đi cao hơn đoạn thẳng.

*Đường thẳng* đi qua hai điểm đầu cho $(150 - 3)/11 = 13{,}4$ mg/L. Như thế thấp hơn 13 phần trăm, mà trong phép tính không có gì trông sai cả.

*Mẫu trắng.* Nước, cái cốc, ngón tay người làm và bụi trong phòng đều có thể mang natri đến. Chính ngọn lửa cũng phát ra một ánh sáng yếu ở đúng chỗ ấy. Mẫu trắng ở đây không phải là làm cho có. Natri có ở khắp nơi.

*Nửa này nửa kia.* Hỗn hợp có 7,7 mg/L. Ở chỗ này đường cong cho chừng 85 chứ không phải 75. Nếu bạn thấy 85 thì đường cong được xác nhận.

## Thay đổi một điều {#sec:flm-lab-change}

Giả sử giữa lúc đo các dung dịch chuẩn và lúc đo nước máy, ngọn lửa nóng thêm 10 K. Theo @ex:flm-ten-degrees, ánh sáng tăng 4 phần trăm. Số đọc 150 thành 156, và kết quả thành 16,2 mg/L thay cho 15,4. Vì vậy cứ sau vài mẫu, phòng thí nghiệm lại đo một dung dịch chuẩn. Nếu số đọc của nó đã xê dịch thì những mẫu ở giữa được đo lại.
