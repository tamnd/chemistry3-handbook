---
title: Khi các phân tử cảm thấy nhau
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/index.md
source_hash: 6dd38365
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến hai bình thép 10 lít, cả hai ở 150 K và 1 bar. Một bình chứa neon, bình kia chứa argon. Định luật chất khí nói rằng hai bình có cùng số nguyên tử, 0,8018 mol. Bình neon làm đúng như thế, sai không quá một phần nghìn. Bình argon chứa nhiều hơn 0,7 %. Đó là 0,22 g argon mà không ai đặt mua, và một cái cân thấy được nó dễ dàng.

::: figure fig:vir-opening {fig=p6-10-opening-two-bottles width=1}
Hai bình 10 lít ở 150 K và 1 bar, và những gì có ở trong. Định luật chất khí cho 0,8018 mol ở cả hai. Các lượng chất tính từ thể tích trong bảng số [@nistgas2026].
:::

Có cái gì đó giữ các nguyên tử argon ở gần nhau hơn định luật chất khí nghĩ. Tập P1 đã kể đó là cái gì: khi ở gần, các nguyên tử hút nhau một chút. Nhưng hãy nhìn những thứ bạn có ở đây: một cái bình, một áp kế, một nhiệt kế và một cái cân. Từ chúng, bạn có tìm ra được *hai* nguyên tử hút nhau mạnh đến đâu, và lực hút ấy với xa đến đâu không?

::: figure fig:vir-three-views {fig=p6-10-three-views-argon-pair width=1}
Ba cách nhìn cùng một thứ. Trái: cái bình với áp kế. Giữa: hai nguyên tử ở gần nhau trong chốc lát. Phải: đường cong của chương này, có một cái hố và một ngọn đồi.
:::

Các con số đo được đã có sẵn. Tập P3 cho mỗi khí thực một con số ở mỗi nhiệt độ, hệ số virial thứ hai $B(T)$. Đó là chỗ mà một mol chiếm ở áp suất thấp, trừ đi phần chỗ theo định luật chất khí. @fig:vir-nine-numbers có chín giá trị của argon. Chúng bắt đầu ở −183 cm³/mol, đi lên, qua số không ở gần 400 K, và kết thúc ở +15.

::: figure fig:vir-nine-numbers {fig=p6-10-nine-numbers width=1}
Hệ số virial thứ hai của argon ở chín nhiệt độ, tính từ các thể tích ở áp suất thấp trong [@nistgas2026]. Chín điểm này là tất cả những gì chương này biết về argon.
:::

Vì sao dấu lại đổi? Vì sao đường đi dốc như thế khi lạnh và thoải như thế khi nóng? Đến cuối chương, bạn sẽ có ba con số cho một cặp nguyên tử argon, và chúng cho lại cả chín điểm. Một con số nói nguyên tử to bao nhiêu, một con số nói nó với xa đến đâu, và một con số nói nó hút mạnh đến đâu. *Rồi chúng ta sẽ hỏi: trong những điều này, bạn được tin bao nhiêu?*

## Mục tiêu

Sau chương này, bạn có thể:

- đếm những chỗ còn lại khi các nguyên tử có kích thước;
- cho mỗi khoảng cách giữa hai nguyên tử thừa số của nó, và nói khi nào một chỗ được tính nhiều hơn một;
- biến một đường cong có hố và có đồi thành $B(T)$, bằng bút chì;
- tìm ba con số cho một cặp nguyên tử từ chín phép đo, và nói phép khớp không chứng minh điều gì;
- nói $a$ và $b$ của van der Waals là gì, và khi nào thì chỉ có các cặp là chưa đủ.

## Bạn đã sẵn sàng chưa?

1. Một chất khí có $B(T) = -50$ cm³/mol. Ở 1 bar, một mol của nó nhỏ hơn định luật chất khí nói bao nhiêu?
2. Năng lượng của hai nguyên tử argon phụ thuộc vào khoảng cách như thế nào? Hãy nói bằng một bức tường và một thung lũng.
3. Làm sao có được áp suất từ cái tổng theo các trạng thái của một chất khí?
4. Thừa số $\mathrm{e}^{-\varepsilon/(kT)}$ làm gì với một trạng thái có năng lượng $\varepsilon$?
5. Vì sao phải chia cái tổng của một chất khí cho $N!$?

Các câu trả lời là: khoảng 50 cm³ (@eq:fug-virial-p). Ở xa thì năng lượng bằng không, ở 376 pm có một thung lũng nông, và ở các khoảng cách ngắn hơn là một bức tường dốc đứng (@mod:sti-well). Áp suất bằng $kT$ nhân với độ dốc của $\ln Q$ theo thể tích (@der:mon-gas-law). Trạng thái ấy được tính ít đi, theo đúng thừa số này (@sec:prt-two-doors). Còn ở câu 5, là vì tráo hai nguyên tử giống hệt nhau thì không có trạng thái mới (@law:mon-no-names).

## Dự đoán

Hãy nghĩ đến những nguyên tử chỉ là quả cầu cứng, không có gì hơn. Chúng có kích thước và không hút nhau. Chất khí của chúng dễ nén hơn khí lí tưởng, hay khó nén hơn? Câu trả lời có phụ thuộc vào nhiệt độ không? Hãy viết ra, kèm một lí do. Mục đầu tiên có câu trả lời.
