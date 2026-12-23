---
title: Độ dốc
source: content/F1-mathematics-for-chemists/04-slopes/index.md
source_hash: 4c7e0678
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:slo-mauna-loa {fig=f1-04-mauna-loa width=1}
Carbon dioxide trong không khí ở Mauna Loa, Hawaii, theo từng tháng. (a) Ba mươi năm. (b) Hai năm cuối, phóng to. Số liệu: Scripps O2 Program [@scripps2026].
:::

Trên Mauna Loa, một ngọn núi ở Hawaii, mỗi tháng hai lần người ta cho không khí vào đầy các bình thuỷ tinh. Rồi một phòng thí nghiệm đếm carbon dioxide trong đó. Tháng 5 năm 2025, các bình chứa 429,66 ppm. Đơn vị ppm nghĩa là phần triệu: cứ một triệu phân tử không khí khô thì trung bình có 429,66 phân tử $\ce{CO2}$. Đến tháng 9 năm 2025, con số là 424,11 ppm [@scripps2026].

Carbon dioxide trong không khí đang giảm chăng?

Một người bạn đọc hai con số ấy và nói đúng thế. Chỉ trong một mùa hè, nó đã giảm hơn 5 ppm. Một người bạn khác tra tháng 5 năm 2024 và thấy 426,62 ppm. Từ tháng 5 ấy đến tháng 5 sau, nó tăng 3 ppm. Chị ấy nói không phải. Trước khi ngắm kĩ @fig:slo-mauna-loa, bạn hãy bỏ phiếu:

1. Người thứ nhất đúng. Con số sau nhỏ hơn con số trước.
2. Người thứ hai đúng. Người thứ nhất đã nhầm.
3. Cả hai đều đúng, và câu hỏi chưa hỏi hết.

Ở đây không ai đọc sai số nào. Hai người bạn đang cãi nhau về một độ dốc. Độ dốc cho biết thứ này thay đổi bao nhiêu trong khi thứ kia thay đổi. Hoá học đầy những cặp như thế: nồng độ và thời gian, thể tích của một chất khí và áp suất của nó, tốc độ phản ứng và nhiệt độ.

Đã có ai bảo bạn là bạn không học được toán chưa? Với chương này, bạn chỉ cần biết trừ và chia. Mọi thứ khác được dựng ngay trên trang giấy, từng bước một, và dấu hiệu toán học nào cũng được nói thêm bằng lời. Đến cuối chương, bạn có thể lấy độ dốc từ một bảng số đo, tìm độ dốc của những công thức mà hoá học dùng nhiều nhất, và nói được mình tin nó đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- tính tốc độ trung bình từ hai số đo, kèm dấu và đơn vị, và nói nó đúng cho khoảng nào;
- nói độ dốc tại một điểm của đường cong là gì, và tìm nó bằng những bước ngày càng nhỏ;
- tìm độ dốc của những công thức mà hoá học dùng, như $c_0\,\mathrm{e}^{-kt}$ và $1/V$;
- lấy độ dốc từ số liệu đo được, và nói trong đó bao nhiêu là nhiễu;
- tìm đỉnh của một đường cong và điểm dốc nhất của nó, và nói chúng có nghĩa gì trong cốc.

## Bạn đã sẵn sàng chưa?

1. Một đường thẳng đi qua hai điểm $(2, 3)$ và $(6, 11)$. Độ dốc của nó là bao nhiêu? Tập math3:S14 nói về độ dốc của đồ thị.
2. $-4{,}5 - (-2{,}0)$ bằng bao nhiêu?
3. Khai triển $(x + 3)^2$.
4. $\ln \mathrm{e}^2$ và $\ln 1$ bằng bao nhiêu? Logarit có ở Chương 2 của tập này, và cả ở tập math3:S18.
5. Một lít dung dịch có 0,50 mol đường. Bạn rót một nửa sang cốc khác. Nồng độ trong cốc ấy là bao nhiêu?

Đáp án là $2$; $-2{,}5$; $x^2 + 6x + 9$; $2$ và $0$; vẫn là \qty{0.50}{mol/L}, vì một nửa lượng đường đã đi cùng một nửa lượng nước.

## Dự đoán

Một đồ thị vẽ nồng độ của chất A trong một cốc và của chất B trong một cốc khác, cả hai theo thời gian. Cả hai đường cong đều đi xuống. Chúng bắt đầu ở hai độ cao khác nhau, và sau năm phút thì cắt nhau. Tại chỗ cắt, chất nào phản ứng nhanh hơn? Hay ở đó chúng nhanh như nhau? Hãy viết câu trả lời ra giấy, kèm một lí do. @sec:the-slope-at-a-point sẽ trở lại với nó.
