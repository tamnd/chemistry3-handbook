---
title: Tóm tắt
source: content/P4-chemical-kinetics/05-why-warm-is-fast/summary.md
source_hash: 81addd3d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai que phát sáng, một đường thẳng, và bốn câu hỏi đặt cho nó: dốc đến đâu, chắc đến đâu, của cái gì, và thẳng đến đâu? @fig:war-summary đặt tất cả lên một trang.

::: figure fig:war-summary {fig=p4-05-summary-warm width=1}
Đường Arrhenius với mọi thứ mà chương này treo lên nó. Độ dốc là hiệu của hai trung bình. Thừa số nằm ở rất xa. Dải thì hẹp ở giữa. Và một chỗ cong nói về các giai đoạn.
:::

- *Vì sao ấm thì nhanh.* Mười độ làm các lần gặp nhiều lên 1,7 phần trăm. Chúng có thể làm phần các lần gặp đủ mạnh tăng gấp đôi. Tác dụng thứ hai mới là lí do (@sec:what-arrhenius-saw).
- *Mười độ.* "Nhanh gấp đôi" là đúng với 53 kJ/mol ở gần 25 °C. Thừa số lớn lên theo độ dốc và nhỏ đi ở nhiệt độ cao hơn (@ex:war-ten-degrees).
- *Độ dốc và thừa số.* Chúng đến từ cùng những điểm, và sai số của chúng đi cùng nhau. Thêm một kilojoule ở độ dốc thì thừa số lớn gấp khoảng 1,5 lần. Hãy cho hằng số ở điểm giữa, và mối buộc biến mất (@der:war-centred-line).
- *Dự báo.* Dải nói đường thẳng chắc chắn đến đâu, chừng nào định luật còn tiếp tục. Nó không báo trước được cho bạn chỗ định luật chấm dứt.
- *Ý nghĩa.* Năng lượng hoạt hoá là năng lượng trung bình của các phân tử có phản ứng, trừ đi trung bình của tất cả (@law:war-tolman). Nó thuộc về một mẫu chất và một nhiệt độ. Nó không phải là năng lượng của một phân tử, và nó không đúng bằng độ cao của một ngọn đồi.
- *Những chỗ cong.* Song song thì cong lên, nối tiếp nhau thì cong xuống. Một chất xúc tác chết dần làm đường ấy quay đầu. Các hằng số nhân với nhau còn các độ dốc cộng lại, và tổng có thể nhỏ hơn 0 (@sec:war-read-a-bend).
- *Các bài thực hành.* Một viên sủi có một độ dốc, và độ dốc ấy không có ý nghĩa đơn giản (@lab:war-five-waters). Năm điểm của năm 1921 biết hằng số ở giữa chúng đến 2 phần trăm, còn thừa số thì chỉ đến một nửa (@lab:war-five-temperatures).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $k = A\,\mathrm{e}^{-E_\mathrm{a}/(RT)}$ | @eq:war-arrhenius | vẫn cùng một giai đoạn quyết định, trên một khoảng nhiệt độ không quá dài |
| $E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T}$ | @eq:war-measured-slope | luôn luôn: đó là một định nghĩa |
| $\frac{k(T_2)}{k(T_1)} = \exp\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)\right]$ | @eq:war-factor | độ dốc như nhau giữa $T_1$ và $T_2$ |
| $\ln k = \ln k_\mathrm{m} - \frac{E_\mathrm{a}}{R}\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right)$ | @eq:war-centred | như ở dòng đầu |
| $u_{\ln k}^2 = u_\mathrm{m}^2 + \left(\frac{u_E}{R}\right)^2\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right)^2$ | @eq:war-band | một đường bình phương tối thiểu với trọng số bằng nhau, và định luật vẫn tiếp tục |
| $E_\mathrm{a} = \overline{E}_\text{phản ứng} - \overline{E}_\text{tất cả}$ | @eq:war-tolman | các phần đi theo nhiệt độ, còn hằng số của mỗi năng lượng thì không |
| $E_\mathrm{a} = w_1E_1 + w_2E_2$ | @eq:war-two-ways | hai con đường song song; trọng số là phần của mỗi con đường |
| $E_\mathrm{a} = \Delta H^\circ + E_2$ | @eq:war-composite | một cân bằng nhanh đứng trước giai đoạn chậm |

Dòng đầu là một định luật rút ra từ các phép đo. Ba dòng cuối là toán học đặt trên một hình ảnh: hình ảnh tốt đến đâu thì chúng tốt đến đó.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $k$, $A$ | hằng số tốc độ và thừa số của nó, cùng một đơn vị; đơn vị phụ thuộc vào bậc | @sec:what-arrhenius-saw |
| $E_\mathrm{a}$ | năng lượng hoạt hoá, độ dốc đo được, kJ/mol | @sec:what-the-slope-means |
| $E_0$ | độ cao của rào năng lượng trong một mô hình, kJ/mol | @sec:what-the-slope-means |
| $T_\mathrm{m}$, $k_\mathrm{m}$ | nhiệt độ ở giữa các điểm, K, và hằng số ở đó | @sec:slope-and-factor-are-tied |
| $u_E$, $u_\mathrm{m}$ | độ không đảm bảo đo của độ dốc, và của $\ln k_\mathrm{m}$ | @sec:slope-and-factor-are-tied |
| $p_i$, $\kappa_i$ | phần các phân tử có năng lượng $E_i$, và hằng số tốc độ riêng của chúng | @sec:what-the-slope-means |
| $w_1$, $w_2$ | phần của phản ứng đi qua mỗi con đường, không có đơn vị | @sec:lines-that-bend |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Hai con số nào cho thấy tốc độ của các phân tử không phải là lí do khiến một phản ứng ấm chạy nhanh? (@sec:what-arrhenius-saw)
2. Với rào năng lượng nào thì mười độ làm tốc độ tăng gấp đôi, và ở chỗ nào trên thang nhiệt độ? (@sec:ten-degrees)
3. Hai nhóm khác nhau ba lần ở $A$. Khi nào thì đó không phải là mâu thuẫn? (@sec:slope-and-factor-are-tied)
4. Năng lượng hoạt hoá là hiệu của hai trung bình. Hai trung bình nào? (@sec:what-the-slope-means)
5. Một đường dốc hơn về phía đầu ấm. Nó nói gì, và bạn sẽ đi tìm điều gì? (@sec:lines-that-bend)
6. Làm sao một phản ứng có thể chậm đi khi được làm ấm? (@sec:lines-that-bend)
