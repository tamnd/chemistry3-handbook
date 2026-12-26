---
title: Tóm tắt
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/summary.md
source_hash: 618ae0a8
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba dải của nước, và bốn dải của ammonia ở nơi bạn nghĩ là có sáu. Bây giờ bạn tìm được cả hai con số bằng một hình vẽ và một cái bảng. @fig:wig-summary có cả con đường ấy trên một trang.

::: figure fig:wig-summary {fig=f7-08-summary-count-wiggles width=1 interactive=summary-count-wiggles}
Từ hình dạng đến các hàng của các dao động, cho một phân tử do bạn chọn.
:::

1. *Ba mũi tên trên mỗi nguyên tử, trừ phần dời chỗ, trừ phần quay.* Còn lại $3N - 6$ dao động, và $3N - 5$ nếu mọi nguyên tử nằm trên một đường thẳng (@der:wig-three-n-minus-six).
2. *Dao động thuộc về cả phân tử.* Hai liên kết bằng nhau không có hai dải riêng. Chúng có một kiểu "cùng nhau" và một kiểu "ngược nhau" (@mis:wig-one-bond-one-band).
3. *Chỉ nguyên tử nào ở lại mới được tính.* Đếm các nguyên tử giữ nguyên chỗ của mình, rồi nhân với con số của phép (@prop:wig-who-stays).
4. *Chữ cái không phải là dao động.* Một hàng $\mathrm{E}$ là hai dao động ở một chỗ, và một hàng $\mathrm{T}$ là ba (@mis:wig-pair-once). Chúng buộc phải có cùng tần số, vì có một phép của phân tử trộn chúng với nhau.
5. *Các liên kết cũng đếm được.* Phần còn lại sau các dao động kéo dãn là các dao động uốn. Với ba liên kết trong một mặt phẳng hoặc bốn liên kết của một hình tứ diện, mọi góc không thể cùng mở ra, và một tổ hợp của chúng không tồn tại (@prop:wig-one-angle-too-many).
6. *Phép đếm không có con số nào mang đơn vị.* Nó không cho chỗ, không cho độ mạnh, và không cho kiểu rung chính xác khi một hàng có mặt hai lần.

Bảng đặc biểu còn làm được một việc nữa. Nó có thể nói rằng một dải hoàn toàn *không* có ở đó, dù phân tử có rung ở chỗ ấy. Để làm được việc này, bạn cần con số 0 đang nấp trong Chương 9.

## Các công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ---------------- | ------------------------ | ------------------------ |
| $3N - 6$ | số dao động | với phân tử thẳng và với một nguyên tử đứng một mình |
| $3N - 5$ | số dao động của một phân tử thẳng | với mọi phân tử khác |
| $\chi_{3N}(R) = n(R)(2\cos\theta \pm 1)$ | đặc biểu của mọi chuyển động | nếu tính cả một nguyên tử đã đổi chỗ |
| $\Gamma_\mathrm{vib} = \Gamma_{3N} - \Gamma_\mathrm{travel} - \Gamma_\mathrm{turn}$ | các hàng của các dao động | với phân tử thẳng, nếu bạn lấy đi cả ba chuyển động quay |
| $\chi_\mathrm{vib} = (n - 2)(2\cos\theta + 1)$, hoặc $n(2\cos\theta - 1)$ | cả hai bước một lúc; công thức đầu cho phép quay, công thức sau cho phép có soi gương | với phân tử thẳng |
| $\Gamma_\mathrm{bend} = \Gamma_\mathrm{vib} - \Gamma_\mathrm{stretch}$ | phân biệt kéo dãn với uốn | trong một vòng, và khi dùng làm hình ảnh mà một hàng có ở cả hai bên |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $N$ | số nguyên tử của phân tử | @sec:wig-three-each |
| $n(R)$ | số nguyên tử ở lại với phép $R$ | @sec:wig-half-turn |
| $\chi_{3N}$, $\chi_\mathrm{vib}$ | đặc biểu của mọi chuyển động, và của các dao động | @sec:wig-half-turn, @sec:wig-short-way |
| $\Gamma$ | một bộ, viết thành tổng các hàng | @sec:wig-half-turn |
| $R_x$, $R_y$, $R_z$ | các chuyển động quay nhỏ quanh ba trục | @sec:wig-turning |
| $\mathbf{e}_1$ đến $\mathbf{e}_4$ | các mũi tên dài bằng 1 dọc theo các liên kết | @sec:wig-too-many |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai trả lời các câu này. Trong ngoặc là mục để bạn xem lại.

1. Những chuyển động nào của phân tử không có lò xo? (@sec:wig-three-each)
2. Vì sao carbon dioxide có bốn dao động chứ không phải ba? (@sec:wig-straight)
3. Phép quay nửa vòng của nước đưa nguyên tử hydrogen này sang chỗ nguyên tử kia. Các mũi tên của chúng thêm gì vào đặc biểu? (@sec:wig-half-turn)
4. Vì sao hai dao động của một cặp nằm ở đúng cùng một chỗ? (@sec:wig-pairs)
5. Sáu góc, nhưng chỉ năm cách uốn: thiếu cách nào, và vì sao? (@sec:wig-too-many)
6. Dù có cái bảng tốt nhất, bạn không học được điều gì từ phép đếm? (@sec:wig-no-place)
