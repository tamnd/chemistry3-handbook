---
title: Ba ý nghĩ về enzyme
source: content/B1-biochemistry/08-michaelis-menten-kinetics/08-three-ideas-about-enzymes.md
source_hash: 81bd28eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Có ba ý nghĩ cứ trở đi trở lại khi người ta đọc đường cong của một enzyme. Trong mỗi khung, hãy dừng sau câu hỏi và trả lời trước khi đọc tiếp.

::: misconception mis:mmk-km-is-holding ($K_\mathrm{M}$ là độ chặt khi giữ)
"$K_\mathrm{M}$ nhỏ nghĩa là enzyme giữ cơ chất của nó thật chặt." Bạn gặp câu này trong nhiều cuốn sách. Hai enzyme có cùng $K_\mathrm{M}$ là 0,1 mmol/L. Chúng có giữ cơ chất chặt như nhau không?

Không phải lúc nào cũng thế. @sec:mmk-law làm ra $K_\mathrm{M}$ từ ba hằng số, $(k_{-1} + k_\mathrm{cat})/k_1$. Độ chặt khi giữ chỉ là $k_{-1}/k_1$, *hằng số phân li*. Trong @fig:mmk-same-km, enzyme thứ nhất nhả ra một nghìn lần trong một giây và làm mười lượt. Enzyme thứ hai nhả ra mười lần và làm một nghìn lượt. Cả hai có cùng $K_\mathrm{M}$, mà enzyme thứ hai giữ chặt hơn một trăm lần.

Câu ấy chỉ đúng khi $k_\mathrm{cat}$ nhỏ hơn $k_{-1}$ rất nhiều. Nhìn đường cong thì bạn không biết được có phải vậy không. Điều mà $K_\mathrm{M}$ luôn cho bạn biết là lượng cơ chất làm một nửa số túi đầy *trong lúc enzyme đang làm việc*.
:::

::: figure fig:mmk-same-km {fig=b1-08-error-km-is-binding width=0.97}
Hai enzyme tự đặt ra có cùng một đường cong. *Bên trái:* tốc độ tính theo phần của tốc độ cao nhất, giống nhau ở cả hai. *Bên phải:* phần số túi sẽ đầy nếu các enzyme chỉ giữ cơ chất mà không làm gì.
:::

::: misconception mis:mmk-graph-and-scheme (Đồ thị là một chuyện, sơ đồ là chuyện khác)
Trong các cuộc phỏng vấn, sinh viên đọc được đường cong của một enzyme và giải thích được một sơ đồ có mũi tên, vậy mà nhiều người không nói được hai thứ có liên quan gì với nhau [@rodriguez2019a]. Bạn hãy tự thử. Chỉ vào chỗ trên @fig:mmk-curve mà ở đó gần như toàn bộ enzyme là ES. Rồi chỉ vào chỗ mà phần lớn là E.

Ở tít bên phải, tất cả là ES, còn ở đầu bên trái, phần lớn là E. Ở $K_\mathrm{M}$ thì mỗi bên một nửa. Chiều cao của đường cong là phần của ES, không hơn không kém (@fig:mmk-seats). Vậy mỗi lần thấy một đường cong như thế, hãy hỏi: ở đây, trạng thái nào của túi là thường gặp? Nếu chưa chắc, hãy trở lại @sec:mmk-count-seats.
:::

::: misconception mis:mmk-works-harder (Nhiều cơ chất hơn làm enzyme làm việc chăm hơn)
Tốc độ tăng theo cơ chất, vậy hẳn là enzyme đã nhanh tay lên. Thế mỗi lượt có ngắn hơn không?

Không. Một lượt mất $1/k_\mathrm{cat}$, dù có bao nhiêu cơ chất (@fig:mmk-one-enzyme). Thứ ngắn lại là khoảng giữa hai lượt, lúc túi để trống. Trong dung dịch loãng, enzyme không lười, và trong dung dịch đặc, nó không vội. Nếu bạn muốn các lượt ngắn hơn, bạn cần nước ấm hơn hoặc một enzyme khác.

@lab:mmk-blind-hand cho bạn cảm thấy chỗ khác nhau ấy. Tay bạn mang mỗi miếng tròn mất một thời gian như nhau. Chỉ có việc tìm là ngắn lại.
:::

Cả ba có chung một cách chữa. Trước khi nói về đường cong, hãy nói về cái túi.
