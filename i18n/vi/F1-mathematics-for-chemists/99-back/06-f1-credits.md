---
title: Hình ảnh, dữ liệu và từ đây đi tiếp
source: content/F1-mathematics-for-chemists/99-back/06-f1-credits.md
source_hash: ba1e2ae1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Tập này không có ảnh chụp. Mọi hình đều do các chương trình của chính cuốn sách vẽ ra, và mỗi chương trình nằm trong thư mục `figs/F1` của kho mã nguồn. Đường cong trong hình thì tính từ công thức của bài viết, còn điểm là một số đo trong một bảng có tên. Cái cốc, bàn tay hay ống nghiệm là hình vẽ. Các chương trình có giấy phép MIT, và bạn được sửa chúng.

Phần chữ của sách có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này. Các loại giấy để chép lại ở @sec:f1-papers thì dành cho tất cả mọi người.

## Dữ liệu

Các bài thực hành và nhiều hình dùng số đo của người khác. Mỗi bộ số liệu nằm trong thư mục `data`, kèm một chương trình nhỏ để lấy hoặc kiểm tra nó, và một ghi chú về các sai số của nó. Chưa có người nào so các bảng của những bài báo cũ với trang in.

| Thư mục | Có gì bên trong | Nguồn |
| ------------------------ | ---------------------------------- | ------------ |
| `F1/cod-1538173-ice` | tệp tinh thể của nước đá thường | [@goto1990] |
| `F1/ethanol-hum` | một tín hiệu của ethanol do chương trình tính ra, không phải đo được | từ các độ chuyển dịch ở Chương 10 |
| `F1/nist-water` | khối lượng riêng của nước, do NIST tính từ một phương trình khớp với các số đo | [@nistfluid2026] |
| `F1/rutherford-1900` | dòng điện qua không khí bên cạnh một khí phóng xạ; đọc trong một bản in lại | [@rutherford1900] |
| `F1/rutherford-1905` | hoạt độ của một thanh sau khi nằm lâu và nằm ít lâu trong khí ấy | [@rutherford1905] |
| `F1/rutherford-geiger-1910` | số hạt alpha đếm được trong 2608 khoảng thời gian | [@rutherford1910] |
| `F1/water-diffusion` | các phân tử đi trong nước nhanh đến đâu, từ một tập hợp các bảng làm về sau | [@dietrich2018] |
| `F1/wilhelmy-1850` | góc quay của một dung dịch đường có acid; đọc trong một bản dịch | [@wilhelmy1850] |
| `P1/pachucki-2010` | năng lượng của hai nguyên tử hydrogen theo khoảng cách giữa chúng, tính ra chứ không phải đo được | [@pachucki2010] |
| `P2/daniels-johnston-1921` | dinitrogen pentoxide phân huỷ thế nào, đọc từ áp suất của nó | [@daniels1921] |
| `P2/iapws-ice-water` | các tính chất của nước và nước đá | [@iapws2009] |
| `P2/scripps-o2-mlo` | carbon dioxide trong không khí ở Mauna Loa | [@scripps2026] |

Các chu kì bán rã ở Chương 2, 4 và 7 là những giá trị đã được thẩm định, lấy từ cùng một bộ sưu tập [@lnhb].

Chúng tôi mang ơn những người này. Một ngày năm 1850, Ludwig Wilhelmy theo dõi một dung dịch đường từ tám giờ sáng đến sáu rưỡi chiều, và hai mươi số đọc của ông cho chúng ta Chương 4 cùng một phần của Chương 7. Cô Brooks, như cuốn sách năm 1905 gọi bà, theo dõi thanh đồng thau sau khi nó nằm ít lâu trong khí. Cả hai đều không có máy tính bỏ túi với phím $\ln$. Bạn thì có, nên chỉ một buổi tối là bạn đi hết được các con số của họ.

## Từ ngữ

Cuối mỗi chương có phần ghi chú riêng, ở đó mỗi khẳng định hay mỗi câu chuyện có nguồn của nó, và có danh sách các tài liệu mà chương ấy dẫn ra.

## Từ đây đi tiếp

Bạn từ hoá học mà đến đây, và con đường dẫn trở về đó. Không phải căn phòng nào sau những cánh cửa này cũng đã viết xong. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã xong.

- *Phản ứng có xảy ra không, và đi xa đến đâu?* Tập P3, Nhiệt động lực học hoá học, sống nhờ Chương 5 và 6: những diện tích phụ thuộc vào đường đi, và những độ dốc khi giữ yên một thứ.
- *Nhanh đến đâu?* Tập P4, Động hoá học, bắt đầu ở chỗ Chương 7 dừng lại.
- *Phổ này nói gì?* Tập P5, Phổ học phân tử, cần Chương 9 và 10.
- *Rốt cuộc thì liên kết là gì?* Tập Q1, Hoá học lượng tử, cần các Chương 8 đến 10.
- *Con số của tôi chắc đến đâu?* Tập F3, Đo lường và thống kê cho người học hoá, đi tiếp từ Chương 11.
- *Máy tính làm việc này thay tôi được không?* Được, và Tập F5, Lập trình và dữ liệu cho người học hoá, chỉ cách để bạn vẫn là người cầm lái.
- *Làm một tấn chất ấy thì làm thế nào?* Tập T1, Nguyên lí kĩ thuật hoá học, dùng gần hết cuốn sách này.

Và nếu bạn phát hiện ra, trái với mọi điều người ta từng nói với bạn, rằng bạn thích toán vì chính toán: Math 3.0 là cả một bộ sách. Tập N1 của bộ ấy bắt đầu ở chỗ Chương 4 bắt đầu, và nó không dừng lại.
