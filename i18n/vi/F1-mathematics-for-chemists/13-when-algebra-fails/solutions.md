---
title: Lời giải
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/solutions.md
source_hash: 3b17248c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:too-high-or-too-low
1. Có quá nhiều điện tích âm. Vậy $h$ phải lớn lên, và pH thấp hơn 3,5.
2. Độ rộng là 1, và điểm giữa của khoảng cuối cùng sai nhiều nhất $1/2^{n+1}$. Số này phải nhiều nhất là 0,01, nên $2^{n+1}$ phải ít nhất là 100. $2^7 = 128$ là đủ, vậy sáu lần đoán là được.
3. Không. Hai đường cong có thể không gặp nhau: một đường tăng về phía 1 mà luôn nằm dưới 1, còn đường kia giảm về phía 2 mà luôn nằm trên 2. Một vế tăng và một vế giảm gặp nhau nhiều nhất một lần. Muốn biết chúng có gặp nhau thật không thì phải nhìn thêm lần nữa, như ở hai hàng rào của @thm:num-one-root.
4. Ở đây $h = K_2$, nên dạng thứ hai và dạng thứ ba bằng nhau. Các trọng số là $h^3 : K_1h^2 : K_1h^2 : K_1K_3h$. Chia chúng cho $K_1h^2$ thì được $0{,}038 : 1 : 1 : 0{,}050$. Tổng là 2,088, và các phần là 1,8; 47,9; 47,9 và 2,4 phần trăm. Điện tích trung bình là $z = (1 + 2 + 3 \times 0{,}050)/2{,}088 = 1{,}51$.
5. pH 4,0, chính giữa hai giá trị. Ở đó dạng không có điện tích và dạng có hai điện tích bằng nhau, nên điện tích trung bình là 1, và ion sodium cân bằng nó.
:::

::: answer chk:follow-the-tangent
1. Độ dốc là $2x$. Từ 1,5, độ cao là 0,25 và quãng đường là $0{,}25/3 = 0{,}08333$, nên bạn đáp xuống 1,41667. Ở đó độ cao là 0,006944 và quãng đường là $0{,}006944/2{,}8333 = 0{,}002451$, nên bạn đáp xuống 1,414216. Nó sai 0,000002.
2. Khoảng sáu, rồi khoảng mười hai. Với cách chia đôi, mỗi chữ số cần hơn ba lần đoán một chút. Muốn thêm ba chữ số thì cần mười lần đoán, và thêm chín chữ số thì cần ba mươi.
3. Không đáp xuống đâu cả. Ở đó tiếp tuyến nằm ngang và không bao giờ gặp đường không. Trong @eq:num-newton, bạn sẽ phải chia cho không.
4. Ở 5 bar, khí loãng, và định luật đơn giản chỉ sai vài phần trăm. Sai số lúc đầu nhỏ, mà phép bình phương thì cần một sai số nhỏ.
5. Nó đã tìm ra nghiệm kia của phương trình, nghiệm âm. Phép tính thì đúng. Hãy cho nó một điểm xuất phát ở phía cao, hoặc một khoảng chỉ có số dương.
:::

::: answer chk:step-through-time
1. Mỗi bước nhân với 0,8: 80; 64; 51,2. Công thức nói 54,9, nên chặng đi quá thấp 3,7.
2. Độ dốc thứ nhất là $-20$ mỗi giây và bước đi thử đáp xuống 80. Độ dốc ở đó là $-16$. Trung bình là $-18$, và bước đáp xuống 82. Công thức nói 81,9.
3. Khoảng 0,008, tức hiệu của hai lần tính. Một đáp số tốt hơn là $0{,}490 + 0{,}008 = 0{,}498$.
4. Nằm dưới. Đường cong lúc nào cũng dốc thêm, còn mỗi đoạn thì giữ độ dốc lúc bắt đầu, mà đến cuối đoạn độ dốc ấy đã quá nhỏ.
5. Tổng là 1,060 mà đáng lẽ là 1. Phần 0,060 đi sang C chưa được lấy ra khỏi B. Hàng đúng là 0,640; 0,300; 0,060.
:::

::: answer chk:fast-and-slow
1. $k\,\Delta t < 2$ cho 0,5 s. Để không lắc qua lắc lại thì $k\,\Delta t \le 1$, tức là 0,25 s.
2. Mỗi bước chia cho $1 + 4 \times 0{,}5 = 3$: 33,3; 11,1; 3,7. Chặng đi xuống êm ả, và ở cuối nó cao gấp khoảng 15 lần. Êm chưa phải là đúng.
3. Giới hạn là $2/50 = 0{,}04$ phút. Một giờ có 60 phút, nên bạn cần ít nhất 1500 bước, và nhiều hơn nếu bạn không muốn nó lắc.
4. Thiếu quá trình chậm. Nếu chỉ có sự phân huỷ nhanh, bạn thôi nhìn sau vài phần trăm giây, và mười hay hai mươi bước ngắn là đủ. Phương trình chỉ cứng khi bạn muốn đi theo một thứ chậm trong thời gian dài ở bên cạnh. Câu ấy cũng chưa so với gì cả: 100 mỗi giây là 6000 mỗi phút, mà phản ứng vẫn là một.
5. Phương trình là $y_\text{mới} + y_\text{mới}^2 = 1$. Nghiệm dương của nó là $(\sqrt{5} - 1)/2 = 0{,}618$. Công thức cho 0,5, nên bước lùi đáp xuống quá cao, như trong @fig:num-three-factors.
:::

::: answer chk:can-you-trust-it
1. (a) Nửa bước. (b) Tổng. Trường hợp đã biết cũng tìm ra. (c) Không phải tổng, cũng không phải nửa bước, vì chương trình làm tốt việc của mình với một hằng số sai. Trường hợp đã biết cũng không tìm ra, nếu bạn đặt cùng con số 0,51 ấy vào công thức. Chỉ ai đọc lại hằng số, hoặc làm lại tất cả theo cách thứ hai từ nguồn, mới thấy được.
2. Các thay đổi là $-0{,}040$ và $-0{,}020$, tức là giảm một nửa, và phần còn phải đến là khoảng $-0{,}020$. Đáp số tốt nhất là 2,400. Trong trường hợp thứ hai, các thay đổi là $-0{,}040$ và $-0{,}039$. Chúng không nhỏ đi như đáng lẽ phải thế. Đừng tin con số nào trong ba con số, và hãy đi tìm lỗi.
3. Lượng A cộng với lượng C, và lượng B cộng với lượng C. Mỗi C giữ một A và một B.
4. Đặt hằng số thứ hai và thứ ba bằng không, hoặc bằng một số cực nhỏ. Khi ấy chỉ một proton rời đi được, và bạn so được với ethanoic acid ở @ex:num-acetic. Bạn cũng có thể cho nó một acid có ba hằng số cách xa nhau, rồi nhìn những chỗ mà pH phải nằm chính giữa hai trong số đó.
5. Quy tắc có thể sai, hoặc một hằng số. Mô hình có thể thiếu một điều gì đó. Phần làm tròn của ngần ấy bước có thể cộng dồn lại. Bước ngắn chỉ trả lời một câu hỏi.
:::

## Những bước đầu

::: answer exr:num-three-halvings
Giữa 2,5 và 2,625. Ở pH như thế, hydroxide quá nhỏ, không đáng kể.
:::

::: solution exr:num-three-halvings
Ở đó hydroxide vào khoảng $10^{-12}$ mol/L, chẳng là gì bên cạnh một phần nghìn.

| pH | dương | âm | nên pH |
| --- | --- | --- | --- |
| 2,5 | 0,003 16 | 0,002 97 | cao hơn |
| 2,75 | 0,001 78 | 0,005 05 | thấp hơn |
| 2,625 | 0,002 37 | 0,003 89 | thấp hơn |

Nó nằm giữa 2,5 và 2,625. Lần đoán đầu đã gần đúng, và phép thử đã nói thế: hai bên chỉ chênh nhau 6 phần trăm. Cách chia đôi không để ý đến điều đó. Nghiệm ở pH 2,514.
:::

::: answer exr:num-how-many
Mười, nếu chia đôi pH. Nếu chia đôi nồng độ thì 23 ở gần $10^{-6}$ và 13 ở gần $10^{-3}$.
:::

::: solution exr:num-how-many
Một phần trăm của một nồng độ ứng với $\log_{10} 1{,}01 = 0{,}0043$ đơn vị pH. pH nằm trong một khoảng rộng 5, nên $5/2^{n+1}$ phải nhiều nhất là 0,0043. Vậy cần $2^{n+1} \ge 1160$, và $2^{11} = 2048$ là được: mười lần đoán, dù nghiệm ở đâu.

Với nồng độ, độ rộng là 0,1 mol/L. Ở gần $10^{-6}$, một phần trăm là $10^{-8}$, nên $2^{n+1} \ge 10^7$, và việc này cần 23 lần đoán. Ở gần $10^{-3}$, nó là $10^{-5}$, và 13 lần đoán là đủ. Chia đôi pH thì đối xử với mọi độ lớn như nhau. Chia đôi nồng độ là tìm một số nhỏ bằng một cây thước thô.
:::

::: answer exr:num-which-roots
1. A một, B ba, C một. 2. A và B. 3. Nghiệm ở 4,2. 4. Dấu không thay đổi, nên cách chia đôi không bắt đầu được.
:::

::: solution exr:num-which-roots
1. A bằng không ở một chỗ dương, tại 3,1. Hai chỗ kia là số âm, và nếu là nồng độ thì chúng vô nghĩa. B có ba. C có một, tại 2,4, nơi nó chỉ chạm vào đường không.
2. Với A và với B, vì đường cong nằm dưới đường không ở 0 và nằm trên ở 5.
3. Điểm giữa là 2,5, và ở đó B nằm dưới đường không. Vậy phần từ 2,5 đến 5 được giữ lại, mà trong phần ấy chỉ có nghiệm ở 4,2. Cách chia đôi tìm ra một nghiệm và không cho bạn biết còn hai nghiệm nữa.
4. C không bao giờ nằm dưới đường không. Không khoảng nào có sự đổi dấu, nên cách chia đôi không bắt đầu được. Tiếp tuyến thì dùng được, nhưng chậm hơn thường lệ, vì ngay tại nghiệm độ dốc bằng không. Hoặc bạn tìm điểm thấp nhất, tức là chỗ độ dốc bằng không.
:::

::: answer exr:num-three-steps
0,551 với bước cả ngày; 0,568 với bước nửa ngày; 0,585 từ cả hai cộng lại. Công thức cho 0,583.
:::

::: solution exr:num-three-steps
Với bước cả ngày, thừa số là 0,82: 0,820; 0,672; 0,551. Với bước nửa ngày, thừa số là 0,91, và sáu bước cho 0,568. Hiệu là 0,017, nên lần tính thứ hai còn thiếu khoảng chừng ấy nữa, và đáp số tốt hơn là $0{,}568 + 0{,}017 = 0{,}585$. Công thức cho 0,583. Hai lần tính kém đã làm ra một lần tính tốt.
:::

::: answer exr:num-next-step
2 và 1 mmol/L; $k = 0{,}25$ mỗi phút. Bước dài đáp xuống $-2$ mmol/L, và không cốc nào chứa được như thế.
:::

::: solution exr:num-next-step
Một bước 2 phút lấy đi một nửa, nên $k\,\Delta t = 0{,}5$ và $k = 0{,}25$ mỗi phút. Các bước tiếp theo đáp xuống 2 và 1. Ở những thời điểm ấy công thức có 4,85; 2,94 và 1,79, nên chặng đi quá thấp.

Độ dốc đầu tiên là $-2$ mmol/L mỗi phút. Năm phút như thế là $-10$, và đường nét đứt kết thúc ở $-2$ mmol/L. Trong cốc, điều đó có nghĩa là số phân tử đã phân huỷ nhiều hơn số phân tử từng có. Độ dốc ấy thuộc về lúc đầu, khi tất cả còn đủ. Khi phân tử ít đi thì mỗi phút cũng ít phân tử phân huỷ hơn, mà bước dài đã không nhìn lại.
:::

::: answer exr:num-wrong-line
Hàng 3 phút. Đúng ra nó là 0,512; 0,434; 0,054. Phần đi sang C chưa được lấy ra khỏi B.
:::

::: solution exr:num-wrong-line
Hãy cộng từng hàng. Các tổng là 1; 1; 1; 1,034 và 1,035 (chữ số cuối là do làm tròn). Hàng 3 phút bị sai. Trong bước này C nhận 0,034 từ B, mà không ai lấy phần ấy ra khỏi B. Hàng đúng là 0,512; 0,434 và 0,054.

Hàng tiếp theo được tính từ hàng sai. Bản thân bước ấy thì làm đúng, vì tổng không thay đổi thêm nữa, nhưng B và C quá lớn. Một lỗi đi theo qua mọi hàng sau nó, nên hãy tìm hàng *đầu tiên* mà tổng bị hỏng.
:::

::: answer exr:num-sum-not-enough
Ví dụ một hằng số sai, một bước quá dài, và một phần mất đi được tính từ chất không đúng.
:::

::: solution exr:num-sum-not-enough
Đây là bốn ví dụ. Một hằng số tốc độ bị sai: tổng vẫn là 1, và một trường hợp đã biết, hoặc một người đọc lại nguồn, sẽ tìm ra. Bước quá dài: nửa bước tìm ra. Hai hằng số bị đổi chỗ cho nhau: trường hợp đã biết tìm ra, ví dụ khi đặt hằng số thứ hai bằng không. Phần đi sang C được tính từ A chứ không từ B: lại là trường hợp đã biết tìm ra, và @exr:num-keeps-the-sum có đúng lỗi này. Tổng chỉ thử xem có gì bị mất trên đường từ hộp này sang hộp kia không. Nó không biết đáng lẽ bao nhiêu phải đi.
:::

## Hai ý cùng lúc

::: answer exr:num-methanoic
pH 2,90. Công thức gần đúng nói 2,87, và nồng độ của nó quá cao 7 phần trăm.
:::

::: solution exr:num-methanoic
Tính bằng mmol/L, hằng số là 0,18 và acid là 10, nên $x^2 + 0{,}18\,x - 1{,}8 = 0$. Công thức gần đúng cho $\sqrt{1{,}8} = 1{,}3416$. Ở đó độ cao là $0{,}18 \times 1{,}3416 = 0{,}2415$ và độ dốc là $2{,}6833 + 0{,}18 = 2{,}8633$. Quãng đường là 0,0843, và bạn đáp xuống 1,2573. Chỗ đáp tiếp theo là 1,2547, và nó ở yên đó.

Vậy $h = 1{,}255\times10^{-3}$ và pH là 2,90. Công thức gần đúng nói 2,87. Nồng độ của nó quá cao 7 phần trăm. Với ethanoic acid 0,10 mol/L thì chỉ là 0,7 phần trăm. Công thức gần đúng quên phần đã mất proton. Ở đây phần ấy là một phân tử trong tám, còn ở kia là một trong 76.
:::

::: answer exr:num-gas-twenty
1,135 L. Ở đây định luật đơn giản sai 10 phần trăm, còn ở 50 bar là 37 phần trăm.
:::

::: solution exr:num-gas-twenty
Định luật đơn giản nói $24{,}943/20 = 1{,}2472$ L. Áp suất ở đó là $20{,}71 - 2{,}35 = 18{,}36$ bar, nên còn thiếu 1,64 bar. Độ dốc là $-17{,}195 + 3{,}773 = -13{,}42$ bar/L. Thể tích phải co lại 0,122 L, và bạn đáp xuống 1,1248 L. Ở đó áp suất là 20,16 bar và độ dốc là $-16{,}16$ bar/L, nên bạn quay trở lên 0,0099 L, đến 1,1347 L. Thêm một tiếp tuyến nữa đổi chữ số cuối thành 1,1348.

Định luật đơn giản sai 10 phần trăm ở đây và 37 phần trăm ở 50 bar. Các phân tử ở xa nhau hơn, nên lực kéo giữa chúng ít đáng kể hơn. Một điểm xuất phát sai một phần mười nằm trong vùng mà số chữ số tăng gấp đôi, còn một điểm sai một phần ba thì cần một hai bước nhảy mới đến được vùng ấy.
:::

::: answer exr:num-longest-step
$2/k$ cho cả hai. Giá trị nhỏ nhất của thừa số Heun là một nửa, khi $k\,\Delta t = 1$.
:::

::: solution exr:num-longest-step
Một bước tiến cho $T_\mathrm{new} = T - k\,\Delta t\,(T - T_\mathrm{r})$. Trừ $T_\mathrm{r}$ ở cả hai vế: $T_\mathrm{new} - T_\mathrm{r} = (1 - k\,\Delta t)(T - T_\mathrm{r})$. Đó lại là sự phân huỷ của @eq:num-forward-factor, lần này cho khoảng cách. Vậy bước dài nhất là $2/k$. Nếu bước dài hơn, cái cốc nhảy từ nóng sang lạnh hơn phòng, rồi sang nóng hơn cả lúc đầu, và cứ thế.

Thừa số Heun là $1 - x + \frac{1}{2}x^2$ với $x = k\,\Delta t$. Nó nhỏ hơn 1 chừng nào $\frac{1}{2}x^2 < x$, tức là khi $x < 2$: cùng một giới hạn. Viết nó thành $\frac{1}{2} + \frac{1}{2}(1 - x)^2$, bạn thấy nó không bao giờ xuống dưới một nửa. Chặng đi này không lắc qua lắc lại. Khi bước quá dài, nó leo lên, ra xa nhiệt độ phòng. Phương pháp tốt hơn không cho phép một bước dài hơn. Nó làm cho bước ngắn chính xác hơn.
:::

::: answer exr:num-order-runs
R: tiến, 2 phút, 0,8. P: tiến, 5 phút, 0,5. Q: tiến, 15 phút, $-0{,}5$. S: lùi, 5 phút, 0,667.
:::

::: solution exr:num-order-runs
R là lần tính tiến với bước 2 phút và thừa số 0,8. P là lần tính tiến với bước 5 phút và thừa số 0,5. Q là lần tính tiến với bước 15 phút và thừa số $1 - 1{,}5 = -0{,}5$. S là lần tính lùi với bước 5 phút và thừa số $1/1{,}5 = 0{,}667$. Chỉ có nó nằm trên đường cong.

Trong bảng của Q có một phần âm, và không ai bỏ sót được. Ba lần kia đi xuống trơn tru, và bảng của chúng trông giống nhau. Không có công thức, bạn sẽ không nghi ngờ lần nào, mà P và S thì sai đến 0,12 và 0,08. Chỉ một lần tính thứ hai với nửa bước mới cho thấy điều đó.
:::

::: answer exr:num-two-sours
Chua hơn một chút, pH 1,94. Gần như toàn bộ oxonium đến từ citric acid.
:::

::: solution exr:num-two-sours
Với $c_1$ cho citric acid và $c_2$ cho ethanoic acid, cân bằng là
$$ h = c_1\,z(h) + \frac{K_\mathrm{a}\,c_2}{h + K_\mathrm{a}} + \frac{K_\mathrm{w}}{h}. $$
Tại pH 1,95, bên dương là 0,0112. Citric acid cho $0{,}125 \times 0{,}0897 = 0{,}0112$, và điều này không lạ, vì đó chính là pH của phần nước chanh khi đứng một mình. Ethanoic acid cộng thêm $1{,}738\times10^{-5} \times 0{,}415/0{,}0112 = 0{,}000\,64$. Hơi quá nhiều điện tích âm, nên pH thấp hơn một chút: 1,94.

Hỗn hợp chua gần bằng phần nước chanh, và giấm, với số phân tử nhiều gấp ba, hầu như không thêm được gì. Oxonium của citric acid đẩy cân bằng của ethanoic acid lùi lại, nên cứ 650 phân tử của nó thì chỉ một phân tử cho đi proton.
:::

::: answer exr:num-own-exponent
0,567 143. Tiếp tuyến cần ba bước nhảy cho sáu chữ số, còn cách đặt trở lại cần chín vòng cho ba chữ số sau dấu phẩy.
:::

::: solution exr:num-own-exponent
1. Vế trái $x$ tăng và vế phải $\mathrm{e}^{-x}$ giảm, nên chúng gặp nhau nhiều nhất một lần. Tại 0, vế trái nhỏ hơn (0 so với 1), và tại 1, vế trái lớn hơn (1 so với 0,368). Vậy chúng có gặp nhau, ở giữa 0 và 1.
2. Lấy $F = x - \mathrm{e}^{-x}$ với độ dốc $1 + \mathrm{e}^{-x}$. Từ 0,5, độ cao là $-0{,}1065$ và độ dốc là 1,6065, nên bạn đáp xuống 0,5663. Các chỗ đáp tiếp theo là 0,567 14 và 0,567 143. Ba bước nhảy, sáu chữ số.
3. Các vòng cho 0,6065; 0,5452; 0,5797; 0,5601; 0,5712; 0,5649 và cứ thế. Mỗi sai số bằng khoảng 0,57 lần sai số trước nó, với dấu ngược lại, vì độ dốc của $\mathrm{e}^{-x}$ tại nghiệm là $-0{,}567$. Một sai số 0,067 phải nhỏ xuống dưới 0,0005. Việc này mất 9 vòng. Cách đặt trở lại không cần độ dốc, nhưng bù lại phải đi nhiều vòng.
:::

::: answer exr:num-tank
Với bước 2 phút thì còn 0,259. Đáp số tốt nhất từ bốn lần tính là 0,19.
:::

::: solution exr:num-tank
| thời gian, min | $c$ | $T$, °C | $k$, 1/min | mất đi trong bước |
| --- | --- | --- | --- | --- |
| 0 | 1,000 | 20,0 | 0,050 | 0,100 |
| 2 | 0,900 | 24,0 | 0,066 | 0,119 |
| 4 | 0,781 | 28,8 | 0,092 | 0,143 |
| 6 | 0,638 | 34,5 | 0,136 | 0,174 |
| 8 | 0,464 | 41,4 | 0,221 | 0,205 |
| 10 | 0,259 | 49,6 | | |

Còn khoảng một phần tư, trong khi ở thùng mát sẽ còn 0,607. Bốn lần tính 0,259; 0,219; 0,202 và 0,194 chênh nhau 0,040; 0,017 và 0,008. Các hiệu giảm một nửa mỗi lần, nên còn khoảng 0,008 nữa sẽ đến, và đáp số tốt nhất là 0,19. (Bước 0,001 phút cho 0,188.)

Trong các cột có một điều lạ. Lượng còn lại nhỏ dần, vậy mà phần mất đi lại *lớn dần* từ bước này sang bước khác. Ai nhìn nhiệt kế sẽ thấy nó lên chậm lúc đầu, rồi nhanh dần, nhanh dần, và gần cuối thì dừng lại. Không ai cho thêm gì vào, mà chính nhiệt của cái thùng làm nó chạy vọt đi. Các kĩ sư sợ đường cong này, vì trong những phút đầu nó trông vô hại.
:::

## Những bài dài hơn

::: answer exr:num-base-one-root
3. pH 9,25. Hydroxide làm nó dịch chưa đến một phần nghìn.
:::

::: hint exr:num-base-one-root
Bên dương có $\ce{H3O+}$ và $\ce{NH4+}$, bên âm có $\ce{Cl-}$ và $\ce{OH-}$. Phần nitơ mang proton là $h/(h + K_\mathrm{a})$. Hãy viết nó thành $1/(1 + K_\mathrm{a}/h)$ để thấy nó đi về phía nào. Để có một hàng rào, hãy chọn một $h$ mà ở đó chỉ một số hạng của một bên đã lớn hơn cả bên kia.
:::

::: solution exr:num-base-one-root
1. $h + \dfrac{0{,}20\,h}{h + K_\mathrm{a}} = 0{,}10 + \dfrac{K_\mathrm{w}}{h}$, với $K_\mathrm{a} = 10^{-9{,}25} = 5{,}62\times10^{-10}$.
2. Khi $h$ lớn lên, $K_\mathrm{a}/h$ giảm, nên $1/(1 + K_\mathrm{a}/h)$ tăng. Bên dương tăng, còn bên âm giảm. Có nhiều nhất một nghiệm. Tại $h = 10^{-7}$, ammonium là 0,199 và bên âm là 0,100, nên bên dương lớn hơn. Tại $h = 10^{-13}$, riêng hydroxide đã là 0,1, nên bên âm là 0,2, còn bên dương chỉ là 0,000 04. Hiệu đổi dấu giữa pH 7 và pH 13 mà không nhảy vọt. Vậy có đúng một nghiệm.
3. Bảng có những lần đoán đầu tiên.

| pH | dương | âm | nên pH |
| --- | --- | --- | --- |
| 10 | 0,030 | 0,100 | thấp hơn |
| 8,5 | 0,170 | 0,100 | cao hơn |
| 9,25 | 0,100 | 0,100 | bằng nhau đến ba chữ số |

Tại pH 9,25, bên dương là 0,100 000 và bên âm là 0,100 018. Hydroxide làm pH dịch chưa đến một phần nghìn. Ở đây câu "hai lượng bằng nhau, nên pH chính là $\mathrm{p}K_\mathrm{a}$" rất tốt. Nó kém đi khi cả hai lượng xuống đến cỡ của hydroxide, khoảng $10^{-5}$ mol/L.
:::

::: answer exr:num-how-many-steps
3000 s. Ít nhất 1,5 triệu bước tiến, và khoảng 450 bước lùi.
:::

::: hint exr:num-how-many-steps
Để tìm thời gian, hãy dùng $\mathrm{e}^{-3} = 0{,}050$. Với bước tiến, giới hạn của @eq:num-stable áp dụng cho tốc độ *nhanh nhất*. Với bước lùi, hãy tính phần của A còn lại sau 100 bước, rồi tính lần nữa sau 200 bước.
:::

::: solution exr:num-how-many-steps
$\mathrm{e}^{-3}$ là 0,050, nên $kt = 3$ và $t = 3000$ s. Bước tiến phải ngắn hơn $2/1000 = 0{,}002$ s. Vậy cần ít nhất 1,5 triệu bước. Bạn sẵn lòng chấp nhận sai số một phần trăm, mà việc đó không giúp được gì, vì giới hạn này không nói về sai số. Vượt quá nó thì chặng đi nổ tung.

Với 100 bước lùi, mỗi bước 30 s, một bước chia A cho 1,03, và $1/1{,}03^{100} = 0{,}0520$. Với 200 bước 15 s thì là $1/1{,}015^{200} = 0{,}0509$. Công thức có 0,0498. Các sai số là 4,5 và 2,2 phần trăm, tức là giảm một nửa, đúng như phải thế. Muốn được một phần trăm, bạn cần khoảng 450 bước. Hoặc bạn lấy hai lần tính ấy và trừ hiệu của chúng thêm một lần nữa: $0{,}0509 - 0{,}0011 = 0{,}0498$. Tất cả là 300 bước.

Mỗi bước lùi thì nhiều việc hơn. Với hai tốc độ này, đó là một phép chia cho mỗi chất, nên có lẽ gấp đôi công việc của một bước tiến. Với hai mươi chất mà phân tử của chúng gặp nhau, đó là giải hai mươi phương trình cùng lúc, vài lần trong mỗi bước, và như thế nhiều việc hơn hẳn. Dù vậy, vài trăm bước thay cho 1,5 triệu bước vẫn rất đáng.
:::

::: answer exr:num-heun-fourth
1. Lệch $x^3/6$. 2. Tổng là $(kt)^3\,\mathrm{e}^{-kt}/(6N^2)$, nên số bước gấp đôi cho một phần tư sai số.
:::

::: hint exr:num-heun-fourth
Số hạng tiếp theo của chuỗi là $-x^3/6$. Một lượng bị sai một mẩu nhỏ thì tiếp tục phân huỷ, và cái mẩu ấy cũng vậy. Mọi mẩu đến cuối với độ lớn gần như nhau.
:::

::: solution exr:num-heun-fourth
1. $\mathrm{e}^{-x} = 1 - x + \frac{1}{2}x^2 - \frac{1}{6}x^3 + \dots$ Thừa số Heun có ba số hạng đầu. Vậy một bước để lại quá nhiều, khoảng $x^3/6$ của lượng đang có.
2. Một mẩu sinh ra trong một bước sẽ nhỏ dần trong mọi bước sau, y như chính chất ấy. Vì thế, tính đến cuối, mỗi bước đã góp khoảng $\frac{1}{6}x^3\,\mathrm{e}^{-kt}$. Với $N$ bước và $x = kt/N$, tổng là
$$ N \cdot \frac{1}{6}\left(\frac{kt}{N}\right)^3 \mathrm{e}^{-kt} = \frac{(kt)^3}{6N^2}\,\mathrm{e}^{-kt}. $$
$N$ đứng ở mẫu số và được bình phương. Số bước gấp đôi cho một phần tư sai số.
3. Với $kt = 0{,}9$, công thức là $0{,}0494/N^2$. Với 5, 10 và 20 bước, nó cho 0,001 98; 0,000 49 và 0,000 123. Sai số thật lớn hơn khoảng 15; 7 và 3,5 phần trăm. Bước càng ngắn thì ước lượng càng tốt, đúng như câu "khoảng, khi $x$ nhỏ" đã hứa.
4. Với điểm cuối thật, phương pháp lấy đi quá nhiều, vì đường cong của tốc độ võng xuống dưới đường xiên. Diện tích giữa hai đường vào khoảng $x^3/12$. Nhưng bước đi thử của Heun đáp xuống $1 - x$ chứ không phải $\mathrm{e}^{-x}$, nên nó đáp quá thấp, khoảng $\frac{1}{2}x^2$. Tốc độ thứ hai quá nhỏ chừng ấy, trung bình của hai tốc độ quá nhỏ một nửa chừng ấy, và phần mất đi trong bước quá nhỏ $\frac{1}{4}x^3$. Gộp lại là $\frac{1}{12}x^3 - \frac{1}{4}x^3 = -\frac{1}{6}x^3$. Phần mất đi quá nhỏ, và còn lại quá nhiều, đúng như ở câu 1.
:::

::: answer exr:num-keeps-the-sum
1. C đã có mặt sau bước đầu tiên, và B với C luôn bằng nhau. 2. Phần mất đi thứ hai được lấy từ A. 3. Một trường hợp đã biết và một cách thứ hai tìm ra lỗi.
:::

::: hint exr:num-keeps-the-sum
Trong bước đầu tiên, C có thể đến từ đâu, khi B vẫn còn trống? Cũng hãy nhìn hai cột B và C cạnh nhau.
:::

::: solution exr:num-keeps-the-sum
1. Sau bước đầu tiên đã có 0,100 của C. Nhưng C chỉ sinh ra từ B, mà lúc bắt đầu bước thì chưa có B. Hơn nữa, B và C bằng nhau ở mọi hàng. Với một chuỗi, điều đó có thể xảy ra ở một thời điểm, khi hai đường cong cắt nhau, chứ không phải lúc nào cũng thế.
2. Chương trình lấy cả hai phần mất đi từ lượng A: $2 \times 0{,}10 = 0{,}20$ của A rời A, và $2 \times 0{,}05 = 0{,}10$ *của A* đi tiếp sang C. Đó không phải là một chuỗi. Đó là một ngã ba: A cùng lúc biến thành B và thành C, với tốc độ bằng nhau. Quy tắc đúng lấy phần mất đi thứ hai từ B.

| thời gian, min | A | B | C |
| --- | --- | --- | --- |
| 2 | 0,800 | 0,200 | 0,000 |
| 4 | 0,640 | 0,340 | 0,020 |
| 6 | 0,512 | 0,434 | 0,054 |

3. Tổng không tìm ra lỗi, vì cái gì rời một hộp thì luôn đến một hộp khác. Nửa bước cũng không tìm ra: chương trình chỉ đi theo quy tắc sai của nó càng lúc càng sát. Trường hợp đã biết thì tìm ra. Hãy bắt đầu với tất cả ở trong B, tức là 0; 1; 0. Khi ấy B phải giảm với 0,05 mỗi phút, mà trong chương trình này chẳng có gì động đậy. Cách thứ hai cũng tìm ra, nếu người thứ hai viết quy tắc từ phản ứng chứ không phải từ chương trình thứ nhất.
:::
