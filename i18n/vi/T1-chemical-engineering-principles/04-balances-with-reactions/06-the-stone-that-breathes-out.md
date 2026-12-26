---
title: Hòn đá thở ra khí
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/06-the-stone-that-breathes-out.md
source_hash: 55603938
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà máy xi măng thông báo: "Từ sang năm, các lò nung của chúng tôi được đun nóng bằng điện gió. Khi ấy chúng tôi không thải ra carbon dioxide nữa." Có thể nào như vậy không? Bạn cần một phương trình và một phút.

## Chất khí trong hòn đá {#sec:rxb-gas-in-a-stone}

Xi măng bắt đầu từ đá vôi, mà đá vôi phần lớn là calcium carbonate. Trong lò nung nóng, đá tách ra:
$$ \ce{CaCO3 -> CaO + CO2} . $$ {#eq:rxb-lime}
Phần còn lại là vôi sống. Trong lò, vôi sống phản ứng tiếp với đất sét và cát, và những cục màu xám hình thành, gọi là *clinker*. Đem clinker nghiền mịn cùng vài thứ khác thì được xi măng.

::: figure fig:rxb-stone-to-lime {fig=t1-04-stone-to-lime width=1}
Một đơn vị calcium carbonate trước và sau. Một nguyên tử carbon và hai nguyên tử oxygen bay đi dưới dạng khí. Không cần không khí, và trong hình không có nhiên liệu nào.
:::

Hãy nhìn xem carbon của carbon dioxide từ đâu đến. Nó không đến từ nhiên liệu nào. Nó vốn nằm trong *đá* (@fig:rxb-stone-to-lime). Cứ 100,1 g calcium carbonate thì 44,0 g bay đi dưới dạng khí. Vậy đá vôi tinh khiết mất 44 phần trăm khối lượng qua ống khói của lò, bất kể thứ gì đun nóng lò.

Và đây chính là cái bẫy khi đếm mà bạn đã gặp ở @sec:rxb-how-many-new. Hãy viết các hàng ra, lần lượt cho calcium carbonate, vôi sống và chất khí: calcium có 1, 1, 0, carbon có 1, 0, 1, và oxygen có 3, 1, 2. Hàng oxygen bằng hàng calcium cộng hai lần hàng carbon. Vậy chỉ có hai hàng nói điều gì mới, và còn lại $3 - 2 = 1$ phản ứng.

## Một tấn clinker {#sec:rxb-one-tonne-clinker}

::: example ex:rxb-cement (Phần của đá)
*Câu hỏi.* Clinker có khoảng 65 phần trăm vôi, tính theo $\ce{CaO}$. Khi làm ra một tấn clinker, bao nhiêu carbon dioxide đã rời khỏi đá? Ta coi toàn bộ vôi ấy đến từ calcium carbonate.

*Cơ sở tính toán* là một tấn clinker, tức là 0,65 t $\ce{CaO}$.

*Cân bằng calcium.* Mỗi đơn vị $\ce{CaO}$ vốn là một đơn vị $\ce{CaCO3}$, và mỗi đơn vị ấy đã cho một phân tử $\ce{CO2}$. Vậy các khối lượng tỉ lệ với nhau như các khối lượng mol:
$$ m_{\ce{CO2}} = \qty{0.65}{t} \times \frac{\qty{44.01}{}}{\qty{56.08}{}} = \qty{0.51}{t} . $$

*Đá.* Cần $0{,}65 \times 100{,}09/56{,}08 = 1{,}16$ t calcium carbonate.

*Kiểm tra* bằng khối lượng: $1{,}16 = 0{,}65 + 0{,}51$.
:::

Vậy lời thông báo không thể đúng. Gió có thể thay cho carbon dioxide của *nhiên liệu*, và điều đó rất đáng giá. Nhưng cứ mỗi tấn clinker thì nửa tấn đi ra từ đá, và đá không hỏi ai đun nóng lò. Con số này gần với con số mà các chuyên gia dùng, 0,52 t [@andrew2019].

::: figure fig:rxb-cement-two-sources {fig=t1-04-cement-two-sources width=1}
Hai nguồn trong một ống khói. Đá cho khoảng nửa tấn với mỗi tấn clinker. Nhiên liệu cho thêm phần ở trên, và phần này tuỳ vào lò nung.
:::

Phần của nhiên liệu lớn bao nhiêu? Bài tổng quan mà chúng tôi dùng nói rằng năng lượng có thể cộng thêm 60 phần trăm nữa vào phần của đá [@andrew2019]. Đây không phải là phép cân bằng của một hòn đá, và ngồi ở đây ta không kiểm tra được (@fig:rxb-cement-two-sources).

Nhà máy có thể làm gì với phần của đá? Một phép cân bằng đã cho thấy các lối đi. Họ có thể cho *ít clinker hơn* vào xi măng và thêm những vật liệu nghiền khác. Họ có thể *thu giữ* khí ở phía sau lò và cất đi. Họ có thể tìm calcium trong một thứ không phải là carbonate. Và bê tông đứng ngoài trời nhiều năm thì lấy lại một phần khí, vì vôi trong đó lại trở thành calcium carbonate. Điều họ không làm được là làm vôi sống từ đá vôi mà không mất gì.

## Xi măng của cả thế giới {#sec:rxb-world-cement}

Năm 2024, thế giới sản xuất khoảng 4000 triệu tấn xi măng [@usgscement2025]. Xi măng không phải toàn là clinker. Tính cho cả thế giới năm 2018, clinker chiếm khoảng 71 phần trăm [@andrew2019], và phần này mỗi nước một khác. Ta lấy luôn con số cũ hơn này cho năm 2024. Khi đó
$$ 4000 \times \qty{0.71}{} \times \qty{0.51}{} = \qty{1448}{Mt} , $$
tức là khoảng 1,4 tỉ tấn carbon dioxide, chỉ riêng từ đá. Một bộ số liệu tính từng nước một có 1490 triệu tấn cho năm này [@andrew2026]. Ước lượng của ta chỉ dùng ba con số và một phương trình.

::: figure fig:rxb-cement-countries {fig=t1-04-cement-countries width=1}
Carbon dioxide từ đá trong năm 2024, của thế giới và của bốn nước có nhiều xi măng nhất. Thanh trên là phép cân bằng của ta với cùng một phần clinker cho tất cả, thanh dưới là số liệu đã công bố.
:::

Với cả thế giới, ta chỉ thấp hơn 3 phần trăm. Với từng nước, cũng phần clinker ấy có thể sai xa, và chuyện hay bắt đầu ở đây (@fig:rxb-cement-countries). Ở @sec:rxb-cement-lab bạn sẽ làm điều này cho một nước do bạn chọn.

::: figure fig:rxb-check-lime {fig=t1-04-check-lime width=1}
Câu hỏi tự kiểm tra. Một trăm tấn đá vôi tinh khiết đi vào lò nung. Hình nào trong ba hình cho thấy lượng vôi sống đi ra?
:::

::: check chk:rxb-stone
1. Trả lời câu hỏi của @fig:rxb-check-lime.
2. Lò nung của @ex:rxb-cement được dùng một nhiên liệu không có carbon. Với mỗi tấn clinker, nó vẫn thải ra bao nhiêu carbon dioxide?
3. Một loại xi măng chứa phần clinker chỉ bằng một nửa loại kia. Với mỗi tấn xi măng, carbon dioxide từ đá thay đổi thế nào?
4. "Vôi làm từ đá, mà đá thì không cháy, vậy không có carbon dioxide đi ra." Từ nào trong câu này dẫn bạn đi sai?
:::
