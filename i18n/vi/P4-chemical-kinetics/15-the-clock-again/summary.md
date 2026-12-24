---
title: Tóm tắt
source: content/P4-chemical-kinetics/15-the-clock-again/summary.md
source_hash: 6fccd224
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai định luật cho một chiếc đồng hồ, và một cách để chọn giữa chúng. Cách ấy đáng giá hơn chiếc đồng hồ.

::: figure fig:clo-summary {fig=p4-15-summary-clock width=1}
Bốn nước đi: suy ra định luật, tìm khoảng cách, lập kế hoạch cho lần chạy, phân định bằng một con số.
:::

- Chiếc đồng hồ có một phân tử ẩn, $\ce{HOI}$, đứng ở một ngã rẽ (@mech:clo-fork). Nó đi tới cùng một ion iodide, hoặc quay về cùng một phân tử hydrogen peroxide. Cứ một phân tử đi tới thì số phân tử quay về là $x$ (@eq:clo-x).
- Trạng thái dừng của $\ce{HOI}$ cho định luật đầy đủ (@law:clo-whole-law): tất cả các lần gặp tạo ra nó, nhân với phần không quay về.
- Định luật có hai đầu đơn giản (@law:clo-both-ends). Khi $x$ nhỏ, hai bậc là một và một. Khi $x$ lớn, iodide có bậc hai, còn hydrogen peroxide có bậc 0. Ở giữa hai đầu, các bậc trượt đi, và tổng của chúng là 2.
- Tỉ số của hai thời gian chờ cho $x$ (@eq:clo-ratio). Chỗ tốt nhất để đo nó là quanh $x$ = 1.
- Hai nhóm *không* đứng ở hai đầu khác nhau. Hỗn hợp của họ nằm ở cùng một chỗ trên bản đồ (@fig:clo-where-each-stood). Năm 2019 không ai thay đổi hydrogen peroxide. Vì sao bậc theo iodine ra gần hai là một câu hỏi còn mở.
- Các hằng số từ những thí nghiệm khác đặt mọi chiếc cốc nhà bếp có pH 4 đến 6 vào đầu thứ nhất. Đó là một dự báo, không phải một phép đo.
- Những danh sách khác cho cùng định luật ấy, và cánh cửa của @eq:clo-door cho một định luật trông giống. Nhưng năng lượng của giai đoạn đầu giết nó ngay trên bàn giấy (@sec:clo-desk).
- Trước một lần chạy, hãy tính khoảng cách trên độ phân tán (@def:clo-gap-over-scatter). Với 4 trở lên, một trong hai câu chuyện phải ngã. Một hỗn hợp tốt hơn đáng giá hơn nhiều lần làm lại.
- Hãy viết ra quy tắc kết luận trước khi bạn rót (@alg:clo-verdict).
- Một cơ chế thì phù hợp với số liệu, hoặc đã được thử, hoặc chưa bị giết. Nó không bao giờ được chứng minh.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| --- | --- | --- |
| $t_\mathrm{s} = (c_0 - b_0)/r$ | @eq:clo-wait | vitamin C lấy ngay từng phân tử iodine; chỉ một ít hydrogen peroxide bị dùng mất |
| $x = k_4[\ce{H2O2}]/(k_3[\ce{I-}])$ | @eq:clo-x | ngã rẽ có hai chất tham gia |
| $r = k_2[\ce{I-}][\ce{H2O2}]/(1 + x)$ | @eq:clo-share-law | ngã rẽ, với $\ce{HOI}$ ở trạng thái dừng |
| $p = 1/(1 + x)$, $n = 2 - p$ | @eq:clo-orders | như trên; các bậc thuộc về một hỗn hợp |
| $x = (5 - R)/(R - 1)$ | @eq:clo-ratio | như trên, khi hydrogen peroxide ít hơn năm lần và mọi thứ khác bằng nhau |
| $g = \ln F/(s\sqrt{2/N})$ | @eq:clo-gap | độ phân tán $s$ đã biết, bằng nhau ở mọi thời gian, và không có độ lệch |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị |
| --- | --- | --- |
| $c_0$, $b_0$ | vitamin C và phân tử iodine lúc đầu | mol/L |
| $t_\mathrm{s}$ | thời gian chờ đến lúc xanh lam | s |
| $k_2$, $k_3$, $k_4$ | hằng số của ba giai đoạn ở ngã rẽ | L/(mol s) |
| $x$ | số $\ce{HOI}$ quay về, cứ một phân tử đi tới | 1 |
| $n$, $p$ | bậc theo iodide và theo hydrogen peroxide | 1 |
| $R$ | thời gian chờ của cốc loãng chia cho thời gian chờ của cốc đặc | 1 |
| $F$ | hệ số giữa hai dự báo | 1 |
| $s$, $u$ | độ phân tán tương đối của một thời gian; sai số chuẩn của trung bình $\ln R$ | 1 |
| $N$ | số cặp | 1 |
| $g$ | khoảng cách trên độ phân tán | 1 |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời trên giấy.

1. Hai lối ra của $\ce{HOI}$ là gì, và mỗi lối làm gì với vitamin C? (@sec:clo-fork)
2. Vì sao hydrogen peroxide rút khỏi định luật khi có rất nhiều nó? (@sec:clo-ends)
3. Khi hydrogen peroxide ít hơn năm lần, thời gian chờ tăng theo hệ số 3. $x$ là bao nhiêu? (@sec:clo-backwards)
4. Danh sách nào có thể có bậc 2 theo iodide và bậc 1 theo hydrogen peroxide, và điều gì đã giết nó? (@sec:clo-rival, @sec:clo-desk)
5. Vì sao ta đòi $g$ = 4, và vì sao 2 thì chưa đủ? (@sec:clo-gap-over-scatter)
6. Vì sao một cơ chế không bao giờ được chứng minh? (@sec:clo-never-proved)
