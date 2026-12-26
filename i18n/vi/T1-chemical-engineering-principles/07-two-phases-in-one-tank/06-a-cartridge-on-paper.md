---
title: Một bình gas trên giấy
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/06-a-cartridge-on-paper.md
source_hash: e2013f14
translator: agent:vi-2026-12
reviewed_by: ""
---

Sau mỗi cốc trà, chuyện gì xảy ra trong bình gas? Bạn tìm ra bằng một cây bút chì và một cái bảng. Còn gas thì cứ để ở cửa hàng.

Chương này không có thí nghiệm ở nhà. Chỗ của bình gas là trên cái bếp của nó, và không ai mở, làm ấm, làm lạnh, nạp hay cân một bình gas để học bài. Mà lần này giấy còn là công cụ tốt hơn. Áp kế cho bạn thấy một áp suất, còn trên giấy bạn thấy *vì sao* nó giảm.

**Chưa có người nào làm thử.** Chương trình của chúng tôi đã làm các phép tính, nhưng chưa có bạn đọc nào đi hết trang này giúp chúng tôi.

## Sáu cốc trà {#sec:fls-six-cups}

**Câu hỏi.** Chất lỏng trong một bình gas là 10 mol, gồm 3 mol propane và 7 mol butane. Bình đứng trong tuyết ở 0 °C. Sáu lần, mỗi lần 1 mol khí đi ra. Khi ấy áp suất là bao nhiêu? Bạn đoán: ______ bar.

::: lab lab:fls-cartridge (Dùng cạn một bình gas trên giấy) {kind=activity materials=none}

Bạn cần giấy và một thứ để tính. Bài này mất chừng 40 phút. Hai người làm thì dễ hơn: một người đóng vai hơi và tính xem cái gì đi ra, người kia giữ sổ của chất lỏng.

::: figure fig:fls-paper-lab-cartridge {fig=t1-07-paper-lab-cartridge width=1}
Tờ giấy làm bài. Mỗi bước có bốn ô, và mũi tên đưa bạn trở lại ô đầu tiên, với ít chất lỏng hơn. Vòng đầu tiên đã được điền sẵn.
:::

**Quy tắc.** Ở 0 °C, propane có 4,74 bar và butane có 1,03 bar. Trong suốt một bước, khí giữ thành phần mà nó có lúc *bắt đầu* bước ấy.

**Một vòng.**

1. Lấy lượng propane còn lại chia cho lượng chất lỏng còn lại. Đó là $x$.
2. Tính áp suất bằng @eq:fls-line.
3. Tính phần của propane trong hơi, $y = 4{,}74\,x/p$.
4. Bây giờ 1 mol hơi này đi ra, vậy nó mang theo $y$ mol propane. Hãy trừ chừng ấy khỏi lượng propane, và trừ 1 mol khỏi lượng chất lỏng.

| Vòng | Chất lỏng, mol | Propane, mol | $x$ | $p$, bar | $y$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 10 | 3,000 | 0,300 | 2,14 | 0,664 |
| 2 | 9 | 2,336 | 0,260 | 1,99 | 0,617 |
| 3 | 8 | | | | |
| 4 | 7 | | | | |
| 5 | 6 | | | | |
| 6 | 5 | | | | |
| 7 | 4 | | | | |

Hãy điền các hàng trống. Rồi vẽ $p$ theo lượng chất lỏng còn lại, và đánh dấu 1,01 bar bằng một vạch gạch đứt.

:::

## Các hàng nói gì {#sec:fls-rows}

Hàng thứ ba của bạn phải bắt đầu với 1,719 mol propane, và hàng cuối với 0,077 mol. Các áp suất là 1,83; 1,65; 1,45; 1,26 và 1,10 bar. Chúng là các chấm trong @fig:fls-cartridge-empties.

**Bạn thấy:** áp suất đã giảm gần một nửa, mà vẫn còn 40 phần trăm chất lỏng.

**Các phân tử:** trong sáu mol đã đi ra, gần ba mol là propane. Trong mol đầu tiên, cứ ba phân tử thì có hai propane. Trong mol thứ sáu, bốn phân tử còn chưa có nổi một.

**Các kí hiệu:** $x$ giảm sau mỗi vòng, vì ở vòng nào $y$ cũng lớn hơn $x$. Chỉ cần thế thôi.

## Bước quá dài {#sec:fls-too-large}

Bây giờ hãy làm vòng thứ bảy. Lượng propane phải đi ra là 0,083 mol, mà chỉ còn 0,077. Tờ giấy của bạn cho một lượng nhỏ hơn 0.

Bình gas đã phạm luật chăng? Không, *quy tắc* của bạn mới sai. Trong bình thật, khí nghèo propane dần ngay trong lúc nó đi ra, còn bạn thì giữ nó giàu propane suốt cả một mol. Vì vậy mỗi bước dài lấy đi quá nhiều propane. Hãy thử nửa bước, mỗi lần 0,5 mol, làm lại từ đầu. Sau 6 mol còn 0,135 mol propane chứ không phải 0,077, và áp suất là 1,16 bar chứ không phải 1,10. Với những bước rất nhỏ, nó là 1,20 bar. Đó là đường cong trong hình.

> **Bước quá dài cũng cho ra một đáp số.** Chỉ có điều đáp số ấy sai. Vậy hãy tính lại với nửa bước. Nếu đáp số hầu như không dịch đi, bạn có thể tin nó.

## Thay đổi một điều {#sec:fls-change-one}

Mỗi thay đổi cần một tờ giấy mới, không cần bình gas mới.

- *Lạnh hơn.* Ở −10 °C, các áp suất là 3,45 và 0,696 bar. Ở vòng nào áp suất xuống thấp hơn áp suất của không khí ở mực nước biển? Chúng tôi tìm được 0,99 bar lúc bắt đầu vòng thứ năm, vậy sáu phần mười nhiên liệu sẽ nằm lại trong bình.
- *Một hỗn hợp khác.* Hãy đặt isobutane với 1,57 bar vào chỗ của butane, ở 0 °C. Sau sáu vòng, áp suất là 1,82 bar. Khi không còn propane nữa, nó có thể xuống đến đâu?
- *Ấm hơn.* Ở 20 °C, cũng hỗn hợp ấy lúc đầu có 3,96 bar, và khi chỉ còn butane thì có 2,08 bar. Mùa hè không người nấu ăn nào nhận ra điều gì. Nhưng propane vẫn cứ đi ra trước, và đến tháng Giêng thì cái bếp phải trả giá.
