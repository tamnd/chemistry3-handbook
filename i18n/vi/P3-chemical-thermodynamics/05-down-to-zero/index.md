---
title: Xuống đến số không
source: content/P3-chemical-thermodynamics/05-down-to-zero/index.md
source_hash: dd14d32d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:low-opening {fig=p3-05-opening-cryostat width=1}
Một cốc nhỏ tinh thể trắng treo trong ba lớp bình. Hydrogen lỏng giữ cho bên ngoài lạnh. Một sợi dây đưa nhiệt vào, một sợi dây báo nhiệt độ. Vẽ đơn giản lại theo [@giauque1949].
:::

Một cái bảng ghi rằng một mol benzoic acid có entropy 167,59 J/(mol K) ở 25 °C.

Có được con số ấy là chuyện lạ. Cân đọc ra khối lượng, nhiệt kế đọc ra nhiệt độ. Không dụng cụ nào trên đời đọc ra entropy. Mà cái bảng không nói entropy *thay đổi* 167,59. Nó nói tinh thể *có* chừng ấy, đúng đến chữ số cuối cùng.

Vậy người ta tìm ra nó bằng cách nào? @fig:low-opening cho thấy câu trả lời, và đó là một câu trả lời lạnh buốt. (Chất lỏng lạnh đến mức này chỉ dành cho người đã được huấn luyện, trong phòng thí nghiệm.) Ba nhà khoa học ở Washington làm lạnh 79 g bột trắng xuống 13 K, tức là chỉ cao hơn nhiệt độ thấp nhất có thể có 13 độ. Rồi họ làm nó ấm lên, mỗi lần vài độ, và đếm từng jun [@furukawa1951].

::: figure fig:low-three-views {fig=p3-05-three-views-cold-crystal width=1}
Ba góc nhìn về tinh thể lạnh. Với mắt thường, nó vẫn là thứ bột trắng như trước. Các phân tử của nó gần như không động đậy. Và entropy của nó gần như chẳng còn.
:::

Ở tập P2, bạn lấy entropy từ bảng và tin vào bảng. Ở đây bạn tự tay làm ra một dòng của bảng như thế, từ jun đầu tiên đến chữ số cuối cùng. Có ba thứ cản đường. Phép đo bắt đầu từ 13 K chứ không phải từ không. Tinh thể thì nóng chảy, chất lỏng thì sôi. Và có những tinh thể giữ lại một ít entropy cho riêng mình, khiến không bộ đốt nóng nào tìm ra được.

## Mục tiêu

Sau chương này bạn có thể:

- biến một bảng nhiệt dung thành một entropy;
- đi tiếp từ chỗ cái bảng bắt đầu, và nói xem ở đó còn giấu ít đến mức nào;
- nói định luật thứ ba khẳng định điều gì, và người ta kiểm tra nó ra sao;
- cộng thêm các bước nhảy ở chỗ một chất nóng chảy và sôi;
- giải thích phần entropy mà một tinh thể còn giữ ở không kelvin, và tính nó từ một phép đếm;
- tìm độ biến thiên entropy của một phản ứng, và để hiệu suất của một lò phân xử giữa hai giá trị.

## Bạn đã sẵn sàng chưa?

Bạn cần ba điều. Entropy là nhiệt chia cho nhiệt độ: điều này đến từ tập P2 (@eq:why-heat-over-t), và phép đếm $S = k_\mathrm{B}\ln W$ cũng vậy (@eq:why-boltzmann). Diện tích dưới một đường cong, cắt thành từng dải, thì đến từ tập F1.

1. Một khối kim loại ở 300 K. Nó nhận 600 J mà hầu như không ấm lên. Entropy của nó tăng bao nhiêu?
2. Một đường cong cao khoảng 0,5 trên một bề rộng 30. Diện tích của dải này là bao nhiêu?
3. $k_\mathrm{B}\ln W$ bằng bao nhiêu khi chỉ có một cách sắp xếp?
4. Mỗi phân tử trong một mol có thể nằm theo hai kiểu, và nó được chọn tự do. Entropy của những lựa chọn này là bao nhiêu?

Đáp án là: 2,00 J/K; 15; không; $R\ln 2 = 5{,}76$ J/(mol K).

## Dự đoán

Ở 25 °C, bạn cần 147 J để làm một mol benzoic acid ấm lên một kelvin. Ở 2 K thì bạn cần bao nhiêu: một nửa chừng ấy, một phần mười, hay chưa đến một phần nghìn? Hãy viết ra lựa chọn của bạn và một lí do. Câu trả lời ở @sec:low-near-zero.
