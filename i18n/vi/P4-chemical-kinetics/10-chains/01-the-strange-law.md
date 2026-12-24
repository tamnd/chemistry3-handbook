---
title: Định luật kì lạ
source: content/P4-chemical-kinetics/10-chains/01-the-strange-law.md
source_hash: 30f5751f
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao Bodenstein và Lind lại xem xét phản ứng này? Vì họ nghĩ rằng họ đã biết nó. Tám năm trước, Bodenstein đã đo hydrogen với iodine, và phản ứng ấy có định luật đơn giản nhất mà hai chất khí có thể có: tốc độ tỉ lệ với hydrogen và với iodine [@bodenstein1899]. Bromine là nguyên tố ngay phía trên iodine. Phương trình thì giống hệt. Vậy họ muốn có một ví dụ thứ hai cùng loại, để so với ví dụ thứ nhất. *Một phản ứng hoàn toàn tương tự*, họ viết. Không phải vậy. @fig:whl-three-views cho thấy nó theo ba cách nhìn.

::: figure fig:whl-three-views {fig=p4-10-three-views-chain width=1}
Phản ứng theo ba cách nhìn. Trong bình thuỷ tinh, màu nâu đỏ của bromine nhạt dần. Trong chất khí, một nguyên tử đơn lẻ đi từ phân tử này đến phân tử khác. Đường cong của sản phẩm không phải là đường cong của một định luật đơn giản.
:::

Chương này đi từ bên phải của @fig:whl-three-views vào giữa: từ các con số đến một định luật, rồi từ định luật đến các nguyên tử.

## Định luật đơn giản sai ở đâu {#sec:whl-simple-fails}

Hãy lấy các con số của dãy thứ nhất. Lúc đầu có 0,5637 đơn vị hydrogen và 0,2947 đơn vị bromine, và một đơn vị là một mol trong 22,42 L. Sau $t$ phút ở 301,3 °C, phần $x$ của mỗi chất đã phản ứng.

| Thời gian $t$, min | 14,5 | 24,5 | 34,5 | 49,5 | 79,5 | 99,5 | 124,5 | 149,5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | 0,0669 | 0,0985 | 0,1262 | 0,1644 | 0,2093 | 0,2306 | 0,2502 | 0,2619 |

Với định luật của iodine, $r = k[\mathrm{H_2}][\mathrm{Br_2}]$, mỗi điểm phải cho cùng một $k$. Trong dãy này $k$ nhích dần từ 0,033 lên 0,039. Như thế chưa đến nỗi nào. Nhưng trong một dãy có một nửa lượng của cả hai khí, nó là 0,045 đến 0,056, và trong một dãy nhiều bromine, nó là 0,024 đến 0,026. *Một hằng số phụ thuộc vào lượng chất thì không phải là hằng số.* Nó quá lớn khi có ít bromine. Vậy định luật đòi hỏi ở bromine quá nhiều: tốc độ thật giảm ít hơn bromine giảm. @fig:whl-two-laws đặt hai halogen cạnh nhau.

::: figure fig:whl-two-laws {fig=p4-10-two-laws-two-tables width=1}
Tốc độ cho mỗi đơn vị hydrogen, theo lượng halogen. Bên trái, iodine: một đường thẳng, gấp đôi cho gấp đôi. Bên phải, bromine ở lúc đầu của tám dãy: các điểm uốn cong, và gấp bốn cho gấp đôi. Bên trái là định luật đơn giản, không phải điểm đo. Bên phải: tính từ [@bodenstein1907], Bảng 5.
:::

## Nửa bậc {#sec:whl-half-order}

Hãy nhìn vào lúc đầu của một lần chạy, khi chưa có sản phẩm. Tốc độ phụ thuộc vào từng chất trong hai chất như thế nào?

Với hydrogen, hãy so hai dãy có lượng bromine gần như bằng nhau. Dãy này có hydrogen gấp 3,6 lần dãy kia. Tốc độ cho mỗi đơn vị hydrogen ở cả hai dãy đều là 0,0087 mỗi phút. Vậy tốc độ tỉ lệ với hydrogen luỹ thừa một, và ở đây không có gì lạ.

::: example ex:whl-initial-square-root (Lúc đầu, theo căn bậc hai của bromine)
Từ số đọc đầu tiên của tám dãy, bạn có tốc độ cho mỗi đơn vị hydrogen. (Mỗi tốc độ thuộc về điểm giữa của đoạn đầu tiên, như trong @sec:rat-better-ways.)

| Bromine, đơn vị | 0,136 | 0,222 | 0,246 | 0,261 | 0,417 | 0,482 | 0,614 | 0,764 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1000 \times$ tốc độ cho mỗi đơn vị $\ce{H2}$, 1/min | 6,07 | 7,91 | 8,69 | 8,70 | 10,72 | 11,48 | 13,34 | 14,29 |

*Lấy cột đầu và cột cuối.* Bromine tăng $0{,}764/0{,}136 = 5{,}6$ lần. Tốc độ tăng $14{,}29/6{,}07 = 2{,}35$ lần. Và $\sqrt{5{,}6} = 2{,}37$.

*Lấy cả tám.* Độ dốc của $\ln(\text{tốc độ})$ theo $\ln(\text{bromine})$ chính là bậc. Nó là 0,49.

Vậy lúc đầu, bậc theo bromine là một phần hai. Nếu bạn vẽ chính các điểm ấy theo *căn bậc hai* của bromine thì chúng nằm trên một đường thẳng đi qua 0 (@fig:whl-root).
:::

::: figure fig:whl-root {fig=p4-10-root-of-bromine width=0.8}
Cũng tám lúc đầu ấy, theo căn bậc hai của bromine. Đường thẳng đi qua 0, và độ dốc của nó là 0,0167. Số liệu: [@bodenstein1907], Bảng 5.
:::

Nửa bậc có thể có nghĩa gì? Nửa phân tử thì không tham gia được. Nhưng một *nguyên tử* bromine là nửa phân tử. Nếu một số ít phân tử đã mở ra, $\ce{Br2 <=> 2Br}$, thì ở cân bằng $[\mathrm{Br}]^2 = K[\mathrm{Br_2}]$, và do đó $[\mathrm{Br}] = \sqrt{K[\mathrm{Br_2}]}$. Một dấu căn bậc hai trong định luật thì thầm: *có cái gì đó đã tách làm hai.* Bodenstein và Lind đã nghe thấy. Họ viết rằng bromine phản ứng dưới dạng từng nguyên tử, và nửa này của câu đố đã được giải từ năm 1907.

## Một cái phanh trong định luật {#sec:whl-brake-in-law}

Bây giờ hãy đi tiếp dọc theo dãy. Định luật có dấu căn, $r = k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$, đúng ở lúc đầu, rồi phản ứng tụt lại phía sau nó. Hãy lấy độ dốc giữa hai số đọc và chia cho điều mà định luật này hứa hẹn. Trong dãy thứ nhất, bạn được 0,99 ở khoảng một phần tư giờ đầu tiên. Giữa phút 80 và phút 100 nó là 0,66, và ở cuối là 0,45. Có cái gì đó đang ghì phản ứng lại, và mỗi phút nó lại nhiều thêm. Thứ duy nhất tăng lên là sản phẩm.

::: example ex:whl-brake (Có phải là sản phẩm không?)
Nghi ngờ chưa phải là chứng minh. Vì vậy hai nhà hoá học cho một ít sản phẩm vào từ đầu (@fig:whl-opening).

| Lần chạy | $\ce{HBr}$ lúc đầu | $x$ sau 25 min |
| --- | --- | --- |
| 1 | 0 | 0,1194 |
| 2 | 0 | 0,1191 |
| 3 | 0,920 | 0,1068 |
| 4 | 1,250 | 0,0916 |
| 5 | 1,692 | 0,0806 |

Lần chạy 1 và 2 là cùng một lần chạy làm hai lượt, và chúng khác nhau 0,0003. Vậy một hiệu bằng 0,01 là lớn. Các lần chạy 3, 4 và 5 thấp hơn 10, 23 và 32 phần trăm. Mọi thứ khác đều bằng nhau, nên chính hydrogen bromide làm việc ấy. (Với các lần chạy này, chiều thì chắc chắn, còn độ lớn thì không: định luật ở dưới đòi một tác dụng mạnh hơn tác dụng mà chúng có. @sec:the-tables-of-1907 sẽ trở lại chuyện này.)
:::

Nhưng cái phanh này ghì ai? Bromide có thể cản hydrogen hoặc cản bromine. Hãy so hai dãy. Dãy thứ nhất có nhiều hydrogen và ít bromine, còn dãy thứ ba thì ngược lại. Khi lượng sản phẩm *cho mỗi bromine* tăng nhanh thì phản ứng tụt lại nhanh. Khi lượng sản phẩm cho mỗi hydrogen tăng nhanh thì nó chỉ tụt lại một chút. Vậy cái phanh ghì bromine. Sau vài lần thử, họ tìm ra một dạng đúng cho mọi lần chạy.

::: law law:whl-1907 (Định luật năm 1907) {evidence=lab:whl-the-tables-of-1907 lean="none: một định luật tìm ra từ các con số đo được"}
Với $\ce{H2 + Br2 -> 2HBr}$ ở thể khí, giữa khoảng 225 và 301 °C, trong bóng tối, tốc độ là
$$ r = \frac{k\,[\mathrm{H_2}]\,[\mathrm{Br_2}]^{1/2}}{1 + \dfrac{[\mathrm{HBr}]}{10\,[\mathrm{Br_2}]}}. $$ {#eq:whl-1907}
:::

(Bài báo đếm sản phẩm theo cặp, nên ở chỗ ta có số 10 thì nó có số 5. Nó còn đặt số 5 ở một chỗ khác, nên hằng số của nó gấp 5 lần hằng số của ta.)

Hãy đọc phần dưới vạch phân số bằng lời. Khi bromide nhiều gấp mười lần bromine thì tổng là 2, và phản ứng chạy với một nửa tốc độ. *Mười trên một, và một nửa tốc độ đã mất.* Và hãy để ý xem trong định luật không có gì: không có số hạng nào của bromide mang dấu trừ. Nó không lấy đi cái gì. Nó *chia*.

::: example ex:whl-one-series (Tám điểm, một hằng số)
@eq:whl-1907 có đi theo dãy thứ nhất không? Ở 301,3 °C, tất cả các lần chạy gộp lại cho bài báo $k$ = 0,0856 theo đơn vị riêng của nó. Hãy bắt đầu ở $x = 0$ và để định luật đi tới bằng những bước thời gian nhỏ.

| Thời gian, min | 14,5 | 24,5 | 34,5 | 49,5 | 79,5 | 99,5 | 124,5 | 149,5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ đo được | 0,0669 | 0,0985 | 0,1262 | 0,1644 | 0,2093 | 0,2306 | 0,2502 | 0,2619 |
| $x$ theo định luật | 0,0654 | 0,1004 | 0,1292 | 0,1635 | 0,2098 | 0,2299 | 0,2475 | 0,2595 |
| $x$ khi không có phanh | 0,0670 | 0,1043 | 0,1360 | 0,1749 | 0,2302 | 0,2551 | 0,2764 | 0,2890 |

Khoảng cách lớn nhất là 0,003, chừng một phần trăm của lượng có thể phản ứng. Không có phanh thì điểm cuối sẽ là 0,289 thay cho 0,262, xa gấp chín lần.
:::

Các con số này biết rõ số 10 đến mức nào? Bạn có thể thử trong @fig:whl-fit. Hãy dời hằng số của phanh cho đến khi đường cong gặp tám điểm.

::: figure fig:whl-fit {fig=p4-10-fit-the-brake width=1 interactive=fit-the-brake}
Dãy thứ nhất với ba đường: một cái phanh quá mạnh (2), cái phanh của bài báo (10), và không có phanh. Trên trang web, bạn tự dời con số. Các điểm: [@bodenstein1907], Bảng 4.
:::

Bạn sẽ thấy rằng 9 hay 12 cũng tốt gần như 10. Với cả 64 số đọc ở nhiệt độ này, con số tốt nhất là 11, và với 10 thì khoảng cách điển hình chỉ lớn hơn một chút (0,0026 so với 0,0025). Vậy hãy nói *khoảng mười*. Bài báo in 5,00, tức là 10,0 theo cách đếm của ta, và hai chữ số 0 ấy hứa hẹn quá nhiều.

## Cái gì làm nó chậm lại, cái gì không {#sec:whl-what-slows}

Hay là chất khí lạ nào cũng cản đường? Họ cũng đã thử điều đó. @fig:whl-list có kết quả. Hơi nước, không khí và hơi của một chất lỏng nặng không làm gì cả. Thêm thuỷ tinh vào bình cũng không làm gì cả. Chỉ có hydrogen bromide làm phản ứng chậm lại, và iodine còn làm mạnh hơn.

::: figure fig:whl-list {fig=p4-10-iodine-is-a-stronger-brake width=1}
Cái gì đã được thêm vào, và nó đã làm gì. Phân tử nặng hay nhẹ không quan trọng: carbon tetrachloride nặng gần gấp đôi hydrogen bromide. Số liệu: [@bodenstein1907], Bảng 13 và trang 175.
:::

Vậy đây là tất cả những gì người ta biết vào năm 1907. Tốc độ tỉ lệ với căn bậc hai của bromine. Sản phẩm là một cái phanh, và thêm bromine thì phanh lỏng ra. Iodine cũng là một cái phanh. Không ai nói được vì sao.

Hãy dừng ở đây một phút và tự thử. *Những giai đoạn nào của nguyên tử và phân tử sẽ cho một định luật như thế này?*

::: check chk:the-strange-law
1. Bạn bắt đầu với hydrogen gấp đôi và bromine gấp bốn. Lúc đầu phản ứng nhanh gấp bao nhiêu lần?
2. Ở một lúc nào đó, bromide nhiều gấp năm lần bromine. Phản ứng còn bao nhiêu phần của tốc độ khi không có phanh?
3. Định luật của một phản ứng có chạy ngược thì có một số hạng mang dấu trừ. Định luật năm 1907 có một cái tổng ở dưới vạch phân số. Nếu bạn đợi đủ lâu, hai phản ứng ấy kết thúc khác nhau thế nào?
4. Hãy đọc bậc từ @fig:whl-check-half.
:::

::: figure fig:whl-check-half {fig=p4-10-check-order-half width=0.8}
Dành cho câu hỏi 4 của phần tự kiểm tra. Tốc độ lúc đầu theo nồng độ của một chất tự đặt ra. Cả hai trục đều tăng theo từng lần gấp.
:::
