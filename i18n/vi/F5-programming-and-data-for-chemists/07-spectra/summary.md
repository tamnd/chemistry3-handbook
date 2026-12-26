---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/07-spectra/summary.md
source_hash: f9ff6114
translator: agent:vi-2026-12
reviewed_by: ""
---

Bốn lựa chọn đứng giữa đầu dò và trang giấy. @fig:fou-summary xếp chúng theo thứ tự lúc ta chọn.

::: figure fig:fou-summary {fig=f5-07-summary-spectra width=1}
Từ ánh sáng đến trang giấy: bản ghi dài bao nhiêu, đọc dày bao nhiêu, kết thúc êm đến đâu, và làm trơn thế nào. Dưới mỗi lựa chọn là cái mua được và cái giá phải trả.
:::

1. *Phép biến đổi hỏi từng sóng: trong này có bao nhiêu phần của bạn?* Nó nhân các số đo với một sóng rồi cộng lại. Những sóng không khớp tự triệt tiêu (@def:fou-dft). Không mất gì cả, và lối về trả lại đúng các số đo (@law:fou-there-and-back).
2. *Đầu dò chưa bao giờ thấy cái phổ.* Nó thấy mọi màu cùng một lúc, ở lần lượt từng hiệu đường đi (@def:fou-interferogram). Phần còn lại do một chương trình làm ra (@mis:fou-what-the-detector-saw).
3. *Độ dài tách các vạch, còn bước đo định ra sóng nhanh nhất.* Bản ghi đến $L$ cho độ rộng khoảng $1/L$ (@der:fou-length-and-line). Sóng nhanh hơn nửa nhịp đọc hiện ra ở một chỗ sai, và không có gì báo cho bạn (@law:fou-half-the-rate). Thêm số 0 ở cuối thì cả hai chuyện đều không đỡ hơn (@mis:fou-zeros-sharpen).
4. *Chân, nhiễu và độ rộng đổi được cho nhau.* Kết thúc êm lấy đi các chân và làm vạch rộng ra (@ex:fou-windows). Làm trơn lấy đi nhiễu và độ cao, còn diện tích thì để nguyên (@ex:fou-smooth). Chỉ có thêm ánh sáng mới đem lại điều gì mới (@law:fou-many-scans).

Vậy khi thấy một phổ, hãy hỏi bốn con số của nó trước khi hỏi các vạch có nghĩa gì. Một trang giấy trung thực ghi sẵn bốn số ấy dưới trục.

## Công thức

| Công thức | Dùng để làm gì | Khi nào nó hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $Y_j = \sum_n y_n\,\mathrm{e}^{-\mathrm{i}2\pi jn/N}$ | trong $N$ số đo có bao nhiêu phần của sóng $j$ vòng | khi các bước không đều; chương trình khác có thể dùng hệ số khác |
| $\text{nửa nhịp đọc} = 1/(2\Delta x)$ | sóng nhanh nhất còn giữ đúng chỗ | khi có sóng nhanh hơn mà không ai lọc chúng đi từ trước |
| $\text{độ rộng} = 0{,}603/L$, kết thúc gắt | vạch hẹp nhất mà một bản ghi cho thấy được | khi bản thân các vạch đã rộng hơn |
| $\text{độ rộng} = 1{,}000/L$, cửa sổ Hann | như trên, với kết thúc êm | như trên |
| $s_n = s_1/\sqrt n$ | nhiễu sau $n$ lượt quét | khi thiết bị trôi |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $N$, $n$ | có bao nhiêu số đo; vị trí của một số đo, kể từ 0 | @sec:fou-multiply-and-add |
| $j$ | số vòng đầy trong cả bản ghi | @sec:fou-multiply-and-add |
| $Y_j$ | mũi tên ứng với $j$ vòng, theo đơn vị của các số đo | @sec:fou-clock-hands |
| $x$, $\Delta x$ | hiệu đường đi; bước từ số đo này đến số đo sau, cm | @sec:fou-two-ways |
| $L$ | hiệu đường đi lớn nhất trong bản ghi, cm | @sec:fou-burst |
| $\tilde\nu$ | số sóng trong một xentimét, cm⁻¹ | @sec:fou-two-ways |
| $w(x)$ | trọng số của một cửa sổ, từ 0 đến 1 | @sec:fou-three-windows |
| $s_n$ | nhiễu sau $n$ lượt quét | @sec:fou-many-scans |
| `complex128` | ô chứa hai số thập phân, tức là một mũi tên | @sec:fou-forward |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai mới trả lời. Trong ngoặc là mục để bạn quay lại xem.

1. Vì sao các tích tự triệt tiêu khi bạn hỏi về một sóng không có trong đó? (@sec:fou-multiply-and-add)
2. Vì sao có một cú vọt ở giữa bản ghi? (@sec:fou-burst)
3. Hai vạch không chịu tách ra. Bạn đổi cái gì, độ dài hay bước đo? (@sec:fou-plan)
4. Một sóng 90 vòng được đọc 100 lần trong một giây. Bạn thấy gì, và vì sao không chương trình nào nhận ra? (@sec:fou-step)
5. Kết thúc êm mua được gì, và phải trả giá gì? (@sec:fou-three-windows)
6. Trung bình với năm điểm liền nhau để nguyên cái gì? (@sec:fou-cost)
