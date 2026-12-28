---
title: Mười giờ cho năm câu hỏi
source: content/Q2-computational-chemistry/02-the-map-of-methods/07-cards-on-the-map.md
source_hash: "5e5683e6"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một hoạt động trên giấy.** Nó mất khoảng 40 phút, làm một mình hoặc trong nhóm nhiều nhất bốn người. Chưa có người nào làm thử nó cho chúng tôi.

## Câu hỏi

Bạn có mười giờ của một bộ xử lí và năm câu hỏi. Bạn có trả đủ cho cả năm không, và các câu trả lời có đủ tốt không?

::: lab lab:lev-cards-on-the-map (Chín tấm thẻ và mười giờ) {kind=activity materials=none}

Bạn cần giấy, kéo, một cây bút chì và một máy tính bỏ túi. Không có gì trong hoạt động này làm bạn bị thương được, nếu bạn cẩn thận với cái kéo.

**Làm các tấm thẻ.** Cắt chín tấm thẻ và chép lên mỗi tấm một dòng của bảng. Thời gian là của một năng lượng của ethanol. Chúng tôi nghĩ ra các thời gian này cho trò chơi, để bạn cộng được chúng. Luỹ thừa là luỹ thừa trong @law:lev-scaling. Sai số là độ lớn trung bình với mười lăm phản ứng của @fig:lev-errors.

| Thẻ | Thời gian cho ethanol | Luỹ thừa $p$ | Sai số, kJ/mol |
| --- | ---: | ---: | ---: |
| HF/STO-3G | 1 s | 4 | 135 |
| B3LYP/6-31G* | 20 s | 4 | 43 |
| HF/cc-pVTZ | 1 min | 4 | 28 |
| PBE/cc-pVTZ | 1 min | 3 | 25 |
| B3LYP/cc-pVTZ | 2 min | 4 | 17 |
| ωB97X-D/cc-pVTZ | 2 min | 4 | 17 |
| MP2/cc-pVTZ | 3 min | 5 | 8,5 |
| CCSD(T)/cc-pVDZ | 5 min | 7 | 30 |
| CCSD(T)/cc-pVTZ | 3 h | 7 | 9,0 |

**Xếp bản đồ.** Đặt các tấm thẻ lên bàn. Sang phải là bộ hàm, bộ nhỏ ở bên trái. Lên trên là phương pháp, HF ở dưới cùng. So với @fig:lev-lab.

**Đoán.** Bạn nghĩ mình sẽ dùng hai tấm thẻ nào nhiều nhất? Hãy viết ra.

**Năm đơn hàng.** Với mỗi đơn hàng, hãy chọn một tấm thẻ. Giá là thời gian trên thẻ, nhân với thừa số của kích thước, nhân với số năng lượng. Thừa số ấy là $s^p$, trong đó $s$ nói phân tử lớn gấp mấy lần ethanol, còn $p$ là luỹ thừa trên thẻ.

| Đơn hàng | Câu hỏi | Kích thước $s$ | Số năng lượng | Sai số cho phép |
| --- | --- | ---: | ---: | --- |
| 1 | một phản ứng của các phân tử nhỏ | 1 | 4 | 10 kJ/mol |
| 2 | vẫn phản ứng ấy, với phân tử lớn gấp đôi | 2 | 4 | 20 kJ/mol |
| 3 | nhìn qua lần đầu 100 phân tử nhỏ | 1 | 100 | 45 kJ/mol |
| 4 | hai mạch nằm cạnh nhau | 2,5 | 3 | phải có lực hút tầm xa |
| 5 | một liên kết bị kéo ra rất xa | 1 | 10 | bạn tự xem |

**Trả tiền.** Cộng năm cái giá lại. Nếu tổng vượt quá mười giờ, hãy đổi một tấm thẻ rồi tính lại.

:::

::: figure fig:lev-lab {fig=q2-02-lab-cards-on-the-map width=1}
Các tấm thẻ của @lab:lev-cards-on-the-map trên bản đồ của chúng. Hai tấm nằm trong cùng một ô, vì cả hai đều là phiếm hàm lai trong cùng một bộ hàm. Con số trên mỗi tấm là sai số của nó.
:::

## So sánh

Hãy tự làm trước đã. Đây là một cách trả.

| Đơn hàng | Thẻ | Giá |
| ---: | --- | --- |
| 1 | MP2/cc-pVTZ | $4 \times 3 = 12$ min |
| 2 | ωB97X-D/cc-pVTZ | $4 \times 2 \times 2^4 = 128$ min |
| 3 | B3LYP/6-31G* | $100 \times 20\ \text{s} = 33$ min |
| 4 | ωB97X-D/cc-pVTZ | $3 \times 2 \times 2{,}5^4 = 234$ min |
| 5 | không thẻ nào | 0 |

Tổng là 407 min, tức 6,8 giờ. Vẫn còn hơn ba giờ.

**Ở đây tấm thẻ đắt nhất là một món mua hớ.** CCSD(T)/cc-pVTZ sẽ tốn 12 giờ cho đơn hàng 1, nhiều hơn số giờ bạn có. Theo mười lăm phản ứng của chúng ta, nó không tốt hơn MP2.

**Đơn hàng 4 có hai tấm thẻ hợp.** MP2 cũng có lực hút tầm xa. Nhưng với luỹ thừa 5, nó tốn $3 \times 3 \times 2{,}5^5 = 879$ min, gần 15 giờ. Hai tấm thẻ của CCSD(T) cũng biết lực hút tầm xa, và với luỹ thừa 7 thì chúng còn đắt hơn nữa.

**Đơn hàng 5 là một cái bẫy.** Không tấm thẻ nào tốt cho một liên kết bị kéo ra rất xa, vì cả chín đều bắt đầu bằng một định thức (@law:lev-one-determinant). Câu trả lời đúng là giữ tiền lại.
