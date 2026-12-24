---
title: Tấm bản đồ của vụ án
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/index.md
source_hash: d5b34717
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:crs-opening {fig=a2-10-opening-board width=1}
Tấm bảng vào buổi tối đầu tiên. Bốn mảnh của một phân tử treo trên đó, và chưa có gì nối chúng lại.
:::

Mười vạch carbon và chín tín hiệu proton nằm trên bàn. Mọi vạch đã được đọc, và đọc đúng cả. Vậy mà vẫn chưa ai nói được phân tử trông như thế nào.

Chất này là linalool, 3,7-dimethylocta-1,6-dien-3-ol. Hơn 200 loài cây làm ra nó, và mùi hoa oải hương là một trong những nơi có nó [@wikipedialinalool2026]. Hãy quên cái tên ấy trong một giờ. Ta làm như chỉ có các danh sách trong tay, và làm việc như những người chưa biết câu trả lời. Bạn không cần cái lọ nào cho việc đó, và không ai phải ngửi lọ nào cả.

Công thức là $\ce{C10H18O}$, nên $D = 2$ (@eq:clu-count). Danh sách carbon thì ngắn. Mỗi vạch có một chữ cái, tính từ bên trái:

| A | B | C | D | E | F | G | H | I | J |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 145,00 | 132,01 | 124,28 | 111,70 | 73,51 | 42,00 | 27,89 | 25,72 | 22,79 | 17,71 |

Danh sách proton có các chữ thường, cũng tính từ bên trái:

| | Tín hiệu | | Tín hiệu |
| --- | --- | --- | --- |
| a | 5,91 (dd, 17,3 và 10,7 Hz, 1H) | f | 1,69 (s, 3H) |
| b | 5,22 (dd, 17,3 và 1,2 Hz, 1H) | g | 1,61 (s, 3H) |
| c | 5,12 (t, 6,6 Hz, 1H) | h | 1,57 (m, 2H) |
| d | 5,07 (dd, 10,8 và 1,2 Hz, 1H) | i | 1,28 (s, 3H) |
| e | 2,03 (m, 2H) | | |

Cả hai danh sách lấy từ bản ghi 1138 của Biological Magnetic Resonance Data Bank, viết tắt là BMRB [@bmrb2026]. Dung môi là $\ce{CDCl3}$, và máy đo làm việc ở 500 MHz. Danh sách không có hydrogen của OH.

Với các quy tắc của những chương từ 6 đến 8, bạn cắt được bốn tấm thẻ từ các danh sách này: $\ce{CH2=CH}$ có một đầu tự do, $\ce{CH2-CH2}$ có hai, $\ce{CH=C(CH3)2}$ có một, và $\ce{C(CH3)(OH)}$ có hai. Hãy đếm các nguyên tử: không thiếu gì. Nhưng các tấm thẻ không nói ai đã đứng cạnh ai. Một danh sách không bao giờ nói điều ấy. Nó cho bạn biết mỗi nhân chứng mặc gì, chứ không cho biết người ấy đã nói chuyện với ai.

::: figure fig:crs-field {fig=a2-10-field-what-is-joined width=1}
Câu hỏi của chương này là câu thứ mười trong mười bốn câu: cái gì nối với cái gì? Một danh sách cho các điểm. Một tấm bản đồ cho các cặp.
:::

Chương này nói về các cặp. Có một kiểu phổ không phải là một đường có các đỉnh mà là một tờ giấy có các đốm, và mỗi đốm đại diện cho hai nguyên tử biết về nhau. Bạn sẽ đọc ba tấm bản đồ như vậy, rồi bạn ghim các tấm thẻ lại với nhau, mỗi đốm một sợi chỉ. Cuối cùng là phần mà nhiều người bỏ qua: một tấm bản đồ như thế có thể lừa bạn ra sao.

::: figure fig:crs-look-here {fig=a2-10-look-here-first width=1}
Hãy nhìn chỗ này trước. Một đốm có hai địa chỉ. Hãy đi lên đến trục này và đi sang trái đến trục kia, và bạn có hai nguyên tử.
:::

## Mục tiêu

Sau chương này bạn có thể:

- đi từ một proton đến láng giềng của nó trên bản đồ COSY;
- treo mỗi proton lên nguyên tử carbon của nó bằng bản đồ HSQC, và gọi tên những nguyên tử carbon không có proton nào;
- nhảy qua một nguyên tử carbon không có hydrogen bằng bản đồ HMBC;
- dựng một cấu trúc từ các mảnh, và viết ra sợi chỉ giữ từng mối nối;
- nêu ba cách một tấm bản đồ đánh lừa ta, và nói một đốm vắng mặt đáng giá bao nhiêu.

## Bạn đã sẵn sàng chưa?

Bạn cần những cái lược của Chương 8, và từ Chương 6, các chữ CH, $\ce{CH2}$ và $\ce{CH3}$ cho một nguyên tử carbon có một, hai hay ba hydrogen. Từ Tập F4, bạn cần nhìn ra những nguyên tử ẩn trong một công thức khung phân tử (@sec:ske-hidden).

1. Một tín hiệu là vạch ba với 7 Hz. Nó trò chuyện với bao nhiêu proton?
2. Trong $\ce{CH3-CH2-OH}$, giữa một hydrogen của $\ce{CH3}$ và một hydrogen của $\ce{CH2}$ có bao nhiêu liên kết?
3. Một vạch carbon vắng mặt trong mọi phổ DEPT. Cái gì không gắn vào nguyên tử carbon này?
4. Hãy vẽ công thức khung phân tử của propan-2-ol. Có bao nhiêu hydrogen bị ẩn?

Câu trả lời là: hai; ba, đó là H đến C, C đến C, C đến H; hydrogen; bảy, vì hydrogen ở O thì có viết ra.

## Dự đoán

Hãy nhìn butan-2-one, $\ce{CH3-CH2-CO-CH3}$. Gọi các proton là a, b và c: a là $\ce{CH3}$ ở bên trái, b là $\ce{CH2}$, c là $\ce{CH3}$ ở bên phải. Hãy lập một tấm bản đồ cho thấy những proton nào trò chuyện với nhau.

Những cặp nào có đốm: a và b, b và c, a và c? Hãy viết dự đoán của bạn ra trước khi lật trang. @sec:crs-chain có câu trả lời.
