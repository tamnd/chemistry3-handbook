---
title: Một dung dịch đệm trong cái lạnh
source: content/A1-quantitative-analysis/12-electrodes-in-use/08-a-buffer-in-the-cold.md
source_hash: 1bc1a5bd
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:elc-cold-question}

Một phòng thí nghiệm cất các dung dịch đệm trong tủ lạnh và chỉnh máy đo một cách vội vàng. *Các con số của họ sai bao nhiêu, và khi nào thì điều đó đáng kể?* Rồi câu hỏi thứ hai, về định luật mà chương này dựa vào: *đường thẳng của một điện cực có thẳng không?*

::: lab lab:elc-buffer-with-temperature (Một dung dịch đệm trong cái lạnh) {kind=data data=srm-186g}

**Phần thứ nhất.** Đây là pH được chứng nhận của một dung dịch đệm gồm hai phosphate [@srm186g]. Độ không đảm bảo đo là 0,010 ở mỗi nhiệt độ.

| $t$, °C | pH | $t$, °C | pH | $t$, °C | pH |
| --- | --- | --- | --- | --- | --- |
| 5 | 6,951 | 25 | 6,864 | 40 | 6,837 |
| 10 | 6,923 | 30 | 6,853 | 45 | 6,835 |
| 15 | 6,899 | 35 | 6,843 | 50 | 6,833 |
| 20 | 6,880 | 37 | 6,841 | | |

1. Trước khi vẽ: đường này có thẳng không? Nó có một đầu mà ở đó nó không giảm nữa không?
2. Vẽ pH theo nhiệt độ. Cho 1 cm ứng với 5 °C và với 0,01 của pH.
3. Đường cong dốc nhất ở đâu, và ở đó nó giảm bao nhiêu cho một độ? Gần 25 °C thì bao nhiêu? Nó nằm ngang ở đâu?
4. Một máy đo được chỉnh bằng dung dịch đệm này ở 5 °C, và người ta gõ vào giá trị của 25 °C. Rồi một mẫu cho số chỉ 7,10. pH của nó là bao nhiêu?
5. Trong một căn phòng ở 25 °C, cái chai được phép lệch khỏi 25 °C bao nhiêu độ, nếu bạn chịu được một sai số 0,01?

**Phần thứ hai.** Năm 1988, Cục Tiêu chuẩn Quốc gia đặt một que thuỷ tinh vào năm dung dịch đệm của mình, ở cùng một nhiệt độ. Họ đặt đường thẳng tốt nhất qua năm điện áp và đọc mỗi pH từ đường thẳng ấy [@wu1988].

| Dung dịch đệm | pH được chứng nhận | pH từ đường thẳng |
| --- | --- | --- |
| tartrate | 3,639 | 3,638 |
| phthalate | 4,004 | 4,006 |
| phosphate | 6,863 | 6,861 |
| borax | 9,183 | 9,184 |
| carbonate | 10,014 | 10,014 |

6. Tính năm hiệu. Trong chúng có một kiểu nào không, chẳng hạn một hình cung?
7. Độ dốc của một điện cực hoàn hảo là 59,16 mV. Hiệu lớn nhất là bao nhiêu milivôn?

:::

## So sánh {#sec:elc-cold-compare}

Đường cong đi xuống, và nó đi xuống càng lúc càng chậm. Từ 5 đến 10 °C, nó mất 0,0057 cho mỗi độ, gần 25 °C là 0,0027, và từ 45 đến 50 °C chỉ còn 0,0003. Nó nằm ngang ở đầu ấm, và chỗ thấp nhất của nó ở gần 50 °C hoặc xa hơn. Cái bảng không nói được ở đâu.

Ở bước 4, máy gọi 6,951 là 6,864, nên mọi số chỉ đều thấp đi 0,087, và mẫu có pH 7,19. Ở bước 5, bạn được lệch 4 độ về phía ấm và 3 độ về phía lạnh. Vậy một cái chai đã đứng qua đêm trong phòng là đủ tốt. Một cái chai lấy từ tủ lạnh thì không.

Năm hiệu là $-0{,}001$; $+0{,}002$; $-0{,}002$; $+0{,}001$ và 0,000. Các dấu thay đổi không theo thứ tự nào, còn một hình cung thì sẽ cho cùng một dấu ở giữa và dấu kia ở cả hai đầu. Hiệu lớn nhất là 0,002, tức là 0,12 mV. Vậy trên 6,4 đơn vị pH, tức là hơn hai triệu lần về lượng acid, điện áp đi theo một đường thẳng đến một phần mười milivôn. Đó là bằng chứng cho @law:elc-slope.

Cũng nên nói những con số này *không* cho thấy điều gì. Bản báo cáo không cho độ dốc tính bằng milivôn của cái que này. Vậy chúng cho thấy đường ấy thẳng, chứ không cho thấy nó có 59,16 mV. Để biết độ lớn của độ dốc, các tác giả đã làm phép thử thứ hai, với một dung dịch đệm và độ dốc hoàn hảo (@sec:elc-zero-slope). Và một cái que tốt trong tay những người làm ra các chuẩn thì không hứa hẹn gì cho cái que trong ngăn kéo của bạn.

## Thay đổi một điều {#sec:elc-cold-change}

Cũng giấy chứng nhận ấy có một hỗn hợp thứ hai của hai muối, được làm ra cho công việc với máu. Nó có 7,503 ở 5 °C; 7,416 ở 25 °C và 7,394 ở 37 °C. Máu được đo ở 37 °C, và máu của người khoẻ nằm giữa 7,35 và 7,45 [@tucker2025]. Một kĩ thuật viên chỉnh máy ở 37 °C, nhưng lại dùng giá trị của 25 °C. Các số chỉ lệch bao nhiêu, và về phía nào? Đó là bao nhiêu phần của khoảng khoẻ mạnh?

Để đối chiếu: chúng cao hơn 0,022, một phần năm của khoảng ấy.
