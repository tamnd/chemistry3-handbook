---
title: Ba sóng trên giấy
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/06-three-waves-on-paper.md
source_hash: 636ec727
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập kế hoạch cho bài thực hành này trên giấy, và một chương trình đã kiểm tra các phép cộng. Chưa có ai cầm bút chì làm nó giúp chúng tôi.

## Câu hỏi {#sec:ftr-paper-question}

Một bảng có một tín hiệu ở 16 chỗ, mỗi µm của $\delta$ một chỗ. Trong đó có một hoặc hai màu của ba màu. *Những màu nào, và chúng sáng bao nhiêu?*

Bạn là máy tính của cái máy. Trước khi bắt đầu, hãy viết ra hai dự báo:

- Với một màu *không* có trong ánh sáng, tổng sẽ là ______.
- Nếu chỉ dùng nửa đầu của bảng, câu trả lời sẽ ______ (như cũ, tốt hơn, kém hơn).

::: lab lab:ftr-three-waves (Những sóng nào ở bên trong?) {kind=activity materials=none}

Bạn cần một cây bút chì, và một máy tính bỏ túi nếu thích. Công việc mất khoảng nửa giờ. Hai người thì nhanh hơn: một người nhân, người kia cộng.

::: figure fig:ftr-lab-sheet {fig=p5-12-lab-three-waves-sheet width=1}
Tờ phiếu. Tín hiệu được tính ra cho bài này và làm tròn đến số nguyên. Các sóng thử được làm tròn đến một chữ số sau dấu phẩy. Ba cột xám là của bạn.
:::

1. Trong 16 µm, sóng thử A có 2 sóng trọn, B có 3 và C có 4. Hãy tính ba số sóng trước. Một xentimét có 10 000 µm.
2. Ở mỗi hàng, nhân tín hiệu với giá trị của A rồi viết tích vào cột xám. Hãy để ý các dấu.
3. Làm như vậy cho B và cho C.
4. Cộng từng cột xám. Rồi chia mỗi tổng cho 8, vì một sóng có độ cao 1, nhân với chính nó, cho 8 trên 16 chỗ.
5. Những màu nào có trong ánh sáng? Các sóng của chúng cao bao nhiêu?
6. *Phép thử.* Hãy dựng lại tín hiệu: ở mỗi hàng, cộng các sóng mà bạn đã tìm thấy, mỗi sóng với độ cao của nó. Kết quả có khớp với cột đầu tiên, nếu bỏ qua việc làm tròn không?
7. *Nửa quãng đường.* Bây giờ chỉ cộng các tích của tám hàng đầu, rồi chia cho 4. Cái máy nói gì về ba màu nếu gương quay đầu sớm như thế?

:::

## Chúng tôi tìm thấy gì {#sec:ftr-paper-found}

Hãy làm phần của bạn trước.

| | A | B | C |
| --- | ---: | ---: | ---: |
| Số sóng, cm⁻¹ | 1250 | 1875 | 2500 |
| Tổng của cả 16 tích | 0 | 78,4 | 48 |
| Chia cho 8 | 0 | 9,8 | 6 |
| Tổng của 8 tích đầu | 10 | 45,2 | 34 |
| Chia cho 4 | 2,5 | 11,3 | 8,5 |

**Các màu B và C có trong ánh sáng, còn A thì không.** Tín hiệu đã được làm với độ cao 10 cho B và 6 cho C (@fig:ftr-lab-sum). Bạn tìm thấy 9,8 thay vì 10, vì sóng thử chỉ có một chữ số sau dấu phẩy. Đó là sai số của *phép tính*, và thêm chữ số thì nó mất đi.

::: figure fig:ftr-lab-sum {fig=p5-12-lab-the-sum width=1}
Hai sóng có trong tín hiệu, và tổng của chúng. Các chấm là những con số trên phiếu. Tính ra.
:::

*Còn dự báo thì sao?* Với một màu không có mặt, tổng bằng 0. Các tích thì không bằng 0, bạn cứ nhìn mà xem: trong đó có những số 6 và một số 16. Chúng triệt tiêu nhau. Đó là điều cốt lõi. Tổng không nói "ở đây không có gì". Nó nói "phần thuận và phần chống bằng nhau".

*Còn với nửa quãng đường?* Bây giờ A được 2,5, dù không có ánh sáng nào của màu này. B và C đều cao quá. Tám chỗ đầu tiên dài 8 µm. Theo @eq:ftr-way, chúng tách được các màu cách nhau 1250 cm⁻¹, mà ba màu của chúng ta chỉ cách nhau 625. Vì vậy một phần của B và C tràn sang A. Không ai làm sai phép tính. Tín hiệu quá ngắn so với câu hỏi.

**Nếu có gì không ổn.** Tổng cho A của bạn không bằng 0: hãy tìm một dấu trừ bị bỏ quên, thường nhất là ở các hàng 5, 6 và 13. Phép thử ở bước 6 chỉ sai ở một hàng: bạn đã nhầm ở hàng ấy. Nó sai ở mọi hàng: bạn đã quên chia cho 8.

**Thay đổi một điều.** Hãy tự chọn hai độ cao, làm một tín hiệu của A và C, rồi đưa cho người khác. Họ có tìm ra các con số của bạn không?
