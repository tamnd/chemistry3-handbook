---
title: Một nốt
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/01-a-tone.md
source_hash: 36d61b45
translator: agent:vi-2026-12
reviewed_by: ""
---

Âm thoa là một miếng thép có hai nhánh. Khi bị gõ, hai nhánh rung qua rung lại, và mỗi lần chúng đẩy không khí một cái. Loại âm thoa thường gặp nhất rung 440 lần trong một giây [@wikipediatuningfork2026]. Micro biến các cú đẩy thành điện áp, và màn hình vẽ điện áp theo thời gian. Đường cong đi lên rồi đi xuống, lúc nào cũng theo một kiểu, như đường trong @fig:wav-tone.

Tiếng ngân của ethanol là bảy đường cong như thế chồng lên nhau. Trước khi tách nó ra, hãy nhìn một đường.

## Ba con số {#sec:wav-three-numbers}

Bạn phải nói bao nhiêu điều về một nốt để một người bạn chưa thấy nó cũng vẽ được? Ba con số là đủ.

::: figure fig:wav-tone {fig=f1-10-tone width=0.85}
Một nốt và ba con số của nó. Biên độ là một độ cao, một lần dao động mất thời gian $1/\nu$, và pha cho biết nốt đang ở chỗ nào của dao động khi đồng hồ bắt đầu chạy.
:::

Con số thứ nhất là độ cao của đỉnh sóng so với đường giữa. Nó được gọi là [biên độ]{.idx}, và ta viết $s_0$. Con số thứ hai là [tần số]{.idx} $\nu$ (đọc là "nu"), tức là số dao động trọn vẹn trong một giây. Đơn vị của nó là $1/\mathrm{s}$, và với dao động thì đơn vị này có tên là hertz, Hz. Một nốt 440 Hz cần $1/440$ giây cho một lần dao động, tức là 2,27 ms. Thời gian này là [chu kì]{.idx}.

Con số thứ ba trả lời một câu hỏi dễ bị quên. Nốt đang ở đâu khi đồng hồ bắt đầu chạy? Trên đỉnh, trên đường đi xuống, hay ở đáy? Ta nói điều đó bằng một góc $\varphi$ ("phi"), gọi là [pha]{.idx}. Một dao động trọn vẹn là một vòng đầy, $2\pi$.

Cả ba cùng làm nên tín hiệu $s$ tại mỗi thời điểm $t$:

$$ s(t) = s_0\,\cos(2\pi\nu t + \varphi). $$ {#eq:wav-tone}

Hãy đọc dấu ngoặc từ trong ra. Tích $\nu t$ là hertz nhân với giây, một số không có đơn vị: nó đếm số dao động từ lúc đầu. Mỗi dao động là một góc $2\pi$, nên $2\pi\nu t$ là góc mà nốt đã đi qua. Pha là góc nó đã có sẵn lúc đầu. Nhiều sách viết $\omega$ ("omega") cho $2\pi\nu$ và gọi nó là tần số góc. Khi ấy trong ngoặc là $\omega t + \varphi$.

::: example ex:wav-one-reading (Một lần đọc của một nốt)
Một nốt có biên độ 2,0 mV, tần số 422 Hz và pha bằng không. Máy chỉ bao nhiêu tại 1,0 ms sau lúc đầu?

Số dao động từ lúc đầu là $\qty{422}{Hz} \times \qty{0.0010}{s} = 0{,}422$, gần nửa lần dao động. Góc là $2\pi \times 0{,}422 = 2{,}65$ tính bằng radian, và
$$ s = \qty{2.0}{mV} \times \cos \qty{2.65}{} = \qty{-1.8}{mV}. $$
Dấu trừ là hợp lí. Sau nửa lần dao động thì nốt ở đáy, tại $-2{,}0$ mV.
:::

::: pitfall pit:wav-degrees (Máy tính bỏ túi nghĩ bằng độ)
Bấm $\cos 2{,}65$ trên một máy tính đang đặt ở chế độ độ, và nó hiện 0,999. Dấu ngoặc của @eq:wav-tone tính bằng radian. Một phép thử nhanh: cosin của 3,14 phải gần bằng $-1$.
:::

Một nốt đứng riêng thì pha của nó chẳng có gì hay, vì bạn bấm đồng hồ lúc nào cũng được. Hai nốt thì khác. @fig:wav-phase vẽ hai nốt có cùng biên độ và cùng tần số. Nốt thứ hai có $\varphi = \pi/2$, một phần tư vòng. Nó đi trước: mỗi đỉnh sóng của nó đến *sớm hơn* một phần tư chu kì. Bạn có thể đọc điều này từ công thức. Dấu ngoặc thứ hai đạt đến $2\pi$ sớm hơn, vì nó xuất phát từ $\pi/2$.

::: figure fig:wav-phase {fig=f1-10-phase width=0.85}
Hai nốt 440 Hz. Nốt vẽ bằng nét đứt đi trước một phần tư dao động, tức là 0,57 ms.
:::

## Từ tiếng ngân đến ánh sáng {#sec:wav-clocks}

Hoá học đầy những thứ dao động, và chúng khác nhau chủ yếu ở tần số. Các hạt nhân hydrogen trong nam châm của ta quay ở 400 MHz. Các nguyên tử của một phân tử dao động so với nhau nhanh hơn thế hàng trăm nghìn lần.

::: example ex:wav-co2 (Một lần dao động của carbon dioxide)
Trong một dao động của $\ce{CO2}$, nguyên tử carbon đi về một phía còn hai nguyên tử oxygen đi về phía kia. Các bảng ghi dao động này ở \qty{2349}{cm^{-1}} [@nistco2vib2026]. Đây là một [số sóng]{.idx}, tức là số sóng của ánh sáng cùng tần số nằm vừa trong một xentimét. Một lần dao động mất bao lâu?

Ánh sáng đi được $\const[4]{c}$ trong một giây. Vì vậy số sóng đi qua trong một giây bằng số sóng trong một mét nhân với quãng đường đi trong một giây. Một mét có 100 cm, và
$$ \nu = \const[4]{c} \times \qty{2.349e5}{1/m} = \qty{7.04e13}{Hz} = \qty{70.4}{THz}. $$
Một lần dao động mất $1/\nu = \qty{1.42e-14}{s}$, hay 14,2 fs. Một femtô giây, fs, là \qty{1e-15}{s}.
:::

@fig:wav-ladder đặt những dao động như thế lên cùng một thang. Giữa tiếng ngân và dao động của phân tử là mười một luỹ thừa của mười. Không máy nào đo được hết, nhưng toán học của chương này không bận tâm. Nốt nào cũng là một nốt.

::: figure fig:wav-ladder {fig=f1-10-ladder width=1}
Sáu thứ dao động, trên một thang mà mỗi bậc là một thừa số 1000. Dưới đường thẳng ghi tần số và thời gian của một lần dao động.
:::

## Hai nốt cùng một lúc {#sec:wav-two-tones}

Hai âm thoa cùng kêu. Micro ghi lại gì? Không khí bên cạnh nó bị cả hai đẩy, và các cú đẩy cộng lại. Nếu vào lúc này âm thoa thứ nhất cho 2 mV và âm thoa thứ hai cho $-1{,}5$ mV, thì điện áp là 0,5 mV.

::: definition def:wav-superposition (Cộng các tín hiệu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự chồng chập** của hai tín hiệu là tổng của chúng tại mỗi thời điểm:
$$ s(t) = s_1(t) + s_2(t). $$ {#eq:wav-superposition}
:::

Các tín hiệu cộng lại đơn giản như vậy là một điều nói về tự nhiên, và phải có người kiểm tra nó. Nó đúng khi không tín hiệu nào làm tín hiệu kia thay đổi. Âm thanh không quá to thì đúng như thế, điện áp trong một cuộn dây cũng thế, và ánh sáng trong chân không cũng thế. Tiếng ngân của ethanol là tổng của những gì các hạt nhân hydrogen ở hai nguyên tử carbon của nó gửi đến cuộn dây [@wikipedianmr2026].

Bây giờ hãy cộng hai nốt cùng tần số, với biên độ 3 và 2. Có thể bạn đoán là 5. @fig:wav-add-and-cancel cho thấy điều đó chỉ xảy ra khi cả hai cùng ở trên đỉnh một lúc. Khi một nốt ở đáy trong lúc nốt kia ở trên đỉnh, tổng có biên độ 1.

::: figure fig:wav-add-and-cancel {fig=f1-10-add-and-cancel width=1}
Cùng hai nốt ấy, với biên độ 3 và 2, ở hai vị trí. (a) Cùng nhịp: tổng có biên độ 5. (b) Ngược nhau: tổng có biên độ 1.
:::

Với hai biên độ bằng nhau, tổng thậm chí có thể là không có gì. Hai cái loa có thể cùng kêu mà ở một chỗ lại im lặng. Năng lượng không biến mất. Nó đi đến những chỗ khác, nơi hai nốt cùng nhịp. Với những vị trí nằm giữa hai trường hợp này, ta cần một dụng cụ tốt hơn việc vẽ các đường cong, và @sec:a-number-that-turns làm ra nó.

## Phách {#sec:wav-beats}

Nếu hai tần số khác nhau một chút thì sao? Khi ấy hai nốt không thể cùng nhịp mãi. @fig:wav-two-tones-beat bắt đầu với cả hai trên đỉnh. Nốt nhanh hơn vượt thêm một chút sau mỗi lần dao động. Sau một thời gian, nó đi trước nửa lần dao động, và hai nốt triệt tiêu nhau. Sau ngần ấy thời gian nữa, nó đi trước trọn một lần, và hai nốt lại cùng nhịp.

::: figure fig:wav-two-tones-beat {fig=f1-10-two-tones-beat width=1 interactive=beat-of-two}
Hai nốt 10 Hz và 11 Hz, và tổng của chúng. Trong một giây, nốt nhanh hơn dao động nhiều hơn một lần. Vì vậy tổng mạnh lên mỗi giây một lần.
:::

Tổng kêu to, nhỏ, rồi lại to. Đó là một [phách]{.idx}. Bao lâu thì có một phách? Nốt nhanh hơn phải vượt trọn một lần dao động. Trong một giây nó vượt $\nu_1 - \nu_2$ lần dao động, nên phách đến $\nu_1 - \nu_2$ lần trong một giây. Phép tính đại số cũng nói như vậy, và nói thêm một chút.

::: derivation der:wav-beats (Tổng của hai nốt viết thành tích) {lean="none: một quy tắc cho cosin mà thư viện Mathlib có sẵn"}
Hai nốt có cùng biên độ $s_0$ và pha bằng không. Gọi các góc của chúng là $\theta_1 = 2\pi\nu_1 t$ và $\theta_2 = 2\pi\nu_2 t$. Viết mỗi góc thành điểm giữa của hai góc, cộng hoặc trừ một nửa hiệu của chúng:
$$ \theta_1 = \frac{\theta_1+\theta_2}{2} + \frac{\theta_1-\theta_2}{2}, \qquad \theta_2 = \frac{\theta_1+\theta_2}{2} - \frac{\theta_1-\theta_2}{2}. $$
Viết $\theta_+$ cho điểm giữa và $\theta_-$ cho nửa hiệu. Lượng giác có một quy tắc cho cosin của một tổng, và @sec:a-number-that-turns đưa ra một lí do ngắn cho nó:
$$ \cos(\theta_+ + \theta_-) = \cos\theta_+\cos\theta_- - \sin\theta_+\sin\theta_-, $$
$$ \cos(\theta_+ - \theta_-) = \cos\theta_+\cos\theta_- + \sin\theta_+\sin\theta_-. $$
Cộng hai dòng. Các số hạng có sin triệt tiêu, và còn lại $\cos\theta_1 + \cos\theta_2 = 2\cos\theta_-\cos\theta_+$. Đặt các tần số trở lại:
$$ s_0\cos(2\pi\nu_1 t) + s_0\cos(2\pi\nu_2 t) = 2s_0\cos\!\left(2\pi\,\frac{\nu_1-\nu_2}{2}\,t\right)\cos\!\left(2\pi\,\frac{\nu_1+\nu_2}{2}\,t\right). $$ {#eq:wav-beats}
:::

Vế phải có một nốt với tần số trung bình của hai tần số. Trước nó là một thừa số chậm, và thừa số này đóng vai một biên độ lúc có lúc không. Tần số của nó là *một nửa* hiệu. Nhưng tổng kêu to khi thừa số chậm bằng $+1$, và cả khi nó bằng $-1$. Điều đó xảy ra hai lần trong mỗi dao động của nó, nên phách có trọn hiệu $\nu_1 - \nu_2$. Đếm các lần dao động cũng cho như thế.

Công thức đúng với hai nốt bất kì, nhưng không phải lúc nào bạn cũng thấy phách. Giữa một lúc to và lúc to kế tiếp, tổng phải có đủ thời gian cho nhiều lần dao động. Vì vậy hiệu của hai tần số phải nhỏ so với cả hai.

::: example ex:wav-beat (Những nốt nào của tiếng ngân tạo ra phách?)
Mỗi nốt trong hai nốt của ethanol lại là một nhóm nhỏ các vạch. Theo các vạch trong cơ sở dữ liệu, hai vạch kề nhau trong một nhóm cách nhau 7,1 Hz [@bmse000297]. Phách của chúng đến mỗi lần sau
$$ \frac{1}{\qty{7.1}{Hz}} = \qty{0.141}{s}. $$
Trong thời gian này một nốt 1410 Hz dao động 199 lần, nên có nhiều thứ để phồng lên rồi xẹp xuống.

Hai nhóm có tạo ra phách với nhau không? Chúng nằm ở 422 và 1410 Hz, cách nhau 988 Hz, và cứ 1,01 ms lại cùng nhịp một lần. Trong thời gian này nốt chậm hơn chưa dao động được nửa lần. Trong một khoảng ngắn như thế thì không gì phồng lên được. Hãy nhìn @fig:wav-hum (b). Trong 20 ms bạn đếm được 28 đỉnh sóng, và chúng thuộc về nốt nhanh. Chúng cưỡi trên một sóng chậm hơn, lên xuống khoảng 8 lần. Ở đó bạn thấy hai nốt, và không thấy phách.
:::

Bạn có thấy được phách của hai vạch kề nhau không? @fig:wav-beads vẽ 0,8 s đầu của tiếng ngân. Nó trông như một chuỗi hạt cườm, và những chỗ thắt lại cách nhau 0,141 s. Đặt một cái thước lên hình này, bạn biết khoảng cách của hai vạch trong phổ trước khi có ai tính ra phổ.

::: figure fig:wav-beads {fig=f1-10-beads width=1}
Phần đầu của tiếng ngân tính ra. Sau 0,070 s, các nốt trong mỗi nhóm triệt tiêu nhau, và sau 0,141 s chúng lại cùng nhịp. Từng lần dao động ở đây sát nhau quá nên không nhìn thấy được.
:::

Đây không chỉ là một hình đẹp. Hai vạch kề nhau khác nhau 7,1 Hz, mà cả hai đều quay ở 400 triệu hertz. Muốn tìm hiệu bằng cách đo từng vạch, bạn cần độ chính xác một phần trong 56 triệu. Phách cho biết hiệu ấy bằng một cái đồng hồ chậm. Máy cũng đưa 400 triệu xuống 422 bằng cách này. Nó cho tín hiệu tạo phách với một nốt đều đặn của chính nó, rồi ghi lại phần chậm.

::: check chk:a-tone
1. Một nốt có các đỉnh sóng ở 1,5 ms, 4,0 ms và 6,5 ms. Chu kì và tần số của nó là bao nhiêu? Pha của nó là bao nhiêu, nếu bạn lấy nó trong khoảng từ $-\pi$ đến $\pi$?
2. Một người bạn cộng hai nốt 100 Hz có biên độ 4 mV và 3 mV rồi nói: "Tổng là 7 mV." Bạn trả lời thế nào? Biên độ phải nằm giữa hai giá trị nào?
3. Hai dây đàn guitar gần như đúng tông với nhau. Bạn nghe tiếng đàn phồng lên 3 lần trong hai giây. Bạn biết gì về hai tần số, và không biết gì?
4. Các chỗ thắt của một tiếng ngân cách nhau 0,10 s, và tiếng ngân ấy là một nhóm vạch cách đều nhau. Các vạch cách nhau bao nhiêu?
:::

Từ đầu đến giờ, mỗi thời điểm có một con số là đủ dùng. Nhưng hãy nhìn một lần đọc riêng lẻ, chẳng hạn 0,5 mV của một nốt có biên độ 1 mV. Nốt đang đi lên hay đang đi xuống? Con số ấy không nói. Một cái máy chỉ ghi con số này sẽ để mất một điều gì đó.
