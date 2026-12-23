---
title: Từ tín hiệu đến lượng chất
source: content/P4-chemical-kinetics/01-what-is-a-rate/02-from-a-signal-to-an-amount.md
source_hash: e85174ae
translator: agent:vi-2026-12
reviewed_by: ""
---

Chưa có ai đọc được một nồng độ ngay trên mặt đồng hồ. Áp kế chỉ một áp suất, cái cân chỉ một khối lượng, một ngọn đèn và một cuvet cho biết có bao nhiêu ánh sáng đi qua, hai sợi dây dẫn cho một điện áp. Vì vậy, lần chạy nào trong tập này cũng bắt đầu bằng một phép dịch. Khi nào thì phép dịch ấy đúng?

@fig:rat-signal-to-amount xếp ba tầng chồng lên nhau. Trên cùng là tín hiệu, ở giữa là các lượng chất, và dưới cùng là độ tiến triển. Bạn đọc ở tầng trên, và bạn muốn có thứ ở tầng dưới.

::: figure fig:rat-signal-to-amount {fig=p4-01-signal-to-amount width=1}
Ba tầng của một lần chạy. Tín hiệu là thứ bạn đọc, các lượng chất là thứ mà phương trình nói đến, độ tiến triển là thứ mà tốc độ đếm. Phải trả lời xong câu hỏi giữa hai tầng thì mới đi xuống được.
:::

## Trường hợp tốt: một tổng {#sec:rat-good-case}

Hãy nghĩ đến một dung dịch có màu đang nhạt dần. Phần ánh sáng bị lấy đi là một tổng: mỗi mol chất có màu lấy chừng này, mỗi mol sản phẩm lấy chừng kia nếu nó cũng có màu. Áp suất cũng là một tổng, và mỗi phân tử góp phần như nhau. Khối lượng của một cốc hở là một tổng. Độ dẫn điện của một dung dịch muối loãng thì gần như là một tổng.

Ta viết $S$ cho [tín hiệu]{.idx} và $s_\mathrm{J}$ cho phần mà một mol chất J góp vào nó.

::: law law:rat-linear-signal (Tín hiệu là một tổng thì đi theo bộ đếm) {evidence=lab:rat-pressure-with-a-pair lean="none: phép suy ra chỉ có hai bước đại số"}
Một tín hiệu là tổng theo các chất, $S = \sum_\mathrm{J} s_\mathrm{J}\,n_\mathrm{J}$ cộng một hằng số, và một phương trình mô tả hỗn hợp. Khi đó $S$ đi từ $S_0$ lúc đầu đến $S_\infty$ lúc cuối cùng nhịp với độ tiến triển, và phần phản ứng còn chưa xảy ra là
$$ \frac{S_\infty - S}{S_\infty - S_0} = \frac{\xi_\infty - \xi}{\xi_\infty}. $$ {#eq:rat-linear-signal}
:::

::: derivation der:rat-linear-signal (Vì sao các trọng số biến mất) {lean="none: hai bước đại số"}
Lượng của J là $n_\mathrm{J} = n_{\mathrm{J},0} + \nu_\mathrm{J}\,\xi$. Thay vào tổng:
$$ S = S_0 + \Big(\sum_\mathrm{J} s_\mathrm{J}\,\nu_\mathrm{J}\Big)\,\xi = S_0 + b\,\xi. $$
Mọi điều ta không biết về dụng cụ nằm gọn trong một con số $b$. Lúc cuối, $S_\infty = S_0 + b\,\xi_\infty$. Trừ đi: $S_\infty - S = b\,(\xi_\infty - \xi)$ và $S_\infty - S_0 = b\,\xi_\infty$. Trong thương của chúng, $b$ không còn nữa.
:::

Đây là một kết quả mạnh, và người ta dùng nó hằng ngày. Bạn không cần biết chất ấy nhuộm màu nước mạnh đến đâu. Bạn không cần biết bình to bao nhiêu. Bạn cần tín hiệu lúc đầu, tín hiệu lúc cuối và tín hiệu bây giờ. Nếu một chất phản ứng hết khi kết thúc, thương ấy chính là phần còn lại của nó, $c/c_0$.

Dấu trừ cũng tự ổn. Khi tín hiệu giảm, cả hai hiệu đều âm.

Những gì phải đúng? Ba điều, và ta sẽ thử từng điều một. Tín hiệu phải là một tổng. Phương trình phải là phương trình duy nhất. Và bạn phải biết lúc cuối.

## Một tổng, nhưng không phải của những phần bạn nghĩ {#sec:rat-pair}

Bạn đã dự đoán gì cho cái bình? Mỗi $\ce{N2O5}$ mất đi thì có hai phân tử rưỡi sinh ra. Một nửa đã mất: $0{,}5 + 1{,}25 = 1{,}75$. Vậy áp suất phải tăng thêm ba phần tư, từ 331 lên 580 mmHg.

Áp kế năm 1921 chỉ khoảng 522 mmHg, tức là chỉ tăng 58 phần trăm [@daniels1921]. Đó là một áp kế tốt. Vấn đề nằm ở các phân tử. Hai $\ce{NO2}$ có thể ghép thành một $\ce{N2O4}$, và với áp suất thì cặp này chỉ được tính là *một*. Một phản ứng thứ hai chạy bên cạnh phản ứng thứ nhất, nhanh đến mức nó luôn ở trạng thái cân bằng.

::: figure fig:rat-pairs-count-as-one {fig=p4-01-pairs-count-as-one width=1}
Hai cái hộp có cùng 24 nguyên tử nitơ. Bên trái, $\ce{NO2}$ nào cũng đứng một mình, và thành hộp cảm thấy 24 phân tử. Bên phải, một số đã thành cặp, và thành hộp cảm thấy 18. Hình vẽ.
:::

::: figure fig:rat-pressure-with-a-pair {fig=p4-01-pressure-with-a-pair width=1}
Áp suất trong lần chạy 26. Đường trên là điều phương trình hứa nếu mọi $\ce{NO2}$ đều đứng một mình. Các chấm là các áp suất trong bài báo [@daniels1921]. Khoảng hở là phần mà các cặp lấy đi, và nó rộng dần từ đầu đến cuối. Điểm đầu, 331 mmHg, không phải là một số đọc: các tác giả tính nó từ lúc cuối, có kể các cặp. Các đường cong được tính với $k$ = 0,0900 mỗi phút, từ cả 16 giá trị về lượng còn lại trong bài báo.
:::

Chuyện này có nhỏ không? Hãy giả vờ rằng bạn không biết gì về các cặp. Áp kế dừng ở 673,7 mmHg. Bạn dùng @eq:rat-linear-signal, vẽ logarit của phần còn chưa xảy ra, rồi đọc hằng số từ độ dốc. Mười hai áp suất từ phút 3 đến phút 18 cho 0,0973 mỗi phút. Cũng mười hai điểm ấy cho 0,0917 khi đã trừ phần của các cặp. Bạn bị cao hơn 6 phần trăm, mà đường thẳng của bạn trông vẫn đẹp. Trong @lab:rat-pressure-with-a-pair, bạn tự trừ phần của các cặp, và tìm ra bằng cách nào người ta biết được lúc đầu.

::: pitfall pit:rat-straight-is-not-proof (Đường thẳng không chứng minh rằng phép dịch đúng)
Đường sai đi qua các áp suất thô gần như thẳng. Nó chỉ sai độ dốc. Một đồ thị cho bạn biết khi có gì đó sai nặng. Nó không cho bạn biết rằng mọi thứ đều đúng. Hãy hỏi dụng cụ đếm cái gì, trước khi hỏi các điểm nằm thế nào.
:::

## Một tín hiệu không phải là tổng {#sec:rat-voltage}

Có những dụng cụ hoàn toàn không cộng. Một điện cực nhạy với một ion cho một điện áp đi theo *logarit* của nồng độ ion ấy (P2, Chương 11). Ở 25 °C và với một điện tích, điện áp thay đổi 59,2 mV khi nồng độ thay đổi mười lần. Máy đo pH là một điện cực như thế, và bản thân pH là một logarit.

Điều gì xảy ra khi có người đưa một điện áp như vậy vào @eq:rat-linear-signal? Hãy lấy một chất mà mỗi giây mất đi cùng một phần. Nồng độ của nó giảm theo một đường cong thoải dần. Điện áp của nó giảm theo một đường thẳng, mãi mãi. Không hề có $S_\infty$. Và ai vẽ độ dốc của điện áp rồi nói "tốc độ không đổi" thì đã hiểu định luật ngược hẳn.

::: figure fig:rat-voltage-is-a-logarithm {fig=p4-01-voltage-is-a-logarithm width=1}
Cùng một sự giảm, nhìn qua nồng độ (trái) và qua một điện cực (phải). Mỗi lần nồng độ còn một nửa, điện áp thay đổi 17,8 mV. Thời gian được chia cho chu kì bán huỷ $t_{1/2}$. Ví dụ tính toán ở 25 °C.
:::

Cách chữa thì dễ: trước hết hãy bỏ logarit đi. Một độ biến thiên điện áp $\Delta E$ ứng với một hệ số $10^{\Delta E/59{,}2\ \mathrm{mV}}$. Sau đó bạn có một nồng độ, và bạn đi tiếp được.

::: figure fig:rat-four-signals {fig=p4-01-four-signals width=1}
Bốn dụng cụ và những gì chúng đếm. Khối lượng, áp suất và độ hấp thụ là những tổng, mỗi tổng có cái bẫy riêng. Điện áp là một logarit.
:::

::: figure fig:rat-signal-reader {fig=p4-01-signal-reader width=1 interactive=signal-reader}
Một phản ứng và ba dụng cụ. Hãy vặn núm từ màu sang áp suất rồi sang điện áp, và di chuyển dọc theo thời gian. Lượng chất ở bên dưới không đổi khi bạn đổi dụng cụ.
:::

Còn màu thì sao? Độ hấp thụ mà quang kế cho thấy là một tổng, theo định luật Beer và Lambert (P2, Chương 2, và A1, Chương 10). Phần ánh sáng đi *qua* thì không. Điện thoại không cho trực tiếp cái nào trong hai cái ấy. Hãng làm máy đã uốn cong độ sáng của nó, và bạn phải nắn thẳng lại trước.

## Lúc cuối mà không ai chờ {#sec:rat-end}

Điều kiện thứ ba trông vô hại: biết lúc cuối. Nhiều lần chạy dừng sớm vì người làm về nhà. Rồi có người viết số đọc cuối cùng vào chỗ của $S_\infty$, hoặc đoán nó.

Việc này đắt đến đâu? Hãy lấy đường cong thật của lần chạy 26 và chỉ làm sai lúc cuối. Giả sử áp suất cuối cùng của $\ce{N2O5}$ không phải là không mà lệch 5 mmHg, trên 331. Đó là sai số 1,5 phần trăm trong một con số. Hằng số từ đường thẳng qua cả 16 điểm chuyển từ 0,0900 sang 0,1025 hoặc 0,0816, tuỳ phía, tức là lệch 14 và 9 phần trăm.

::: figure fig:rat-the-end-that-nobody-waited-for {fig=p4-01-the-end-that-nobody-waited-for width=1}
Logarit của phần còn chưa xảy ra trong lần chạy 26, với lúc cuối đúng và với lúc cuối thấp hơn hoặc cao hơn 5 mmHg. Gần lúc đầu, ba đường nằm sát nhau. Về cuối chúng toả ra xa. Mỗi hằng số lấy từ đường thẳng qua cả 16 điểm.
:::

Hình cho thấy vì sao. Gần lúc đầu còn lại nhiều, nên 5 mmHg không đáng kể. Gần lúc cuối chỉ còn 11 mmHg, và 5 đã là gần một nửa. Logarit phóng to điều này. Vậy các điểm muộn mang ít thông tin nhất mà lại lên tiếng to nhất. Chương 3 cho mỗi điểm đúng cái trọng số nó đáng được, và ở đó bạn cũng có thể để lúc cuối tự do và tìm nó từ đường cong.

Nếu bạn không biết lúc cuối thì còn một lối khác. Độ dốc không cần lúc cuối. $\mathrm{d}S/\mathrm{d}t$ bằng $b\,\mathrm{d}\xi/\mathrm{d}t$, và với cái cân hay áp kế thì tính được $b$. Đó là một lí do tốt để học cách lấy độ dốc.

::: check chk:from-a-signal-to-an-amount
1. Một dung dịch có độ hấp thụ 0,80 lúc đầu, 0,10 lúc cuối và 0,45 bây giờ. Bao nhiêu phần của phản ứng còn chưa xảy ra?
2. Sản phẩm và chất phản ứng của một phản ứng có cùng màu, đậm như nhau. Một phân tử cho một phân tử. Quang kế cho thấy gì?
3. Một điện cực cho một loại ion mang một điện tích đã thay đổi 35,6 mV ở 25 °C kể từ lúc đầu. Nồng độ đã thay đổi bao nhiêu lần?
4. @fig:rat-check-which-signal vẽ ba phản ứng và ba dụng cụ. Dụng cụ nào theo dõi được phản ứng nào?
:::

::: figure fig:rat-check-which-signal {fig=p4-01-check-which-signal width=1}
Cho câu hỏi 4 của phần kiểm tra. Ba phản ứng và ba dụng cụ.
:::

Bây giờ ta có một cột thời gian và một cột lượng chất. Tốc độ là một độ dốc, và độ dốc thì thuộc về một đường cong. Nhưng bạn không có đường cong nào. Bạn chỉ có các điểm.
