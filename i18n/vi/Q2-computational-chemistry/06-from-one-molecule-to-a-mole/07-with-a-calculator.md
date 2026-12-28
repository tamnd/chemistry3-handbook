---
title: Bảy dòng với một máy tính bỏ túi
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/07-with-a-calculator.md
source_hash: "9a19e99f"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi đã kiểm tra các con số bằng một chương trình, còn chưa ai làm bài này với một máy tính bỏ túi. Nếu bạn làm, hãy kể cho chúng tôi biết bạn mắc ở chỗ nào.

Hai chất khí có khối lượng gần bằng nhau và liên kết gần giống nhau. Entropy của chúng có bằng nhau không? Bạn cần một cây bút chì, một máy tính bỏ túi có phím logarit tự nhiên, và nửa giờ. Bài này không dùng chất nào cả.

*Bạn đoán.* Entropy của CO lớn hơn hay nhỏ hơn entropy của $\ce{N2}$ là ______ J/(mol K). Lí do là ______

::: lab lab:ens-with-a-calculator (Một entropy trong bảy dòng) {kind=activity kit=kitchen materials="paper 1 piece"}

**Đầu vào.** Các con số đến từ những phổ đo được [@huberherzberg2026].

| | $\ce{N2}$ | CO |
| --- | ---: | ---: |
| khối lượng $M$, u | 28,006 | 28,010 |
| số cách quay như nhau $s$ | 2 | 1 |
| hằng số quay $B$, cm⁻¹ | 1,9896 | 1,9225 |
| sóng, cm⁻¹ | 2330 | 2143 |

*Chép lại tờ giấy* của @fig:ens-lab-sheet và điền nó cho nitơ, từng dòng một. Ở các dòng 1, 3 và 5, hãy viết bốn chữ số sau dấu phẩy. Với dòng 6, dùng @eq:ens-shake, hoặc, vì $x$ lớn, dùng dạng ngắn $R\,(x+1)\,\mathrm e^{-x}$.

::: figure fig:ens-lab-sheet {fig=q2-06-lab-sum-sheet width=1}
Tờ giấy trống cho 298,15 K và 1 bar, với các entropy tính bằng J/(mol K).
:::

**Làm lại cho CO.** Trước khi bắt đầu, hãy nhìn bốn thứ đầu vào và nói dòng nào sẽ thay đổi nhiều nhất.

**Lay các đầu vào.** Hãy lấy lại nitơ và đổi *một* đầu vào đi một phần trăm: đầu tiên là khối lượng, rồi độ dài của liên kết, rồi sóng. Hằng số $B$ đi theo $1/r^2$, nên một liên kết dài hơn 1 % làm $B$ nhỏ đi 2 %. Mỗi lần, hãy viết ra dòng 7 thay đổi bao nhiêu. Hãy đoán thứ tự của ba lần ấy trước khi tính.

**Một dòng cho quyển sổ của bạn.** Đầu vào nào của một chương trình phải tốt để có entropy của một chất khí cứng, và đầu vào nào được phép tồi?
:::

## So sánh {#sec:ens-lab-compare}

Đừng đọc tiếp khi tờ giấy của bạn chưa đầy.

| dòng | $\ce{N2}$ | CO |
| --- | ---: | ---: |
| 1 | 3,3324 | 3,3326 |
| 2 | 150,42 | 150,42 |
| 3 | 52,0758 | 107,7867 |
| 4 | 41,18 | 47,23 |
| 5 | 11,2441 | 10,3417 |
| 6 | 0,001 | 0,003 |
| 7 | 191,60 | 197,65 |

Các bảng ghi 191,61 và 197,66 J/(mol K) [@cox1989]. Chỗ khác nhau 6,05 gần như toàn bộ là $R\ln 2 = 5{,}76$: nửa vòng quay đưa $\ce{N2}$ về cùng một hình ảnh, còn CO thì phô ra đầu kia của nó. Phần 0,29 còn lại đến từ hằng số $B$.

Khối lượng thêm một phần trăm cho 0,12 J/(mol K). Độ dài thêm một phần trăm cho 0,17. Sóng thêm một phần trăm lấy đi 0,0001. Vậy sóng, thứ mà chương trình mất nhiều công nhất, ở đây lại ít quan trọng nhất. Ở bài thực hành sau, điều này sẽ đảo ngược.

## Thay đổi một thứ {#sec:ens-lab-change}

Hãy làm lại bảy dòng ở 1000 K. Hai con số tiện tay thay đổi: 207,22 thành 695,03 cm⁻¹, và 108,86 thành $108{,}86 + \tfrac52R\ln(1000/298{,}15) = 134{,}01$. Trong ba phần, phần nào lớn lên với thừa số lớn nhất?
