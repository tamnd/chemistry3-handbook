---
title: Bài tập
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/exercises.md
source_hash: 94dba9cd
translator: agent:vi-2026-12
reviewed_by: ""
---

Hằng số Boltzmann và hằng số khí nằm ở đầu tập sách. Trong mỗi lời giải, hãy nói các vật của bạn có đánh dấu hay giống hệt nhau. Trong chương này, chúng luôn có đánh dấu.

::: exercise exr:thr-nine-or-ten {level=1 kind=computation}
**Trước hết là đếm.** Hai con xúc xắc, rồi ba con.

*(a)* Hai con xúc xắc cho tổng 9 theo bao nhiêu cách? Xác suất là bao nhiêu?

*(b)* Ba con xúc xắc cho tổng 9 theo bao nhiêu cách? Hãy bắt đầu từ con thứ ba: nó ra 1, 2, 3 và cứ thế, phần còn lại do hai con kia lo. Dùng các chồng của @fig:thr-two-dice-table.

*(c)* Với mấy con xúc xắc thì tổng 9 dễ gặp hơn?
:::

::: exercise exr:thr-birthdays {level=1 kind=estimation}
Một lớp học có 30 học sinh. Bao nhiêu em có sinh nhật trong nửa đầu của năm? Hãy cho một con số và một độ rộng. Nếu là 19 em, bạn có ngạc nhiên không? Nếu là 25 em thì sao?
:::

::: exercise exr:thr-four-hundred {level=1 kind=computation}
Bạn tung 400 mảnh giấy.

*(a)* Độ lệch chuẩn của số chấm là bao nhiêu, và của tỉ lệ chấm là bao nhiêu?

*(b)* Khoảng hai phần ba số lần tung nằm giữa hai con số nào?

*(c)* Cần bao nhiêu mảnh giấy để tỉ lệ chỉ còn rộng bằng một nửa?
:::

::: exercise exr:thr-two-boards {level=1 kind=context views=true}
@fig:thr-problem-two-pictures có hai hình của một chiếc hộp có mười sáu chỗ và tám nguyên tử. Dụng cụ của bạn chỉ đọc được một điều: có bao nhiêu nguyên tử ở nửa trái.

*(a)* Hãy ghi số mà dụng cụ chỉ cho mỗi hình.

*(b)* Mỗi số chỉ ấy có bao nhiêu cách? Nửa trái có tám chỗ, nửa phải cũng có tám.

*(c)* Một bạn cùng lớp nói: "Hình B có xác suất lớn hơn hình A." Trong câu này, chỗ nào đúng và chỗ nào sai?
:::

::: figure fig:thr-problem-two-pictures {fig=p6-01-problem-two-pictures width=1}
Hai hình của một chiếc hộp có mười sáu chỗ. Mỗi chấm là một nguyên tử, và vạch ở giữa chia hộp thành hai nửa.
:::

::: exercise exr:thr-four-shares {level=2 kind=computation}
Một nửa số vật ở trạng thái 1, một phần tư ở trạng thái 2, một phần tám ở trạng thái 3 và một phần tám ở trạng thái 4.

*(a)* Tính $\ln W$ cho mỗi vật bằng @eq:thr-shares. Rồi viết kết quả thành một số nhân với $\ln 2$. Bạn nhận ra điều gì?

*(b)* Đếm đầy đủ $W$ cho tám vật. Công thức lệch bao xa?

*(c)* Với 800 vật, phép đếm cho $\ln W = 960{,}7$. Bây giờ công thức lệch bao nhiêu phần trăm?
:::

::: exercise exr:thr-two-throws {level=2 kind=derivation}
Bạn tung $N_1$ mảnh giấy và tôi tung $N_2$ mảnh. Ta cộng số chấm của hai người.

*(a)* Độ phân tán của số chấm của bạn là $\tfrac12\sqrt{N_1}$, của tôi là $\tfrac12\sqrt{N_2}$. Tìm độ phân tán của tổng, từ quy tắc rằng bình phương của các độ phân tán cộng với nhau.

*(b)* So kết quả với một lần tung $N_1 + N_2$ mảnh. Hai bên có buộc phải khớp nhau không?

*(c)* Ta không cộng mà lấy *hiệu*, số của bạn trừ số của tôi. Bây giờ độ phân tán là bao nhiêu?
:::

::: exercise exr:thr-mixing {level=2 kind=derivation}
Một tấm vách chia một chiếc bình. Bên trái có $n_1$ mol helium, bên phải có $n_2$ mol argon, ở cùng nhiệt độ và cùng áp suất. Người ta bỏ vách đi.

*(a)* Chỗ của mỗi nguyên tử helium tăng bao nhiêu lần? Dùng các tỉ lệ $x_1$ và $x_2$ của hai chất khí.

*(b)* Cộng phần entropy tăng thêm của cả hai chất khí, và chứng tỏ rằng với một mol hỗn hợp, nó là $-R(x_1\ln x_1 + x_2\ln x_2)$.

*(c)* Tính nó cho 80 % helium và 20 % argon.

*(d)* So với @eq:thr-shares. Vì sao lại là cùng một tổng?

*(e)* Bây giờ cả hai bên đều là helium. Phép tính nói gì, và bạn nghĩ sẽ thấy điều gì? Bạn không cần gỡ mâu thuẫn này. Chương 4 sẽ gỡ.
:::

::: exercise exr:thr-election {level=2 kind=context}
Một tờ báo hỏi 1000 người, và 520 người trong số đó muốn có một cây cầu mới. Báo viết: "Đa số rõ ràng muốn có cầu."

*(a)* Giả sử cả thành phố chia đúng nửa nọ nửa kia. Kết quả của 1000 người chọn ngẫu nhiên rộng bao nhiêu?

*(b)* 520 cách 500 bao nhiêu độ rộng? Ở một thành phố chia nửa nọ nửa kia, 11 % số cuộc thăm dò như thế cho kết quả từ 520 trở lên. Đa số ấy có rõ ràng không?

*(c)* Phải hỏi bao nhiêu người để 2 % là hai độ rộng?

*(d)* Người ta đã hỏi ngay trước cửa sở xây dựng. Hỏi nhiều người hơn có chữa được điều này không?
:::

::: exercise exr:thr-quarter-minute {level=2 kind=data}
Trong bài báo của mình, Rutherford và Geiger in năm phút của bản ghi để làm ví dụ [@rutherford1910, p. 700]. Chúng tôi đã cộng các số đếm từng đôi một, nên mỗi số ứng với một phần tư phút: 10, 8, 5, 2, 7, 9, 8, 6, 9, 4, 4, 7, 10, 4, 7, 8, 11, 8, 9, 14.

*(a)* Tính trung bình và phương sai (chia cho 20).

*(b)* Tính tỉ số của hai số ấy, và nó có thể lệch bao xa với 20 khoảng. Đây có phải là ngẫu nhiên thuần tuý không?

*(c)* Các số đếm trong một phần tám phút có trung bình 3,75. Khi thời gian tăng gấp đôi, độ phân tán *tương đối* nhỏ đi bao nhiêu lần?
:::

::: exercise exr:thr-ink {level=2 kind=data views=true}
Ba trăm hạt mực xuất phát từ chính giữa một khay nước dài và hẹp. Mỗi hạt bước sang trái hoặc sang phải một cách ngẫu nhiên. @fig:thr-problem-ink vẽ khay nhìn từ trên xuống ở ba thời điểm. Thứ tự các hình đã bị xáo.

*(a)* Hình nào là hình đầu, hình nào là hình cuối?

*(b)* Hãy nhìn khay từ bên cạnh. Với mỗi hình, vẽ một đường cong cho biết nước đậm màu đến đâu dọc theo khay.

*(c)* Các hình ứng với 25, 100 và 400 bước. Một hạt đã đi $M$ bước thì cách chỗ xuất phát $2\times$(số bước sang phải) $-\,M$ bước. Hãy chứng tỏ rằng đám mực rộng $\sqrt M$ bước, và tính con số ấy ba lần.

*(d)* Có hạt nào "biết" rằng ở hai đầu còn nước trong không?
:::

::: figure fig:thr-problem-ink {fig=p6-01-problem-ink width=1}
Ba trăm hạt mực trong một khay dài, nhìn từ trên xuống, ở ba thời điểm. Các hình được tính bằng những bước ngẫu nhiên, và thứ tự của chúng đã bị xáo.
:::

::: exercise exr:thr-ten-atoms {level=2 kind=estimation}
Mười nguyên tử bay trong một chiếc hộp 1 µm. Hãy ước lượng bao lâu thì có một lần cả mười ở nửa trái.

*(a)* Tỉ lệ số lần nhìn thấy như thế là bao nhiêu?

*(b)* Một nguyên tử bay khoảng 400 m/s. Nó cần bao lâu để đi hết chiếc hộp? Hãy coi đó là thời gian phải chờ để một lần nhìn mới là mới thật.

*(c)* Bạn phải đợi bao lâu? Còn với 100 nguyên tử?
:::

::: exercise exr:thr-neighbours {level=3 kind=derivation}
Một nghìn mảnh giấy có nhiều cách nhất khi có 500 chấm.

*(a)* Chứng tỏ rằng $W(501)/W(500) = 500/501$ mà không tính một giai thừa nào.

*(b)* Cũng với ý ấy, chứng tỏ rằng $W(510)/W(500)$ gần bằng $\mathrm{e}^{-0{,}2}$. Giá trị đúng là 0,8189.

*(c)* Riêng cách chia đều có 2,5 % tất cả các cách. Hãy ước lượng phải lấy bao nhiêu cách chia quanh nó thì có được 99,9 % số cách.

*(d)* Đó là bao nhiêu phần của 1001 cách chia? Còn với $10^{22}$ phân tử?
:::

::: exercise exr:thr-tenth-percent {level=3 kind=estimation}
Mở một cái lọ 1 cm³ trong không khí lặng ở 25 °C và 1 bar. Trung bình trong lọ có $2{,}4\times10^{19}$ phân tử, và chúng vào ra không ngừng.

*(a)* Độ phân tán của số phân tử lớn đến đâu? Dùng việc mỗi phân tử của căn phòng chỉ có một xác suất bé tí để nằm trong lọ (@eq:cha-root).

*(b)* Một cái lọ thiếu 0,1 % số phân tử thì lệch bao nhiêu độ rộng?

*(c)* Với độ lệch $z$ độ rộng, xác suất giảm như $\mathrm{e}^{-z^2/2}$. Hãy viết xác suất của câu (b) thành một luỹ thừa của mười.

*(d)* Một hình lập phương phải nhỏ đến đâu để trong khoảng một phần ba số lần nhìn, nó lệch từ 0,1 % trở lên?
:::

::: exercise exr:thr-red-beads {level=3 kind=derivation}
Mười hạt cườm nằm thành hàng. Một số hạt màu đỏ, còn lại màu trắng, và không có hai hạt đỏ nào được chạm nhau. @fig:thr-problem-beads vẽ một hàng được phép và một hàng không được phép.

*(a)* Có bao nhiêu cách đặt đúng ba hạt đỏ? Gợi ý để bắt đầu: đặt bảy hạt trắng xuống trước, rồi nhìn các khe.

*(b)* Chứng tỏ rằng với $r$ hạt đỏ trong $N$ chỗ, số cách là $\binom{N-r+1}{r}$.

*(c)* Bây giờ số hạt đỏ là tuỳ ý. Gọi $F_N$ là số hàng được phép với $N$ hạt. Chứng tỏ rằng $F_N = F_{N-1} + F_{N-2}$, và tìm $F_{10}$.

*(d)* So với $2^{10}$ hàng khi không có quy tắc. Quy tắc làm mất bao nhiêu entropy cho mỗi hạt, tính theo $k$?
:::

::: figure fig:thr-problem-beads {fig=p6-01-problem-two-colours width=1}
Hai hàng, mỗi hàng mười hạt cườm. Hàng thứ nhất tuân theo quy tắc rằng không có hai hạt đỏ nào chạm nhau. Hàng thứ hai thì không.
:::

::: exercise exr:thr-bag {level=3 kind=data}
Một cái túi có 30 mảnh giấy, và các chấm được vẽ bằng mực dày. Hai mươi lần tung cho 16, 14, 18, 19, 21, 19, 15, 17, 23, 15, 17, 18, 22, 16, 16, 18, 21, 18, 13 và 24 chấm. (Các con số này do chúng tôi đặt ra, bằng số ngẫu nhiên của một chương trình.)

*(a)* Cái túi có cân đối không? Tính trung bình, và nói nó cách 15 bao nhiêu độ phân tán của trung bình.

*(b)* Ước lượng xác suất để một mảnh rơi xuống có chấm nằm trên, kèm theo sai số.

*(c)* Mọi cách có còn dễ gặp như nhau không? Tìm xác suất của một cách cho trước có $k$ chấm.

*(d)* Bây giờ, xét riêng từng cách thì cách có 30 chấm là dễ gặp nhất. Vì sao bạn chẳng bao giờ thấy nó?
:::
