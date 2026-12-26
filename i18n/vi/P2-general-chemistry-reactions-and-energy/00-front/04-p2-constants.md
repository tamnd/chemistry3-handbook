---
title: Hằng số và các con số
source: content/P2-general-chemistry-reactions-and-energy/00-front/04-p2-constants.md
source_hash: 187b38a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi con số trong sách này có một đơn vị, một nguồn và một lí do cho chữ số cuối của nó. Trang này nói các con số lấy từ đâu, để các chương khỏi phải nhắc lại mỗi lần.

## Các hằng số

Từ năm 2019, những hằng số hay dùng nhất của hoá học có giá trị chính xác, vì các đơn vị được định nghĩa bằng chính chúng. Các giá trị là của CODATA 2022 [@codata2022].

| Hằng số | Kí hiệu và giá trị |
| --- | --- |
| hằng số Avogadro | $N_\mathrm{A} = \const[6]{N_A}$ |
| hằng số Boltzmann | $k_\mathrm{B} = \const[6]{k_B}$ |
| hằng số khí, $N_\mathrm{A} k_\mathrm{B}$ | $R = \const[6]{R}$ |
| điện tích nguyên tố | $e = \const[6]{e}$ |
| hằng số Faraday, $N_\mathrm{A} e$ | $F = \const[6]{F}$ |

Mỗi phép tính trong bài lấy mọi chữ số của hằng số và chỉ làm tròn một lần, ở cuối. Nếu chữ số cuối của bạn lệch một đơn vị so với của chúng tôi, có lẽ bạn đã làm tròn ở giữa đường. Phần hoá học của bạn không sai gì cả.

## Trạng thái chuẩn

Năng lượng của một phản ứng phụ thuộc vào trạng thái của các chất, nên một bảng phải nói nó đang tính cho trạng thái nào. Vòng tròn nhỏ trong $\Delta H^\circ$, $\Delta G^\circ$ và $S^\circ$ thay cho lựa chọn sau đây:

- chất khí có áp suất 1 bar và xử sự như khí lí tưởng;
- chất tan có nồng độ 1 mol/L và xử sự như trong một dung dịch loãng, nơi các hạt của nó không bao giờ gặp nhau;
- chất lỏng hoặc chất rắn là chất tinh khiết ở 1 bar.

Vòng tròn ấy không nói gì về nhiệt độ. Các bảng của chúng tôi tính ở 25 °C, tức 298,15 K.

**Một bar, không phải một atmosphere.** Các bảng cũ dùng 1 atm, bằng 1,01325 bar. Với chất rắn hay chất lỏng thì ở đây khác biệt ấy không đáng kể. Với một mol khí, nó làm $\Delta_\mathrm{f} G^\circ$ xê dịch 0,03 kJ/mol và $S^\circ$ xê dịch 0,11 J/(mol K), còn $\Delta_\mathrm{f} H^\circ$ thì không đổi chút nào. Chúng tôi đã đổi các giá trị của bảng cũ, nên cả tập này dùng 1 bar. Chỉ Chương 13 có vài chỗ giữ lại atmosphere, theo cách của những người đo nước biển, và ở đó có nói rõ.

Trong sách này, hằng số cân bằng $K$ là một con số không có đơn vị. Mỗi nồng độ trong đó đã chia cho 1 mol/L và mỗi áp suất đã chia cho 1 bar, nên các đơn vị biến mất trước khi kịp gây rắc rối. Thế của các nửa phản ứng được so với điện cực hydrogen chuẩn.

## Đọc bảng thế nào

Các năng lượng lấy từ một nguồn duy nhất, Technical Note 270 của National Bureau of Standards (Cục Tiêu chuẩn Quốc gia Hoa Kỳ) [@wagman1968]. Dùng một nguồn có cái lợi: các giá trị của nó khớp với nhau. Đừng bao giờ lấy một số ở bảng này và số bên cạnh ở một bảng khác. @sec:p2-tables có mọi dòng mà tập này dùng, và @fig:p2-reading-a-table cho thấy năm dòng trong số đó.

::: figure fig:p2-reading-a-table {fig=p2-00-reading-a-table width=1.0}
Năm dòng của bảng. Hai cột số đầu tính bằng kJ/mol, cột cuối tính bằng J/(mol K). Nước có hai dòng, vì một gam hơi nước chứa nhiều năng lượng hơn một gam nước lỏng. Đơn chất ở trạng thái thường gặp có hai số không, vì mọi chất khác được tính từ các đơn chất. Entropy của nó thì tính từ không kelvin, nên không bằng không. Các số không của ion hydrogen là do người ta chọn, vì không ai làm được một cốc chỉ có một loại ion.
:::

Hãy thử với chai hydrogen peroxide. Với $\ce{2 H2O2(l) -> 2 H2O(l) + O2(g)}$, bảng cho

$$ \Delta G^\circ = 2 \times \qty{-237.13}{kJ/mol} + 0 - 2 \times \qty{-120.35}{kJ/mol} = \qty{-233.56}{kJ/mol}. $$

Kết quả này là của phương trình đúng như đã viết ở đó: hai mol hydrogen peroxide. Viết phương trình cho một mol thì con số chỉ còn một nửa. Vì vậy một giá trị $\Delta G^\circ$ không kèm phương trình thì chẳng nói lên điều gì.

**Ba chỗ trượt chân tốn thời gian nhất.** Chỗ thứ nhất là trạng thái: lấy nước ở thể khí thay cho thể lỏng làm $\Delta_\mathrm{f} H^\circ$ lệch 44 kJ/mol. Chỗ thứ hai là đơn vị: $S^\circ$ tính bằng jun, còn hai đại lượng kia tính bằng kilôjun. Chỗ thứ ba là dấu, và cách chữa thì chán nhưng chắc: lần nào cũng viết ra giấy "sản phẩm trừ chất đầu".
