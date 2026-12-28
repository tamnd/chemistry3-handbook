---
title: Hãy tự vẽ giản đồ
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/08-draw-the-chart-yourself.md
source_hash: 24f05d0a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.**

Trong @fig:pum-friction-chart, đường cong lúc nào cũng uốn, nhưng trên một đoạn ngắn thì trông nó thẳng. Trên loại giấy ấy, một đường thẳng là một luỹ thừa. Tính với luỹ thừa thì dễ. Vậy tin nó được đến đâu?

::: lab lab:pum-draw-the-chart (Một luỹ thừa dùng được, cho đến lúc không dùng được nữa) {kind=data data=T2/pipe-friction}

**Các con số.** Tám điểm này đo được trong các ống nhẵn, ở hai phòng thí nghiệm [@josephyang2008].

| Re | 8162 | 18 990 | 41 440 | 98 460 | 408 100 | 1 342 000 | 6 103 000 | 35 540 000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f$ | 0,0336 | 0,0267 | 0,0222 | 0,0182 | 0,0138 | 0,0113 | 0,0090 | 0,0071 |

1. Lấy logarit cơ số 10 của cả mười sáu số. Ba chữ số sau dấu phẩy là đủ.
2. Vẽ $\log f$ theo $\log\mathrm{Re}$ trên giấy kẻ ô. Lấy 1 cm cho 0,5 trên trục ngang và 1 cm cho 0,1 trên trục đứng.
3. Đặt thước qua *bốn điểm đầu*. Đọc độ dốc $n$. Đường thẳng ấy là $f = A\,\mathrm{Re}^n$. Tìm $A$ từ một chỗ trên đường.
4. Với mỗi điểm trong bốn điểm đầu, đường của bạn lệch bao nhiêu phần trăm?
5. Bây giờ dùng đường ấy cho bốn điểm còn lại. Đó là một lời dự báo. Hãy tính trước, rồi mới so với số đo được.
6. Tính $f$ cho điểm cuối bằng cả @eq:pum-smooth. Ba vòng là đủ. Trong hai công thức, cái nào gần hơn?
7. Viết một câu cho một người bạn muốn dùng luỹ thừa của bạn. Hãy nói người ấy được dùng nó ở đâu.

Nếu bạn thích máy tính, hãy lấy cả 85 điểm của bộ số liệu và để chương trình tìm đường thẳng.

:::

## Các con số nói gì {#sec:pum-chart-find}

Hãy che phần này lại cho đến khi bạn có đường của riêng mình.

Bốn điểm đầu nằm trên một đường thẳng có độ dốc −0,25, và $A$ vào khoảng 0,31. Với chúng, đường ấy chỉ lệch 1 %. Đến đây nó trông như một định luật. Nhiều sách in nó là $f = 0{,}316\,\mathrm{Re}^{-1/4}$.

| Re | 408 100 | 1 342 000 | 6 103 000 | 35 540 000 |
| --- | ---: | ---: | ---: | ---: |
| đo được | 0,0138 | 0,0113 | 0,0090 | 0,0071 |
| đường thẳng | 0,0127 | 0,0094 | 0,0065 | 0,0042 |
| đường thẳng so với đo được | −8 % | −16 % | −28 % | −41 % |

Mỗi bước, lời dự báo lại tệ hơn, và luôn lệch về một phía. Trong bốn điểm đầu chẳng có gì báo trước cho bạn. Công thức có logarit cho 0,0068 ở điểm cuối, thấp hơn 4 %. Nó uốn theo đúng cách các điểm uốn.

Công thức thực nghiệm là như thế. *Trong phạm vi của nó, nó là người giúp việc giỏi. Ra ngoài phạm vi, nó là kẻ xa lạ.* Vậy hãy ghi phạm vi cạnh mỗi công thức khớp với số đo, như chúng tôi đã ghi cạnh công thức của mình.

## Thay đổi một điều {#sec:pum-chart-change}

Cũng bộ số liệu ấy có các ống của Nikuradse với cát trên thành. Hãy lấy hàng có 30 hạt xếp vừa bề ngang ống và vẽ lên cùng tờ giấy. Nó rời đường của bạn ở đâu? Và có luỹ thừa nào của Re tả được nửa bên phải của nó không?
