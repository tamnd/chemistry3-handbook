---
title: Chỗ ngồi cho phân tử
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/index.md
source_hash: 83e1562e
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1909, một nhà hoá học trẻ tên là Irving Langmuir vào làm ở một phòng thí nghiệm của ngành làm bóng đèn. Ông cho một lượng rất nhỏ khí hydrogen vào một bóng thuỷ tinh có sợi dây tungsten (wolfram) nóng bên trong. Rồi ông theo dõi áp suất. Sau mười đến hai mươi phút, khí hầu như không còn [@langmuir1932].

Bóng đèn không thủng, vì nếu thủng thì áp suất phải *tăng*. Sợi dây cũng không nuốt khí, vì thay một sợi dây mới vào thì chẳng ích gì. Ông cho vào phần khí thứ hai, và nó biến mất chậm hơn. Rồi mọi thứ dừng lại. *Vì sao chút khí cuối cùng trong bóng đèn biến mất mà thuỷ tinh không có lỗ nào? Và vì sao nó dừng lại?*

::: figure fig:sts-opening {fig=p8-05-opening-bulb width=1}
Một bóng thuỷ tinh có sợi dây nóng và một ít hydrogen, vẽ ba lần. Khí cứ ít dần, và thuỷ tinh có thêm một lớp phủ mà không ai nhìn thấy. Hình vẽ để nêu ý: một bóng đèn thật có nhiều phân tử hơn rất nhiều.
:::

Câu trả lời là khí ngồi xuống. Mặt thuỷ tinh có những chỗ ngồi, chỗ này cạnh chỗ kia, và khi mọi chỗ đã có khách thì bóng đèn không nhận thêm nữa. Trong chương này, bạn đếm những chỗ như thế. Bạn biết một phân tử ngồi lại bao lâu, bề mặt đầy đến đâu ở một áp suất cho trước, và một chỗ ngồi toả ra bao nhiêu nhiệt khi có khách ngồi xuống. Và bạn học cách nghi ngờ một đường thẳng.

::: figure fig:sts-three-views {fig=p8-05-three-views-seats width=1}
Ba cách nhìn một sự việc. Trái: những hạt than trong một chất khí, và bạn không thấy gì xảy ra. Giữa: các phân tử ngồi trên một số chỗ. Phải: định luật của chương này, trong đó $\theta$ là phần chỗ ngồi đã có khách.
:::

Vài chất khí trong chương này cháy được hoặc bị nén ở áp suất cao. Ở đây chúng chỉ là số liệu và phép tính trên giấy. Người đọc không thao tác với chất khí nào, và không ai dựa vào bài này để làm bộ lọc không khí hay lọc nước uống.

## Mục tiêu

Sau chương này bạn có thể:

- từ một năng lượng, nói được một lớp phân tử tồn tại vài micrô giây hay nhiều năm;
- suy ra định luật Langmuir từ hai tốc độ, và nói mỗi giả thiết của nó phải trả giá gì;
- khớp định luật ấy với các điểm đo, và thấy rằng một $R^2$ đẹp là chưa đủ;
- tìm nhiệt của một chỗ ngồi từ ba nhiệt độ;
- tính xem ai thắng khi hai chất khí cùng muốn một chỗ;
- nói những chỗ mạnh và chỗ yếu làm gì với đường cong, và phân biệt một định luật với một phép khớp.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng và phản ứng ngược của nó chạy với cùng một tốc độ. Nhìn từ bên ngoài, bạn thấy gì?
2. Ở nhiệt độ $T$, khoảng bao nhiêu phần của tất cả các phân tử có ít nhất năng lượng $E$?
3. Một enzyme có $K_\mathrm{M} = 2$ mmol/L. Khi có 2 mmol/L cơ chất, bao nhiêu phần các hốc của nó đã có khách?
4. Áp suất hơi của một chất lỏng tăng gấp đôi khi bạn làm nó nóng thêm vài độ. Muốn tính nhiệt hoá hơi, bạn cần những gì?

Câu 1: bạn không thấy gì thay đổi, vậy mà cả hai vẫn tiếp diễn (@def:far-equilibrium). Câu 2: khoảng $\mathrm{e}^{-E/(RT)}$ (@law:bol-ratio). Câu 3: một nửa, và chính công thức ấy đã dùng cho một sợi dây nóng (@law:hel-filled-surface). Câu 4: bạn cần hai áp suất và hai nhiệt độ, tính bằng kelvin (@der:ice-clausius-clapeyron). Nếu câu 3 khó, hãy đọc @sec:hel-how-full trước. Chương này tháo rời trang ấy ra.

## Dự đoán

Ở áp suất 1 bar, một nửa số chỗ ngồi của một bề mặt đã có khách. Bây giờ người ta tăng áp suất lên 2 bar rồi chờ. Khi ấy bao nhiêu chỗ có khách: tất cả, ba phần tư, hai phần ba, hay vẫn một nửa? Hãy viết ra một trong bốn câu trả lời kèm một lí do. Đáp án có trong @sec:sts-half.
