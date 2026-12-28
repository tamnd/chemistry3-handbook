---
title: Dữ liệu, con người và từ đây đi tiếp
source: content/P6-statistical-thermodynamics/99-back/05-p6-credits.md
source_hash: 145b9f50
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Mọi hình trong tập này do các chương trình của cuốn sách vẽ, và mỗi chương trình nằm trong thư mục `figs/P6`. Một áp kế, một hạt cườm hay một bàn tay là hình vẽ. Một đường cong là do tính ra hoặc cho thấy những con số đo được, và chú thích của nó nói là loại nào. Hình nào có phần của ngẫu nhiên thì chương trình bắt đầu từ một con số cố định, nên bản in nào cũng có cùng một hình. Các chương trình có giấy phép MIT.

Phần chữ của sách có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Dữ liệu {#sec:p6-data}

Mỗi bộ dữ liệu nằm trong `data/P6`, kèm một chương trình nhỏ để lấy hoặc tạo ra nó, giấy phép mà chúng tôi đã đọc, và một ghi chú về các lỗi của nó.

| Thư mục | Có gì bên trong | Nguồn |
| ---------------- | -------------------------------------- | ---------------- |
| `argon-second-virial` | argon lệch khỏi định luật chất khí thế nào, chín giá trị | [@linstrom2026] |
| `carbon-dioxide-heats-1952` | nhiệt dung của một chất khí có dao động | [@masi1952] |
| `co-line-strengths` | các vạch của carbon monoxide đang quay | [@jplco2026] |
| `counted-liquids` | những cái que và cái đĩa, do một chương trình xếp chỗ | phép đếm của chúng tôi |
| `diamond-weber-1907` | mười hai nhiệt dung của kim cương | [@einstein1907] |
| `heats-of-solids` | mười một chất rắn, từ lạnh đến nóng | [@janaf1998; @nsrds1968] |
| `hydrogen-1948` | các điểm của ba loại hydrogen, đọc từ hai hình vẽ | [@woolley1948] |
| `ice-counts` | số cách của những tấm nước đá nhỏ | phép đếm của chúng tôi |
| `liquid-argon-85k` | các lớp quanh một nguyên tử trong một chất lỏng lạnh | [@sullivan2025] |
| `mercury-1951` | nhiệt dung và nhiệt của thuỷ ngân, rắn và lỏng | [@douglas1951] |
| `oxygen-heats-1947` | nhiệt dung của một chất khí ở sáu nhiệt độ | [@wacker1947] |
| `rna-pulls-2005` | công để kéo một sợi mở ra | [@collin2005] |
| `small-grids` | mọi cách của những tấm nhỏ gồm các ô vuông | phép đếm của chúng tôi |
| `water-oo-2019` | các lớp quanh một phân tử nước | [@benmorewater2019] |

Vài bộ đến từ các tập khác: những chớp sáng năm 1910 từ F1, các hạt của Perrin từ P1, các hằng số của những phân tử nhỏ từ Q1, và các bình cầu của Bodenstein từ P4. Hai con đường đến hơi nước dùng bảng số về nước đá và nước của P2, còn Chương 13 dùng các hằng số của khí thực từ P3.

Một chương trình đã đọc phần lớn các con số cũ từ ảnh quét của trang giấy. Chúng được nhập hai lần và một chương trình so hai lần ấy với nhau, nhưng chưa có người nào đối chiếu chúng với bài báo. Nếu bạn thích các bảng số cũ, đây là một cách tốt để giúp chúng tôi.

Chúng tôi mang ơn những người đã cho in mọi số đọc của mình, kể cả những số không khớp. Nhiều bài thực hành của cuốn sách này sống nhờ một dòng như thế.

## Con người {#sec:p6-people}

Đây không phải là một phần lịch sử. Bảng này nói bạn đã gặp ý tưởng của ai, và ở đâu.

| Ai | Việc gì | Đọc ở |
| ------------------- | -------------------------------------- | -------------- |
| Ludwig Boltzmann, 1877 | chia bảy gói cho bảy phân tử rồi đếm | @sec:the-fair-game |
| Max Planck | viết $S = k\ln W$ ở dạng mà chúng ta biết | @sec:the-logarithm-of-a-huge-number |
| J. Willard Gibbs, 1902 | đặt ra từ *chính tắc* | @sec:many-molecules-and-a-pressure |
| Otto Sackur và Hugo Tetrode, 1912 | entropy của một chất khí từ khối lượng nguyên tử của nó | @sec:the-entropy-of-a-gas |
| Alexis Petit và Pierre Dulong, 1819 | một nhiệt dung cho nhiều chất rắn | @sec:three-times-r |
| Albert Einstein, 1907 | một bậc năng lượng cho kim cương | @sec:one-number-for-diamond |
| Peter Debye, 1912 | chất rắn như một cái hộp đầy các nốt | @sec:a-crystal-that-sounds |
| Jean Perrin, khoảng 1910 | những hạt cư xử như phân tử | @lab:bol-grains-that-weigh |
| David Dennison, 1927 | hai loại hydrogen không chuyển thành nhau | @sec:one-to-three |
| Linus Pauling, 1935 | phép đếm cho nước đá | @sec:a-short-count |
| Elliott Lieb, 1967 | phép đếm chính xác cho nước đá phẳng | @sec:count-every-way |
| Lars Onsager, 1944 | tấm láng giềng, không cần ước đoán | @sec:a-change-at-one-temperature |
| Christopher Jarzynski, 1997 | một năng lượng tự do từ nhiều lần thử vội vàng | @sec:work-that-differs |
| Max Bodenstein, 1899 | hydrogen iodide trong các bình cầu hàn kín, hàng tuần liền | @sec:nine-constants-of-1899 |
| Henry Eyring, 1935 | một tốc độ từ các trạng thái ở trên đỉnh | @sec:the-top-as-a-place |

## Từ đây đi tiếp

Không phải tập nào ở sau các cánh cửa này cũng đã được viết. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã xong.

- *Một chương trình tìm ra các mức bằng cách nào?* Tập Q2 tính các mức, rồi dùng đến các Chương 4, 5, 7 và 14 của bạn.
- *Nếu đám đông quá lớn, không đếm được thì sao?* Tập Q5 để máy tính đi dạo qua các cách của nó.
- *Một đám đông gồm những chuỗi dài làm gì?* Tập M4 có cao su, gel và các chất nóng chảy.
- *Các phân tử gặp nhau từng đôi một thế nào?* Tập P14 nhìn vào từng cuộc va chạm riêng lẻ.
- *Ở một bề mặt thì có chuyện gì?* Tập P8 lấp các chỗ của Chương 13 bằng các khí thực.

Hoặc hãy ở lại bên bàn. Lấy mười mảnh giấy vuông, đặt một quy tắc cho chúng, và đếm mọi cách của chúng trước khi dùng một công thức. Nếu phép đếm và công thức không khớp nhau, bạn đã tìm thấy một điều gì đó. Đó hoặc là một chỗ sơ ý, hoặc là một khởi đầu.
