---
title: Tóm tắt
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/summary.md
source_hash: cd51dc96
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái kệ trống, và một nghìn ổ bánh đã đi qua nó. Một chất nấp bên trong có ít vì nó rời đi nhanh, và cả phản ứng vẫn có thể đi qua nó. @fig:nev-summary-hidden có ba câu hỏi để hỏi trước khi bạn dùng chữ "dừng".

::: figure fig:nev-summary-hidden {fig=p4-06-summary-hidden width=1}
Ba câu hỏi nối tiếp nhau. Mỗi chữ "không" đưa bạn đến một công cụ khác.
:::

- *Lượng tồn và dòng.* Lượng tồn là dòng nhân với thời gian ở lại (@der:nev-stock). Một lượng tồn nhỏ nói rằng thời gian ở lại ngắn. Nó không nói gì về dòng.
- *Lượng B nhiều nhất.* Trong một chuỗi, nó chỉ phụ thuộc vào tỉ số của các hằng số. Với tỉ số 10, nó là 8 phần trăm, và với những tỉ số lớn thì khoảng $1/r$.
- *Trạng thái dừng.* Hãy cho phần được thêm bằng phần mất đi trong bản cân đối của chất nấp bên trong, và chỉ ở đó (@def:nev-steady-state). B vẫn giảm khi A giảm.
- *Có dùng được không?* Sai số lớn khoảng bằng B so với A, và bạn phải chờ vài lần thời gian ở lại của B (@law:nev-steady-state-fair).
- *Cân bằng nhanh đứng trước.* Khi đường về nhanh hơn đường đi tiếp rất nhiều, $k = Kk_2$. Đó là một trường hợp riêng. Nếu nó cho kết quả lớn hơn $k_1$ thì nó sai.
- *Mức kiểm soát.* Hãy làm một giai đoạn nhanh hơn một phần trăm rồi nhìn cả phản ứng. Mức kiểm soát của mọi giai đoạn cộng lại bằng 1. Trên một giản đồ đơn giản, con đèo cao nhất nắm quyền kiểm soát, còn hằng số nhỏ nhất là một người dẫn đường kém.
- *$\ce{N2O5}$.* Nó mở ra 1300 lần cho mỗi lần nó mất hẳn. Định luật có bậc 1 vì $\ce{NO2}$ giúp đường về và đường đi tiếp như nhau.
- *Cuộc tìm.* Bắt nó, đánh dấu nó, nhìn nó bằng ánh sáng, tạo ra nó từ phía khác, hoặc thêm một sản phẩm. Một cuộc tìm không thấy gì đặt ra một giới hạn cho thời gian ở lại.
- *Các bài thực hành.* Ca ở giữa dừng ở mức bằng lượng đi vào chia cho phần rót ra (@lab:nev-three-jugs). Trong chín cơ chế tính ra, năm cơ chế cho phép dùng trạng thái dừng và một cơ chế cho phép dùng lối tắt (@lab:nev-when-is-it-fair).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\text{lượng tồn} = \text{dòng} \times \text{thời gian ở lại trung bình}$ | @eq:nev-stock | một thời gian dài, hoặc một dòng ít thay đổi trong một lần ở lại |
| $[\mathrm{B}]_\mathrm{max}/[\mathrm{A}]_0 = r^{-r/(r-1)}$ | @eq:nev-most-of-b | $\ce{A -> B -> C}$, cả hai đều bậc 1, lúc đầu không có B |
| $k = \dfrac{k_1k_2}{k_{-1} + k_2}$ | @eq:nev-whole | B ít so với A, và lúc bắt đầu đã qua |
| $k = Kk_2$ | @eq:nev-both-limits | như trên, và $k_{-1} \gg k_2$ |
| $X_2 = \dfrac{k_{-1}}{k_{-1} + k_2}$ | @eq:nev-two-controls | như với hằng số toàn phần |
| $E_\mathrm{a} = X_1E_1 + X_2(E_1 - E_{-1} + E_2)$ | @eq:nev-weighted | như trên, và mỗi giai đoạn đi theo định luật Arrhenius |

Hai dòng đầu là toán học. Các dòng khác là những phép gần đúng, và sai số của chúng là một con số bạn tính được trước khi dùng chúng.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $k_i$, $k_{-i}$ | hằng số của giai đoạn $i$ và của đường về của nó | @sec:the-steady-state |
| $r$ | trong chương này còn là tỉ số $k_2/k_1$ trong một chuỗi, không có đơn vị | @sec:small-and-busy |
| $q$ | $k_1/(k_{-1} + k_2)$, chất nấp bên trong tính theo phần của A | @sec:the-steady-state |
| $K$ | hằng số cân bằng của giai đoạn đầu, $k_1/k_{-1}$ | @sec:the-fast-first-balance |
| $X_i$ | mức kiểm soát tốc độ của giai đoạn $i$, không có đơn vị | @sec:which-step-controls |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Một cái kệ trống nói gì với bạn về người thợ làm bánh, và nói gì về khách hàng? (@sec:small-and-busy)
2. Ở chỗ duy nhất nào thì bạn được đặt sự thay đổi của B bằng 0, và vì sao ở đó? (@sec:the-steady-state)
3. Hai điều nào phải đúng để có trạng thái dừng? (@sec:the-steady-state)
4. Làm sao bạn thấy ngay được là lối tắt sai? (@sec:the-fast-first-balance)
5. Các hằng số là 1, 1000 và 10. Giai đoạn nào kiểm soát, và bạn sẽ cho thấy điều đó thế nào mà không cần công thức? (@sec:which-step-controls)
6. Một chất bắt làm tốc độ tăng lên, rồi tốc độ thôi không tăng nữa. Bạn đã biết được gì? (@sec:how-to-look-for-it)
