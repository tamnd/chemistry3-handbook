---
title: Bậc cuối cùng của iodine
source: content/P5-molecular-spectroscopy/08-frozen-nuclei/07-the-last-step-of-iodine.md
source_hash: fe537269
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số của bài thực hành này đến từ một bảng công khai. Một chương trình đã làm các phép tính, và chưa có bạn đọc nào làm bài này giúp chúng tôi.

## Câu hỏi

Cần bao nhiêu năng lượng để làm vỡ một phân tử iodine? Bạn sẽ tìm ra từ chín con số của một phổ, một cây thước và một phép trừ. Không ai đun nóng iodine: hơi của nó có hại khi hít vào, và các con số đã ở trên trang giấy.

::: lab lab:fcp-last-step-of-iodine (Đến chỗ chấm dứt của cái thang) {kind=data data=iodine-steps materials="none"}

Bạn cần giấy kẻ ô, hoặc một chương trình vẽ các điểm, và một máy tính bỏ túi đơn giản. Công việc mất khoảng 40 phút. Bảng có chín dải của dãy bắt đầu ở trạng thái thấp nhất. $v'$ là số bậc dao động ở trạng thái trên. Phổ này được đo năm 2004 [@saizlopez2004], và chúng tôi đọc đỉnh của các dải từ bảng mở [@kellerrudek2013]. Tệp `data/P5/iodine-steps` có đủ 33 dải.

| $v'$ | nm | cm⁻¹ | $v'$ | nm | cm⁻¹ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 18 | 564,9 | 17 702 | 38 | 521,1 | 19 190 |
| 22 | 553,5 | 18 067 | 42 | 515,9 | 19 384 |
| 26 | 543,6 | 18 396 | 46 | 511,5 | 19 550 |
| 30 | 534,9 | 18 695 | 50 | 507,9 | 19 689 |
| 34 | 527,4 | 18 961 | | | |

1. **Dự báo.** Các dải dừng lại gần 508 nm. Cái thang sẽ chấm dứt ở đâu? Hãy viết ra một con số tính bằng cm⁻¹ trước khi tính.
2. **Các bậc.** Lấy hiệu của hai dải láng giềng trong bảng và chia cho bốn. Đó là bậc trung bình giữa hai dải. Nó thuộc về con số ở giữa: bậc thứ nhất thuộc về $v' = 20$.
3. Vẽ tám bậc theo số của chúng. Cho trục ngang đi từ 0 đến 80 và trục đứng đi từ 0 đến 140 cm⁻¹.
4. **Đường thẳng.** Đặt một đường thẳng qua các điểm và kéo nó đến tận trục. Đọc con số ở chỗ bậc bằng 0.
5. **Phần còn lại.** Mức cuối cùng đo được là $v' = 50$. Đọc độ cao của đường thẳng ở đó. Tam giác từ 50 đến chỗ bằng 0 có diện tích: nửa độ cao nhân với độ dài. Đó là năng lượng còn thiếu.
6. **Chỗ chấm dứt.** Cộng nó vào số sóng của dải cuối cùng.
7. **Liên kết.** Ở chỗ chấm dứt, một trong hai nguyên tử bị kích thích và giữ lại 7603 cm⁻¹. Hãy trừ phần này đi, rồi nhân mỗi cm⁻¹ với 0,0119627 kJ/mol.

:::

## So sánh

Hãy làm phần của bạn trước. @fig:fcp-data-bands là hình vẽ của chúng tôi.

::: figure fig:fcp-data-bands {fig=p5-08-data-bands-of-iodine width=1}
Tám bậc trung bình của bài thực hành và đường thẳng đi qua chúng. Các chấm nhỏ là 32 bậc riêng lẻ của cả dãy. Đo được [@saizlopez2004].
:::

| Số | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 |
| ------ | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bậc, cm⁻¹ | 91,3 | 82,3 | 74,8 | 66,5 | 57,3 | 48,5 | 41,5 | 34,8 |

Đường thẳng tốt nhất đi xuống 2,05 cm⁻¹ từ một số đến số kế tiếp. Nó gặp trục ở 64,4. Ở $v' = 50$, độ cao của nó là 29,4 cm⁻¹, và tam giác có $\tfrac12 \times 14{,}4 \times 29{,}4 = 211$ cm⁻¹. Vậy chỗ chấm dứt ở 19 900 cm⁻¹, hay 502,5 nm. Liên kết cần $19\,900 - 7603 = 12\,297$ cm⁻¹, tức là 147 kJ/mol.

**Các con số nói gì.** Các bảng về nhiệt cho 148,8 kJ/mol [@janaf2026]. Bạn chỉ cách chúng 1 phần trăm, với một phổ và một cây thước, và không phân tử nào phải vỡ để có con số này. Kết quả tốt như thế vì phần đo được rất dài. Trong 19 900 cm⁻¹, chỉ có 211 đến từ đường thẳng.

**Điều mà các con số không nói.** Chúng không nói rằng đường thẳng là đúng. Gần chỗ chấm dứt, cái thang thật uốn cong và có nhiều mức hơn cái thang của bạn. Nó chấm dứt cao hơn 143 cm⁻¹. Ở đây, một đường thẳng gần như bao giờ cũng là một ước đoán quá thấp hoặc quá cao, và chỉ mức kế tiếp mới cho biết được.

**Nếu số của bạn khác.** Nếu liên kết của bạn gần 238 kJ/mol, bạn đã quên nguyên tử bị kích thích. Nếu chỗ chấm dứt của bạn gần 20 110 cm⁻¹, bạn đã quên một phần hai của tam giác. Nếu các điểm nhảy lên nhảy xuống, hãy xem lại các hiệu. Sai 10 cm⁻¹ ở một dải làm hai điểm dời chỗ, một điểm lên và một điểm xuống.

**Thay đổi một điều.** Chỉ dùng ba dải đầu tiên của bảng. Bây giờ cái thang chấm dứt ở đâu? Cái thang của chúng tôi chấm dứt ở 19 740 cm⁻¹, và 1340 trong số đó là tam giác. Trong hai kết quả, bạn tin kết quả nào hơn, và vì sao?
