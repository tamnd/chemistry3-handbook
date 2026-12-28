---
title: Độ tinh khiết giá bao nhiêu
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/05-what-purity-costs.md
source_hash: a0e40d14
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái tháp cao gấp đôi thì tốn tiền một lần. Hơi thì tốn tiền từng giờ, suốt ba mươi năm. Bạn nên tiết kiệm thứ nào trong hai thứ?

## Hoá đơn tiền nhiệt {#sec:dst-the-bill}

Ở đỉnh tháp của chúng ta, cho mỗi mol sản phẩm phải có $R + 1$ mol hơi lên đến nơi. Nếu nguyên liệu là chất lỏng đang sôi thì toàn bộ hơi này từ nồi đun mà ra. Mỗi mol mang theo nhiệt hoá hơi của nó. Với benzene, nhiệt này là 30,7 kJ/mol, với toluene là 33,2 kJ/mol, mỗi chất ở điểm sôi của chính nó [@nistbenzene2026; @nisttoluene2026]. Trung bình là 32 kJ/mol. Hai số gần bằng nhau, và chính điều này làm cho các dòng ở mọi tầng như nhau.

Từ một mol nguyên liệu, ta được nửa mol sản phẩm. Vậy nồi đun cho
$$ \qty{0.50}{}\times\qty{2.65}{}\times32 = 42 \text{ kJ} $$
cho mỗi mol nguyên liệu. Và nhiệt này đi đâu? Hãy đi theo nó trong @fig:dst-heat-in-heat-out. Hơi mang nó lên, hết tầng này đến tầng khác, và trong bình ngưng nó đi vào nước làm mát. Các sản phẩm đi ra ở dạng lỏng, như nguyên liệu đi vào. Vậy gần như toàn bộ nhiệt đi vào ở dưới thì đi ra ở trên.

::: figure fig:dst-heat-in-heat-out {fig=t2-09-heat-in-heat-out width=1}
Nhiệt cho mỗi mol nguyên liệu trong tháp của chúng ta. 42 kJ đi vào ở khoảng 109 °C và 42 kJ đi ra ở khoảng 82 °C. Bề ngang của dải là lượng nhiệt. Không có nhiệt nào bị tiêu mất. Nó chỉ rơi xuống một nhiệt độ thấp hơn.
:::

*Vậy bạn đã trả tiền cho cái gì?* Bạn không mất nhiệt, và Định luật thứ nhất vẫn yên lòng. Nhưng nhiệt ở 109 °C còn đun sôi được một thứ gì đó. Nhiệt ở 82 °C thì không đun sôi lại được hỗn hợp này. Bạn đã trả bằng *cú rơi* của nhiệt từ nhiệt độ này xuống nhiệt độ kia. Chương 12 tìm xem cú rơi ấy nhỏ nhất có thể là bao nhiêu, và ở đó bạn thấy tháp của chúng ta trả gấp nhiều lần giá thấp nhất.

::: example ex:dst-heat (Một cái tháp trong nhà máy)
Mỗi giây tháp của chúng ta nhận 10 mol nguyên liệu. Một ngày là bao nhiêu, tháp cần bao nhiêu nhiệt, và nó rộng bao nhiêu?

*Khối lượng.* Nửa benzene (78,1 g/mol) và nửa toluene (92,1 g/mol) thành 85,1 g/mol. Vậy 10 mol/s là 0,851 kg/s, và trong 86 400 s là 73,5 tấn.

*Nhiệt.* Dòng hơi là $10\times0{,}50\times2{,}65 = 13{,}25$ mol/s. Với 32 kJ/mol, nồi đun cho 424 kW. Tính cho mỗi tấn nguyên liệu là 0,50 GJ.

*Thể tích.* Ở 92 °C và 1,013 bar, định luật khí cho hơi này $13{,}25\times8{,}314\times365{,}2/101\,325 = 0{,}40$ m³ mỗi giây. Số 8,314 là hằng số khí, tính bằng J/(mol K).

*Bề ngang.* Hơi không được lao quá nhanh, nếu không nó mang các giọt lên tầng trên. Nó được phép nhanh đến đâu, khoảng 0,9 m/s, sẽ có trong mục sau. Vậy tháp cần diện tích $0{,}40/0{,}90 = 0{,}44$ m². Đó là hình tròn có đường kính 0,75 m.

*Nhìn lại.* Một cái tháp rộng bằng cái bàn tròn cho một người mà mỗi ngày tách được 73 tấn. Còn lượng nhiệt ấy đủ giữ cho hơn hai trăm ấm nước sôi suốt, nếu mỗi ấm dùng 2 kW.
:::

## Hơi quyết định bề ngang {#sec:dst-width}

::: figure fig:dst-how-wide {fig=t2-09-how-wide width=1}
Ba cái tháp có cùng số tầng. Nguyên liệu gấp đôi thì cần diện tích gấp đôi, nên tháp rộng gấp 1,4 lần. Tinh khiết hơn thì tháp cao hơn. Nhiều nguyên liệu hơn thì tháp rộng hơn.
:::

*Chiều cao đến từ độ tinh khiết, còn bề ngang đến từ dòng chảy.* Hai thứ chẳng liên quan gì đến nhau (@fig:dst-how-wide). Nếu nhà máy phải làm nhiều gấp mười lần, tháp không thêm một tầng nào. Nó rộng gấp $\sqrt{10} = 3{,}2$ lần.

Cái gì đặt ra tốc độ cao nhất? Một giọt nhỏ trong hơi đang đi lên chịu trọng lượng của nó và lực cản của hơi. Nếu dòng hơi quá nhanh, giọt đi lên theo. Một công thức thực nghiệm của Souders và Brown nói
$$ u_\mathrm{max} = k\,\sqrt{\frac{\rho_\mathrm{L} - \rho_\mathrm{V}}{\rho_\mathrm{V}}} . $$ {#eq:dst-souders}
Ở đây $\rho_\mathrm{L}$ và $\rho_\mathrm{V}$ là khối lượng riêng của chất lỏng và của hơi. Hệ số $k$ có được nhờ đo, không phải nhờ tính. Với một tấm lưới dây kim loại để bắt giọt, một báo cáo cho cơ quan môi trường của Hoa Kỳ cho 0,35 ft/s trong phần lớn trường hợp, tức là 0,107 m/s [@calvert1975, p. 69]. Một trang bách khoa toàn thư nói rằng để ước lượng thô khi không có lưới thì lấy một nửa [@wikipediasoudersbrown2026]. Chúng tôi không tìm được nguồn thứ hai cho chuyện một nửa này. Chúng tôi lấy $k = 0{,}054$ m/s. Đó là một phỏng đoán cho cái tháp của chúng ta, không phải một thiết kế. Với $\rho_\mathrm{V} = 2{,}84$ kg/m³ theo định luật khí và 800 kg/m³ cho chất lỏng, một số tròn của chúng tôi, tốc độ là 0,90 m/s.

Căn bậc hai nói cho bạn một điều có ích. Hơi loãng được phép đi nhanh, nhưng nó nhiều đến mức tháp vẫn phải rộng. Ta cần điều này ở @sec:dst-vacuum.

## Người ta ngồi ở đâu giữa hai giới hạn? {#sec:dst-cheapest}

Thép và nhiệt kéo về hai phía ngược nhau. Vậy hãy cộng chúng lại. Để vẽ hình sau, chúng tôi *bịa ra* hai cái giá. Cái tháp tốn 1 đơn vị một năm ở $R = 1{,}65$, và nó đi theo $N\,(R + 1)$. Nhiệt tốn 2 đơn vị một năm ở $R = 1{,}65$, và nó đi theo $R + 1$.

::: figure fig:dst-lowest-cost {fig=t2-09-lowest-cost width=1}
Tháp, nhiệt và tổng của chúng theo tỉ số hồi lưu, với các giá bịa ra. Tổng thấp nhất ở gần $R = 1{,}3$, tức là gấp 1,2 lần hồi lưu nhỏ nhất. Gần điểm thấp nhất, đường cong nằm phẳng.
:::

Hai điều trong @fig:dst-lowest-cost không tuỳ thuộc vào giá của chúng tôi. Tổng có một điểm thấp nhất, vì ở giới hạn bên trái cái tháp lớn vô hạn, còn ở bên phải thì nhiệt lớn vô hạn. Và điểm thấp nhất nằm *gần giới hạn bên trái*. Ở đó số bậc giảm dốc đến mức thêm một chút hồi lưu là tự trả được tiền của nó.

Còn một điều nữa: đường cong dốc ở bên trái và thoải ở bên phải. Sai về phía trái là một thảm hoạ, còn sai về phía phải thì chỉ tốn vài phần trăm. Vì thế người thiết kế cẩn thận lấy hồi lưu nhiều hơn một chút so với điểm thấp nhất.

## Dùng cùng một nhiệt hai lần {#sec:dst-twice}

Nếu không có nhiệt nào bị tiêu mất thì sao không dùng lại nó? Nhiệt của bình ngưng chỉ có mỗi điều là quá *nguội* để đun chính cái tháp ấy. Vậy hãy tăng áp suất ở một trong hai cái tháp (@fig:dst-two-towers-share-heat). Ở khoảng 3 bar, benzene sôi ở gần 120 °C. Hơi ở đỉnh tháp này đun sôi được chất lỏng ở đáy tháp thứ hai, chạy ở 1 bar, gần 109 °C. Mỗi tháp nhận một nửa nguyên liệu. Nhiệt mới chỉ vào tháp thứ nhất, và hoá đơn giảm gần một nửa. Theo lời người chụp, các tháp trong bức ảnh của @fig:dst-opening-tower thuộc về một nhà máy loại này.

::: figure fig:dst-two-towers-share-heat {fig=t2-09-two-towers-share-heat width=1}
Hai cái tháp dùng chung một dòng nhiệt. Bình ngưng của tháp thứ nhất là nồi đun của tháp thứ hai. Các nhiệt độ được tính cho cặp của chúng ta ở 3 bar và ở 1 bar.
:::

Việc này tốn gì? Thêm một cái tháp, thành dày hơn, nhiệt nóng hơn cho tháp thứ nhất, và một nhà máy khó vận hành hơn. Nếu một tháp trục trặc thì cả hai trục trặc. Ý này cũng là ý trong xô nước: *dòng nào còn dùng được vào việc gì đó thì không đổ xuống cống.*

::: check chk:what-purity-costs
1. Một cái tháp có $R = 3$ và mỗi giây làm ra 2 mol sản phẩm từ nguyên liệu đang sôi. Nồi đun cho bao nhiêu nhiệt, với 32 kJ/mol?
2. Một nhà máy muốn nhận nguyên liệu gấp ba lần với cùng độ tinh khiết. Số tầng và đường kính thay đổi thế nào?
3. Thứ nào làm tháp cao hơn, thứ nào làm nó rộng hơn: sản phẩm tinh khiết hơn, nhiều nguyên liệu hơn, $\alpha$ nhỏ hơn?
4. Có người nói cái tháp "tiêu mất" 424 kW. Câu này sai ở đâu, và hoá đơn thì đúng ở chỗ nào?
:::
