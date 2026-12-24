---
title: Mười sáu dung dịch đệm từ năm 1943
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/06-buffers-of-1943.md
source_hash: 93724e61
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bài thực hành này, chương trình gặp những con số mà đã có người đo. Bạn không cần cốc, cũng không cần nước. Nếu không có máy tính, hãy dùng kết quả in ra ở bên dưới, và làm các bước 1, 2 và 5 bằng bút chì.

## Câu hỏi {#sec:eqc-data-lab}

Năm 1943, Roger Bates và S. F. Acree trộn hai phosphate theo nhiều lượng khác nhau rồi đo pH bằng một pin gồm hydrogen và bạc [@bates1943]. Mười sáu hỗn hợp trong số đó, A1 đến A16, có hai phần gần bằng nhau: $m_1$ của $\ce{NaH2PO4}$, $\ce{NaCl}$ cũng với lượng ấy, và $m_2$ của $\ce{Na2HPO4}$. Chúng đi từ đặc đến loãng. Các con số nằm trong `data/P2/phosphate-buffers-nbs/extract/table-8.csv`. Lượng ghi theo mol trên mỗi kilôgam nước, và ta coi như mol/L.

Theo bảng của ta thì cả 16 phải có pH gần 7,2 (@ex:eqc-phosphate). Có đúng thế không?

:::: lab lab:eqc-phosphate-buffers (Mười sáu dung dịch đệm) {kind=data data=phosphate-buffers-nbs}

**Việc của bạn.**

1. **Viết công thức pha.** Dung dịch A1 có $m_1 = 0{,}09079$ và $m_2 = 0{,}08961$. Trong đó có bao nhiêu $\ce{Na+}$, $\ce{Cl-}$, $\ce{H2PO4-}$ và $\ce{HPO4^{2-}}$? Tổng của $\ce{H+}$ và tổng của $\ce{PO4^{3-}}$ là bao nhiêu?
2. **Tính tay một pH.** Hãy dùng hằng số 7,207 và tỉ số của hai phosphate, và tạm quên muối đi.
3. **Để chương trình làm cả 16.** Chạy `go run ./F5/cmd/09-buffers`, hoặc đọc kết quả in ra ở bên dưới. So hai cột số đầu tiên. Với A1 thì lệch bao nhiêu, và với A16 thì bao nhiêu?
4. **Vẽ.** Vẽ phần lệch, tức là giá trị tính trừ giá trị đo, theo lực ion ở cột cuối. Làm cho pH không tính muối và cho pH có tính muối.
5. **Giải thích cái dấu.** Ở đây hai ion chia nhau $\ce{H+}$, một ion có điện tích $-1$ và một ion có điện tích $-2$. Ion nào được lợi nhiều hơn từ muối quanh nó? Vậy pH phải đi về hướng nào?
6. **Tìm giới hạn.** Đến lực ion nào thì pH có tính muối còn đúng trong khoảng 0,02? Đến lực ion nào thì còn đúng trong khoảng 0,05?
7. **Tìm một thủ phạm khác.** Một hằng số sai có giải thích được phần còn lại không? Hãy nghĩ đến A16 và A1 cùng một lúc.

::::

```text
$ go run ./F5/cmd/09-buffers
name  measured  no salt  with salt  strength
A1       6.634    7.201      6.794    0.4504
A2       6.666    7.201      6.793    0.3642
A3       6.711    7.201      6.802    0.2732
A4       6.766    7.201      6.827    0.1849
A5       6.793    7.201      6.844    0.1497
A6       6.921    7.201      6.941    0.0520
A7       6.633    7.199      6.792    0.4490
A8       6.662    7.199      6.791    0.3697
A9       6.717    7.199      6.803    0.2571
A10      6.769    7.199      6.828    0.1777
A11      6.854    7.199      6.887    0.0913
A12      6.879    7.199      6.906    0.0746
A13      6.923    7.199      6.943    0.0502
A14      6.940    7.199      6.957    0.0425
A15      6.974    7.199      6.989    0.0296
A16      7.003    7.199      7.016    0.0208
```

(Các cột là tên, pH đo được, pH tính không có muối, pH tính có muối, và lực ion.)

::: figure fig:eqc-lab-table {fig=f5-09-lab-buffer-table width=1}
Bốn trong mười sáu dung dịch đệm: đo được, tính không có muối, và tính theo quy tắc Davies. Số liệu: Bates và Acree 1943 [@bates1943].
:::

## Điều bạn nên tìm thấy {#sec:eqc-lab-answer}

A1 có $2 m_1 + 2 m_2 = 0{,}3608$ mol/L $\ce{Na+}$, 0,0908 $\ce{Cl-}$, 0,0908 $\ce{H2PO4-}$ và 0,0896 $\ce{HPO4^{2-}}$. Hai tổng là $2 \times 0{,}09079 + 0{,}08961 = 0{,}2712$ cho $\ce{H+}$ và 0,1804 cho $\ce{PO4^{3-}}$. Tính tay, pH là $7{,}207 + \lg(0{,}08961/0{,}09079) = 7{,}201$. Đó là con số chương trình tìm ra khi không tính muối.

pH đo được là 6,634. Chênh lệch là 0,57, vậy $\ce{H+}$ lệch gần bốn lần. Với hỗn hợp loãng nhất, A16, chênh lệch là 0,20. Vậy pH không tính muối sai ở cả 16 dung dịch, luôn sai về một phía, và càng nhiều muối thì càng sai. Sai số ngẫu nhiên không có dáng vẻ như thế.

Với quy tắc Davies, A16 cho ra 7,016, còn số đo là 7,003. A12 lệch 0,027 và A1 lệch 0,16. Quy tắc đúng trong khoảng 0,02 cho đến lực ion chừng 0,05 mol/L, và đúng trong khoảng 0,05 cho đến gần 0,15. Phần hiệu chỉnh đi đúng hướng, vì $\ce{HPO4^{2-}}$ có hai điện tích, và đám mây của muối giữ nó chặt hơn giữ $\ce{H2PO4-}$. Vì thế có thêm $\ce{H2PO4-}$ cho đi $\ce{H+}$ của mình, và pH giảm.

Còn bước 7? Một hằng số sai sẽ làm cả 16 dung dịch dời đi một khoảng như nhau. Số của ta là 7,207, cao hơn số 7,198 trong bài báo; chênh nhau 0,009. Điều này giải thích phần lớn chỗ lệch của A16. Nó không giải thích được 0,16 của A1. Ở đó, chính quy tắc đã đi đến giới hạn của mình, như @sec:act-three-rules cho thấy với những muối khác.

**Hãy nhìn cả chính mình.** Sau bước 2, bạn có 7,20, một con số đẹp với một lí do vững. Nếu không có phép đo, bạn có nghi ngờ nó không? Nó sai nửa đơn vị pH, mà trong phép tính chẳng có gì trông lạ.

**Đổi một thứ.** Hãy để chương trình trộn một phần A1 với chín phần nước. Nhiều người được học rằng dung dịch đệm giữ nguyên pH khi pha loãng. Với một phần mười của mỗi lượng và với quy tắc Davies, pH đi từ 6,79 lên 6,95. Dung dịch A14 trong bảng gần như chính là hỗn hợp này, và người ta đã đo nó được 6,940. Tỉ số của hai phosphate không đổi. Muối thì đổi.
