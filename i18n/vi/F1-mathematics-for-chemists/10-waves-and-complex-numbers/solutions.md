---
title: Lời giải
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/solutions.md
source_hash: 6c1a19d8
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:a-tone
1. Các đỉnh sóng cách nhau 2,5 ms, nên tần số là $1/\qty{0.0025}{s} = \qty{400}{Hz}$. Cũng có một đỉnh ở $1{,}5 - 2{,}5 = \qty{-1.0}{ms}$. Từ lúc đó nốt đã đi được $400 \times 0{,}0010 = 0{,}40$ lần dao động, nên pha là $2\pi \times 0{,}40 = 2{,}51$, hay 144°.
2. Chỉ khi hai nốt cùng nhịp thì mới được 7 mV. Nếu ngược nhau, chúng cho 1 mV. Với mọi độ lệch pha khác, biên độ nằm giữa 1 mV và 7 mV.
3. Phách là $3/\qty{2}{s} = \qty{1.5}{Hz}$, nên hai tần số khác nhau 1,5 Hz. Phách không cho biết dây nào cao hơn, và cũng không cho biết chúng cao bao nhiêu.
4. Trong 0,10 s, mỗi vạch đi nhanh hơn vạch kề bên trọn một lần dao động. Trong một giây là 10 lần, nên các vạch cách nhau 10 Hz.
:::

::: answer chk:a-number-that-turns
1. $\mathrm{i}\,(1 - 2\,\mathrm{i}) = \mathrm{i} + 2 = 2 + \mathrm{i}$. Mũi tên thứ nhất chỉ xuống bên phải, mũi tên thứ hai đi thêm một phần tư vòng, ngược chiều kim đồng hồ. Nhân thêm một lần nữa thì được $-1 + 2\,\mathrm{i}$. Đó là mũi tên thứ nhất sau nửa vòng, hay $-1$ lần nó.
2. Các độ dài nhân với nhau, các góc cộng lại. Tích có độ dài 6 và góc $\pi/4 + \pi/2 = 3\pi/4$, hay 135°.
3. Lại là $s_0$. Ba mũi tên dài như thế, mỗi mũi tên cách mũi tên kế bên 120°, tạo thành một tam giác khép kín, nên tổng của chúng bằng không. Vì vậy hai trong số chúng cộng lại thành mũi tên thứ ba quay ngược lại, và nó có cùng độ dài. Tổng đi trước sóng thứ nhất 60°.
4. $+300$ Hz và $-300$ Hz. Thiếu cái bóng thứ hai, mà chỉ nó mới phân biệt được hai nốt ấy.
:::

::: answer chk:a-sum-of-tones
1. Nốt 250 Hz dao động năm lần trong một chu kì của sóng vuông, nên biên độ của nó là $4/(5\pi) = 0{,}255$ lần 1 mV, tức là 0,255 mV. Ở 100 Hz, nốt sẽ dao động hai lần trong một chu kì. Các chỗ chẵn để trống, nên không có nốt ấy.
2. Không. Với người chạy này cả hai mũi tên vẫn quay, với $-1{,}5$ Hz và $+0{,}5$ Hz. Trong 1 s, chúng không quay được trọn số vòng, nên các trung bình của chúng không bằng không. Với một bản ghi 2 s, chúng quay 3 vòng và 1 vòng, và trung bình bằng không.
3. Hai mũi tên nằm lệch một góc $\theta$ về hai phía của trục ngang. Các bóng đứng của chúng triệt tiêu, còn các bóng ngang cộng lại thành $2\cos\theta$. Vậy tín hiệu là $2\,\mathrm{e}^{\mathrm{i}2\pi\cdot 100\,t} + 2\,\mathrm{e}^{-\mathrm{i}2\pi\cdot 100\,t}$, và cái sàng tìm thấy biên độ 2 ở $+100$ Hz và biên độ 2 ở $-100$ Hz. Chỉ với một cái bóng, nó không thể quyết định mũi tên đã quay chiều nào.
4. Mỗi trung bình tăng gấp đôi, nên mọi biên độ tăng gấp đôi. Các pha giữ nguyên.
:::

::: answer chk:from-hum-to-spectrum
1. $\tau = 1/(\pi \times \qty{1.6}{Hz}) = \qty{0.20}{s}$.
2. Hằng số thời gian còn một nửa. Độ cao $s_0\tau$ còn một nửa, bề rộng $1/(\pi\tau)$ tăng gấp đôi, còn diện tích $s_0/2$ giữ nguyên.
3. Không cần đo lại. Pha bị sai 180°. Cô nhân cả phổ với $\mathrm{e}^{-\mathrm{i}\pi} = -1$, và các vạch chỉ lên trên.
4. Với một nguyên tử hydrogen, hợp chất thứ nhất có diện tích $6{,}0/3 = 2{,}0$, hợp chất thứ hai có 1,0. Trong ống, cứ một phân tử của hợp chất thứ hai thì có hai phân tử của hợp chất thứ nhất.
5. Tính bằng ppm thì không có gì thay đổi: $3{,}645 - 1{,}175 = 2{,}470$. Bây giờ một ppm là 800 Hz, nên hai nhóm cách nhau $2{,}470 \times 800 = 1976$ Hz, xa gấp đôi so với ở 400 MHz.
:::

::: answer chk:points-in-time
1. Một vòng là 1000 Hz, và cửa sổ đi từ $-500$ đến $+500$ Hz. Nốt 300 Hz hiện ra đúng chỗ của nó, nốt 700 Hz ở $700 - 1000 = \qty{-300}{Hz}$, và nốt 1200 Hz ở 200 Hz.
2. Cái bóng thứ nhất không cho thấy dấu, nên vạch ấy là $+300$ hoặc $-300$ Hz. Hai chỗ là 300 Hz và $-300 + 1000 = \qty{700}{Hz}$. Cao hơn 1000 Hz thì có 1300 Hz, 1700 Hz và cứ thế.
3. Khoảng $1/\qty{0.5}{Hz} = \qty{2}{s}$. Nhưng với $\tau = \qty{0.3}{s}$, mỗi vạch rộng $1/(\pi \times \qty{0.3}{s}) = \qty{1.1}{Hz}$, và hai vạch nhoè thành một. Sau 2 s thì tiếng ngân đã tắt từ lâu, nên một bản ghi dài hơn không giúp được.
4. Đọc nhiều gấp đôi trong cùng thời gian làm cửa sổ rộng gấp đôi. Các vạch vẫn sắc nét như cũ. Ghi lâu gấp đôi với cùng $\Delta t$ thì cửa sổ giữ nguyên, và các tần số nằm gần nhau hơn một nửa. Các vạch sắc nét hơn, chừng nào tiếng ngân vẫn còn.
:::

## Bài tập

::: answer exr:wav-read-tone
1,5 mV, 0,40 ms, 2500 Hz. Pha là −45°, hay −0,785.
:::

::: solution exr:wav-read-tone
Các đỉnh sóng đứng ở 0,05, 0,45 và 0,85 ms, nên chu kì là 0,40 ms và tần số là $1/\qty{0.00040}{s} = \qty{2500}{Hz}$. Đỉnh đầu tiên đến 0,05 ms *sau* lúc đầu. Đó là một phần tám chu kì, nên nốt đi trễ 45°, và $\varphi = -45^\circ = -\pi/4$. Thử lại: $1{,}5 \times \cos(-45^\circ) = \qty{1.06}{mV}$. Đường cong bắt đầu ở khoảng 1,05 mV.
:::

::: answer exr:wav-i-three-times
$-1 + 2\,\mathrm{i}$, rồi $-2 - \mathrm{i}$, rồi $1 - 2\,\mathrm{i}$. Cả ba lần gộp lại là một phép nhân với $-\mathrm{i}$.
:::

::: solution exr:wav-i-three-times
Mỗi bước là một phần tư vòng ngược chiều kim đồng hồ, và độ dài $\sqrt5$ giữ nguyên. Sau hai bước, mũi tên chỉ về phía ngược lại, $-(2 + \mathrm{i})$. Ba phần tư vòng ngược chiều kim đồng hồ dừng ở cùng một chỗ với một phần tư vòng cùng chiều, và đó là $-\mathrm{i}$. Bằng số: $\mathrm{i}\cdot\mathrm{i}\cdot\mathrm{i} = -1\cdot\mathrm{i} = -\mathrm{i}$. Và vì $\mathrm{i}\cdot(-\mathrm{i}) = 1$, số $-\mathrm{i}$ chính là số huỷ bỏ một phép nhân với $\mathrm{i}$. $1/\mathrm{i}$ có nghĩa là như vậy.
:::

::: answer exr:wav-four-arrows
1,41 mV ở −45°. Sóng thứ năm cần 1,41 mV ở 135°.
:::

::: solution exr:wav-four-arrows
A là $2$, B là $2\,\mathrm{i}$, C là $-1$ và D là $-3\,\mathrm{i}$. Cộng các phần thực, $2 - 1 = 1$, và các phần ảo, $2 - 3 = -1$. Tổng $1 - \mathrm{i}$ có độ dài $\sqrt2 = 1{,}41$ và chỉ xuống bên phải, ở −45°. Muốn im lặng, mũi tên thứ năm phải dẫn trở về số không. Nó là $-1 + \mathrm{i}$, dài bằng tổng và quay đi nửa vòng: 135°.
:::

::: answer exr:wav-match
A là 2, B là 3 và C là 1. Cuộn dây im lặng sau 1/8 s.
:::

::: solution exr:wav-match
A dao động mười lần trong một giây, và độ cao của nó giảm đều đặn. Vậy đó là một nốt 10 Hz kéo dài lâu, với một vạch hẹp. B nhanh hơn và tắt sau vài lần dao động. Cái gì ngắn thì rộng, nên nó là phổ 3. C to lên mỗi 0,25 s một lần, nên nó chứa hai nốt cách nhau 4 Hz. Trong phổ 1, các vạch đứng ở 10 và 14 Hz.

Lúc đầu cả hai mũi tên của C chỉ sang phải. Trong 1/8 s, mũi tên chậm quay 1,25 vòng và chỉ lên trên, còn mũi tên nhanh quay 1,75 vòng và chỉ xuống dưới. Tổng bằng không. Một nửa số hạt nhân triệt tiêu nửa kia. Sau 1/4 s, chúng đã quay 2,5 và 3,5 vòng. Cả hai chỉ sang trái, và tiếng ngân lại to, với cái bóng thứ nhất ở một điểm thấp. Trong suốt thời gian ấy phổ không đổi. Nó thuộc về cả bản ghi chứ không thuộc về một thời điểm.
:::

::: answer exr:wav-ppm-hz
0,0177 ppm và 0,0089 ppm. Trong cả hai trường hợp nhóm rộng 21,3 Hz, tức là 0,053 ppm và 0,027 ppm.
:::

::: solution exr:wav-ppm-hz
Một ppm là 400,13 Hz ở máy thứ nhất và 800 Hz ở máy thứ hai. Vậy 7,1 Hz là $7{,}1/400{,}13 = 0{,}0177$ ppm và $7{,}1/800 = 0{,}0089$ ppm. Bốn vạch có ba bước, và $3 \times 7{,}1 = \qty{21.3}{Hz}$. Chỗ của một nhóm tính bằng hertz tăng theo độ mạnh của nam châm, nên ppm là đơn vị giữ nguyên. Bước thì đến từ các nam châm nhỏ ở bên cạnh. Độ mạnh của chúng không phụ thuộc vào nam châm lớn, nên ở đây hertz giữ nguyên. Trong nam châm mạnh hơn, các nhóm hẹp hơn so với khoảng cách giữa chúng, và ít nhóm chồng lên nhau hơn.
:::

::: answer exr:wav-co2-bend
20,0 THz và 50,0 fs. Một lần dao động 10 fs ứng với 3336 cm⁻¹.
:::

::: solution exr:wav-co2-bend
Như trong @ex:wav-co2, $\nu = \const[4]{c} \times \qty{6.67e4}{1/m} = \qty{2.00e13}{Hz}$, và $1/\nu = \qty{5.00e-14}{s}$. Dao động uốn chậm hơn dao động kéo dãn ở 2349 cm⁻¹ khoảng ba lần rưỡi. Với một lần dao động \qty{1.0e-14}{s}, tần số là \qty{1.0e14}{Hz}. Chia cho $\const[4]{c}$, bạn được \qty{3.336e5}{1/m}, tức là 3336 sóng trong một xentimét.
:::

::: answer exr:wav-end-of-hum
Còn lại 0,7 phần trăm của lúc đầu. Sau 2,5 s gần như chỉ có nhiễu. Ở 0,5 s tiếng ngân còn 37 phần trăm, và chỗ cắt làm các vạch rộng ra.
:::

::: solution exr:wav-end-of-hum
Sau 2,5 s đã qua năm hằng số thời gian, và $\mathrm{e}^{-5} = 0{,}0067$. Các lần đọc từ 2,5 đến 3,4 s là hơn một phần tư bản ghi. Chúng mang theo một phần tư số lần đọc nhiễu và gần như không có gì của tiếng ngân. Không có chúng, các vạch giữ nguyên hình dạng và đứng trên một nền yên hơn. Sau 0,5 s mới qua một hằng số thời gian. Ai dừng ở đó thì bỏ đi hơn một phần ba tiếng ngân. Vạch thấp hơn và rộng hơn, và cái mép tạo ra gợn sóng cho nó (@fig:wav-cut-off).
:::

::: answer exr:wav-forks
Hai biên độ là 3 và 2, theo đơn vị của hình. Hai âm thoa khác nhau 2,5 Hz. Cái thứ hai trước kia có 442,5 Hz và bây giờ có 442,0 Hz.
:::

::: solution exr:wav-forks
Cùng nhịp thì các biên độ cộng thành 5, ngược nhau thì chúng còn 1. Vậy chúng là $(5 + 1)/2 = 3$ và $(5 - 1)/2 = 2$. Từ lúc to này đến lúc to sau mất 0,4 s, nên phách là 2,5 Hz. Âm thoa thứ hai có 442,5 Hz hoặc 437,5 Hz, và hình vẽ không nói được là bên nào. Đất sét thì nói được. Nó làm âm thoa chậm đi, và phách cũng chậm đi, còn 2,0 Hz. Vậy âm thoa thứ hai đã lại gần 440 Hz hơn, nên trước đó nó phải cao hơn. Nếu đi từ phía thấp hơn, nó đã rời xa ra, và phách đã nhanh lên.
:::

::: answer exr:wav-width-back
1. 0,64 s và 0,0012 ppm. 2. Sau 1,9 s. 3. 16 Hz. Sự tách đã mất.
:::

::: solution exr:wav-width-back
1. Theo @eq:wav-width, $\tau = 1/(\pi \times \qty{0.50}{Hz}) = \qty{0.64}{s}$. Bề rộng là $0{,}50/400{,}13 = 0{,}0012$ ppm.
2. $\mathrm{e}^{-t/\tau} = 0{,}05$ cho $t = 3{,}0\,\tau = \qty{1.9}{s}$.
3. $1/(\pi \times \qty{0.020}{s}) = \qty{15.9}{Hz}$. Mỗi vạch rộng hơn hai lần bước 7,1 Hz, và cả nhóm là một cái bướu. Sự tách vẫn còn trong các phân tử. Nhưng tiếng ngân đã hết trước khi hai vạch kề nhau kịp trở lại cùng nhịp, và việc ấy phải mất 0,141 s.
:::

::: answer exr:wav-outside
1. Ở −1808 Hz. Nhà hoá học đọc 0,18 ppm, còn đúng là 12,20 ppm. 2. Nó quay 225° ngược chiều kim đồng hồ, và trông như 135° cùng chiều kim đồng hồ. 3. Nhiều nhất là 166 µs.
:::

::: solution exr:wav-outside
1. Một vòng của cái vòng là 4808 Hz. Nốt nằm ngoài cửa sổ, vì cửa sổ hết ở 2404 Hz, và nó hiện ra thấp hơn một vòng, ở $3000 - 4808 = \qty{-1808}{Hz}$. Tính bằng ppm thì đó là $4{,}700 - 1808/400{,}13 = 0{,}18$. Chỗ thật là $4{,}700 + 3000/400{,}13 = 12{,}20$.
2. Trong 208,0 µs, mũi tên đi được $3000 \times 0{,}0002080 = 0{,}624$ vòng, tức là 225°. Ba lần đọc đầu nằm ở 0°, 225° và 450°, mà 450° cũng là 90°. Giữa hai lần đọc, hạt nhân đã đi hơn nửa vòng. Cái bảng chỉ cho thấy các điểm cuối. Đường ngắn hơn đến cùng những điểm cuối ấy là mỗi lần 135° cùng chiều kim đồng hồ, và phép tính chọn đường này: $0{,}624 - 1 = -0{,}376$ vòng trong 208,0 µs là −1808 Hz.
3. Cửa sổ phải với tới 3000 Hz, nên $1/(2\,\Delta t) \geq \qty{3000}{Hz}$ và $\Delta t \leq \qty{166.7}{µs}$. Một thời gian dài nhất thì làm tròn xuống: nhiều nhất là 166 µs. Một cách khác là chọn tần số cố định gần vạch hơn.
:::

::: answer exr:wav-upside-down
Người mới học đọc một pha sai như một sự thật về chất. A cần thừa số $-1$, B cần $-\mathrm{i}$ và C cần $\mathrm{i}$.
:::

::: solution exr:wav-upside-down
Cả ba là cùng một vạch, nhân với $\mathrm{e}^{\mathrm{i}\varphi}$. Ở A, pha là 180°, nên nửa vòng sửa được nó. B và C trông như phần ảo trong @fig:wav-real-and-imaginary, nên pha của chúng là một phần tư vòng, về phía này hoặc phía kia. Theo @eq:wav-two-parts, vạch có thừa số $\mathrm{i}$ là
$$ \mathrm{i}\,\frac{s_0\tau\,(1 - \mathrm{i}x)}{1 + x^2} = s_0\tau\,\frac{x + \mathrm{i}}{1 + x^2}. $$
Phần thực của nó âm ở bên trái và dương ở bên phải, như ở B. Vậy B có pha $+90^\circ$, và thừa số $-\mathrm{i}$ quay nó trở lại. C có pha $-90^\circ$ và cần $\mathrm{i}$. Không vạch nào trong ba vạch đã dời chỗ. Ở B và C, chỗ của vạch là nơi đường cong đi qua số không, không phải nơi nó cao nhất.
:::

::: answer exr:wav-triangle
1. Độ dốc là $+4$ rồi $-4$, nên nó là bốn lần sóng vuông. 2. $-\frac{8}{\pi^2}\bigl(\cos 2\pi t + \frac{1}{9}\cos 6\pi t + \frac{1}{25}\cos 10\pi t + \dots\bigr)$, với $t$ tính bằng giây. 3. 0,933. 4. Sóng tam giác không có bước nhảy.
:::

::: solution exr:wav-triangle
1. Sóng tam giác lên 2 đơn vị trong nửa giây. Độ dốc của nó là $+4$ ở nửa đầu và $-4$ ở nửa sau, tính bằng 1/s. Đó là sóng vuông nhân 4.
2. Nốt $n$ của sóng vuông là $\frac{4}{n\pi}\sin(2\pi n t)$ với $n$ lẻ. Độ dốc của sóng tam giác có $\frac{16}{n\pi}\sin(2\pi n t)$. Bây giờ hãy đi ngược từ độ dốc. Độ dốc của $\cos(2\pi n t)$ là $-2\pi n\sin(2\pi n t)$, nên nốt trong sóng tam giác là $\frac{16}{n\pi} \cdot \frac{-1}{2\pi n}\cos(2\pi n t) = -\frac{8}{\pi^2 n^2}\cos(2\pi n t)$. Không có hằng số nào, vì trung bình của sóng tam giác bằng không. Ba biên độ đầu là 0,811, 0,090 và 0,032.
3. Đỉnh nằm ở $t = \qty{0.5}{s}$. Ở đó mọi cosin là $-1$, và tổng là $0{,}811 + 0{,}090 + 0{,}032 = 0{,}933$. Độ cao thật là 1.
4. Các biên độ của sóng vuông giảm như $1/n$, của sóng tam giác như $1/n^2$. Một bước nhảy cần các nốt nhanh, vì nốt chậm không thể lên nhanh đến thế. Sóng tam giác chỉ có một chỗ gãy, và một chỗ gãy cần các nốt nhanh ít hơn nhiều.
:::

::: answer exr:wav-tenth
Phải ghi 10 s, và $\tau$ ít nhất 3,2 s. Khoảng cách là 0,00025 ppm. Từ trường phải thay đổi ít hơn thế, dưới 2,5 phần trong mười nghìn triệu phần.
:::

::: solution exr:wav-tenth
Hai nốt phải trở lại cùng nhịp một lần, và việc ấy mất $1/\qty{0.10}{Hz} = \qty{10}{s}$. Một vạch 0,10 Hz cần $\tau = 1/(\pi \times \qty{0.10}{Hz}) = \qty{3.2}{s}$. Đó là một đòi hỏi còn nhẹ, vì khi hai vạch rộng bằng khoảng cách của chúng thì giữa chúng bạn chỉ thấy một chỗ trũng nông. Tính bằng ppm, khoảng cách là $0{,}10/400{,}13 = 0{,}00025$. Tần số của một hạt nhân đi theo từ trường. Nếu trong lúc ghi từ trường thay đổi 2,5 phần trong mười nghìn triệu phần, cả hai vạch dời đi trọn khoảng cách giữa chúng, và chúng nhoè thành một.
:::

::: answer exr:wav-cos-square
Nhiệt mạnh lên 100 lần trong một giây. Trung bình của nó là một nửa giá trị cao nhất.
:::

::: solution exr:wav-cos-square
Các mũi tên $\mathrm{e}^{\mathrm{i}\theta}$ và $\mathrm{e}^{-\mathrm{i}\theta}$ có cùng cái bóng thứ nhất, còn các bóng thứ hai của chúng triệt tiêu. Vậy $\cos\theta = \frac{1}{2}(\mathrm{e}^{\mathrm{i}\theta} + \mathrm{e}^{-\mathrm{i}\theta})$. Bình phương của nó là
$$ \tfrac{1}{4}\left(\mathrm{e}^{2\mathrm{i}\theta} + 2 + \mathrm{e}^{-2\mathrm{i}\theta}\right) = \tfrac{1}{2} + \tfrac{1}{2}\cos 2\theta. $$
Số 2 ở giữa đến từ hai tích trong đó một mũi tên quay mũi tên kia trở lại 1. Với dòng điện, $\theta = 2\pi \times \qty{50}{Hz} \times t$, nên bình phương dao động với 100 Hz quanh giá trị một nửa. Dòng điện chạy chiều nào thì dây cũng nóng lên. Trung bình của cosin với $2\theta$ bằng không, và còn lại một nửa.
:::

::: answer exr:wav-pascal
2. Các vạch ở $-10{,}65$, $-3{,}55$, $+3{,}55$ và $+10{,}65$ Hz tính từ điểm giữa, với các diện tích 1 : 3 : 3 : 1. 3. Sau 0,070 s. 4. Bảy vạch, 1 : 6 : 15 : 20 : 15 : 6 : 1. 5. Bốn vạch ở đúng bốn chỗ ấy, nhưng với diện tích bằng nhau.
:::

::: hint exr:wav-pascal
Một nửa số hạt nhân có nốt $\nu_0 + J/2$ và một nửa có $\nu_0 - J/2$. Đưa thừa số $\mathrm{e}^{\mathrm{i}2\pi\nu_0 t}$ ra ngoài tổng. Với câu 2, hãy viết $a$ cho $\mathrm{e}^{\mathrm{i}\pi J t}$ và $b$ cho $\mathrm{e}^{-\mathrm{i}\pi J t}$, và nhớ rằng $ab = 1$.
:::

:::: solution exr:wav-pascal
1. Trung bình của hai nốt là $\mathrm{e}^{\mathrm{i}2\pi\nu_0 t} \cdot \frac{1}{2}(\mathrm{e}^{\mathrm{i}\pi J t} + \mathrm{e}^{-\mathrm{i}\pi J t}) = \mathrm{e}^{\mathrm{i}2\pi\nu_0 t}\cos(\pi J t)$.
2. Mỗi hạt nhân bên cạnh thêm một lần cùng thừa số ấy. Với các chữ của phần gợi ý, $\frac{1}{8}(a + b)^3 = \frac{1}{8}(a^3 + 3a^2b + 3ab^2 + b^3)$. Mũi tên $a^3$ quay với $3J/2$, $a^2b = a$ quay với $J/2$, và hai mũi tên kia quay theo chiều ngược lại. Vậy có bốn nốt, cách nhau một bước $J$, với các trọng số 1, 3, 3, 1 chia cho 8. @fig:wav-ans-pascal làm đúng việc ấy bằng bút chì: mỗi hạt nhân bên cạnh tách mỗi vạch thành hai nửa, và ở đâu hai nửa gặp nhau thì chúng cộng lại.
3. Cosin bằng không khi $\pi J t = \pi/2$, tức là ở $t = 1/(2J) = \qty{0.070}{s}$. Đó là chỗ thắt đầu tiên của chuỗi hạt cườm. Lúc to tiếp theo là ở $1/J$.
4. $(a + b)^6$ có các trọng số 1, 6, 15, 20, 15, 6, 1, cộng lại là 64. Mỗi vạch ngoài cùng chỉ có 1/64 diện tích, và trong một phổ nhiều nhiễu bạn có thể bỏ sót chúng.
5. Bước lớn đặt các vạch ở $-7{,}1$ và $+7{,}1$ Hz. Bước nhỏ tách mỗi vạch thêm $\pm 3{,}55$ Hz. Các vạch ở $-10{,}65$, $-3{,}55$, $3{,}55$ và $10{,}65$ Hz, và mỗi vạch có một phần tư diện tích. Các chỗ này là các chỗ của câu 2. Chỉ có diện tích phân biệt được hai nhóm.

::: figure fig:wav-ans-pascal {fig=f1-10-ans-pascal width=0.85}
Các vạch tách một lần cho mỗi hạt nhân bên cạnh. Các con số là diện tích, tính theo diện tích nhỏ nhất của hàng.
:::
::::

::: answer exr:wav-cut
1. $s_0(1 - \mathrm{e}^{-qt_\mathrm{r}})/q$ với $q = 1/\tau + \mathrm{i}2\pi(\nu - \nu_0)$. 2. Theo thừa số $1 - \mathrm{e}^{-t_\mathrm{r}/\tau}$, bằng 0,63 khi $t_\mathrm{r} = \tau$. 3. Cái bướu của một nốt đều, với số không đầu tiên ở $1/t_\mathrm{r}$. 4. Cái mép còn 14 phần trăm của $s_0$ thay vì 37. Vạch sẽ rộng 1,3 Hz thay vì 0,64.
:::

::: hint exr:wav-cut
Công thức có độ dốc $\mathrm{e}^{-qt}$ là $-\mathrm{e}^{-qt}/q$. Hãy lấy nó ở hai đầu. Với câu 4, hai hàm mũ nhập thành một, và các nhịp độ cộng lại: $1/\tau + 1/\tau_2$.
:::

::: solution exr:wav-cut
1. Tích phân từ 0 đến $t_\mathrm{r}$ của $s_0\,\mathrm{e}^{-qt}$ là $s_0(1 - \mathrm{e}^{-qt_\mathrm{r}})/q$. Phần thứ nhất là vạch của cả tiếng ngân. Phần thứ hai là những gì mà đoạn cuối bị thiếu đáng ra mang đến.
2. Tại $\nu = \nu_0$ thì $q = 1/\tau$, và độ cao là $s_0\tau(1 - \mathrm{e}^{-t_\mathrm{r}/\tau})$. Với $t_\mathrm{r} = \tau$, đó là 63 phần trăm của $s_0\tau$, như trong hình. Thừa số $\mathrm{e}^{-qt_\mathrm{r}}$ chứa một mũi tên quay, $\mathrm{e}^{-\mathrm{i}2\pi(\nu - \nu_0)t_\mathrm{r}}$. Cứ mỗi bước $1/t_\mathrm{r}$ trên trục, nó quay một vòng, và điều đó tạo ra các gợn sóng.
3. Khi nốt không tắt, $q$ là $\mathrm{i}2\pi(\nu - \nu_0)$, và $S = s_0(1 - \mathrm{e}^{-\mathrm{i}2\pi(\nu - \nu_0)t_\mathrm{r}})/(\mathrm{i}2\pi(\nu - \nu_0))$. Đây lại là @eq:wav-mean, nhân với $t_\mathrm{r}$. Nó bằng không khi mũi tên đã quay trọn một vòng, ở $\nu - \nu_0 = 1/t_\mathrm{r}$.
4. Hai hàm mũ nhập thành một với $\tau' = 0{,}25$ s. Cái mép có độ cao $\mathrm{e}^{-2} = 0{,}14$, và các gợn sóng gần như biến mất. Gợn sâu nhất giảm từ 5 phần trăm độ cao của vạch xuống 0,5 phần trăm. Cái giá phải trả: vạch của cả tiếng ngân có bề rộng $1/(\pi\tau') = \qty{1.27}{Hz}$, gấp đôi trước, và nó thấp hơn. Từ một bản ghi quá ngắn, bạn không thể có cả hai, vạch hẹp và không gợn sóng.
:::

::: answer exr:wav-pulse
1. 48 lần dao động. 2. Khoảng 10 THz, hay 330 cm⁻¹, hay 13 nm. 3. Khoảng 2350 cm⁻¹, đúng là số sóng của dao động ấy.
:::

::: hint exr:wav-pulse
Tần số của ánh sáng là $\const[4]{c}$ chia cho bước sóng. Một thay đổi nhỏ của tần số, so với tần số, lớn bằng thay đổi của bước sóng, so với bước sóng.
:::

::: solution exr:wav-pulse
1. Tần số là $\const[4]{c}/\qty{620}{nm} = \qty{484}{THz}$. Trong 100 fs, đó là 48 lần dao động.
2. $1/\qty{100}{fs} = \qty{1.0e13}{Hz}$, hay 10 THz. Chia cho $\const[4]{c}$ thì được \qty{3.3e4}{1/m}, hay 330 cm⁻¹. So với 484 THz đó là 2,1 phần trăm, và 2,1 phần trăm của 620 nm là 13 nm. Đây là một ước lượng. Con số chính xác phụ thuộc vào hình dạng của chớp sáng. Một chớp ngắn như thế không thể có một màu thuần, và không laser nào tốt hơn thay đổi được điều đó.
3. $1/\qty{14.2}{fs} = \qty{70.4}{THz}$, và đó là 2349 cm⁻¹. Phải như vậy thôi. Một chớp dài bằng một lần dao động có bề rộng là một chia cho thời gian của lần dao động ấy, mà một chia cho thời gian ấy chính là tần số của dao động. Muốn thấy các nguyên tử chuyển động *khi nào*, bạn phải dùng ánh sáng trải rộng trên khoảng bằng ấy hertz như tần số của dao động. Cũng quy tắc này đã không cho ta thấy bảy vạch trong một phần mười giây.
:::

::: answer exr:wav-same-size
Cả hai là 12,7. Tích của hai nốt khác nhau có trung bình bằng không trên cả bản ghi, nên bình phương của các nốt cộng lại mà không thừa gì.
:::

::: hint exr:wav-same-size
Với câu 2, hãy đặt mũi tên thứ nhất nằm trên trục ngang. Trong câu 3, góc giữa hai mũi tên tăng với một nhịp đều. Trong bản ghi, góc ấy quay bao nhiêu vòng?
:::

::: solution exr:wav-same-size
1. Bình phương của các độ dài là 25,0, 21,3, 12,8, 4,4, 1,0, 4,4, 12,5 và 20,2. Tổng của chúng là 101,6 và trung bình là 12,7. Bình phương của các trung bình: $2{,}01^2 + 2{,}94^2 = 4{,}04 + 8{,}64 = 12{,}68$. Sáu cái còn lại cộng vào tất cả 0,01.
2. Mũi tên thứ nhất là $(a; 0)$ và mũi tên thứ hai là $(b\cos\alpha; b\sin\alpha)$. Bình phương của tổng là $(a + b\cos\alpha)^2 + b^2\sin^2\alpha = a^2 + 2ab\cos\alpha + b^2$, vì $\cos^2\alpha + \sin^2\alpha = 1$.
3. Trong bản ghi, góc giữa hai mũi tên quay trọn một số vòng, và số vòng ấy khác không. Vậy trung bình của $\cos\alpha$ trên bản ghi bằng không, và còn lại $a^2 + b^2$. Phách làm tín hiệu lúc to lúc nhỏ, nhưng tính trung bình thì nó không thêm gì và không bớt gì.
4. Bình phương của một tổng $N$ mũi tên gồm $N$ bình phương và một số hạng $2ab\cos\alpha$ cho mỗi cặp. Mỗi bản ghi có $N$ lần đọc là một tổng của $N$ nốt trong @eq:wav-sum, tất cả đều quay trọn các vòng, nên mỗi số hạng của một cặp có trung bình bằng không. Trung bình của bình phương các lần đọc là tổng bình phương của $N$ biên độ. Vậy trên đường đến phổ, độ mạnh của tín hiệu không mất đi chút nào. Trong tiếng ngân và trong các vạch, bạn tìm thấy cùng một tổng số, chỉ là sắp xếp theo cách khác.
:::
