---
title: Một mâm không phải là một bậc
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/06-a-tray-is-not-a-stage.md
source_hash: 835549fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên giấy, hơi và chất lỏng ở bên nhau cho đến khi chúng đồng ý. Trên một cái mâm thật, bọt khí chỉ cần chưa đến một giây để leo qua vài xentimét chất lỏng. Thế có đủ không?

## Bên trong một tầng {#sec:dst-real-tray}

::: figure fig:dst-real-tray {fig=t2-09-real-tray width=1}
Một cái mâm cắt đôi. Chất lỏng xuống theo cái kênh bên trái, chảy ngang qua tấm và tràn qua cái gờ nhỏ bên phải. Hơi đi qua các lỗ và làm thành một lớp bọt. Vài giọt bay lên. Hình vẽ không theo tỉ lệ.
:::

Hãy nhìn @fig:dst-real-tray. Hơi từ dưới lên bị chia thành các bọt. Phân tử B đi từ bọt vào chất lỏng, còn phân tử A đi chiều ngược lại. Việc ấy cần thời gian, vì chúng phải đi bộ (@sec:eqs-how-long). Khi bọt vỡ ở mặt thoáng, nó mới đi được một phần của con đường. Nó giàu A hơn lúc còn ở dưới, nhưng chưa giàu bằng mức mà đường cong cho phép.

Vậy một cái mâm làm được ít hơn một bậc. Ta cho phần làm được ấy một con số.

::: definition def:dst-stage-efficiency (Hiệu suất bậc) {lean="none: tỉ số của hai số đếm"}
**Hiệu suất bậc** của một đoạn tháp là số bậc cân bằng mà đoạn ấy tương đương, chia cho số mâm đứng trong đó.
:::

Cũng có thể hỏi từng cái mâm: hơi đã đi được bao nhiêu phần của quãng đường đến đường cong? Đó là *hiệu suất của một mâm*. Nếu hơi đến với $y_{n+1}$, đi ra với $y_n$, còn đường cong đòi $y_n^*$, thì hiệu suất ấy là $(y_n - y_{n+1})/(y_n^* - y_{n+1})$. Khi ấy trên giản đồ, các bước dừng lại trước khi chạm đường cong (@fig:dst-real-steps).

::: figure fig:dst-real-steps {fig=t2-09-real-steps width=1}
Cũng cái tháp ấy với các mâm chỉ đi được 60 phần trăm quãng đường. Bây giờ các bước dừng ở đường cong nét gạch. Phía trên nồi đun có 18,2 cái mâm như thế. Bước thấp nhất là nồi đun, và nó là một bậc trọn vẹn. Tính cho $R = 1{,}65$.
:::

::: example ex:dst-trays (Ta đặt mua bao nhiêu mâm?)
Cái tháp của chúng ta cần 11,7 bậc. Mỗi mâm làm được 60 phần trăm của một bậc. Đây là một số tròn của chúng tôi, vì chúng tôi chưa đo cái tháp nào.

Nồi đun tự nó đã là một bậc. Ở đó chất lỏng và hơi ở bên nhau rất lâu. Vậy trong thân tháp phải có $11{,}7 - 1 = 10{,}7$ bậc. Với 60 phần trăm, đó là $10{,}7/0{,}60 = 17{,}8$. Vậy ta cần *18 mâm*.

*Nhìn lại.* Cách kĩ hơn, đi từng mâm một trên giản đồ, cho 18,2, và khi ấy bạn sẽ đặt mua 19 mâm. Hai cách lệch nhau một chút, vì các bước không dài như nhau ở mọi chỗ. Cả hai cách đều không biết con số 60 phần trăm chính xác hơn vài phần trăm. Vì thế người thiết kế thêm vài mâm, và không ai gọi đó là lãng phí.
:::

## Quá ít và quá nhiều {#sec:dst-weep-flood}

Con số 60 phần trăm chỉ đúng khi mâm làm việc như nó phải làm. Mâm có hai kẻ thù (@fig:dst-weep-and-flood).

::: figure fig:dst-weep-and-flood {fig=t2-09-weep-and-flood width=1}
Cùng một cái mâm khi thiếu hơi, khi đủ hơi và khi thừa hơi. Bên trái, chất lỏng rơi như mưa qua các lỗ. Bên phải, lớp bọt lên đến tầng trên và cái kênh đầy dần.
:::

*Hơi quá ít.* Không còn gì giữ chất lỏng ở trên các lỗ. Nó nhỏ giọt xuống mà không chảy ngang qua mâm. Người ta nói mâm *bị rò lỏng* (tiếng Anh: weeping). Chất lỏng hầu như chưa gặp hơi, và bậc ấy coi như mất.

*Hơi quá nhiều.* Hơi giật các giọt ra khỏi lớp bọt và mang chúng lên tầng trên. Ở đó chất lỏng từ dưới lên trộn vào một chất lỏng tốt hơn, và việc đã làm bị phá đi. Hơi nhiều hơn nữa thì chất lỏng không xuống được theo cái kênh. Nó dồn lại, hết tầng này đến tầng khác. Cái tháp *bị sặc*. Tốc độ cao nhất ở @sec:dst-width là để tránh điều này.

Vậy mỗi tháp có một phạm vi làm việc. Nếu nhà máy muốn trong một tháng chỉ làm một nửa sản phẩm, họ không giảm nhiệt xuống một nửa mà không nhìn giới hạn dưới. Một cái tháp chạy ở một phần ba lưu lượng có thể cho sản phẩm *kém hơn* khi chạy đầy, và điều đó làm người ta ngạc nhiên.

Người ở bên ngoài thấy tháp bị sặc bằng cách nào? Họ đọc áp suất ở đỉnh và ở đáy. Chất lỏng dồn lại thì nặng, nên độ chênh lớn lên. Khi tháp bị sặc, đó là việc của những người vận hành nhà máy và của quy trình ở đó. Tháp chứa quá đầy thì có thể xảy ra chuyện gì, Tập T1 nói đến điều ấy.

## Thứ mong manh cần khí loãng {#sec:dst-vacuum}

Một số chất vỡ ra trước khi kịp sôi. Dầu nặng là một ví dụ, và nhiều phân tử lớn của sự sống cũng vậy. Làm thế nào? Hãy cho chúng sôi ở nhiệt độ thấp hơn. Muốn thế thì áp suất phải thấp hơn (@fig:dst-vacuum-for-tender-things).

::: figure fig:dst-vacuum-for-tender-things {fig=t2-09-vacuum-for-tender-things width=1}
Điểm sôi của benzene và toluene theo áp suất, tính từ áp suất hơi của chúng. Ở một phần mười bar, cả hai sôi thấp hơn ở một bar hơn 60 K.
:::

Ở 1,013 bar, nguyên liệu nửa này nửa kia của chúng ta sôi ở 92 °C. Ở 0,1 bar, nó sôi ở 29 °C. Và có thêm một món quà: $\alpha$ tăng từ 2,5 lên 3,3, vì ở nhiệt độ thấp hai áp suất hơi khác nhau nhiều hơn. Vậy cần ít bậc hơn.

*Sao không phải tháp nào cũng chạy như thế?* Hãy đếm hơi. Cùng một số mol mà chiếm thể tích gấp 8,4 lần. Hơi ấy được phép đi nhanh gấp 2,9 lần, vì nó rất loãng (@eq:dst-souders). Còn lại là diện tích gấp 2,9 lần, và một cái tháp rộng gấp 1,7 lần.

Còn một cái giá thứ hai. Trên mỗi mâm có vài xentimét chất lỏng, và hơi phải đẩy mình qua đó. Lấy 5 cm, một số tròn, và khối lượng riêng 800 kg/m³. Đó là 390 Pa cho một mâm và 7 kPa cho 18 mâm. Ở một bar thì chẳng ai để ý. Nhưng ở một phần mười bar, tức là 10 kPa, đáy có áp suất gấp 1,7 lần đỉnh. Nửa dưới không ở trong chân không mà bạn đã trả tiền.

Vì thế khi áp suất thấp, người ta bỏ các mâm ra và đổ vào tháp những cái vòng hoặc những tấm kim loại gấp nếp. Chất lỏng chảy xuống thành một màng mỏng, và hơi có đường đi thoáng. Trong một cái tháp như thế thì đếm bằng cách nào, Chương 10 sẽ nói.

::: check chk:a-tray-is-not-a-stage
1. Một cái tháp cần 24 bậc, kể cả nồi đun. Các mâm của nó làm được 75 phần trăm. Trong thân tháp có bao nhiêu mâm?
2. Một cái tháp có 40 mâm, và có người thấy rằng nó cùng với nồi đun làm được việc của 25 bậc. Hiệu suất bậc của nó là bao nhiêu?
3. Nguyên liệu giảm còn một phần ba, và sản phẩm kém đi. Chuyện gì có thể đã xảy ra trên các mâm?
4. Trong @fig:dst-real-steps, vì sao bước cuối cùng chạm đến đường cong nét liền?
:::
