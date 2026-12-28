---
title: Một hàng số của argon
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/07-a-row-of-argon.md
source_hash: ff724ff0
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Mục 4, một chương trình đã tìm ra ba con số của argon. Bây giờ đến lượt bạn tìm chúng, bằng một cái máy tính bỏ túi và một chút kiên nhẫn.

::: lab lab:vir-argon-row (Ba con số từ chín con số) {kind=data data=P6/argon-second-virial}

Tất cả công việc là làm với các con số. Chín giá trị là của chúng tôi. Chúng tôi lấy thể tích của argon ở năm áp suất thấp từ bảng số của [@nistgas2026], rồi đi đến áp suất không bằng một đường thẳng. Chính các thể tích ấy đến từ một phương trình đã được khớp với phép đo của nhiều phòng thí nghiệm. Vậy đây là những giá trị đo, đã làm trơn.

| $T$, K | 100 | 150 | 200 | 273,15 | 300 | 400 | 500 | 600 | 700 |
| ------------- | -----: | ----: | ----: | -----: | ----: | ---: | ---: | ---: | ---: |
| $B(T)$, cm³/mol | −182,7 | −86,3 | −48,0 | −21,2 | −15,2 | −0,8 | 7,0 | 11,9 | 15,1 |

1. *Đầu nóng.* Chỉ dùng 600 và 700 K, cùng đường thẳng của van der Waals, $B(T) = b - c/T$. Hai điểm cho hai phương trình. Hãy tìm $c$ và $b$.
2. *Chỗ bằng không.* Dấu đổi ở đâu? Hãy lấy 400 và 500 K và một đường thẳng theo $1/T$. Đó là nhiệt độ Boyle của bạn.
3. *Đầu lạnh.* Viết $s$ thay cho $\lambda^3 - 1$. Ở 100 K, thung lũng nói rằng $s\,(\mathrm{e}^{\varepsilon/(kT)} - 1) = 1 - B/b$. Ở nhiệt độ Boyle, cũng tích ấy bằng 1. Hãy chia cái thứ nhất cho cái thứ hai. Thế là $s$ biến mất, và chỉ còn lại độ sâu.
4. Thử 90, 100 và 110 K cho $\varepsilon/k$. Giá trị nào gần nhất? Rồi đi từng bước nhỏ hơn.
5. Tìm $s$ từ chỗ bằng không, rồi $\lambda$, và tìm $d$ từ $b$.
6. *Phép thử.* Bạn đã dùng năm trong chín giá trị. Hãy tính $B(T)$ ở 150; 200; 273,15 và 300 K, rồi so sánh.
7. So ba con số của bạn với ba con số của Mục 4. Vì sao chúng khác nhau, dù cả hai bộ đều khớp?

:::

Hãy làm xong phần của mình rồi mới đọc tiếp.

| Bước | Kết quả |
| :-------------------------------------------- | -----------: |
| $c$ | 13 440 K cm³/mol |
| $b$ | 34,3 cm³/mol |
| nhiệt độ Boyle | 408 K |
| thương ở bước 3 | 6,33 |
| $\varepsilon/k$ | 105 K |
| $\lambda$ | 1,64 |
| $d$ | 0,301 nm |

Table: Ba con số tính bằng tay.

**Phép thử.** Bốn giá trị là −84,2; −46,4; −20,5 và −14,7. Độ lệch lớn nhất là 2,1. Bạn chưa dùng đến chúng, nên đây là một phép thử chứ không phải một vòng luẩn quẩn. Nhưng nó thử *dạng* của mô hình. Một thung lũng vách thẳng mang nổi hàng số của argon từ 100 đến 700 K.

**Chỗ khác nhau.** Thung lũng của bạn sâu hơn và hẹp hơn thung lũng của Mục 4. Bạn đã thấy vì sao có thể như thế (@ex:vir-two-wells-one-fit). Đường thẳng của van der Waals ở bước 1 chưa thật đúng ở 600 K, nên $b$ ra hơi nhỏ quá. Hai con số kia phải uốn theo để bù lại.

## Bỏ ra một giá trị {#sec:vir-leave-one-out}

Hãy nhờ ai đó sửa một trong chín giá trị đi 10 cm³/mol mà không nói cho bạn biết là giá trị nào. Bạn có tìm ra không? Hãy vẽ hàng số theo $1/T$. Các điểm nằm trên một đường cong trơn, và điểm sai đứng ở bên cạnh. @exr:vir-wrong-point có một hàng số như thế.
