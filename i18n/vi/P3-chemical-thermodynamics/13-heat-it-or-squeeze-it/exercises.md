---
title: Bài tập
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/exercises.md
source_hash: 558beea5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $R = \qty{8.314}{J/(K mol)}$, $RT = \qty{6.013}{kJ/mol}$ ở 450 °C và $\qty{1}{atm} = \qty{1.01325}{bar}$. "Phản ứng tạo ammonia" là $\ce{N2 + 3H2 <=> 2NH3}$, với $K = 4{,}90 \times 10^{-5}$ ở 450 °C. Trước hết hãy nói đáp số phải đi về phía nào. Mọi phản ứng ở đây đều xảy ra trên giấy.

## Những bước đầu {#sec:sqz-short-ones}

::: exercise exr:sqz-four-changes {level=1 kind=data}
Có người đã xé mất phương trình khỏi tấm bản đồ ở @fig:sqz-problem-sulfur-trioxide. Bản đồ cho biết bao nhiêu phần của một chất khí X đã phản ứng khi cân bằng. Phản ứng có toả nhiệt không? Cuối phản ứng có nhiều hay ít phân tử khí hơn? Rồi nói mỗi thay đổi trong bốn thay đổi sau làm gì với phần ấy: khí nóng lên; áp suất tăng gấp đôi; argon đi vào ở thể tích không đổi; argon đi vào ở áp suất không đổi.
:::

::: figure fig:sqz-problem-sulfur-trioxide {fig=p3-13-problem-sulfur-trioxide width=1}
Dùng cho @exr:sqz-four-changes. Phần X đã phản ứng khi cân bằng, ở ba áp suất.
:::

::: exercise exr:sqz-k-from-area {level=1 kind=computation}
Với phản ứng tạo ammonia, $\ln K = 13{,}20$ ở 25 °C. Diện tích dưới đường cong của $\Delta H^\circ/(RT^2)$ từ 298 đến 723 K là −23,13. $\ln K$ và $K$ bằng bao nhiêu ở 723 K? Còn $K$ của chiều ngược lại, $\ce{2NH3 <=> N2 + 3H2}$, bằng bao nhiêu?
:::

::: exercise exr:sqz-map-to-table {level=1 kind=data views=true}
Đọc @fig:sqz-map-of-ammonia ở 100, 200 và 300 atmôtphe cho 350, 450 và 550 °C, rồi viết một bảng có chín con số. Sau đó biến bảng thành một hình mới: phần ammonia theo *nhiệt độ*, mỗi áp suất một đường. Trong hai hình, bạn sẽ treo hình nào ở một nhà máy chỉ thay đổi được nhiệt độ?
:::

## Hai ý {#sec:sqz-two-ideas}

::: exercise exr:sqz-two-argon {level=2 kind=computation}
Làm lại @ex:sqz-inert-gas với hai mol argon ở áp suất không đổi. Viết phương trình cho $\xi$ và tìm nó bằng cách thử, đến ba chữ số. Bạn được phần ammonia bằng bao nhiêu? Hãy tính hai lần, một lần trên cả khối khí và một lần trên phần khí không kể argon. Một hỗn hợp không có argon ở áp suất thấp hơn sẽ có phần nào trong hai phần ấy?
:::

::: exercise exr:sqz-half-equation {level=2 kind=derivation}
Larson và Dodge viết phản ứng là $\ce{1/2 N2 + 3/2 H2 <=> NH3}$. Hãy cho thấy rằng $\ln K$, $\Delta H^\circ$ và độ dốc theo $1/T$ đều chỉ bằng một nửa của ta. Theo cách viết của họ, $K$ ở 450 °C bằng bao nhiêu? Rồi cho thấy trong một dòng rằng cả hai cách cho cùng một phần ammonia.
:::

::: exercise exr:sqz-most-from-hydrogen {level=2 kind=derivation}
Bạn có $h$ mol hydrogen và được thêm bao nhiêu nitơ tuỳ thích, ở nhiệt độ và áp suất không đổi. @sec:sqz-nitrogen nói rằng lượng ammonia lớn nhất khi nitơ chiếm một nửa khối khí *lúc cân bằng*. Hãy cho thấy rằng điều này xảy ra khi khí nạp vào có lượng nitơ và hydrogen bằng nhau, dù $K$ và áp suất là bao nhiêu.
:::

::: exercise exr:sqz-heat-from-yields {level=2 kind=data}
Ở 10 atmôtphe, Larson và Dodge tìm thấy 3,85 phần trăm ammonia ở 400 °C và 1,20 phần trăm ở 500 °C [@larson1923]. Hãy coi khí là lí tưởng, gồm một phần $\ce{N2}$ và ba phần $\ce{H2}$. Tính hai hằng số, rồi từ đó tính nhiệt của phản ứng. So với −105,7 kJ/mol. Nếu 1,20 phải là 1,22 thì nhiệt của bạn dịch đi bao xa?
:::

::: exercise exr:sqz-tonnes-in-a-pass {level=2 kind=estimation}
Một nhà máy tự đặt ra làm 1000 tấn ammonia mỗi ngày. Khí rời chất xúc tác với 15 phần trăm số mol là ammonia, phần còn lại gồm một phần $\ce{N2}$ và ba phần $\ce{H2}$. Mỗi ngày có bao nhiêu tấn khí đi qua chất xúc tác? Trung bình một phân tử hydrogen đi mấy vòng trước khi rời đi thành ammonia? Hãy ước lượng trước, rồi mới tính.
:::

::: exercise exr:sqz-wrong-table {level=2 kind=context}
**Hãy làm giám khảo.** Một bạn học sinh nộp bảng ở @fig:sqz-problem-wrong-table, có $K$ của phản ứng tạo ammonia ở bốn nhiệt độ, tính với nhiệt không đổi −91,8 kJ/mol. Không dùng máy tính, hãy nói vì sao bảng này không thể đúng. Tìm bước bị sai. Rồi tính các số đúng cho 100, 200 và 300 °C, và nói *chúng* vẫn còn sai về phía nào.
:::

::: figure fig:sqz-problem-wrong-table {fig=p3-13-problem-wrong-table width=1}
Dùng cho @exr:sqz-wrong-table. Một trang của một cuốn vở tự đặt ra.
:::

::: exercise exr:sqz-loop {level=2 kind=context}
Khí của một nhà máy chạy trong một vòng kín. Mỗi vòng, ammonia được lấy ra, và khí mới có 0,30 phần trăm argon đi vào. Trong vòng được phép có 10 phần trăm argon. Lúc nào cũng phải có bao nhiêu phần của khí mới rời đi qua lối ra? Bao nhiêu phần hydrogen mất theo, nếu lối ra nằm sau chỗ lấy ammonia? Có người đề nghị cho phép 20 phần trăm argon để chỉ mất một nửa. Người ấy phải trả giá gì?
:::

## Ba sao {#sec:sqz-hard-ones}

::: exercise exr:sqz-ammonia-at-300 {level=3 kind=computation}
Tính lượng ammonia khi cân bằng ở 450 °C và 300 atmôtphe, cho khí lí tưởng và cho khí thực. Các hệ số hoạt áp trong hỗn hợp khi cân bằng là 1,126 cho $\ce{N2}$, 1,082 cho $\ce{H2}$ và 0,971 cho $\ce{NH3}$. Những con số này được tính cho một hỗn hợp mà bạn chưa biết. Nếu không ai cho bạn chúng thì bạn sẽ làm thế nào?
:::

::: exercise exr:sqz-constant-dcp {level=3 kind=derivation}
Giả sử $\Delta C_p$ không đổi. Hãy cho thấy rằng
$$ \ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ_1}{R}\left(\frac1{T_2} - \frac1{T_1}\right) + \frac{\Delta C_p}{R}\left(\ln\frac{T_2}{T_1} + \frac{T_1}{T_2} - 1\right). $$
Dùng nó cho phản ứng tạo ammonia từ 298,15 đến 723,15 K, lần đầu với $\Delta C_p = \qty{-44.3}{J/(K mol)}$, lần sau với −32,8, là trung bình trên cả quãng đường. So với $4{,}90 \times 10^{-5}$ và với $1{,}92 \times 10^{-4}$.
:::

::: exercise exr:sqz-two-paths {level=3 kind=computation}
Tìm $K$ của phản ứng tạo ammonia ở 400 °C theo hai con đường. *Con đường 1:* các bảng cho $\Delta H^\circ = \qty{-104.62}{kJ/mol}$ và $\Delta S^\circ = \qty{-227.1}{J/(K mol)}$ ở nhiệt độ này. *Con đường 2:* ở 100 atmôtphe người ta đo được 24,91 phần trăm ammonia [@larson1923]. Các $\phi$ ở đó là 1,038 cho $\ce{N2}$, 1,027 cho $\ce{H2}$ và 0,980 cho $\ce{NH3}$. Ở con đường 2, lúc đầu hãy quên các $\phi$ đi, sau đó mới dùng chúng. Phép so sánh nào trông đẹp hơn, và bạn tin phép nào? Hãy đổi chỗ khác nhau ấy thành một độ dịch của $\Delta_\mathrm{f}H^\circ$ của ammonia.
:::

::: exercise exr:sqz-line-to-map {level=3 kind=data views=true}
@fig:sqz-problem-line-to-map có $\ln K$ của một phản ứng tự đặt ra $\ce{A <=> 2B}$ theo $1000/T$. Hãy đọc nhiệt của phản ứng. Cho thấy rằng phần $\alpha$ của A đã phản ứng ở áp suất $p$ là
$$ \alpha = \sqrt{\frac{K}{K + 4p/p^\circ}}. $$
Biến đường thẳng thành một bảng có $\alpha$ ở ba nhiệt độ, cho 1 bar và cho 10 bar, rồi biến bảng thành một hình phác $\alpha$ theo $T$. Đường thẳng giấu điều gì mà hình phác cho thấy, và nó cho thấy điều gì mà hình phác giấu?
:::

::: figure fig:sqz-problem-line-to-map {fig=p3-13-problem-line-to-map width=1}
Dùng cho @exr:sqz-line-to-map. Hằng số của một phản ứng tự đặt ra.
:::

::: exercise exr:sqz-a-thousandth {level=3 kind=data}
Nhiệt cháy của ammonia là 382,8 kJ/mol, và nhiệt tạo thành được tính từ đó (@ex:tab-ammonia-by-burning). Nhiệt lượng kế sai một phần nghìn. Hãy theo sai số này đến cùng: vào $\Delta_\mathrm{f}H^\circ$, vào $K$ ở 450 °C, và vào phần ammonia ở 100 atmôtphe (16,9 phần trăm). Nếu muốn biết phần ammonia đến 0,1 điểm phần trăm thì nhiệt cháy phải tốt đến mức nào?
:::

::: exercise exr:sqz-more-at-the-end {level=3 kind=derivation}
Một phản ứng $\ce{A <=> B + C}$ của các khí lí tưởng có $K = 0{,}20$. Một mol A đi đến cân bằng ở áp suất không đổi 1 bar, một lần tinh khiết và một lần cùng với $m$ mol của một chất khí không phản ứng. Hãy cho thấy rằng phần đã phản ứng $\alpha$ tuân theo
$$ \frac{\alpha^2}{(1-\alpha)(1+\alpha+m)}\,\frac{p}{p^\circ} = K. $$
Tính $\alpha$ cho $m = 0$ và $m = 4$. Khi $m$ lớn mãi lên thì $\alpha$ đi về đâu? Có thể dùng một cái bơm thay cho khí trơ mà được kết quả như thế không?
:::
