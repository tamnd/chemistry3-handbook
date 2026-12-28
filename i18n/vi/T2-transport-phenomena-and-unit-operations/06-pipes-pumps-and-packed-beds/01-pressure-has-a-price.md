---
title: Áp suất có giá của nó
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/01-pressure-has-a-price.md
source_hash: 0519fe11
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu khi các vòi đóng, vì nước đứng yên thì dễ hơn. Sau đó sẽ có người mở vòi.

## Độ cao, tính bằng mét nước {#sec:pum-height}

Một cột nước đè lên đáy của nó. Một mét nước cho $\rho g\times1\ \text{m} = 998\times9{,}81 = 9800$ Pa, tức là khoảng một phần mười bar. Vì thế có thể nói một áp suất bằng một độ cao. Mười mét nước là 0,98 bar, và một bar là 10,2 m nước. Những người làm việc với bơm lúc nào cũng nói như vậy, và họ gọi độ cao ấy là *cột áp*.

Trong ngôi nhà của chúng ta, ống ở tầng hầm có áp suất cao hơn không khí bên ngoài 5,0 bar. Đó là 51 m nước. Tầng mười cao hơn 30 m, nên ở đó còn lại 21 m, hay 2,1 bar. Mỗi tầng cao 3 m lấy đi 0,29 bar. Chẳng có gì mất cả. Nếu bạn mang áp kế đi xuống trở lại thì cứ mỗi tầng 0,29 bar ấy lại quay về.

::: figure fig:pum-needles-along-a-pipe {fig=t2-06-needles-along-a-pipe width=1}
Năm áp kế trên một ống nằm ngang dài 100 m. Ở trên, vòi cuối ống đóng, và mọi kim chỉ cùng một chỗ. Ở dưới, vòi mở, và kim nào cũng thấp hơn kim đứng trước. Các con số là số tròn của chúng tôi.
:::

Bây giờ lấy một ống nằm ngang để độ cao không còn góp phần (@fig:pum-needles-along-a-pipe). Khi vòi đóng, mọi áp kế chỉ như nhau. Khi vòi mở, chúng giảm dần dọc đường, cứ dài bằng nhau thì giảm bằng nhau. Phần này *không* quay về khi bạn đi ngược lại. Đó là cái giá của chuyển động.

## Ba cái ví {#sec:pum-three-purses}

Hãy đi theo một kilôgam nước. Áp suất của nó có thể đẩy một vật, độ cao của nó có thể giảm, và tốc độ của nó có thể va vào một vật. Đó là ba cái ví, và tiền chuyển được từ ví này sang ví kia. Chỉ có một lỗ thủng, đó là ma sát (@fig:pum-three-purses).

::: figure fig:pum-three-purses {fig=t2-06-three-purses width=1}
Ba cái ví của một kilôgam nước, đều tính bằng mét nước: áp suất, độ cao và tốc độ. Bơm bỏ thêm vào. Ma sát lấy ra, và phần ấy không trở về.
:::

::: theorem thm:pum-mechanical-balance (Cân bằng của một dòng chảy, tính bằng mét) {lean="none: bản tính năng lượng của một dòng chảy thật; cách suy ra ở ngay bên dưới"}
Một chất lỏng chảy đều từ chỗ 1 đến chỗ 2. Bơm ở giữa cho cột áp $H_\mathrm{p}$, còn ma sát lấy đi cột áp $H_\mathrm{f}$. Khi đó
$$ \frac{p_1}{\rho g} + z_1 + \frac{\bar u_1^2}{2g} + H_\mathrm{p} = \frac{p_2}{\rho g} + z_2 + \frac{\bar u_2^2}{2g} + H_\mathrm{f} . $$ {#eq:pum-balance}
Ở đây $z$ là độ cao của từng chỗ. Mỗi số hạng là một độ dài.
:::

::: derivation der:pum-balance (Những số mét ấy từ đâu ra) {lean="none: bản tính công cho một kilôgam"}
1. Lấy một kilôgam chất lỏng. Thể tích của nó là $1/\rho$, và thể tích này không đổi.
2. Ở chỗ 1, chất lỏng phía sau đẩy nó vào. Công này bằng áp suất nhân thể tích, $p_1/\rho$. Ở chỗ 2, nó đẩy chất lỏng phía trước và tốn công $p_2/\rho$.
3. Giữa hai chỗ, nó leo lên $z_2 - z_1$. Việc này tốn $g(z_2 - z_1)$.
4. Động năng của nó tăng thêm $(\bar u_2^2 - \bar u_1^2)/2$. (Trong dòng chảy rối, mọi phần của chất lỏng đều đi gần với tốc độ trung bình, nên ở đây ta được phép viết tốc độ trung bình.)
5. Bơm đưa vào công $w_\mathrm{p}$. Các lớp và các xoáy cọ vào nhau, biến công $w_\mathrm{f}$ thành nhiệt.
6. Cái gì vào thì phải ra: $p_1/\rho + gz_1 + \bar u_1^2/2 + w_\mathrm{p} = p_2/\rho + gz_2 + \bar u_2^2/2 + w_\mathrm{f}$. Chia mỗi số hạng cho $g$. Công tính cho một kilôgam, đem chia cho $g$, là một độ cao.
:::

Đây là một định luật, vì nó chính là bản tính năng lượng của Tập T1, với phần nhiệt gom vào một số hạng. Tất cả những gì ta chưa biết đều nằm trong $H_\mathrm{f}$. Phần còn lại của chương đi săn con số duy nhất này.

Nhiệt ấy là bao nhiêu? Ma sát với cột áp 10 m là 98 J cho mỗi kilôgam. Chừng ấy làm nước ấm thêm 0,023 K. Không bàn tay nào cảm thấy được. Vậy năng lượng không biến mất, nhưng không ai dùng nó được nữa. Với cái bơm thì nó đã mất.

::: figure fig:pum-line-of-pressure {fig=t2-06-line-of-pressure width=1}
Áp suất dọc một ống nằm ngang có đoạn giữa hẹp lại. Do tính ra. Ở chỗ ống hẹp lại, nước chạy nhanh hơn và áp suất tụt ngay. Ở chỗ ống lại rộng ra, một phần quay về, một phần mất trong các xoáy. Trong đoạn hẹp, đường này dốc hơn nhiều.
:::

@fig:pum-line-of-pressure có cả hai kiểu giảm trên cùng một đường. Ở miệng đoạn hẹp, áp suất được *đổi* thành tốc độ, và phần lớn sẽ quay về sau đó. Dọc theo ống, áp suất bị *tiêu* đi. Nếu thấy áp suất thấp ở một chỗ, hãy hỏi đó là kiểu nào trong hai kiểu ấy.

::: example ex:pum-tenth-floor (Ai trả tiền cho quãng đường?)
Ống trong nhà có bề ngang bên trong 15 mm, và vòi sen lấy 0,30 L/s. Áp kế ở tầng hầm giữ nguyên 5,0 bar, còn vòi sen cao hơn 30 m. Chúng ta mượn một con số của mục sau: dọc 30 m ống, ma sát là 0,70 bar.

*Tốc độ.* Diện tích là 1,77 cm², nên $\bar u = 1{,}7$ m/s, và $\bar u^2/2g = 0{,}15$ m. Đó là 0,014 bar.

*Cân bằng tính bằng mét.* Trước vòi còn lại $51{,}1 - 30 - 7{,}2 - 0{,}15 = 13{,}7$ m. Đó là 1,35 bar.

| Cái ví | tính bằng m | tính bằng bar |
| --- | ---: | ---: |
| lúc đầu | 51,1 | 5,00 |
| độ cao | 30,0 | 2,94 |
| ma sát | 7,2 | 0,70 |
| tốc độ | 0,15 | 0,014 |
| còn lại trước vòi | 13,7 | 1,35 |

*Nhìn lại.* Cái bơm của nhà máy nước, ở rất xa, đã trả tất cả. Độ cao lấy nhiều nhất, tốc độ gần như không lấy gì. Khi vòi đóng, ma sát bằng không, và kim trên cùng trở về 2,06 bar.
:::

::: figure fig:pum-check-which-needle {fig=t2-06-check-which-needle width=1}
Dùng cho câu hỏi thứ hai bên dưới. Nước chảy từ trái sang phải qua một ống nằm ngang có đoạn rộng, đoạn hẹp và đoạn vừa.
:::

::: check chk:pressure-has-a-price
1. Mọi vòi đều đóng. Áp kế ở tầng hầm chỉ 4,0 bar. Một áp kế cao hơn 12 m chỉ bao nhiêu?
2. Trong @fig:pum-check-which-needle, cả ba đoạn dài bằng nhau. Giữa hai áp kế cạnh nhau nào thì độ chênh lớn nhất?
3. Nước chảy xuống trong một ống thẳng đứng, chỗ nào cũng cùng tốc độ. Hai áp kế, cái này ở trên cái kia, chỉ cùng một áp suất. Ma sát trên mỗi mét là bao nhiêu?
:::
