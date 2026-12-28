---
title: Tóm tắt
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/summary.md
source_hash: f2fa8a46
translator: agent:vi-2026-12
reviewed_by: ""
---

Một câu đã làm hết việc của chương này: *tích phân bằng 0, trừ khi tích ở dưới dấu của nó chứa hàng mà không phép nào làm thay đổi.* @fig:see-summary gom những gì suy ra từ câu ấy vào một trang.

::: figure fig:see-summary {fig=f7-09-summary-zero-unless width=1}
Từ một câu đến hai loại ánh sáng, đến cái tâm, và đến những kết luận mà bạn được phép rút ra.
:::

1. *Bằng 0, trừ khi.* Nếu có một phép đưa mỗi dấu cộng đến một dấu trừ thì tổng bằng 0, và không ai phải tính nó. Nếu không có phép nào làm được thế thì đối xứng không nói gì về độ lớn (@prop:see-zero-unless).
2. *Ánh sáng hồng ngoại.* Dao động phải có hàng của $x$, của $y$ hoặc của $z$ (@prop:see-infrared). Điều đáng kể là sự thay đổi của moment lưỡng cực chứ không phải moment lưỡng cực lúc nghỉ (@mis:see-no-dipole).
3. *Ánh sáng Raman.* Dao động phải có hàng của một bình phương hoặc của một tích, như $x^2$ hay $xy$ (@prop:see-raman). Hàng toàn số 1 luôn có mặt trong số đó, nên nhịp thở của phân tử lúc nào cũng có thể hiện ra.
4. *Một cái tâm chia đôi hai loại ánh sáng.* Với phép nghịch đảo, $x$ đổi dấu còn $x^2$ thì không. Vậy trong một phân tử có tâm, không dao động nào hiện ra trong cả hai loại ánh sáng (@der:see-mutual-exclusion).
5. *Không thì cứng, có thì mềm.* Một dải có mặt thì bác bỏ mọi hình dạng cấm nó, nếu không có chỗ rò nào giải thích được nó. Một dải vắng mặt thì tự nó không bác bỏ được gì (@prop:see-one-way-only).
6. *Quy tắc đúng cho một phân tử đứng riêng, và cho một bước.* Bước đôi, hàng xóm, các mức gần nhau và chuyển động quay có thể đem đến những dải mà bạn không đếm (@sec:see-two-steps, @sec:see-meet, @sec:see-neighbour, @sec:see-not-seen).

Có một công cụ chưa dùng đến ở đây. Trong chương này, mỗi dao động, mỗi cú đẩy và mỗi trạng thái chỉ có *một* hàng. Ở những ví dụ có một cặp, ta chỉ nói rằng hàng toàn số 1 có trong tích. Muốn tìm *mọi* hàng của một tích, hãy nhân các đặc biểu rồi tách danh sách ra, như ở Chương 7 (@sec:apt-two-things). Khi đi tiếp đến màu của các phức chất kim loại, bạn sẽ cần cả hai.

## Các công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ---------------- | ------------------------ | ------------------------ |
| $\int f \,\mathrm{d}\tau = 0$, trừ khi $f$ chứa hàng toàn số 1 | tìm những số 0 mà không phải tính | khi không phải phép nào cũng đưa miền về chính nó |
| $M = \int (\text{đầu})(\text{đẩy})(\text{cuối})\,\mathrm{d}\tau$ | trả lời câu hỏi "ánh sáng có làm được bước này không?" | khi $M$ khác 0 và bạn muốn lấy độ lớn của nó từ đối xứng |
| hàng của dao động $=$ hàng của $x$, $y$ hoặc $z$ | ánh sáng hồng ngoại | với bước đôi, và với phân tử có hàng xóm ở gần |
| hàng của dao động $=$ hàng của $x^2$, $y^2$, $z^2$, $xy$, $xz$ hoặc $yz$ | ánh sáng Raman | trong những trường hợp như trên |
| u nhân u $=$ g, u nhân g $=$ u | bước đôi, và các tích trong một nhóm có tâm | nhóm không có tâm thì không có g và u |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $I$ | tích phân của một kiểu | @sec:see-one-sentence |
| $h$ | nhóm có bao nhiêu phép | @sec:see-one-sentence |
| $M$ | tích phân có đầu, đẩy và cuối | @sec:see-three |
| $\mathrm{d}\tau$ | một mẩu nhỏ của không gian | @sec:see-three |
| $\alpha_\mathrm{p}$ | độ phân cực hoá: một đám mây đi theo điện trường nhiều hay ít | @sec:see-raman-light |
| $\mathcal{E}$ | điện trường của ánh sáng | @sec:see-raman-light |
| g và u | dấu +1 và dấu −1 khi làm phép nghịch đảo | @sec:see-odd-even |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai trả lời các câu này. Trong ngoặc là mục để bạn xem lại.

1. Vì sao tổng của $xy$ trên một hình vuông bằng 0? Hãy nói mà không dùng công thức. (@sec:see-plus-minus)
2. Câu nói của chương này *không* cho bạn biết điều gì? (@sec:see-size)
3. Carbon dioxide không có moment lưỡng cực lúc nghỉ. Vì sao nó vẫn có dải hồng ngoại? (@sec:see-at-rest)
4. Ba dòng nào cho thấy một cái tâm chia đôi hai loại ánh sáng? (@sec:see-odd-even)
5. Bạn thấy một dải của hai nguyên tử chlorine trên platinum. Bạn được phép viết gì vào sổ? (@sec:see-how-sure)
6. Hãy nêu ba cách khiến một dải hiện ra dù phép đếm của bạn cấm nó. (@sec:see-two-steps, @sec:see-neighbour, @sec:see-not-seen)
