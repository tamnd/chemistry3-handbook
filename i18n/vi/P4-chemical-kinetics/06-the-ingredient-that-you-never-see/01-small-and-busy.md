---
title: Ít mà bận rộn
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/01-small-and-busy.md
source_hash: 540dc9e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại với cái kệ. Một nghìn ổ bánh đến trong mười giờ, vậy cứ 36 giây có một ổ. Trung bình có một ổ nằm trên kệ. Một ổ bánh nằm đó bao lâu?

Bạn không cần đồng hồ bấm giây cho việc này. Nếu mỗi ổ ở lại một giờ thì lúc nào cũng có một trăm ổ nằm đó. Nếu mỗi ổ ở lại 36 giây thì có một. Vậy là 36 giây.

::: figure fig:nev-small-and-busy {fig=p4-06-small-and-busy width=1}
Lượng tồn là một, và dòng đi qua là một trăm mỗi giờ. Trên kệ có ít vì khách hàng nhanh. Nó không nói gì về việc có bao nhiêu ổ đi đến. Tự đặt ra.
:::

Bây giờ bạn trả lời được câu hỏi ở đầu chương. Cái kệ trống nói với bạn về *khách hàng*: một ổ bánh không phải đợi lâu. Về người thợ làm bánh, nó không nói gì cả. Nếu chỉ có một nửa số bánh thì kệ sẽ trống thường xuyên hơn, nhưng với một nghìn ổ nó cũng hay trống. Muốn biết về người thợ, bạn phải đếm thứ đi qua kệ, chứ không phải thứ nằm trên đó.

## Lượng tồn là dòng nhân với thời gian ở lại {#sec:nev-stock}

::: derivation der:nev-stock (Độ lớn của một lượng tồn) {lean="none: đếm thời gian mà mọi vị khách dùng, trong một ngày dài"}
Có nhiều vật đến một nơi, ở lại đó một lúc rồi đi. Hãy quan sát trong một thời gian dài $T$. Trong thời gian này có $N$ vật đến, và trung bình một vật ở lại $\bar t$. Hãy đếm số phút mà tất cả các vật ở đó, theo hai cách.

*Từng vật một:* có $N$ vật, trung bình mỗi vật là $\bar t$. Tổng là $N\bar t$.

*Từng thời điểm một:* ở mỗi thời điểm có một số vật nào đó đang ở đấy, và trung bình của số ấy là $\bar n$. Trên cả khoảng thời gian, tổng là $\bar n\,T$.

Đó là cùng một tổng, nên $\bar n\,T = N\bar t$. (Vài vật có mặt ở thời điểm đầu hoặc cuối thì không đáng kể trong một ngày dài.) Hãy chia cho $T$, và gọi $N/T$ là dòng:
$$ \text{lượng tồn} = \text{dòng} \times \text{thời gian ở lại trung bình}. $$ {#eq:nev-stock}
:::

Trong cách suy ra này không có gì biết đến ổ bánh. @fig:nev-stock-is-flow-times-stay có cùng một dòng ba lần, với ba thời gian ở lại khác nhau.

::: figure fig:nev-stock-is-flow-times-stay {fig=p4-06-stock-is-flow-times-stay width=1}
Trong cả ba hình, mỗi phút có hai người đến. Họ ở lại nửa phút, hai phút, năm phút. Vậy trung bình có 1, 4 và 10 người ở đó.
:::

Bây giờ hãy đặt các phân tử vào chỗ của những ổ bánh. A biến thành B, và B biến thành C. Dòng đi vào B là $k_1[\mathrm{A}]$. Một B ở lại bao lâu? Trong mỗi đơn vị thời gian, mỗi B có khả năng $k_2$ để rời đi, nên trung bình nó ở lại $1/k_2$ (@eq:req-mean-time ở F1). Nếu dòng không thay đổi nhiều trong một lần ở lại thì @eq:nev-stock nói rằng
$$ [\mathrm{B}] \approx k_1[\mathrm{A}] \times \frac{1}{k_2}. $$ {#eq:nev-first-stock}

Đó là công thức của F1 cho một chất gần như nấp kín (@eq:req-steady), và bây giờ bạn đọc được nó mà không cần đại số. Có ít B vì nó rời đi nhanh, và không vì lí do nào khác. Mấy chữ "trong một lần ở lại" chính là điều kiện, và mục sau biến chúng thành một con số.

::: example ex:nev-no3-stay (NO3 sống được bao lâu?)
Dinitrogen pentoxide phân huỷ qua nhiều giai đoạn, và $\ce{NO3}$ là một trong những chất nấp bên trong trên đường đi (@mech:fas-n2o5 ở P2). Nó gặp một $\ce{NO2}$ và đóng lại thành $\ce{N2O5}$. Ở 25 °C, trong nitơ ở 1 bar, việc này có hằng số $\qty{7.5e8}{L/(mol s)}$, tính từ các hằng số đã được đánh giá trong [@atkinson2004, trang 1589]. Cho 1,0 mmol/L $\ce{NO2}$ và cũng chừng ấy $\ce{N2O5}$. *Một $\ce{NO3}$ ở lại bao lâu, và có bao nhiêu chất ấy?*

*Thời gian ở lại.* Khả năng bị bắt là $7{,}5 \times 10^{8} \times 1{,}0 \times 10^{-3} = 7{,}5 \times 10^{5}$ mỗi giây, nên trung bình nó ở lại $\qty{1.3e-6}{s}$, hơn một phần triệu giây một chút.

*Dòng.* Một $\ce{N2O5}$ mở ra với 0,044 mỗi giây (@sec:fas-not-the-first), và điều này cho $\qty{4.4e-5}{mol/(L s)}$.

*Lượng tồn.* $4{,}4 \times 10^{-5} \times 1{,}3 \times 10^{-6} = \qty{5.9e-11}{mol/L}$. Đó là một $\ce{NO3}$ cho mỗi 17 triệu $\ce{N2O5}$.
:::

Một trong 17 triệu, thế mà toàn bộ khí màu nâu trong bình đã đi qua nó. Đây là tiệm bánh ấy, với các phân tử.

## Điểm cao nhất của B {#sec:nev-most-of-b}

Trong chuỗi $\ce{A -> B -> C}$, chúng ta không cần chữ "xấp xỉ" nào, vì F1 đã giải nó rồi (@eq:req-chain). B đi lên, đến một đỉnh rồi lại đi xuống. Trong @fig:nev-hidden-curve, đường cong của nó được vẽ thêm một lần nữa, cao gấp mười, vì khó nhìn thấy đường thật ở bên cạnh A và C.

::: figure fig:nev-hidden-curve {fig=p4-06-hidden-curve width=1}
A, B và C với $k_1$ = 1 và $k_2$ = 10 mỗi giờ. Đường đứt nét là B, vẽ cao gấp mười. Tính ra.
:::

Đỉnh cao bao nhiêu? Hãy viết $r = k_2/k_1$ cho tỉ số của hai hằng số. Đỉnh đến lúc $k_1 t_\mathrm{max} = \ln r/(r-1)$ (@eq:req-tmax-ratio). Vào lúc ấy, phần đến bằng phần đi, nên $[\mathrm{B}] = [\mathrm{A}]/r$ một cách *chính xác*, và A vẫn là $[\mathrm{A}]_0\,\mathrm{e}^{-k_1 t_\mathrm{max}}$. Mà $\mathrm{e}^{-\ln r/(r-1)}$ cũng chính là $r^{-1/(r-1)}$. Thêm một $1/r$ ở phía trước, và các số mũ cộng lại:
$$ \frac{[\mathrm{B}]_\mathrm{max}}{[\mathrm{A}]_0} = r^{-r/(r-1)}. $$ {#eq:nev-most-of-b}

::: example ex:nev-how-small (Nhiều nhất có bao nhiêu B?)
Hãy lấy các tỉ số 2, 5, 10, 50 và 100. Với $r = 10$, số mũ là $-10/9 = -1{,}111$, và $10^{-1{,}111} = 0{,}077$.

| Tỉ số $k_2/k_1$ | Thời điểm của đỉnh, theo đơn vị $1/k_1$ | B nhiều nhất, theo phần trăm của lúc đầu |
| --- | --- | --- |
| 2 | 0,69 | 25 |
| 5 | 0,40 | 13,4 |
| 10 | 0,26 | 7,7 |
| 50 | 0,080 | 1,85 |
| 100 | 0,047 | 0,95 |

Vậy câu trả lời cho câu hỏi ở những trang mở đầu là 8 phần trăm. Nếu bạn nói 10 thì bạn đã có ý đúng: B bằng một phần mười của A. Nhưng ở đỉnh thì A không còn là 100 phần trăm nữa. Nó là 77.
:::

Với những tỉ số lớn, lượng B nhiều nhất gần với $1/r$ của lúc đầu, và đỉnh đến sớm. @fig:nev-largest-b cho thấy hai đường cong cùng đi xuống thế nào.

::: figure fig:nev-largest-b {fig=p4-06-largest-b width=0.8}
Lượng B nhiều nhất theo tỉ số của các hằng số, trên các trục logarit. Đường đứt nét là $1/r$, và với những tỉ số lớn thì hai đường khớp nhau. Tính ra.
:::

::: figure fig:nev-make-it-reactive {fig=p4-06-make-it-reactive width=1 interactive=make-it-reactive}
Hãy làm giai đoạn thứ hai nhanh hơn. B hạ xuống, đỉnh của nó dời sang trái, còn C hầu như không thay đổi.
:::

Hãy nhìn C trong @fig:nev-make-it-reactive trong lúc bạn thay đổi hằng số. Từ $r = 10$ đến $r = 100$, chất B nấp bên trong hiếm đi mười lần, còn đường cong của C chỉ dịch vài phần trăm. Vậy sản phẩm không ghi lại rằng B đã ít đến đâu. Đó là lí do khiến người ta khó biết về B khi đứng từ bên ngoài, và chúng ta sẽ còn gặp sự phiền toái này cho đến mục cuối.

::: check chk:small-and-busy
1. Một cửa hàng có 120 khách trong một giờ, và trung bình mỗi người ở lại 5 phút (@fig:nev-check-stock). Có bao nhiêu người trong cửa hàng?
2. Hai chất nấp bên trong có cùng một nồng độ nhỏ. Chất này ở lại một giây, chất kia một mili giây. Điều gì khác nhau?
3. Một chuỗi có $k_1 = 3$ và $k_2 = 30$ mỗi phút. Một chuỗi khác có $k_1 = 0{,}2$ và $k_2 = 2$ mỗi năm. Ở chuỗi nào thì lượng B nhiều nhất lớn hơn?
4. Có người tìm thấy một vết B, bằng một phần nghìn của A, và nói: "B là chuyện bên lề. Chỉ một phần nghìn của phản ứng đi qua nó." Sai ở đâu?
:::

::: figure fig:nev-check-stock {fig=p4-06-check-stock width=0.8}
Cho câu 1 của phần tự kiểm tra. Cánh cửa với máy đếm của nó, và thời gian in trên một tấm vé. Tự đặt ra.
:::

Một lượng tồn nhỏ khi thời gian ở lại ngắn. Điều này được nói cho một dòng hầu như không thay đổi. Nhưng A cạn dần, nên dòng đi vào B lúc nào cũng giảm. Điều đó làm hỏng bao nhiêu?
