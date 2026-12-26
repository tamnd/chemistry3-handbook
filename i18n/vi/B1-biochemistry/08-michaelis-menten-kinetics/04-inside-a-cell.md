---
title: Trong một tế bào
source: content/B1-biochemistry/08-michaelis-menten-kinetics/04-inside-a-cell.md
source_hash: 29f97a7b
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong ống nghiệm, *bạn* chọn lượng cơ chất. Trong tế bào thì không ai chọn. Enzyme này làm ra một chất, enzyme sau dùng nó, và lượng chất ấy cứ lên rồi xuống. Một enzyme phản ứng thế nào với chuyện đó?

## Gấp đôi cơ chất {#sec:mmk-dose}

Hãy cho cơ chất gấp đôi và hỏi tốc độ tăng bao nhiêu lần. Từ @eq:mmk-law, với $x = [\mathrm{S}]/K_\mathrm{M}$, hệ số là
$$ \frac{r(2x)}{r(x)} = \frac{2(1 + x)}{1 + 2x}. $$ {#eq:mmk-doubling}

| $x$ lúc trước | 0,1 | 0,5 | 1 | 2 | 10 |
| ---------------- | --- | --- | --- | --- | --- |
| hệ số của tốc độ | 1,83 | 1,50 | 1,33 | 1,20 | 1,05 |

Một enzyme ở xa dưới $K_\mathrm{M}$ của nó thì đi theo cơ chất. Đến nhiều gấp đôi thì nó làm gần gấp đôi, và cơ chất không ứ lại. Nhưng phần lớn số túi của nó để trống, mà tế bào đã phải làm ra tất cả chúng. Một enzyme ở xa trên $K_\mathrm{M}$ thì được dùng triệt để, và nó không đáp lại được điều gì cả (@fig:mmk-dose).

::: figure fig:mmk-dose {fig=b1-08-dose-and-response width=0.97}
Cơ chất gấp đôi ở ba chỗ trên đường cong. Cả hai trục đều là thang luỹ thừa của mười, nên những độ dài bằng nhau là những hệ số bằng nhau. Mũi tên sang phải lúc nào cũng là hệ số hai. Mũi tên lên trên cứ ngắn dần, với các hệ số 1,83; 1,33 và 1,05.
:::

Gần $K_\mathrm{M}$, một enzyme được mỗi thứ một ít: một nửa số túi được dùng, và tốc độ vẫn còn đáp lại. Đó là một lí lẽ bênh vực những enzyme làm việc gần $K_\mathrm{M}$ của chúng, và bạn sẽ gặp nó trong nhiều cuốn sách. Lí lẽ ấy cho biết một enzyme như thế làm được gì. Nó không cho biết trong một tế bào thật có bao nhiêu enzyme ở chỗ đó. Muốn biết thì phải đo cả cơ chất lẫn $K_\mathrm{M}$, và chúng tôi chưa tìm được bảng nào có cả hai mà lại mở cho mọi người để chúng tôi kiểm tra.

## Khi dòng chảy đã định trước {#sec:mmk-flow}

Hãy lật ngược câu hỏi. Một enzyme trong một chuỗi phản ứng nhận mỗi giây một lượng cơ chất cố định từ enzyme đứng trước. Nó *phải* biến cơ chất thành sản phẩm với đúng tốc độ ấy. Khi đó cơ chất tăng lên cho đến lúc enzyme đủ nhanh. Hãy giải @eq:mmk-law để tìm cơ chất:
$$ [\mathrm{S}] = K_\mathrm{M}\,\frac{r}{r_\mathrm{max} - r}. $$ {#eq:mmk-needed-substrate}

::: example ex:mmk-traffic-jam (Mười phần trăm cuối cùng)
Bao nhiêu cơ chất dồn lại nếu dòng chảy bằng 50, 80, 90 và 99 phần trăm của $r_\mathrm{max}$?

*Lời giải.* $K_\mathrm{M}$, $4K_\mathrm{M}$, $9K_\mathrm{M}$ và $99K_\mathrm{M}$.

*Kiểm tra.* Đó là các con số của @ex:mmk-multiples, đọc ngược lại.
:::

Khi dòng chảy đi từ 50 đến 80 phần trăm, cơ chất nhiều lên gấp bốn. Từ 90 đến 99, nó nhiều lên gấp mười một, chỉ để được thêm một phần mười. Còn nếu dòng chảy lớn hơn $r_\mathrm{max}$, cơ chất không bao giờ dừng lại. Bạn biết chuyện này từ đường phố: khi con đường gần hết sức chứa, thêm vài chiếc xe là có một hàng dài. Vậy một tế bào cần một lượng enzyme dự trữ trông như phí phạm, và nó cần những cách khác để lái dòng chảy. Một cách là enzyme có nhiều chỗ cùng mở ra. Một cách khác là một vị khách chặn cái túi lại.

::: check chk:inside-a-cell
1. Cơ chất của một enzyme tăng từ 2 đến 4 lần $K_\mathrm{M}$. Tốc độ tăng bao nhiêu lần?
2. Một enzyme gánh 60 phần trăm tốc độ cao nhất của nó. Cơ chất của nó bằng mấy lần $K_\mathrm{M}$? Điều gì xảy ra nếu dòng chảy tăng thêm một nửa?
3. Một enzyme có $K_\mathrm{M}$ nhỏ thì đầy với mọi lượng cơ chất có thể gặp trong tế bào. Điều đó có gì hay và có gì dở?
:::
