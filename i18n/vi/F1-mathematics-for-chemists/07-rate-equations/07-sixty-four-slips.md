---
title: Sáu mươi tư mảnh giấy
source: content/F1-mathematics-for-chemists/07-rate-equations/07-sixty-four-slips.md
source_hash: 91b34097
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi soạn bài này bằng một chương trình máy tính biết chơi trò chơi ấy. Chưa ai chơi nó trên bàn. Nếu bạn chơi, hãy cho chúng tôi biết bạn mất bao lâu.

## Câu hỏi

Đường cong là chuyện của cả một đám đông phân tử. Còn một phân tử riêng lẻ chẳng biết gì về đường cong. Nó ở lại, hoặc nó biến đổi, và sự tình cờ quyết định. Vậy sự tình cờ mù quáng có làm cho B lên rồi xuống được không? Và trong đó bạn có nhìn ra thứ tự của hai bước không?

Trước khi bắt đầu, hãy viết ra lời đoán của bạn. B đầy nhất ở lượt nào, và lúc ấy trong A còn bao nhiêu mảnh giấy?

::: lab lab:req-slips (Một chuỗi làm bằng mảnh giấy) {kind=home kit=kitchen materials=none}

Bạn cần một tờ giấy viết, một cây bút, một cái hộp có nắp to cỡ hộp giày, và một cái bàn. Thứ duy nhất phải dùng hết là giấy. Bài này mất khoảng 45 phút, và hai người làm thì nhanh hơn một người.

::: safety {ghs=none}

Bài này không có hoá chất nào.

- **Trẻ nhỏ:** mảnh giấy hoặc nắp bút có thể mắc trong họng một em nhỏ. Vì vậy hãy làm bài này ở nơi không có trẻ dưới sáu tuổi trong phòng, và không ai cho mảnh giấy hay nắp bút vào miệng. Nếu có người không thở được, hãy gọi ngay số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Ghi số vào đây trước khi bắt đầu: ______
- **Mép giấy:** giấy mới có thể cứa đứt da. Vì vậy hãy xé theo nếp gấp, và đừng kéo tờ giấy qua kẽ ngón tay.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng ra.
- **Vứt bỏ:** làm xong thì đếm lại các mảnh giấy. Cả 64 mảnh vào thùng giấy vụn, và không mảnh nào nằm lại trên sàn.

:::

**Làm các mảnh giấy.** Gấp đôi tờ giấy ba lần theo một chiều rồi mở ra. Làm như thế theo chiều kia. Bây giờ tờ giấy có $8 \times 8 = 64$ ô (@fig:req-slip-sheet). Chấm một chấm vào mỗi ô, tất cả ở cùng một mặt giấy. Rồi xé theo các nếp gấp.

**Thử các mảnh giấy.** Lắc cả 64 mảnh trong hộp đậy kín, đổ ra bàn và đếm số chấm bạn nhìn thấy. Làm ba lần rồi cộng ba con số. Nếu tổng nằm giữa 80 và 112 thì hai mặt của các mảnh giấy đủ ngang nhau. Nếu không, hãy ép phẳng chúng dưới một cuốn sách nặng rồi thử lại.

::: figure fig:req-slip-sheet {fig=f1-07-slip-sheet width=1}
Tờ giấy với các nếp gấp và 64 cái chấm, một mảnh giấy có chấm ở trên và một mảnh có chấm ở dưới, và phép thử. Khi 64 mảnh có hai mặt ngang nhau được tung ba lần, trung bình bạn thấy 96 chấm, và 98 trong 100 phép thử nằm giữa 80 và 112.
:::

**Luật chơi.** Đặt ba tờ giấy hoặc ba cái đĩa lên bàn và gọi chúng là A, B và C. Lúc đầu cả 64 mảnh giấy ở A. Một lượt chơi diễn ra như sau (@fig:req-slip-rules):

1. Lắc các mảnh giấy của *B* rồi đổ ra. Mảnh nào có chấm ở trên thì sang C. Các mảnh khác trở về B.
2. Lắc các mảnh giấy của *A* rồi đổ ra. Mảnh nào có chấm ở trên thì sang B. Các mảnh khác trở về A.
3. Đếm A, B và C, rồi viết các số ra. Cộng lại có được 64 không?

Lượt nào B cũng đi trước. Nếu không, một mảnh giấy có thể đi cả hai bước trong một lượt.

::: figure fig:req-slip-rules {fig=f1-07-slip-rules width=1}
Một lượt chơi. Tung các mảnh giấy của B trước, rồi đến các mảnh của A. Mảnh nào có chấm ở trên thì đi sang phải một chỗ.
:::

**Trò 1.** Chơi tám lượt theo luật này.

**Trò 2, bước thứ hai chậm.** Bây giờ một mảnh giấy chỉ rời B khi nó hiện chấm hai lần. Vậy hãy tung các mảnh của B, lấy những mảnh có chấm ở trên rồi tung chúng thêm lần nữa. Mảnh nào lại hiện chấm thì sang C, và tất cả các mảnh khác trở về B. Luật của A vẫn như cũ.

**Trò 3, thứ tự ngược lại.** Bây giờ A theo luật chậm, tung hai lần, và B theo luật nhanh, tung một lần. Bảng có ba cột cho mỗi trò.

| Lượt | 1: A | B | C | 2: A | B | C | 3: A | B | C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 64 | 0 | 0 | 64 | 0 | 0 | 64 | 0 | 0 |
| 1 | | | | | | | | | |
| 2 | | | | | | | | | |
| 3 | | | | | | | | | |
| 4 | | | | | | | | | |
| 5 | | | | | | | | | |
| 6 | | | | | | | | | |
| 7 | | | | | | | | | |
| 8 | | | | | | | | | |

Vẽ đồ thị cho ba cột của mỗi trò. Rồi so cột B của trò 2 với cột B của trò 3. Hãy so cả cột C của hai trò này.

:::

## So sánh

Hãy chơi trước. Rồi mới xem phần này.

**Trò 1 cho gì.** Trung bình mỗi lượt có một nửa của A đi, nên A là 64, 32, 16, 8 và cứ thế. B nhận nửa ấy và mất một nửa của những gì nó có. Chẳng hạn từ lượt 2 đến lượt 3, nó đi từ 32 đến $32 - 16 + 8 = 24$. Trong bảng, A và B là các số trung bình theo tính toán, còn hàng cuối là một lần chơi mô phỏng.

| Lượt | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 64 | 32 | 16 | 8 | 4 | 2 | 1 | 0,5 | 0,3 |
| B | 0 | 32 | 32 | 24 | 16 | 10 | 6 | 3,5 | 2 |
| B khi chơi | 0 | 30 | 37 | 28 | 20 | 10 | 5 | 4 | 2 |

@fig:req-slip-table vẽ lần chơi mô phỏng này theo từng mảnh giấy.

::: figure fig:req-slip-table {fig=f1-07-slip-table width=1}
Một lần chơi mô phỏng của trò 1, vẽ từng mảnh giấy. Mỗi mảnh giữ chỗ của mình trong hình vuông, và màu cho biết nó đang ở đâu. Hãy chọn một mảnh rồi theo dõi nó.
:::

Trong lần chơi này, B đầy nhất sau lượt 2. Thường thì đó là lượt 1 hoặc lượt 2. Chúng tôi cho một chương trình chơi trò này 20 000 lần, và trong 98 trên 100 lần, B lên cao nhất ở đó. Lúc ấy trong A vẫn còn khoảng 16 đến 32 mảnh giấy. Không lần chơi nào mà A đã rỗng khi B đầy nhất. Khi A rỗng thì B cũng đã gần cạn.

**Bạn có thể lệch bao nhiêu?** Lần tung nào cũng là tình cờ. Trong hơn hai phần ba số lần chơi, số mảnh trong B cách số trung bình tính được không quá 4 mảnh (@fig:req-slip-curves). Vậy 28 hay 36 ở lượt 1 không phải là lỗi.

::: figure fig:req-slip-curves {fig=f1-07-slip-curves width=1}
Số mảnh giấy trong B. Dải màu chứa hai phần ba ở giữa của 20 000 lần chơi mô phỏng, đường vẽ là số trung bình tính được, và các điểm là một lần chơi mô phỏng. Trái: trò 1. Phải: trò 2.
:::

**Trò 2.** Khi bước thứ hai chậm, B đầy hơn và cạn muộn hơn. Các số trung bình tính được là 32, 40, 38, 33, 26, 21, 16 và 12.

**Trò 3.** B nhận 16, 20, 19, 16, 13, 10, 8 và 6 mảnh giấy. Lượt nào cũng chỉ bằng một nửa trò 2. Nhưng cột C thì giống nhau ở cả hai trò, trung bình là 0, 8, 18, 28, 36, 42, 47 và 51. Mỗi mảnh giấy phải đợi một lần tung dễ và một lần tung khó, và lần nào đợi trước thì không ảnh hưởng gì đến lúc nó tới nơi. Đây chính là @der:req-swap làm bằng giấy. Ai chỉ nhìn C thì không phân biệt được hai trò.

## Từ các lượt chơi đến một công thức

Các mảnh giấy có công thức của riêng chúng. Sau $n$ lượt của trò 1, một mảnh giấy nằm trong B đã đi một lần, vào một trong $n$ lượt, và đã đứng yên trong mọi lượt khác. Mỗi lịch sử như thế có xác suất $(\tfrac12)^n$, và có $n$ lịch sử. Vậy tính trung bình
$$ \text{số mảnh trong B} = 64\,n\left(\tfrac12\right)^n. $$ {#eq:req-slips}
Thay $n = 4$, bạn được $64 \cdot 4/16 = 16$, như trong bảng. Hãy so công thức này với @eq:req-equal, tức là chuỗi có hai hằng số bằng nhau: số lượt đứng ở chỗ của $kt$, và $(\tfrac12)^n$ đứng ở chỗ của $\mathrm{e}^{-kt}$.

Có một điều không khớp. Ở đây B cao nhất bằng một nửa số mảnh giấy, còn với các phân tử thì nó là 36,8 phần trăm. Lí do nằm ở lượt chơi. Một mảnh giấy vừa đến B thì được yên cho đến lượt sau, còn một phân tử có thể đi bất cứ lúc nào. Hãy làm cho các bước nhỏ hơn, và sự khác nhau ấy mất dần. Nếu dùng xúc xắc, chỉ mặt sáu chấm mới cho mảnh giấy đi, thì B cao nhất là 40 phần trăm. Với khả năng 1 trên 100 thì là 37,0 phần trăm. Phương trình vi phân là giới hạn của một trò chơi có vô số lượt, và trong mỗi lượt khả năng đi nhỏ vô cùng.

## Thay đổi một điều

- Hãy bắt đầu với 16 mảnh giấy chứ không phải 64. Tỉ lệ trung bình trong B vẫn như cũ. Còn độ phân tán, tính bằng phần của tất cả các mảnh giấy, thì sao?
- Cộng các số của B trong bốn lần chơi, theo từng lượt, rồi chia cho bốn. Chúng đến gần các số trung bình tính được thêm bao nhiêu?
- Cho mảnh giấy của B có chấm *ở dưới* trở về A. Khi ấy không mảnh nào ở lại B quá một lượt. Hãy đoán cột A trước, rồi mới chơi.
