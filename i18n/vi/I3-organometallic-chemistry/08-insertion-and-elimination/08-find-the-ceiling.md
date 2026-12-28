---
title: Tìm cái trần
source: content/I3-organometallic-chemistry/08-insertion-and-elimination/08-find-the-ceiling.md
source_hash: bbac470a
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu lần đo, hai con số chưa biết, và một cái trục trên đó bạn có thể tự lừa mình. Bạn cần một tờ giấy kẻ ô, một cái thước và một cây bút chì, hoặc một chương trình vẽ đồ thị.

## Câu hỏi {#sec:mig-runs-question}

*Nhóm methyl bước đi nhanh đến đâu, nếu bạn chỉ đo được cả phản ứng?*

Chưa ai đo những lần đo này. Chúng được *tính ra* từ định luật của Mục 3 với các hằng số do chúng tôi chọn, và mỗi giá trị có một sai số ngẫu nhiên, lớn khoảng 3 phần trăm. Chúng tôi làm thế vì không tìm thấy bộ tốc độ đo được nào, công bố mở, cho thấy cả hai đầu (@rem:mig-no-measured-set). Cái lợi là cuối cùng bạn tra được sự thật. Với những lần đo thật thì không bao giờ được.

| Lần đo | [L] tính bằng mol/L | $k_\mathrm{obs}$ tính bằng 10⁻⁴ s⁻¹ |
| ---: | ---: | ---: |
| 1 | 0,05 | 1,96 |
| 2 | 0,10 | 3,51 |
| 3 | 0,20 | 4,83 |
| 4 | 0,40 | 6,77 |
| 5 | 0,80 | 7,67 |
| 6 | 1,60 | 8,71 |

Table: Sáu lần đo được tính ra. Trong lần nào L cũng dư rất nhiều.

::: lab lab:mig-two-limits (Sáu lần đo và một cái trần) {kind=data data=two-limits}

1. *Phỏng đoán.* Vẽ $k_\mathrm{obs}$ theo [L] và dùng tay vẽ một đường cong trơn qua các điểm. Bạn nghĩ cái trần ở đâu? Hãy viết con số ấy ra.
2. *Ít L.* Chia $k_\mathrm{obs}$ cho [L] ở mỗi lần đo. Nếu định luật là một đường thẳng đi từ không, cả sáu kết quả sẽ như nhau. Có đúng thế không?
3. *Lật ngược.* Tính 1/[L] và $1/k_\mathrm{obs}$. Vẽ chúng, và dùng thước kẻ một đường thẳng qua sáu điểm.
4. *Đọc.* Đường thẳng cắt trục đứng ở $1/k_1$. Tính $k_1$. Độ dốc là $(k_{-1}/k_2)/k_1$. Tính $k_{-1}/k_2$.
5. *Nói bằng lời.* Với lần đo 1 và lần đo 6: bao nhiêu phần số phân tử đã bước đi thì đi tiếp, và bao nhiêu phần quay lại? Giai đoạn nào quyết định?
6. *Nghi ngờ.* Đổi giá trị của lần đo 1 thành 1,76, tức là ít hơn 10 phần trăm. Kẻ lại đường thẳng. $k_1$ dời đi bao xa? Rồi làm như thế chỉ với lần đo 6.

:::

## So sánh {#sec:mig-runs-compare}

Tỉ số $k_\mathrm{obs}/[\mathrm{L}]$ giảm từ 39 xuống 5. Vậy ngay cả lần đo 2 cũng không nằm trên phần thẳng. Ở điểm đầu, tỉ số phải là $k_1k_2/k_{-1} = 50$, và không lần đo nào đạt tới đó.

Cho bước 3, bạn có

| 1/[L] tính bằng L/mol | 20 | 10 | 5 | 2,5 | 1,25 | 0,625 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1/k_\mathrm{obs}$ tính bằng 10⁴ s | 0,510 | 0,285 | 0,207 | 0,148 | 0,130 | 0,115 |

Đường bình phương tối thiểu cắt trục ở 0,1003 và có độ dốc 0,02015. Từ đó $k_1 = 9{,}97 \times 10^{-4}$ s⁻¹ và $k_{-1}/k_2 = 0{,}0201/0{,}1003 = 0{,}201$ mol/L. Chúng tôi đã đặt vào 10,0 và 0,20. Với một cái thước, bạn có thể lệch 5 phần trăm, và như thế là làm tốt.

Phỏng đoán của bạn ở bước 1 có lẽ quá thấp. Bàn tay vẽ cái trần cao hơn điểm cuối một chút, mà ở điểm cuối, đường cong mới có 89 phần trăm của trần. Cái trần không phải là điều bạn đo được ở lần cuối. Nó là điều bạn tính ra.

Với lần đo 1, phần đi tiếp là $0{,}05/(0{,}20 + 0{,}05) = 20$ phần trăm, và cứ năm phân tử thì bốn quay lại. Với lần đo 6, phần ấy là $1{,}6/1{,}8 = 89$ phần trăm.

Còn sự nghi ngờ? Với 1,76 ở lần đo 1, cái trần nhảy từ 9,97 lên 10,9, tức là 10 phần trăm. Khi lần đo 6 bị hạ 10 phần trăm, cái trần chỉ xuống 9,6. Nhưng lần đo 6 mới là lần nằm gần trần! Cái trục lật ngược đã trao nhiều quyền nhất cho điểm biết ít nhất về cái trần. Lần nào nó cũng làm thế, vì $1/x$ thổi phồng những số nhỏ cùng với sai số của chúng.

Có một cách nhẹ nhàng hơn. Hãy vẽ $[\mathrm{L}]/k_\mathrm{obs}$ theo [L]. Đây cũng là một đường thẳng, và độ dốc của nó là $1/k_1$. Với cũng sáu lần đo ấy, cách này cho 9,7. Với lần đo 1 đã bị làm hỏng, nó cho 9,8, vậy nó hầu như không dời đi. Trong bộ số liệu này, cách thứ nhất ngẫu nhiên lại đến gần sự thật hơn, còn cách thứ hai là cách đáng tin. Bạn có thấy vì sao cả hai điều ấy có thể cùng đúng không?

## Thay đổi một điều {#sec:mig-runs-change}

Bạn được làm thêm một lần đo, và chỉ một. Bạn sẽ đo ở nồng độ nào, nếu bạn muốn biết $k_1$? Và ở nồng độ nào, nếu bạn muốn biết $k_{-1}/k_2$? Hãy lấy định luật, lần lượt thay đổi từng hằng số đi 5 phần trăm, và xem ở [L] nào thì giá trị của $k_\mathrm{obs}$ thay đổi nhiều nhất.
