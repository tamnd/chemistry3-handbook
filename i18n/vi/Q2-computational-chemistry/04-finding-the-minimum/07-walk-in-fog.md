---
title: Đi trong sương mù
source: content/Q2-computational-chemistry/04-finding-the-minimum/07-walk-in-fog.md
source_hash: "c7eb9079"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một hoạt động trên giấy.** Nó mất khoảng 40 phút, và hai người thì tốt hơn một người. Chưa có người nào làm thử giúp chúng tôi.

## Câu hỏi

Bạn cần bao nhiêu câu hỏi để tìm ra ô thấp nhất của một vùng đất mà bạn không nhìn thấy? Và làm sao bạn biết đó là ô thấp nhất?

::: lab lab:min-walk-in-fog (Bốn trăm ô) {kind=activity materials=none}

Bạn cần hai cây bút chì và giấy kẻ ô vuông. Không có gì trong hoạt động này làm bạn đau được.

**Hai vai.** Một người là *vùng đất*. Cô giữ tờ giấy của @fig:min-lab-sheet và không cho ai xem. Người kia là *người đi bộ*. Anh có một hình vuông trống gồm 20 nhân 20 ô, với các chữ từ A đến T ở mép trên và các số từ 1 đến 20 ở mép bên.

**Trước khi bắt đầu.** Người đi bộ viết ra mình sẽ cần bao nhiêu câu hỏi: 10, 40 hay 100.

**Chuyến đi.**

1. Người đi bộ nêu tên một ô, ví dụ J10.
2. Vùng đất trả lời hai điều và không hơn: độ cao, và hướng của mũi tên, "sang trái và xuống". Mũi tên cho thấy một quả bóng sẽ lăn về đâu.
3. Người đi bộ ghi độ cao vào hình vuông của mình và vẽ mũi tên. Rồi anh nêu tên ô tiếp theo. Đó có thể là ô bên cạnh hoặc một ô ở xa.
4. Khi nghĩ rằng mình đang đứng ở ô thấp nhất, anh nói ra. Vùng đất chưa trả lời.
5. Người đi bộ viết một câu: "Tôi tin như thế, vì ..."

**Rồi nhìn.** Đặt hai tờ giấy cạnh nhau. Nối các ô của chuyến đi bằng một nét bút. Đếm số câu hỏi.

**Đổi vai.** Ở vòng thứ hai, vùng đất xoay tờ giấy ngược từ trên xuống dưới. Bây giờ ô A1 là ô trước đó mang tên T20, và trên giấy mọi mũi tên đều chỉ về phía ngược lại. Cứ đọc nó đúng như nó đang nằm.

**Không có ai cùng chơi?** Vậy hãy che tờ giấy bằng một tấm bìa có một lỗ to bằng một ô.

:::

::: figure fig:min-lab-sheet {fig=q2-04-lab-map-to-walk-on width=1}
Tờ giấy của vùng đất. Mỗi ô có độ cao của nó, và mũi tên chỉ về ô bên cạnh nằm ở phía xuống dốc. Các con số nhỏ, nên hãy phóng to tờ giấy trên màn hình hoặc trên một bản sao. Người đi bộ không được nhìn vào nó.
:::

## So sánh

Hãy làm phần của mình trước. Đây là các con số của chúng tôi. Chúng tôi thả một người đi bộ đơn giản lên cùng tờ giấy ấy, mỗi lần xuất phát từ một ô, đủ 400 ô. Cô đi một ô theo mũi tên. Nếu ở đó đất không thấp hơn, cô hỏi các ô bên cạnh khác, bắt đầu từ những ô sát hướng mũi tên. Cô dừng lại khi mọi ô bên cạnh đều cao hơn.

| Nơi kết thúc | Độ cao | Số chỗ xuất phát dẫn đến đó | Số câu hỏi trung bình |
| --- | ---: | ---: | ---: |
| P8 | −146 | 183 | 16 |
| G12 | −80 | 162 | 14 |
| B18 | −106 | 55 | 12 |

Vậy cô cần 9 đến 26 câu hỏi, và hơn một nửa số chuyến đi của cô kết thúc nhầm thung lũng.

*Tám câu hỏi cuối.* Một người đi bộ xuất phát ngay ở ô đúng vẫn phải hỏi chín lần. Một câu hỏi cho anh biết độ cao, và tám câu nữa cho anh biết mọi ô bên cạnh đều cao hơn. Vậy phép thử tốn ngang một đoạn dài của chuyến đi. Với các phân tử cũng thế.

*Điều không ai biết được.* Câu "Tôi tin như thế, vì mọi ô bên cạnh đều cao hơn" đúng ở P8, và nó cũng đúng ở G12 và ở B18. Nếu bạn đã viết "đây là ô thấp nhất của cả vùng đất" thì lí do của bạn là gì? Một chuyến đi không thể cho bạn lí do nào cả.

*Điều có thể bạn đã làm tốt hơn.* Nhiều người hỏi bốn, năm ô cách xa nhau trước khi đi. Đó là cách dùng câu hỏi khôn ngoan. Với năm chỗ xuất phát rút thăm, trong 100 trường hợp thì có 95 trường hợp ít nhất một chuyến đi đơn giản kết thúc ở P8.

*Bạn biết vùng đất này.* Nó là mặt thử của @fig:min-map. Chúng tôi đã đổi chỗ $x$ và $y$, để bạn không nhận ra ngay. P8 là thung lũng bên trái, B18 là thung lũng bên phải, và G12 là thung lũng ở giữa.
