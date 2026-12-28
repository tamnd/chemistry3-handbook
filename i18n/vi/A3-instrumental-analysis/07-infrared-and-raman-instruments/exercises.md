---
title: Bài tập
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/exercises.md
source_hash: 51451353
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một bảng và một nhận định. Ba sao có thể mất cả một buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Tia laser đỏ cho 15 798 vạch trong mỗi xentimét hiệu đường đi.

## Những bước đầu tiên

::: exercise exr:ift-half-a-line {level=1 kind=computation}
Hai vạch của một chất khí cách nhau $\qty{0.5}{cm^-1}$.

1. Hiệu đường đi phải dài đến đâu để tách được chúng?
2. Khi ấy gương đi bao xa?
3. Tia laser đỏ cho bao nhiêu vạch trên quãng ấy?
4. Đầu dò đọc một lần ở mỗi vạch, 5000 lần trong một giây. Một lượt quét mất bao lâu?
:::

::: exercise exr:ift-two-readings {level=1 kind=computation}
Gương của một máy nhỏ đi được 2,5 mm.

1. Chi tiết mịn nhất của máy là bao nhiêu?
2. Có bao nhiêu vạch của tia laser đỏ?
3. Một sóng cần ít nhất hai số đọc (@law:fou-half-the-rate). Nếu mỗi vạch đọc một số thì số sóng lớn nhất đọc được là bao nhiêu?
4. Có người muốn dùng máy này đo một dải ở $\qty{9000}{cm^-1}$. Phải thay đổi điều gì?
:::

::: exercise exr:ift-three-languages {level=1 kind=data views=true}
Mỗi dòng của bảng này là một mẫu, viết bằng ba thứ tiếng. Hãy điền các ô trống. Ở hai cột đầu, một hình vẽ nhỏ là đủ.

| Tổng trên đầu dò | Phổ | Bằng lời |
| --- | --- | --- |
| một sóng cao đều cho đến hết | | |
| | hai vạch bằng nhau, cách nhau $\qty{50}{cm^-1}$ | |
| | | một ngọn đèn nóng với đủ mọi màu |
| một cú vọt ở vạch 0, và ở 2,5 mm một cú vọt thứ hai nhỏ hơn | | |

(Với dòng cuối, hãy nghĩ đến một đám đông vỗ tay. Đám đông kiểu gì thì sau một lúc lại đúng nhịp?)
:::

::: exercise exr:ift-where-is-the-line {level=1 kind=computation}
@fig:ift-problem-shift cho thấy ánh sáng trở về từ một mẫu đặt trong một tia laser xanh lục.

::: figure fig:ift-problem-shift {fig=a3-07-problem-raman-shift width=1}
Dùng cho @exr:ift-where-is-the-line. Các độ cao là một mô hình.
:::

1. Vạch nào trong ba vạch là ánh sáng không thay đổi?
2. Tính độ dịch chuyển Raman của hai vạch kia, theo $\unit{cm^-1}$.
3. Vì sao hai vạch ấy cao thấp khác nhau đến thế?
4. Với tia laser 785 nm, vạch ở phía bước sóng dài sẽ đứng ở đâu?
:::

## Hai ý cùng lúc

::: exercise exr:ift-one-gas-two-instruments {level=2 kind=data}
Người ta cho cùng một chất khí vào hai máy. @fig:ift-two-travels cho thấy cả hai phổ, do một mô hình làm ra.

::: figure fig:ift-two-travels {fig=a3-07-problem-two-travels width=1}
Dùng cho @exr:ift-one-gas-two-instruments. Gương của A tạo ra hiệu đường đi 0,1 cm, gương của B tạo ra 2 cm.
:::

1. Đếm số vạch ở B. Từ vạch này đến vạch sau là bao xa?
2. Tính chi tiết mịn nhất của cả hai máy. Con số ấy có giải thích được hai hình không?
3. Hiệu đường đi nào vừa đủ để thấy rằng có các vạch?
4. Trong giao thoa đồ của B có một cú vọt thứ hai, cách xa vạch 0. Ở hiệu đường đi nào? Vì sao A không thấy nó?
5. Một người bạn chỉ có phổ A và viết: "Chất khí này có một dải rộng." Câu ấy nên viết thế nào?
:::

::: exercise exr:ift-comes-and-goes {level=2 kind=data}
**Nếu nó không có ở đó thì sao?** Có người đo cùng một tấm phim chất dẻo trong năm ngày. Thứ Hai, thứ Tư và thứ Sáu có nhiều vạch hẹp ở giữa 1400 và $\qty{1900}{cm^-1}$, và lại có ở giữa 3600 và 3900. Thứ Ba và thứ Năm thì không có vạch nào. Thứ Tư chúng còn hướng ngược lại, như thể tấm phim phát ra ánh sáng.

1. Đó là chất nào, và nó ở đâu?
2. Làm sao một vạch lại hướng ngược được?
3. Hãy nêu một thí nghiệm không cần tấm phim mà cho biết bạn có đúng không.
4. Các dải của tấm phim rộng khoảng $\qty{20}{cm^-1}$. Có người đề nghị cho gương dừng sớm hơn để các vạch hẹp biến mất. Làm thế có trung thực không? Có ích không?
:::

::: exercise exr:ift-yellow-plastic {level=2 kind=estimation}
**Bạn sẽ trả tiền cho cái gì?** Một phòng thí nghiệm xem xét những miếng chất dẻo màu vàng có phát huỳnh quang một chút. Trong một giây, máy đếm được số photon sau đây (theo mô hình của @fig:ift-choose-laser):

| Laser | Vạch | Ánh huỳnh quang |
| --: | --: | --: |
| 532 nm | 160 | 4000 |
| 785 nm | 34 | 59 |

Vạch phải cao gấp mười lần nhiễu của nó.

1. Nhiễu là căn bậc hai của toàn bộ số photon đã đếm. Sau một giây, với mỗi tia laser, vạch cao gấp mấy lần nhiễu?
2. Bạn cần bao nhiêu giây với mỗi tia laser?
3. Phòng thí nghiệm đang có laser xanh lục. Cái kia đắt bằng một chiếc ô tô nhỏ. Mỗi tuần họ đo năm mẫu. Bạn nói gì? Còn nếu là một nghìn mẫu mỗi ngày?
4. Trước hết có thể thử điều gì mà không mất tiền?
:::

::: exercise exr:ift-which-box {level=2 kind=context}
**Cái hộp nào?** Bốn người gặp rắc rối với máy của mình. Với mỗi người, hãy nói bạn nghi bộ phận nào, và một phép đo duy nhất nào cho biết bạn có đúng không.

1. Mọi dải đều đứng ở số sóng lớn hơn mức đúng: lớn hơn $\qty{3}{cm^-1}$ ở gần 3000 và $\qty{1}{cm^-1}$ ở gần 1000.
2. Cả mặt đất của một phổ hồng ngoại gợn sóng, và các gợn cách đều nhau.
3. Trong một máy nam châm, một trong hai diện tích lẽ ra bằng nhau lại nhỏ đi một phần ba. Khi mỗi phút mới đẩy một lần thì nó đúng.
4. Trong phổ Raman của một giọt nằm trong cái lọ nâu, chỉ có một cái dốc cao.
:::

## Cho một buổi tối

::: exercise exr:ift-derive-the-swell {level=3 kind=derivation}
Hai màu có số sóng $\tilde\nu_1$ và $\tilde\nu_2$ viết ra tổng $S(\delta) = \cos 2\pi\tilde\nu_1\delta + h\cos 2\pi\tilde\nu_2\delta$.

1. Cho $h = 1$. Hãy viết tổng thành tích của hai cosin.
2. Trong hai cosin, cái nào là sóng nhanh, và cái nào là sự dâng lên rồi lịm đi?
3. Hãy chứng tỏ rằng tổng dâng trở lại sau $1/|\tilde\nu_2 - \tilde\nu_1|$, chứ không phải sau hai lần quãng ấy.
4. Bây giờ cho $h$ nhỏ hơn 1. Lúc mạnh nhất tổng cao bao nhiêu, và lúc yếu nhất cao bao nhiêu?
5. Có người đưa cho bạn một tổng có độ cao lên xuống giữa 1,4 và 0,6, và từ lần dâng này đến lần dâng sau là 50 µm. Bạn nói được gì về hai vạch? Điều gì bạn *không* nói được?
:::

::: exercise exr:ift-why-it-works {level=3 kind=derivation}
Vì sao câu hỏi "có bao nhiêu phần của bạn ở trong này?" cho kết quả 0 với một sóng không có ở đó? Lấy $N$ vị trí, đánh số $j = 0$ đến $N-1$, và các sóng $c_k(j) = \cos(2\pi k j/N)$ với số vòng $k$ là số nguyên.

1. Hãy chứng tỏ rằng tổng của $c_k(j)$ trên mọi vị trí bằng 0, nếu $k$ khác 0 và không phải là bội của $N$. (Được phép vẽ hình với các mũi tên.)
2. Viết tích $c_k(j)\,c_m(j)$ thành tổng của hai sóng.
3. Từ đó suy ra gì về tổng các tích nếu $k$ và $m$ khác nhau? Và nếu chúng bằng nhau? Cho $k$ và $m$ nằm giữa 1 và $N/2 - 1$.
4. Kiểm tra kết quả của bạn với các dải số của @fig:ift-strips.
5. Nếu một sóng đi 2,5 vòng trên $N$ vị trí thì hỏng ở đâu? Điều này liên quan gì đến các chân của một vạch?
:::

::: exercise exr:ift-a-grating-instead {level=3 kind=estimation}
Một máy có hai tấm gương đo một chất khí từ 4000 đến $\qty{400}{cm^-1}$ với chi tiết 0,5, trong một phút. Nhiễu là của đầu dò.

1. Phổ có bao nhiêu chỗ?
2. Có người dựng một máy có cách tử và khe, với cùng đầu dò ấy. Muốn có cùng mức nhiễu thì máy ấy mất bao lâu, nếu các gương làm việc tốt đến mức tối đa? Còn nếu so với máy đơn giản của @eq:ift-gain-simple thì bao lâu?
3. Cái khe hẹp cũng cho ít ánh sáng đi qua hơn cái lỗ tròn của máy kia. Điều này làm câu trả lời của bạn thay đổi theo chiều nào?
4. Bây giờ đầu dò tốt đến mức chỉ còn lại cơn mưa photon. Ngọn đèn chiếu đều mọi chỗ, và khi ấy máy gương đơn giản chỉ tốt bằng một nửa cái khe. Bây giờ cách tử cần bao lâu?
5. Những máy có một dãy một nghìn đầu dò nhỏ đặt sau một cách tử (@sec:ift-pays) nhìn một nghìn chỗ cùng một lúc. Vậy trong vùng nhìn thấy, các gương còn lại lợi thế nào?
:::

::: exercise exr:ift-weigh-with-errors {level=3 kind=data}
Trong @ex:ift-area-weighs ta tìm được 14,4 mg. Ta biết con số này rõ đến đâu? Mỗi diện tích đúng đến 1,0 phần trăm. Khối lượng của chất chuẩn là $10{,}00 \pm 0{,}05$ mg. Các khối lượng mol không có sai số nào đáng kể.

1. Tính sai số của kết quả. Phần nào góp nhiều nhất?
2. Bạn đo các diện tích bốn lần rồi lấy trung bình. Bây giờ sai số là bao nhiêu?
3. Về sau có người phát hiện ra rằng cứ 12 giây lại có một cú đẩy. $T_1$ của mẫu là 4 s, còn của chất chuẩn là 1,5 s. Khối lượng đúng là bao nhiêu?
4. Sai lệch này có nằm trong sai số của bạn ở câu 1 không? Đo lặp có làm lộ ra nó không?
5. Chất chuẩn chưa khô. Nó còn giữ 2 phần trăm nước. Kết quả sai theo chiều nào?
:::

::: exercise exr:ift-best-wait {level=3 kind=derivation}
Bạn có một giờ với nam châm, và bạn đi tìm một vạch yếu. Bạn có thể đẩy nhiều lần và mỗi lần được ít, hoặc đẩy ít lần và mỗi lần được nhiều. Tín hiệu của một cú đẩy là $1 - e^{-t/T_1}$ sau khi chờ một thời gian $t$. Nhiễu của trung bình giảm theo căn bậc hai của số cú đẩy.

1. Hãy chứng tỏ rằng sau một giờ, tỉ số tín hiệu trên nhiễu tỉ lệ với $(1 - e^{-x})/\sqrt{x}$, trong đó $x = t/T_1$.
2. Với $x$ nào thì nó lớn nhất? Bạn sẽ được một phương trình phải giải bằng cách thử dần.
3. Sau thời gian chờ ấy, bao nhiêu phần của tín hiệu đã về?
4. So với khi chờ $5\,T_1$. Chờ ngắn thì tốt hơn bao nhiêu lần?
5. Khi nào bạn vẫn chọn chờ lâu?
:::

::: exercise exr:ift-two-whistles {level=3 kind=context views=true}
Hai người huýt sáo, cả hai gần cùng một nốt. Một chiếc điện thoại vẽ âm thanh trong hai giây. Nó dâng lên rồi lịm đi năm lần. (Hãy nghĩ trên giấy. Không ai phải huýt sáo.)

1. Hai nốt cách nhau bao nhiêu dao động trong một giây?
2. Vẽ ba hình: âm thanh theo thời gian, phổ, và hai mũi tên quay với tốc độ khác nhau. Trong cả ba hình, hãy đánh dấu chỗ bạn thấy khoảng cách giữa hai nốt.
3. Từ sự dâng lên rồi lịm đi, bạn có biết được ai huýt nốt cao hơn không?
4. Điện thoại phải nghe ít nhất bao lâu thì mới cho thấy hai vạch?
5. Một trong hai người ngừng lại lấy hơi sau 0,1 giây. Vạch của người ấy thay đổi ra sao?
6. Hãy đặt các từ *gương*, *hiệu đường đi*, *số sóng* và *tia laser đỏ* vào đúng chỗ của chúng trong câu chuyện này. Trong điện thoại, cái gì đóng vai tia laser đỏ?
:::

::: exercise exr:ift-a-planet {level=3 kind=context}
Một con tàu vũ trụ bay quanh một hành tinh. Trên tàu có một máy với hai tấm gương. Máy không có đèn. Mặt đất ấm của hành tinh tự phát sáng, và phía trên mặt đất là một chất khí lạnh. (Mọi con số ở đây đều do chúng tôi đặt ra.)

1. Hiệu đường đi lên đến 0,4 cm. Các vạch của chất khí cách nhau $\qty{1.6}{cm^-1}$. Có thấy được từng vạch riêng không?
2. Ở chỗ của chất khí có một khoảng trống trong phổ. Hãy giải thích.
3. Phía trên một vùng nào đó, khoảng trống biến thành một ngọn đồi. Ở dưới kia hoặc ở trên kia, điều gì đã thay đổi?
4. Trên mặt đất, bạn sẽ đo một chùm sáng trống. Con tàu thì không thể cất hành tinh đi. Thay vào đó nó có thể nhìn cái gì? Hãy nghĩ ra hai thứ.
5. Ánh sáng thì yếu, và đầu dò hồng ngoại có nhiễu riêng của nó. Vì sao ở đây một tấm gương chạy là ý hay hơn một cái khe?
6. Trong một chuyến bay mười năm, một bộ phận nhỏ chuyển động là một rủi ro. Bạn sẽ hỏi những người dựng máy điều gì?
:::
