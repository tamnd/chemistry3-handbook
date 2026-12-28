---
title: Bài tập
source: content/M3-materials-chemistry/06-conductors-and-gaps/exercises.md
source_hash: 4c9b45c1
translator: agent:vi-2026-12
reviewed_by: ""
---
Hãy lấy $E = 1239{,}84/\lambda$ với electronvôn và nanômét, và $k_\mathrm{B}T/e = 0{,}02585$ V ở 300 K. Silicon có $4{,}99 \times 10^{22}$ nguyên tử trong một xentimét khối, và $n_\mathrm{i} = 10^{10}\ \mathrm{cm}^{-3}$. Những chiếc đèn và phép đo không ghi nguồn là do chúng tôi nghĩ ra cho trang này. Mọi bài đều làm trên giấy. Không ai nhìn gần vào một chiếc đèn sáng, và không ai mở chiếc đèn nào ra.

## Những bước đầu tiên

::: exercise exr:jnc-green-photon {level=1 kind=computation}
Đèn xanh ở một ngã tư có bước sóng 525 nm.

1. Một photon có năng lượng bao nhiêu, tính bằng eV và bằng jun?
2. Với một mol photon thì đó là bao nhiêu kJ?
3. Trong một jun của ánh sáng này có bao nhiêu photon?
4. Nếu lấy photon 623 nm thì một jun cần nhiều photon hơn hay ít hơn?
:::

::: exercise exr:jnc-boron-in-a-chip {level=1 kind=estimation}
Một con chip silicon rộng 1 cm, dài 1 cm và dày 0,5 mm. Nó có $10^{15}$ nguyên tử boron trong mỗi xentimét khối.

1. Hãy đoán trước: lượng boron trong con chip là một micrôgam, một nanôgam hay ít hơn?
2. Trong đó có bao nhiêu nguyên tử boron, và chúng nặng bao nhiêu?
3. Đó là bao nhiêu phần của số nguyên tử?
4. Con chip có loại hạt tải điện nào, và có bao nhiêu hạt?
:::

::: exercise exr:jnc-four-in-order {level=1 kind=context views=true}
Bốn chiếc đèn có vỏ trong suốt. Ánh sáng của chúng là lục, hồng ngoại, tím và cam.

1. Hãy xếp chúng theo điện áp lúc bắt đầu sáng, thấp nhất đứng trước.
2. Vẽ vùng cấm của mỗi đèn bằng hai đường kẻ cách nhau đúng khoảng, trên cùng một thang.
3. Đánh dấu bốn màu trên một bản chép của @fig:jnc-colour-energy. Màu nào không có trên dải?
4. Ánh sáng của đèn tím là 405 nm. Bạn dự đoán nó bắt đầu sáng ở điện áp nào?
:::

::: exercise exr:jnc-a-little-less {level=1 kind=computation}
Một lớp tiếp giáp lí tưởng dẫn 10 mA ở 300 K. Bây giờ điện áp giảm đi 120 mV.

1. Dòng điện bây giờ lớn bao nhiêu?
2. Đó là bao nhiêu bước 59,5 mV?
3. Một chiếc đèn thật có số 2 ở dưới điện áp, $\mathrm{e}^{eU/2k_\mathrm{B}T}$. Sau khi điện áp giảm như thế, dòng điện của nó lớn bao nhiêu?
4. Một bạn vặn điện áp của đèn xuống 4 phần trăm, từ 3,00 còn 2,88 V, và nghĩ ánh sáng sẽ yếu đi 4 phần trăm. Bạn nói gì?
:::

## Hai ý cùng một lúc

::: exercise exr:jnc-unknown-lamp {level=2 kind=data views=true}
Một chiếc đèn có vỏ trong sáng mạnh nhất ở 590 nm. Đây là bảng của nó.

| Điện áp / V | Dòng điện / mA |
| ---: | ---: |
| 1,80 | 0,1 |
| 1,90 | 0,8 |
| 2,00 | 3,0 |
| 2,05 | 4,5 |
| 2,10 | 6,0 |
| 2,15 | 7,5 |

1. Vẽ dòng điện theo điện áp. Phần nào của đường cong là thẳng?
2. Kéo phần thẳng lùi về chỗ dòng điện bằng 0. Bạn đọc được điện áp nào?
3. Tính vùng cấm từ màu.
4. Chiếc đèn này có hợp với @fig:jnc-line không? Khoảng lệch của nó lớn bao nhiêu?
5. Một người đọc khác nói: "Nó bắt đầu sáng ở 1,80 V, vì ở đó dòng điện đã khác 0." Nói thế có sai không?
:::

::: exercise exr:jnc-remote-control {level=2 kind=context}
Một chi tiết có công việc. Chiếc đèn của bộ điều khiển từ xa gửi những chớp sáng ngắn đến ti vi. Không ai được nhìn thấy chúng, một viên pin 3 V phải đủ, và con mắt của ti vi là một mẩu silicon.

Bạn được chọn trong các tinh thể có những vùng cấm sau, đều là trực tiếp: 0,70; 1,42; 1,99 và 3,42 eV.

1. Viết ra chức năng, các điều kiện và mục đích.
2. Vùng cấm nào cho ánh sáng mà mắt không thấy? Hãy coi từ 400 đến 750 nm là nhìn thấy được.
3. Silicon với 1,12 eV lấy được những ánh sáng nào trong số ấy?
4. Hãy chọn, và nêu con số quyết định.
5. Vì sao viên pin cũng loại đi một trong những tinh thể kia?
:::

::: exercise exr:jnc-unequal-sides {level=2 kind=derivation}
Một lớp tiếp giáp trong silicon có $10^{18}$ chất cho trong mỗi xentimét khối ở bên trái và $10^{16}$ chất nhận ở bên phải.

1. Ở 300 K, bậc cao bao nhiêu? So với @ex:jnc-empty-zone.
2. Hai điện tích trong lớp nghèo lớn bằng nhau. Từ đó hãy chứng tỏ rằng $N_\mathrm{D}\,w_\mathrm{D} = N_\mathrm{A}\,w_\mathrm{A}$, trong đó $w_\mathrm{D}$ và $w_\mathrm{A}$ là bề rộng của hai phần.
3. Cả lớp nghèo rộng 330 nm. Mỗi phần rộng bao nhiêu?
4. Hãy nói bằng một câu: lớp nghèo nằm phần lớn ở bên nào của ranh giới?
:::

::: exercise exr:jnc-string-of-lamps {level=2 kind=computation}
Ba đèn xanh lam, mỗi chiếc 3,0 V ở 20 mA, mắc nối tiếp với một nguồn 12 V (@fig:jnc-problem-string). Một điện trở nhận phần còn lại.

::: figure fig:jnc-problem-string {fig=m3-06-problem-string-of-lamps width=1}
Ba chiếc đèn và một điện trở nối tiếp nhau. Cùng một dòng điện chạy qua tất cả.
:::

1. Còn lại bao nhiêu vôn cho điện trở, và nó phải có bao nhiêu ôm?
2. Bao nhiêu phần của năng lượng đi vào các đèn?
3. Trên đường qua cả dãy, một electron làm ra được nhiều nhất bao nhiêu photon?
4. Có người quay ngược chiếc đèn ở giữa. Chuyện gì xảy ra với hai chiếc kia?
5. Thêm chiếc đèn thứ tư thì dùng hết 12 V và không cần điện trở. Vì sao đó là một ý tồi?
:::

::: exercise exr:jnc-read-the-bands {level=2 kind=context views=true}
Hãy nhìn ba hình nhỏ trong @fig:jnc-bands.

1. Ở hình nào bậc cao nhất? Ở đó, phía nào của tinh thể nối với cực dương?
2. Ở hình thứ ba, electron đi về phía nào, và lỗ trống đi về phía nào?
3. Ở hình thứ ba, *dòng điện* đi về phía nào, theo quy tắc từ dương sang âm? Hai loại hạt tải điện có làm yếu nhau không?
4. Vẽ hình thứ tư: lớp tiếp giáp không có nguồn điện, dưới ánh sáng mạnh. Đánh dấu một cặp mà ánh sáng vừa làm ra, và vẽ mũi tên cho biết hai hạt đi đâu.
:::

::: exercise exr:jnc-because-brighter {level=2 kind=context}
Trong một cửa hàng, có người nói: "Đèn xanh lam cần nhiều điện áp hơn đèn đỏ vì nó sáng hơn." Câu này do chúng tôi nghĩ ra, và bạn có thể nghe thấy những câu tương tự.

1. Trong câu này, điều gì đúng?
2. Một đèn đỏ và một đèn xanh lam có cùng dòng điện, và ở mỗi đèn, cứ hai electron thì một electron cho ra một photon. Chiếc nào phát ra nhiều photon hơn? Chiếc nào phát ra nhiều năng lượng hơn, và gấp bao nhiêu lần?
3. Làm gì để một chiếc đèn sáng hơn mà không đổi màu?
4. Viết cho cửa hàng một câu tốt hơn, nhiều nhất hai mươi lăm từ.
:::

## Tự tìm đường

::: exercise exr:jnc-thinner {level=3 kind=derivation}
Vì sao lớp nghèo mỏng đi khi có nhiều nguyên tử lạ hơn? Hãy lấy $N$ nguyên tử lạ trong mỗi mét khối ở cả hai bên, và một lớp rộng $w$ có mép sắc, mỗi bên một nửa.

1. Ở một bên, dưới một mét vuông của ranh giới có bao nhiêu điện tích?
2. Điện trường ở ranh giới bằng điện tích ấy chia cho $\varepsilon_\mathrm{r}\varepsilon_0$. Nó giảm theo đường thẳng về 0 ở cả hai mép. Hãy vẽ nó.
3. Điện áp là diện tích nằm dưới hình bạn vẽ. Hãy chứng tỏ rằng $U_\mathrm{b} = eNw^2/(4\varepsilon_\mathrm{r}\varepsilon_0)$, rồi giải ra $w$.
4. Con số $N$ lớn lên một trăm lần. Bậc cũng cao lên một chút. Hãy tính bề rộng mới với $10^{19}$ thay cho $10^{17}$ trong một xentimét khối, và so nó với một phần mười.
5. Tính điện trường lớn nhất với $10^{17}$.
:::

::: exercise exr:jnc-white-lamp {level=3 kind=computation}
Trong một chiếc đèn trắng, con chip xanh lam 450 nm chạy ở 3,0 V. Trong 100 electron, 85 electron cho một photon ra khỏi con chip. Trong 100 photon như thế, 20 đi qua lớp bột, 75 được biến thành photon 560 nm, và 5 mất đi.

1. Bao nhiêu phần của điện năng thành ánh sáng xanh lam?
2. Bao nhiêu phần của năng lượng xanh lam ra khỏi lớp bột thành ánh sáng?
3. Cuối cùng, bao nhiêu phần của điện năng là ánh sáng trắng?
4. Hãy phân loại các mất mát: electron không cho photon, số vôn dư ra, bước đi từ xanh lam sang vàng, và photon mất trong lớp bột. Một lớp bột tốt hơn mà *cùng* màu thì bỏ đi được mất mát nào?
5. Một photon có thể làm ra *hai* photon vàng không? Khi ấy con chip cần bước sóng nào?
:::

::: exercise exr:jnc-slope-from-ten-points {level=3 kind=data views=true}
Người ta đo một chiếc đèn ở mức thấp hơn rất nhiều so với lúc sáng hết mức. Đây là mười điểm:

| Điện áp / V | Dòng điện / A | | Điện áp / V | Dòng điện / A |
| ---: | ---: | --- | ---: | ---: |
| 1,90 | $9{,}7 \times 10^{-7}$ | | 2,15 | $6{,}2 \times 10^{-4}$ |
| 1,95 | $3{,}7 \times 10^{-6}$ | | 2,20 | $2{,}0 \times 10^{-3}$ |
| 2,00 | $1{,}3 \times 10^{-5}$ | | 2,25 | $6{,}0 \times 10^{-3}$ |
| 2,05 | $4{,}6 \times 10^{-5}$ | | 2,30 | $1{,}4 \times 10^{-2}$ |
| 2,10 | $1{,}7 \times 10^{-4}$ | | 2,35 | $2{,}7 \times 10^{-2}$ |

1. Hãy vẽ các điểm sao cho một hàm mũ thành một đường thẳng.
2. Muốn dòng điện lớn gấp mười thì tốn bao nhiêu milivôn?
3. So nó với 59,5 mV. Con số nào từ 1 đến 2 phải đứng ở dưới điện áp?
4. Những điểm cuối rời khỏi đường thẳng. Phần nào của chiếc đèn làm chúng như vậy? Hãy ước lượng điện trở của phần ấy từ điểm cuối cùng.
:::

::: exercise exr:jnc-more-than-all {level=3 kind=context}
Bạn đọc thấy: "Chiếc đèn mới của chúng tôi cho 120 photon trên 100 electron." Câu này do chúng tôi nghĩ ra.

1. Vì sao một ranh giới duy nhất không làm được điều đó?
2. Hãy nghĩ đến một tinh thể có *hai* ranh giới, cái này nằm trên cái kia. Bây giờ câu ấy có thể đúng như thế nào? Điện áp thì sao?
3. Một chiếc đèn như thế có cho ra nhiều năng lượng ánh sáng hơn nguồn điện trả không? Hãy tính một ví dụ với photon 2,75 eV và 6,0 V.
4. Ở chỗ khác bạn đọc thấy: "120 phần trăm của điện năng thành ánh sáng, ở một dòng điện bé tí." Còn nguồn năng lượng nào khác có thể có ở đó? Bạn kiểm tra điều ấy ra sao?
5. Trước khi tin một trong hai câu, bạn sẽ hỏi câu gì?
:::

::: exercise exr:jnc-how-thin {level=3 kind=estimation}
Lớp phát sáng của một đèn xanh lam dày 3 nm, và con chip rộng 0,3 mm, dài 0,3 mm. Ô mạng của gallium nitride là một lăng trụ dẹt có cạnh 0,319 nm và chiều cao 0,519 nm. Nó chứa hai nguyên tử gallium, cái này ở trên cái kia.

1. Trong 3 nm có bao nhiêu lớp gallium?
2. Trong cả lớp phát sáng có bao nhiêu nguyên tử gallium? Đáy của ô mạng có diện tích $0{,}866\,a^2$, với $a$ là cạnh.
3. Đèn dẫn 20 mA. Mỗi giây có bao nhiêu electron rơi, tính cho mỗi nguyên tử gallium?
4. Một sợi tóc dày khoảng 0,07 mm. Bao nhiêu lớp phát sáng như thế xếp chồng lên nhau thì dày bằng một sợi tóc?
5. Câu trả lời ở phần 3 cho bạn biết gì về một chỗ hỏng duy nhất trong một nghìn chỗ?
:::
