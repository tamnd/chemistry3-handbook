---
title: Nhiễu, nền, tỉ số
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/05-noise-background-ratio.md
source_hash: 2f7d1f29
translator: agent:vi-2026-12
reviewed_by: ""
---

## Làm lại lần nữa {#sec:ftr-again}

Một đầu dò không bao giờ đứng yên. Ngay trong bóng tối, cái kim của nó vẫn run nhẹ, vì nó ấm và các phần của chính nó đang chuyển động. Sự run rẩy này là *nhiễu*. Nó nằm trên tín hiệu thô, và phép cộng mang nó vào phổ. Một vạch thấp hơn nhiễu thì mất hút trong đó.

Bạn làm được gì? Hãy cho gương đi thêm một lần, rồi cộng hai tín hiệu. Chất khí lần nào cũng cho cùng các sóng ấy, nên chúng cao lên gấp đôi. Nhiễu thì lần nào cũng mới. Có lúc nó cộng vào, có lúc nó trừ đi, và nó lớn chậm hơn.

::: law law:ftr-root-of-the-scans (Căn bậc hai của số lượt quét) {evidence=lab:ftr-from-the-raw-signal lean="none: trung bình của các giá trị độc lập có cùng độ trải, điều mà thư viện Mathlib có cho các biến ngẫu nhiên"}
Trung bình của $N$ lượt quét có nhiễu
$$ \text{nhiễu}_N = \frac{\text{nhiễu}_1}{\sqrt N}, $$ {#eq:ftr-scans}
nếu nhiễu của lượt quét này không biết gì về nhiễu của các lượt khác.
:::

Bạn đã gặp định luật này rồi, ở mọi chỗ mà người ta lặp lại một phép đo. Nó là tin vui và cũng là tin buồn. Tin vui: sự kiên nhẫn thay được một cái máy tốt hơn. Tin buồn: chẳng mấy chốc nó trở nên đắt (@fig:ftr-noise).

::: figure fig:ftr-noise {fig=p5-12-noise-and-scans width=1}
Một lượng vết hydrogen chloride, ít hơn hai mươi lần so với các hình khác. Một lượt quét, trung bình của bốn lượt và trung bình của mười sáu lượt. Đường mảnh nằm trên là chính phổ ấy khi không có nhiễu. Tính ra, và nhiễu là do chúng tôi tạo ra.
:::

::: example ex:ftr-sixteen-scans (Mười sáu lượt quét)
Một lượt quét mất 4 s và có nhiễu 0,004 trong độ hấp thụ. Vạch cao nhất mà bạn tìm cao 0,010. Bạn muốn nó cao gấp mười lần nhiễu. Bạn cần bao nhiêu lượt quét? Và bao nhiêu cho một vạch thấp hơn mười lần?

**Lời giải.** Nhiễu phải xuống còn 0,001, tức là một phần tư. Vậy
$$ N = 4^2 = 16, $$
và như thế mất 64 s.

Với một vạch 0,001, nhiễu phải là 0,0001, một phần bốn mươi: $N = 40^2 = 1600$ lượt quét. Đó là một giờ ba phần tư.

*Tốt hơn mười lần tốn một trăm lần thời gian.* Và sau một giờ, ngọn đèn không còn như cũ nữa, không khí trong phòng cũng vậy. Đến một lúc nào đó, thêm lượt quét chẳng giúp gì, vì cái còn lại không còn là nhiễu nữa.
:::

Có điều này mà thêm lượt quét *không* làm: chúng không làm vạch hẹp đi. Hãy nhìn lại ba đường cong của @fig:ftr-noise. Các vạch rộng như nhau trong cả ba. Bề rộng đến từ quãng đường, và sự yên tĩnh đến từ thời gian. Đó là hai cái núm khác nhau. (Và chúng kéo ngược nhau. Một quãng đường dài hơn làm mỗi lượt quét tốn thêm thời gian, và phần cuối của nó góp nhiều nhiễu và ít tín hiệu. Vì vậy không ai chọn độ phân giải mịn hơn mức câu hỏi cần.)

## Chùm sáng trống {#sec:ftr-empty}

Tỉ số ở @sec:ftr-to-the-band cần một tín hiệu thứ hai, tín hiệu *không có* chất khí. Nó trông thế nào? Không trơn chút nào (@fig:ftr-empty). Giữa đèn và đầu dò là không khí của căn phòng, và hai chất khí trong đó lấy ánh sáng hồng ngoại, hơi nước và carbon dioxide.

::: figure fig:ftr-empty {fig=p5-12-empty-beam width=1}
Chùm sáng trống trong một căn phòng có không khí. Ngọn đồi rộng là thanh nóng cùng với tấm tách chùm và đầu dò. Các răng giữa 1400 và 1900 và giữa 3500 và 3900 cm⁻¹ thuộc về hơi nước, các vết cắt ở 667 và 2349 cm⁻¹ thuộc về carbon dioxide. Tính ra, với những lượng do chúng tôi chọn. Các vạch của nước được đặt theo một mô hình đơn giản và có thể đứng lệch vài số sóng so với vạch thật.
:::

Điều đó không sao, chừng nào không khí như nhau cho cả hai tín hiệu. Tỉ số khử nó đi, cùng với thanh nóng. Nhưng không khí không giữ nguyên. Có người mở cửa sổ, có người thở gần cái máy, và một giờ trôi qua. Khi ấy tỉ số không khử hết nước, và các vạch mảnh hiện ra trong phổ của bạn, hướng lên hoặc hướng xuống. Chúng thuộc về căn phòng, không thuộc về mẫu của bạn (@fig:ftr-water).

::: figure fig:ftr-water {fig=p5-12-water-that-was-not-there-before width=1}
Một chất lỏng có ba dải, do chúng tôi tự nghĩ ra. Ở trên, chùm sáng trống được ghi ngay trước đó. Ở dưới, nó đã cũ một giờ, và trong lúc ấy không khí đã ẩm hơn và mất bớt carbon dioxide. Tính ra.
:::

Bạn dễ dàng nhận ra chúng. Không chất lỏng nào có vạch mảnh như thế. Nếu bạn thấy một chiếc lược mảnh giữa 1400 và 1900 *và* một chiếc nữa giữa 3500 và 3900 cm⁻¹, đó là hơi nước. Một cặp bướu lẻ loi gần 2349 cm⁻¹, hướng lên hoặc hướng xuống, là carbon dioxide. Cách chữa thì đơn giản: ghi lại chùm sáng trống, ngay trước hoặc ngay sau mẫu. Các phòng thí nghiệm tốt còn cho không khí khô chảy qua máy, và đợi đến khi các vạch biến mất.

Còn các phần khác của chùm sáng trống? Trong một ngày, đèn yếu đi một chút. Nếu nó mất một phần mười, mọi điểm của tỉ số đều nhỏ đi một phần mười, và độ hấp thụ ở đâu cũng lớn hơn $-\log_{10}0{,}9 = 0{,}046$. Cả phổ nổi lên. Một phổ nổi mà có các dải tốt thì không phải là tai hoạ, vì bạn đo độ cao từ mặt đất bên cạnh dải. Chỉ đừng đọc ra một dải từ chính mặt đất.

## Một đầu dò đã đầy {#sec:ftr-full}

Cú vọt cao gấp một trăm lần hầu hết mọi thứ khác trong tín hiệu. Và ở đó cái máy có thể hỏng theo một cách khó thấy. Nếu đèn quá sáng, đầu dò hoặc phần điện tử của nó không theo kịp lên đến đỉnh cú vọt. Đỉnh bị cắt cụt.

Phép cộng làm gì với chuyện đó? Cú vọt là chỗ mà *mọi* màu đều đồng ý. Nếu thiếu một mẩu của nó, thì màu nào cũng thiếu đúng chừng ấy. Ở nơi ánh sáng mạnh, người ta hầu như không nhận ra. Nhưng ở nơi một dải mạnh đã lấy gần hết ánh sáng, phép cộng tìm thấy *ít hơn không có gì*. Phần lớn chương trình chỉ cho thấy độ lớn của kết quả mà không cho thấy dấu, nên chúng vẽ ra một ít ánh sáng ở chỗ không có ánh sáng. Một dải đen có cái đỉnh phẳng ở độ cao sai (@fig:ftr-full).

::: figure fig:ftr-full {fig=p5-12-full-detector width=1}
Bên trái, đỉnh của cú vọt bị cắt cụt, một phần hai mươi của nó. Bên phải, điều đó làm gì với một chất lỏng tự nghĩ ra có một dải mạnh ở 1710 cm⁻¹. Độ cao đúng của dải là 3, còn máy vẽ một đỉnh phẳng ở 1,7. Hai cái sừng đứng ở nơi tổng vừa đi qua 0. Ngay cả dải ở 2950 cm⁻¹ cũng cao quá 5 phần trăm. Tính ra.
:::

Bạn có thể phát hiện ra chỉ bằng một cái nhìn vào *phổ một chùm*. Dưới 500 cm⁻¹, tấm tách chùm và đầu dò của chúng tôi không cho gì đi qua. Nếu đường cong ở đó không bằng 0, nó đang nói dối, và ở đâu nó cũng nói dối đúng chừng ấy. Cách chữa là bớt ánh sáng, hoặc bớt mẫu.

Cũng có một đỉnh phẳng trung thực. Một dải có độ hấp thụ 3 cho đi qua một phần nghìn. Nếu nhiễu lớn hơn chừng ấy, cái máy không nói được gì hơn là "gần như không có gì". Vậy hãy chọn lượng mẫu sao cho dải cao nhất mà bạn muốn *đo* nằm dưới khoảng 1. Cũng vì lí do ấy, không ai nên so độ cao của hai dải khi cả hai đều đen.

::: check chk:ftr-what-went-wrong
@fig:ftr-check-wrong có ba phổ của cùng một chất lỏng tự nghĩ ra. Trong mỗi phổ, một điều đã hỏng.

1. Phổ nào có cái đỉnh bị cắt cụt, phổ nào có quá ít lượt quét, và phổ nào dùng một chùm sáng trống đã cũ?
2. Với mỗi phổ: bạn làm gì để chữa?
3. Trong phổ nào của ba phổ ấy bạn vẫn tin được *vị trí* của dải ở 1710 cm⁻¹?
:::

::: figure fig:ftr-check-wrong {fig=p5-12-check-what-went-wrong width=1}
Ba phổ của một chất lỏng, K, L và M, mỗi phổ có một lỗi. Tính ra, và chất lỏng là do chúng tôi tự nghĩ ra.
:::

## Sao không dùng lăng kính? {#sec:ftr-prism}

Có một cách cũ hơn để tách ánh sáng, và bạn biết nó từ trường học: một lăng kính, hoặc một tấm có những đường kẻ mịn, gọi là *cách tử*. Nó bẻ mỗi màu đi một góc riêng. Một khe hẹp cho một màu đi qua, đầu dò đọc, lăng kính quay một chút, và màu tiếp theo đến. Cái máy hồng ngoại đầu tiên có giá rẻ, năm 1957, hoạt động như thế, với một lăng kính làm bằng muối ăn [@wikipediaftir2026]. Nó cho cùng một loại phổ. Vì sao gần như mọi người đã chuyển sang tấm gương?

::: figure fig:ftr-three-machines {fig=p5-12-prism-grating-mirror width=1}
Ba cách phân loại màu, và cái giá của mỗi cách.
:::

Hãy nghĩ đến thời gian. Một cái khe nhìn 4000 màu, lần lượt từng màu, có một phần bốn nghìn thời gian cho mỗi màu. Trong thời gian còn lại, ánh sáng của màu ấy rơi vào miếng kim loại bên cạnh khe và mất đi. Cái máy có gương không chặn màu nào. Màu nào cũng ở trên đầu dò *suốt thời gian* (@fig:ftr-all-at-once).

::: figure fig:ftr-all-at-once {fig=p5-12-why-all-at-once-wins width=1}
Ở trên, lần lượt từng màu: mỗi màu có một mẩu thời gian. Ở dưới, mọi màu cùng lúc: mỗi màu có trọn thời gian. Hình vẽ phỏng với tám màu. Một phổ thật có hàng nghìn.
:::

Nếu nhiễu thuộc về *đầu dò*, tức là như nhau dù nhiều hay ít ánh sáng, thì thời gian dài gấp 4000 lần cho mỗi màu nghĩa là nhiễu nhỏ đi $\sqrt{4000} = 63$ lần. Cái lợi này mang tên Peter Fellgett [@wikipediafellgett2026]. Trong vùng hồng ngoại nó có thật, vì các đầu dò hồng ngoại nhiều nhiễu và ánh sáng thì yếu.

Nhưng hãy nhìn vào điều kiện. Nếu nhiễu đến từ *chính ánh sáng*, từ những photon rơi đến như giọt mưa, thì mọi màu cùng lúc cũng mang theo nhiễu của mọi màu cùng lúc, và cái lợi biến mất. Với ánh sáng nhìn thấy và một đầu dò tốt, chuyện là như thế. Vì vậy các máy của Chương 8 đến nay vẫn có cách tử, còn gần như mọi máy của Chương 5 có gương [@wikipediafellgett2026]. *Cái máy nào tốt hơn là tuỳ vào chỗ nhiễu đến từ đâu.*

Còn hai lí do nữa. Một cái khe phải hẹp, nếu không các màu lẫn vào nhau. Cái máy có gương chỉ cần một lỗ tròn, và lỗ ấy cho nhiều ánh sáng vào hơn. Và thang đo của nó do một sóng ánh sáng làm ra, nên phổ của năm nay và phổ của năm ngoái đặt chồng lên nhau thì khớp (@sec:ftr-ruler) [@wikipediaftir2026].

Cái giá là gì? Không ai thấy được phổ trong khi gương còn di chuyển. Nếu một chiếc xe tải chạy qua trong lúc quét, sự rung của nó nằm trong *mọi* màu. Và không có máy tính thì bạn chỉ có một cú vọt.
