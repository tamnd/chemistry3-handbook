---
title: Cùng một tuổi
source: content/M1-polymer-chemistry/10-control/02-equal-ages.md
source_hash: e3af5c1c
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nơi có người chạy. Ở nơi thứ nhất, một phát súng nổ và một nghìn người cùng chạy. Sau một giờ, họ không ở cùng một cột mốc, nhưng ở gần nhau. Ở nơi thứ hai, cổng mở suốt ngày. Ai muốn đến lúc nào thì đến, chạy đến khi mệt rồi về nhà. Buổi tối, bạn hỏi từng người xem đã chạy bao xa. Có người nói hai dặm, và có người nói hai mươi.

::: figure fig:ctl-runners {fig=m1-10-runners-start-together width=1}
Một phát súng và một cánh cổng mở. Ở trên, tất cả bắt đầu cùng nhau, và không ai dừng. Ở dưới, mỗi người bắt đầu khi mình muốn và dừng một cách ngẫu nhiên. Quãng đường trung bình ở hai nơi như nhau. Vẽ theo bốc thăm.
:::

Nơi thứ hai là cái bình của Chương 7. Nơi thứ nhất là cái bình sống. Ở cả hai đều có ngẫu nhiên, vì không ai quyết định mạch nào nhận đơn vị tiếp theo. Nhưng ở nơi thứ nhất *mọi mạch đều cùng một tuổi*.

## Đường cong Poisson {#sec:ctl-poisson}

::: derivation der:ctl-poisson (Một đám đông cùng tuổi rộng bao nhiêu?) {lean="none: định luật cho các chuyện hiếm của Tập F1, dùng cho các đơn vị của một mạch"}
Hãy cắt thời gian thành những mẩu ngắn. Trong mỗi mẩu, mỗi mạch nhận một đơn vị với một xác suất nhỏ. Xác suất ấy như nhau cho mọi mạch, vì mọi đầu mạch đều giống nhau. Nó có thể thay đổi theo thời gian, vì monomer ít dần, nhưng khi ấy nó thay đổi cho tất cả.

Vậy số đơn vị của một mạch là một phép đếm các chuyện hiếm trong nhiều mẩu nhỏ. Đó là định luật ở @der:cha-rare. Nếu trung bình là $X_\mathrm{n}$ thì phần của các mạch có $k$ đơn vị là
$$ N_k = \frac{X_\mathrm{n}^{\,k}}{k!}\,\mathrm{e}^{-X_\mathrm{n}} , $$ {#eq:ctl-poisson}
và bình phương của độ phân tán bằng trung bình (@eq:cha-root). Trung bình của các bình phương là bình phương của trung bình cộng với bình phương của độ phân tán, $X_\mathrm{n}^2 + X_\mathrm{n}$. Độ đa phân tán là trung bình của các bình phương chia cho bình phương của trung bình:
$$ \text{Đ} = \frac{X_\mathrm{n}^2 + X_\mathrm{n}}{X_\mathrm{n}^2} = 1 + \frac{1}{X_\mathrm{n}} . $$ {#eq:ctl-width}
:::

Với 100 đơn vị, ta được Đ = 1,01. Đó là câu trả lời cho câu hỏi ở những trang đầu. Nếu bạn đã chọn 2 hay 1,5, thì bạn nghĩ đến một đám đông có người đến muộn hoặc về sớm. Chính điều đó làm cho một đám đông rộng ra, chứ không phải sự ngẫu nhiên trong từng bước.

::: figure fig:ctl-poisson-flory {fig=m1-10-poisson-and-flory width=1}
Hai mẫu có cùng trung bình 100 đơn vị. Ngọn đồi hẹp là đám đông cùng tuổi, sườn dốc rộng là đám đông của Chương 5, nơi các mạch kết thúc ngẫu nhiên. Dải tô màu đi từ 80 đến 120 đơn vị. Kết quả tính.
:::

::: example ex:ctl-poisson-against-flory (Bao nhiêu mạch ở gần trung bình?)
Cả hai mẫu có trung bình 100 đơn vị. Phần nào của các mạch có từ 80 đến 120 đơn vị?

*Cùng tuổi.* Độ phân tán là $\sqrt{100} = 10$ đơn vị. Vậy dải đi ra mỗi phía hai lần độ phân tán. Cộng @eq:ctl-poisson từ 80 đến 120 thì được 96 phần trăm.

*Kết thúc ngẫu nhiên.* Ở đây phần của các mạch có *nhiều hơn* $k$ đơn vị là $0{,}99^{k}$. Vậy dải chứa $0{,}99^{79} - 0{,}99^{120} = 0{,}452 - 0{,}299 = 0{,}153$, tức là 15 phần trăm.

*Nhìn lại.* Trong mẫu rộng, loại mạch hay gặp nhất có một đơn vị, vậy mà trung bình vẫn là 100. Trung bình không nói gì về chuyện các mạch giống nhau đến đâu.
:::

Trong Tập F1, cũng đường cong này đếm các chớp sáng của radium trong những khoảng 7,5 giây (@xp:cha-rutherford-geiger). Đó là đường cong của mọi thứ đến từng cái một, với khả năng như nhau, trong thời gian bằng nhau.

## Dài hơn thì hẹp hơn {#sec:ctl-narrower}

::: figure fig:ctl-width {fig=m1-10-width-falls-with-length width=1}
Độ đa phân tán của một đám đông cùng tuổi theo độ dài trung bình của nó, @eq:ctl-width. Vạch xám ở 2 là đám đông kết thúc ngẫu nhiên. Kết quả tính.
:::

Độ phân tán tăng theo *căn bậc hai* của độ dài, còn chính độ dài thì tăng nhanh hơn. Vậy các mạch càng dài thì so với độ dài, chúng càng giống nhau. Ở 20 đơn vị, Đ là 1,05, ở 500 đơn vị nó là 1,002. Không cột gel nào thấy được sự khác nhau giữa 1,002 và 1,01, vì chính cột làm cho đỉnh nào cũng rộng thêm một chút.

::: figure fig:ctl-living-or-dying {fig=m1-10-living-or-dying interactive=living-or-dying width=1}
**Hãy đi qua mười bước của hai cái bình.** Bên trái, bốn mươi mạch bắt đầu cùng nhau, và ở mỗi bước bốn mươi đơn vị được chia bằng bốc thăm. Bên phải, mỗi bước có bốn mạch ra đời. Chúng lớn ngay đến hết độ dài rồi chết. Đến cuối, hai bên đã dùng số đơn vị như nhau. Hãy theo dõi trung bình và Đ của mỗi bên.
:::

Hãy đưa @fig:ctl-living-or-dying về bước 1 và dừng ở đó. Bên trái có bốn mươi mạch tí hon, và bên phải có bốn mạch đã xong. Bức tranh này là toàn bộ sự khác nhau. Bên trái, phản ứng làm các mạch *dài ra*, và bên phải nó làm ra *thêm* mạch.

Bạn thấy gì ở bước cuối cùng? Bên trái có trung bình mười đơn vị, và Đ của nó gần 1,1, đúng như @eq:ctl-width muốn. Bên phải, các mạch kết thúc ngẫu nhiên, và Đ gần 1,9.

::: check chk:ctl-dispersity (Ba mẫu)
::: figure fig:ctl-check-dispersity {fig=m1-10-check-dispersity width=1}
Số mạch theo độ dài của ba mẫu có cùng trung bình 50 đơn vị. Kết quả tính.
:::

1. Ba mẫu có Đ là 1,02; 1,5 và 2,0. Mẫu nào là mẫu nào?
2. Một trong ba mẫu gồm những mạch kết thúc từng đôi. Mẫu nào?
3. Một nhà sản xuất hứa giao một mẫu có trung bình 50 đơn vị và Đ = 1,00. Bạn nghĩ gì?
:::
