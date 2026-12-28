---
title: Bài tập
source: content/P9-photochemistry/07-energy-that-jumps/exercises.md
source_hash: 2cfab383
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Mọi mẫu ở đây đều nằm trên giấy. Khi bài không nêu nguồn, các con số là tự nghĩ ra.

Các công thức hay dùng: $\Phi_\mathrm{T} = 1/(1 + (r/R_0)^6)$ và $r = R_0\,(1/\Phi_\mathrm{T} - 1)^{1/6}$. Muốn có căn bậc sáu, hãy lấy căn bậc hai rồi căn bậc ba.

## Những bước đầu tiên

::: exercise exr:rul-share-near {level=1 kind=computation}
Một cặp chất màu có $R_0$ = 6,0 nm.

1. Ở 5,4 nm, phần nào nhảy sang?
2. Ở 6,6 nm, phần nào nhảy sang?
3. Chất màu thứ nhất gần hơn $R_0$ 0,6 nm, và chất thứ hai xa hơn 0,6 nm. Hai phần có cách đều một nửa không?
:::

::: exercise exr:rul-distance-back {level=1 kind=computation}
Người ta đo được phần 0,65 với một cặp có $R_0$ = 5,65 nm.

1. Hai chất màu cách nhau bao xa?
2. Có người dùng nhầm $R_0$ = 5,85 nm. Trong bản báo cáo là khoảng cách nào?
3. Phần ấy thật ra là 0,60. Khoảng cách thay đổi bao nhiêu?
:::

::: exercise exr:rul-which-sign {level=1 kind=context views=true}
**Sáu ghi chép trong một cuốn sổ.** Một bên nhận được thêm vào một bên cho. Với mỗi ghi chép, hãy nói nó có phải là dấu hiệu của một cú nhảy không, nó có thể đến từ điều khác không, và từ điều gì.

1. "Sự phát sáng của bên cho đã giảm 30 phần trăm."
2. "Thời gian sống của bên cho đã giảm 30 phần trăm."
3. "Bây giờ dung dịch còn phát sáng màu vàng."
4. "Khi không có bên cho, bên nhận cũng phát sáng màu vàng, một chút."
5. "Khi chúng tôi pha loãng dung dịch mười lần, ánh vàng mất đi và ánh xanh lam trở lại."
6. Bây giờ hãy chọn một ghi chép thuộc về một cú nhảy. Hãy nói bạn sẽ *thấy* gì, các *phân tử* làm gì, và trong *công thức* có gì.
:::

::: exercise exr:rul-leaf {level=1 kind=estimation}
Förster đưa ra 8 nm là khoảng cách tới hạn giữa hai phân tử chlorophyll a [@forster1948]. Phần dầu của một màng dày khoảng 3 nm.

1. Năng lượng của một chlorophyll ở mặt này của phần dầu có nhảy được sang một chlorophyll ở mặt kia không? Phần nào sẽ sang?
2. Các chlorophyll trong một ăng-ten cách nhau khoảng 1,5 nm. Theo công thức, cú nhảy nhanh gấp bao nhiêu lần các lối ra khác?
3. Một chlorophyll đứng một mình sẽ giữ năng lượng khoảng 5 ns. Nó chờ bao lâu trước khi năng lượng nhảy sang? Hãy nói vì sao bạn không nên tin con số này quá mức.
:::

## Hai ý cùng một lúc

::: exercise exr:rul-count-the-fates {level=2 kind=computation}
**Một nghìn phân tử bên cho.** mTurquoise2 có hiệu suất 0,93 và thời gian sống 4,0 ns. Một bên nhận đứng ở 1,1 $R_0$.

1. Một nghìn phân tử bên cho bị kích thích. Bao nhiêu phân tử trao năng lượng đi? Bao nhiêu phân tử phát sáng, và bao nhiêu chỉ làm ra nhiệt?
2. Bây giờ thời gian sống là bao nhiêu?
3. Bên nhận mVenus có hiệu suất 0,64. Có bao nhiêu photon vàng đi ra?
4. Tất cả có bao nhiêu photon đi ra, so với một mẫu không có bên nhận?
:::

::: exercise exr:rul-two-lifetimes {level=2 kind=derivation}
**Từ hai cái đồng hồ.** Thời gian sống của bên cho là $\tau_0$ khi không có bên nhận và $\tau$ khi có.

1. Viết khoảng cách $r$ chỉ bằng $R_0$, $\tau$ và $\tau_0$.
2. Thử nó ở $\tau = \tau_0/2$.
3. $\tau_0$ = 3,2 ns, $\tau$ = 0,80 ns và $R_0$ = 5,0 nm. $r$ bằng bao nhiêu?
4. Trong ống, cứ năm phân tử bên cho thì một phân tử không có bên nhận, vì việc buộc không thành công ở mọi chỗ. Người ta dùng độ sáng của cả ống để tính phần nhảy sang. Khoảng cách trong bản báo cáo quá lớn hay quá nhỏ? Bạn sẽ thấy gì trong sự suy giảm?
:::

::: exercise exr:rul-by-columns {level=2 kind=data}
**Sự xen phủ từ hai đường cong.** @fig:rul-problem-curves cho thấy sự phát sáng của một bên cho và hệ số của một bên nhận, theo các cột 20 nm.

1. Đọc các cột và tính $J_\mathrm{ov}$ bằng @eq:rul-overlap.
2. Bên cho có hiệu suất 0,50; $n$ = 1,33 và $\kappa^2$ = 2/3. $R_0$ bằng bao nhiêu?
3. Riêng cột nào góp nhiều nhất? $R_0$ sẽ ra sao nếu bạn quên cột ấy?
:::

::: figure fig:rul-problem-curves {fig=p9-07-problem-two-curves width=1}
Cho @exr:rul-by-columns. Các con số ghi trên các cột. Các đường cong tự nghĩ ra.
:::

::: exercise exr:rul-hinge {level=2 kind=computation views=true}
**Một protein như cái bản lề.** Trong @fig:rul-hinge, một bên cho và một bên nhận ngồi ở hai đầu của một protein. Khi protein khép, chúng cách nhau 4,0 nm, và khi nó mở, 7,0 nm. $R_0$ là 5,5 nm.

1. Tính phần nhảy sang cho cả hai dạng.
2. Một ống cho thấy phần 0,53. Công thức cho khoảng cách nào?
3. Trong ống có phân tử nào có khoảng cách ấy không? Hãy kể hai câu chuyện khớp với con số: một câu chuyện có một loại phân tử và một câu chuyện có hai loại.
4. Với hai câu chuyện ấy, hãy nói ống trông ra sao, các phân tử làm gì, và một bảng gồm từng phân tử riêng lẻ sẽ cho thấy gì.
:::

::: figure fig:rul-hinge {fig=p9-07-problem-hinge-protein width=1}
Cho @exr:rul-hinge. Một protein mở ra như một cái bản lề, có một bên cho và một bên nhận ở hai đầu. Các khoảng cách tự nghĩ ra, vẽ đúng tỉ lệ.
:::

::: exercise exr:rul-half-the-yield {level=2 kind=derivation}
**Một bên cho yếu đi.** Trong một chất lỏng khác, hiệu suất của một bên cho giảm từ 0,80 xuống 0,40. Hằng số tốc độ của sự phát sáng giữ nguyên, các phổ và $n$ cũng vậy.

1. $R_0$ thay đổi bao nhiêu phần trăm?
2. Điều gì xảy ra với thời gian sống $\tau_0$? Hãy chỉ ra rằng ở một khoảng cách cố định, hằng số tốc độ $k_\mathrm{T}$ *không* thay đổi.
3. Vậy vì sao phần nhảy sang vẫn giảm?
4. Ở $R_0$ cũ, phần ấy là 0,50. Bây giờ nó là bao nhiêu?
:::

::: exercise exr:rul-a-hundredth {level=2 kind=context}
**Một câu trong bản báo cáo.** "Bằng phương pháp này, chúng tôi thấy hai phần của protein dịch từ 5,12 đến 5,31 nm. Sai số là 0,01 nm." Cặp ấy có $R_0$ = 5,2 nm, và các giá trị đến từ nhiều photon.

1. Phải biết phần nhảy sang tốt đến đâu để có sai số 0,01 nm?
2. Khoảng cách Förster được biết trong vòng 7 phần trăm. Độ không đảm bảo của mỗi khoảng cách là bao nhiêu?
3. Câu ấy có vô giá trị không? Hãy nói bạn sẽ tin phần nào của nó, và với điều kiện nào.
4. Viết một câu tốt hơn.
:::

## Mỗi bài một buổi tối

::: exercise exr:rul-wrong-mean {level=3 kind=derivation}
**Trung bình sai.** Trong một ống, một nửa số cặp đứng ở khoảng cách $r_1$ và nửa kia ở $r_2$. Người ta chỉ đo trung bình của các phần. Cặp ấy có $R_0$ = 6,0 nm.

1. $r_1$ = 4 nm và $r_2$ = 8 nm. Bạn tính được khoảng cách nào từ phần trung bình? So với trung bình của hai khoảng cách.
2. Bây giờ là 6 và 10 nm. Rồi 2 và 6 nm. Mỗi lần, khoảng cách tính được sai về phía nào?
3. Dùng hình dạng của đường cong trong @fig:rul-problem-mean để giải thích phía ấy. Khi nào thì khoảng cách tính được lớn hơn trung bình thật?
4. Các tác giả của cuộc thử năm 2018 viết rằng khoảng cách tính từ phần trung bình không phải là khoảng cách trung bình. Các chất màu trên cánh tay của mình lắc lư nhanh. Kết quả của bạn còn dùng được không, khi mỗi cặp lắc lư nhiều lần giữa 5 và 7 nm trước lúc năng lượng nhảy?
:::

::: figure fig:rul-problem-mean {fig=p9-07-problem-two-distances width=1}
Cho @exr:rul-wrong-mean. Phần nhảy sang với $R_0$ = 6,0 nm. Hai cặp đứng ở 4 và ở 8 nm, và vòng tròn nằm chính giữa chúng trên đường thẳng.
:::

::: exercise exr:rul-ten-laboratories {level=3 kind=data}
**Mười bản báo cáo.** Mười phòng thí nghiệm đo một sợi. Họ tìm được các phần 0,41; 0,44; 0,39; 0,43; 0,42; 0,58; 0,40; 0,43; 0,42 và 0,41. Cặp ấy có $R_0$ = 5,7 nm với độ không đảm bảo 6 phần trăm.

1. Tính trung bình và độ tản mát (độ lệch chuẩn) của cả mười giá trị, và của chín giá trị khi không có giá trị thứ sáu.
2. Bạn có được bỏ giá trị thứ sáu không? Trước hết bạn sẽ làm gì? Hãy nêu hai sai sót trong việc hiệu chỉnh số đếm có thể làm một phần quá lớn.
3. Tính khoảng cách từ chín giá trị, kèm độ không đảm bảo đến từ độ tản mát.
4. Trung bình của chín giá trị có độ không đảm bảo nhỏ hơn một giá trị, nhỏ hơn $\sqrt9$ lần. Cuối cùng độ không đảm bảo của khoảng cách là bao nhiêu? Phòng thí nghiệm thứ mười hay thứ một trăm có giúp gì không?
:::

::: exercise exr:rul-antenna {level=3 kind=context}
**Vì sao gần đến thế?** Trong một ăng-ten, các sắc tố đứng cách nhau 1 đến 2 nm, dù 8 nm đã đủ cho một nửa.

1. Một photon đáp xuống một chlorophyll, và năng lượng của nó cần 100 cú nhảy để đến trung tâm. Nếu mỗi bước dài 8 nm, phần nào của năng lượng đến nơi? Cho biết luỹ thừa của mười.
2. Phần nhảy sang của *một* bước phải lớn đến mức 95 trong một trăm photon đến nơi sau 100 cú nhảy. Đó là phần nào, và công thức cho phần ấy ở khoảng cách nào?
3. Cú nhảy cũng đi ngược lại, và đi ngang. Vì sao đó không phải là một sự mất, chừng nào mỗi bước còn nhanh?
4. Có vẻ như càng gần càng tốt. Điều gì chống lại việc các sắc tố chạm vào nhau? Hãy nghĩ đến @sec:rul-exchange và đến việc một electron làm gì giữa hai phân tử cạnh nhau. (Một ý là đủ.)
:::

::: exercise exr:rul-exchange-or-dipole {level=3 kind=data}
**Đó là cách nào?** Với hai cặp A và B trên những khung cứng, người ta đo các hằng số tốc độ của sự truyền. Chúng nằm trong @fig:rul-problem-rates.

1. Với mỗi cặp, hãy tính tốc độ giảm theo hệ số nào từ khoảng cách thứ nhất đến khoảng cách thứ hai.
2. Tính xem luỹ thừa sáu sẽ cho gì, và một sự trao đổi với $\beta = 11{,}5\ \mathrm{nm^{-1}}$ sẽ cho gì. Cặp nào theo cách nào?
3. Dự đoán tốc độ của mỗi cặp ở 2,4 nm.
4. Bên cho của B sống 50 µs khi không có bên nhận. Ở khoảng cách nào thì một nửa năng lượng của nó sang bên kia?
5. Nếu chỉ có một khoảng cách cho mỗi cặp, bạn có quyết định được không?
:::

::: figure fig:rul-problem-rates {fig=p9-07-problem-exchange-or-dipole width=1}
Cho @exr:rul-exchange-or-dipole. Các hằng số tốc độ của hai cặp ở hai khoảng cách, trên một thang luỹ thừa. Các con số tự nghĩ ra.
:::

::: exercise exr:rul-many-takers {level=3 kind=estimation}
**Một đám đông bên nhận.** Một phân tử bên cho ngồi ở giữa, và $N$ phân tử bên nhận đứng quanh nó, tất cả ở cùng một khoảng cách $r$. Mỗi phân tử mở một cánh cửa của riêng mình.

1. Chỉ ra rằng $\Phi_\mathrm{T} = N/(N + (r/R_0)^6)$.
2. Cần bao nhiêu phân tử bên nhận ở $R_0$ để có phần 0,9? Và ở 1,5 $R_0$?
3. Lấy $R_0$ = 6 nm và những bên nhận là các quả cầu rộng 3 nm, như những protein nhỏ. Bao nhiêu quả vừa trên một mặt cầu quanh bên cho, có bán kính 1,5 $R_0$? Đám đông của câu 2 có thể có không?
4. Tầm với của bên cho đã tăng theo hệ số nào, nếu ta gọi tầm với là khoảng cách có phần nhảy sang bằng một nửa?
:::
