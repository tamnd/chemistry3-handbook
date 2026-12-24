---
title: Hình ảnh, dữ liệu và từ đây đi tiếp
source: content/P3-chemical-thermodynamics/99-back/05-p3-credits.md
source_hash: 0cdf74f7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Vài hình trong tập này là ảnh chụp hoặc tranh in cũ, và là tác phẩm của người khác. Mỗi hình có một trang trong thư mục `photos` của kho mã nguồn, ghi nguồn của nó và những gì chúng tôi đã sửa.

| Hình | Tác giả | Giấy phép | Ở đâu |
| --- | --- | --- | --- |
| Năm bức ảnh nước đá đang tan, 2007 | Moussa | phạm vi công cộng | Chương 4, trang đầu |
| Sadi Carnot năm 17 tuổi, 1813 | một thợ khắc mà chúng tôi không biết tên, theo Louis-Léopold Boilly | phạm vi công cộng | @sec:one-carnot |
| Các bộ phận của một nhiệt lượng kế, 1915 | H. C. Dickinson, Bureau of Standards | phạm vi công cộng | @sec:tab-bucket |
| Một túi giữ ấm tay, mặt trước và mặt sau, 2005 | Suricata, Wikimedia Commons | CC BY-SA 3.0 | Chương 6, trang đầu |
| Một túi lạnh dùng ngay, 2019 | Donald Trung Quoc Don, Wikimedia Commons | CC BY-SA 4.0 | Chương 6, trang đầu |

Mọi hình khác do các chương trình của cuốn sách vẽ ra, và mỗi chương trình nằm trong thư mục `figs/P3`. Một cái chai, một động cơ hay một bàn tay là hình vẽ. Một đường cong thì được tính ra hoặc cho thấy các số đo, và chú thích của nó nói rõ là cái nào. Chỗ nào con số do chúng tôi tự đặt ra, chú thích cũng nói rõ. Các chương trình có giấy phép MIT, và bạn được sửa chúng.

Phần chữ của sách có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Dữ liệu

Các bài thực hành với dữ liệu, các đồ thị và các bảng dùng số đo của người khác. Mỗi bộ dữ liệu nằm trong `data/P3`, kèm một chương trình nhỏ để lấy hoặc kiểm tra nó, giấy phép mà chúng tôi đã đọc, và một ghi chú về các sai số của nó.

| Thư mục | Có gì bên trong | Nguồn |
| --- | --- | --- |
| `ammonia-mixture-1940` | thể tích của hỗn hợp dùng để tạo ammonia, dưới áp suất | [@kazarnovskiy1940] |
| `andrews-1869` | carbon dioxide ở trên thuỷ ngân, bị nén ở sáu nhiệt độ | [@andrews1869] |
| `benzoic-acid-1951` | nhiệt dung của một thứ bột, từ chỗ rất lạnh trở lên | [@furukawa1951] |
| `butadiene-1945` | nhiệt dung và sự nóng chảy của butadiene | [@scott1945] |
| `dickinson-1915` | nhiệt khi đốt benzoic acid, từng lần một | [@dickinson1915] |
| `ethanol-water-1913` | khối lượng riêng của 24 hỗn hợp | [@osborne1913] |
| `freezing-lowerings-1928` | một chất tan làm điểm đông đặc thấp xuống bao nhiêu | [@hall1928] |
| `gas-heats` | nhiệt dung của các chất khí ở nhiều nhiệt độ | [@janaf1998] |
| `gas-thermometer` | ba chất khí trong một bầu, và hai chất lỏng ấm lên; tính ra | [@nistfluid2026] |
| `joule-1850` | các quả nặng rơi và nước ấm lên | [@joule1850] |
| `joule-rubber-1859` | một dải cao su ấm lên khi bị kéo | [@joule1884] |
| `morse-1914` | áp suất thẩm thấu của nước đường | [@morse1914] |
| `oxides` | năng lượng Gibbs của các oxide từ 298 đến 1800 K | [@robie1995] |
| `real-gases` | thể tích của chín khí thực; tính ra | [@nistgas2026] |
| `steam-paths` | hơi nước đi hai con đường giữa hai trạng thái; tính ra | [@nistfluid2026] |
| `sulfur-1995` | lưu huỳnh, và graphite bên cạnh kim cương | [@robie1995] |
| `vapour-lines` | các đường của nước, carbon dioxide và những chất khác trên bản đồ các pha | [@nistvapour2026; @nistphase2026; @iapwsmelting2011] |
| `water-gas` | $K$ của phản ứng giữa carbon monoxide và hơi nước | [@wagman1945; @janaf1998] |
| `water-squeezed` | nước dưới áp suất cao; tính ra | [@nistfluid2026] |
| `zawidzki-1900` | áp suất của từng thành phần ở trên một hỗn hợp | [@zawidzki1900] |

"Tính ra" nghĩa là một trang của NIST đã tính các con số ấy từ một phương trình, và phương trình này được chỉnh cho khớp với số đo của nhiều phòng thí nghiệm. Các thư mục khác chứa số đo, hoặc những bảng mà tác giả lập ra từ số đo.

Phần trăm ammonia của năm 1923 nằm trong `data/P2/larson-dodge-1923`, vì Tập P2 cần chúng trước [@larson1923].

Chúng tôi mang ơn những con người này. Nhiều con số trong sách đến từ National Bureau of Standards, ngày nay là NIST. Ở đó người ta đã đốt đi đốt lại cùng một thứ bột, để mọi phòng thí nghiệm khác có thể dùng nó mà kiểm tra nhiệt lượng kế của mình. Harmon Morse và các cộng sự đã làm những cái bình bằng đất sét không bị nứt, và nửa Chương 11 dựa vào đó.

## Phần chữ

Mỗi chương kết thúc bằng phần ghi chú riêng, nơi các khẳng định và câu chuyện có nguồn của chúng, và bằng danh sách những tài liệu mà chương ấy trích dẫn. Các ý nghĩ sai trong những khung "Lỗi hay gặp" lấy từ các nghiên cứu với người học, nếu có nghiên cứu như thế. Khung nào không dựa vào nghiên cứu thì nói rõ điều đó.

## Từ đây đi tiếp

Đằng sau những cánh cửa này, chưa phải tập nào cũng viết xong. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã xong.

- *Các con số từ đâu ra?* Tập P6, Nhiệt động lực học thống kê, đếm các trạng thái của phân tử. Nó tìm ra một nhiệt dung, một hệ số virial và entropy của một chất khí mà không cần nhiệt lượng kế.
- *Mất bao lâu?* Tập P4, Động hoá học, bắt đầu ở chỗ chữ "có thể" của chúng ta kết thúc.
- *Còn ion và điện áp?* Tập P7, Điện hoá học, coi như bạn đã biết các mục cuối của Chương 7 và Chương 14.
- *Điều gì xảy ra với hai hay ba chất, hoặc với nước muối đặc?* Tập P18 có các tấm bản đồ cho hỗn hợp, còn Tập P11 có nhiệt động lực học của dung dịch, ra đến tận biển.
- *Một nhà máy làm ammonia như thế nào?* Tập T1 có cả nhà máy, với cái vòng mà Chương 13 chỉ mới mở ra.

Hoặc bạn hãy vào bếp. Đặt một cái nồi lên bếp, vẽ một ranh giới quanh nó, rồi hỏi cái gì đi qua ranh giới ấy. Nếu bạn nói được điều đó trong một câu, kèm một dấu, thì bạn đã có nửa đầu của cuốn sách này.
