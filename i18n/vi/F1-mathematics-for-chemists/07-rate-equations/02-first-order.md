---
title: Bậc một
source: content/F1-mathematics-for-chemists/07-rate-equations/02-first-order.md
source_hash: bbb80d79
translator: agent:vi-2026-12
reviewed_by: ""
---

Người bạn thứ tư ngồi xuống cạnh bạn. Chị ấy có một công thức riêng, dài hơn của bạn. Chị nói công thức ấy bắt đầu ở 100, lúc nào cũng theo quy tắc $\mathrm{d}N/\mathrm{d}t = -kN$, và cho 62 lúc hai giờ. Bạn thì có 50. Ai đúng?

Có thể cả hai đều đúng. Ta chỉ có quy tắc cho độ dốc và điểm xuất phát, và chưa ai chứng tỏ rằng chúng xác định *một* đường cong duy nhất. Trong @fig:req-slope-field, mỗi điểm có một vạch ngắn chứ không phải hai, nên bạn có thể nghi ngờ chị. Nhưng một trường vẽ trên giấy có nhiều chỗ trống, và nghi ngờ thì chưa phải là chứng minh.

Mục này làm hai việc. Trước hết ta tìm đường cong mà không phải đoán. Sau đó ta trả lời người bạn.

## Mỗi thứ về một bên {#sec:req-separate}

Ở Chương 5, bạn lấy đường cong từ độ dốc bằng cách cộng các dải lại. Muốn thế, bạn phải biết độ dốc ở mỗi thời điểm. Ở đây bạn chỉ biết độ dốc khi đã biết $N$, mà $N$ lại là thứ bạn đang tìm. Con rắn tự cắn đuôi mình.

Vậy hãy hỏi một câu hay hơn. Đừng hỏi mỗi giờ mất đi bao nhiêu hạt nhân. Con số ấy thay đổi luôn. Hãy hỏi mỗi giờ mất đi *tỉ lệ* nào. Tỉ lệ ấy không bao giờ đổi, và nó là $k$. Tỉ lệ là độ dốc chia cho độ cao, và @eq:slo-relative cho biết đó là gì: độ dốc của logarit. Viết theo logarit thì phương trình khó trở nên dễ. Độ dốc không đổi là một đường thẳng.

Cách viết thông thường gồm năm bước. Nó có tên là [tách biến]{.idx}, và dùng cho một nồng độ $c$ cũng giống như cho các hạt nhân.

::: derivation der:req-first (Bậc một trong năm bước)
1. *Viết quy tắc và điểm xuất phát.*
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = -k\,c, \qquad c = c_0 \text{ tại } t = 0. $$
2. *Tách ra.* Đưa mọi thứ có $c$ sang trái và mọi thứ có $t$ sang phải. Chia cho $c$ và nhân với $\mathrm{d}t$:
$$ \frac{\mathrm{d}c}{c} = -k\,\mathrm{d}t. $$
3. *Cộng cả hai vế*, từ lúc bắt đầu đến thời điểm $t$. Bên trái, nồng độ chạy từ $c_0$ đến $c$, và bên phải, thời gian chạy từ 0 đến $t$. Bên trong tích phân ta viết $x$ và $t'$, vì $c$ và $t$ bây giờ đã là tên của hai điểm cuối:
$$ \int_{c_0}^{c} \frac{\mathrm{d}x}{x} = -k \int_0^t \mathrm{d}t'. $$
4. *Tính các tích phân.* Bên trái là @eq:are-log. Bên phải là một hình chữ nhật.
$$ \ln\frac{c}{c_0} = -k\,t. $$ {#eq:req-log}
5. *Gỡ logarit ra.*
$$ c = c_0\,\mathrm{e}^{-kt}. $$ {#eq:req-exp}
:::

Rồi đến phép thử ở @sec:req-put-back: độ dốc bằng $-k$ nhân với độ cao, và ở $t = 0$ đường cong nằm tại $c_0$. Cả hai đều đúng.

::: figure fig:req-separation {fig=f1-07-separation width=1}
Phép biến đổi nhìn như việc xếp đồ. Cái gì thuộc về nồng độ thì sang trái, cái gì thuộc về thời gian thì sang phải. Sau đó mỗi bên là một diện tích bạn đã biết.
:::

Bước 2 có được phép không? Kí hiệu $\mathrm{d}c/\mathrm{d}t$ là một độ dốc chứ không phải một phân số, vậy làm sao nhân với nửa dưới của nó được? Hãy đọc bước 2 như một cách viết tắt. Viết đầy đủ thì nó là
$$ \frac{1}{c}\,\frac{\mathrm{d}c}{\mathrm{d}t} = -k, $$
và bây giờ hãy cộng cả hai vế theo *thời gian*. Vế trái là độ dốc của $\ln c$, nên diện tích của nó là độ biến thiên của $\ln c$. Đó chính là vế trái của bước 4. Đằng sau cách viết tắt là quy tắc dây chuyền, và nó luôn đúng, miễn là bạn không chia cho không.

::: pitfall pit:req-constant (Hằng số đến muộn)
Giả sử bạn tính tích phân mà không ghi hai điểm cuối. Bạn được $\ln c = -kt$, rồi $c = \mathrm{e}^{-kt}$. Lúc ấy bạn mới nhớ đến hằng số, và viết $c = \mathrm{e}^{-kt} + C$. Hãy thay trở lại. Độ dốc là $-k\,\mathrm{e}^{-kt}$, còn quy tắc đòi $-k\,(\mathrm{e}^{-kt} + C)$. Công thức sai với mọi $C$ khác không, và @fig:req-late-constant cho thấy nó sai thế nào.

Hằng số xuất hiện lúc bạn lấy tích phân, và nó phải đứng ở đó: $\ln c = -kt + C$. Khi ấy luỹ thừa biến tổng thành tích, $c = \mathrm{e}^{C}\,\mathrm{e}^{-kt}$. Thừa số đứng trước là giá trị ban đầu $c_0$. Nếu bạn ghi hai điểm cuối vào tích phân ngay từ đầu thì không thể mắc lỗi này.
:::

::: figure fig:req-late-constant {fig=f1-07-late-constant width=1}
Cả hai đường cong bắt đầu ở 100. Ở đường thấp hơn, hằng số đứng đúng chỗ, và đường ấy đi theo các vạch ngắn của quy tắc. Đường nét đứt được cộng 40 vào lúc cuối, và nó cắt ngang qua các vạch. Sau 12 giờ, nó ở 55 và giảm 1,7 mỗi giờ, trong khi quy tắc đòi 6,3.
:::

## Một điểm xuất phát, một đường cong {#sec:req-one-curve}

Bây giờ đến người bạn. Ta không biết công thức của chị, và cũng không cần biết. Ta thử *mọi* công thức theo đúng quy tắc, tất cả trong một lần.

::: derivation der:req-one-solution (Vì sao không có đường cong thứ hai)
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Cho $y$ là một hàm bất kì của thời gian, theo quy tắc $\mathrm{d}y/\mathrm{d}t = -k\,y$ và bắt đầu ở $c_0$. Hãy so nó với đường cong của ta bằng cách chia. Nếu $y$ là một đường cong khác thì có lúc thương số phải thay đổi.

<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Chia cho $\mathrm{e}^{-kt}$ cũng là nhân với $\mathrm{e}^{kt}$. Vậy hãy xét $q = y\,\mathrm{e}^{kt}$. Theo quy tắc của tích, độ dốc của nó là
$$ \frac{\mathrm{d}q}{\mathrm{d}t} = \frac{\mathrm{d}y}{\mathrm{d}t}\,\mathrm{e}^{kt} + y\,k\,\mathrm{e}^{kt}. $$
Dùng quy tắc cho số hạng thứ nhất:
$$ \frac{\mathrm{d}q}{\mathrm{d}t} = -k\,y\,\mathrm{e}^{kt} + k\,y\,\mathrm{e}^{kt} = 0. $$
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Độ dốc của $q$ bằng không ở mọi thời điểm. Một hàm số không bao giờ có độ dốc thì giữ nguyên giá trị đầu tiên, và giá trị ấy là $q = c_0$. Vậy $y\,\mathrm{e}^{kt} = c_0$, và
$$ y = c_0\,\mathrm{e}^{-kt}. $$
:::

::: lean der:req-one-solution
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng hai đại lượng có cùng quy tắc $\mathrm{d}y/\mathrm{d}t = -k\,y$ và cùng điểm xuất phát thì bằng nhau ở mọi thời điểm về sau. Lean cũng đã kiểm tra rằng @eq:req-exp theo đúng quy tắc. Có một điều được đưa vào như giả thiết: quy tắc đúng ở mọi thời điểm kể từ lúc bắt đầu, với cùng một $k$. Việc technetium theo quy tắc ấy không nằm trong chứng minh. Chỉ có phép đo mới cho thấy được.
:::

Người bạn muốn viết thế nào cũng được. Nếu công thức của chị bắt đầu ở 100 và theo đúng quy tắc, nó cho 50 lúc hai giờ. Nếu nó cho 62 thì chị đã mắc lỗi, và bạn biết điều đó trước khi nhìn thấy tờ giấy.

Phép chứng minh không hề chia cho $y$, nên nó gồm cả một trường hợp mà bước 2 phải bỏ qua. Một cái lọ rỗng lúc đầu thì rỗng mãi. Đó cũng là một đường cong, đường phẳng nhất trong tất cả.

::: figure fig:req-one-curve {fig=f1-07-one-curve width=1}
Bên trái là ba nghiệm của $\mathrm{d}N/\mathrm{d}t = -kN$. Chúng đến gần nhau mà không bao giờ gặp nhau. Bên phải là một hình vẽ không thể đúng. Hai đường cong cắt nhau, và ở chỗ cắt, một độ cao sẽ có hai độ dốc.
:::

@fig:req-one-curve cho thấy điều này có nghĩa gì với cả trường độ dốc. Hai nghiệm không bao giờ cắt nhau, vì điểm cắt sẽ là một điểm xuất phát có hai đường cong. Chúng cũng không chạm được vào nhau. Về lí thuyết, bạn có thể suy ra quá khứ từ hiện tại: ai biết $k$ và biết hôm nay có gì thì biết tuần trước có gì. Mọi cách xác định tuổi bằng hạt nhân phóng xạ đều sống nhờ điều này.

::: remark rem:req-empty-bucket (Một quy tắc có hai đáp án)
Không phải quy tắc nào cho độ dốc cũng ngoan như thế. Nước chảy ra khỏi một cái xô qua một lỗ thủng, và một mô hình tốt nói rằng độ cao $h$ của nước giảm với tốc độ tỉ lệ với căn bậc hai của nó, $\mathrm{d}h/\mathrm{d}t = -a\sqrt{h}$. Bây giờ bạn bước vào phòng và thấy cái xô rỗng. Nó cạn từ lúc nào? Bạn không thể biết. Một xô cạn lúc giữa trưa và một xô cạn lúc ba giờ thì bây giờ cùng là một cái xô rỗng. Nhiều đường cong chạy vào cùng một điểm, và phương trình không phân biệt được chúng. Các phương trình tốc độ trong chương này được dựng từ tổng và tích của các nồng độ, và với chúng, một điểm xuất phát cho một đường cong.
:::

## Hỏi đường cong một thời điểm {#sec:req-ask}

Phương trình trả lời hai loại câu hỏi. *Đến lúc này còn bao nhiêu?* Hãy dùng @eq:req-exp. *Khi nào thì còn chừng này?* Lúc ấy ẩn là thời gian, và @eq:req-log là dạng tiện hơn. Hãy lật nó lại một lần rồi giữ lấy:
$$ t = \frac{1}{k}\,\ln\frac{c_0}{c}. $$ {#eq:req-time}

::: example ex:req-bottle (Cái lọ dùng được bao lâu?)
Một ca chụp cần ít nhất một phần mười lượng technetium có trong lọ lúc tám giờ. Đây là con số đặt ra cho bài tính, không phải quy định của bệnh viện nào. *Đến khi nào thì vẫn còn đủ?*

Thương số $c_0/c$ là 10, và $\ln 10 = 2{,}303$. Vậy
$$ t = \frac{\qty{2.303}{}}{\qty{0.1154}{1/h}} = \qty{20.0}{h}. $$
Đó là bốn giờ sáng hôm sau. *Kiểm tra:* ba chu kì bán rã là 18 h và để lại một phần tám, tức là 12,5 phần trăm. Hai giờ sau thì ít hơn một chút. Tốt.

*Còn tám giờ sáng hôm sau?* Sau 24 h, tỉ lệ còn lại là $\mathrm{e}^{-0{,}1154 \times 24} = 0{,}063$, tức là 6,3 phần trăm. Lọ của hôm qua không dùng được nữa, và phải rửa cột lần nữa.
:::

Chỉ có thương số là đáng kể, và cứ thêm một thừa số mười thì lại mất chừng ấy thời gian (@fig:req-factors-of-ten).

| Tỉ lệ còn lại | 1/2 | 1/e | 1/10 | 1/100 | 1/1000 |
| --- | --- | --- | --- | --- | --- |
| Thời gian, theo đơn vị $1/k$ | 0,693 | 1 | 2,303 | 4,605 | 6,908 |
| Với cái lọ | 6,0 h | 8,7 h | 20,0 h | 39,9 h | 59,9 h |

::: figure fig:req-factors-of-ten {fig=f1-07-factors-of-ten width=1}
Cái lọ trên một thang thời gian. Cứ mỗi đoạn 20 giờ thì chín phần mười số đang có mất đi. Ở dưới là các chu kì bán rã. Một thừa số mười bằng 3,32 chu kì.
:::

Nếu bạn nhìn cái lọ suốt một ngày thì bạn thấy gì? Chẳng thấy gì cả. @fig:req-first-three-views kể lại điều đó theo ba cách nhìn.

::: figure fig:req-first-three-views {fig=f1-07-first-three-views width=1}
Một lọ technetium, ba lần. Mắt không thấy gì xảy ra. Trong 64 hạt nhân, trung bình cứ mỗi chu kì bán rã có một nửa rơi xuống, ở đây do máy tính bốc thăm. Các kí hiệu nói tất cả trong một dòng.
:::

## Nước đường giữ lời hứa, gần như thế {#sec:req-wilhelmy}

Bạn đã biết ngày đo của Wilhelmy với nước đường ở @sec:a-rate-over-an-interval. Ở @sec:slo-sugar-law, ta lấy các độ dốc từ số đo của ông và thấy chúng hợp với một tỉ lệ không đổi. Ông thì đi hướng ngược lại. Ông viết phương trình tốc độ trước. Với $Z$ là đường, $T$ là thời gian, $S$ là acid và $M$ là một hằng số, phương trình trong bài báo của ông là
$$ -\frac{\mathrm{d}Z}{\mathrm{d}T} = MZS, $$
rồi ông lấy tích phân: "log $Z$" bằng $-MST$ cộng một hằng số, và ông tìm hằng số từ lượng đường lúc đầu [@wilhelmy1850; @leicester1952]. Ông đã làm năm bước, bằng những chữ khác. Ông cũng nhận xét rằng theo công thức này, nói cho chặt chẽ, phản ứng không bao giờ kết thúc.

Bây giờ ta thử đường cong chứ không thử các độ dốc. Chín số đo đầu tiên, trong hai giờ đầu, cho đường thẳng tốt nhất đi qua điểm xuất phát với $k = 0{,}00315$ mỗi phút. Rồi ta để đường cong ấy chạy đến cuối ngày và xem nó đúng đến đâu. Bảng này giữ thêm một chữ số, $k = 0{,}003145$, và chỉ làm tròn ở cuối.

| Thời gian, min | 0 | 60 | 120 | 240 | 390 | 510 | 630 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Đường còn lại, đo được, % | 100 | 83,2 | 68,2 | 46,0 | 25,7 | 17,7 | 13,1 |
| Đường cong của hai giờ đầu, % | 100 | 82,8 | 68,6 | 47,0 | 29,3 | 20,1 | 13,8 |
| Hiệu | 0 | +0,3 | −0,3 | −1,0 | −3,6 | −2,4 | −0,7 |

::: figure fig:req-wilhelmy {fig=f1-07-wilhelmy-exponential width=1}
Đường của năm 1850. Đường cong chỉ có một hằng số, và hằng số ấy chỉ lấy từ hai giờ đầu (các điểm tô đặc). Ở dưới là hiệu giữa số đo và đường cong. Các hiệu này đi xuống trong những giờ ấm của ngày rồi đi lên lại khi chiều mát [@wilhelmy1850].
:::

Một đường cong lấy từ hai giờ nói trước được tám giờ nữa, và nó không bao giờ sai quá bốn phần trăm của lượng đường lúc đầu. Như thế là tốt. Nhưng hãy nhìn phần dưới của @fig:req-wilhelmy. Các hiệu không nhảy lên nhảy xuống như sai số. Chúng đi xuống một mạch rồi trở lên một mạch. Một dãy hiệu có hình dạng thì cho biết phương trình đang thiếu một điều gì đó.

Thiếu gì? Hãy tìm bước nào không đúng. Ở bước 3, ta đưa $k$ ra ngoài tích phân, và chỉ được làm thế khi $k$ không đổi suốt ngày. Ống ở 15,5 °C vào buổi sáng, 18 °C sau năm tiếng rưỡi, và 14,5 °C vào buổi tối. Không có bước ấy, phép biến đổi vẫn dùng được. Nó cho
$$ \ln\frac{c}{c_0} = -\int_0^t k\,\mathrm{d}t'. $$ {#eq:req-k-varies}
Vậy logarit đếm *diện tích* dưới $k$ (@fig:req-area-under-k). Từ phút 240 đến phút 330, trên đường đến số đo ấm nhất, logarit giảm 0,0038 mỗi phút. Trong ba giờ cuối, nó giảm 0,0028 mỗi phút. Đường cong không cần một định luật mới. Nó cần một căn phòng có nhiệt độ đứng yên. Chính Wilhelmy cũng nói thế: ông giải thích các chỗ lệch nhỏ bằng những thay đổi thất thường của nhiệt độ [@wilhelmy1850; @leicester1952].

::: figure fig:req-area-under-k {fig=f1-07-area-under-k width=1}
Hằng số trong năm phần của ngày, lấy từ các số đo năm 1850. Diện tích của mọi khối gộp lại là 2,03, và đó là $\ln(100/13{,}1)$. Đường nét đứt là hằng số của hai giờ đầu, 3,15, lấy từ đường thẳng tốt nhất qua chín số đo đầu tiên. Ba nhiệt độ là những nhiệt độ mà Wilhelmy ghi [@wilhelmy1850].
:::

Đây là một thói quen tốt: khi một nghiệm không khớp, đừng vứt phương trình đi ngay. Hãy đi lại từng bước của phép biến đổi và hỏi mỗi bước đã cần điều gì.

::: check chk:first-order
1. Hãy tách biến trong $\mathrm{d}c/\mathrm{d}t = -k\,c^2$ và trong $\mathrm{d}c/\mathrm{d}t = -k\,c\,t$. Không cần lấy tích phân. Bạn có tách được cả $\mathrm{d}c/\mathrm{d}t = r_0 - k\,t\,c$ không?
2. Một người bạn viết $\ln c = -kt$ cho một phản ứng bắt đầu với 2,0 mol/L. Công thức này cho gì tại $t = 0$, và nó thiếu gì?
3. Một phản ứng bậc một đã dùng hết 20 phần trăm chất sau 10 phút. Sau 30 phút, bao nhiêu đã dùng hết? Không phải 60 phần trăm.
4. Lúc tám giờ, hai cái lọ có 100 và 30 đơn vị technetium. Khi nào lọ thứ nhất có lượng mà lọ thứ hai có lúc tám giờ? Và khi nào cả hai có như nhau?
5. Trong @fig:req-wilhelmy, hiệu lớn nhất ở phút 390, nhưng số đo ấm nhất là ở phút 330. Vì sao sau giờ ấm nhất hiệu vẫn lớn thêm? Hãy dùng @eq:req-k-varies.
:::

Bậc một là trường hợp dễ chịu. Ẩn đứng một mình, và một phép chia là tách nó ra được. Nếu hai phân tử phải gặp nhau thì sao? Nếu B biến trở lại thành A, hoặc nếu lúc nào cũng có thứ gì đó chảy vào thì sao?
