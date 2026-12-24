---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/06-peaks/solutions.md
source_hash: 152f9cb0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:strips-under-a-bump
1. Chỉ có C, với 3 $\sigma$ ở cả hai bên. Nó mất 0,3 phần trăm. A mất 4,6 phần trăm. B mất 2,4 phần trăm, gần như tất cả ở bên ngắn.
2. 39. Mỗi dải cần hai số đo.
3. $\sigma = 9{,}4/2{,}355 = 4{,}0$ s, và 0,3 phần trăm nghĩa là 3 $\sigma$: 188 s và 212 s.
4. Vòng đầu tiên sẽ đòi `x[-1]`, mà trước số đo đầu tiên thì không có số đo nào. Chương trình sẽ dừng với một thông báo rằng số thứ tự nằm ngoài phạm vi.
:::

::: answer chk:the-floor
1. C, đường cong đi qua những chỗ yên ở cả hai bên. "Nếu không có pic thì tín hiệu đã đi tiếp như nó đi ở trước và sau pic." A chạm vào hai sườn của pic, còn B nằm bằng dù bản ghi không bằng.
2. $0{,}5 \times 40 = \qty{20}{mV.s}$. Đó là 1 phần trăm của 2000 và 40 phần trăm của 50.
3. Không. Cả hai mất cùng một phần, 26 phần trăm, và phần ấy triệt tiêu trong tỉ số. Quy tắc phải như nhau cho cả hai, và hình dạng cũng vậy.
4. Vì những độ cao nằm dưới nền được tính là dải âm. Nó cho biết nền nằm cao hơn tín hiệu, nên hoặc nền sai, hoặc ở đó chỉ có nhiễu.
:::

::: answer chk:two-that-touch
1. C, pic bằng một phần hai mươi với $R_\mathrm{s}$ = 1. Nó nhận khoảng 86 phần trăm, tức thiếu 14 phần trăm. D nhận 95,5; B nhận 99,3 và A nhận 100 phần trăm.
2. Đúng, nếu hai pic còn có cùng độ rộng. Khi đó nhìn từ hai phía thì hình như nhau, và mỗi pic cho đi bao nhiêu thì nhận lại bấy nhiêu.
3. $h_1 + 0{,}1353\,h_2 = 50$, và một dòng y như thế với hai độ cao đổi chỗ. Vậy hai độ cao bằng nhau, $50/1{,}1353 = 44{,}0$.
4. Với một cái chuông rồi với hai cái thì còn dư lại gì: nó có giống nhiễu không? Và còn điều gì khác nói lên con số năm, chẳng hạn những lần chạy với từng chất riêng?
:::

::: answer chk:a-peak-with-a-tail
1. Khoảng 1,7. Đoạn vạch dài 1,8 ô ở trước đỉnh và 3,1 ô ở sau đỉnh.
2. Chỉ có diện tích.
3. Độ cao. Khi hình dạng như nhau, tỉ số giữa độ cao và diện tích cũng như nhau, và pic bên cạnh làm phiền đỉnh ít hơn làm phiền chân. Khi đó các dung dịch chuẩn cũng phải đọc theo độ cao.
4. Không. Một chỗ dính chỉ có thể giữ phân tử lại. Nó làm một số phân tử đến muộn và không làm phân tử nào đến sớm, mà muộn thì nằm sau đỉnh. Sườn trước thoai thoải phải có nguyên nhân khác.
:::

::: answer chk:enough-readings
1. Một phần năm của 3 s, tức 0,6 s, hoặc ngắn hơn. $\sigma$ là 1,27 s và 6 $\sigma$ là 7,6 s, nên có khoảng 13 số đo.
2. Nó giảm một nửa.
3. Phần đến từ các dải giảm một nửa. Phần đến từ nền giữ nguyên, chừng nào mỗi chân vẫn là một số đo.
4. "Không tìm thấy bằng phương pháp này", và bên cạnh ghi giới hạn, khoảng $3 \times 8 = 24$. Một chỗ trống thỉnh thoảng cũng cho diện tích 12.
:::

## Những bước đầu tiên

::: answer exr:pks-seven-strips
(a) 880 mV s. (b) Nền bằng ở 2 mV, được 820 mV s. (c) Nửa dải ở mỗi đầu, cộng lại là 10 mV s.
:::

::: solution exr:pks-seven-strips
(a) $5 \times (6 + 26 + 56 + 56 + 26 + 6) = 5 \times 176 = 880$.

(b) Không có pic thì tín hiệu là 2 mV ở cả hai phía, nên đó là lời đoán tốt nhất cho khoảng ở giữa. Nền lấy đi $30 \times 2 = 60$.

(c) Tổng của các số đo là 178. Số đo đầu và số đo cuối chỉ nằm trong một dải, nên mỗi số chỉ được tính một nửa. Bạn ấy đã tính thừa $5 \times (1 + 1) = 10$. Với một pic bắt đầu và kết thúc ở số 0 thì không có gì khác nhau.
:::

::: answer exr:pks-share-inside
(a) 95,4 phần trăm. (b) 84,0 phần trăm. (c) 98,8 phần trăm. (d) 52,3 s và 67,7 s.
:::

::: solution exr:pks-share-inside
(a) Hai giới hạn cách đỉnh 2 $\sigma$ ở cả hai bên: $47{,}7 + 47{,}7 = 95{,}4$. (b) Một giới hạn cách 1 $\sigma$, giới hạn kia cách 3: $34{,}1 + 49{,}9 = 84{,}0$. (c) 2,5 $\sigma$ ở cả hai bên: 98,8. (d) $2{,}58 \times 3{,}0 = 7{,}7$ s.

Ở câu (b), hai giới hạn cách nhau đúng bằng cặp ±2 $\sigma$ mà giữ được ít hơn nhiều. Một cửa sổ phải đặt ở chính giữa.
:::

::: answer exr:pks-read-the-tail
(a) 2,0. (b) 0,9, sườn trước hơi thoai thoải. (c) Thay cột. Nhưng trước hết hãy xem lại cái nền, và xem có pic nào khác trong đuôi không.
:::

::: solution exr:pks-read-the-tail
(a) Nửa trước $3{,}22 - 3{,}10 = 0{,}12$ min, nửa sau $3{,}46 - 3{,}22 = 0{,}24$ min, và tỉ số là 2,0.

(b) $0{,}18/0{,}20 = 0{,}9$. Nửa sau ngắn hơn nửa trước.

(c) 2,0 lớn hơn 1,8. Nhưng một pic nhỏ nấp trong đuôi cũng cho đúng con số ấy, và một cái nền quá thấp ở phía sau cũng thế. Hãy chạy riêng chất ấy, hoặc chạy một mẫu trắng. Nếu cái đuôi vẫn còn thì đúng là tại cột.
:::

::: answer exr:pks-level-under-slope
(a) 300,8 mV s. (b) 390,8 và 210,8 mV s. (d) 30,1; 120,1 và −59,9 mV s.
:::

::: solution exr:pks-level-under-slope
(a) $2{,}5066 \times 40 \times 3 = 300{,}8$.

(b) Nền sai để lại một hình tam giác, $\tfrac12 \times 30 \times 6 = 90$, một lần thừa và một lần thiếu.

(c) *Trên màn hình:* một cái gò trên một vạch leo dốc. *Trong cuvet:* trong vài giây có những phân tử đi qua và lấy bớt ánh sáng, còn suốt thời gian ấy ngọn đèn tự nó sáng lên hoặc tối đi một chút. Máy dò cộng cả hai lại. *Bằng công thức:* sai số là diện tích nằm giữa nền sai và nền thật, $\tfrac12 W \Delta y$, và trong đó không có tính chất nào của pic.

(d) Diện tích thật là một phần mười, còn hình tam giác vẫn lớn như trước: $30{,}1 + 90 = 120{,}1$ và $30{,}1 - 90 = -59{,}9$. Con số âm tự nó cho thấy là sai. Con số 120 trông như một diện tích tốt, mà lại lớn gấp bốn lần. Kết quả trông vô hại hơn mới là kết quả nguy hiểm hơn.
:::

## Thêm một ý nữa

::: answer exr:pks-quick-area
(b) $k = 0{,}5840$. (c) Cái đuôi làm pic rộng thêm ở gần mặt đất nhiều hơn ở nửa độ cao.
:::

::: solution exr:pks-quick-area
(a) Ở nửa độ cao, $\mathrm{e}^{-t^2/2\sigma^2} = \tfrac12$, nên $t^2 = 2\sigma^2\ln 2$ và $t = \sqrt{2 \ln 2}\,\sigma$ ở mỗi bên. Độ rộng là $2{,}3548\,\sigma$. Diện tích là $2{,}5066\,h\sigma = (2{,}5066/2{,}3548)\,h\,w_{1/2} = 1{,}0645\,h\,w_{1/2}$.

(b) Thay $\ln 2$ bằng $\ln 10$ thì độ rộng là $2\sqrt{2\ln 10}\,\sigma = 4{,}2919\,\sigma$, và $2{,}5066/4{,}2919 = 0{,}5840$.

(c) Cái đuôi dài và thấp. Ở nửa độ cao hầu như không thấy nó, và công thức không nhìn ra phần diện tích nằm trong đó: quá ít. Ở một phần mười độ cao, nó làm đoạn vạch dài ra nhiều. Một cái chuông có chân rộng như thế thì chỗ nào cũng phải rộng hơn, và công thức tin vào cái chuông ấy: quá nhiều. Trung bình của hai kết quả gần sự thật hơn từng cái, nhưng đó là may mắn chứ không phải quy luật.
:::

::: answer exr:pks-two-feet
(a) 97,1 phần trăm. (b) 83,0 phần trăm. (c) 3,03 $\sigma$; 97,3 phần trăm.
:::

::: solution exr:pks-two-feet
(a) Hình chữ nhật là $6 \times 0{,}0111 = 0{,}0667\,h\sigma$, tức 2,7 phần trăm của $2{,}5066\,h\sigma$. Còn lại $99{,}7 - 2{,}7 = 97{,}0$, và là 97,1 nếu giữ nhiều chữ số hơn.

(b) Dưới vạch nghiêng có $5 \times (0{,}1353 + 0{,}0111)/2 = 0{,}366\,h\sigma$, tức 14,6 phần trăm. $97{,}6 - 14{,}6 = 83{,}0$. Gần như cả phần mất mát là do một cái chân đặt dở.

(c) $a = \sqrt{2 \ln 100} = 3{,}03$. Hình chữ nhật là $6{,}07 \times 0{,}01 = 0{,}0607\,h\sigma$, tức 2,4 phần trăm, và $99{,}8 - 2{,}4 = 97{,}4$ (97,3 nếu giữ nhiều chữ số hơn). Quy tắc nghe thì chặt mà vẫn làm mất gần 3 phần trăm. Nếu mọi pic có cùng hình dạng thì tất cả mất cùng một phần, và phần ấy triệt tiêu khi so với dung dịch chuẩn.
:::

::: answer exr:pks-readings-in-four-seconds
(a) $\sigma \approx 0{,}67$ s; bước là 1,5 $\sigma$. (b) Đủ, sai số xấu nhất là 0,03 phần trăm. (c) Khoảng một phần tư. (d) Khoảng 0,3 s, 13 số đo.
:::

::: solution exr:pks-readings-in-four-seconds
(a) Từ chân này đến chân kia, một pic có khoảng 6 $\sigma$, nên $\sigma = 4/6 = 0{,}67$ s. Một giây là 1,5 $\sigma$.

(b) @ex:pks-step cho 0,03 phần trăm với 1,5 $\sigma$. Nhưng đó là cho một cái chuông. Với bốn số đo thì không nhìn ra được cái đuôi hay pic bên cạnh.

(c) Khi đó số đo gần nhất cách đỉnh 0,75 $\sigma$. $\mathrm{e}^{-0{,}75^2/2} = 0{,}75$, nên độ cao hụt 25 phần trăm. Ở lần chạy sau, đỉnh rơi vào chỗ khác, và độ cao lại ra số khác.

(d) Độ rộng ở nửa độ cao là $2{,}355 \times 0{,}67 = 1{,}57$ s, và một phần năm của nó là 0,31 s. Trong 4 s có 13 số đo.
:::

::: answer exr:pks-valley-or-bells
(a) Đủ, 99,3 phần trăm. (b) Sai số là 9 phần trăm, quá lớn. (c) Không theo quy tắc nào. (d) Các vị trí và các hình dạng, từ những lần chạy chỉ có một chất.
:::

::: solution exr:pks-valley-or-bells
(a) @ex:pks-drop có trường hợp này: pic nhỏ mất 0,7 phần trăm.

(b) Thiếu 9,3 phần trăm là phạm quy tắc 5 phần trăm. Lối thoát tốt nhất là một cái cột tốt hơn hoặc chạy chậm hơn, để hai pic rời xa nhau. Lối thứ hai là khớp với hai hình dạng. Sửa bằng tay, kiểu "lúc nào cũng cộng thêm 10 phần trăm", thì không phải là lối tốt: nó chỉ đúng cho một tỉ số của hai độ cao, mà tỉ số ấy lại chính là điều bạn muốn biết.

(c) Thung lũng là chỗ mà ai tìm cũng ra như nhau. Cái vai không có chỗ nào như thế. Vạch ấy đi theo mắt của người kẻ, và hai người sẽ kẻ hai vạch.

(d) Các đỉnh đến lúc nào, các pic rộng bao nhiêu, và chúng có đuôi không. Hãy chạy chất chính không có sản phẩm phụ, và chạy riêng sản phẩm phụ, trên cùng cái cột, trong cùng ngày. Nếu hình dạng sai một chút thì độ cao nhỏ sai nhiều hơn hẳn (@exr:pks-shoulder).
:::

::: answer exr:pks-three-units
(a) 8,37 mV min; 0,502 V s. (b) 5,02 cm². (c) 40 mg. (d) Khoảng 5 phần trăm.
:::

::: solution exr:pks-three-units
(a) $502/60 = 8{,}37$, và $502/1000 = 0{,}502$.

(b) Một ô vuông cạnh 1 cm ứng với $5 \times 20 = \qty{100}{mV.s}$. Vậy có 5,02 cm².

(c) 80 g cho $\qty{10000}{cm^2}$ là 8 mg cho mỗi xentimét vuông. $5{,}02 \times 8 = 40$ mg.

(d) $13 \times 0{,}02 = 0{,}26$ cm², và $0{,}26/5{,}02 = 5$ phần trăm. Những người làm việc này đã cắt những pic to, và cắt chậm.
:::

::: answer exr:pks-blank-off
(a) 1263 và 902,5; hiệu là 360,5 mV s. (b) 239 mV s. (c) Có. (d) Bớt đi 80 mV s.
:::

::: solution exr:pks-blank-off
(a) Mẫu trắng: tổng các số đo là 103, một nửa của hai đầu là 12,75, và $10 \times 90{,}25 = 902{,}5$. Mẫu: $139{,}1 - 12{,}8 = 126{,}3$, vậy là 1263.

(b) Nền thẳng có $80 \times (20{,}05 + 5{,}55)/2 = 1024$, và $1263 - 1024 = 239$. Một phần ba của pic đã mất, vì mẫu trắng võng xuống dưới vạch thẳng. Các số đo này được tính ra từ một pic có diện tích 361.

(c) 0,05; 0,5; 3; 8,5; 12; 8,5; 3; 0,5; 0,05. Nó lên xuống đều đặn và nằm yên ở số 0 tại cả hai phía. Nếu mẫu trắng không hợp thì một trong hai chân sẽ đứng cao hơn hoặc thấp hơn số 0.

(d) Mẫu trắng có thêm $80 \times 1 = 80$ mV s, nên hiệu thành 280,5. Bạn nhận ra điều đó ở hai chân: ở đấy còn lại −0,95 chứ không phải 0. Vậy lúc nào cũng hãy nhìn hiệu của từng số đo, đừng chỉ nhìn hai diện tích.
:::

## Xa hơn một bước

::: hint exr:pks-more-strips
Với $N$ dải giữa hai giới hạn cố định, mỗi dải rộng $W/N$. Hãy thay điều này vào nhiễu ở @der:pks-noise-of-an-area.
:::

::: answer exr:pks-more-strips
(b) Không thay đổi. (c) $m = N/2$. (d) 15.
:::

::: solution exr:pks-more-strips
(a) $u_\text{strips} = \sqrt{N}\,\Delta\,u$ với $\Delta = W/N$ cho $Wu\sqrt{N}/N = Wu/\sqrt{N}$.

(b) $N$ lớn gấp đôi và $u$ lớn gấp $\sqrt2$ lần: $W\sqrt2\,u/\sqrt{2N} = Wu/\sqrt{N}$. Nhiễu của diện tích giữ nguyên. Điều đáng kể là máy dò nhìn tất cả bao lâu, không phải nó cắt thời gian ấy thành mấy mảnh.

(c) Trung bình của $m$ số đo có $u/\sqrt{m}$. Điểm giữa của vạch nối hai trung bình như thế có $u/\sqrt{2m}$, vì các bình phương cộng lại và tổng được chia đôi. Sai số này đúng cho cả bề rộng $W$. Nó bằng phần đến từ các dải khi $2m = N$.

(d) Bình phương của độ không đảm bảo là $W^2u^2\,[1/(60 - 2m) + 1/2m]$. Căn bậc hai của ngoặc là 0,346 với 5; 0,274 với 10; 0,258 với 15 và 0,274 với 20. Một nửa số đo là của những chỗ yên. Ai thấy 30 số đo "chẳng có gì" có thể nghĩ là phí công, mà chúng có ích đúng bằng 30 số đo trên pic.
:::

::: hint exr:pks-amount
Ở câu (b), trước hết hãy xem một chỗ trống cho diện tích cỡ nào. Ở câu (c), hãy tìm dung dịch chuẩn đặc nhất.
:::

::: answer exr:pks-amount
(a) 0,298 ± 0,007 mg/mL. (b) Có gì đó, khoảng 0,01 mg/mL. (c) Nó nằm cao hơn các dung dịch chuẩn, và ở đó ta không biết đường chuẩn đi thế nào.
:::

::: solution exr:pks-amount
(a) $35\,000/117\,600 = 0{,}298$. Các độ không đảm bảo tương đối cộng theo bình phương: $\sqrt{2^2 + 1^2} = 2{,}2$ phần trăm, tức 0,007 mg/mL.

(b) Diện tích này cách số 0 xa gấp khoảng sáu lần diện tích của mẫu trắng, và ở phía bên kia. Vậy có gì đó vào lúc ấy. $1200/117\,600 = 0{,}010$ mg/mL, còn nếu tính cả 211 của mẫu trắng thì được 0,012. Chỗ chênh giữa hai số cho thấy ta biết nó rõ đến đâu. Hãy viết "khoảng 0,01 mg/mL, thấp hơn dung dịch chuẩn loãng nhất". Một mẫu trắng thì chưa đủ để nói hơn. Mười mẫu trắng sẽ cho biết một chỗ trống tản mát bao nhiêu.

(c) Kết quả sẽ là 2,6 mg/mL, mà dung dịch chuẩn đặc nhất chỉ có 1,00. Ngay dung dịch này đã cho nhiều hơn các dung dịch khác, tính trên mỗi miligam. Chưa ai thử đường chuẩn ở xa hơn nó. Hãy pha loãng dung dịch rồi đo lại (@def:cal-calibration-line).
:::

::: hint exr:pks-shoulder
Ở chỗ thứ hai, hai tín hiệu cộng vào nhau. Hãy trừ đi phần mà cái chuông lớn vẫn còn ở đó, rồi xem còn lại gì.
:::

::: answer exr:pks-shoulder
(a) Không. (c) 100,0 và 10,0. (d) 10,6, thừa khoảng 6 phần trăm.
:::

::: solution exr:pks-shoulder
(a) Ở $2{,}2\sigma$ tín hiệu là 16,2, ở $2{,}6\sigma$ là 12,6, và ở $3\sigma$ là 11,1. Nó đi xuống suốt. Giữa hai chỗ không có số đo nào thấp nhất cả.

(b) *Trên đường tín hiệu:* sườn sau bớt dốc đi một quãng, và không có đỉnh thứ hai. *Trong cột:* những phân tử cuối cùng của loại thứ nhất ra cùng lúc với những phân tử đầu tiên của loại thứ hai, và máy dò đếm cả hai. *Bằng phương trình:* $S(t) = h_1 g(t) + h_2 g(t - 3\sigma)$, với $g$ đã biết và hai con số chưa biết.

(c) Ở chỗ thứ hai, chuông thứ nhất vẫn còn $0{,}0111 \times 100 = 1{,}1$. Vậy $h_2 = 11{,}1 - 1{,}1 = 10{,}0$. Ở chỗ thứ nhất, chuông thứ hai góp 0,1, và $h_1 = 100{,}0$.

(d) $11{,}7 - 1{,}1 = 10{,}6$. Độ rộng lệch 5 phần trăm thì độ cao nhỏ lệch 6 phần trăm. Độ cao lớn thì gần như không sao. Pic nhỏ ngồi càng thấp trên sườn của cái chuông lớn thì càng tuỳ vào hình dạng của sườn.
:::

::: hint exr:pks-limits-that-move
Xét riêng từng bên của đỉnh, và đo khoảng cách từ đỉnh đến giới hạn bằng $\sigma$.
:::

::: answer exr:pks-limits-that-move
(a) 3 $\sigma$, 99,7 phần trăm. (b) 93,3 phần trăm. (c) Mất dần 6 phần trăm, mà chuyện ấy không có thật.
:::

::: solution exr:pks-limits-that-move
(a) $0{,}12/0{,}04 = 3$.

(b) Giới hạn thứ nhất bây giờ cách đỉnh $5{,}94 - 5{,}88 = 0{,}06$ min, tức 1,5 $\sigma$. Giới hạn thứ hai cách 4,5 $\sigma$. $43{,}3 + 50 = 93{,}3$ phần trăm.

(c) Chất ấy có vẻ giảm từ 99,7 xuống 93,3 phần trăm trong một tuần, đều đều, như thể nó tự phân huỷ. Không ai thấy một bước nhảy nào. Người nhận ra là người in thời điểm của đỉnh bên cạnh mỗi diện tích, hoặc người mỗi ngày chạy một dung dịch chuẩn: dung dịch chuẩn cũng "phân huỷ" theo.

(d) Chẳng hạn: tìm số đo cao nhất giữa 5,7 và 6,3 min, rồi đặt hai giới hạn ở 0,12 min trước và sau nó. Quy tắc này sai khi có một pic lớn hơn lọt vào cửa sổ, và khi hoàn toàn không có pic. Khi ấy nó tìm số đo cao nhất của nhiễu rồi dựng một pic quanh đó, và diện tích này hầu như lúc nào cũng dương. Với mẫu trắng, hãy giữ hai giới hạn ở chỗ mà pic đáng lẽ phải có.
:::

::: hint exr:pks-three-peaks
Mảnh nằm dưới một nền thẳng có diện tích bằng bề rộng nhân với trung bình của hai độ cao.
:::

::: answer exr:pks-three-peaks
(a) 14,93; 5,90 và 4,73 mV min. (b) 11,14; 0,31 và −1,25 mV min. (d) Pic thứ ba, nếu so với chính cỡ của nó.
:::

:::: solution exr:pks-three-peaks
(a) Dưới pic 1: $2{,}4 \times (10{,}54 + 9{,}10)/2 = 23{,}57$, và $38{,}50 - 23{,}57 = 14{,}93$. Pic 2: $26{,}23 - 20{,}33 = 5{,}90$. Pic 3: $30{,}75 - 26{,}02 = 4{,}73$.

(b) Vạch ấy mỗi phút xuống 0,2 mV. Ở giữa ba cặp giới hạn, tại 3, 6 và 10 min, nó ở 11,4; 10,8 và 10,0 mV. Nhân với các bề rộng 2,4; 2,4 và 3,2 min, ta được 27,36; 25,92 và 32,00. Khi đó còn lại 11,14; 0,31 và −1,25.

(c) Giữa hai giới hạn, nền thật võng xuống như một sợi dây thả chùng. Các đoạn thẳng nằm cao hơn nó, nên chúng lấy đi hơi nhiều, 0,1 đến 0,3 mV min. Một đường cong qua mọi chỗ yên thì tốt hơn.

(d) Các sai số là 3,9; 5,7 và 6,3 mV min. Chúng không khác nhau mấy, nhưng các pic thì khác nhau. Pic thứ nhất mất một phần tư diện tích, pic thứ hai mất gần hết, còn pic thứ ba mất nhiều hơn những gì nó có. Vạch ấy chỉ gặp nền thật ở hai đầu. Ở giữa, nó nằm cao hơn các chỗ yên rất nhiều. Chỉ cần nhìn các chỗ yên một cái là đã thấy.

@fig:pks-answer-three đặt ba kết quả cạnh nhau.

::: figure fig:pks-answer-three {fig=f5-06-answer-three-peaks width=1}
Dùng cho @exr:pks-three-peaks. Ba diện tích với nền thật, với các đoạn thẳng và với một vạch duy nhất.
:::
::::

::: hint exr:pks-two-people
Hãy viết mỗi diện tích của Bo thành diện tích của Ann cộng một mảnh cố định. Rồi chia cho dung dịch chuẩn, và xem chuyện gì xảy ra với mảnh cố định ấy.
:::

::: answer exr:pks-two-people
(a) 41,0 ± 0,16 và 47,9 ± 0,16; hai người như nhau. (b) Chênh 6,9, bằng 44 độ lệch chuẩn. (c) 0,205 và 0,232 mg/L; không. (d) Bớt 6,9 ở mỗi diện tích.
:::

::: solution exr:pks-two-people
(a) Cả hai có độ lệch chuẩn 0,16, tức 0,4 phần trăm. Họ chụm như nhau.

(b) $6{,}9/0{,}16 = 44$. Năm bản ghi khớp nhau không cho thấy là nền đúng. Mỗi người lặp lại cái nền của mình năm lần. Đây là loại sai số mà không trung bình nào làm nhỏ đi được (@def:tru-precision, @def:tru-trueness).

(c) Ann: $41{,}0/200{,}0 = 0{,}205$. Bo: $47{,}9/206{,}9 = 0{,}232$, nhiều hơn 13 phần trăm. Dung dịch chuẩn chỉ xoá được loại sai số tính theo *tỉ lệ* của diện tích. Chỗ chênh giữa hai cái nền là một mảnh cố định, 6,9 cho diện tích lớn và cũng 6,9 cho diện tích nhỏ. Nó không triệt tiêu.

(d) $47{,}9 - 6{,}9 = 41{,}0$ và $206{,}9 - 6{,}9 = 200{,}0$, và khi đó Bo cũng báo 0,205. Mẫu trắng cho biết cái nền của mình tìm thấy gì ở chỗ không có gì. Từ các diện tích, ta không biết nền của ai vẽ đúng hơn. Bây giờ ta biết rằng điều đó không quan trọng, chừng nào mảnh ấy như nhau ở mọi bản ghi.
:::
