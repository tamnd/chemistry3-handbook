---
title: Hai cách đếm
source: content/B2-metabolism-and-bioenergetics/08-fats-and-ketones/07-two-ways-to-count.md
source_hash: d333997b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các giá trị nhiệt là số đo thật, và một tác tử AI lấy chúng từ các trang của NIST Chemistry WebBook. Chưa có người nào so các dòng này với các trang ấy, và chưa có người đọc nào làm bài này giúp chúng tôi.

## Câu hỏi {#sec:ket-data-lab}

Các nhà hoá học đốt bảy acid béo trong một bình thép kín và đo nhiệt. Một tế bào tháo cũng những acid ấy ra và làm ra ATP. *Trong phần nhiệt của mỗi $\ce{CH2}$, tế bào bắt lại được bao nhiêu?*

::: lab lab:ket-two-ways-to-count (Bảy ngọn lửa và một đường thẳng) {kind=data data=fatty-acids-burned}

Bạn cần bút chì, giấy kẻ ô và máy tính bỏ túi. Bài này mất khoảng 40 phút.

| Số nguyên tử carbon | Nhiệt cháy tính bằng kJ/mol | Độ không đảm bảo |
| ---: | ---: | ---: |
| 8 | 4799,9 | 0,8 |
| 10 | giấu đi | 0,9 |
| 12 | 7377,0 | 0,9 |
| 14 | giấu đi | 1,4 |
| 16 | 9977,2 | 1,6 |
| 18 | giấu đi | 1,9 |
| 20 | 12 574,2 | 1,5 |

Mọi acid đều tính ở thể lỏng, và mọi con số đều của cùng một nhóm nghiên cứu [@nistfattyacids2026].

1. **Dự đoán.** Bốn điểm có nằm trên một đường thẳng không? Đường ấy có phải đi qua số không không?
2. **Độ dốc.** Lấy con số đầu và con số cuối. Mỗi $\ce{CH2}$ thêm vào bao nhiêu kJ/mol?
3. **Nói trước.** Dùng đường thẳng của bạn để nói các acid có 10, 14 và 18 nguyên tử carbon cho bao nhiêu. Hãy ghi ba con số trước khi đọc tiếp.
4. **ATP.** Theo @eq:ket-atp-of-a-chain, mỗi $\ce{CH2}$ cho 7 ATP. Lấy 30,5 kJ/mol cho một ATP. Đó là phần nào của nhiệt?
5. **Nhìn lại.** Ý đầu tiên của bạn là gì? Phần ấy có phụ thuộc vào chiều dài của mạch không?

:::

## Chúng tôi được gì

*Độ dốc.* Tính từ hai đầu, nó là $(12\,574{,}2 - 4799{,}9)/12 = 647{,}9$ kJ/mol. Một đường thẳng qua cả bốn điểm có độ dốc 648,1.

::: figure fig:ket-two-counts {fig=b2-08-two-ways-to-count width=1}
Bên trái là nhiệt đo được của bảy acid béo theo chiều dài của chúng, với đường thẳng qua bốn acid. Bên phải là ba acid bị giấu nằm cách đường ấy bao xa. Giá trị đo: N. Adriaanse, H. Dekker và J. Coops 1965, lấy từ NIST Chemistry WebBook [@nistfattyacids2026]. Chúng tôi bỏ dấu trừ và thêm đường thẳng.
:::

*Các số bị giấu.*

| Số nguyên tử carbon | Đường của chúng tôi | Đo được | Độ lệch |
| ---: | ---: | ---: | ---: |
| 10 | 6089,8 | 6079,3 | −10,5 |
| 14 | 8682,1 | 8676,7 | −5,4 |
| 18 | 11 274,4 | 11 280,1 | +5,7 |

Các độ lệch đều dưới 0,2 phần trăm. Nhưng chúng lớn gấp vài lần độ không đảm bảo ghi trên trang. Lỗi ở đường thẳng hay ở các con số? Khi mạch dài ra, ba độ lệch đi từ âm sang dương. Có lẽ đường thật hơi cong. Có lẽ các acid không tinh khiết như nhau. Bảy con số không nói được điều đó.

*Phần bắt lại.* 7 ATP là $7 \times 30{,}5 = 213{,}5$ kJ, và $213{,}5/648{,}1 = 0{,}33$. *Tế bào bắt lại khoảng một phần ba nhiệt của mỗi $\ce{CH2}$.* Với cả phân tử palmitic acid thì là $106 \times 30{,}5/9977 = 0{,}32$. Với glucose, từ 30 đến 32 ATP, thì là 0,33 đến 0,35. Hai thứ nhiên liệu được bắt lại gần như tốt ngang nhau.

**Số liệu nói gì.** Mỗi $\ce{CH2}$ thêm vào cùng một lượng nhiệt, chỉ sai khác một phần nhỏ của một phần trăm. Đó là điều ta chờ đợi khi mỗi nhóm có cùng những liên kết và cùng những hàng xóm.

**Số liệu không nói gì.** Chúng không nói gì về ATP. Con số 7 đến từ sổ sách của @sec:ket-seven-cuts. Còn 30,5 kJ/mol thuộc về trạng thái chuẩn. Trong một tế bào thật, ATP đáng giá hơn, trong hồng cầu là khoảng 55 kJ/mol. Với con số này, phần bắt lại là 0,59. Một phần trăm không kèm điều kiện của nó thì chỉ là một nửa con số. (Ngoài ra, chúng tôi chia một năng lượng Gibbs cho một nhiệt. Với những nhiên liệu như thế này, hai đại lượng gần bằng nhau.)

**Cái bẫy của bảng trộn.** Với hexadecanoic acid, cùng trang ấy có một con số thứ hai cho thể lỏng, của một nhóm khác: 10 028,6 kJ/mol. Nó lớn hơn 51 kJ/mol, khoảng ba mươi lần độ không đảm bảo mà mỗi nhóm đưa ra. Nếu bạn lấy số này cho 16 và số của chúng tôi cho 14 thì hai $\ce{CH2}$ ở giữa sẽ có vẻ như cho mỗi nhóm 676. *Một hiệu nhỏ giữa hai số lớn chỉ đáng tin khi cả hai số từ cùng một nơi mà ra.*

**Đổi một thứ.** Hãy tính độ dốc chỉ từ 8 và 12, rồi chỉ từ 16 và 20. Hai độ dốc khác nhau bao nhiêu? Điều này nói gì với bạn về chữ số cuối của 648,1?
