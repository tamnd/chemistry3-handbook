---
title: Thêm một mắt xích
source: content/P8-surface-and-colloid-chemistry/08-heads-and-tails/08-one-link-more.md
source_hash: 52c522ac
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần bút chì, thước và máy tính bỏ túi. Chúng tôi nghĩ nó mất 40 phút. Một chương trình đã làm các phép tính, còn chưa người đọc nào làm.

## Câu hỏi

Có người làm ra năm sulfate có đuôi 8, 10, 12, 14 và 16 carbon, và đo xem các quả cầu bắt đầu ở đâu. Không ai ở bàn của bạn có loại 13 carbon. Bạn có nói được cmc của nó là bao nhiêu, *và bạn có thể sai đến đâu* không?

Đưa ra một con số thì nhanh thôi. Nửa sau của câu hỏi mới là bài thực hành.

Trước hết hãy viết một lời đoán: ______ mmol/L, và tôi sẽ ngạc nhiên nếu nó thấp hơn ______ hoặc cao hơn ______.

::: lab lab:mcl-one-link-more (Một đường thẳng, một lời đoán và một dải) {kind=data data=E1/sds-cmc materials=none}

**Bảng số.** Các natri sulfate có đuôi thẳng, trong nước ở 40 °C [@mukerjee1971].

| Số carbon trong đuôi, $n_\mathrm C$ | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: |
| cmc, mmol/L | 136 | 33,2 | 8,60 | 2,21 | 0,52 |

**Phần 1. Đường thẳng.**

1. Với mỗi cái đuôi, tính $\log_{10}$ của cmc *theo mol/L*. Số đầu tiên là $\log_{10} 0{,}136 = -0{,}866$.
2. Vẽ năm điểm: trục ngang là số carbon từ 7 đến 17, trục đứng là logarit từ −4 đến 0. Đặt thước dọc theo chúng.
3. Đọc độ dốc. Thêm một carbon thì cmc giảm bao nhiêu lần?

**Phần 2. Đường thẳng tốt nhất, không cần chương trình.**

4. Năm cái đuôi cách đều nhau, nên độ dốc tốt nhất tính rất nhanh. Gọi năm logarit của bạn là $y_8$ đến $y_{16}$, nó bằng
$$ -B = \frac{-4y_8 - 2y_{10} + 2y_{14} + 4y_{16}}{40} . $$
5. Đường thẳng tốt nhất đi qua điểm trung bình của tất cả các điểm, ở 12 carbon. Tìm $L_0$ trong @eq:mcl-chain.

**Phần 3. Lời đoán và dải của nó.**

6. Tính khoảng cách từ mỗi điểm đến đường thẳng. Bình phương năm khoảng cách, cộng lại, chia cho 3 rồi lấy căn. Đó là độ phân tán $s$. (Bạn chia cho 3 chứ không phải cho 5, vì đường thẳng đã dùng hết hai trong năm điểm.)
7. Từ đường thẳng, tính logarit của cmc cho 13 carbon, rồi tính cmc.
8. Một phép đo mới sẽ tản ra như các phép đo cũ, và bản thân đường thẳng cũng không chính xác tuyệt đối. Với ít điểm như thế này, một dải cẩn thận là $3{,}5\,s$ về mỗi phía, hơn ba lần độ phân tán một chút. Hãy đi lên và đi xuống bấy nhiêu *trên logarit*, rồi đổi hai đầu ra mmol/L.

**Phần 4. Một phép thử.**

9. Cùng bộ sưu tập ấy có thêm hai cái đuôi, đo ở 21 °C chứ không phải ở 40: 9 carbon với 64,6 và 11 carbon với 16,0 mmol/L. Hãy tính cả hai từ đường thẳng của bạn. Chúng có nằm trong dải không?

:::

## So sánh {#sec:mcl-link-compare}

Hãy tự tính trước đã.

| Số carbon | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: |
| logarit | −0,866 | −1,479 | −2,066 | −2,656 | −3,284 |
| trên đường thẳng | −0,868 | −1,469 | −2,070 | −2,671 | −3,273 |
| khoảng cách | +0,002 | −0,010 | +0,005 | +0,016 | −0,011 |

**Đường thẳng.** Độ dốc là −0,3006, và $L_0 = -2{,}070 + 12 \times 0{,}3006 = 1{,}537$. Thêm một carbon thì cmc bị chia cho $10^{0{,}3006} = 2{,}00$.

**Độ phân tán** là $s = 0{,}013$. Viết thành hệ số thì đó là $10^{0{,}013} = 1{,}03$, tức ba phần trăm. Một phép đo loại này khó mà tốt hơn thế.

**Có một điểm đã được chọn.** Với 16 carbon, cùng trang ấy còn có một giá trị thứ hai, 0,58 mmol/L, của một phòng thí nghiệm khác. Dùng nó thì độ dốc là −0,296, thêm một carbon thì cmc bị chia cho 1,98, và lời đoán bên dưới đi từ 4,26 lên 4,40 mmol/L. Nó vẫn nằm trong dải. *Hãy nói rõ bạn đã dùng những điểm nào, và vì sao.*

**Lời đoán.** Với 13 carbon, logarit là $1{,}537 - 3{,}908 = -2{,}371$, và cmc là 4,26 mmol/L. Với 0,045 về mỗi phía, dải đi từ 3,8 đến 4,7 mmol/L.

**Phép thử.** Với 9 carbon, đường thẳng cho 68, và dải đi từ 61 đến 75. Đo được là 64,6. Với 11 carbon, nó cho 17,0 với dải từ 15,3 đến 18,8, và đo được là 16,0. Cả hai nằm trong dải, và cả hai nằm *dưới* đường thẳng, 5 và 6 phần trăm. Hai trên hai điểm nằm cùng một phía chưa chứng minh điều gì. Nhưng hai điểm này được đo ở một nhiệt độ khác, và nếu tìm nguyên nhân thì nên tìm ở đó trước.

**Vì sao dải không rộng bằng nhau về phía trên và phía dưới.** 4,26 trừ 0,42 và 4,26 cộng 0,47. Dải cân đối trên logarit, mà ở đó mỗi bước đi lên là một phép nhân.

**Đường thẳng này không được dùng để làm gì.** Đừng dùng nó cho cái đuôi 4 hay 30 carbon. Với 4 carbon nó cho 2 mol/L, mà ở đó các phân tử hầu như không tạo quả cầu nào. Với 30 carbon nó cho 0,03 µmol/L, mà từ lâu trước đó xà phòng đã nằm lại trong nước ở dạng rắn (@sec:mcl-cold). *Một đường thẳng chỉ biết đoạn mà trên đó nó được lập ra.*

**Nếu các con số của bạn lệch xa.** $L_0$ của bạn là 4,54: bạn đã lấy logarit của các số tính theo mmol/L, và chênh lệch là ba. Cả hai cách đều đúng nếu bạn giữ một cách từ đầu đến cuối. Độ phân tán của bạn là 0,010: bạn đã chia cho 5.
