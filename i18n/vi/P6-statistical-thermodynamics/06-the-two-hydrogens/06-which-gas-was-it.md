---
title: Đó là chất khí nào?
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/06-which-gas-was-it.md
source_hash: eb521793
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương này không có bài thực hành cho căn bếp của bạn. Hydrogen lạnh không phải thứ để trong nhà, và cuốn sách này không chỉ một bước nào với nó. Nhưng các điểm đo năm 1948 mở ra cho mọi người, và phổ cũng thế. Bạn có thể làm việc mà trước năm 1927 không ai làm được: tính nhiệt dung từ các mức, rồi nói trong bình là chất khí nào.

::: lab lab:oph-four-curves (Bốn đường cong và một chất khí) {kind=data data=P6/hydrogen-1948}

Tất cả công việc là làm với các con số. Bạn cần giấy kẻ ô và một máy tính bỏ túi. Các điểm dưới đây là số *đo*, của nhiều phòng thí nghiệm. Chúng tôi đọc chúng từ Hình 3 của bài báo [@woolley1948], rồi bớt đi $\tfrac52R$ cho chuyển động bay và cho áp suất không đổi. Còn lại là nhiệt dung của chuyển động quay, theo đơn vị $R$. Đây là 18 trong số 27 điểm, tất cả nằm giữa 60 và 232 K.

| $T$ (K) | nhiệt dung | $T$ (K) | nhiệt dung | $T$ (K) | nhiệt dung |
| ---: | ----: | ---: | ----: | ---: | ----: |
| 63 | 0,16 | 103 | 0,32 | 186 | 0,76 |
| 70 | 0,03 | 123 | 0,46 | 192 | 0,70 |
| 80 | 0,10 | 135 | 0,54 | 197 | 0,80 |
| 89 | 0,12 | 144 | 0,59 | 205 | 0,78 |
| 90 | 0,18 | 156 | 0,65 | 207 | 0,76 |
| 96 | 0,22 | 177 | 0,72 | 232 | 0,81 |

Do cách đọc của chúng tôi, một điểm có thể lệch 5 K so với chỗ của nó, và lệch hơn nữa do chính hình vẽ. Hãy nhìn điểm ở 63 K, bạn sẽ thấy một sai số như thế gây ra điều gì.

Dùng các nhiệt độ 100, 150 và 200 K, và $\theta_\mathrm{r} = 85{,}35$ K. Tính năng lượng theo đơn vị $k\theta_\mathrm{r}$. Khi đó chúng là 0, 6 và 20 trên cái thang chẵn, và 2, 12 và 30 trên cái thang lẻ.

1. *Đoán.* Có bốn chất khí để chọn: chỉ một loại phân tử với mọi mức; toàn para; hỗn hợp 1 : 3 giữ nguyên; hỗn hợp theo kịp. Bạn nghĩ khí nào sẽ khớp?
2. *Sáu số hạng.* Với mỗi nhiệt độ, tính các số hạng của $J$ = 0 đến 5, chưa kể trọng số của spin. Cộng các số hạng chẵn thành $q_\mathrm{even}$ và các số hạng lẻ thành $q_\mathrm{odd}$.
3. *Hai trung bình.* Với mỗi cái thang, tìm năng lượng trung bình $\langle\varepsilon\rangle$ và trung bình của bình phương năng lượng $\langle\varepsilon^2\rangle$. Nhiệt dung là
$$ \frac{C}{R} = \frac{\langle\varepsilon^2\rangle - \langle\varepsilon\rangle^2}{(kT)^2}. $$ {#eq:oph-spread}
(Đó là @exr:prt-spread.) Với đơn vị năng lượng của bạn, $kT$ là con số $T/\theta_\mathrm{r}$. Bạn đã có nhiệt dung của para và nhiệt dung của ortho.
4. *Chất khí thứ ba.* Lấy một phần tư của số thứ nhất cộng ba phần tư của số thứ hai.
5. *Chất khí thứ tư.* Cho các số hạng lẻ trọng số ba, đặt cả sáu số hạng vào một cái tổng, rồi dùng @eq:oph-spread lần nữa. Với chất khí chỉ có một loại phân tử, hãy làm y như thế nhưng bỏ trọng số.
6. *Vẽ.* Chấm các điểm đo lên giấy kẻ ô, rồi vẽ bốn đường cong của bạn qua ba nhiệt độ đã tính.
7. *Phán quyết.* Gạch bỏ mỗi chất khí không thể là khí cần tìm. Còn lại bao nhiêu?

:::

Hãy làm xong phần của mình rồi mới đọc tiếp. @fig:oph-lab là tờ giấy của bài này, với các đường cong vẽ từ nhiều nhiệt độ hơn.

::: figure fig:oph-lab {fig=p6-06-lab-four-curves width=1}
Tờ giấy của bài thực hành. Chấm: số đo, đọc từ Hình 3 của [@woolley1948]. Ô vuông: bốn chất khí ở ba nhiệt độ, từ sáu số hạng. Đường mảnh: cũng bốn chất khí ấy, từ các tổng đầy đủ.
:::

| $T$ (K) | $q_\mathrm{even}$ | $q_\mathrm{odd}$ | một loại | para | giữ nguyên | theo kịp |
| ---: | -----: | -----: | ----: | ----: | ----: | ----: |
| 100 | 1,0299 | 0,5445 | 1,047 | 0,738 | 0,210 | 0,885 |
| 150 | 1,1646 | 0,9690 | 1,013 | 1,425 | 0,545 | 0,687 |
| 200 | 1,3881 | 1,3196 | 1,006 | 1,394 | 0,770 | 0,791 |

Table: Những gì sáu số hạng cho ra. Một chương trình đã tính, và chưa có người nào làm thử bài này.

**Hai chất khí bị loại ngay.** Khí chỉ có một loại phân tử cho một $R$ ở cả ba nhiệt độ, còn para cho 1,4 ở hai nhiệt độ trong số đó. Không điểm nào ở gần.

**Còn lại hai khí, và đây là cái bẫy.** Ở 200 K, khí giữ nguyên có 0,77 và khí theo kịp có 0,79. Các điểm gần đó trải từ 0,70 đến 0,80. Chúng không phân biệt được hai khí. Ở 150 K là 0,54 so với 0,69, mà các điểm ở 144 và 156 K có 0,59 và 0,65. *Chúng nằm giữa hai số ấy.* Với hai nhiệt độ này, bạn chưa được phép nói gì cả.

**Cái lạnh quyết định.** Ở 100 K là 0,21 so với 0,89, và các điểm bên cạnh có 0,22 và 0,32. Chất khí đã giữ nguyên. Đi tiếp xuống 77 K thì là 0,08 so với 1,32, với các điểm 0,03 và 0,10. Không sai số nào của một hình vẽ lấp nổi khoảng cách này.

**Điều nên nhớ.** Bạn có sáu con số để so, và bốn con số trong đó không nói được gì. Một phép đo chỉ thử được một lí thuyết ở nơi mà các lí thuyết *khác nhau*. Hãy tìm nơi ấy trước, rồi đến đó mà đo.

**Một chút còn dư.** Giữa 90 và 160 K, gần như mọi điểm nằm cao hơn đường cong của khí giữ nguyên một chút, trung bình 0,07 $R$. Phải chăng dù sao cũng có một phần nhỏ của chất khí theo kịp? Hay lỗi ở hình vẽ? Đường cong mà các tác giả vẽ vào chính hình ấy lệch đến 13 K so với bảng số của họ. Các điểm sẽ phải dời đi từ 6 đến 16 K, nên có thể đó là phần lớn nguyên nhân. Chúng tôi không biết.
