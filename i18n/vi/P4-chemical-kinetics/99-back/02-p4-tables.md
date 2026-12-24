---
title: Các bảng
source: content/P4-chemical-kinetics/99-back/02-p4-tables.md
source_hash: 0cd94320
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những công thức và con số trở lại trong nhiều chương. Công thức nào cũng có điều kiện để nó đúng, và con số nào cũng có nhiệt độ của nó. Nếu một cuốn sách khác cho bạn một hằng số khác, trước hết hãy xem phương trình đi với nó. Tốc độ có thể tính cho một phân tử hoặc cho hai phân tử, và đó là một hệ số hai.

## Các bậc trong một cái nhìn {#sec:p4-table-orders}

Một chất mất dần theo $-\mathrm{d}c/\mathrm{d}t = kc^n$, và lúc đầu nó có nồng độ $c_0$.

| Bậc | Còn lại | Chu kì bán huỷ | $k\,c_0^{\,n-1}$ nhân chu kì bán huỷ | Chu kì bán huỷ thứ hai chia cho thứ nhất | Đơn vị của $k$ |
| --- | --- | --- | --: | --: | --- |
| 0 | $c_0 - kt$ | $c_0/(2k)$ | 0,5 | 0,5 | mol/(L s) |
| 1/2 | $(\sqrt{c_0} - kt/2)^2$ | $0{,}586\sqrt{c_0}/k$ | 0,586 | 0,707 | (mol/L)$^{1/2}$/s |
| 1 | $c_0\,\mathrm{e}^{-kt}$ | $\ln 2/k$ | 0,693 | 1 | 1/s |
| 3/2 | $c_0/(1 + kt\sqrt{c_0}/2)^2$ | $0{,}828/(k\sqrt{c_0})$ | 0,828 | 1,41 | (L/mol)$^{1/2}$/s |
| 2 | $c_0/(1 + kc_0t)$ | $1/(kc_0)$ | 1 | 2 | L/(mol s) |
| 3 | $c_0/\sqrt{1 + 2kc_0^2t}$ | $3/(2kc_0^2)$ | 1,5 | 4 | L²/(mol² s) |

Chu kì bán huỷ thứ hai đi từ một nửa đến một phần tư. Tỉ số của nó với chu kì thứ nhất là $2^{n-1}$ cho mọi bậc, nên hai lần còn một nửa đủ cho biết bậc (@eq:fad-order-from-halves). Các bậc dưới một có lúc kết thúc, còn các bậc khác chỉ tắt dần.

## Các công thức và khi nào chúng đúng {#sec:p4-table-formulas}

Hãy đọc cột cuối trước. Phần tóm tắt của các chương có nhiều công thức hơn bảng này.

| Công thức | Số | Đúng khi |
| ------------------------------ | -------------- | ------------------------------ |
| $r = \frac{1}{V}\frac{\mathrm{d}\xi}{\mathrm{d}t}$ | @eq:rat-rate | có một phương trình, và hỗn hợp ở đâu cũng như nhau |
| $\frac{S_\infty - S}{S_\infty - S_0} = \frac{\xi_\infty - \xi}{\xi_\infty}$ | @eq:rat-linear-signal | tín hiệu là một tổng, có một phương trình, biết lúc cuối |
| $c^{1-n} = c_0^{1-n} + (n-1)kt$ | @eq:fad-any-order | một chất mất dần, $n \ne 1$, một A trong phương trình |
| $k' = k[\ce{B}]_0^{\,m}$ | @eq:fad-k-prime | B dư nhiều |
| $\ln\frac{[\ce{B}]}{[\ce{A}]} = \ln\frac{[\ce{B}]_0}{[\ce{A}]_0} + kDt$ | @eq:fad-two-partners | bậc một theo mỗi chất, một đổi một, $D = [\ce{B}]_0 - [\ce{A}]_0$ khác 0 |
| $x(t) = E - A\,\mathrm{e}^{-kt}$ | @eq:hon-free-end | bậc một, tín hiệu là một tổng |
| $u_z^2 = \alpha^2 u_a^2 + \beta^2 u_b^2 + 2\alpha\beta\,r\,u_a u_b$ | @eq:hon-tied-numbers | các thừa số cố định; ở đây $r$ là một độ tương quan |
| $r = k\,[\mathrm{A}][\mathrm{B}]$ | @eq:ste-rate-of-a-step | *một giai đoạn sơ cấp*, và các hạt phân bố ngẫu nhiên |
| $\mathrm{d}c_i/\mathrm{d}t = \sum_j \nu_{ij} r_j$ | @eq:ste-equations-from-steps | thể tích không đổi, và danh sách giai đoạn đầy đủ |
| $k_1/k_{-1} = K$ | @eq:ste-k-from-two-rates | một giai đoạn, một nhiệt độ, $K$ viết theo nồng độ |
| $k = A\,\mathrm{e}^{-E_\mathrm{a}/(RT)}$ | @eq:war-arrhenius | vẫn cùng một giai đoạn quyết định, trên một khoảng nhiệt độ không quá dài |
| $E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T}$ | @eq:war-measured-slope | luôn luôn: đó là một định nghĩa |
| $E_\mathrm{a} = \Delta H^\circ + E_2$ | @eq:war-composite | một cân bằng nhanh đứng trước giai đoạn chậm |
| lượng tồn = dòng × thời gian ở lại trung bình | @eq:nev-stock | một thời gian dài, hoặc một dòng ít thay đổi trong một lần ở lại |
| $k = \frac{k_1k_2}{k_{-1} + k_2}$ | @eq:nev-whole | chất nấp bên trong ít so với A, và lúc bắt đầu đã qua |
| $k_\text{all} = \sigma\bar v_\mathrm{r}N_\mathrm{A}$ | @eq:hit-k-all | một chất khí trong đó lần chạm nào cũng có tác dụng và không có gì kéo |
| $k = \sigma\bar v_\mathrm{r}N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}$ | @eq:hit-line-of-centres | các quả cầu cứng có một ngưỡng, ở trạng thái cân bằng |
| $k = \kappa\frac{k_\mathrm{B}T}{h}(c^\circ)^{1-m}\mathrm{e}^{\Delta S^\ddagger/R}\mathrm{e}^{-\Delta H^\ddagger/RT}$ | @eq:pas-eyring | đỉnh cân bằng với thung lũng; không có đường hầm; $\kappa$ cho những phân tử quay lại |
| $\Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}$ | @eq:pas-height | một giai đoạn, một phân tử, $\kappa = 1$ |
| $E_\mathrm{a} = \Delta H^\ddagger + RT$ | @eq:pas-link | một phân tử, hoặc một giai đoạn bất kì trong dung dịch |
| $\frac{1}{k} = \frac{1}{k_\infty} + \frac{1}{k_0[\mathrm{M}]}$ | @eq:alo-lindemann | mọi phân tử nóng đều giống nhau, mà thật ra chúng không giống nhau |
| $N_\mathrm{c} = r/r_\mathrm{i}$ | @eq:whl-chain-length | một dây chuyền ở trạng thái dừng |
| $k' = k_0 + k_\mathrm{c}[\mathrm{C}]$ | @eq:hel-ways-add | các con đường không cản trở nhau |
| $r_0 = \frac{r_\mathrm{max}[\mathrm{S}]_0}{K_\mathrm{M} + [\mathrm{S}]_0}$ | @eq:hel-briggs-haldane | ít enzyme, khoảnh khắc đầu đã qua, vẫn còn là lúc đầu |
| $\theta = \frac{Kp}{1 + Kp}$ | @eq:hel-theta | các chỗ như nhau, mỗi chỗ một khách, các khách không ảnh hưởng đến nhau |
| $k_\mathrm{D} = 8RT/(3\eta)$ | @eq:cro-limit | hai quả cầu cùng kích thước, không có điện tích, lần chạm nào cũng có tác dụng |
| $1/k = 1/k_\mathrm{D} + 1/k_\mathrm{act}$ | @eq:cro-way-and-act | trong chất lỏng, dòng chảy ổn định |
| $\lg(k/k_0) = 1{,}02\,z_\mathrm{A}z_\mathrm{B}\sqrt I/(1 + \sqrt I)$ | @eq:cro-salt | nước ở 25 °C, $I$ đến khoảng 0,1 mol/L |
| $1/\tau = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}$ | @eq:jum-relaxation | $\ce{A + B <=> C}$, cú đẩy nhỏ, nồng độ ở trạng thái nghỉ mới |
| $\mathrm{d}G/\mathrm{d}t < 0$ | @eq:osc-only-down | bình kín, nhiệt độ và áp suất không đổi, có gì đó đang phản ứng |
| $x = k_4[\ce{H2O2}]/(k_3[\ce{I-}])$ | @eq:clo-x | ngã rẽ của chiếc đồng hồ, có hai chất tham gia |

## Các quy tắc cho một danh sách giai đoạn {#sec:p4-table-rules}

- Một giai đoạn sơ cấp có đúng cái bậc mà hình vẽ của nó cho thấy. Một phân tử thì bậc một, và hai phân tử gặp nhau thì bậc hai.
- Tốc độ thay đổi của một chất là một tổng qua mọi giai đoạn: số hạt của nó trong giai đoạn nhân với tốc độ của giai đoạn.
- Ở trạng thái cân bằng, từng giai đoạn một chạy chiều thuận nhiều lần như chiều nghịch. Trong một vòng kín các giai đoạn, không phải mọi hằng số đều tự do (@eq:ste-ring).
- Ở trạng thái dừng, chất nấp bên trong được tạo ra nhanh đúng bằng nó bị dùng hết. Muốn vậy phải có một ít thời gian để bắt đầu, và chất ấy phải chỉ ở lại một lúc ngắn, để lượng của nó ít so với A.
- Danh sách nào cho một định luật khác với định luật đo được thì đã chết. Danh sách nào cho định luật đúng thì chưa được chứng minh.

## Thêm mười độ {#sec:p4-table-ten-degrees}

Bảng cho hệ số của $k$, tính từ @eq:war-factor.

| $E_\mathrm{a}$, kJ/mol | 0 đến 10 °C | 25 đến 35 °C | 200 đến 210 °C |
| --: | --: | --: | --: |
| 30 | 1,59 | 1,48 | 1,17 |
| 53 | 2,28 | 2,00 | 1,32 |
| 80 | 3,47 | 2,85 | 1,52 |
| 103 | 4,96 | 3,85 | 1,72 |
| 170 | 14,1 | 9,3 | 2,45 |

Muốn có hệ số 2 từ 25 lên 35 °C thì cần 52,9 kJ/mol, và muốn có hệ số 3 thì cần 83,9. "Cứ thêm mười độ thì nhanh gấp đôi" là một quy tắc cho riêng độ cao này, ở gần riêng nhiệt độ này.

## Từ một thời gian đến một độ cao {#sec:p4-table-heights}

Bảng dành cho một phân tử qua một con đèo ở 25 °C, với $k_\mathrm{B}T/h = 6{,}21 \times 10^{12}$ mỗi giây và $\kappa = 1$ (@eq:pas-height). Thời gian ở đây là thời gian chờ trung bình $1/k$. Nếu bạn biết chu kì bán huỷ chứ không biết thời gian chờ trung bình, hãy cộng thêm 0,9 kJ/mol vào độ cao đứng dưới thời gian ấy.

| Thời gian chờ trung bình | 1 ns | 1 ms | 1 s | 1 giờ | 1 ngày | 1 năm | tuổi của Trái Đất |
| --- | --: | --: | --: | --: | --: | --: | --: |
| độ cao, kJ/mol | 21,7 | 55,9 | 73,0 | 93,3 | 101,2 | 115,8 | 171,0 |

Hằng số gấp 2 lần ứng với 1,72 kJ/mol, và gấp 10 lần ứng với 5,71.

## Nhanh nhất là bao nhiêu? {#sec:p4-table-limits}

Mọi giá trị đều ở 25 °C.

| Ở đâu | Giới hạn | Làm sao ta biết |
| --- | --- | --- |
| hai phân tử nhỏ trong chất khí, cuộc gặp nào cũng có tác dụng | khoảng $1{,}7 \times 10^{11}$ L/(mol s) | tính cho nitơ (@eq:hit-k-all) |
| hai hạt trong nước | $7{,}4 \times 10^{9}$ L/(mol s) | tính ra (@eq:cro-limit) |
| $\ce{H+}$ với $\ce{OH-}$ trong nước | $1{,}4 \times 10^{11}$ L/(mol s) | đo được [@eigen1967] |
| một phân tử qua một con đèo không có độ cao | $6{,}21 \times 10^{12}$ mỗi giây | tính ra (@sec:pas-the-number) |

Một hằng số vượt quá giới hạn của nó không phải là một phát minh. Trước hết hãy xem lại đơn vị, rồi đến các điện tích.

## Chất khí của năm 1921 {#sec:p4-table-n2o5}

$\ce{N2O5}$ trở lại trong chín của mười lăm chương. Mọi giá trị là của phản ứng $\ce{N2O5 -> 2NO2 + 1/2O2}$, lấy từ bài báo của Daniels và Johnston [@daniels1921], còn các phép khớp là của chúng tôi.

| Cái gì | Giá trị |
| --- | --- |
| lần chạy 26, ở 55 °C | lúc đầu 44,17 kPa, $k$ = 0,0900 mỗi phút = $1{,}50 \times 10^{-3}$ mỗi giây |
| độ dốc từ sáu nhiệt độ, trọng số bằng nhau | 103,1 ± 0,5 kJ/mol |
| độ dốc từ năm nhiệt độ của chất khí | 103,6 ± 1,0 kJ/mol, với $\ln(A\,\mathrm{s})$ = 31,5 ± 0,4 |

Nhiệt độ thứ sáu là 0 °C, và ở đó pentoxide là chất rắn. Mỗi chương nói nó lấy độ dốc nào trong hai độ dốc ấy.

## Phương pháp nào cho thời gian nào? {#sec:p4-table-methods}

| Chuyện xảy ra trong | Bạn có thể dùng | Nó bắt đầu bằng | Đồng hồ là | Đọc |
| --- | --- | --- | --- | --- |
| nhiều ngày và lâu hơn | các bình kín trong một bể, mở lần lượt từng bình | hơi ấm | một tờ lịch | @sec:the-iodide-of-1899 |
| nhiều phút và nhiều giờ | một cái cân, một áp kế, một màu | việc trộn | đồng hồ treo tường | @sec:from-a-signal-to-an-amount |
| nhiều giây | một đoạn phim về cái cốc | việc trộn | các hình của đoạn phim | @sec:the-cup-on-the-scale |
| xuống đến khoảng 1 ms | một dòng chảy, hoặc một dòng dừng lại | việc trộn | một chiều dài, hoặc một cảm biến | @sec:jum-stream-is-the-clock |
| xuống đến khoảng một micrôgiây | một cú đẩy nhỏ lên hỗn hợp đang nghỉ | một cú nhảy của nhiệt độ, áp suất hoặc điện trường | mạch điện tử | @sec:jum-three-pushes |
| xuống đến cỡ micrôgiây | hai ngọn đèn | một chớp sáng | độ trễ của ngọn đèn thứ hai | @sec:jum-two-flashes |
| xuống đến khoảng 10 fs | hai chớp sáng của một laser và một cái gương | một chớp sáng | một quãng đường của ánh sáng | @sec:jum-longer-way |

Các giới hạn đã được làm tròn. Dụng cụ nào cũng giấu một điều gì đó, và thời gian chết của nó là điều đầu tiên phải hỏi (@sec:jum-dead-time).

## Những con người và việc họ làm {#sec:p4-table-people}

Các câu chuyện và nguồn của chúng nằm trong phần ghi chú của các chương. Về một số người trong bảng, chúng tôi chỉ đọc một tên bài, một phần tóm tắt, hoặc những gì người khác viết về họ. Phần ghi chú nói rõ ở đâu là như vậy.

| Ai | Việc gì | Chương |
| --- | --- | --: |
| Ludwig Wilhelmy | 1850: đường mía trong nước có acid, và định luật tốc độ đầu tiên mà chúng ta gọi tên | 1, 2 |
| Svante Arrhenius | 1889: một phần nhỏ của đường ở dạng "hoạt động", và hơi ấm làm phần ấy lớn lên | 5 |
| Max Bodenstein | 1899: hydrogen iodide theo cả hai chiều; 1907, cùng Samuel Lind: định luật kì lạ của hydrogen bromide | 4, 10 |
| C. S. Hudson | 1907: acid, base và nước trong một tổng | 11 |
| David Chapman, L. K. Underhill | 1913: với một chất nấp bên trong, phần thêm vào bằng phần mất đi; Max Bodenstein cũng viết điều ấy trong cùng năm | 6 |
| Leonor Michaelis, Maud Menten | 1913: một enzyme đã đầy | 11 |
| Max Trautz, William Lewis | 1916 và 1918: hằng số tốc độ tính từ kích thước của phân tử | 7 |
| Marian Smoluchowski | 1918, sau khi ông mất: dòng chảy đến một quả cầu, giới hạn tốc độ trong chất lỏng | 12 |
| Jens Anton Christiansen | 1919: hỏi nguyên tử hydrogen đi đâu, và tìm ra bánh xe | 10 |
| Farrington Daniels, Elmer Johnston | 1921: áp suất trên $\ce{N2O5}$, in ra mọi số đọc | 1, 3, 5 |
| Alfred Lotka | 1910 và 1920: những phương trình dao động | 14 |
| William Bray | 1921: hydrogen peroxide và iodate, một phản ứng dao động trong một dung dịch | 14 |
| Frederick Lindemann | 1922: một phân tử nhận năng lượng từ một cú va chạm rồi đợi | 9 |
| Hamilton Hartridge, Francis Roughton | 1923: một chiều dài là một thời gian | 13 |
| G. E. Briggs, J. B. S. Haldane | 1925: cũng đường cong ấy của enzyme, mà không cần một cân bằng nhanh | 11 |
| E. A. Guggenheim | 1926: một hằng số mà không cần biết lúc cuối của lần chạy | 3 |
| Cyril Hinshelwood | 1926: nhiều lò xo; 1929: một cuốn sách về động học của chất khí | 9, 10, 11 |
| O. K. Rice, Herman Ramsperger, Louis Kassel | 1927 và 1928: năng lượng đi lang thang trong một phân tử | 9 |
| Richard Tolman | 1920: một độ dốc có nghĩa gì; 1930, cùng Ramsperger: một bảng số mà hai người không hiểu nổi | 5, 9 |
| James Franck, Eugene Rabinowitch | 1934: hai hạt trong một cái lồng | 12 |
| Henry Eyring, Meredith Evans, Michael Polanyi | 1935: đếm ở con đèo | 8 |
| Hendrik Kramers | 1940: những phân tử quay lại | 8 |
| Ronald Norrish, George Porter | 1949: một chớp sáng tạo ra, chớp sáng thứ hai nhìn | 13 |
| Harold Johnston | khoảng 1950, cùng Mills: vì sao các con số của năm 1930 chẳng khớp với gì | 9 |
| Boris Belousov, Anatol Zhabotinsky | từ 1951, và từ 1961: một hỗn hợp cứ tới rồi lui | 14 |
| Manfred Eigen | 1954: một cú đẩy nhỏ, và nước trong 36 micrôgiây | 12, 13 |
| Richard Field, Endre Körös, Richard Noyes | 1972: các giai đoạn của hỗn hợp ấy; 1974, Field và Noyes: một mô hình có chu trình giới hạn | 14 |
| Ahmed Zewail | một liên kết mở ra, nhìn bằng những chớp sáng; giải Nobel năm 1999 | 13 |

Gần như tất cả họ là đàn ông từ châu Âu và Bắc Mĩ. Điều đó cho biết hồi ấy ai được làm việc trong phòng thí nghiệm, và các cuốn sách đã giữ lại tên của những ai. Nó không cho biết ai làm được việc này.
