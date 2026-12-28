---
title: "title: Câu trả lời và lời giải"
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/solutions.md
source_hash: 17f6b3aa
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ift-half
1. Hiệu đường đi luôn bằng hai lần quãng đi của gương: 4, 8 và 12 µm.
2. Với sóng 8 µm, đó là một nửa, một, và một rưỡi bước sóng. Vậy là tối, sáng và tối.
3. Với 16 µm, đó là một phần tư, một nửa và ba phần tư: sáng một nửa, tối, sáng một nửa. Cả ba đều thay đổi.
4. Chậm một phần tư bước sóng là hiệu đường đi 2 µm. Gương đã đi 1 µm.
:::

::: answer chk:ift-which
1. A đi với 2, B đi với 3 và C đi với 1. B không bao giờ dâng lên rồi lịm đi, nên nó có một vạch. Ở A, cứ 50 µm lại một lần dâng, vậy hai vạch của nó cách nhau $\qty{200}{cm^-1}$. Ở C các lần dâng cách nhau xa hơn, vậy hai vạch của nó gần nhau hơn.
2. Khoảng cách giữa hai lần dâng bằng một chia cho khoảng cách giữa hai vạch.
3. Hai vạch của C cách nhau $\qty{40}{cm^-1}$. Tổng lại đầy ở $1/40$ cm, tức 250 µm.
4. Vẫn là một sóng đều, không dâng lên rồi lịm đi, nhưng có số vòng gấp đôi.
:::

::: answer chk:ift-far
1. 10, 1 và $\qty{0.1}{cm^-1}$.
2. A là đủ. Các dải rộng gấp đôi chi tiết mịn nhất của nó.
3. C.
4. Gương đi 5 cm, và tia laser đỏ cho 157 980 vạch.
5. C mất nhiều thời gian hơn cho một lượt quét. Trong giao thoa đồ, những dải rộng 20 đã lịm đi từ lâu trước khi gương đến cuối đường, và những gì đọc được sau đó chỉ là nhiễu. Hơn nữa C to hơn và đắt hơn. Máy phải hợp với câu hỏi.
:::

::: answer chk:ift-raman
1. *Dòng 1:* Raman. Nước lấy đi gần hết ánh sáng hồng ngoại, còn trong ánh sáng Raman thì nó yếu. *Dòng 2:* hồng ngoại. Chất khí có một dải mạnh ở đó, và vài trăm phân tử trong một triệu thì quá loãng cho ánh sáng Raman. *Dòng 3:* Raman. Ánh sáng nhìn thấy đi qua thuỷ tinh, còn ánh sáng hồng ngoại loại này thì không.
2. Muối ăn có các ion và không có phân tử nào với một liên kết dao động. Trong vùng thường đo, cả hai máy đều không nói gì.
3. Thuỷ tinh nâu lấy ánh sáng xanh lục, và nó có thể phát huỳnh quang. Ánh huỳnh quang ấy che mất các vạch yếu.
:::

::: answer chk:ift-hurried
1. P. Sau mười giây nó đã về 99 %, vậy $T_1$ của nó khoảng 2 giây. Q sau mười giây mới về 63 %, vậy $T_1$ của nó là 10 giây.
2. $0{,}63 : 0{,}99$, vậy Q so với P là khoảng 0,64 thay cho 1.
3. Nhiễu nhỏ hơn, điều đó đúng. Tỉ số vẫn là 0,64. Một sai số giống nhau ở mọi lượt quét không mất đi khi đo lặp.
4. Năm lần $T_1$ dài hơn, tức là 50 giây.
:::

## Gợi ý

::: hint exr:ift-derive-the-swell
$\cos a + \cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$. Với câu 4, hãy nhìn những chỗ hai sóng đúng nhịp và những chỗ chúng ngược nhau.
:::

::: hint exr:ift-why-it-works
Với mỗi vị trí, vẽ một mũi tên dài 1, mỗi mũi tên quay thêm góc $2\pi k/N$ so với mũi tên trước. Đặt chúng nối đuôi nhau. Sau $N$ mũi tên thì bạn đến đâu?
:::

::: hint exr:ift-a-grating-instead
Tỉ số tín hiệu trên nhiễu được lợi $G$ lần thì thời gian được lợi $G^2$ lần.
:::

::: hint exr:ift-weigh-with-errors
Sai số tương đối của các thừa số được cộng dưới dạng bình phương. Với câu 3, hãy tính xem sau 12 giây mỗi vạch đã về được bao nhiêu phần.
:::

::: hint exr:ift-best-wait
Trong một giờ có chỗ cho bao nhiêu cú đẩy? Để có giá trị lớn nhất, hãy cho đạo hàm bằng 0. Bạn được $e^x = 1 + 2x$. Thử 1, rồi 1,5, rồi ở giữa hai số ấy.
:::

::: hint exr:ift-two-whistles
Hãy nhìn @eq:ift-swell và đọc là "giây" ở chỗ nó viết "xentimét".
:::

::: hint exr:ift-a-planet
Một chất khí lấy ánh sáng ở một chỗ thì cũng phát sáng ở chính chỗ ấy, mạnh đến đâu tuỳ nó ấm đến đâu. Mặt đất và chất khí, bên nào ấm hơn?
:::

## Những bước đầu tiên

::: answer exr:ift-half-a-line
Hiệu đường đi 2 cm, gương đi 1 cm, 31 596 vạch, khoảng 6 giây.
:::

::: solution exr:ift-half-a-line
1. $1/\qty{0.5}{cm^-1} = \qty{2}{cm}$ (@law:ift-path-and-detail).
2. Một nửa quãng ấy, 1 cm, vì ánh sáng đi cả lượt đi lẫn lượt về.
3. $2 \times 15\,798 = 31\,596$.
4. $31\,596/5000 = 6{,}3$ giây.
:::

::: answer exr:ift-two-readings
$\qty{2}{cm^-1}$; 7899 vạch; tới $\qty{7899}{cm^-1}$.
:::

::: solution exr:ift-two-readings
1. Hiệu đường đi là 5 mm, tức 0,5 cm. Chi tiết mịn nhất là $1/0{,}5 = \qty{2}{cm^-1}$.
2. $0{,}5 \times 15\,798 = 7899$.
3. Mỗi xentimét có 15 798 số đọc, và mỗi sóng cần hai. Vậy nhiều nhất là 7899 sóng trong một xentimét.
4. Các số đọc phải dày gấp đôi: hai số cho mỗi sóng của tia laser, chẳng hạn ở mỗi chỗ mà ánh sáng của nó đi qua mức giữa, lúc đang lên và lúc đang xuống. Khi ấy giới hạn là 15 798. (Đầu dò, ngọn đèn và tấm tách chùm cũng phải làm việc được ở 9000, và đó là câu hỏi cho người dựng máy.)
:::

::: answer exr:ift-three-languages
Một vạch hẹp; cứ 200 µm lại dâng một lần; một cú vọt rồi gần như không còn gì; một dãy vạch cách đều nhau $\qty{4}{cm^-1}$.
:::

::: solution exr:ift-three-languages
| Tổng trên đầu dò | Phổ | Bằng lời |
| --- | --- | --- |
| một sóng cao đều cho đến hết | một vạch hẹp | một màu, như của tia laser |
| một sóng cứ 200 µm lại dâng một lần, và ở giữa thì lịm hẳn | hai vạch bằng nhau, cách nhau $\qty{50}{cm^-1}$ | hai màu |
| một cú vọt ở vạch 0, rồi gần như không còn gì | một ngọn đồi rộng | một ngọn đèn nóng với đủ mọi màu |
| một cú vọt ở vạch 0, và ở 2,5 mm một cú vọt thứ hai nhỏ hơn | nhiều vạch, mỗi vạch cách vạch sau $\qty{4}{cm^-1}$ | một đám đông có các tốc độ hơn kém nhau những bước đều |

Dòng thứ hai: $1/50$ cm là 0,02 cm, tức 200 µm. Dòng cuối: 2,5 mm là 0,25 cm, và $1/0{,}25 = 4$. Nếu mọi khoảng cách đều bằng nhau thì ở quãng ấy, mỗi sóng đã hơn sóng bên cạnh đúng một vòng, và tất cả lại đúng nhịp. Các vạch của một phân tử khí nhỏ trông như thế đấy.
:::

::: answer exr:ift-where-is-the-line
532 nm không thay đổi. Hai vạch kia đều cách nó khoảng $\qty{992}{cm^-1}$. Với 785 nm thì vạch đứng ở 851,3 nm.
:::

::: solution exr:ift-where-is-the-line
1. Vạch cao, ở 532 nm.
2. Tính bằng số sóng trên một xentimét: $10^7/532 = 18\,797$, $10^7/561{,}6 = 17\,806$ và $10^7/505{,}3 = 19\,790$. Các khoảng cách là 991 và 993. Hai vạch là cùng một dao động, khoảng 992, và chữ số cuối bị mất vì các bước sóng chỉ có một chữ số thập phân.
3. Ở phía bước sóng dài, phân tử lúc đầu đứng yên và đã giữ lại một phần năng lượng. Ở phía bước sóng ngắn, nó đã dao động sẵn và đã cho phần ấy đi. Ở nhiệt độ phòng, chỉ khoảng một trong 120 phân tử dao động như thế (@sec:ift-pays).
4. $10^7/785 = 12\,739$. Trừ 992 còn 11 747, tức là 851,3 nm.

::: figure fig:ift-answer-shift {fig=a3-07-answer-raman-shift width=1}
Dùng cho @exr:ift-where-is-the-line. Tính bằng nanômét thì hai mũi tên dài khác nhau. Chúng thay cho cùng một năng lượng.
:::
:::

## Hai ý cùng lúc

::: answer exr:ift-one-gas-two-instruments
13 vạch, cách nhau 4. Các chi tiết là 10 và $\qty{0.5}{cm^-1}$. 0,25 cm là đủ, và cú vọt thứ hai đứng ở đó.
:::

::: solution exr:ift-one-gas-two-instruments
1. 13 vạch, từ 2101 đến 2149, mỗi vạch cách vạch sau $\qty{4}{cm^-1}$.
2. $1/0{,}1 = 10$ và $1/2 = \qty{0.5}{cm^-1}$. Với chi tiết 10, các vạch cách nhau 4 nhập vào nhau. Với 0,5, vạch nào đứng riêng vạch nấy.
3. $1/4 = \qty{0.25}{cm}$.
4. Ở 0,25 cm, vì ở đó mỗi sóng vượt trước sóng bên cạnh trọn một vòng. A đã dừng ở 0,1 cm. Tin tức rằng có các vạch khi ấy còn chưa đến.
5. "Với chi tiết $\qty{10}{cm^-1}$, chất khí cho thấy một dải rộng. Trong đó có các vạch hay không thì máy này không nói được." Đừng hỏi một cái máy về những thứ nằm quá đầu đường ray của nó.
:::

::: answer exr:ift-comes-and-goes
Hơi nước trong không khí của hộp. Chùm sáng trống sẽ phân xử.
:::

::: solution exr:ift-comes-and-goes
1. Hơi nước, ở gần 1595 và ở giữa 3650 và 3760, với nhiều vạch về cả hai phía (@sec:ift-air). Nó không ở trong tấm phim mà ở trong không khí giữa các gương và quanh mẫu.
2. Phổ là một bản ghi chia cho một bản ghi khác. Nếu trong lần đo trống có *nhiều* hơi nước trong không khí hơn so với lần đo có tấm phim thì phép chia cho ra quá nhiều ánh sáng ở những chỗ này.
3. Đo chùm sáng trống hai lần, cách nhau mười phút, rồi lấy lần này chia cho lần kia. Nếu các vạch hiện ra ở đó thì tấm phim chẳng liên quan gì. Rồi đóng hộp, chờ cho đến khi không khí trong hộp lần nào cũng như nhau, hoặc cho khí khô thổi qua.
4. Với chi tiết 16 chẳng hạn, các vạch hẹp nhoè vào nhau thành một nền thấp, còn tấm phim mất ít. Nhưng chúng không mất đi. Chúng chỉ bị nhoè, và vẫn làm thay đổi diện tích. Cách ấy trung thực nếu bản báo cáo nói rõ: "chi tiết $\qty{16}{cm^-1}$, chưa loại hơi nước". Loại hơi nước đi thì có ích hơn.
:::

::: answer exr:ift-yellow-plastic
2,5 và 3,5 sau một giây. Vậy 16 giây với màu xanh lục và 8 giây với 785 nm.
:::

::: solution exr:ift-yellow-plastic
1. Xanh lục: $160/\sqrt{160 + 4000} = 2{,}48$. Hồng ngoại gần: $34/\sqrt{34 + 59} = 3{,}53$.
2. Tỉ số tăng theo căn bậc hai của thời gian. $(10/2{,}48)^2 = 16{,}2$ giây, và $(10/3{,}53)^2 = 8{,}0$ giây.
3. Với năm mẫu mỗi tuần thì mỗi tuần tiết kiệm được 40 giây. Không ai mua một laser vì chừng ấy. Với một nghìn mẫu mỗi ngày thì đó là hơn hai giờ mỗi ngày, và bây giờ mới đáng bàn. Nhưng hãy để ý một điều mà phép đếm không cho biết: vạch xanh lục ngồi trên một ánh huỳnh quang cao gấp 25 lần nó. Nếu ánh huỳnh quang ấy không trơn hoặc thay đổi theo thời gian thì nó gây hại nhiều hơn là chỉ với nhiễu của nó.
4. Phòng thí nghiệm để mẫu trong ánh sáng xanh lục vài phút trước khi đo, ở trong máy và nắp đóng kín. Có những ánh huỳnh quang yếu đi nhờ cách ấy. Hoặc họ lấy một chỗ khác trên mẫu, vì ánh huỳnh quang hay đến từ chất bẩn chứ không phải từ chất dẻo. Cả hai cách chỉ tốn thời gian.
:::

::: answer exr:ift-which-box
Các vạch của tia laser; một số đọc hỏng; thời gian chờ; ánh huỳnh quang.
:::

::: solution exr:ift-which-box
1. Sai lệch tăng theo số sóng: 3 ở 3000 và 1 ở 1000 đều là một phần nghìn. Vậy chính thang đo sai, mà thang đo là từ các vạch của tia laser đỏ (@sec:ift-laser-ruler). Phép thử: một chất khí có vạch ở vị trí đã biết, chẳng hạn carbon dioxide trong không khí.
2. Một số đọc duy nhất trong giao thoa đồ bị sai, có lẽ vì một tia lửa trên đường điện (@mis:ift-bad-spectrum). Một sóng đều trong phổ là một điểm trong tổng. Phép thử: nhìn chính giao thoa đồ, hoặc đo lại. Khi ấy sóng sẽ hết, hoặc có khoảng cách khác. (Nếu nó vẫn y như cũ thì hãy hỏi mẫu: ánh sáng chạy qua chạy lại trong một tấm phim mỏng có hai mặt song song cũng tạo ra những sóng đều.)
3. $T_1$ của vạch này dài, và các cú đẩy đến quá sớm (@sec:ift-wait). Phép thử đã có sẵn: chờ một phút thì nó đúng.
4. Thuỷ tinh lấy ánh sáng và phát huỳnh quang (@sec:ift-glow). Phép thử: vẫn cái lọ ấy nhưng không có giọt. Nếu cái dốc vẫn ở đó thì nó không phải là của giọt.
:::

## Cho một buổi tối

::: answer exr:ift-derive-the-swell
$S = 2\cos\big(2\pi\bar\nu\delta\big)\cos\big(\pi\Delta\tilde\nu\,\delta\big)$, với trung bình $\bar\nu$ và khoảng cách $\Delta\tilde\nu$. Độ cao lên xuống giữa $1 + h$ và $1 - h$.
:::

::: solution exr:ift-derive-the-swell
1. Với $a = 2\pi\tilde\nu_1\delta$ và $b = 2\pi\tilde\nu_2\delta$, gợi ý cho ta

$$S = 2\cos\Big(2\pi\,\frac{\tilde\nu_1 + \tilde\nu_2}{2}\,\delta\Big)\cos\Big(2\pi\,\frac{\tilde\nu_2 - \tilde\nu_1}{2}\,\delta\Big).$$

2. Cosin thứ nhất có trung bình của hai số sóng. Đó là sóng nhanh. Cosin thứ hai chậm, và đó là sự dâng lên rồi lịm đi.
3. Cosin chậm cần quãng $2/|\tilde\nu_2 - \tilde\nu_1|$ cho trọn một vòng. Nhưng *độ cao* của sóng nhanh là độ lớn của nó, không kể dấu. Ở nửa vòng, cosin chậm bằng $-1$, và tổng mạnh y như khi nó bằng $+1$. Vậy tổng dâng trở lại sau một nửa quãng ấy, $1/|\tilde\nu_2 - \tilde\nu_1|$.
4. Khi đúng nhịp, các độ cao cộng lại thành $1 + h$. Khi ngược nhau, chúng còn lại $1 - h$. Chỉ hai vạch bằng nhau mới xuống đến 0.
5. $1 + h = 1{,}4$ và $1 - h = 0{,}6$. Vậy vạch cao hơn có 1,0 và vạch thấp hơn có 0,4, và chúng cách nhau $1/\qty{0.005}{cm} = \qty{200}{cm^-1}$. Sự dâng lên rồi lịm đi không nói hai vạch đứng ở đâu. (Muốn biết thì phải đếm sóng nhanh.) Và chỉ từ đó thôi, bạn không biết được vạch yếu hơn ở bên trái hay bên phải.
:::

::: answer exr:ift-why-it-works
Tổng các tích bằng 0 khi $k \ne m$ và bằng $N/2$ khi $k = m$.
:::

::: solution exr:ift-why-it-works
1. Cho mỗi vị trí một mũi tên dài 1 với góc $2\pi kj/N$. Cosin là phần của mũi tên dọc theo trục. Từ mũi tên này đến mũi tên sau, góc quay luôn như nhau, $2\pi k/N$, và sau $N$ mũi tên, cả góc quay là $2\pi k$, tức là $k$ vòng. Đặt nối đuôi nhau, chúng tạo thành một hình khép kín có các cạnh bằng nhau và các góc bằng nhau. Bạn kết thúc ở chỗ đã bắt đầu. Tổng bằng 0, và phần của nó dọc theo trục cũng thế. (Nếu $k$ bằng 0 hoặc là bội của $N$ thì mọi mũi tên cùng một hướng và tổng bằng $N$.)
2. $c_k c_m = \frac12\cos\big(2\pi(k+m)j/N\big) + \frac12\cos\big(2\pi(k-m)j/N\big)$.
3. Với $k \ne m$, cả $k + m$ và $k - m$ đều là số nguyên, khác 0, và có độ lớn nhỏ hơn $N$. Theo câu 1, cả hai tổng bằng 0. Với $k = m$, cosin thứ hai bằng 1 ở mọi vị trí, và tổng là $N/2$. Vì thế bài thực hành chia cho 12 chứ không chia cho 24.
4. Các dải số có $N = 24$. Với các con số đã làm tròn, sóng 1 với chính nó cho 12,56 thay cho 12, sóng 2 cho 12,48, sóng 3 cho 11,88, và hai sóng khác nhau bất kì cho đúng 0. Một con số và con số mang dấu ngược lại của nó được làm tròn như nhau, nên phần làm tròn mất đi.
5. Các mũi tên đi hai vòng rưỡi và không về lại chỗ xuất phát. Tổng với một sóng bên cạnh không còn bằng 0. Vậy một sóng như thế để lại một ít trong *mọi* câu trả lời, nhiều ở hai sóng gần nhất và ít hơn ở xa. Đó là các chân. Trong máy, một sóng không biết đường ray dài bao nhiêu, nên hầu như không bao giờ nó đi được một số vòng nguyên.
:::

::: answer exr:ift-a-grating-instead
7200 chỗ. Ở mức tối đa, năm ngày so với một phút, và 15 giờ nếu so với máy đơn giản. Khi chỉ có cơn mưa photon thì 15 giây.
:::

::: solution exr:ift-a-grating-instead
1. $3600/0{,}5 = 7200$.
2. Ở mức tối đa, tỉ số tín hiệu trên nhiễu được lợi $\sqrt{7200}$ lần, vậy thời gian được lợi 7200 lần: 7200 phút, tức năm ngày. Máy đơn giản được lợi $7200/8 = 900$ lần về thời gian: 900 phút, tức 15 giờ.
3. Cách tử còn cần lâu hơn nữa. Ít ánh sáng hơn với cùng nhiễu của đầu dò thì bị tính hai lần, vì thời gian đi theo bình phương.
4. Bây giờ cái khe tốt gấp đôi, nên nó cần một phần tư thời gian: 15 giây. Vẫn hai máy ấy, vẫn chất khí ấy, mà câu trả lời đi từ năm ngày xuống 15 giây. Tất cả tuỳ vào nhiễu đến từ đâu.
5. Thang đo tinh nhờ tia laser, cái lỗ tròn thay cho khe, và hiệu đường đi dài cho những vạch nằm sát nhau. "Tất cả cùng một lúc" không còn trong danh sách này, vì dãy đầu dò cũng làm được điều đó.
:::

::: answer exr:ift-weigh-with-errors
$14{,}4 \pm 0{,}2$ mg. Khối lượng đúng là 15,1 mg.
:::

::: solution exr:ift-weigh-with-errors
1. Ba sai số tương đối là 1,0; 1,0 và 0,5 %. $\sqrt{1{,}0^2 + 1{,}0^2 + 0{,}5^2} = 1{,}5$ %, tức là 0,2 mg. Hai diện tích góp nhiều nhất. Phần của cái cân gần như không đáng kể.
2. Bây giờ mỗi diện tích đúng đến 0,5 %. $\sqrt{0{,}5^2 + 0{,}5^2 + 0{,}5^2} = 0{,}87$ %, tức 0,12 mg.
3. Sau 12 giây, mẫu đã về được $1 - e^{-3} = 95{,}0$ %. Chất chuẩn đã về được $1 - e^{-8} = 99{,}97$ %. Vậy tỉ số các diện tích đã nhỏ đi, với hệ số 0,9505, và khối lượng là $14{,}4/0{,}9505 = \qty{15.1}{mg}$.
4. Không. Nó là 0,7 mg, hơn ba lần sai số của câu 1. Đo lặp thì cứ cho 14,4 hết lần này đến lần khác, với một sai số ngày càng nhỏ ở bên cạnh. Một thanh sai số cho biết các con số run bao nhiêu. Nó không cho biết chúng đúng đến đâu.
5. Trong ống chỉ có 9,8 mg chất chuẩn, mà ta đã viết 10,0. Vậy mọi kết quả đều *cao* hơn mức đúng 2 %.
:::

::: answer exr:ift-best-wait
$x = 1{,}26$, với 71,5 % đã về. Chờ ngắn tốt hơn 1,44 lần so với chờ năm lần $T_1$.
:::

::: solution exr:ift-best-wait
1. Trong một giờ có chỗ cho $n = \qty{3600}{s}/t$ cú đẩy. Trung bình của $n$ lượt quét có nhiễu nhỏ đi $\sqrt n$ lần. Vậy tỉ số đi theo $(1 - e^{-t/T_1})\sqrt{n}$, và $\sqrt n$ đi theo $1/\sqrt t$. Với $x = t/T_1$, đó là $(1 - e^{-x})/\sqrt x$ nhân với những con số không tuỳ vào $x$.
2. Đạo hàm bằng 0 khi $2x\,e^{-x} = 1 - e^{-x}$, và điều này cũng là $e^x = 1 + 2x$. Tại 1: 2,72 so với 3. Tại 1,5: 4,48 so với 4. Tại 1,25: 3,490 so với 3,500. Tại 1,26: 3,525 so với 3,520. Vậy $x = 1{,}256$.
3. $1 - e^{-1{,}256} = 71{,}5$ %.
4. Tại 1,256 hàm số bằng 0,638, và tại 5 nó bằng $0{,}993/2{,}236 = 0{,}444$. Tỉ số là 1,44. Tính ra thời gian thì đó là hệ số hai.
5. Khi *diện tích* phải đúng. Với thời gian chờ ngắn, mỗi vạch thiếu một phần riêng, và phần ấy tuỳ vào $T_1$ của nó. Tìm ra một vạch và dùng nó để cân là hai việc, và hai việc cần hai thời gian chờ khác nhau.
:::

::: answer exr:ift-two-whistles
Cách nhau 2,5 dao động trong một giây. Điện thoại phải nghe ít nhất 0,4 giây.
:::

::: solution exr:ift-two-whistles
1. Năm lần dâng trong hai giây là 2,5 lần trong một giây. Vậy hai nốt cách nhau 2,5 dao động trong một giây.
2. Âm thanh theo thời gian: khoảng cách nằm ở *thời gian* từ lần dâng này đến lần dâng sau, 0,4 s. Phổ: đó là khoảng cách giữa hai vạch, 2,5. Các mũi tên: cứ 0,4 giây một mũi tên lại vượt mũi tên kia, và khi chúng cùng hướng thì tiếng to.
3. Không. Sự dâng lên rồi lịm đi chỉ chứa khoảng cách. Một trong hai người có thể đổi nốt của mình một chút. Nếu tiếng dâng nhanh hơn khi người ấy lên cao thì nốt của người ấy là nốt cao hơn.
4. Một chia cho 2,5, vậy 0,4 giây.
5. Một âm thanh dài 0,1 giây cho một vạch rộng khoảng 10 dao động trong một giây. Nó phủ lên vạch kia.
6. *Hiệu đường đi* là thời gian, *số sóng* là số dao động trong một giây, và tấm *gương* chuyển động là thời gian đang trôi. *Tia laser đỏ*, vốn cho biết khi nào phải đọc, là đồng hồ của điện thoại. Nếu đồng hồ chạy hơi nhanh thì mọi nốt đều sai đi cùng một tỉ phần, như ở câu 1 của @exr:ift-which-box.
:::

::: answer exr:ift-a-planet
Chi tiết mịn nhất là $\qty{2.5}{cm^-1}$, nên các vạch nhập vào nhau. Một khoảng trống nói rằng chất khí lạnh hơn mặt đất, còn một ngọn đồi nói rằng nó ấm hơn.
:::

::: solution exr:ift-a-planet
1. Không. $1/0{,}4 = 2{,}5$, và con số này lớn hơn 1,6. Ta thấy một dải rộng.
2. Ở chỗ này, chất khí lấy ánh sáng của mặt đất. Chính nó cũng phát sáng ở đó, nhưng nó lạnh, nên trả lại ít hơn phần đã lấy.
3. Bây giờ chất khí cho nhiều hơn lấy. Nó ấm hơn những gì ở bên dưới. Hoặc mặt đất ở đó lạnh hơn, chẳng hạn vào ban đêm hay trên băng, hoặc có một lớp không khí ấm nằm phía trên mặt đất. Một phổ thì không nói được là trường hợp nào.
4. Nó có thể quay một tấm gương nhỏ và nhìn vào bầu trời trống, nơi gần như không có ánh sáng. Và nó có thể mang theo một tấm đen có nhiệt kế ở trong; ánh sáng của tấm ấy tính được từ độ ấm của nó. Với hai điểm này ta có số 0 và có thang đo.
5. Có ánh sáng hay không thì nhiễu vẫn ở đó, nên đo mọi chỗ cùng một lúc thì được lợi (@eq:ift-gain). Và một cái lỗ tròn cho ánh sáng yếu ấy vào nhiều hơn một cái khe.
6. Ví dụ: Trên tàu có cái thứ hai không? Nếu gương dừng ở giữa đường thì phổ sẽ ra sao? Ở đây, làm sao chúng tôi biết được là nó chạy không đều? Câu cuối có một câu trả lời mà bạn đã biết: các vạch của một tia laser.
:::
