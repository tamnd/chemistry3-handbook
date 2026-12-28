---
title: Ghi chú
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/notes.md
source_hash: 42504768
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Những chương trình nhỏ thuộc dự án này tính các đường phân bố, thời gian sống của các giọt nước và lượng nước mất của các cốc. Các hình có từng phân tử được mô phỏng với một hạt giống cố định, và hình có nói thế. Màng đứng yên 1 mm không khí và 0,1 mm nước, tấm nhựa, vũng nước và chất lỏng sôi ở 78 °C có những số tròn của riêng chúng tôi. Oxygen và ammonia trong không khí ở @fig:mfx-who-holds-back cũng vậy, với $D$ = 2,0 và 2,5 × 10⁻⁵ m²/s.

Những con số sau không phải của chúng tôi. $D$ của hơi nước trong không khí là giá trị từ một bài tổng quan năm 1972, bài này thu thập nhiều phép đo [@marreromason1972]. Chúng tôi đổi nó sang 20 °C theo quy tắc của chính bài ấy. Các áp suất hơi của nước được tính từ một tiêu chuẩn cho nước và hơi nước [@iapws2012]. Tỉ số của ba chất khí lấy từ một bộ sưu tập lớn các hằng số Henry [@sander2023]. Với mỗi chất khí, bộ này ghi nhiều giá trị, và chúng tôi lấy một trong những giá trị đo được. Hệ số của các chất khí trong nước có trong một bài viết phổ thông [@wikipediadiffusivity2026].

Giọt nước lạnh là một mô hình. Nó có một nhiệt độ duy nhất ở bên trong, và nhiệt chỉ đến với nó qua không khí đứng yên. Bức xạ và sợi chỉ hay chiếc lá giữ giọt nước còn mang thêm nhiệt đến. Vì thế giọt nước thật ấm hơn một chút và hết sớm hơn một chút.

Các điểm của những giọt lơ lửng được đọc từ hình của một bài báo mở [@niimura2019]. Một chương trình tìm tâm của từng dấu. Chưa có người nào so bảng của chúng tôi với các hình ấy. Trong hai hình của mình, bài báo gọi tên ethanol và methanol khác nhau. Chúng tôi theo hình có cả nhiệt độ của giọt ethanol.

## Những gì chúng tôi chưa mở

Chúng tôi biết bài báo của Fick qua nhan đề và qua một bài viết về lịch sử của nó [@fick1855]. Năm 1924, hai nhà hoá học viết về cách một chất khí được hấp thụ qua hai màng [@lewiswhitman1924]. Chúng tôi chỉ đọc nhan đề, và @thm:mfx-two-films là phép suy ra của riêng chúng tôi. Hai nghiên cứu về cách nghĩ của người học cũng vậy. Một bài nói về sinh viên, sự bay hơi và áp suất hơi [@canpolat2006]. Bài kia nói về giáo viên tương lai, sự bay hơi, sự ngưng tụ và sự sôi [@chang1999]. Chúng tôi không kể gì về những điều họ tìm ra.

## Đôi lời về từ ngữ

::: note {for=teachers}
Nhiều sách gọi trường hợp của @thm:mfx-stefan là "khuếch tán qua một chất khí tù đọng". Chữ của chúng tôi là "chất khí đứng yên", và @mis:mfx-net-zero nhắc rằng các phân tử của nó thì không đứng yên.

Nhiều sách định nghĩa một mật độ dòng thứ hai, tính so với tốc độ trung bình. Khi ấy định luật Fick chỉ có một số hạng, và dòng trôi nằm ở bước đổi từ mật độ dòng này sang mật độ dòng kia. Chúng tôi đếm ở một mặt đứng yên, vì người đọc có thể đứng ở đó. Hai cách cho cùng các con số.

Hằng số của định luật bình phương thường được viết bằng chữ $K$. Chúng tôi viết $b$, vì trong bộ sách này $K$ là hằng số cân bằng.

Có hai cách viết định luật Henry thành một tỉ số không có đơn vị, và tỉ số này là nghịch đảo của tỉ số kia. Tỉ số của chúng tôi có nước ở trên vạch. Nếu một bảng ghi tỉ số của oxygen là khoảng 30 thì bảng ấy có không khí ở trên vạch.
:::

## Chương này dẫn đến đâu

Chương 5 hỏi màng đứng yên dày bao nhiêu khi có gió, và sửa lại giọt nước lạnh cho không khí chuyển động. Chương 10 dựng một cái tháp quanh hai cái màng. Chương 11 sấy một chất rắn ướt, lúc đầu nó giống một giọt nước, về cuối nó giống một tấm nhựa. Cân bằng của không khí ẩm có ở Tập T1. Chất khí phản ứng trên đường đi qua màng thuộc về Tập T6.

## Các sách khác

Nếu bạn xem một cuốn sách khác, trước hết hãy xem sách ấy đếm ở mặt nào, rồi xem dấu của $u$. Phần lớn nhầm lẫn về dòng trôi là do trộn hai cách đếm. Với giọt nước, có sách viết định luật cho bán kính chứ không cho đường kính, và hằng số của họ nhỏ hơn bốn lần.

## Hãy trò chuyện

1. Giả sử một cái cây chỉ mở khí khổng vào ban đêm mát mẻ. Theo các con số ở @sec:mfx-more-boundary thì nó được lợi gì?
2. Hai người nấu bếp muốn nồi nước dùng cạn còn một nửa. Một người lấy nồi rộng, một người lấy nồi sâu. Ai xong trước, và vì sao đây không phải là màng đứng yên của cái cốc?
3. Một người bạn nói: "Nước trong cái bình sâu của tôi chẳng bao giờ khô, vậy chắc là nó bão hoà rồi." Phần nào đúng?

Và một việc để cho người khác xem. Hãy bày @lab:mfx-two-glasses cùng khung an toàn của nó, ở chỗ mà trẻ nhỏ và con vật không với tới. Trước lần cân thứ hai, để mỗi người ghi hệ số mình đoán lên một mảnh giấy.
