---
title: Mỗi lần một electron
source: content/B2-metabolism-and-bioenergetics/04-electron-carriers/04-iron-sulfur-and-haem.md
source_hash: fccd7f96
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái hộp bằng sắt và lưu huỳnh {#sec:nad-iron-sulfur}

Hydride là một thứ cồng kềnh. Nó kéo theo một proton, và hai nguyên tử carbon phải đến cách nhau không quá ba ångström thì nó mới sang được. Nếu bạn chỉ muốn đưa electron, và không đưa gì khác, qua một bức tường protein thì sao?

Khi ấy hãy lấy một kim loại. Một ion sắt có thể là $\ce{Fe^3+}$ hoặc $\ce{Fe^2+}$. Hai dạng khác nhau một electron, và không nguyên tử nào phải đi xa.

::: definition def:nad-iron-sulfur (Cụm sắt-lưu huỳnh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cụm sắt-lưu huỳnh** là một nhóm ion sắt có các ion sulfide, $\ce{S^2-}$, ở giữa chúng. Thường thì nguyên tử lưu huỳnh của amino acid cysteine buộc cụm vào protein. Trong các protein của tập này, mỗi cụm nhận và cho **một** electron.
:::

@fig:nad-clusters có hai kiểu hay gặp. Kiểu nhỏ là một hình thoi phẳng gồm hai sắt và hai sulfide. Kiểu lớn là một khối lập phương, có sắt và sulfide xen kẽ nhau ở các đỉnh [@wikipediaironsulfur2026].

::: figure fig:nad-clusters {fig=b2-04-cluster-shapes width=1}
Hai cụm, 2Fe−2S và 4Fe−4S. Màu cam là sắt, màu vàng là lưu huỳnh. Bốn nguyên tử lưu huỳnh ở ngoài thuộc về các cysteine của protein. Hình vẽ các liên kết, không đúng tỉ lệ.
:::

Khối lập phương có bốn sắt, vậy nó nhận bốn electron chăng? Không, một thôi! Ở kiểu hay gặp, khối rỗng có hai $\ce{Fe^3+}$ và hai $\ce{Fe^2+}$, còn khối đầy có một $\ce{Fe^3+}$ và ba $\ce{Fe^2+}$ [@wikipediaferredoxin2026]. Electron kế tiếp sẽ phải chen vào bên cạnh những điện tích cùng loại với nó, và như thế thì quá tốn. Electron duy nhất mới đến cũng không ngồi trên một nguyên tử sắt nào. Cả cụm cùng chia nhau nó. Vì vậy mỗi nguyên tử chỉ thay đổi chút ít, và chẳng mấy thứ phải sắp xếp lại. Đó là lí do sự trao đổi này nhanh.

Cũng như với flavin, protein quyết định thế của cụm. Một cỗ máy protein của quang hợp có ba cụm cùng kiểu, cả ba đều là khối lập phương. Hai cụm đo được −0,22 và −0,23 V. Cụm thứ ba ở dưới −0,55 V [@richardson2021]. Cùng một cái hộp, vậy mà hơn kém nhau trên 0,3 V, chỉ vì xung quanh khác nhau!

## Lại là haem {#sec:nad-haem}

Bạn đã biết haem từ máu, nơi nó chở $\ce{O2}$. Ở đó, sắt vẫn là $\ce{Fe^2+}$, và oxygen đậu trên nó như con chim đậu trên cành. Trong một *cytochrome*, vòng cùng loại ấy có một công việc khác. Protein đóng cả hai phía của nguyên tử sắt, nên $\ce{O2}$ không vào được. Thứ thay đổi là chính nguyên tử sắt:

$$ \ce{Fe^3+ + e- <=> Fe^2+} . $$ {#eq:nad-haem}

::: figure fig:nad-haem {fig=b2-04-haem-electron width=1}
Một vòng, hai công việc. Bên trái, haem của máu giữ lấy $\ce{O2}$ rồi thả ra. Bên phải, haem của một cytochrome nhận một electron rồi cho đi.
:::

*Cytochrome c* là một protein nhỏ có một haem như thế và có thế +0,25 V [@wikipediacytochromec2026]. Nó mang *một* electron. Bây giờ hãy đếm: $\ce{O2}$ cần bốn electron để trở thành hai phân tử nước. Vậy phải có bốn cytochrome lần lượt đến. Chuyện gì xảy ra với một $\ce{O2}$ mới nhận được một hoặc hai trong bốn electron của nó? Chương 10 có một cỗ máy không thả nó ra trước khi nó có đủ.

## Electron nhảy được bao xa? {#sec:nad-how-far}

Giữa hai cụm là protein, và protein không dẫn điện. Vậy mà electron vẫn sang được. Nó nhẹ đến mức không cần đường đi. Nó có thể biến mất ở đây và hiện ra ở kia mà không lúc nào ở giữa. Đó là sự xuyên hầm (@sec:pas-tunnel), và nó có cái giá của mình. Cứ thêm một ångström thì nó lại khó xảy ra hơn, và quá một khoảng nào đó thì vô vọng.

Với protein, giới hạn là khoảng 14 Å, từ mép của nhóm này đến mép của nhóm kế tiếp [@martinmatyushov2017; @lienemann2021]. Khoảng ấy ngắn hơn bề dày của một cái màng, và ngắn hơn nhiều so với kích thước của các enzyme lớn.

*Bạn làm gì khi con sông quá rộng để nhảy qua?* Bạn đặt vài hòn đá xuống đó. Một chuỗi cụm sắt-lưu huỳnh chính là như thế.

::: example ex:nad-stepping-stones (Bảy hòn đá)
Trong Phức hệ I của chuỗi hô hấp, electron đi từ một flavin qua bảy cụm đến ubiquinone [@wikipediacomplexi2026]. Bước nhảy dài nhất trên đường này là 14,1 Å từ mép đến mép [@martinmatyushov2017]. Một electron nhảy bao nhiêu bước, và nếu thiếu hòn đá thứ ba thì sao?

*Lời giải.* Flavin, bảy cụm, ubiquinone: đó là chín trạm và 8 bước nhảy. Nếu thiếu một hòn đá, một bước nhảy phải vượt quãng đường của hai bước. Ngay cả hai bước ngắn 8 Å cũng thành hơn 16 Å, vì phải cộng thêm bề rộng của cụm đã mất. Như thế là quá giới hạn, và chuỗi bị cắt đứt.

*Kiểm tra.* Bước nhảy dài nhất nằm đúng ở giới hạn. Điều này hợp lí, vì dài hơn thì không chạy được, còn ngắn hơn thì cần nhiều cụm hơn. Với cả quãng đường, người ta báo cáo 90 đến 200 µs [@martinmatyushov2017]. Ngay cả với 200 µs, mỗi giây vẫn có 5000 electron lần lượt đi qua được.
:::

Vậy đây là việc mà cụm sắt-lưu huỳnh làm được còn NADH thì không. NADH phải *đi*, quay người và lọt vừa vào một cái túi. Cụm thì ở yên tại chỗ, và chỉ có electron đi. Một hydride phải được trao tay ở khoảng cách 3 Å. Một electron nhảy được 14.

::: remark rem:nad-not-a-wire (Đó có phải là một sợi dây điện không?)
Không. Trong dây điện, nhiều electron cùng chuyển động, và mỗi nguyên tử kim loại chia electron với mọi nguyên tử khác. Ở đây, mỗi lúc một electron ngồi trên một hòn đá, và nó cần một hòn đá còn trống. Nó đi đến chỗ mà *với nó* là thấp hơn, hoặc gần như thế. Giữa hai hòn đá, nó leo một dốc nhỏ cũng được, nếu sau đó là một cú rơi dài.
:::

::: check chk:nad-one-or-two
@fig:nad-check-one-or-two là một bảng có năm chất mang và các ô trống.

1. Hãy điền các ô: mỗi lần, mỗi chất mang nhận bao nhiêu electron?
2. Chất nào bơi trong nước, chất nào bơi trong màng, và chất nào ở yên một chỗ?
3. Một $\ce{O2}$ cần bao nhiêu cytochrome c đầy, và bao nhiêu NADH?
:::

::: figure fig:nad-check-one-or-two {fig=b2-04-check-one-or-two width=1}
Dành cho @chk:nad-one-or-two. Năm chất mang của chương này.
:::
