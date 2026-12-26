---
title: Tổng của các trạng thái
source: content/Q1-quantum-chemistry/03-states-and-operators/04-sums-of-states.md
source_hash: dc5d41be
translator: agent:vi-2026-12
reviewed_by: ""
---

Các mức thì đứng yên. Nhưng trên đời vẫn có chuyện xảy ra: một electron nhảy, một liên kết đứt, ánh sáng sinh ra. Chuyển động từ đâu mà có, nếu mức nào cũng nằm yên?

## Hai cái kim, hai tốc độ {#sec:ope-two-hands}

Định luật về thời gian có một tính chất mà bạn đã biết từ các sợi dây. Nếu hai hàm tuân theo nó thì tổng của chúng cũng tuân theo nó (@def:wav-superposition trong F1). Vậy không có gì cấm một trạng thái gồm một nửa là mức 1 và một nửa là mức 2.

Lấy cái hộp 1 nm và cộng hai mức với phần bằng nhau:
$$ \Psi = \frac{1}{\sqrt2}\left(\psi_1\,\mathrm{e}^{-\mathrm{i}E_1t/\hbar} + \psi_2\,\mathrm{e}^{-\mathrm{i}E_2t/\hbar}\right). $$ {#eq:ope-sum-of-two}

Thừa số $1/\sqrt2$ giữ cho diện tích dưới đường bình phương bằng một. Mỗi phần mang theo cái kim của mình, và kim thứ hai quay nhanh gấp bốn. Lúc đầu, cả hai kim chỉ cùng một hướng. Rồi kim nhanh chạy trước. Sau một lúc, nó đã hơn nửa vòng, và hai kim chỉ ngược nhau. Lại sau chừng ấy thời gian nữa, nó đã hơn trọn một vòng, và hai kim lại cùng hướng (@fig:ope-hands-of-two-states).

::: figure fig:ope-hands-of-two-states {fig=q1-03-hands-of-two-states width=1}
Kim của mức 1 và mức 2 vào năm thời điểm. Điều đáng kể là góc giữa hai kim. Nó đi hết một vòng sau 3,67 fs, dù lúc ấy chưa kim nào về lại chỗ xuất phát.
:::

Trong lúc ấy, đám mây làm gì? Lúc đầu, hai hàm được cộng với cùng một dấu. Ở nửa trái, cả hai đều dương, và tổng cao. Ở nửa phải, mức 2 âm, và chúng gần như triệt tiêu nhau. Vậy electron ở nửa trái. Khi hai kim chỉ ngược nhau, mức 2 đã đổi dấu so với mức 1, và bây giờ nửa phải lại cao. Đám mây đã sang bên kia.

::: derivation der:ope-swing (Đám mây của hai mức) {lean="none: bình phương của một tổng gồm hai cái kim"}
Nhân $\Psi$ với bản có dấu sao của nó. Hai số hạng bình phương thì thấy ngay, còn hai số hạng trộn là hai cái kim quay ngược chiều nhau. Cộng lại, chúng là hai lần một hàm cosin:
$$ \lvert\Psi\rvert^2 = \tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\cos\frac{(E_2 - E_1)t}{\hbar}. $$ {#eq:ope-swing}
Chỉ có số hạng cuối biết đến thời gian. Nó trở về lúc đầu sau
$$ t_\mathrm{s} = \frac{h}{E_2 - E_1}. $$ {#eq:ope-swing-time}
:::

Hãy xem trong công thức cuối có gì. Một *hiệu* của hai năng lượng. Số không của năng lượng đã tự mất đi, như lời nhận xét ở @sec:ope-stands-still đã hứa.

::: example ex:ope-slosh (Một lượt đung đưa trong hộp 1 nm)
Hai mức cách nhau $1{,}504 - 0{,}376 = 1{,}128$ eV. Một lượt đung đưa mất
$$ t_\mathrm{s} = \frac{\const[6]{h}}{\qty{1.128}{eV}} = \qty{3.67}{fs}. $$
Vị trí trung bình đi xa đến đâu? Nó đung đưa quanh chỗ chính giữa, ra mỗi bên $16L/9\pi^2$, tức là
$$ \frac{16 \times \qty{1}{nm}}{9\pi^2} = \qty{0.180}{nm}. $$
Vậy nó đi từ 0,320 đến 0,680 nm rồi trở về. Lúc đầu, electron ở nửa trái với xác suất 92 %.
:::

::: figure fig:ope-cloud-that-swings {fig=q1-03-cloud-that-swings width=0.95 interactive=cloud-that-swings}
Đám mây của tổng vào năm thời điểm trong một lượt đung đưa. Dấu nhỏ là vị trí trung bình. Trên trang web, bạn cho nó chạy và thay đổi các phần góp.
:::

Một đám mây điện tích đung đưa là một cái ăng ten nhỏ. Tần số của nó là một chia cho 3,67 fs, 273 THz. Mà ánh sáng nâng một electron từ mức 1 lên mức 2 có $h\nu = E_2 - E_1$, cũng là 273 THz. Đám mây đung đưa và ánh sáng giữ cùng một nhịp. Đó là lí do vì sao ánh sáng có đúng màu đưa được một electron từ mức này sang mức khác, và P5 sống nhờ điều ấy.

## Có ai thấy một lượt đung đưa như thế chưa? {#sec:ope-seen-swing}

Rồi, trong krypton. Khi một chớp sáng mạnh và ngắn giật một electron ra khỏi nguyên tử krypton, ion còn lại có thể ở trong một tổng của hai trạng thái. Năng lượng của chúng cách nhau 0,666 eV [@kramida2024]. Với số này, @eq:ope-swing-time cho
$$ t_\mathrm{s} = \frac{\const[6]{h}}{\qty{0.666}{eV}} = \qty{6.21}{fs}. $$

::: experiment xp:ope-krypton (Các electron đúng giờ)
Năm 2010, một nhóm ở Garching, Berkeley và những nơi khác theo dõi các ion như thế bằng một chớp thứ hai, ngắn hơn một femtô giây. Từ phần ánh sáng mà các ion lấy đi khỏi chớp này, họ đọc ra trạng thái của ion. Khi thay đổi khoảng thời gian giữa hai chớp, họ thấy các electron chuyển động, từng bước ngắn hơn một femtô giây, và suốt mấy femtô giây liền [@goulielmakis2010].
:::

Đồng hồ của các electron là có thật.

## Hỏi năng lượng thì được gì? {#sec:ope-one-energy}

Trở lại với tổng ở trong hộp. Năng lượng của nó là bao nhiêu? Bạn có thể nói 0,940 eV, trung bình của 0,376 và 1,504. Bây giờ hãy đo nó, với một electron.

Bạn sẽ được 0,376 eV hoặc 1,504 eV. Không bao giờ bạn được 0,940 (@fig:ope-one-energy-each-time). Một phép đo năng lượng không có câu trả lời nào khác ngoài các mức. Ra số nào trong hai số ấy thì không ai nói trước được. Nếu bạn đo nhiều electron ở cùng một trạng thái, mỗi câu trả lời đến trong một nửa số lần, và *trung bình* của cả danh sách là 0,940 eV.

::: figure fig:ope-one-energy-each-time {fig=q1-03-one-energy-each-time width=0.95}
Một trăm năng lượng, đo lần lượt trên những cái hộp ở cùng một tổng của mức 1 và mức 2. Do một chương trình vẽ. Đường nét đứt là trung bình của một trăm số, và không dấu nào nằm trên nó.
:::

Điều này người ta cũng đã làm với từng hạt một.

::: experiment xp:ope-one-ion (Một ion thuỷ ngân)
Năm 1993, một nhóm giữ một ion thuỷ ngân (mercury) trong một cái bẫy, và đưa nó vào một tổng của hai trạng thái của nó, với các phần góp do họ chọn. Với một ion, kết quả của phép đo không chắc chắn, trừ khi một trong hai phần góp bằng không. Nó kém chắc chắn nhất khi hai phần góp bằng nhau [@itano1993].
:::

## Phần góp là một diện tích {#sec:ope-share-area}

Trong tổng của ta, các phần góp đã cho sẵn. Nhưng nếu ai đó đưa cho bạn một hàm, và bạn muốn biết trong đó có bao nhiêu của mỗi mức thì sao?

F1 đã làm việc này với các mũi tên. Phần của một mũi tên dọc theo một hướng là cái bóng của nó, và bạn tính bóng ấy bằng một tích (@sec:eig-shadows). Ở đây, các hướng là các mức của cái hộp. Chúng vuông góc với nhau, mỗi hướng có độ dài bằng một, và tích là một diện tích. Vậy phần góp của mức $j$ trong $\psi$ là
$$ c_j = \int \psi_j\,\psi\,\mathrm{d}x. $$ {#eq:ope-share}

Vì sao làm thế lại được? Viết $\psi = c_1\psi_1 + c_2\psi_2 + c_3\psi_3 + \cdots$ rồi nhân với $\psi_2$. Lấy diện tích. Theo @eq:ope-orthogonal, mọi tích của hai mức khác nhau đều cho số không. Chỉ còn lại $c_2$.

::: figure fig:ope-share-as-an-area {fig=q1-03-share-as-an-area width=0.95}
Tích của parabol với mức 1, mức 2 và mức 3. Diện tích dưới tích thứ nhất gần bằng một. Tích thứ hai có diện tích ở dưới trục bằng ở trên trục. Ở tích thứ ba còn dư lại một chút.
:::

::: example ex:ope-parabola-in-parts (Parabol tách thành các phần)
Parabol của @ex:ope-parabola-energy, sau khi chuẩn hoá, cho ba diện tích:
$$ c_1 = \qty{0.99928}{}, \qquad c_2 = 0, \qquad c_3 = \qty{0.03701}{}. $$
Mọi phần góp có số chẵn đều bằng không, vì nhìn từ trái hay từ phải, parabol đều như nhau. Với số lẻ, diện tích là $c_j = 8\sqrt{15}/(j\pi)^3$. Các bình phương là
$$ c_1^2 = \left(\frac{8\sqrt{15}}{\pi^3}\right)^2 = \qty{0.9986}{}, $$
và 0,0014 cho mức 3. Mức 5 có 0,00006.
:::

Vậy 99,86 % của parabol là mức 1. Tổng của mọi bình phương bằng một. Trông như thể các bình phương là những xác suất, và điều này mời ta thử. Nếu $c_j^2$ là xác suất của năng lượng $E_j$, thì năng lượng trung bình phải là tổng của xác suất nhân với năng lượng. Với $E_j = 0{,}376\,j^2$ eV trong cái hộp của ta, các số hạng là:

| Mức | Xác suất | Năng lượng, eV | Tích, eV |
| ---: | ---: | ---: | ---: |
| 1 | 0,99856 | 0,376 | 0,37549 |
| 3 | 0,00137 | 3,384 | 0,00464 |
| 5 | 0,00006 | 9,401 | 0,00060 |
| từ 7 trở lên | 0,00001 | | 0,00027 |
| tất cả | 1 | | 0,3810 |

Diện tích có toán tử đã cho 0,381 eV, ở @ex:ope-parabola-energy. Hai con đường, một con số. Quy tắc cho trung bình và quy tắc cho các phần góp thuộc về nhau.

::: law law:ope-shares (Xác suất của một kết quả) {evidence=xp:ope-one-ion lean="none: một định luật của tự nhiên, kiểm tra bằng cách đếm"}
Viết một trạng thái đã chuẩn hoá thành tổng của các hàm riêng của một toán tử, $\psi = \sum_j c_j\psi_j$. Phép đo đại lượng ấy cho một trong các giá trị riêng. Xác suất của giá trị riêng $a_j$ là
$$ P_j = \lvert c_j\rvert^2. $$ {#eq:ope-chance-of-result}
Nếu mấy hàm riêng có cùng giá trị riêng thì các xác suất của chúng cộng lại.
:::

Nó có tên là *quy tắc Born*, theo tên Max Born. Các chấm trên màn là một trường hợp của nó, với đại lượng là vị trí. Ở đó, các kết quả nằm sát nhau không có khe hở, nên tổng là một diện tích.

::: figure fig:ope-parabola-in-parts {fig=q1-03-parabola-in-parts width=0.95}
Trái: parabol và mức 1, gần như không phân biệt được, và hiệu của chúng, phóng to năm mươi lần. Phải: xác suất của các mức 1, 3 và 5, trên một thang luỹ thừa của mười.
:::

Lật ngược ý tưởng này, và bạn có thể *xây*. Hình nào bằng không ở hai bức tường cũng là tổng của các mức, miễn là bạn dùng đủ nhiều mức. Một ngọn đồi thoải cần hai hay ba mức. Một cái góc cần nhiều mức (@fig:ope-sum-of-ten-functions). Đó cũng là cách mà F1 làm ra một sóng vuông từ các hàm sin (@sec:wav-square).

::: figure fig:ope-sum-of-ten-functions {fig=q1-03-sum-of-ten-functions width=0.95 interactive=sum-of-ten-functions}
Một cái lều, xây từ các mức của cái hộp: với một, hai và mười mức. Trên trang web, bạn tự đặt từng phần góp và thấy năng lượng trung bình của trạng thái mình làm ra.
:::

## Sau phép đo {#sec:ope-after}

Bạn đã đo năng lượng của một electron và được 1,504 eV. Hãy đo lại ngay. Bạn được 1,504 eV, và lại 1,504 eV, hỏi bao nhiêu lần cũng thế. Cái tổng đã mất. Bây giờ electron ở mức 2, và mức 1 không để lại dấu vết nào (@fig:ope-measure-and-after).

::: figure fig:ope-measure-and-after {fig=q1-03-measure-and-after width=0.95}
Trước: một tổng của hai mức, có đám mây đung đưa. Phép đo năng lượng cho một trong hai kết quả. Sau: mức ứng với kết quả ấy, và đám mây của nó đứng yên.
:::

Vậy phép đo không chỉ là một cái nhìn. Thường thì nó làm trạng thái đổi khác. Chính ở đây mà xác suất bước vào. Giữa hai phép đo, @eq:ope-time không để cho sự may rủi chút gì: từ trạng thái bây giờ, nó định sẵn trạng thái sau mười femtô giây nữa. Định luật trơn tru và cú nhảy đột ngột đi với nhau thế nào là một câu hỏi còn bỏ ngỏ, và người ta đã tranh luận về nó một trăm năm nay. Các con số không phụ thuộc vào câu trả lời.

## Góc cũng đáng kể {#sec:ope-angle-counts}

Hãy lấy tổng với dấu trừ: $\psi_1 - \psi_2$, chia cho $\sqrt2$. Các phần góp là $1/\sqrt2$ và $-1/\sqrt2$. Bình phương của chúng vẫn như trước. Phép đo năng lượng không phân biệt được hai tổng này.

Nhưng electron lại ngồi ở nửa *phải*, với 92 %. Hai trạng thái khác nhau như trái với phải. Còn với $\psi_1 + \mathrm{i}\psi_2$, hai nửa có xác suất bằng nhau. Trong trạng thái ấy, đám mây đang ở giữa đường từ phải sang trái. Với $\psi_1 - \mathrm{i}\psi_2$, nó đi từ trái sang phải.

Vậy hãy phân biệt hai chuyện. Nhân *cả* trạng thái với −1 hay với một cái kim bất kì, và không có gì đo được thay đổi. Quay kim của *một phần* so với phần kia, và bạn có một trạng thái khác. Trong một cuộc khảo sát hơn 200 sinh viên, chỉ 29 % trả lời đúng một câu hỏi về chuyện này [@zhu2012]. Nếu bạn thấy nó lạ, bạn không phải là người duy nhất.

::: check chk:ope-sums
1. @fig:ope-check-shares cho thấy 200 năng lượng đo được ở cái hộp 1 nm. Trong trạng thái có những mức nào, và các $\lvert c_j\rvert$ lớn bao nhiêu? Danh sách này không thể cho bạn biết điều gì?
2. Một tổng của mức 1 và mức 3 trong hộp 1 nm: đám mây của nó cần bao lâu cho một lượt đung đưa? Vị trí trung bình có di chuyển không? Hãy nghĩ đến trái và phải.
3. Hai trạng thái là $0{,}6\,\psi_1 + 0{,}8\,\psi_2$ và $0{,}6\,\psi_1 - 0{,}8\,\psi_2$. Chúng giống nhau ở điểm nào, và khác nhau ở điểm nào?
4. Bạn đã đo năng lượng và được $E_2$. Một giây sau, trong cùng cái hộp ấy, bạn được gì?
:::

::: figure fig:ope-check-shares {fig=q1-03-check-shares width=0.75}
Cho câu hỏi thứ nhất. Mỗi năng lượng gặp bao nhiêu lần, trong 200 cái hộp được chuẩn bị như nhau. Các con số là tự đặt ra.
:::
