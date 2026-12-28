---
title: Thêm vào thành bớt đi
source: content/I3-organometallic-chemistry/10-hydrogenation/08-more-is-less.md
source_hash: 1ef33796
translator: agent:vi-2026-12
reviewed_by: ""
---

Tám lần đo nằm trên bàn. Có người đã thay đổi mỗi lần một thứ, và ở hai lần cuối là hai thứ. Bạn được cái bảng và không gì hơn. Cái gì đứng chờ trong bình, và cái gì làm việc?

## Câu hỏi {#sec:hyg-runs-question}

*Dạng nào đứng chờ, cái gì phải đến với nó, và cái gì phải rời nó?*

Các lần đo này được *tính ra, không phải đo được*. Một chương trình lấy một phương trình tốc độ, chọn các con số cho nó, rồi thêm những sai số nhỏ vào kết quả. Phương trình nào thì có ghi bên dưới, ở phần so sánh. Mọi lượng đều là bội số của các lượng trong lần 1, vì vậy trong bảng không có lượng thật nào.

::: figure fig:hyg-runs {fig=i3-10-runs-of-the-data-lab width=1}
Tám lần đo được tính ra. Ô trống có cùng giá trị như ở lần 1.
:::

:::: lab lab:hyg-more-is-less (Bốn bậc từ tám lần đo) {kind=data data=hydrogenation-runs}

1. So lần 2 với lần 1. Rhodium gấp đôi thì làm gì? Nếu tốc độ tăng theo thừa số $f$ khi lượng chất tăng gấp đôi, thì bậc là $\log_2 f$, tức là $\ln f/\ln 2$.
2. Làm như thế với hydrogen (lần 3), với alkene (lần 4) và với phosphine (lần 5 và 6). Ở lần 6 lượng chất lớn gấp bốn, vậy hãy chia cho $\ln 4$.
3. Làm tròn mỗi bậc đến số nguyên gần nhất, và ghi lại bạn đã phải làm tròn đi bao nhiêu.
4. Nhìn lần 7. Alkene và phosphine đều tăng gấp đôi. Bạn thấy gì, và điều đó nói gì về cách hai thứ ấy đứng trong phương trình? Để dành lần 8 đến cuối.
5. Vẽ một chia cho tốc độ theo lượng phosphine chia cho lượng alkene. Với lần 2, trước hết hãy chia tốc độ cho 2. Kẻ một đường thẳng qua các điểm. Đọc xem nó gặp trục đứng ở đâu.
6. Giá trị trên trục chia cho giá trị của đường thẳng tại 1 là phần rhodium làm việc trong lần 1. Phần ấy lớn bao nhiêu, và bạn chắc chắn đến đâu?
7. Viết ra công thức của dạng đứng chờ. Số đếm của nó là bao nhiêu? Bạn có tìm thấy nó bằng một dụng cụ cho thấy từng phức không?

::::

## So sánh {#sec:hyg-runs-compare}

| Thay đổi | Thừa số của tốc độ | Bậc | Số nguyên |
| --- | --- | --- | --- |
| rhodium × 2 | $2{,}01/0{,}98 = 2{,}05$ | 1,04 | 1 |
| hydrogen × 2 | $0{,}98/0{,}98 = 1{,}00$ | 0 | 0 |
| alkene × 2 | $1{,}80/0{,}98 = 1{,}84$ | 0,88 | 1 |
| phosphine × 2 | $0{,}54/0{,}98 = 0{,}55$ | −0,86 | −1 |
| phosphine × 4 | $0{,}28/0{,}98 = 0{,}29$ | −0,90 | −1 |

*Bảng nói gì.* Một alkene phải đến, một phosphine phải đi, và hydrogen thì đã ở đó rồi. Vậy dạng đang chờ có rhodium, có *hydrogen*, và có nhiều hơn dạng làm việc một phosphine: $\ce{RhH2ClL3}$, với 18 electron. Chương trình đã dùng đúng phương trình này:

$$\text{tốc độ} = \frac{k[\mathrm{Rh}]}{1 + 9\,[\mathrm{P}]/[\mathrm{S}]}$$

*Lần 7* có tốc độ của lần 1. Phương trình chỉ biết *thương số* của phosphine và alkene. Hai thứ tranh nhau một chỗ trên kim loại, và nếu cả hai tăng gấp đôi thì cuộc tranh giành kết thúc như trước.

*Lần 8* là một phép thử, vì chúng ta chưa dùng đến nó. Theo phương trình này, alkene gấp bốn và hydrogen gấp đôi phải cho $10/(1 + 9/4) = 3{,}08$. Trong bảng là 3,02, và 2 phần trăm đúng bằng cỡ sai số của bảng.

*Vì sao 0,88 mà không phải 1?* Vì không phải toàn bộ kim loại đứng chờ. Nếu cứ mười nguyên tử đã có một nguyên tử làm việc, thì alkene gấp đôi không thể nâng con số ấy vượt quá số kim loại đang có. Một bậc phải làm tròn là dấu hiệu cho thấy ở phía ấy phương trình có một điểm dừng.

*Đường thẳng.* Một đường thẳng qua mọi điểm, coi trọng các điểm như nhau, gặp trục ở 0,14 và có giá trị 1,00 tại 1. Vậy 14 phần trăm làm việc. Chương trình đã đặt 10 phần trăm. Với những sai số chỉ 2 %, câu trả lời sai đến gần một nửa! Nhìn đường thẳng là bạn thấy vì sao: trục ở xa phần lớn các điểm, và thứ bạn tìm là một phần dư nhỏ giữa những con số lớn. Một báo cáo thật thà nói "từ 8 đến 18 phần trăm".

*Bạn có thấy nó không?* Dạng đang chờ thì có: chín phần mười số nguyên tử rhodium ở dạng ấy. Trong bảng của chúng ta, dạng làm việc cũng có mặt, với một phần mười. Trong bình thật, phần ấy nhỏ đến mức với cyclohexene không ai thấy nó (@sec:hyg-wrong-guests).

## Thay đổi một điều {#sec:hyg-runs-change}

Giả sử phức đỏ $\ce{RhClL3}$ đứng chờ, và hydrogen cộng vào chậm sau khi một phosphine đã đi. Hãy điền các tốc độ mà lần 2 đến lần 6 khi ấy sẽ có, một cách gần đúng. Riêng lần đo nào phân biệt hai trường hợp rõ nhất?

(Khoảng 2; 2; 1; 0,5 và 0,25. Cả lần 3 và lần 4 đều phân biệt được: khi ấy hydrogen sẽ đáng kể, còn alkene thì không. Lần 5 và lần 6 không cho biết gì, vì trong cả hai trường hợp đều có một phosphine phải rời đi.)
