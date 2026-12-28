---
title: Tóm tắt
source: content/Q2-computational-chemistry/10-spectra-from-a-file/summary.md
source_hash: "4f919dee"
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:irn-summary đi từ cái tệp đến cái tên. Hãy che nửa bên phải lại và nói xem mỗi bước cần gì ở bạn.

::: figure fig:irn-summary {fig=q2-10-summary-from-file-to-name width=1}
Từ một tệp đến một cái tên. Bên trái là ánh sáng hồng ngoại, bên phải là các nguyên tử carbon. Đường đi thì giống nhau: tính, sửa bằng các phân tử đã biết, bỏ ra những gì không thể khớp, so mọi ứng viên.
:::

- *Một tệp chứa các vạch.* Mỗi chuyển động có một sóng và một cường độ. Đường cong đến từ một bề rộng do bạn chọn (@eq:irn-curve).
- *Gần như mọi sóng đều quá cao, và gần như cùng một phần.* Một hệ số hiệu chỉnh kéo chúng xuống (@def:irn-scale). Nó sửa hai sai số cùng một lúc: phương pháp, và thung lũng vốn không phải là cái bát (@sec:irn-two-gaps).
- *Một hệ số thuộc về phương pháp, bộ hàm và các phân tử của nó.* Hãy lấy một hệ số đã được khớp với những phân tử khác (@sec:irn-whose-factor).
- *Có những dải không bao giờ ở trong tệp:* dải hoạ âm, các tổng, cặp Fermi, chuyển động quay (@law:irn-no-band). Các dải O-H của một đám đông đứng thấp hơn các dải của một phân tử đứng một mình hàng trăm cm⁻¹.
- *Một độ chuyển dịch đến từ một độ chắn,* với một chất chuẩn (@law:irn-reference) hoặc với một đường thẳng qua các phân tử đã biết (@law:irn-line).
- *Những hạt nhân đổi chỗ nhanh cho nhau có một vạch ở chỗ trung bình* (@law:irn-fast-mean). Hãy lấy trung bình trên các lần quay của CH₃ và trên các hình dạng.
- *Một quyết định cần ba con số:* độ lệch của mỗi ứng viên, và độ phân tán của phương pháp trên các phân tử đã biết (@alg:irn-decide). Điểm số chọn ra kẻ khá nhất trong một danh sách, và nó không nói được danh sách ấy có đầy đủ không.

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| -------------------------------- | ------------ | ------------------------------ |
| $\varepsilon = \sum\frac{100}{\ln10}\frac{2S_k}{\pi w}\frac{1}{1+(\ldots)^2}$ | @eq:irn-curve | bạn nói rõ đã lấy bề rộng nào |
| $\tilde\nu_\mathrm{band}\approx f\omega$ | @eq:irn-scale | cùng phương pháp và bộ hàm, liên kết tương tự, không có liên kết hydrogen |
| $f = \sum\tilde\nu_i\omega_i/\sum\omega_i^2$ | @eq:irn-best-factor | các sóng cao được phép có trọng lượng hơn |
| $L = \sum a_ib_i/\sqrt{\sum a_i^2\sum b_i^2}$ | @eq:irn-likeness | phạm vi, hệ số và bề rộng đã được định trước |
| $\delta\approx\sigma_\mathrm{ref}-\sigma$ | @eq:irn-reference | cùng phương pháp và bộ hàm, các nguyên tử thuộc loại tương tự |
| $\delta = a - b\sigma$ | @eq:irn-line | nguyên tử chưa biết nằm trong phạm vi của các nguyên tử đã biết |

Những con số đáng thuộc lòng. Hệ số của HF/6-31G* là 0,90 và của B3LYP/6-31G* là 0,96. Độ phân tán 2 % là 34 cm⁻¹ ở 1700. Một cường độ 100 km/mol với bề rộng 20 cm⁻¹ cho một dải cao khoảng 140 L/(mol cm).

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\omega$ | sóng tính được, cm⁻¹ | @eq:irn-scale |
| $\tilde\nu$ | số sóng của ánh sáng hoặc của một dải, cm⁻¹ | @eq:irn-curve |
| $S$ | cường độ của một vạch, km/mol | @eq:irn-curve |
| $w$ | bề rộng của một dải ở nửa chiều cao, cm⁻¹ | @eq:irn-curve |
| $f$ | hệ số hiệu chỉnh, không có đơn vị | @def:irn-scale |
| $L$ | độ giống nhau của hai đường cong, từ 0 đến 1 | @def:irn-likeness |
| $\sigma$ | độ chắn, ppm | @def:irn-shielding |
| $\delta$ | độ chuyển dịch, ppm | @law:irn-reference |
| $s$ | độ phân tán của một phương pháp trên các phân tử đã biết | @alg:irn-decide |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Những phần nào của một đường cong tính được là do ai đó chọn? (@sec:irn-by-hand)
2. Vì sao một phương pháp hoàn hảo vẫn cần một hệ số nhỏ hơn 1? (@sec:irn-two-gaps)
3. Với hai cái chai, vì sao ta chỉ nhìn phần dưới 1600 cm⁻¹? (@sec:irn-score-limits)
4. Làm chất chuẩn, tetramethylsilane giỏi ở điều gì, và với những nguyên tử nào thì nó giúp được ít? (@sec:irn-reference)
5. Bạn gạch đi những hạt nhân nào trước khi tính một độ lệch? (@sec:irn-leave-out)
6. Ứng viên tốt nhất của bạn có độ giống nhau 0,95. Bạn vẫn chưa biết điều gì? (@sec:irn-sentence)
