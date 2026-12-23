---
title: Ba mươi lăm năm
source: content/P2-general-chemistry-reactions-and-energy/13-one-glass-of-sea-water/05-thirty-five-years.md
source_hash: deb1ec46
translator: agent:vi-2026-12
reviewed_by: ""
---

Các đường cong của mục trước ra đời từ một cây bút chì và một bảng hằng số. Biển có làm như chúng nói không? Hãy trở lại những chấm ở trang mở đầu. Trông chúng như đang đi xuống. Nhưng chúng cũng nhảy lên nhảy xuống, mà mắt đã chờ sẵn một sự đi xuống thì sẽ tìm ra nó. Ta có tin được không?

## Một đường thẳng qua 339 chấm {#sec:sea-line}

Ở @sec:fas-order-is-a-slope, ta đã kẻ đường thẳng mà tổng bình phương các khoảng cách là nhỏ nhất. Ở đây cũng dùng được cách ấy, với năm nằm ngang và pH đi lên. @fig:sea-hot-ph có đường thẳng ấy, và bên dưới là phần mà đường thẳng còn để lại.

::: figure fig:sea-hot-ph {fig=p2-13-hot-ph width=1 interactive=piece-of-the-record}
Bên trên: pH của 339 chuyến đi và đường thẳng khớp nhất. Bên dưới: mỗi chấm cách đường thẳng bao xa. Dải màu rộng một độ lệch chuẩn về mỗi phía, tức 0,014. Số liệu của [@dore2025].
:::

Độ dốc là $-0{,}00192$ mỗi năm. Hãy nhìn đồ thị bên dưới để hiểu vì sao sau hai ba chuyến đi thì không ai biết được điều này. Một chấm nằm cách đường thẳng 0,014, ở trên hoặc ở dưới. Đường thẳng phải mất bảy năm mới đi xuống được chừng ấy.

Vậy ta chắc về độ dốc đến đâu? Với đường thẳng qua $N$ chấm, @eq:fas-slope-error cho câu trả lời: sai số là $u/\sqrt{S_{xx}}$. Ở đây $u$ là khoảng cách của một chấm, còn $S_{xx}$ là tổng bình phương của các năm, đếm từ điểm giữa. Tổng này cho ta biết một chuỗi số đo dài đáng giá đến đâu.

::: derivation der:sea-trend (Một chuỗi số đo dài đáng giá đến đâu) {lean="none: đây là một phương pháp thống kê"}
1. *Rải đều $N$ chuyến đi ra $L$ năm và đếm năm từ điểm giữa.* Khi đó $X$ đi từ $-L/2$ đến $L/2$.
2. *Trung bình của $X^2$.* Ở mỗi vị trí $X$ từ 0 đến $L/2$, hãy vẽ một hình vuông cạnh $X$, rồi xếp chồng các hình vuông ấy lên nhau. Chúng lấp đầy một hình chóp. Thể tích hình chóp bằng một phần ba chiếc hộp chứa nó, nên trung bình của các bình phương bằng một phần ba bình phương lớn nhất: $\frac13(L/2)^2 = L^2/12$.
3. *Vậy $S_{xx} = N L^2/12$, và sai số của độ dốc là*
$$ u_B = \frac{u}{L}\sqrt{\frac{12}{N}}. $$ {#eq:sea-trend-error}
4. *Con tàu mỗi năm đi $m$ lần thì có $N = mL$ chuyến.* Vậy $u_B = u\sqrt{12/m}\;/\,L^{3/2}$.
:::

::: example ex:sea-ph (Chắc đến đâu là pH đang giảm?)
Lấy $u = 0{,}0136$, $L = 35{,}2$ năm và $N = 339$. Khi đó
$$ u_B = \frac{\qty{0.0136}{}}{\qty{35.2}{}}\sqrt{\frac{12}{339}} = \qty{0.00007}{}. $$
Tính đầy đủ theo ngày thật của từng chuyến thì được 0,00008. Độ dốc lớn gấp 25 lần sai số của nó, vậy nó không phải do ngẫu nhiên mà có.

Thế những người đi các chuyến đầu có thể biết điều này từ khi nào? Hãy đòi hỏi một độ dốc bằng ba lần sai số. Mỗi năm tàu đi 9,6 lần. Vậy $L^{3/2} = 3 \times 0{,}0136 \times \sqrt{12/9{,}6}\,/\,0{,}00192 = 23{,}7$, và $L = 8{,}3$ năm. Các chấm thật cũng cho thấy như thế: chỉ riêng tám năm đầu cho $-0{,}0023 \pm 0{,}0007$.
:::

Hãy nhìn lại bước 4. Mỗi năm đi nhiều chuyến gấp bốn thì sai số còn một nửa. Đi nhiều *năm* gấp bốn thì sai số nhỏ đi tám lần. Một chuỗi số đo dài đáng giá hơn nhiều con tàu.

## Biển có mùa {#sec:sea-seasons}

Cách tính sai số ấy có một điều kiện ngầm: mỗi chấm lệch đi một cách ngẫu nhiên của riêng nó và không biết gì về chấm bên cạnh. Có đúng thế không? Hãy xếp các khoảng cách đến đường thẳng theo tháng (@fig:sea-hot-seasons).

::: figure fig:sea-hot-seasons {fig=p2-13-hot-seasons width=1}
Bên trái: khoảng cách từ pH đến đường thẳng đi xuống, cho mỗi tháng trong năm. Bên phải: nhiệt độ của cũng thứ nước ấy. Các chữ dưới trục là mười hai tháng, từ tháng 1 (J) đến tháng 12 (D). Chấm nhỏ là từng chuyến đi, chấm lớn là trung bình của tháng.
:::

Không đúng. Vào tháng 3, pH nằm trên đường thẳng của nó, còn vào tháng 9 thì nằm dưới. Nhiệt độ thì ngược lại. Phần lớn độ phân tán ấy không phải là ngẫu nhiên. Nó là một con sóng dài một năm.

Độ lớn của con sóng kể một câu chuyện nhỏ. Khi hai số đếm không đổi, nước này ấm lên một độ thì pH giảm 0,015. Từ tháng 2 đến tháng 9 nước ấm lên 3,2 độ, vậy pH đáng lẽ giảm 0,048. Nó chỉ giảm khoảng 0,03. Có thứ gì đó kéo ngược lại với nhiệt. Tệp số liệu cho thấy đó là gì: vào tháng 9, tổng lượng carbon thấp hơn tháng 2 là 12 µmol/kg. Nước ấm giữ được ít khí hơn, và những loài tảo nhỏ dùng carbon để lớn lên dưới ánh nắng.

Vậy làm sao có được một sai số trung thực? Hãy lấy mỗi năm một số trung bình. Trong số ấy con sóng triệt tiêu, và trung bình của hai năm ít liên quan đến nhau hơn hai chuyến liền nhau trong cùng một mùa hè. 35 số trung bình từ 1989 đến 2023 (năm 1988 chỉ có hai chuyến) cho pH cùng độ dốc ấy, $-0{,}0019 \pm 0{,}0001$. Với tổng lượng carbon thì độ dốc cũng giữ nguyên, nhưng sai số tăng từ 0,08 lên 0,19. Nước ở đó có những dao động chậm kéo dài nhiều năm, vì những năm mưa nhiều và mưa ít làm độ muối của nó thay đổi. Cách tính đầu tiên không nhìn thấy chúng. Bảng sau dùng sai số tính từ các trung bình năm.

## Bốn con số và một nguyên nhân {#sec:sea-one-cause}

| Ở mặt nước | mười chuyến đầu | mười chuyến cuối | độ dốc mỗi năm |
| --- | --- | --- | --- |
| tổng lượng carbon, µmol/kg | 1956 | 2002 | $+1{,}1 \pm 0{,}2$ |
| độ kiềm, µmol/kg | 2296 | 2305 | $+0{,}1 \pm 0{,}2$ |
| $p\ce{CO2}$, µatm | 330 | 407 | $+2{,}0 \pm 0{,}1$ |
| pH | 8,110 | 8,037 | $-0{,}0019 \pm 0{,}0001$ |
| carbonate, µmol/kg | 239 | 215 | $-0{,}60 \pm 0{,}04$ |
| $\Omega$ của aragonite | 3,80 | 3,43 | $-0{,}0091 \pm 0{,}0007$ |

Hãy đọc hai hàng đầu cùng nhau. Carbon tăng, còn độ kiềm đứng yên, trong chừng mực ta biết được. Trên bản đồ ở @fig:sea-two-knobs, đó là một bước đi thẳng sang phải. Một chiếc vỏ sò tan ra thì còn làm ta đi lên nữa. Vậy đây là một khí đi vào. Các hàng tiếp theo đúng là điều @sec:the-shell đã nói trước: nhiều carbon hơn và *ít* carbonate hơn (@fig:sea-hot-carbonate).

::: figure fig:sea-hot-carbonate {fig=p2-13-hot-carbonate width=1}
Cũng thứ nước ấy, cũng những chuyến đi ấy. Bên trái là tổng lượng carbon, bên phải là phần carbonate trong đó. Hai trục không bắt đầu từ số không.
:::

pH giảm 0,073 nghe thì ít. Nhưng pH là một logarit. Lượng $\ce{H+}$ đã tăng $10^{0{,}073} = 1{,}18$ lần, tức là thêm 18 phần trăm trong 35 năm.

## Có phải do không khí? {#sec:sea-is-it-the-air}

Hai thứ cùng tăng lên trong một thời gian, khí ở trong không khí và carbon ở trong biển. Như thế chưa phải là bằng chứng. Có thể biển chỉ ấm lên mà thôi. Hãy tính riêng cho từng nghi phạm. Lấy nước của mười chuyến đi đầu và thay đổi một thứ.

| Thứ thay đổi | tổng lượng carbon | pH |
| --- | --- | --- |
| chỉ nhiệt độ, thêm 0,57 °C như đã đo được | 0 | $-0{,}009$ |
| chỉ khí, từ 330 lên 407 µatm | $+45$ | $-0{,}073$ |
| các con tàu đo được | $+46$ | $-0{,}073$ |

Nhiệt không mang carbon đến. Trong một chiếc cốc kín thì tổng giữ nguyên, còn ngoài khơi thì nước ấm hơn thậm chí trả bớt khí lại: ấm thêm 0,57 °C sẽ đẩy khoảng 5 µmol/kg *ra ngoài*. Nhiệt có ảnh hưởng đến pH, nhưng chỉ bằng một phần tám điều đo được. Khí thì cho ra đúng cả hai con số.

Khí này có đến từ không khí không? @fig:sea-hot-pco2 đặt biển bên cạnh không khí ở Mauna Loa, ngọn núi trên đảo Hawaii mà bạn đã biết từ @lab:eqp-air.

::: figure fig:sea-hot-pco2 {fig=p2-13-hot-pco2 width=1}
Carbon dioxide trong không khí ở Mauna Loa [@scripps2026] và trong nước mặt ở phía bắc quần đảo [@dore2025]. Hai đơn vị không giống nhau: không khí ẩm có 100 ppm thì áp suất của khí ấy khoảng 97 µatm.
:::

Mỗi năm không khí tăng 2,09 ppm và biển tăng 1,98 µatm. Và biển luôn nằm thấp hơn không khí. Trung bình hai con số cách nhau 24, và chỉ một nửa khoảng cách ấy là do đơn vị. Vậy số phân tử đi vào nhiều hơn số đi ra. Khí đi theo chiều từ cao xuống thấp, từ không khí vào biển.

Bây giờ là phép thử nghiêm khắc nhất. Hãy quên lượng carbon mà các con tàu đã đo. Chỉ lấy không khí, và tính xem nó đòi nước phải giữ bao nhiêu carbon. Kết quả nằm trong @fig:sea-is-it-the-air.

::: figure fig:sea-is-it-the-air {fig=p2-13-is-it-the-air width=1}
Các chấm: trung bình năm của tổng lượng carbon, tất cả quy về độ muối 35. Đường liền: tính từ không khí ở Mauna Loa, cho thứ nước luôn ở 25,0 °C với độ kiềm 2304 µmol/kg. Có một con số lấy từ biển, là khoảng cách trung bình 24 giữa không khí và biển. Nó định ra độ cao của đường và hầu như không động đến độ dốc.
:::

Không khí đòi thêm 1,23 µmol/kg mỗi năm. Các con tàu tìm thấy $1{,}10 \pm 0{,}07$. (Sai số nhỏ hơn trong bảng, vì khi độ muối cố định thì năm mưa nhiều hay mưa ít không còn ảnh hưởng.) Phần chênh nhỏ còn lại có lí do: nước cũng ấm lên, mỗi năm 0,02 °C, và nước ấm giữ được ít hơn. Tính cả điều này thì không khí đòi 1,07.

Hãy nhìn cả các chấm nữa. Có khi chúng rời khỏi đường suốt năm năm rồi mới quay lại. Đường ấy biết về không khí, nhưng không biết gì về các dòng hải lưu.

Ở Chương 1, một phần carbon dioxide đã biến đi đâu mất. Oxygen của không khí cho biết bao nhiêu nhiên liệu đã bị đốt, và có hàng chục ppm khí không có mặt (@fig:eqp-scripps-missing). Một phần của nó ở đây. Từ năm 2000 đến 2009, tất cả các biển cộng lại mỗi năm nhận vào $2{,}3 \pm 0{,}7$ tỉ tấn carbon [@ciais2013]. Một ppm của không khí là 2,12 tỉ tấn carbon, vậy đó là 1,1 ppm mỗi năm. Nếu cứ như thế từ 2000 đến 2024 thì biển đã lấy 26 ppm, xê dịch chừng 8. Phần còn lại đã đi vào cây cối và đất trên đất liền.

## Điều đường thẳng không nói {#sec:sea-line-does-not-say}

- Nó không nói điều gì sẽ đến. Đường thẳng của $\Omega$ sẽ xuống đến 1 sau khoảng 280 năm, nhưng việc ấy do không khí quyết định, mà không khí ra sao thì do con người quyết định.
- Nó phụ thuộc vào những năm bạn chọn. Tính từ 2015 trở đi, độ dốc của pH gấp đôi, $-0{,}0039 \pm 0{,}0005$. Trong một đoạn ngắn, những dao động chậm của biển trông như một xu hướng.
- Nó chỉ nói về một chỗ trong vùng nước ấm, và chỉ về mặt nước.
- Phần lớn các giá trị pH này được tính từ hai số đếm. Trong 244 chuyến đi, pH còn được đo bằng chất màu. Hiệu trung bình nhỏ hơn 0,001. Nhưng độ dốc theo chất màu là $-0{,}0017$, còn độ dốc của các giá trị tính được cho đúng những chuyến ấy là $-0{,}0020$. Vậy hãy nói $-0{,}0019 \pm 0{,}0002$. Những người giữ chuỗi số đo cũng đã cho đúng những con số này sau hai mươi năm đầu tiên [@dore2009].

::: check chk:thirty-five-years
1. Một người bạn đo pH ở bãi biển trong hai ngày, được 8,06 rồi 8,09. Bạn ấy nói biển đang khá lên. Bạn trả lời thế nào?
2. Có một con tàu thứ hai cùng đi với con tàu đầu, nên mỗi năm số chuyến nhiều gấp đôi. Sai số của độ dốc nhỏ đi mấy lần?
3. Trong một năm ít mưa, độ muối ở nơi ấy tăng từ 35,0 lên 35,2. Hai số đếm thay đổi ra sao? Và vì sao ta quy mọi giá trị về độ muối 35 trước khi so chúng với không khí?
4. Vì sao pH giảm vào mùa hè, dù không có thêm khí nào?
:::
