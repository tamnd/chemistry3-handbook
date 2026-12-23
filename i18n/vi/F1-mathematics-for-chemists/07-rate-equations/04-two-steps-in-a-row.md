---
title: Hai bước nối tiếp
source: content/F1-mathematics-for-chemists/07-rate-equations/04-two-steps-in-a-row.md
source_hash: 3fd2f4f1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy tờ giấy có hình vẽ của bạn ra. A biến thành B, và B biến thành C. Bạn đã vẽ ba đường cong và đánh dấu chỗ B cao nhất. Trong mục này, ba đường cong sẽ có công thức. Nhưng bạn có thể tự chấm hình vẽ của mình trước lúc ấy, vì các quy tắc nói được nhiều hơn bạn tưởng.

## Cái B được là cái A mất {#sec:req-bookkeeping}

::: definition def:req-consecutive (Phản ứng nối tiếp) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phản ứng nối tiếp** là các phản ứng đi sau nhau: sản phẩm của phản ứng thứ nhất là chất đầu của phản ứng thứ hai. Trường hợp ngắn nhất là A → B → C.
:::

Cho cả hai bước là bậc một, với $k_1$ cho A → B và $k_2$ cho B → C. Hãy viết ra cho mỗi chất phần đến và phần đi. @fig:req-chain-boxes làm việc này bằng các ô và mũi tên. Mũi tên rời ô này thì vào ô kế tiếp, nên mỗi tốc độ xuất hiện hai lần, một lần với dấu trừ và một lần với dấu cộng.

::: figure fig:req-chain-boxes {fig=f1-07-chain-boxes width=1}
Ba ô và hai mũi tên. Dưới mỗi ô là quy tắc cho độ dốc của nó. Tốc độ $k_1[\mathrm{A}]$ là phần mất của A và phần được của B, còn $k_2[\mathrm{B}]$ là phần mất của B và phần được của C.
:::

$$ \frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} = -k_1\,[\mathrm{A}], \qquad \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1\,[\mathrm{A}] - k_2\,[\mathrm{B}], \qquad \frac{\mathrm{d}[\mathrm{C}]}{\mathrm{d}t} = k_2\,[\mathrm{B}]. $$ {#eq:req-chain-rules}

Hãy cộng ba vế phải. Mọi thứ triệt tiêu nhau, và tổng bằng không. Không phân tử nào thất lạc dọc đường, nên lúc nào cũng có $[\mathrm{A}] + [\mathrm{B}] + [\mathrm{C}] = [\mathrm{A}]_0$.

Bây giờ hãy đọc, như ở @sec:req-read. Lúc đầu chỉ có A. Vậy A đi xuống ngay với độ dốc $-k_1[\mathrm{A}]_0$, và B đi lên ngay, cũng dốc như thế. Nhưng C bắt đầu *nằm ngang*, vì chưa có B nào để biến thành nó.

Còn B cao nhất ở đâu? Ở đó đường cong của nó nằm ngang, nên độ dốc bằng không:
$$ k_1\,[\mathrm{A}] = k_2\,[\mathrm{B}]. $$ {#eq:req-top}
Vào lúc này, B được bao nhiêu thì mất bấy nhiêu. Vậy A phải vẫn còn! Giả sử A đã hết. Khi ấy không có gì đến nữa, B chỉ có mất, và nó hẳn đã đi xuống được một lúc rồi. Hãy nhìn tờ giấy của bạn. Nếu bạn đặt đỉnh của B ở chỗ A hết thì có rất nhiều người vẽ giống bạn, và bây giờ bạn biết vì sao nó không thể ở đó.

::: figure fig:req-chain-particles {fig=f1-07-chain-particles width=1}
Sáu mươi bốn phân tử ở năm thời điểm, với $k_1 = 0{,}10$ và $k_2 = 0{,}15$ mỗi phút. Các con số là số trung bình tính được, đã làm tròn. B nhiều nhất sau khoảng 8 phút. Lúc ấy 29 phân tử vẫn là A, và 16 phân tử đã là C.
:::

## Xoá phần mất đi {#sec:req-undo}

Quy tắc thứ nhất ta đã giải rồi: $[\mathrm{A}] = [\mathrm{A}]_0\,\mathrm{e}^{-k_1t}$. Quy tắc cuối thì không cần, vì C là phần còn lại khi lấy lượng ban đầu trừ A và B. Vậy công việc nằm ở giữa:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1\,[\mathrm{A}]_0\,\mathrm{e}^{-k_1t} - k_2\,[\mathrm{B}]. $$ {#eq:req-middle}

Có tách biến được không? Không. Vế phải là một tổng, và không phép chia nào đưa được $[\mathrm{B}]$ sang trái và $t$ sang phải. Có đo khoảng cách đến giá trị dừng được không? Ở đây cũng không. Nguồn cấp $k_1[\mathrm{A}]$ lúc nào cũng thay đổi, nên không có giá trị cố định nào để đo từ đó. Ta cần thêm một ý nữa.

Cái khó nằm ở đây: B thay đổi vì hai lí do. Nếu không có phần mất thì chỉ có phần đến là đáng kể, và ta sẽ cộng chúng lại như ở Chương 5. Vậy hãy bỏ phần mất đi. Ta không ngăn được nó trong bình, nhưng ta xoá được nó trên giấy. Khi đứng một mình, B sẽ co lại theo thừa số $\mathrm{e}^{-k_2t}$. Vậy đừng theo dõi $[\mathrm{B}]$. Hãy theo dõi
$$ u = [\mathrm{B}]\;\mathrm{e}^{k_2t}. $$
Thừa số này lớn lên đúng bằng mức B mất đi. Nếu không có gì đến thì $u$ đứng yên. Vậy $u$ chỉ có thể thay đổi vì một lí do, đó là có phần đến. Thừa số ấy có tên là [thừa số tích phân]{.idx}, vì nó biến phương trình thành một tích phân.

::: derivation der:req-chain (Đường cong của chất ở giữa)
1. *Độ dốc của $u$.* Đây là một tích, nên theo @sec:the-rules
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t}\,\mathrm{e}^{k_2t} + k_2\,[\mathrm{B}]\,\mathrm{e}^{k_2t}. $$
2. *Thay quy tắc* @eq:req-middle vào chỗ độ dốc của B. Hai số hạng có $k_2[\mathrm{B}]$ triệt tiêu nhau. Đó là điều ta đã tính trước. Còn lại
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = k_1\,[\mathrm{A}]_0\,\mathrm{e}^{-k_1t}\,\mathrm{e}^{k_2t} = k_1\,[\mathrm{A}]_0\,\mathrm{e}^{(k_2 - k_1)t}. $$ {#eq:req-u}
3. *Cộng lại.* Vế phải chỉ có thời gian, như ở Chương 5. Lúc đầu $u = 0$, vì chưa có B. Vậy nếu $k_1$ và $k_2$ khác nhau thì
$$ u = \frac{k_1}{k_2 - k_1}\,[\mathrm{A}]_0\left(\mathrm{e}^{(k_2 - k_1)t} - 1\right). $$
4. *Trở về với B.* Nhân với $\mathrm{e}^{-k_2t}$:
$$ [\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right). $$ {#eq:req-chain}
:::

::: figure fig:req-integrating-factor {fig=f1-07-integrating-factor width=1}
Thừa số ấy làm gì. Ở dòng đầu, hai thứ làm thay đổi B. Sau khi nhân, vế trái là độ dốc của một tích, và phần mất đã nằm gọn trong đó.
:::

Bây giờ hãy làm việc bạn vẫn làm: thử nó. Tại $t = 0$, cả hai hàm mũ bằng 1, nên $[\mathrm{B}] = 0$. Sau một thời gian dài, cả hai bằng không, và B đã hết. Về độ dốc lúc đầu, dấu ngoặc có độ dốc $-k_1 + k_2$. Phân số đứng trước giản ước nó, và còn lại $k_1[\mathrm{A}]_0$, đúng như quy tắc nói.

Nếu $k_2 < k_1$ thì sao? Khi ấy phân số âm. Nhưng dấu ngoặc cũng âm, vì bây giờ $\mathrm{e}^{-k_1t}$ là số nhỏ hơn. Vậy trong cả hai trường hợp B đều dương. Với $k_1 = k_2$, công thức cho không chia cho không, và Mục 7.5 sẽ xem chuyện này.

Công thức có một hình ảnh đơn giản: B là *hiệu* của hai đường cong đi xuống, như vẽ trong @fig:req-b-as-difference. Chúng bắt đầu ở cùng độ cao, nên B bắt đầu từ không. Đường nhanh hơn tụt xuống trước, và khoảng hở mở ra. Rồi đường chậm hơn cũng đi xuống, và khoảng hở khép lại.

::: figure fig:req-b-as-difference {fig=f1-07-b-as-difference width=1}
Trái: hai hàm mũ với 0,10 và 0,15 mỗi phút. Chiều cao của vùng màu xám là hiệu của chúng. Phải: hiệu ấy nhân với 128. Đó là B, vì ở đây $k_1/(k_2 - k_1)$ bằng 2, và lượng ban đầu là 64.
:::

::: example ex:req-chain (Sáu mươi bốn phân tử)
Cho $k_1 = 0{,}10$ và $k_2 = 0{,}15$ mỗi phút, với 64 phân tử A lúc đầu. *Sau 5 phút có bao nhiêu A, B và C?*

$$ [\mathrm{A}] = 64\,\mathrm{e}^{-\qty{0.50}{}} = \qty{38.8}{}, \qquad [\mathrm{B}] = 64 \times \frac{\qty{0.10}{}}{\qty{0.05}{}}\left(\mathrm{e}^{-\qty{0.50}{}} - \mathrm{e}^{-\qty{0.75}{}}\right) = 128 \times \qty{0.1342}{} = \qty{17.2}{}. $$
Phần còn lại là C: $64 - 38{,}8 - 17{,}2 = 8{,}0$. Các thời điểm khác cũng tính như thế:

| Thời gian, min | 0 | 5 | 8 | 15 | 30 |
| --- | --- | --- | --- | --- | --- |
| A | 64 | 38,8 | 28,8 | 14,3 | 3,2 |
| B | 0 | 17,2 | 19,0 | 15,1 | 5,0 |
| C | 0 | 8,0 | 16,3 | 34,7 | 55,9 |

Hãy so C sau 5 phút đầu với C trong 3 phút tiếp theo. Lúc đầu C đến chậm, vì nguồn cấp của nó còn phải hình thành.
:::

## Đỉnh của đường cong {#sec:req-top}

::: derivation der:req-tmax (Khi nào có nhiều B nhất?)
Ở đỉnh, độ dốc của @eq:req-chain bằng không. Thừa số đứng trước không ảnh hưởng gì đến điều này. Độ dốc của dấu ngoặc là
$$ -k_1\,\mathrm{e}^{-k_1t} + k_2\,\mathrm{e}^{-k_2t} = 0, \qquad\text{vậy}\qquad \frac{k_2}{k_1} = \mathrm{e}^{(k_2 - k_1)t}. $$
Lấy logarit rồi chia:
$$ t_\mathrm{max} = \frac{\ln(k_2/k_1)}{k_2 - k_1}. $$ {#eq:req-tmax}
:::

::: lean der:req-tmax
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng tại thời điểm trong @eq:req-tmax có nhiều B nhất, và ở mọi thời điểm khác thì ít hơn, với hai hằng số dương khác nhau bất kì. Thế là nhiều hơn việc độ dốc bằng không, vì ở điểm thấp nhất đường cong cũng nằm ngang. Có ba điều được đưa vào như giả thiết: lúc đầu có A và không có B, cả hai bước đều là bậc một, và không bước nào chạy ngược lại.
:::

Với 64 phân tử, công thức cho $\ln 1{,}5/0{,}05 = 8{,}1$ phút. Lúc ấy 28,4 phân tử là A, 19,0 là B, và 16,6 là C. Hãy thử với @eq:req-top: mỗi phút B được $0{,}10 \times 28{,}4 = 2{,}8$ phân tử, và mất $0{,}15 \times 19{,}0 = 2{,}8$.

::: figure fig:req-flat-top {fig=f1-07-flat-top width=1}
Phần được $k_1[\mathrm{A}]$ và phần mất $k_2[\mathrm{B}]$ của 64 phân tử, ở trên, và B, ở dưới. Khi phần được còn lớn hơn thì B đi lên. Ở chỗ hai đường cong cắt nhau, B lên đến đỉnh.
:::

Vậy hình vẽ của bạn phải cho thấy những điều này. A đi xuống như mọi đường cong bậc một. C bắt đầu nằm ngang, rồi càng có nhiều B thì nó leo càng dốc. Nó dốc nhất đúng ở chỗ B lên đến đỉnh. Và B lên đến đỉnh khi A vẫn còn cách không khá xa: ở đây còn 44 phần trăm A. Hãy thử các hằng số khác trong @fig:req-chain. Bạn có thể đẩy đỉnh ra xa về bên phải, và làm cho nó thấp và bẹt. Nếu bước thứ hai chậm hơn nhiều thì lúc đỉnh đến, A gần như đã hết. Nhưng bao giờ cũng còn lại một ít.

::: figure fig:req-chain {fig=f1-07-chain width=1 interactive=chain-of-two}
A, B và C với hai hằng số 0,10 và 0,15 mỗi phút. Đường nét đứt đứng ở đỉnh của B, sau 8,1 phút. Trong bản chuyển động, bạn tự đặt cả hai hằng số.
:::

## Sáu giờ sau khi rửa {#sec:req-generator}

Bây giờ đến cái cột. A là molybdenum với $k_1 = 0{,}010510$ mỗi giờ, và B là technetium với $k_2 = 0{,}115396$ mỗi giờ. Lần rửa lấy technetium ra, nên lúc tám giờ B bằng không và đồng hồ bắt đầu chạy. (Không lần rửa nào hoàn hảo. Ta tính với một lần rửa hoàn hảo.)

Có một chi tiết mới về hạt nhân. Trong 100 hạt nhân molybdenum, chỉ 87,6 hạt biến thành technetium-99m. Các hạt còn lại đi tắt đến hạt nhân kế tiếp [@lnhb]. Vậy phải nhân lượng technetium với 0,876, ở mọi thời điểm. Với câu hỏi ở đầu chương thì chi tiết này không làm thay đổi gì, vì ta so technetium với technetium.

::: example ex:req-generator (Lúc hai giờ chiều, cột đầy đến đâu?)
*Khi nào nó đầy nhất?* Theo @eq:req-tmax
$$ t_\mathrm{max} = \frac{\ln(\qty{0.115396}{}/\qty{0.010510}{})}{(\qty{0.115396}{} - \qty{0.010510}{})/\mathrm{h}} = \frac{\qty{2.3960}{}}{\qty{0.104886}{}/\mathrm{h}} = \qty{22.8}{h}. $$
Đó là gần bảy giờ sáng hôm sau.

*Sau 6 giờ thì có bao nhiêu phần của lượng ấy?* Ở hai thời điểm, phân số đứng trước @eq:req-chain như nhau, nên ta so hai dấu ngoặc:
$$ \mathrm{e}^{-\qty{0.0631}{}} - \mathrm{e}^{-\qty{0.6924}{}} = \qty{0.9389}{} - \qty{0.5004}{} = \qty{0.4385}{} \quad\text{lúc 6 h}, \qquad \qty{0.7866}{} - \qty{0.0716}{} = \qty{0.7149}{} \quad\text{lúc 22,8 h}. $$
Thương số là 0,613. *Lúc hai giờ chiều, cột có 61 phần trăm của lượng cao nhất.* Câu trả lời 3 của cuộc bỏ phiếu là đúng.

| Số giờ sau khi rửa | 3 | 6 | 12 | 24 | 48 | 72 |
| --- | --- | --- | --- | --- | --- | --- |
| Phần của lượng cao nhất, % | 37 | 61 | 88 | 99,9 | 84 | 66 |
:::

::: figure fig:req-generator-curve {fig=f1-07-generator-curve width=1 interactive=second-wash}
Technetium trong cột sau lần rửa lúc tám giờ, tính bằng phần trăm của lượng cao nhất. Trong bản chuyển động, bạn chọn giờ rửa lần thứ hai và xem sáng hôm sau có bao nhiêu.
:::

Hãy nhìn lại các câu trả lời sai của cuộc bỏ phiếu. "Một phần tư" coi việc đầy lại là một đường thẳng. Nhưng cột đầy nhanh lúc đầu, khi còn ít technetium để phân rã, và đầy chậm lúc cuối. "Một nửa" thì gần với một ý hay. Nếu molybdenum cho một nguồn cấp đều đặn thì theo @eq:req-approach, sau một chu kì bán rã của technetium, cột đi được nửa đường đến giá trị dừng. Nhưng nguồn cấp yếu dần theo thời gian, đỉnh thấp hơn giá trị dừng ấy, và vì vậy 6 giờ đưa bạn đi hơn nửa đường đến đỉnh. Còn "gần như không có gì" thì đã so với một con số sai. Sáu phần trăm của molybdenum là ít đối với molybdenum. Đối với technetium, đó là phần lớn của tất cả những gì sẽ có.

Vậy mỗi ngày rửa một lần là hợp với cặp này, và bản hướng dẫn ở đầu chương cũng nói thế [@eanm2019, page 68]. Sau 24 giờ, cột mới qua đỉnh một giờ, mà gần đỉnh thì đường cong nằm gần như ngang. Dược sĩ có đến muộn hai giờ cũng chẳng ai nhận ra.

::: remark rem:req-label (Vì sao nhãn của nhà sản xuất ghi 47 phần trăm)
Nhãn của một máy phát thật ghi rằng sau 6 giờ đạt khoảng 47 phần trăm của mức cực đại, và sau 23 giờ đạt 95 phần trăm [@dailymed2026b]. Ta có 61 phần trăm. Ai sai? Có lẽ không ai cả. Nói "bao nhiêu phần" thì phải có một cái toàn bộ, và hai bên có thể đã dùng hai cái khác nhau.

Ta đã so technetium với lượng cao nhất của nó sau lần rửa này. Bạn cũng có thể so nó với lượng molybdenum có trong cột vào đúng lúc ấy. Thương số này không có đỉnh. Nó đi lên rồi dừng lại, như bạn sẽ thấy ở phần sau. Lúc 6 giờ, nó đã đi được $1 - \mathrm{e}^{-(k_2 - k_1)t} = 47$ phần trăm quãng đường. Đó là con số trên nhãn. Nhưng lúc 23 giờ nó cho 91 phần trăm chứ không phải 95, và nhãn không nói các con số của nó được tìm ra thế nào. Vậy đây là một lời đoán, và nó giải thích được một trong hai con số. Thói quen nên giữ lại là câu hỏi: *phần trăm của cái gì?*
:::

## Con đi theo mẹ {#sec:req-follows}

Nếu suốt nhiều ngày không ai rửa cột thì sao? Số hạng $\mathrm{e}^{-k_2t}$ tắt nhanh, và sau hai ngày nó chỉ còn 0,4 phần trăm. Còn lại $\mathrm{e}^{-k_1t}$, hàm mũ của *molybdenum*. Vậy technetium, vốn có chu kì bán rã 6 giờ, bây giờ giảm với chu kì 66 giờ. Nó không bền hơn trước. Trong mỗi giờ, khả năng mỗi hạt nhân rơi xuống vẫn như cũ. Nhưng có hạt mới đến, và nguồn cấp quyết định nhịp độ (@fig:req-daughter-follows).

Người trong bệnh viện không đếm hạt nhân. Họ đo *hoạt độ phóng xạ*, tức là số hạt nhân biến đổi trong mỗi giây. Nó bằng $k$ nhân với số hạt nhân, vậy là $k_1N_1$ cho molybdenum và $k_2N_2$ cho technetium. Với thừa số 0,876, thương số của hai hoạt độ là
$$ \frac{k_2N_2}{k_1N_1} = \qty{0.876}{}\,\frac{k_2}{k_2 - k_1}\left(1 - \mathrm{e}^{-(k_2 - k_1)t}\right). $$ {#eq:req-activity}
Sau một thời gian dài, dấu ngoặc bằng 1, và thương số dừng ở $0{,}876 \times 0{,}115396/0{,}104886 = 0{,}964$. Cả hai hoạt độ đều giảm, và chúng giảm cùng nhau, như người mẹ đi xa dần, dắt theo đứa con.

::: figure fig:req-daughter-follows {fig=f1-07-daughter-follows width=1}
Hai hoạt độ trong một cái cột không ai rửa thêm sau lúc đầu. Trên trục là các luỹ thừa của mười, nên một hàm mũ là một đường thẳng. Sau hai ngày, hai đường chạy song song. Đường nét đứt là technetium được lấy ra khỏi cột sau ba ngày. Nó không còn nguồn cấp, và giảm với chu kì bán rã của riêng nó.
:::

Ở đỉnh, technetium được bao nhiêu thì mất bấy nhiêu, như trong @eq:req-top. Khi có thừa số ấy, phần được là $0{,}876\,k_1N_1$ và phần mất là $k_2N_2$, nên ở đó thương số đúng bằng 0,876. Đến lúc ấy còn 78,7 phần trăm molybdenum. Vậy lần rửa tốt nhất cho $0{,}876 \times 0{,}787 = 0{,}69$ của hoạt độ mà molybdenum có lúc đầu.

::: example ex:req-milking (Các buổi sáng trong tuần)
Một cái cột được rửa sạch lúc tám giờ sáng thứ Hai, rồi sau đó sáng nào cũng rửa lúc tám giờ. *Những ngày tiếp theo nó cho bao nhiêu?*

Trong 24 giờ, molybdenum giảm còn $\mathrm{e}^{-0{,}25225} = 0{,}777$. Ngày nào cũng bắt đầu với một cột rỗng, và với 0,777 lần lượng molybdenum của hôm trước. Mọi thứ khác đều như nhau. Vậy mỗi lần rửa cho 0,777 lần của lần trước. Lần đầu cho 0,689, và bảng tính cả hai hoạt độ bằng phần trăm của molybdenum hôm thứ Hai:

| Buổi sáng | Thứ Ba | Thứ Tư | Thứ Năm | Thứ Sáu | Thứ Bảy | Chủ nhật | Thứ Hai |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mo-99 | 78 | 60 | 47 | 36 | 28 | 22 | 17 |
| Tc-99m | 69 | 53 | 42 | 32 | 25 | 20 | 15 |

Đến thứ Hai tuần sau, cột cho 22 phần trăm của lượng nó cho hôm thứ Ba. Chẳng có gì hỏng cả. Molybdenum đã hết dần, và phải có một cột mới.
:::

::: figure fig:req-generator-week {fig=f1-07-generator-week width=1}
Hoạt độ trong cột suốt một tuần, mỗi sáng rửa một lần, tính bằng phần trăm của molybdenum hôm thứ Hai. Lần nào technetium cũng bắt đầu lại từ không, và mỗi vòm cao bằng 0,777 lần vòm trước.
:::

::: check chk:two-steps-in-a-row
1. Hãy viết các quy tắc cho độ dốc của A → B → C → D, với ba hằng số. Hãy kiểm tra chúng bằng cách lấy tổng.
2. Cho $k_1 = 0{,}30$ và $k_2 = 0{,}10$ mỗi giờ. Khi nào có nhiều B nhất? Điều gì thay đổi khi hai hằng số đổi chỗ cho nhau?
3. Ở đỉnh của B, có người đo được $[\mathrm{A}] = \qty{0.20}{mol/L}$, với cặp hằng số đầu tiên của câu 2. Lúc ấy có bao nhiêu B?
4. Một bạn vẽ C thành một đường cong dốc nhất ở lúc đầu. Bạn ấy đang nghĩ gì về B?
5. Vì sao $u = [\mathrm{B}]\,\mathrm{e}^{k_2t}$ không bao giờ giảm?
:::

Trong cả hai ví dụ, các hằng số là do tự nhiên cho sẵn. Nếu một bước nhanh hơn bước kia rất nhiều thì sao? Khi ấy công thức trở nên ngắn, và đôi khi bạn chẳng nhìn thấy chất ở giữa đâu cả.
