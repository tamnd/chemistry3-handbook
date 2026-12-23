---
title: Khối lượng của một phân tử
source: content/F3-measurement-and-statistics-for-chemists/06-combining/08-the-weight-of-one-molecule.md
source_hash: 41450353
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có chương trình bảng tính. Chưa có người nào làm thử trang này. Chúng tôi đã tính các con số ở phần "So sánh" bằng một chương trình.

## Câu hỏi

Để tìm khối lượng mol của carbon dioxide, bạn cộng một carbon với hai oxygen. Bạn đã làm thế nhiều lần, và được 44,01. Nhưng các nguyên tử carbon không phải đều có cùng khối lượng, và một mẫu lấy từ không khí có tỉ lệ pha trộn khác một mẫu lấy từ dầu mỏ. Vì vậy bảng của uỷ ban không cho carbon một nguyên tử khối duy nhất. Bảng cho một khoảng. Phân tử khối chưa chắc chắn đến đâu? Và hai oxygen được tính là hai nguyên nhân hay một?

Hãy viết câu trả lời cho câu hỏi cuối, kèm một lí do, trước khi mở bảng tính.

::: lab lab:prp-one-molecule (Khối lượng của một phân tử) {kind=data data=atomic-weight-intervals}

**Lấy các con số.** Gõ bốn khoảng vào một bảng tính. Đó là các nguyên tử khối chuẩn do uỷ ban của IUPAC công bố [@ciaaw2026], và tệp `extract/intervals.csv` của bộ dữ liệu `atomic-weight-intervals` cũng có chúng.

| Nguyên tố | từ | đến |
| ----------- | --------- | --------- |
| hydrogen | 1,00784 | 1,00811 |
| carbon | 12,0096 | 12,0116 |
| oxygen | 15,99903 | 15,99977 |
| chì | 206,14 | 207,94 |

Mỗi khoảng chứa những mẫu mà người ta gặp trong tự nhiên và ở cửa hàng. Ta coi mọi giá trị bên trong có khả năng như nhau. Đó là một phỏng đoán về các mẫu, không phải một phép đo.

**Phần một, tổng.**

1. **Điểm giữa và $u$.** Với mỗi nguyên tố, tính điểm giữa của khoảng, và độ không đảm bảo của nó bằng @eq:bud-flat. Nửa bề rộng là $a$.
2. **Carbon dioxide.** Tính phân tử khối của $\ce{CO2}$. Rồi tính độ không đảm bảo của nó theo hai cách. Trước hết với ba nguyên tử riêng rẽ: bình phương của một carbon và của hai oxygen. Rồi với hai nguyên nhân: bình phương của carbon, và bình phương của *hai lần* oxygen.
3. **Quyết định.** Cách nào trong hai cách hợp với một chai carbon dioxide? Hãy nghĩ xem oxygen của nó từ đâu đến.

**Phần hai, thêm hai phân tử.**

4. **Nước.** Làm như thế với $\ce{H2O}$. Bây giờ nguyên tố nào quyết định?
5. **Chì oxide.** Làm như thế với $\ce{PbO}$, một chất bột màu vàng và độc. Đừng tính dòng của oxygen trước khi bạn đã nhìn xem hai số lớn cỡ nào.
6. **Tính bằng phần trăm.** Viết cả ba độ không đảm bảo theo phần trăm của phân tử khối. Xếp các phân tử theo thứ tự.

**Phần ba, một đám đông.**

7. **Mười nghìn cái chai.** Ở một cột, cho bảng tính rút một carbon: `=12.0096+0.0020*RAND()`. Ở cột kế bên, rút *một* oxygen, `=15.99903+0.00074*RAND()`. Ở cột thứ ba, cộng carbon với hai lần oxygen này. Chép dòng ấy ra 10 000 lần. Tìm trung bình và độ lệch chuẩn của cột thứ ba. (Nếu bảng tính của bạn được đặt theo cách viết số của Việt Nam, hãy gõ dấu phẩy thập phân: 12,0096.)
8. **Cách kia.** Giờ hãy rút hai oxygen, mỗi cái có `RAND()` riêng. Độ lệch chuẩn thay đổi thế nào?
9. **Hình dạng.** Vẽ biểu đồ tần số của cả hai cột với 30 ngăn. Có cái nào là hình chuông không?

:::

## So sánh

Hãy tự làm trước đã.

- **Điểm giữa và $u$.** Hydrogen 1,007975 với 0,000078; carbon 12,0106 với 0,00058; oxygen 15,9994 với 0,00021; chì 207,04 với 0,52.
- **Carbon dioxide.** Phân tử khối là 44,0094. Với ba nguyên tử riêng rẽ, $u$ là 0,00065, còn với hai nguyên nhân là 0,00072.
- **Quyết định.** Khí trong một chai được làm ra từ một lô oxygen. Nếu lô ấy hơi nặng thì cả hai chỗ trong phân tử đều nhận hỗn hợp nặng hơn. Vậy cả hai có chung một nguyên nhân, và con số là 44,0094 ± 0,0007. Ví dụ trong tài liệu hướng dẫn của NIST cũng tính như thế và được 0,0007 [@possolo2015, example E8]. @fig:prp-two-oxygens vẽ hai cách ấy.

::: figure fig:prp-two-oxygens {fig=f3-06-two-oxygens width=0.95}
Một khoảng cho cả hai oxygen của một phân tử. (a) Nếu mỗi chỗ rút oxygen riêng của mình thì một oxygen nặng có thể gặp một oxygen nhẹ. (b) Trong một chai, cả hai chỗ đều rút từ cùng một lô. Các lô được vẽ thành các mức giữa hai đầu của khoảng.
:::

- **Nước.** 18,01535, với 0,00026 cho hai nguyên nhân và 0,00024 cho ba nguyên tử. Oxygen cho 0,00021 và hai hydrogen cho $2 \times 0{,}000078 = 0{,}00016$.
- **Chì oxide.** 223,04 ± 0,52. Oxygen chẳng góp gì, vì bình phương của nó nhỏ hơn sáu triệu lần.
- **Tính bằng phần trăm.** Carbon dioxide có 0,0016 phần trăm, nước 0,0015 và chì oxide 0,23 (@fig:prp-data-three-molecules).

::: figure fig:prp-data-three-molecules {fig=f3-06-data-three-molecules width=0.9}
Độ không đảm bảo của ba phân tử khối, tính bằng phần trăm. Mỗi vạch trên trục lớn gấp mười vạch trước. Tính từ các khoảng của [@ciaaw2026].
:::

- **Đám đông.** Trong lần chạy của chúng tôi, trung bình là 44,0094 và độ lệch chuẩn 0,00072. Khi mỗi chỗ có oxygen riêng thì là 0,00065.
- **Hình dạng.** Biểu đồ thứ nhất có đỉnh phẳng và hai sườn thẳng (@fig:prp-data-crowd). Nó là tổng của hai khối phẳng có bề rộng khác nhau, 0,0020 và 0,0015, và không phải hình chuông. Quy tắc bình phương không đòi phải có hình chuông. Nó đúng với mọi hình dạng.

::: figure fig:prp-data-crowd {fig=f3-06-data-crowd width=0.9}
Mười nghìn chai carbon dioxide mô phỏng, mỗi chai một oxygen. Các đường đứt nét là trung bình và một độ không đảm bảo đo chuẩn về mỗi phía.
:::

Điều này có ý nghĩa gì cho công việc của bạn? Với carbon dioxide thì hoàn toàn không. Không cái cân nào trong cuốn sách này thấy được 0,0016 phần trăm. Với chì thì khác, vì nguyên tử khối của chì phụ thuộc vào mỏ khai thác (@sec:awt-lead). Một phòng thí nghiệm cân chì oxide đến 0,01 phần trăm thì biết số gam rất rõ, còn số mol thì kém rõ hơn 23 lần. Dòng lớn nhất trong bảng thành phần của họ nằm ở bảng tuần hoàn. Muốn làm nó nhỏ đi, chỉ có cách đo các đồng vị của chì trong cái chai ấy.

## Thay đổi một điều

- Hãy lấy glucose, $\ce{C6H12O6}$. Chỗ khác nhau giữa "24 nguyên tử" và "ba nguyên nhân" lớn hơn hay nhỏ hơn so với carbon dioxide? Hãy nói ra trước khi tính.
- Đường của bạn làm từ mía, và bạn biết điều đó. Khoảng cho carbon có còn là khoảng đúng không? Bạn sẽ tìm gì trong một bài báo?
- Lấy hiệu của hai phân tử, chẳng hạn $\ce{CO2}$ và $\ce{CO}$ từ cùng một chai. Chuyện gì xảy ra với carbon?
