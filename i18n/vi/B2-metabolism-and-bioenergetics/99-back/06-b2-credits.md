---
title: Hình ảnh, dữ liệu và từ đây đi tiếp
source: content/B2-metabolism-and-bioenergetics/99-back/06-b2-credits.md
source_hash: 406ac5b3
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Tập này không có ảnh chụp nào. Các chương trình của cuốn sách vẽ mọi hình, và mỗi chương trình nằm trong thư mục `figs/B2` của kho mã nguồn. Nhiều hình vẽ một ý: cái khay, cầu thang hay cái bồn không phải là phân tử. Hình của ATP, của một chất mang trong túi của nó hay của cái vành đang quay thì khác. Ở đó các nguyên tử đứng đúng chỗ mà một phép đo đã đặt chúng, và chú thích ghi tên của tệp. Các chương trình có giấy phép MIT, và bạn được sửa chúng.

Phần chữ của sách có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Các cấu trúc {#sec:b2-table-structures}

Các tệp của Protein Data Bank có giấy phép CC0 1.0, nên ai cũng được dùng chúng cho mọi việc. Dù vậy, những người đã đo chúng vẫn có quyền được nêu tên. Cuốn sách lấy các nguyên tử ra khỏi tệp, và có những bộ được xoay và dời nguyên cả khối. Việc ấy không đổi khoảng cách nào, và không biến phân tử thành ảnh trong gương của nó.

| Tệp | Nó cho thấy gì | Chương | Nguồn |
| ------- | -------------------------------------------- | ------- | ---------------------------- |
| 4DH3 | ATP với hai ion magnesium | 3 | [@kovalevsky2012] |
| 1I10 | NADH trong túi của một enzyme | 4 | [@read2001ldh] |
| 1CTS, 2CTS | enzyme làm ra citrate, lúc mở và lúc đóng | 7 | [@pdb1cts; @pdb2cts] |
| 6ZK9 | cái bơm thứ nhất của chuỗi | 10 | [@kampjut2020] |
| 1HRC | cytochrome *c* | 10 | [@bushnell1990] |
| 1V54 | chỗ mà oxygen trở thành nước | 10 | [@tsukihara2003] |
| 5ARA | cả bánh xe, vành và cái đầu | 11 | [@zhou2015] |
| 2XND | cái vành tám răng | 11 | [@watt2010] |
| 4PFK | một cái cổng có hai loại chỗ | 13 | [@evans1981] |
| 4OGA | insulin trên một mảnh thụ thể của nó | 14 | [@pdb4oga] |

## Dữ liệu

Mỗi bộ nằm trong `data/B2`, kèm một chương trình nhỏ để lấy hoặc kiểm tra nó, giấy phép mà chúng tôi đã đọc, và một ghi chú về các lỗi của nó. Không bộ nào là của một người mà người đọc có thể tìm ra.

| Thư mục | Có gì bên trong | Nguồn |
| ------------------------ | ------------------------------------ | -------------------- |
| `atp-in-a-crystal` | các nguyên tử của ATP và hai ion magnesium | [@kovalevsky2012] |
| `chain-in-space` | các cụm và các haem của ba protein trong chuỗi | [@kampjut2020; @bushnell1990; @tsukihara2003] |
| `citrate-synthase` | enzyme làm ra citrate, có khách và không có khách | [@pdb1cts; @pdb2cts] |
| `fatty-acids-burned` | nhiệt cháy của các acid béo | [@nistfattyacids2026] |
| `glucose-days` | glucose của hai người tình nguyện trong hai ngày | [@hall2018] |
| `half-reactions` | các cặp của cái thang và thế của chúng | [@wikipediahalfreactions2026; @wikipediacytochromec2026; @sarewicz2021] |
| `heats-of-fuels` | nhiệt cháy của sáu chất | [@nistglucose2026; @nistpalmitic2026; @nistethanol2026; @nistalanine2026; @nistglycine2026; @nisturea2026] |
| `insulin-on-its-receptor` | mỗi amino acid của insulin một điểm, và chỗ ngồi của nó | [@pdb4oga] |
| `liver-start-values` | các lượng chất mà một mô hình của lá gan bắt đầu từ đó | [@konig2012] |
| `man-in-the-box` | nhiệt và khí của một người trong căn phòng kín | [@atwaterbenedict1903] |
| `nadh-in-its-pocket` | NADH và các nguyên tử quanh nó | [@read2001ldh] |
| `nitrogen-of-animals` | sáu con vật thải nitơ ra dưới dạng nào | [@wood2017tambaqui; @kajimura2004; @lee2007turtle; @bristow1992; @robin1987; @krogdahl1981] |
| `old-observations` | những gì người ta đã thấy trước khi cái vòng khép lại | [@krebs1953] |
| `oxygen-and-atp` | oxygen dùng đi và ATP làm ra ở ti thể của cóc | [@roussel2020] |
| `phosphates` | năng lượng Gibbs của các chất có phosphate | [@bettendorff2026] |
| `phosphofructokinase-two-places` | một enzyme với khách của nó ở hai chỗ | [@evans1981] |
| `photons-and-carbon` | ánh sáng và sự lớn lên của rau xà lách dưới bốn loại đèn | [@zhen2020] |
| `red-cell-steps` | mười bước trong một hồng cầu | [@wikipediaglycolysis2026] |
| `three-cells` | ATP, ADP và phosphate trong ba tế bào | [@bennett2009; @wikipediaglycolysis2026] |
| `wheel-in-space` | cái vành, cái trục và cái đầu | [@zhou2015; @watt2010] |

Có những con số không phải là số đo, và trang của chúng ghi rõ như thế. Đường cong trong `invented-pulse` và các khối lượng trong `three-fermentations` là do chúng tôi tự đặt ra. Tế bào thứ ba trong `three-cells` cũng vậy.

Chúng tôi mang ơn những con người này. Francis Benedict và Wilbur Atwater cho in nhiệt và khí của từng ngày, nên ở Chương 1 chính bạn khoá sổ được cho một người của năm 1903. Shuyang Zhen và Bruce Bugbee đếm từng photon trên những cây xà lách của họ. Còn Damien Roussel và Yann Voituron cho in oxygen và ATP của các ti thể cạnh nhau, nên ở Chương 11 chính bạn chia được số này cho số kia.

## Từ ngữ

Mỗi chương kết thúc bằng phần ghi chú riêng, nơi các khẳng định và câu chuyện có nguồn của chúng, và bằng danh sách những tài liệu mà chương ấy trích dẫn. Nhiều con số đến từ các bài viết tổng quát, và chúng tôi không mở từng bài báo đứng sau chúng. Chỗ nào chúng tôi chỉ đọc phần tóm tắt của một bài báo, phần ghi chú hoặc bản ghi của tài liệu ấy nói rõ. Khung nào nêu một ý nghĩ sai thì ghi tên nghiên cứu với sinh viên đứng sau nó, hoặc nói rằng chúng tôi không biết nghiên cứu nào như vậy.

## Từ đây đi tiếp

Không phải tập nào ở sau các cánh cửa này cũng đã được viết. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã xong.

- *Một enzyme làm một bước nhanh đến thế bằng cách nào?* Tập B6 lấy từng enzyme của các con phố này ra, kèm cơ chế của chúng.
- *Chính bức tường làm việc gì?* Tập B10 nói về lipid và màng.
- *Insulin gửi tiếng gọi của nó vào tế bào thế nào?* Tập B13 đi theo các tín hiệu và hormone.
- *Cây và vi khuẩn làm được gì mà chúng ta không làm được?* Tập B14 có những con phố còn thiếu trên bản đồ của chúng ta.
- *Trong thức ăn có gì, và cơ thể cần gì ở đó?* Tập B15 bắt đầu bằng câu hỏi ấy.
- *Vì sao là sắt, đồng và manganese?* Tập I4 nhìn các kim loại trong chuỗi và trong chiếc lá.
- *Làm sao một electron nhảy xuyên qua một protein được?* Tập P20 có lí thuyết của cú nhảy ấy, và của proton đi cùng với nó.
- *Người ta có xây được một chiếc lá không?* Tập T22 nói về nhiên liệu từ ánh sáng mặt trời.
- *Làm sao thấy cùng lúc cả nghìn chất như thế?* Tập A12 đo chúng trong một giọt.
- *Và con phố đầu tiên trong số này từ đâu ra?* Tập X1 hỏi sự sống đã bắt đầu thế nào.

Hoặc cứ ở lại với giấy và bút chì. Hãy lấy một con phố trên bản đồ mà cả tháng nay bạn chưa đi qua, kẻ bốn cột của nó, và xem bạn còn khớp được cuốn sổ nào.
