---
title: Tóm tắt
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/summary.md
source_hash: 29707c02
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã hỏi các số 0,8; −0,6; 0,6 và 0,8 làm gì với một khuôn mặt. Bây giờ bạn nhìn ra mà không cần bút chì: chúng quay nó 37°, và chiều dài chiều rộng của nó vẫn như trước. @fig:mtx-summary cho thấy cả con đường của chương này, từ một phép đến một con số.

::: figure fig:mtx-summary {fig=f7-05-summary-matrix-to-number width=1}
Một phép quay của ammonia, và câu hỏi nó làm gì với các mũi tên và với các nguyên tử. Từ mỗi câu hỏi có một ô vuông, và từ mỗi ô vuông có một con số.
:::

1. *Các cột là các câu trả lời.* Hãy hỏi mỗi mũi tên nó đi đâu, và viết câu trả lời từ trên xuống dưới (@der:mtx-columns). Trong không gian, ba mũi tên là đủ cho mọi điểm.
2. *Các ma trận nhân với nhau như các phép.* $\mathsf{D}(QR) = \mathsf{D}(Q)\,\mathsf{D}(R)$, phép làm trước đứng bên phải (@def:mtx-representation). Dấu của thể tích phân biệt phép quay với phép gương.
3. *Bạn có bao nhiêu câu hỏi thì mỗi phép có bấy nhiêu ma trận* (@mis:mtx-one-matrix). Cũng một phép gương của ammonia là một ô vuông có bốn, chín hoặc 81 số, cho các mũi tên, cho các nguyên tử, hoặc cho các mũi tên trên các nguyên tử.
4. *Bạn vẽ trục thế nào thì tổng đường chéo cũng không để ý,* và nó như nhau cho mọi phép của một lớp (@der:mtx-trace-stays). Với các mũi tên trên các nguyên tử, bạn đếm những nguyên tử ở lại rồi nhân (@prop:mtx-stay-or-go).
5. *Bộ lớn là những bộ nhỏ ghép lại.* Theo những hướng tốt, các ma trận tách ra thành các khối. Ba nguyên tử hydrogen của ammonia cho số 1 và ô vuông của $x$ và $y$, và không cho gì khác (@ex:mtx-pattern-that-stays).

Ô vuông của $x$ và $y$ không cắt được nữa. Có bao nhiêu mảnh cuối cùng như thế? Với ammonia có ba, với benzene có mười hai, và ở Chương 6 bạn sẽ biết điều này trước khi viết một ma trận nào.

## Các công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ---------------- | ------------------------ | ------------------------ |
| $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ | phép quay ngược chiều kim đồng hồ | khi các trục quay còn đồ vật ở yên: lúc đó dấu trừ xuống phía dưới bên trái |
| $\begin{pmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{pmatrix}$ | phép gương có đường gương đứng ở $\varphi$ | nếu bạn quên số 2 |
| $\mathsf{D}(QR) = \mathsf{D}(Q)\,\mathsf{D}(R)$ | kiểm tra bằng số một ô của bảng | nếu hai ma trận thuộc về hai câu hỏi khác nhau |
| $\operatorname{tr}(\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}) = \operatorname{tr}\mathsf{D}$ | một tổng cho cả lớp, và cho mọi cách chọn trục | lúc nào cũng dùng được |
| $\chi = 2\cos\theta \pm 1$ | tổng cho ba mũi tên; cộng với phép quay, trừ khi có soi gương ngang trục | với những thứ khác ba mũi tên |
| số nguyên tử ở lại $\times\ (2\cos\theta \pm 1)$ | tổng cho các mũi tên trên mọi nguyên tử | nếu đếm cả một nguyên tử nằm cạnh yếu tố đối xứng |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $\mathsf{D}(R)$ | ma trận của phép $R$ cho các mũi tên | @sec:mtx-columns |
| $\mathsf{P}(R)$ | ma trận của $R$ cho những nguyên tử đổi chỗ | @sec:mtx-atoms |
| $\det\mathsf{D}$ | thể tích có kèm dấu, +1 hoặc −1 | @sec:mtx-hand |
| $\operatorname{tr}\mathsf{D}$ | tổng đường chéo | @sec:mtx-trace |
| $\chi(R)$ | tổng đường chéo, xem như một tính chất của phép ấy trong một bộ | @sec:mtx-trace |
| $\mathbf{p}_1$, $\mathbf{p}_2$, $\mathbf{p}_3$ | ba hình mẫu gồm các số trên các nguyên tử hydrogen | @sec:mtx-atoms-apart |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai trả lời các câu này. Trong ngoặc là mục để bạn xem lại.

1. Cột thứ nhất của một ma trận là 0; 0; 1. Bạn biết gì về phép ấy? (@sec:mtx-columns)
2. Trong $\mathsf{A}\mathsf{B}$, ma trận nào làm việc trước? (@sec:mtx-one-box)
3. Vì sao hỏi về ma trận "duy nhất" của $C_3$ là sai? (@sec:mtx-atoms)
4. Hai người có hai ma trận khác nhau cho cùng một phép gương. Con số nào của họ bắt buộc phải giống nhau? (@sec:mtx-trace)
5. Làm sao tìm được tổng cho mọi mũi tên của một phân tử trong nửa phút? (@sec:mtx-stay-or-go)
6. Trên ba nguyên tử giống nhau, hình mẫu nào không bị phép nào làm thay đổi? (@sec:mtx-atoms-apart)
