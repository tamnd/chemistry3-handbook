---
title: Tóm tắt
source: content/M2-solid-state-chemistry/05-reading-a-structure/summary.md
source_hash: c35b8a81
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai thứ bột trắng nằm trong hai cái đĩa, và một thứ thiếu hai vạch. Bây giờ bạn biết chỗ trống ấy nói gì. Nó không nói rằng thiếu các mặt phẳng. Nó nói rằng với tia X, hai ion trông giống nhau.

::: figure fig:pdr-summary {fig=m2-05-summary-reading width=1}
Lối đi qua chương này. Năm bước dẫn từ một góc đến các ion trong cái hộp, và bước thứ sáu là một câu hỏi.
:::

- *Bột có đủ mọi hướng.* Các đốm của nó nối thành vòng, và một đầu dò biến các vòng thành vạch (@def:pdr-powder-pattern).
- *Trục là một góc.* Một bước sóng đi vào và chính nó đi ra. Đó không phải là phổ (@sec:pdr-not-a-spectrum).
- *Một góc cho một khoảng cách*, và bậc đi vào trong các chỉ số (@eq:pdr-bragg-indices).
- *Khối lập phương cho những số nguyên.* Đơn giản 1, 2, 3, 4, 5, 6, 8. Tâm khối 2, 4, 6, 8. Tâm mặt 3, 4, 8, 11, 12, 16 (@sec:pdr-squares-that-add).
- *Gán chỉ số bằng những vạch đầu, đo bằng những vạch cuối* (@sec:pdr-last-line).
- *Cường độ là một tổng của các sóng.* Ở muối, các vạch chẵn cộng các ion và các vạch lẻ trừ chúng (@der:pdr-salt).
- *Hai kiểu im lặng.* Sự tắt hệ thống thuộc về mạng. Các vạch lẻ của $\ce{KCl}$ im lặng do tình cờ, chỉ còn nửa phần trăm (@sec:pdr-missing-for-a-reason).
- *Hạt nhỏ, vạch rộng* (@law:pdr-width). *Thuỷ tinh có một cái bướu* (@sec:pdr-a-hump).
- *Không có vạch không phải là bằng chứng.* Lượng rất nhỏ, thuỷ tinh, nguyên tử nhẹ và tay trái hay phải đều trốn được (@sec:pdr-cannot-say).
- *Một tệp là một lời khẳng định.* Hãy hỏi những con số nào được tự do, sai số lớn bao nhiêu, và nó khớp tốt đến đâu (@def:pdr-crystallographic-record).
- *Hai bài thực hành.* Hai danh sách từ năm 1953 cho hai ô mạng (@lab:pdr-salt-and-potash). Ba vạch phân biệt được sáu chất rắn (@lab:pdr-three-lines-on-tracing-paper).

## Các công thức

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\lambda = 2d_{hkl}\sin\theta$ | @eq:pdr-bragg-indices | một bước sóng; bậc nằm trong các chỉ số |
| $d_{hkl} = a/\sqrt{h^2+k^2+l^2}$ | @eq:pdr-cube-distance | ô mạng là khối lập phương |
| $\Delta a/a = -\Delta\theta/\tan\theta$ | @eq:pdr-error-edge | sai số nhỏ, tính bằng radian |
| $F_{hkl} = \sum_j f_j\cos 2\pi(hx_j+ky_j+lz_j)$ | @eq:pdr-structure-factor | ô mạng có tâm đối xứng ở đỉnh |
| $F = 4(f_- \pm f_+)$ | @eq:pdr-salt | cấu trúc của muối; cộng khi chẵn, trừ khi lẻ |
| $\beta \approx 0{,}9\,\lambda/(L\cos\theta)$ | @eq:pdr-width | một ước lượng; đã trừ bề rộng của dụng cụ |
| $R = \sum\lvert F_\text{đo} - F_\text{tính}\rvert/\sum F_\text{đo}$ | @eq:pdr-r-value | cả hai trên cùng một thang, bỏ dấu |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\theta$, $2\theta$ | góc với các mặt phẳng, góc với tia đi thẳng, tính bằng độ | @sec:pdr-ring-to-line |
| $\lambda$ | bước sóng, pm | @sec:pdr-bragg-once-more |
| $d_{hkl}$ | khoảng cách của các mặt phẳng $(hkl)$, pm | @sec:pdr-where-n-went |
| $a$, $c$ | các cạnh của ô mạng, pm | @sec:pdr-list-becomes-ruler |
| $N$ | tổng $h^2+k^2+l^2$, không có đơn vị | @sec:pdr-squares-that-add |
| $f$ | một nguyên tử tán xạ mạnh đến đâu, tính bằng electron | @sec:pdr-two-arrows |
| $F_{hkl}$ | thừa số cấu trúc, tính bằng electron | @sec:pdr-two-arrows |
| $\beta$, $L$ | bề rộng ở nửa độ cao tính bằng radian, bề dày của hạt tính bằng nm | @sec:pdr-few-planes |
| $R$ | độ lệch của một cấu trúc, không có đơn vị | @sec:pdr-r-value |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau đây một ngày. Câu nào không nhớ ra thì trở lại mục ghi trong ngoặc.

1. Vì sao một tinh thể cho các đốm còn một thứ bột cho các vòng? (@sec:pdr-one-crystal)
2. Khối lập phương tâm mặt có dãy số nào, và vì sao không bao giờ có số 7? (@sec:pdr-squares-that-add)
3. Muốn tìm cạnh thì vì sao vạch cuối là vạch tốt nhất? (@sec:pdr-last-line)
4. Ở vạch 111, chuyện gì xảy ra trong các mặt phẳng của muối? (@sec:pdr-planes-between)
5. Sự tắt hệ thống khác với sự thiếu do tình cờ ở chỗ nào? (@sec:pdr-missing-for-a-reason)
6. Hãy nêu bốn điều mà một giản đồ không cho biết. (@sec:pdr-cannot-say)
