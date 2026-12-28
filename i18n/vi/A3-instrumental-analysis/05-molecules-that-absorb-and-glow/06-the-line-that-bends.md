---
title: "title: Đường thẳng bị cong"
source: content/A3-instrumental-analysis/05-molecules-that-absorb-and-glow/06-the-line-that-bends.md
source_hash: b3f9cfff
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là mười dung dịch chuẩn của một chất phát huỳnh quang. Việc của bạn là tìm chỗ đường thẳng chấm dứt. Bạn chỉ cần một cây bút chì, một tờ giấy kẻ ô và một thứ để tính.

**Hãy viết ra một dự đoán.** Nồng độ của dung dịch chuẩn đầu và cuối khác nhau 50 lần. Ánh huỳnh quang của chúng khác nhau bao nhiêu lần: 50, nhiều hơn, hay ít hơn?

::: lab lab:glw-line-that-bends (Đường thẳng chấm dứt ở đâu?) {kind=activity materials=none}
**Chưa có người nào làm thử.** Chúng tôi đã tính các con số và điều sẽ hiện ra. Bạn chỉ làm việc với các con số và giấy: không cần đèn, không cần hoá chất, không cần đồ thuỷ tinh.

Đây là một *mô hình*. Máy tính đã lấy quy tắc của @eq:glw-full cho một cuvette 1 cm và thêm vào một độ phân tán 0,4 phần trăm. Độ hấp thụ được "đo" cho ba trong mười dung dịch.

| Dung dịch chuẩn | Nồng độ, mg/L | Ánh huỳnh quang | Độ hấp thụ |
| --: | --: | --: | --: |
| 1 | 0,2 | 19,8 | |
| 2 | 0,5 | 49,3 | |
| 3 | 1,0 | 98,4 | |
| 4 | 1,5 | 144,4 | |
| 5 | 2,0 | 192,4 | 0,033 |
| 6 | 3,0 | 280,8 | |
| 7 | 4,0 | 372,5 | |
| 8 | 5,0 | 455,3 | 0,083 |
| 9 | 7,0 | 617,2 | |
| 10 | 10,0 | 828,9 | 0,167 |

Table: Mười dung dịch chuẩn, một mô hình. Mẫu trắng cho 0.

1. **Vẽ mười điểm.** Đặt nồng độ trên trục ngang và ánh huỳnh quang trên trục đứng. Bạn có thấy chỗ cong nào không?
2. **Tìm vạch thẳng của các dung dịch loãng.** Cộng ánh huỳnh quang của các dung dịch 1 đến 3 rồi chia cho tổng nồng độ của chúng. Đó là độ dốc của một vạch thẳng đi qua gốc.
3. **Tính phần hụt.** Với mỗi dung dịch: lấy độ dốc nhân nồng độ, trừ đi ánh huỳnh quang. Rồi chia cho độ dốc nhân nồng độ. Viết kết quả bằng phần trăm vào @fig:glw-lab-sheet.
4. **Tìm giới hạn.** Hãy tìm chỗ phần hụt vượt quá 5 phần trăm. Nó nằm giữa hai dung dịch nào?
5. **Hỏi độ hấp thụ.** @eq:glw-short nói rằng phần hụt là $1{,}15\,A$. Hãy tính nó cho ba dung dịch có độ hấp thụ.
6. **Giờ đến một mẫu.** Có người đã pha loãng một thứ đồ uống 10 lần và đọc được ánh huỳnh quang 575. Vạch thẳng của bạn cho nồng độ nào? Các dung dịch 8 và 9 cho nồng độ nào, khi bạn đi thẳng từ điểm này đến điểm kia? Cả thảy nên pha loãng thứ đồ uống ấy bao nhiêu lần?
:::

::: figure fig:glw-lab-sheet {fig=a3-05-lab-sheet-of-glow width=1}
Tờ giấy cho bước 3. Mười điểm của bạn đặt vào đây. Đường nét đứt là giới hạn 5 phần trăm.
:::

## Cùng tính {#sec:glw-lab-line}

Hãy làm xong phần của mình rồi mới đọc tiếp.

**Chỗ cong.** Các ánh huỳnh quang khác nhau 42 lần, không phải 50. Trên hình vẽ, hầu như không thấy điều đó. Điểm cuối nằm thấp, và con mắt bỏ qua cho nó.

**Độ dốc.** $(19{,}8 + 49{,}3 + 98{,}4)/(0{,}2 + 0{,}5 + 1{,}0) = 167{,}5/1{,}7 = 98{,}5$ cho một mg/L.

**Phần hụt,** tính bằng phần trăm của đường thẳng:

| Nồng độ | 0,2 | 0,5 | 1,0 | 1,5 | 2,0 | 3,0 | 4,0 | 5,0 | 7,0 | 10,0 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| hụt, % | −0,5 | −0,1 | 0,1 | 2,3 | 2,3 | 5,0 | 5,5 | 7,6 | 10,5 | 15,8 |

Table: Mười dung dịch chuẩn hụt bao nhiêu so với đường thẳng của ba dung dịch đầu.

Lúc đầu chỉ có độ phân tán. Từ 1,5 mg/L trở đi, tất cả cùng một dấu, và phần hụt lớn dần. Mức 5 phần trăm nằm gần 3 mg/L, ở dung dịch 6. *Phần còn lại cho thấy trong một hàng điều mà hình vẽ giấu đi.*

**Độ hấp thụ** báo trước 3,8 phần trăm, 9,5 phần trăm và 19 phần trăm. Thế là nhiều hơn bạn tìm được, vì hai lí do. Công thức chỉ có số hạng đầu, và ở 0,167 nó nói hơi quá. Và chính đường thẳng của bạn cũng đã cong: dung dịch chuẩn 1 mg/L đã hụt 1,9 phần trăm, nên độ dốc của bạn nhỏ đi chừng 1,5 phần trăm.

**Mẫu.** Đường thẳng cho $575/98{,}5 = 5{,}8$ mg/L, vậy trong nước tonic là 58. Giữa các dung dịch 8 và 9 bạn tìm được $5 + 2 \times (575 - 455{,}3)/(617{,}2 - 455{,}3) = 6{,}5$ mg/L, vậy trong nước tonic là 65. Đường thẳng cho kết quả thấp đi 10 phần trăm.

Muốn xuống dưới 3 mg/L, thứ nước ấy cần được pha loãng cả thảy hơn 22 lần. Hãy lấy 25 hoặc 30. Máy tính làm ra các con số đã dùng 65. Pha loãng 30 lần, nó sẽ cho ánh huỳnh quang 208, và đường thẳng nói $208/98{,}5 \times 30 = 63$. Thế là tốt hơn, mà vẫn thấp đi 3 phần trăm. *Pha loãng làm sai số nhỏ đi. Nó không làm sai số bằng 0.*

## Thay đổi một điều {#sec:glw-lab-line-change}

Lần này hãy đặt đường thẳng qua *cả* mười điểm, và cho nó đi qua gốc. Giờ phần hụt là bao nhiêu? Bạn thấy các dung dịch loãng có vẻ thừa ánh huỳnh quang, còn các dung dịch đậm thì thiếu. Trong hai bức hình, bạn sẽ đưa bức nào cho người muốn biết đường thẳng chấm dứt ở đâu?
