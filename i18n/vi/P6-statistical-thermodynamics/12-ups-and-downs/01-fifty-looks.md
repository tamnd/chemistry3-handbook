---
title: Năm mươi lần nhìn
source: content/P6-statistical-thermodynamics/12-ups-and-downs/01-fifty-looks.md
source_hash: 15ab1601
translator: agent:vi-2026-12
reviewed_by: ""
---

Jean Perrin nhìn vào kính hiển vi. Trong một cửa sổ nhỏ, ông thấy 3 hạt nhựa. Một lát sau có 2 hạt, rồi 0, rồi 3. Ông ghi lại năm mươi con số như thế, và không gọi con số nào là sai.

## Cùng một chỗ, năm mươi lần {#sec:ups-same-place}

Đây là năm mươi số đếm cho một lớp thấp của nước, và năm mươi số đếm cho một lớp cao hơn 30 µm [@perrin1910]. P1 dùng chúng trong một bài thực hành (@lab:ato-perrin).

| Số hạt trong cửa sổ | 0 | 1 | 2 | 3 | 4 | 5 |
| ---------------------- | --: | --: | --: | --: | --: | --: |
| lớp dưới, số lần nhìn | 6 | 11 | 12 | 14 | 6 | 1 |
| lớp trên, số lần nhìn | 22 | 16 | 7 | 4 | 1 | 0 |

Kính hiển vi không hỏng, và mắt nhìn cũng tốt. Số hạt trong cửa sổ mỗi lần một khác. Khi một đại lượng tự nó lên xuống trong một mẫu đã yên, ta gọi đó là **thăng giáng**. Trong sách này chúng tôi cũng nói là nó *chao*.

::: figure fig:ups-fifty {fig=p6-12-fifty-looks-as-bars width=1}
Các số đếm của Perrin ở lớp dưới và lớp trên [@perrin1910]. Cột: năm mươi lần nhìn. Vòng tròn: ngẫu nhiên thuần tuý với cùng trung bình thì cho như thế.
:::

Thăng giáng như thế phải lớn bao nhiêu? Bạn trả lời được mà không cần kính hiển vi. Giọt nước có $N$ hạt, một con số khổng lồ. Mỗi hạt ở trong cửa sổ với một xác suất nhỏ $p$, và nó chẳng quan tâm các hạt kia ở đâu. Đó là một lần tung $N$ đồng xu không cân đối. F1 có độ phân tán của nó (@eq:cha-spread), $\sigma^2 = Np(1-p)$. Trung bình là $Np$, còn $1 - p$ thì coi như bằng một. Vậy bình phương của độ phân tán *chính là* trung bình.

::: law law:ups-count (Thăng giáng của một số đếm) {lean="none: độ phân tán của một số đếm trong F1, với xác suất nhỏ"}
Nhiều vật đến rồi đi, mỗi vật với một xác suất nhỏ, và không vật nào cản vật nào. Số đếm $n$ có trung bình $\langle n\rangle$ và phương sai
$$ \sigma^2 = \langle n\rangle. $$ {#eq:ups-count}
Một số đếm chừng $n$ thì lên xuống chừng $\sqrt n$.
:::

Hai dấu ngoặc nhọn nghĩa là "trung bình của". Chỉ một con số ấy, trung bình, đã nói thăng giáng phải lớn bao nhiêu. Không ai cần đo nó trước. Vì vậy bạn dùng được nó làm một phép thử.

::: example ex:ups-fifty-looks (Có phải là ngẫu nhiên thuần tuý?)
Ở lớp dưới, năm mươi lần nhìn có trung bình là 2,12 và phương sai là 1,63. Ở lớp trên là 0,92 và 1,07. Tỉ số của phương sai và trung bình là
$$ \frac{\qty{1.63}{}}{\qty{2.12}{}} = \qty{0.77}{}, \qquad \frac{\qty{1.07}{}}{\qty{0.92}{}} = \qty{1.17}{}. $$
Ngẫu nhiên thuần tuý đòi con số 1. Có lớp nào trong hai lớp là lạ không? Phương sai tính từ $m$ lần nhìn cũng chao, chừng $\sqrt{2/m}$ của chính nó (@sec:ups-how-sure). Với năm mươi lần nhìn, đó là
$$ \sqrt{2/50} = \qty{0.20}{}. $$
Vậy 0,77 thấp hơn 1,2 lần độ phân tán, còn 1,17 cao hơn chưa đến một lần độ phân tán. Cả hai lớp đều có thể là ngẫu nhiên thuần tuý.

*Nhìn lại.* Thế hai lớp có khác nhau không? Hai trung bình lệch chừng $\sqrt{2{,}12/50} = 0{,}21$ và $\sqrt{0{,}92/50} = 0{,}14$. Gộp lại là 0,25, mà chúng cách nhau 1,20, gần gấp năm lần. Với trung bình, năm mươi lần nhìn là thừa đủ. Với thăng giáng thì còn ít.
:::

Trong @fig:ups-look-again, bạn lấy từng lần nhìn một. Trung bình đứng yên khá sớm, còn phương sai thì phải lâu hơn.

::: figure fig:ups-look-again {fig=p6-12-look-again width=1 interactive=look-again}
Các lần nhìn của Perrin theo thứ tự trên trang của ông. Các hình cho thấy 5 lần đầu, 20 lần đầu và cả 50 lần nhìn vào lớp dưới, với trung bình và phương sai tính đến lúc ấy. Trong hình động, bạn chọn lớp và số lần nhìn.
:::

## Biết thăng giáng chắc đến đâu? {#sec:ups-how-sure}

Chúng tôi cho một chương trình nhìn năm mươi lần vào một giọt có trung bình 2,12, theo ngẫu nhiên thuần tuý, rồi làm lại, tất cả 1000 lượt. Mỗi lượt nó tính tỉ số của phương sai và trung bình. @fig:ups-how-sure có 1000 kết quả ấy. Chúng nằm quanh số 1 với độ phân tán 0,20. Con số 0,77 của Perrin hoặc nhỏ hơn thì cứ bảy lượt gặp một lượt, và chẳng ai phải nhướng mày.

::: figure fig:ups-how-sure {fig=p6-12-how-sure-with-fifty width=1}
Phương sai chia cho trung bình, với 1000 mẫu giả, mỗi mẫu năm mươi lần nhìn. Một chương trình đã rút từng mẫu theo ngẫu nhiên thuần tuý với trung bình 2,12. Hai dấu là hai lớp của Perrin.
:::

Quy tắc $\sqrt{2/m}$ chính là quy tắc bạn đã biết cho độ phân tán của các số đọc (@der:sca-s-of-s). Muốn biết thăng giáng với độ chắc 10 %, bạn cần 200 lần nhìn. Muốn 1 % thì cần 20 000. Chương 1 có một bảng với 2608 lần nhìn, các chớp sáng của Rutherford và Geiger. Ở đó tỉ số là 0,954, và nó chỉ có thể lệch chừng 0,028 (@ex:thr-flashes).

::: figure fig:ups-mean-variance {fig=p6-12-mean-and-variance width=1}
Phương sai theo trung bình, cho hai lớp của Perrin và cho bốn phần của bảng chớp sáng [@perrin1910; @rutherford1910]. Trên đường thẳng thì hai con số bằng nhau. Các vạch dọc cho thấy ngẫu nhiên thuần tuý để mỗi điểm lệch đến đâu.
:::

## Quá lặng, hoặc quá mạnh {#sec:ups-too-calm}

Nếu một số đếm chao ít hơn căn bậc hai của nó thì sao? Thế thì có cái gì giữ trật tự. Hãy nghĩ đến một cửa sổ gần đầy. Hạt mới đến không còn chỗ, và chỉ khi có hạt rời đi mới có một chỗ trống. Công thức cũng nói thế. Khi $p$ không nhỏ, $\sigma^2 = Np(1-p)$ xuống dưới trung bình. Trong một cửa sổ đầy hẳn, $p = 1$, và không có gì chao cả.

Nếu nó chao nhiều hơn thì sao? Thế thì các hạt đến từng nhóm. Nếu chúng dính với nhau thành cụm ba hạt, thì số *cụm* chao theo căn bậc hai của nó, và mỗi cụm đi vào mang theo ba hạt.

::: figure fig:ups-crowded {fig=p6-12-crowded-grains-wobble-less width=1}
Ba cửa sổ có cùng số hạt trung bình, mỗi cửa sổ ở ba khoảnh khắc. Trái: các hạt giữ khoảng cách với nhau. Giữa: các hạt không để ý đến nhau. Phải: các hạt đi thành cụm ba. Các vị trí do chúng tôi đặt ra.
:::

| Tỉ số | Nó nói với bạn điều gì |
| ----------- | ------------------------------------------------ |
| dưới 1 | các vật đẩy nhau ra, hoặc chỗ đã chật |
| gần 1 | chúng đến và đi mà không để ý đến ai |
| trên 1 | chúng đến từng nhóm, hoặc có thứ khác thay đổi giữa các lần nhìn |

Đây là món quà đầu tiên của thăng giáng. Một máy ảnh nhìn vào một cửa sổ nhỏ sáng lên vì có những phân tử phát sáng. Nó không tách được từng phân tử, và không ai cho ta biết một phân tử sáng đến đâu.

::: example ex:ups-count-by-wobble (Đếm mà không thấy cái nào)
Độ sáng của cửa sổ trung bình là 480 đơn vị, với độ phân tán 60 đơn vị. Các con số do chúng tôi đặt ra. Giả sử một phân tử cho $c$ đơn vị. Khi ấy trung bình là $c\langle n\rangle$ và độ phân tán là $c\sqrt{\langle n\rangle}$. Chia cái thứ nhất cho cái thứ hai thì $c$ biến mất:
$$ \sqrt{\langle n\rangle} = \frac{480}{60} = 8, \qquad \langle n\rangle = 64. $$
Vậy một phân tử cho $c = 480/64 = 7{,}5$ đơn vị.

*Nhìn lại.* Trung bình không làm được việc này. Trung bình 480 có thể là 64 phân tử yếu hoặc 6 phân tử mạnh. 6 phân tử mạnh sẽ chao 40 %, còn 64 phân tử yếu chao 12,5 %. Thăng giáng biết các hạt to nhỏ ra sao.
:::

::: figure fig:ups-check-equal {fig=p6-12-check-equal-or-not width=1}
Ba phép đếm, phép nào cũng có trung bình 4 và 400 lần nhìn. Các con số do chúng tôi đặt ra. Các vòng tròn là ngẫu nhiên thuần tuý.
:::

::: check chk:ups-equal-or-not
Trong @fig:ups-check-equal, các phương sai là 1,9; 4,1 và 8,8. *(a)* Với 400 lần nhìn, phương sai có thể lệch bao nhiêu? *(b)* Trong ba phép đếm, phép nào không phải là ngẫu nhiên thuần tuý? *(c)* Hãy nghĩ ra một câu chuyện cho mỗi phép đếm lạ ấy.
:::
