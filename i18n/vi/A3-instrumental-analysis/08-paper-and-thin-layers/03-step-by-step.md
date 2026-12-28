---
title: Từng bước một
source: content/A3-instrumental-analysis/08-paper-and-thin-layers/03-step-by-step.md
source_hash: ee875e16
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi phân tử của cùng một màu đều có phần thời gian như nhau. Vậy sao chúng không đến cùng một chỗ? Bạn có thể tự tìm ra điều này với một hàng cốc và vài đồng xu, và cuối cùng bạn sẽ biết một vết phải rộng bao nhiêu.

## Một hàng cốc {#sec:ppr-cups}

Hãy tưởng tượng cắt dải giấy thành những mẩu ngắn, rồi vẽ mỗi mẩu thành một cái cốc. Mọi phân tử của một màu bắt đầu ở cốc 0. Rồi nước tiến lên một cốc. Những phân tử đang ở trong nước đi theo, còn những phân tử bị giữ thì ở lại phía sau.

Lấy một màu có phần $p = 0{,}5$. Ở mỗi bước, một nửa đi tiếp và một nửa ở lại.

::: figure fig:ppr-half {fig=a3-08-half-goes-on width=1}
Một hàng năm cái cốc trước bước đầu tiên và sau một, hai, ba bước. Ở mỗi bước, một nửa của mỗi cốc đi tiếp.
:::

Hãy xem hình theo từng hàng. Sau một bước, hai nửa nằm ở cốc 0 và cốc 1. Sau hai bước, bạn có một phần tư, một nửa và một phần tư. Vì sao cốc ở giữa nhiều hơn? Có hai cách để đến đó: đi rồi ở lại, hoặc ở lại rồi đi. Đến mỗi đầu thì chỉ có một cách. Sau ba bước, các con số là 1, 3, 3 và 1 phần tám.

Vừa xảy ra một điều mà không bước nào định trước. Chẳng ai rải các phân tử ra, và bước nào cũng đối xử với mọi phân tử như nhau. Vậy mà chúng vẫn trải rộng ra, chỉ vì mỗi phân tử tự quyết định cho mình.

Đây là ngọn đồi của những lần sấp ngửa mà bạn đã gặp khi đếm tiếng lách tách (@def:cha-binomial), và @fig:ppr-hill cho thấy nó lớn lên thế nào.

::: figure fig:ppr-hill {fig=a3-08-row-of-coins width=1 interactive=hill-that-walks}
Đám đông sau 5, 20 và 100 bước, với phần 0,5. Trong bản trên mạng, bạn tự chọn số bước và phần thời gian.
:::

::: derivation der:ppr-binomial (Vị trí và bề rộng của ngọn đồi) {lean="none: trung bình và độ phân tán của một tổng các bước độc lập, lấy từ F3"}
Trong một bước, một phân tử tiến thêm 1 với xác suất $p$, hoặc thêm 0 với xác suất $1 - p$. Trung bình của một bước là $p$. Muốn có độ phân tán, ta lấy trung bình của bình phương rồi trừ bình phương của trung bình. Bình phương của 1 là 1 và bình phương của 0 là 0, nên
$$ \sigma_1^2 = p - p^2 = p(1-p) . $$
Bây giờ lấy $n$ bước không biết gì về nhau. Các trung bình cộng lại, và bình phương của các độ phân tán cũng cộng lại (@eq:sca-squares-add). Vậy đám đông đứng ở
$$ \bar{x} = np \qquad\text{with the scatter}\qquad \sigma = \sqrt{np(1-p)} . $$ {#eq:ppr-hill}
:::

Cứ mỗi bước, mép trước lại xa thêm một cốc, nên nó đứng ở $n$. Vết đứng ở $np$. Chia hai số cho nhau, bạn lại có $R_\mathrm{f} = p$. Các cốc kể đúng câu chuyện của những người đi bộ, và chúng còn kể thêm một điều mới: *bề rộng*.

::: example ex:ppr-hundred-cups (Ngọn đồi sau 100 cốc)
*Một màu có phần 0,5. Sau 100 bước nó ở đâu, và ngọn đồi rộng bao nhiêu? Còn sau 20 bước?*

*Lời giải.* Sau 100 bước, nó đứng ở cốc 50, với $\sigma = \sqrt{100 \times 0{,}5 \times 0{,}5} = 5$. Sau 20 bước, nó đứng ở cốc 10, với $\sigma = \sqrt{5} = 2{,}2$.

*Kiểm tra.* Số bước gấp năm đưa ngọn đồi đi xa gấp năm. Nhưng bề rộng chỉ tăng $\sqrt{5} = 2{,}2$ lần.
:::

## Xa và rộng {#sec:ppr-far-wide}

Mọi điều hay của sắc kí đều đến từ dòng cuối của ví dụ ấy.

::: figure fig:ppr-far {fig=a3-08-far-and-wide width=1}
Quãng đường của ngọn đồi tăng theo số bước, còn bề rộng của nó tăng theo căn bậc hai. Phần thời gian là 0,5.
:::

Một vết lúc nào cũng rộng dần ra, và bạn không ngăn được. Nhưng nó đi nhanh hơn là nó rộng ra. Bây giờ hãy đặt hai màu lên dải giấy, với hai phần 0,5 và 0,4. Khoảng cách của chúng là $0{,}1\,n$. Nó tăng như một quãng đường. Còn hai bề rộng tăng như căn bậc hai. Vì thế sớm muộn gì khoảng cách cũng thắng.

::: figure fig:ppr-two-hills {fig=a3-08-two-hills-part width=1}
Hai màu với hai phần 0,4 và 0,5 sau 50, 100 và 390 bước. Hai ngọn đồi rộng dần ra, vậy mà chúng vẫn tách khỏi nhau.
:::

Bao nhiêu bước thì đủ? Ta quy ước gọi một khoảng cách là sạch khi hai chỗ giữa cách nhau gấp hai lần tổng của hai độ phân tán. Khi ấy hai ngọn đồi chỉ chạm nhau ở phần chân mỏng.

::: example ex:ppr-how-many-steps (Bao nhiêu bước cho một khoảng cách sạch?)
*Hai màu có hai phần 0,5 và 0,4. Chúng cần bao nhiêu bước?*

*Lời giải.* Ta muốn $n\,\Delta p = 2(\sigma_1 + \sigma_2) = 2\sqrt{n}\left(\sqrt{0{,}5 \times 0{,}5} + \sqrt{0{,}4 \times 0{,}6}\right)$. Hai căn bậc hai là 0,500 và 0,490. Chia cho $\sqrt{n}$ và cho $\Delta p = 0{,}1$, ta được $\sqrt{n} = 19{,}8$. Vậy $n$ vào khoảng 390.

*Kiểm tra.* Sau 390 bước, khoảng cách là 39 cốc và hai độ phân tán là 9,9 và 9,7. Hai lần tổng của chúng là 39. Sau 100 bước, khoảng cách mới là 10, còn hai lần tổng là 20.
:::

Nếu hai phần là 0,50 và 0,45 thì sao? Khoảng cách chỉ còn một nửa, nên cần số bước gấp bốn, chừng 1600. Khác biệt nhỏ thì phải trả giá đắt. Chỉ một câu ấy đã giải thích vì sao các cột ở Chương 9 dài đến thế.

## Một bước là gì? {#sec:ppr-what-step}

Trong tờ giấy lọc làm gì có cốc. Một bước là một đoạn giấy đủ dài để các phân tử kịp quyết định: một số bám vào, một số trôi, và hai nhóm đi đến cân bằng. Nếu việc ấy xảy ra nhanh thì các đoạn ngắn, và trong một xentimét có nhiều đoạn.

Có đếm được chúng không? Được, bằng cách tính ngược. Hãy đo xem một vết đã đi bao xa và đã rộng ra bao nhiêu, rồi hỏi bao nhiêu bước thì cho cặp số ấy. Với một vết như của chúng ta, câu trả lời là vài trăm bước trên 60 mm. Bạn sẽ tự tính ở @exr:ppr-how-often.

Archer Martin và Richard Synge đã đưa lối nghĩ này vào sắc kí. Năm 1941 họ công bố một dạng mới của phương pháp, với hai chất lỏng, một trong hai được giữ chặt trong một chất rắn [@martinsynge1941]. Trong đầu, họ cắt cột thành những đĩa, một từ mượn của các tháp cao dùng để chưng cất chất lỏng [@wikipediatheoreticalplate2026]. Năm 1944, giấy thay chỗ cho cột [@consden1944], và năm 1952 hai ông cùng nhận giải Nobel Hoá học cho công trình này [@nobelchemistry1952].

::: figure fig:ppr-story {fig=a3-08-martin-and-synge width=1}
Từ một cái tên đến một giải thưởng, trong nửa thế kỉ.
:::

Một lời dặn. Các cốc báo trước điều tốt nhất mà một dải giấy làm được. Vết đã có bề rộng từ trước khi đi, vì giọt màu đâu phải là một điểm. Giọt to thì cho vết rộng, dù giấy có tốt đến mấy. Vì vậy giọt nên nhỏ, và giọt thứ hai phải chờ đến khi giọt thứ nhất khô.

::: figure fig:ppr-check-steps {fig=a3-08-check-more-steps width=1}
Hai dải giấy dài bằng nhau với hai màu như nhau, một mô hình, dùng cho @chk:ppr-steps.
:::

::: check chk:ppr-steps
1. Cả hai dải trong @fig:ppr-check-steps đều dài 60 mm. Dải nào có nhiều bước hơn? Bạn nhận ra bằng cách nào?
2. Một màu có $p = 0{,}2$. Sau 100 bước nó ở đâu, và $\sigma$ lớn bao nhiêu?
3. Với phần $p$ nào thì ngọn đồi rộng nhất sau $n$ bước? Và với những phần nào thì nó không hề rộng ra? Hãy giải thích bằng lời.
4. Bạn lấy một dải giấy dài gấp đôi, cùng loại giấy. Khoảng cách giữa hai màu tăng mấy lần, và bề rộng tăng mấy lần?
:::
