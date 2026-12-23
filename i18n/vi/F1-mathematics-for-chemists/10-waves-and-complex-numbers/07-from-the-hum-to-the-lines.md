---
title: Từ tiếng ngân đến các vạch
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/07-from-the-hum-to-the-lines.md
source_hash: f060fd5e
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một phòng thí nghiệm trên giấy.** Tín hiệu của bài này được tính ra, không phải đo được. Một chương trình đã làm ra nó từ hai độ chuyển dịch và một sự tách của ethanol, và các con số nằm trong thư mục `data/F1/ethanol-hum`. Bạn cần trang này, một cây bút chì, một máy tính bỏ túi và khoảng một giờ. Bạn sẽ làm việc mà máy vẫn làm: quay các mũi tên trở lại, cộng chúng, và xem nốt nào trả lời. Rồi hoá ra một trong các vạch nằm sai chỗ, và bạn sẽ tìm ra vạch nào.

## Đoán trước đã {#sec:wav-lab-guess}

Cả bản ghi có 16 384 lần đọc. Bạn nhận được tám. Hãy viết ra bạn trông đợi gì ở chúng. Bạn có thấy được rằng có hai nhóm không? Bạn có thấy được mỗi nhóm có bao nhiêu nguyên tử hydrogen không? Chỗ của các vạch có đúng không?

::: lab lab:wav-ethanol (Tám lần đọc, tính bằng tay) {kind=data data=ethanol-hum}

**Các con số.** Hai lần đọc cách nhau 885 µs. Mỗi lần đọc là một mũi tên, cho bằng độ dài và góc của nó. Góc dương tính ngược chiều kim đồng hồ.

| $n$ | $t$ (µs) | độ dài | góc |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 5,00 | 0° |
| 1 | 885 | 4,62 | −107° |
| 2 | 1770 | 3,58 | 148° |
| 3 | 2655 | 2,10 | 50° |
| 4 | 3540 | 0,99 | 3° |
| 5 | 4425 | 2,10 | −45° |
| 6 | 5310 | 3,53 | −143° |
| 7 | 6195 | 4,49 | 112° |

**Việc của bạn.**

1. **Cửa sổ.** Tính $1/\Delta t$ với $\Delta t = \qty{885}{µs}$. Một vạch phải hiện ra giữa hai tần số nào? Bản ghi có tám lần đọc, nên nó kéo dài $8\,\Delta t$. Các tần số mà cái sàng tách được cách nhau bao nhiêu?
2. **Một người chạy.** Từ lần đọc này đến lần đọc sau, người chạy ở $-424$ Hz đi được $3/8$ vòng *cùng chiều* kim đồng hồ. Với người ấy, bạn quay mũi tên số $n$ trở lại, tức là quay $+135^\circ \times n$. Hãy viết ra tám góc mới. Bớt đi các vòng đầy cho đến khi mỗi góc nằm giữa $-180^\circ$ và $180^\circ$.
3. **Trung bình.** Tìm hai cái bóng của mỗi mũi tên đã quay, tức là độ dài nhân cosin và độ dài nhân sin. Bạn có thể đọc cả hai trên @fig:wav-paper-circle hoặc dùng máy tính bỏ túi. Cộng tám cái bóng thứ nhất với nhau, tám cái bóng thứ hai với nhau, rồi chia mỗi tổng cho 8. Mũi tên trung bình dài bao nhiêu?
4. **Một người chạy khác.** Làm bước 2 và bước 3 cho người chạy ở $+141$ Hz. Người ấy đi $1/8$ vòng ngược chiều kim đồng hồ, nên bạn quay mũi tên $n$ một góc $-45^\circ \times n$.
5. **Người thứ ba.** Làm như vậy cho người chạy ở $-282$ Hz, với $+90^\circ \times n$.
6. **Các nguyên tử hydrogen.** Chia trung bình của bước 5 cho trung bình của bước 3. Nhóm nào là nhóm nào?
7. **Các vị trí.** Trong @sec:wav-which-way, hai nhóm ở $-422$ và ở $-1410$ Hz. Hãy so sánh. Với một trong hai nhóm, điều gì đã sai?

:::

::: figure fig:wav-paper-circle {fig=f1-10-paper-circle width=0.8}
Một đường tròn có bán kính 1 trên giấy kẻ ô. Các vạch chia cách nhau 5°, và các đường kẻ cách nhau 0,1. Mũi tên là một ví dụ: ở 28°, hai cái bóng là 0,88 và 0,47.
:::

Hãy dừng ở đây cho đến khi trên giấy của bạn có ba trung bình.

## So sánh {#sec:wav-lab-compare}

**Cửa sổ.** Một vòng là 1130 Hz, nên cửa sổ đi từ $-565$ đến $+565$ Hz. Bản ghi kéo dài 7,08 ms, và các tần số của cái sàng cách nhau 141 Hz.

**Ba người chạy.** Các mũi tên đã quay, với cái bóng thứ nhất và thứ hai:

| $n$ | ở −424 Hz | hai bóng | ở +141 Hz | hai bóng | ở −282 Hz | hai bóng |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0° | 5,00; 0,00 | 0° | 5,00; 0,00 | 0° | 5,00; 0,00 |
| 1 | 28° | 4,08; 2,17 | −152° | −4,08; −2,17 | −17° | 4,42; −1,35 |
| 2 | 58° | 1,90; 3,04 | 58° | 1,90; 3,04 | −32° | 3,04; −1,90 |
| 3 | 95° | −0,18; 2,09 | −85° | 0,18; −2,09 | −40° | 1,61; −1,35 |
| 4 | −177° | −0,99; −0,05 | −177° | −0,99; −0,05 | 3° | 0,99; 0,05 |
| 5 | −90° | 0,00; −2,10 | 90° | 0,00; 2,10 | 45° | 1,48; 1,48 |
| 6 | −53° | 2,12; −2,82 | −53° | 2,12; −2,82 | 37° | 2,82; 2,12 |
| 7 | −23° | 4,13; −1,75 | 157° | −4,13; 1,75 | 22° | 4,16; 1,68 |
| trung bình | | 2,01; 0,07 | | 0,00; −0,03 | | 2,94; 0,09 |

Các mũi tên trung bình có độ dài 2,01, 0,03 và 2,94. Nếu bạn đọc các bóng trên hình, bạn có thể lệch vài phần trăm đơn vị. @fig:wav-lab-chains cho thấy vì sao người chạy thứ hai không được gì. Các mũi tên của người ấy dài đúng như của người thứ nhất, nhưng chúng dẫn trở về điểm xuất phát.

::: figure fig:wav-lab-chains {fig=f1-10-lab-chains width=1}
Tám mũi tên đã quay, gốc nối ngọn. (a) Với người chạy ở $-424$ Hz, chúng dẫn ra xa điểm xuất phát. (b) Với người chạy ở $+141$ Hz, chúng dẫn trở về đó.
:::

@fig:wav-lab-runners có cả tám người chạy. Hai người được trả lời, và sáu người gần như không được gì.

::: figure fig:wav-lab-runners {fig=f1-10-lab-runners width=0.85}
Độ dài của mũi tên trung bình ở tám tần số mà cái sàng của bài này tách được.
:::

**Các nguyên tử.** Tỉ số là $2{,}94/2{,}01 = 1{,}46$, gần $3/2$. Vậy tám lần đọc, làm trong sáu phần nghìn giây, đã cho bạn biết rằng các nốt thuộc về ba và về hai nguyên tử hydrogen. Nhóm ba là CH₃ và nhóm hai là CH₂.

**Các vị trí.** CH₂ nằm ở $-424$ Hz, và đáng ra phải ở $-422$. Với những bước 141 Hz thì không thể tốt hơn thế, và thật ra còn tốt hơn mức chúng đáng được. CH₃ đứng ở $-282$ Hz, còn chỗ thật của nó là $-1410$. Chỗ ấy nằm ngoài cửa sổ. Cao hơn một vòng, ở $-1410 + 1130 = \qty{-280}{Hz}$, nó lại đi vào.

Bạn đã biết chỗ thật. Nếu không biết, bạn có nhận ra không? Trong ba trung bình của bạn, không có gì trông sai cả.

## Một bản ghi thứ hai {#sec:wav-second-record}

Bây giờ giả sử bạn *không* biết các chỗ thật. @fig:wav-second-record là phổ của một bản ghi khác của cùng tiếng ngân, với bước 600 µs và 32 lần đọc. Lúc này một vòng là 1667 Hz.

::: figure fig:wav-second-record {fig=f1-10-second-record width=1}
Độ dài của mũi tên trung bình cho một bản ghi có bước 600 µs. Các vạch chia nhỏ cách nhau 20 Hz.
:::

Hãy đọc vị trí của hai đỉnh cao. Rồi với mỗi vạch của bản ghi thứ nhất, hãy lập danh sách những chỗ mà nó có thể đến từ đó: số đọc được, cộng hoặc trừ 1130 Hz, và cứ thế. Làm như vậy cho bản ghi thứ hai với 1667 Hz. Tìm những chỗ có mặt trong cả hai danh sách. Một vạch có thể lệch chừng 10 Hz, vì các bước của bạn khá thô.

Các đỉnh ở khoảng $-423$ và $+257$ Hz. Những gợn nhỏ ở giữa là do chỗ kết thúc đột ngột của bản ghi. Các danh sách:

| vạch | các chỗ có thể (Hz) |
| :--- | ---: |
| bản ghi thứ nhất, $-424$ | −1554, **−424**, 706, 1836 |
| bản ghi thứ hai, $-423$ | −2090, **−423**, 1244 |
| bản ghi thứ nhất, $-282$ | **−1412**, −282, 848, 1978 |
| bản ghi thứ hai, $+257$ | **−1410**, 257, 1924 |

Một vạch vẫn ở chỗ cũ, nên chỗ ấy là chỗ thật. Vạch kia đã dời đi, nên ít nhất một trong hai chỗ của nó là giả. Các danh sách chỉ khớp nhau ở $-1410$ Hz. Một nốt còn ở xa hơn nữa có thể cách nhiều vòng mà vẫn khớp, nhưng trong các danh sách này không có cặp nào khác.

## Toàn bộ bản ghi {#sec:wav-whole-record}

Tám lần đọc không thể cho thấy bên trong một nhóm trông thế nào. @fig:wav-lab-groups là phổ của cả 16 384 lần đọc, quanh hai chỗ ấy.

1. Đọc vị trí của vạch đầu và vạch cuối trong nhóm bên trái. Bước từ vạch này sang vạch kia lớn bao nhiêu?
2. Đọc độ cao của cả bảy vạch. Mọi vạch rộng như nhau, nên ở đây bạn có thể dùng độ cao thay cho diện tích. Trong mỗi nhóm, và giữa hai nhóm, các tỉ số là bao nhiêu?
3. Đổi điểm giữa của mỗi nhóm sang ppm. Tần số cố định nằm ở 4,700 ppm, và 1 ppm là 400,13 Hz.

::: figure fig:wav-lab-groups {fig=f1-10-lab-groups width=1}
Hai nhóm của toàn bộ bản ghi. Các đường kẻ mảnh cách nhau 2 Hz và 0,05 đơn vị. Như thường lệ ở loại phổ này, tần số giảm từ trái sang phải.
:::

Ở bên trái, các vạch ngoài cùng nằm gần $-411{,}5$ và $-432{,}7$ Hz. Ba bước là 21,2 Hz, nên một bước khoảng 7,1 Hz, đúng con số đã đưa vào chương trình. Các độ cao ở bên trái khoảng 0,13, 0,38, 0,38 và 0,13, tức là 1:3:3:1. Ở bên phải chúng là 0,38, 0,75 và 0,38, hay 1:2:1. Các tổng là 1,02 và 1,51, lại là 2:3. Các điểm giữa nằm ở $-422$ và $-1410{,}5$ Hz, và chúng cho $4{,}700 - 1{,}055 = 3{,}645$ ppm và $4{,}700 - 3{,}525 = 1{,}175$ ppm.

Đó là hai độ chuyển dịch trong cơ sở dữ liệu [@bmse000297], và chẳng có gì lạ, vì chương trình đã bắt đầu từ chúng. Vậy bạn chưa biết thêm điều gì mới về ethanol. Bạn đã thử một phương pháp. Nó trả lại những gì đã được đưa vào, và nó cũng cho thấy nó có thể đánh lừa bạn ra sao. Nhà hoá học cũng làm thế, trước khi giao một chất chưa biết cho một chương trình mới.

## Nếu bạn muốn làm thêm {#sec:wav-lab-more}

Hãy cộng bình phương của tám trung bình trong @fig:wav-lab-runners. Rồi bình phương tám độ dài trong bảng và lấy trung bình của chúng. (Cả hai cho 12,7. Một bài tập phía sau hỏi vì sao.)
