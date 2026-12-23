---
title: Một tổng của nhiều nốt
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/03-a-sum-of-tones.md
source_hash: fbe95cbd
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm ra một tổng của các mũi tên thì dễ. Lấy lại các mũi tên từ tổng ấy thì trông như vô vọng: bảy độ dài chưa biết, bảy pha chưa biết, và một điện áp. Nhưng có một mẹo, và nó chỉ cần những thứ bạn đã có. Trước hết, hãy xem một tổng của nhiều nốt làm được đến đâu.

## Một hình vuông từ các sóng {#sec:wav-square}

Một công tắc chuyển điện áp từ $+1$ sang $-1$ rồi trở lại, ở giữa không có gì. Đường cong có góc và có mái phẳng, và không gì có thể khác một hình sin hơn thế. @fig:wav-square-from-sines dựng nó từ các sin. Sin thứ nhất có cùng chu kì với sóng vuông. Sin tiếp theo dao động ba lần trong thời gian ấy và cao bằng một phần ba, sin sau nữa dao động năm lần và cao bằng một phần năm, và cứ thế:

$$ \frac{4}{\pi}\left(\sin\theta + \frac{1}{3}\sin 3\theta + \frac{1}{5}\sin 5\theta + \frac{1}{7}\sin 7\theta + \dots\right). $$ {#eq:wav-square}

::: example ex:wav-square (Bốn sin và một cái mái)
Ở giữa mái, tại $\theta = \pi/2$, tổng tốt đến đâu? Ở đó $\sin\theta = 1$, $\sin 3\theta = -1$, $\sin 5\theta = 1$ và $\sin 7\theta = -1$. Bốn độ cao là $4/\pi = 1{,}273$, rồi 0,424, 0,255 và 0,182. Vậy tổng đi như sau:
$$ \qty{1.273}{}, \qquad \qty{1.273}{} - \qty{0.424}{} = \qty{0.849}{}, \qquad \qty{0.849}{} + \qty{0.255}{} = \qty{1.103}{}, \qquad \qty{1.103}{} - \qty{0.182}{} = \qty{0.922}{}. $$
(Chúng tôi chỉ làm tròn những gì in ra, nên chữ số cuối có thể trông như lệch một đơn vị.) Tổng lần lượt nhảy quá mái rồi lại hụt, và mỗi lần lệch ít hơn. Với năm mươi sin, nó ở 0,994.
:::

Vậy có hai cách kể cho một người bạn về đường cong này. Bạn có thể gửi đường cong. Hoặc bạn có thể gửi một danh sách ngắn: chừng này của nốt thứ nhất, chừng này của nốt thứ ba, chừng này của nốt thứ năm. @fig:wav-tone-bars vẽ danh sách ấy thành các cột. Một danh sách các nốt cùng với biên độ của chúng được gọi là một [phổ]{.idx}.

::: figure fig:wav-square-from-sines {fig=f1-10-square-from-sines width=1}
Một sóng vuông (màu nhạt) và tổng của 1, 2, 4 và 50 sin đầu tiên của nó.
:::

::: figure fig:wav-tone-bars {fig=f1-10-tone-bars width=0.8}
Phổ của sóng vuông. Mỗi cột đứng ở số lần dao động trong một chu kì, và độ cao của nó là biên độ của nốt ấy. Các chỗ chẵn để trống.
:::

## Nhìn kĩ cái góc {#sec:wav-corner}

Có một điều lạ trong hình cuối của @fig:wav-square-from-sines. Năm mươi sin làm cái mái gần như phẳng, nhưng ở góc, một cái gai mảnh nhô lên khỏi mái. Thêm sin thì phải tốt hơn chứ. @fig:wav-corner-overshoot cho thấy chúng làm gì: cái gai hẹp lại và dồn vào góc, nhưng nó không thấp đi. Nó vẫn cao hơn mái 18 phần trăm, tức là 9 phần trăm của cả bước nhảy từ $-1$ đến $+1$ [@wikipediagibbs2026].

::: figure fig:wav-corner-overshoot {fig=f1-10-corner-overshoot width=0.85}
Góc của sóng vuông với 4, 10 và 50 sin. Các điểm cao nhất là 1,184, 1,180 và 1,179.
:::

Tại bất kì chỗ cố định nào bên cạnh góc, tổng vẫn đến đúng giá trị, vì cái gai đi qua và bỏ chỗ ấy lại phía sau. Với ta, đây là một lời cảnh báo. Một mép sắc trong hình này tạo ra gợn sóng trong hình kia. Bạn sẽ gặp lại điều đó khi một bản ghi bị cắt quá sớm.

## Trung bình của một mũi tên quay {#sec:wav-mean}

Làm sao ta tìm được các độ cao $4/\pi$ và một phần ba của nó? Chúng đến từ một sự thật đơn giản. Hãy lấy một mũi tên đang quay, ghi lại ngọn của nó ở đâu vào nhiều thời điểm rải đều trên một vòng đầy, rồi lấy trung bình của mọi vị trí ấy. Với mỗi vị trí có một vị trí nằm đúng phía đối diện. Trung bình bằng không.

Mũi tên đứng yên thì lại khác. Trung bình các vị trí của nó là chính mũi tên ấy.

Và đây là cái mẹo. Bạn ngờ rằng một nốt nào đó có trong tổng. Hãy làm như người bạn bên cạnh vòng ngựa gỗ: chạy theo nó. Ta biết cách làm từ @eq:wav-carrier. Nhân cả tín hiệu với $\mathrm{e}^{-\mathrm{i}2\pi\nu t}$, với $\nu$ là tần số mà bạn ngờ. Nếu nốt ấy có mặt, mũi tên của nó bây giờ đứng yên. Mọi mũi tên khác vẫn quay, chỉ là với nhịp khác. Rồi lấy trung bình trên một thời gian dài. Các mũi tên kia về không, và còn lại đúng mũi tên bạn tìm, với biên độ và pha của nó. @fig:wav-sieve vẽ ba bước cho tần số đúng và cho một tần số sai: tín hiệu, tín hiệu nhân với một mũi tên quay, và trung bình.

"Thời gian dài" là bao lâu? Những dòng tiếp theo cho ta biết.

::: derivation der:wav-orthogonal (Các nốt khác biến mất đến mức nào) {lean="none: tích phân của một hàm mũ phức, thư viện Mathlib có sẵn"}
Một trong các nốt kia còn lại tần số $\delta$, tức là hiệu giữa tần số của nó và của bạn. Mũi tên của nó có độ dài 1. Trung bình trên thời gian từ 0 đến $t_\mathrm{r}$ là diện tích chia cho thời gian:
$$ \frac{1}{t_\mathrm{r}}\int_0^{t_\mathrm{r}} \mathrm{e}^{\mathrm{i}2\pi\delta t}\,\mathrm{d}t = \frac{\mathrm{e}^{\mathrm{i}2\pi\delta t_\mathrm{r}} - 1}{\mathrm{i}2\pi\delta t_\mathrm{r}}. $$ {#eq:wav-mean}
Ta đã dùng việc độ dốc của $\mathrm{e}^{\mathrm{i}2\pi\delta t}$ bằng $\mathrm{i}2\pi\delta$ lần chính nó.

Nếu $\delta t_\mathrm{r}$ là một số nguyên như 1 hay 2, thì mũi tên đã quay trọn các vòng. Khi ấy luỹ thừa bằng 1, và trung bình đúng bằng không.

Nếu không, hãy nhìn tử số. Đó là đoạn đi từ một điểm của đường tròn đến một điểm khác, nên độ dài của nó nhiều nhất là 2. Vậy trung bình không dài hơn $1/(\pi\,|\delta|\,t_\mathrm{r})$.
:::

::: figure fig:wav-sieve {fig=f1-10-sieve width=1}
Một tín hiệu gồm một nốt 3 Hz với biên độ 2 đi qua cái sàng hai lần. Hàng trên: chạy theo ở 3 Hz, và mũi tên đứng yên tại 2. Hàng dưới: chạy theo ở 5 Hz, và mũi tên vẫn quay. Trung bình của nó trong cả giây bằng không.
:::

Từ đây có hai điều. Nếu mọi nốt đều nằm vừa trong thời gian ấy với số lần dao động nguyên, thì một chu kì là đủ, và cái sàng hoàn hảo. Sóng vuông thuộc loại này. Với mọi tổng khác, bạn cần kiên nhẫn: muốn đẩy một nốt cách 1 Hz xuống dưới 1 phần trăm, công thức cuối đòi 32 s. Các nốt nằm gần nhau hơn thì cần nhiều thời gian hơn. Đó là dấu hiệu đầu tiên của một định luật mà @sec:points-in-time phát biểu chính xác.

::: example ex:wav-first-share (Cột thứ nhất của sóng vuông)
Sóng vuông có các giá trị $+1$ và $-1$, và ta hỏi trong nó có bao nhiêu phần $\sin\theta$. Ở đây chỉ cần nhân với chính $\sin\theta$ và lấy trung bình trên một chu kì. Trong nửa đầu, sóng vuông là $+1$ và sin dương. Trong nửa sau cả hai đều âm, nên tích lại dương. Đó là một dãy đồi bằng nhau.

Một ngọn đồi có diện tích 2, từ 0 đến $\pi$, như @sec:wav-euler cho phép bạn kiểm tra: độ dốc của $-\cos\theta$ là $\sin\theta$, và $-\cos\pi + \cos 0 = 2$. Độ cao trung bình là $2/\pi = 0{,}637$.

Một $\sin\theta$ thuần với biên độ 1 thì cho bao nhiêu? Trung bình của $\sin^2\theta$ là một nửa, vì $\sin^2\theta$ và $\cos^2\theta$ có cùng trung bình, và cộng lại chúng bằng 1. Vậy phần cần tìm là $0{,}637/0{,}5 = 4/\pi = 1{,}273$.
:::

## Xem cái sàng làm việc {#sec:wav-wound-up}

@fig:wav-wound-up cho thấy cái sàng từ phía các mũi tên. Tín hiệu có hai nốt: 3 Hz với biên độ 2, và 5 Hz với biên độ 1. Nó kéo dài 1 s. Đường cong là đường đi của ngọn mũi tên, dưới mắt một người chạy theo với 3, với 4 hoặc với 5 vòng trong một giây.

::: figure fig:wav-wound-up {fig=f1-10-wound-up width=1 interactive=run-along}
Cùng một tín hiệu dưới mắt ba người chạy. Hai nốt có tần số 3 Hz và 5 Hz với biên độ 2 và 1. Dấu chữ thập là trung bình của mọi vị trí. Ở 3 Hz nó nằm tại 2, ở 5 Hz tại 1, và ở 4 Hz tại tâm.
:::

Ở 3 Hz, mũi tên lớn đứng yên và mũi tên nhỏ quay quanh ngọn của nó. Đường tròn có tâm tại 2, và trung bình nằm ở đó. Ở 5 Hz thì ngược lại: mũi tên nhỏ đứng yên. Ở 4 Hz, cả hai quay, mỗi cái một chiều. Ngọn mũi tên lang thang trên một đường cong quanh số không, và trung bình là không có gì. Người chạy ở 4 Hz biết rằng không có nốt 4 Hz nào.

Bây giờ hãy làm như vậy cho từng tần số, lần lượt, và vẽ độ dài của mũi tên trung bình thành một độ cao tại tần số ấy. Bạn được hai cột ở 3 và ở 5, và không có gì ở các số nguyên khác. Đó là phép tính của phần mở đầu.

## Đếm phiếu {#sec:wav-vote}

Máy có nghe bảy lần không? Không. Chỉ có một bản ghi, và mọi người chạy đều làm việc với cùng những con số, rất lâu sau khi cái ống đã ra khỏi nam châm. Xung ngắn làm mọi hạt nhân lên tiếng cùng một lúc, và phép tính sắp xếp chúng [@ernst1992].

Có phải phép tính đặt các vạch vào đó không? Bạn có thể thử. Đưa cho nó một tín hiệu không có nốt 4 Hz, và nó không tìm thấy nốt ấy. Đổi biên độ của một nốt, và chỉ cột của nốt ấy đổi. Rồi hãy cộng mọi nốt mà nó tìm thấy, mỗi nốt với biên độ và pha của mình: bạn được lại tín hiệu, như với sóng vuông. Tập math3:N8 có chứng minh cho một lớp lớn các tín hiệu.

Vậy câu trả lời thứ hai thắng. Dù vậy, câu thứ ba cũng có một chút đúng. Chính *chúng ta* đã chọn hỏi về các nốt. Cùng đường cong ấy có thể được cắt thành những hình khác, và danh sách sẽ là một danh sách khác. Ở đây hỏi về các nốt là đúng vì các hạt nhân: mỗi hạt nhân quay với một nhịp đều. Với một loại tín hiệu khác, danh sách các nốt vẫn đúng, nhưng nó có thể dài mà nói được ít. Với sóng vuông của ta, một công tắc có hai vị trí là một câu chuyện ngắn hơn năm mươi sin.

::: check chk:a-sum-of-tones
1. Một sóng vuông dao động 50 lần trong một giây và nhảy giữa $+1$ mV và $-1$ mV. Nốt 250 Hz của nó có biên độ bao nhiêu? Còn nốt 100 Hz?
2. Một tín hiệu có hai nốt, 3 Hz và 5 Hz, và kéo dài 1 s. Một người chạy theo ở 4,5 Hz và được một trung bình khác không. Trong tín hiệu có nốt 4,5 Hz không?
3. Hai cái bóng của một mũi tên là cosin và sin của nó. Hãy chỉ ra bằng một hình vẽ rằng $\mathrm{e}^{\mathrm{i}\theta} + \mathrm{e}^{-\mathrm{i}\theta} = 2\cos\theta$. Trong tín hiệu $4\cos(2\pi \cdot 100\,t)$, không có cái bóng thứ hai, cái sàng tìm thấy gì ở $+100$ Hz và ở $-100$ Hz?
4. Mọi giá trị của một tín hiệu được nhân đôi. Các biên độ và các pha trong danh sách thay đổi thế nào?
:::

Các nốt trong mục này cứ ngân mãi với cùng độ cao. Không cái chuông nào làm được như thế, và cũng không hạt nhân nào. Cái sàng làm gì với một nốt tắt dần?
