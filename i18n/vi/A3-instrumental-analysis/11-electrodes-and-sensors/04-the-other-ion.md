---
title: Ion kia
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/04-the-other-ion.md
source_hash: 65ebedf0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chỗ ngồi cho một vị khách nhầm {#sec:sen-wrong-guest}

Lớp da của thuỷ tinh có những chỗ dành cho ion hydrogen. Một ion natri (sodium) cũng ngồi được vào đó, nhưng không vừa lắm. Trong nước chanh, điều này chẳng bao giờ quan trọng, vì ở đó có rất nhiều ion hydrogen. Trong một base mạnh thì hầu như không có. Bây giờ ion natri ngồi vào chỗ mà không ai khác đến (@sec:wal-glass-errors).

::: figure fig:sen-other-ion-at-the-wall {fig=a3-11-other-ion-at-the-wall width=1}
Lớp da của thuỷ tinh, hình phác. Các ion hydrogen ngồi ở phần lớn các chỗ. Ở một chỗ có một ion natri, và thuỷ tinh không thể nói cho máy biết ion nào trong hai loại đã tạo ra điện áp.
:::

Đối với máy, cả hai là một: một điện tích dương ngồi vào một chỗ. Bộ chọn đã cho nhầm khách đi qua. Chương nào bạn cũng đã gặp điều này. Một kính lọc để lọt ánh sáng lạc, một cái cột không tách được hai ngọn đồi, và bốn thanh kim loại cho một ion thứ hai có cùng khối lượng đi qua.

Ở đây, vị khách nhầm có một con số.

::: definition def:sen-selectivity-coefficient (Hệ số chọn lọc) {lean="none: một định nghĩa"}
**Hệ số chọn lọc** $K_{ij}$ của một điện cực dành cho ion $i$ cho biết nó đáp ứng với ion kia, ion $j$, mạnh đến đâu. Với $K_{ij} = 0{,}01$, một ion $j$ có cùng điện tích được tính như một phần trăm của một ion $i$. Con số càng nhỏ thì điện cực càng tốt.
:::

Trong các tập nói về phản ứng, từ *độ chọn lọc* chỉ phần của một sản phẩm. Ở đây nó là câu trả lời dành cho một ion cạnh tranh, và con số nhỏ là tốt.

::: law law:sen-other-ion (Ion kia được cộng thêm vào) {lean="none: một quy tắc rút ra từ số liệu đo; P7 nêu một lí do cho thuỷ tinh"}
Một điện cực dành cho ion $i$ có số điện tích $z_i$, đứng trong dung dịch có hoạt độ $a_i$ và có ion cạnh tranh $j$, cư xử như thể hoạt độ là
$$ a_i + K_{ij}\,a_j^{\,z_i/z_j} . $$ {#eq:sen-other-ion}
:::

Số mũ trông lạ, và trong phần lớn trường hợp nó bằng 1. Nó có mặt để dùng cho các ion có điện tích khác nhau. Với một điện cực calcium và ion cạnh tranh là natri, nó bằng $2/1$: natri nhiều gấp mười thì gây nhiễu gấp một trăm.

P7 có một lí do cho quy tắc này ở thuỷ tinh, với các chỗ ngồi hoàn toàn như nhau (@law:wal-selectivity). Với các màng thật, đây là một quy tắc chỉ khớp gần đúng. Các con số trong bảng được tìm ra bằng cách đo, và David Harvey nhắc rằng điện cực của chính bạn có thể có một con số khác [@harveyacpotentiometry2026].

::: example ex:sen-sodium-error (Natri trong một base mạnh)
Một loại thuỷ tinh có $K = 10^{-12}$ đối với natri. Một dung dịch xút có pH 13 và 1 mol/L ion natri. Máy chỉ bao nhiêu? Hãy lấy hoạt độ bằng nồng độ. Xút đặc như thế làm bỏng da và mắt, và ví dụ này là một phép tính trên giấy.

*Ở pH 13:* thuỷ tinh cảm thấy $10^{-13} + 10^{-12} \times 1 = 1{,}1 \times 10^{-12}$. Máy chỉ 11,96. Nó sai cả một đơn vị, và coi dung dịch xút là loãng hơn thật mười lần.

*Ở pH 9 với cùng lượng natri:* $10^{-9} + 10^{-12}$. Máy chỉ 9,00. Ở đây natri cộng thêm một phần nghìn, và không ai thấy được.
:::

::: figure fig:sen-sodium-error {fig=a3-11-sodium-error width=1 interactive=add-the-other-ion}
pH đọc được theo pH thật, với một loại thuỷ tinh có $K = 10^{-12}$ và 1 mol/L natri. Số liệu do tính toán. Đường này đúng cho đến 11, và cao hơn nữa thì nó cong đi. Trên màn hình, bạn thêm natri và xem chỗ cong dời đi.
:::

Thuỷ tinh thật cư xử như thế. Sai số thường thấy được khi pH lớn hơn 12, với natri từ 0,1 mol/L trở lên [@wikipediaglasselectrode2026]. Một điện cực nói dối theo cách này luôn nói dối về cùng một phía. Ion kia được *cộng thêm*, nên có vẻ như có quá nhiều ion hydrogen, và pH quá thấp.

## Cái thang của các ion cạnh tranh {#sec:sen-ladder}

::: figure fig:sen-selectivity-ladder {fig=a3-11-selectivity-ladder width=1}
Mười hệ số chọn lọc của các màng khác nhau, trên một trục đi theo luỹ thừa của mười. Bên trái vạch 1, điện cực trả lời mạnh hơn cho ion của chính nó. Bên phải, ion cạnh tranh thắng. Các giá trị gần đúng, lấy từ một giáo trình [@harveyacpotentiometry2026].
:::

Hãy đọc cái thang ở @fig:sen-selectivity-ladder từ dưới lên. Thuỷ tinh dành cho ion hydrogen thật kì diệu: nó thấy một ion hydrogen giữa một trăm tỉ ion natri. Không màng nào khác đến gần được nó. Miếng chất dẻo dành cho calcium thì coi 31 ion magnesium như một ion calcium.

Còn ở trên cùng là những điện cực thích ion cạnh tranh hơn cả ion của chính mình. Một điện cực chloride trả lời iodide mạnh gấp một triệu lần. Nó vô dụng ư? Trong một cốc nước muối không có iodide, nó làm việc tốt. Con số ấy không nói "tốt" hay "xấu". Nó cho biết trong mẫu của bạn *không được* có gì.

::: example ex:sen-magnesium-in-hard-water (Magnesium trong một số đọc calcium)
Một điện cực calcium có $K = 0{,}032$ đối với magnesium. Số đọc của nó cao hơn mức đúng bao nhiêu?

*Nước cứng:* 1,0 mmol/L calcium và 0,5 mmol/L magnesium. Ion cạnh tranh cộng thêm $0{,}032 \times 0{,}5 = 0{,}016$ mmol/L, tức là 1,6 phần trăm. Như thế chưa bằng sai số của nửa milivôn.

*Nước có ít calcium:* 0,1 mmol/L calcium và 1,0 mmol/L magnesium. Ion cạnh tranh cộng thêm 0,032 mmol/L, tức là 32 phần trăm.

Vẫn là điện cực ấy. Chính *mẫu* đã làm nó thành kém.
:::

## Nếu không có chất ấy {#sec:sen-if-not-there}

Đây lại là câu hỏi của cả tập sách. Nếu không có ion ấy thì con số sẽ là bao nhiêu?

Với một cái cân, câu trả lời là số 0. Với một điện cực thì không bao giờ là số 0. Hãy bỏ calcium đi, và magnesium vẫn tạo ra một điện áp. Máy chỉ một con số, và con số ấy trông như mọi con số khác.

Vậy hãy lấy một mẫu *có* ion kia và *không có* ion thứ nhất. Số đọc của điện cực ở đó là mặt sàn của nó. Mọi số đọc gần mặt sàn này thuộc về ion cạnh tranh. Một cốc nước tinh khiết không giúp được việc này, vì trong nước tinh khiết cũng thiếu cả ion cạnh tranh.

::: check chk:sen-where-it-lies
Dùng @fig:sen-check-where-it-lies. Một que đo pH có $K = 10^{-12}$ đối với natri đã được nhúng vào bốn cốc.

1. Ở những cốc nào, số đọc đúng đến 0,1?
2. Ở cốc nào nó sai nhiều nhất, và sai về phía nào?
3. Bạn lấy cốc nào để tìm mặt sàn của que?
4. Có người muốn một điện cực dành cho natri. Cốc nào trong bốn cốc cho thấy có thể làm được loại thuỷ tinh như thế?
:::

::: figure fig:sen-check-where-it-lies {fig=a3-11-check-where-it-lies width=1}
Dùng cho @chk:sen-where-it-lies. Bốn cốc với pH thật và lượng natri của chúng. Cột cuối dành cho bạn.
:::
