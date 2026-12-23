---
title: Bốn cách để sai
source: content/F1-mathematics-for-chemists/12-approximation/05-four-ways-to-go-wrong.md
source_hash: c8a4c5a6
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều học sinh dùng tỉ lệ thuận ở khắp nơi, kể cả nơi nó không thể đúng. Wim Van Dooren và các đồng nghiệp gọi đó là ảo tưởng tuyến tính [@vandooren2003]. Một trong những ví dụ của họ là một hình có các cạnh dài gấp đôi. Nhiều học sinh nói diện tích của nó lớn gấp đôi. Ô đầu tiên dưới đây nói về thói quen ấy. Ba ô còn lại là những lỗi mà chính chương này dễ gây ra, chứ không phải danh sách lấy từ một nghiên cứu. Hãy trả lời câu hỏi trong mỗi ô trước khi đọc tiếp.

::: misconception mis:apx-proportional (Không phải cái gì thay đổi cũng tỉ lệ thuận)
Trong ngày đầu, một nguồn mất 0,50 phần trăm số nguyên tử. Trong 100 ngày nó mất bao nhiêu? "Gấp một trăm lần, 50 phần trăm."

Nó mất 39 phần trăm. Phần mất đi chỉ tỉ lệ thuận với thời gian ở gần lúc đầu, nơi mắt không phân biệt được đường cong với tiếp tuyến của nó. Mỗi ngày về sau lấy nửa phần trăm của mình từ một phần còn lại nhỏ hơn. @fig:apx-proportional cho thấy bốn đường cong của hoá học cùng tiếp tuyến của chúng. Với bước nhỏ, cả bốn trông như tỉ lệ thuận, mà không đường nào tỉ lệ thuận cả (@sec:the-tangent-stands-in).
:::

::: figure fig:apx-proportional {fig=f1-12-proportional-to-all width=1}
Bốn định luật, và thói quen ấy biến chúng thành gì. Màu lục: định luật. Màu nâu đỏ: đường thẳng qua điểm đầu. (a) Phần polonium đã phân rã. (b) Khối lượng của một tinh thể hình lập phương, khi cạnh của nó dài ra. (c) Tốc độ của một phản ứng có hàng rào 50 kJ/mol, khi trời ấm lên. (d) Thể tích của một khối khí, khi áp suất tăng.
:::

::: misconception mis:apx-small-zero (Nhỏ không có nghĩa là không)
"$K_\mathrm{a}$ là 0,0000174, thế thì coi như chẳng có gì. Tôi bỏ nó đi."

Khi ấy acid không cho chút oxonium nào, và giấm sẽ có pH của nước. Trong một tích, thừa số nhỏ cũng quan trọng như thừa số lớn. Tự nó, một con số chẳng lớn chẳng nhỏ. Nó nhỏ *so với* một cái gì, và cái ấy phải đứng trong cùng một tổng (@sec:apx-compare). @fig:apx-small-zero cho thấy một số hạng nhỏ bỏ được và một số hạng không bỏ được.
:::

::: figure fig:apx-small-zero {fig=f1-12-small-means-zero width=1}
Hai tổng có cùng một số nhỏ 0,02. Bên trái, nó đứng cạnh 5, và bỏ nó đi thì gần như không có gì thay đổi. Bên phải, hai số lớn triệt tiêu nhau, và nó là tất cả những gì còn lại.
:::

::: misconception mis:apx-display (Nhiều chữ số hơn trên màn hình không phải là nhiều chữ số đúng hơn)
Hai học sinh tính phần acid chưa phân li ở @sec:digits-that-die. Một bạn có máy tám chữ số và được 0. Bạn kia có máy mười chữ số và được $8{,}50000000\times10^{-11}$. Đáp số thứ hai có tốt đến chín chữ số không?

Nó chỉ tốt đến hai, vì giá trị đúng là $8{,}332\times10^{-11}$. Các số không là do máy điền vào. Màn hình có chỗ cho bao nhiêu chữ số thì hiện bấy nhiêu. Bao nhiêu trong số đó đúng thì tuỳ vào dữ liệu, vào công thức và vào những gì đã triệt tiêu dọc đường (@sec:apx-worth).
:::

::: misconception mis:apx-dilute (Acid loãng không phải là acid yếu)
"Trong dung dịch loãng cái gì cũng nhỏ. Vậy ở đó công thức gần đúng phải tốt nhất."

Ở đó nó tệ nhất. "Yếu" nghĩa là chỉ một *phần* nhỏ của acid phân li. Trong dung dịch loãng, phần ấy lớn hơn, và công thức gần đúng bỏ đi đúng phần ấy. Với ethanoic acid 1 mol/L, nó sai 0,2 phần trăm, còn với 0,0001 mol/L thì sai 23 phần trăm (@ex:apx-acid). Trong P2, bốn góc mạnh, yếu, đặc và loãng có một mục riêng (@sec:pro-two-questions).
:::

Cả bốn lỗi có chung một cách chữa. Trước khi bỏ một thứ đi, hoặc tin một chữ số, hãy hỏi: nhỏ so với cái gì? Rồi thay vào một con số và nhìn xem.
