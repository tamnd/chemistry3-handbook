---
title: Ghi chú
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/notes.md
source_hash: bc57fe50
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Định luật của cái thang đầu tiên có từ năm 1803. William Henry đo xem nước lấy vào bao nhiêu khí khi khí bị ép lên mặt nước, và thấy rằng áp suất gấp hai hay gấp ba thì lượng lấy vào cũng gấp hai hay gấp ba. Sander in chính câu của Henry ở đầu bộ sưu tập của mình [@sander2023]. Ngày nay bộ sưu tập có 46 434 giá trị cho 10 173 chất, lấy từ 995 bài báo. Nó tự gọi là một bài tổng quan sống, vì bản tiếp theo lúc nào cũng đang được viết. Khi dùng một con số trong đó, bạn đứng ở cuối một hàng người dài hơn hai trăm năm.
:::

::: note {for=history}
Đất giữ một phân tử bằng cách nào? Có thể nghĩ rằng phân tử bám vào *bề mặt* của hạt đất, như bụi bám trên cửa kính. Tấm kính chỉ có chừng ấy chỗ, và đến một lúc nào đó thì hết chỗ. Năm 1979, Chiou, Peters và Freed đưa ra một hình ảnh khác: các phân tử tan vào chất hữu cơ như tan vào một chất lỏng, nên có thể ước lượng con số của đất từ con số của một dung môi và nước [@chiou1979]. Nhờ đó một triệu thí nghiệm rút lại thành hai danh sách. Chúng tôi chỉ đọc phần tóm tắt của bài báo.
:::

::: note {for=history}
Bài báo năm 1966 về chim cánh cụt có ba tác giả: Sladen, Menzie và Reichel [@sladen1966]. Chúng tôi mở được tên bài, không mở được toàn văn. Vì vậy chúng tôi không nói họ đã tìm thấy bao nhiêu. Nghiên cứu năm 2008 dùng các tỉ số giữa DDT và DDE từ năm 1964, và nhờ vậy cho ta một phần những gì các mẫu cũ đã nói [@geisz2008].
:::

## Các con số của chúng tôi

- **Các hằng số Henry** lấy từ bộ sưu tập của Sander [@sander2023]. Với phần lớn các chất, bộ sưu tập có nhiều dòng. Chúng tôi lấy một dòng cho mỗi chất, và tập tin `data/E2/henry-constants` nói rõ là dòng nào.
- **Ở đây DDT có hai giá trị.** Trên cái thang, nó đứng ở $4{,}5\times 10^{-4}$, theo dòng của Cetin và cộng sự trong bộ sưu tập. Trong thế giới nhỏ, nó có $3{,}4\times 10^{-4}$, theo bản hồ sơ của ATSDR. Chúng tôi giữ cả hai, vì chỗ lệch giữa chúng cho thấy những con số như vậy vốn thế nào.
- **Các hệ số phân bố octanol-nước và các con số cho đất** được in trong bảy bản hồ sơ của ATSDR. Ở đó chúng được thu thập từ nhiều bài báo. Với propanone, giá trị cho đất là một ước tính.
- **Các chu kì bán huỷ của DDT.** Ở một chỗ, bản hồ sơ ghi 22 đến 365 ngày cho các nước nóng, ở một chỗ khác ghi 22 đến 327 ngày cho 13 nước. Chúng tôi lấy số thứ nhất, nằm ở chỗ mô tả nghiên cứu. Các chu kì bán huỷ là của DDT gộp với DDE và DDD, và là thời gian cho đến khi mất một nửa *đầu tiên*.
- **Thế giới nhỏ** là do chúng tôi nghĩ ra. Một kilômét không khí trộn đều, mười mét nước và 15 cm đất là những số tròn. Nếu lấy ba mét nước và năm xentimét đất thì các phần thay đổi, còn thứ tự giữ nguyên.
- **3900 km** là quãng đường từ 30° đến 65° nam dọc theo một kinh tuyến: 35 độ, mỗi độ 111 km.
- **0,5 mL nước trong một mét khối mây** là một số tròn của chúng tôi. Mây mỏng có ít hơn, mây dày có nhiều hơn.
- **Những gì đã bỏ qua:** bùn ở đáy nước, cây cỏ, cá, và các hạt bụi trong không khí. Một mô hình dùng để ra quyết định thì có chúng.

## Một câu hỏi còn mở

Ta biết cách xếp loại các phân tử, một khi đã có người đo chúng. Nhưng nước ngọt trên khắp thế giới chứa hàng nghìn hợp chất từ nhà máy và từ thiên nhiên, phần lớn ở nồng độ thấp. Một bài tổng quan năm 2006 đã nêu những gì còn thiếu [@schwarzenbach2006]. Một hỗn hợp nhiều chất gây ra điều gì, nếu từng chất loãng đến mức tự nó không gây ra gì? Với bao nhiêu chất trong số đó ta có đủ bốn hằng số? Máy tính ước lượng các hằng số ấy từ cấu trúc, và với những phân tử giống những phân tử trong bảng thì làm tốt. Một phân tử mang điện tích, hay có fluorine ở mọi phía, thì ít giống chúng. Khi đó ước lượng tốt đến đâu?

## Từ đây đi tiếp

Chương 3 cho thấy gốc tự do OH từ đâu ra, và Chương 5 dùng cái thang cho các chất khí trên đường phố. Ở Chương 11 cá ăn, rồi chim ăn cá, và ở đó bạn gặp những phân tử tồn tại lâu hơn DDT. Chương 12 cho nước chảy qua một vùng đất ô nhiễm và dùng hệ số của @sec:mvl-organic-carbon. P3 trả lời vì sao các tỉ số lại như thế. E7 tách đất ra từng phần, còn E1 dùng hệ số phân bố octanol-nước cho một viên thuốc.

## Cùng trao đổi

1. Người ta định làm ra một chất mới cho một mục đích tốt. $\log K_\mathrm{ow}$ của nó là 6, và trong nước nó tồn tại một năm. Bạn sẽ hỏi gì trước khi một nghìn tấn được làm ra?
2. Ở một nước có nhiều bệnh sốt rét, DDT bảo vệ người ta trong nhà, và một phần nhỏ ra đến biển. Ai nên quyết định, và phải biết những gì trước đó?
3. Các sông băng trả lại những gì ông bà ta đã phun. Bạn có kể được một thứ của hôm nay mà sáu mươi năm nữa sẽ có người tìm thấy trong băng không?

Và một điều để cho người khác xem. Hãy lấy một chai nước có ga đóng kín, còn một nửa. Hỏi một người bạn xem ở đâu có nhiều carbon dioxide hơn: trong một lít nước hay trong một lít khí. Hãy để bạn ấy đánh cược trước khi bạn nói con số.
