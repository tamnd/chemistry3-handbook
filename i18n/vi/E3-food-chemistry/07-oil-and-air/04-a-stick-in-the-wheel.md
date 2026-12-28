---
title: Que chặn bánh xe
source: content/E3-food-chemistry/07-oil-and-air/04-a-stick-in-the-wheel.md
source_hash: 93d545d4
translator: agent:vi-2026-12
reviewed_by: ""
---

Dầu mẫu trong @ex:oil-turns mất phần trăm đầu tiên trong ba giờ. Dầu óc chó ở 40 °C cần nhiều ngày cho việc ấy, và dầu trong chai kín cần nhiều tháng. Trong dầu thật có một thứ đứng giữa các gốc tự do và các mạch. Cây đã đặt nó vào đó. Chúng ta ép nó ra khỏi hạt cùng với dầu.

## Một nguyên tử hydrogen, rồi im lặng {#sec:oil-stick}

Bạn đã biết chất này từ O1. Vitamin E, tên hoá học là tocopherol, có một nhóm O−H trên một vòng benzene (@sec:rad-rest). Nó trao nguyên tử hydrogen này cho gốc peroxyl trước khi một mạch dầu kịp làm thế. Ở đây chúng ta viết $\ce{AH}$ cho mọi chất chống oxi hoá thuộc loại này:
$$ \begin{aligned} &\ce{ROO^. + AH -> ROOH + A^.} \\ &\ce{ROO^. + A^.} \longrightarrow \text{sản phẩm không có electron đơn lẻ}. \end{aligned} $$

::: figure fig:oil-stick {fig=e3-07-stick-in-the-wheel width=1}
Vitamin E trao nguyên tử hydrogen của nó cho một gốc peroxyl. Ở đây chỉ vẽ phần làm việc, còn cái đuôi dài được viết là R′.
:::

Dòng thứ nhất vẫn làm ra một hydroperoxide. Nhưng hạt ở lại không phải là một gốc của dầu. Đó là $\ce{A^.}$, một gốc trầm lặng, và nó không đi tìm mạch tiếp theo. @fig:oil-quiet-radical cho thấy vì sao. Rồi một gốc peroxyl thứ hai đến, và cả hai cùng mất đi. Vậy một phân tử chất chống oxi hoá lấy *hai* gốc tự do ra khỏi dầu. Chúng ta gọi con số này là $n$, và với vitamin E thì nó là 2.

::: figure fig:oil-quiet-radical {fig=e3-07-quiet-radical width=1}
Vì sao gốc mới không đi tiếp. Electron đơn lẻ của phần có vòng có thể đứng ở nguyên tử oxygen và ở ba chỗ trên vòng. Trong một gốc $\ce{RO^.}$ nó chỉ có một chỗ.
:::

::: example ex:oil-who-wins (Một chọi hai nghìn)
**Các gốc peroxyl đi đâu?** *Một thứ dầu có 2,15 mol/L linoleic acid và 1,0 mmol/L vitamin E. Hằng số tốc độ với một gốc peroxyl là 62 L/(mol s) cho mạch dầu và $3{,}5 \times 10^6$ L/(mol s) cho vitamin [@pratt2011]. Bao nhiêu phần gốc peroxyl đi đến vitamin? Với lượng nào thì mỗi bên được một nửa?*

*Lời giải.* Hai tốc độ tính cho một gốc tự do là
$$ 62 \times \qty{2.15}{} = \qty{133}{s^{-1}}, \qquad \qty{3.5}{} \times 10^{6} \times \qty{1.0}{} \times 10^{-3} = \qty{3500}{s^{-1}}. $$
Vitamin nhận $3500/(3500 + 133) = 0{,}96$ số gốc, dù mỗi phân tử của nó đứng trước 2000 mạch dầu. Mỗi bên được một nửa khi $3{,}5 \times 10^6\,[\ce{AH}] = 133$, tức là ở $[\ce{AH}] = \qty{3.8e-5}{mol/L}$, hay 16 mg vitamin E trong một lít.

*Kiểm tra.* Con số này chưa đến một phần hai mươi của lúc đầu. Vậy người gác giữ được gần như đến phân tử cuối cùng, rồi gục ngã đột ngột. Đó là chỗ gãy trên đường cong.
:::

## Thời gian mà bạn tính được {#sec:oil-lag-law}

Nếu người gác nhận gần như mọi gốc tự do, thì ta biết nó bị dùng hết nhanh đến đâu. Gốc tự do đến với tốc độ $R_\mathrm{i}$, và mỗi phân tử $\ce{AH}$ nhận $n$ gốc.

::: law law:oil-lag (Quãng chờ của dầu có chất bảo vệ) {lean="none: một phép đếm gốc tự do, đúng khi người gác nhận gần như tất cả"}
Quãng chờ bằng số gốc tự do mà chất chống oxi hoá nhận được, chia cho tốc độ chúng đến:
$$ t_\mathrm{lag} = \frac{n\,[\mathrm{AH}]_0}{R_\mathrm{i}}. $$ {#eq:oil-lag}
Ở đây $n$ vào khoảng 2 với vitamin E. Định luật này đúng khi chất chống oxi hoá nhận gần như mọi gốc tự do, và khi các lần khởi đầu đến đều đặn.
:::

Đó là định luật của một cái bể bị rò. Lấy lượng nước chia cho lưu lượng thì được thời gian. Trong phòng thí nghiệm người ta dùng định luật này theo chiều ngược lại. Họ đo quãng chờ, rồi từ đó tìm ra $R_\mathrm{i}$ hoặc $n$ [@baschieri2021].

::: example ex:oil-lag (Mười hai ngày yên ả)
**Một milimol giữ được bao lâu?** *Một thứ dầu ở 40 °C có 1,0 mmol/L chất chống oxi hoá với $n = 2$. Gốc tự do mới đến với tốc độ $\qty{2e-9}{mol/(L s)}$. Quãng chờ dài bao nhiêu?*

*Lời giải.*
$$ t_\mathrm{lag} = \frac{2 \times \qty{1.0}{} \times 10^{-3}}{2 \times 10^{-9}} = \qty{1.0e6}{s} = \qty{278}{h}, $$
tức 11,6 ngày.

*Kiểm tra.* Hãy so với 3 giờ cho một phần trăm trong @ex:oil-turns. Số lần khởi đầu ở hai bên như nhau. Một phân tử chất chống oxi hoá cho 2000 mạch đã biến 3 giờ thành 12 ngày. Nếu cái chai trong bếp giữ được hai năm thì các lần khởi đầu của nó phải hiếm hơn nhiều, khoảng $\qty{3e-11}{mol/(L s)}$ cho cùng lượng ấy.
:::

Bây giờ hãy lấy tờ giấy từ đầu chương ra. Bạn đã vẽ gì cho lượng bảo vệ nhiều gấp đôi?

::: figure fig:oil-twice {fig=e3-07-twice-as-much-twice-as-late width=1 interactive=twice-as-much-twice-as-late}
Hydroperoxide trong một thứ dầu mẫu với 0; 0,5; 1 và 2 mmol/L chất chống oxi hoá. Mô hình dùng các hằng số tốc độ của @ex:oil-turns và @ex:oil-who-wins, và có đủ không khí. Các phần dốc song song với nhau.
:::

Trong @fig:oil-twice, nhiều gấp đôi cho một quãng chờ dài gấp đôi. Rồi sau đó? Sau đó dầu ấy lên dốc y như những dầu kia. Chất chống oxi hoá không làm chậm phần bị ôi, vì khi phần ấy bắt đầu thì chẳng còn chất chống oxi hoá nào. Nó chỉ kéo dài quãng chờ. Nếu hai đường cong của bạn có độ dốc khác nhau ngay từ ngày đầu, thì nhiều người cũng nghĩ như bạn, và bạn vừa tìm ra cách hiểu sai hay gặp nhất về chất chống oxi hoá.

::: example ex:oil-tocopherol (Thứ mà cái hạt cho kèm)
**Dầu ép thô nhận được bao nhiêu gốc tự do?** *Một thứ dầu hạt bông ép thô có 1016 mg tocopherol trong một kilôgam, và một thứ đã tinh luyện có 23 mg [@he2026oil]. Hãy coi tất cả là alpha-tocopherol, 430,7 g/mol. Mỗi thứ dầu nhận được bao nhiêu milimol gốc tự do?*

*Lời giải.* Dầu ép thô có $1016/430{,}7 = \qty{2.36}{mmol}$ trong một kilôgam. Với $n = 2$, nó nhận được 4,7 mmol gốc tự do. Dầu tinh luyện có 0,053 mmol, và nó nhận được 0,11 mmol.

*Kiểm tra.* Tỉ số của hai con số là 44, bằng tỉ số của số miligam. Nếu hai thứ dầu có số lần khởi đầu như nhau, dầu ép thô phải có quãng chờ dài gấp 44 lần. Trong @lab:oil-45-days bạn sẽ thấy lời dự báo này ra sao.
:::

## Chỗ định luật không còn đúng {#sec:oil-law-breaks}

Nếu một ít là tốt, thì nhiều hơn có luôn tốt hơn không? Định luật nói có, không có giới hạn nào. Dầu óc chó nói không.

Trong cùng nghiên cứu ấy, nhóm đã thêm vitamin E vào dầu, 0,2 phần trăm trong một bộ đĩa và 2 phần trăm trong một bộ khác. Mức thứ nhất là 2 g trong một kilôgam, gấp khoảng hai lần lượng trong dầu hạt bông ép thô của @ex:oil-tocopherol. Dầu có 0,2 phần trăm *không* giữ được lâu hơn ở 40 °C. Ngay từ ngày đầu, nó mất linoleic acid nhanh gấp ba lần dầu không thêm gì, và chỗ gãy của nó đến vào ngày 30 chứ không phải ngày 45 [@canoochoa2022]. Vitamin đã làm hại dầu.

Làm sao cái que lại đẩy được bánh xe? Lấy nguyên tử hydrogen của vitamin E tốn 323 kJ/mol, còn nguyên tử hydrogen dễ mất của dầu tốn 320. Gốc trầm lặng $\ce{A^.}$ lấy được một nguyên tử hydrogen của mạch dầu, nhưng chậm. Khi có nhiều vitamin và ít gốc peroxyl, $\ce{A^.}$ chờ rất lâu mới gặp bạn ghép, và khi ấy nó nối tiếp dây chuyền thật [@lamberson2014]. @sec:rad-more-not-better đã cho bạn biết cùng điều ấy từ phía năng lượng. Và khi có nhiều vitamin mà chính vitamin bị oxygen tấn công, nó lại đem đến những gốc tự do của riêng nó.

::: pitfall pit:oil-lag-law-limit (Định luật nào cũng có phạm vi)
@law:oil-lag là một định luật tốt cho một lượng nhỏ chất chống oxi hoá và một dòng gốc tự do đều đặn. Nó không biết rằng gốc trầm lặng có thể tỉnh dậy. Vậy đừng đặt 2 phần trăm vào đó rồi mừng vì thời gian dài. Các nghiên cứu cũ hơn về dầu đậu nành thấy lượng tốt nhất ở gần 0,01 phần trăm vitamin E [@canoochoa2022], và trên mức ấy thì càng nhiều càng tệ.
:::

## Hai người gác nối tiếp {#sec:oil-two-guards}

Có những hỗn hợp giữ được lâu hơn tổng của từng phần. Vitamin C có thể trao một nguyên tử hydrogen cho $\ce{A^.}$ và biến nó trở lại thành $\ce{AH}$. Khi ấy một phân tử vitamin E nhận được nhiều gốc tự do, và $n$ của nó có vẻ lớn hơn 2 [@baschieri2021]. Thứ bị tiêu hao là vitamin C. Khi vitamin C đã hết, vitamin E bắt đầu vơi đi.

Có một loại trợ thủ thứ hai, và nó không bao giờ chạm vào một gốc peroxyl. Nó giữ chặt những lượng sắt và đồng rất nhỏ vốn làm vỡ hydroperoxide (@sec:dark-cold-and-full). Nó không làm $n$ lớn hơn. Nó làm $R_\mathrm{i}$ nhỏ đi, và trong @eq:oil-lag điều này giúp được ngang như vậy.

::: check chk:a-stick-in-the-wheel
1. @fig:oil-check-more cho thấy cùng một thứ dầu với ba lượng của một chất chống oxi hoá. Đường cong nào có nhiều nhất, và nhiều gấp mấy lần đường có ít nhất?
2. Một thứ dầu có quãng chờ 20 ngày. Có người dời nó đến một chỗ mà gốc tự do đến nhanh gấp ba. Bây giờ quãng chờ dài bao nhiêu?
3. Vì sao các phần dốc của các đường cong trong @fig:oil-twice song song với nhau?
4. Trong quãng chờ, hydroperoxide cũng hình thành. Cứ mỗi phân tử chất chống oxi hoá bị dùng hết thì có bao nhiêu?
:::

::: figure fig:oil-check-more {fig=e3-07-check-which-has-more width=1}
Cho câu 1 của phần tự kiểm tra. Một thứ dầu với ba lượng của cùng một chất chống oxi hoá. Số liệu tự nghĩ ra.
:::
