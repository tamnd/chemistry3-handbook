---
title: Một mốc 0 đứng yên
source: content/P7-electrochemistry/02-where-the-voltage-sits/05-a-zero-that-stays.md
source_hash: 951c190e
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi ngày bạn chạm dây đồng hồ vào một điện cực so sánh cả trăm lần. Mỗi lần có vài electron đi vào hoặc đi ra. Theo @sec:sit-few-electrons, chỉ vài nanôgam điện tích đã làm nên một thế điện cực. Vậy vì sao mốc 0 không trôi đi mất?

Tập A1 cho thấy bên trong một điện cực như thế (@def:elc-reference-electrode, @sec:elc-silver-coat). Đó là một sợi dây bạc có lớp phủ silver chloride, đứng trong một cái biển nhỏ của riêng nó. Tập ấy nói rằng thế điện cực đứng yên. Ở đây bạn tính xem nó yên *đến đâu*, và tìm ra phải làm gì thì nó mới hỏng.

## Ba kho và một người thợ {#sec:sit-stores}

Ở sợi dây chỉ có một phản ứng, và nó chạy cả hai chiều chẳng khó gì:
$$ \ce{AgCl + e- <=> Ag + Cl-}. $$ {#eq:sit-silver-chloride}
Hai trong ba chất là chất rắn. Chất rắn đã có mặt là có mặt, còn một nửa cũng tốt như còn nguyên. Thứ duy nhất có thể đổi mạnh yếu là chloride. Với dung dịch loãng, định luật Nernst (@law:ele-nernst) cho
$$ E = E^\circ - \frac{RT}{F}\ln\frac{c(\ce{Cl-})}{c^\circ}, \qquad E^\circ = \qty{0.2223}{V}. $$ {#eq:sit-chloride}
Vậy thế điện cực chỉ dựa vào một con số, nồng độ chloride. Hãy làm cho nó thật lớn, và dù bạn làm gì nó cũng chẳng đổi bao nhiêu.

::: figure fig:sit-silver-chloride-cut {fig=p7-02-silver-chloride-cut width=1}
Một điện cực silver chloride được xem như ba cái kho. Bên cạnh mỗi kho: trong một giờ, một micrôampe lấy đi từ kho ấy hay thêm vào đó bao nhiêu. Điện cực trong hình có 5 mL dung dịch chloride 3 mol/L và lớp phủ 1 mg. Kích thước không theo tỉ lệ.
:::

Hãy cho một micrôampe chạy trong một giờ. Một vôn kế thường dùng lấy khoảng bấy nhiêu trong cả năm, nếu mỗi ngày bạn xem một trăm lần, mỗi lần năm giây. Điện tích là $\qty{1.0e-6}{A} \times \qty{3600}{s} = \qty{3.6e-3}{C}$, tức là $3{,}7\times10^{-8}$ mol electron.

- *Lớp phủ* mất $3{,}7\times10^{-8}$ mol silver chloride, là 5 µg. Một lớp phủ 1 mg dùng được gần 190 giờ.
- *Chloride* trong 5 mL với 3 mol/L là 0,015 mol. Nó tăng thêm 2,5 phần triệu của chính nó.
- *Thế điện cực* giảm $25{,}7\ \text{mV} \times 2{,}5\times10^{-6} = 6{,}4\times10^{-5}$ mV, tức là 64 nV. Không đồng hồ nào ở trường học thấy được điều đó.

Bây giờ hãy cho cũng dòng điện ấy chạy vào một thứ không phải là điện cực so sánh. Lấy một lá kẽm trong 50 mL nước có $10^{-6}$ mol/L ion kẽm. Cả cốc chỉ có $5{,}0\times10^{-8}$ mol ion kẽm. Dòng điện thêm vào $1{,}9\times10^{-8}$ mol, tức là thêm 37 phần trăm. Theo @eq:sit-change, bậc dời đi 4,1 mV. Đó là gấp sáu mươi nghìn lần.

::: figure fig:sit-why-it-stays {fig=p7-02-why-it-stays width=1}
Hai điện cực với một micrôampe trong một giờ. Ở thang này đường của silver chloride không rời mốc 0. Ô nhỏ có thang mịn hơn năm mươi nghìn lần. Tính từ các lượng chất, chưa kể cái giá của một dòng điện chạy nhanh.
:::

Một mốc 0 tốt cần ba điều, và bây giờ bạn gọi được tên từng điều. *Một cái kho lớn* của thứ quyết định thế điện cực. *Một chất rắn* cho hoặc nhận phần còn lại. Và *một phản ứng nhanh*, để một dòng điện nhỏ không thành gánh nặng. Hai điều đầu là phép tính, và bạn đã làm. Điều thứ ba thì chưa: muốn nhanh thì phải trả bao nhiêu điện áp? Chương 7 trả lời câu ấy.

Hãy thử công thức trên một điện cực thật. Với chloride 3 mol/L, @eq:sit-chloride cho $0{,}2223 - 0{,}0257\ln 3 = \qty{0.194}{V}$. Bảng cho 3 mol/kg ghi 0,210 V [@wikipediasilverchloride2026]. Khoảng lệch 16 mV không phải do tính sai. Ba mol trong một lít không còn là dung dịch loãng, và trong con số của bảng còn có cả một thế tiếp xúc lỏng. Vì vậy người ta đo điện cực so sánh của mình chứ không tính nó.

Còn gì có thể làm hỏng nó? Chẳng hạn vết bromide. Chúng làm thế điện cực âm hơn [@wikipediasilverchloride2026]. Và cái nút xốp nhỏ ở cuối ống để cho cái biển nhỏ rò ra ngoài và cho chất lỏng của bạn rò vào trong.

## Điện cực có thuỷ ngân {#sec:sit-calomel}

Suốt một thời gian dài, mốc 0 của nhiều phòng thí nghiệm là một điện cực khác, và các bài báo cũ đầy những con số của nó. Nó có thuỷ ngân lỏng ở chỗ của bạc, và calomel, $\ce{Hg2Cl2}$, ở chỗ của silver chloride. Ý tưởng vẫn thế: hai chất không tan và thật nhiều chloride. Với dung dịch potassium chloride bão hoà, nó đứng ở 0,244 V ở 25 °C và ở 0,248 V ở 20 °C [@wikipediasaturatedcalomel2026].

::: figure fig:sit-old-calomel {fig=p7-02-old-calomel width=0.85}
Điện cực calomel, một phần của lịch sử. Năm độ đổi lấy bốn milivôn: khi ấm, dung dịch giữ được nhiều muối hơn. Thuỷ ngân là chất độc. Không ai mở một điện cực như vậy, và một cái đã vỡ là việc của người phụ trách an toàn của trường.
:::

Bạn cần đến nó chỉ vì một lẽ: bạn sẽ gặp các con số của nó. Silver chloride đã thay nó ở gần như mọi nơi, vì thuỷ ngân nguy hiểm cho con người và cho sông ngòi.

## Một bên hỏi, một bên làm {#sec:sit-three-electrodes}

Kiên nhẫn đến mấy cũng có giới hạn. Một micrôampe chẳng làm gì được điện cực so sánh. Một ampe thì vét sạch lớp phủ của nó trong chưa đầy một giây. Nếu bạn muốn cho một dòng điện lớn qua một điện cực mà vẫn biết thế điện cực của nó thì làm sao?

Bạn giao hai việc cho hai điện cực.

::: figure fig:sit-three-electrodes {fig=p7-02-three-electrodes width=1}
Ba điện cực. Dòng điện đi từ điện cực đối đến điện cực mà bạn nghiên cứu. Đồng hồ hỏi giữa điện cực này và điện cực so sánh, và ở đó hầu như không có gì chạy. Mũi tên chỉ electron trong các dây.
:::

Điện cực mà bạn nghiên cứu là một đầu của cả hai mạch. Trong mạch thứ nhất có dòng điện chạy đến một *điện cực đối*, thứ không có việc nào khác. Trong mạch thứ hai có đồng hồ và điện cực so sánh, và ở đó hầu như không có gì chạy. Đây cũng là mẹo của bốn lá kim loại trong @lab:mob-far-and-thin: cặp chở dòng điện không phải là cặp đi hỏi. Mỗi đường cong trong Chương 7, 9 và 10 đều đến từ một bộ như thế.

Vẫn còn một milivôn hoặc hơn do độ nghiêng, từ phần chất lỏng nằm giữa điện cực so sánh và điện cực đang nghiên cứu. @sec:sit-flat-step đã nói rằng chất lỏng chỉ phẳng khi nghỉ. Vì vậy người ta đưa đầu điện cực so sánh lại thật gần. Chương 11 có cách đo phần còn sót lại.

::: check chk:a-zero-that-stays
1. Một điện cực so sánh có lớp phủ 0,5 mg silver chloride. 1 µA chạy vào nó được bao lâu thì hết lớp phủ?
2. Có người đổ chloride 0,001 mol/L vào một điện cực silver chloride, "vì như thế muối không rò ra được". Hãy kể hai điều trở nên tệ hơn.
3. Trong một bộ ba điện cực, dây đến điện cực so sánh bị đứt. Đồng hồ chỉ gì, và dòng điện có dừng không?
:::
