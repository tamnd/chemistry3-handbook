---
title: Cái thang của riêng bạn
source: content/O3-physical-organic-chemistry/11-solvents-and-ion-pairs/07-y-by-hand.md
source_hash: 278c32d4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:ipr-your-own-scale}

Bạn có thể tự làm một cái thang cho dung môi từ một bảng số, rồi dùng nó để nhìn vào ngọn đèo của một phân tử khác không? Bạn cần giấy kẻ ô, bút chì, thước kẻ và một máy tính bấm được logarit.

::: lab lab:ipr-y-by-hand (Thang $Y$ của riêng bạn, và hai độ dốc) {kind=data data=O1/solvent-1948 materials="none"}

**Các số liệu.** Mọi hằng số đều là của phản ứng với dung môi, tính theo $10^{-5}$ mỗi giây. *tert*-Butyl chloride và bromide ở 25 °C, còn 2-bromopropane ở 55 °C. Số của chloride lấy từ Circular 510 [@nbs1951], số của các bromide lấy từ một bài báo năm 1948 [@cooper1948].

| Ethanol theo thể tích | *tert*-Butyl chloride | *tert*-Butyl bromide | 2-Bromopropane |
| --- | --- | --- | --- |
| 100 % | 0,00970 | 0,45 | 0,0173 |
| 90 % | 0,173 | | |
| 80 % | 0,924 | 37,0 | 0,236 |
| 70 % | 4,07 | | |
| 60 % | 12,7 | | 0,667 |
| 50 % | 36,7 | | |
| 40 % | 129 | | |

**Các bước.**

1. Trước khi tính: trong hai bromide, chất nào sẽ có đường thẳng dốc hơn? Hãy viết ra, kèm một lí do.
2. Tính $Y = \lg(k/k_{80})$ của bảy chất lỏng từ cột của chloride.
3. Tính $\lg(k/k_{80})$ của hai bromide theo cùng cách, mỗi chất dùng hằng số của chính nó trong ethanol 80 %.
4. Vẽ cả hai bromide theo $Y$, và thêm đường thẳng có độ dốc 1.
5. Đọc các độ dốc. Với 2-bromopropane, hãy đọc hai độ dốc, mỗi bên của mốc 0 một độ dốc.
6. Dự đoán hằng số của *tert*-butyl bromide trong ethanol 60 %, và nói bạn tin nó đến đâu.

:::

## Kết quả ra sao

::: figure fig:ipr-data-lab-y-by-hand {fig=o3-11-data-lab-y-by-hand width=1}
Đáp án của bài thực hành số liệu. Các vòng tròn rỗng là hai bromide, và đường mảnh có độ dốc 1.
:::

Hãy vẽ đồ thị của bạn trước khi nhìn @fig:ipr-data-lab-y-by-hand. Bạn phải tìm được các $Y$ là −1,98; −0,73; 0; 0,64; 1,14; 1,60 và 2,14. Độ dốc của *tert*-butyl bromide là 0,97, còn 2-bromopropane có 0,57 rồi 0,40.

Ở bước 6, đường thẳng cho $\lg k/k_{80} = 0{,}97 \times 1{,}14 = 1{,}10$, nên hằng số là $37{,}0 \times 12{,}7 = 470$, tính theo $10^{-5}$ mỗi giây. Bạn tin được nó đến đâu? Độ dốc lấy từ hai điểm ở *một* bên của mốc 0, mà bạn lại sang bên kia. Sai số 0,05 trong độ dốc là 0,06 trong logarit, tức khoảng 14 % trong hằng số. Rằng đường cứ thẳng mà đi tiếp là một giả thiết, và 2-bromopropane cho thấy giả thiết ấy có thể sai.

**Đồ thị không cho biết điều gì.** Hai bromide còn khác nhau ở nhiệt độ. Độ dốc ở 55 °C nhỏ hơn một chút so với chính độ dốc ấy ở 25 °C, vì ở nhiệt độ cao hơn thì một khoảng chênh năng lượng có tác dụng ít hơn. Với *tert*-butyl bromide, cũng bài báo ấy có hai hằng số ở 55 °C, và chúng cho 0,92 thay vì 0,97. Vậy nhiệt độ giải thích một phần nhỏ của sự khác biệt giữa hai bromide, và còn lâu mới giải thích được hết.
