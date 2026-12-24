---
title: Vì sao OH không có chỗ cố định
source: content/A2-structure-determination-by-spectroscopy/09-vanishing-signal/03-why-oh-has-no-fixed-place.md
source_hash: a146bec4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười lăm địa chỉ {#sec:exh-addresses}

Ở Chương 7, một $\ce{CH3}$ trên oxygen đứng gần 3,8 trong ống nào cũng vậy. Bạn tin được con số ấy đến một phần mười ppm. Ta hãy thử như thế với OH. Chúng tôi lấy các đường cong đo được của mười chất và tìm các hydrogen trên oxygen. Các bản ghi không liệt kê chúng, nên chúng tôi tự đọc các chỗ ấy (@fig:exh-oh-wanders).

::: figure fig:exh-oh-wanders {fig=a2-09-oh-wanders width=1}
Các hydrogen trên oxygen đứng ở đâu. Mỗi thanh ngắn là một OH của một chất, và thanh rộng là một tín hiệu rộng. Để so sánh, hàng cuối có các nhóm $\ce{OCH3}$ của bốn chất trong số ấy. Số đo: các bản ghi 520, 540, 582, 583, 585, 586, 592, 597, 602 và 612 của BMRB [@bmrb2026]; chỗ của các OH là do chúng tôi đọc từ các đường cong.
:::

Một OH trên một nhóm $\ce{CH2}$ đứng gần 1,7 trong $\ce{CDCl3}$ và ở giữa 4,4 và 4,8 trong DMSO. Đó là cùng một loại nhóm. Một OH trên vòng thì trải từ 8,0 đến 10,6 ngay trong một dung môi. Nếu một cái bảng cho bạn một con số duy nhất cho "OH", con số ấy vô dụng. Các cuốn sách ghi một khoảng từ 1 đến 5 cho alcohol, và đó là một cách thành thật để nói rằng không ai biết. Một bách khoa toàn thư nói điều đó mà không cần con số nào: những proton như vậy không có độ chuyển dịch đặc trưng [@wikipediahnmr2026].

Vì sao hydrogen này đi xa đến thế, trong khi $\ce{OCH3}$ đứng yên? Có hai lí do, và chúng cùng tác động.

## Chỗ ấy là một trung bình {#sec:exh-mean-place}

Lí do thứ nhất là [[hydrogen-bond|liên kết hydrogen]]. Từ Tập P1, bạn biết rằng một hydrogen trên oxygen níu lấy một cặp electron tự do của phân tử khác. Cặp electron của láng giềng đẩy lùi các electron của liên kết O-H. Proton đứng trong một đám mây mỏng hơn, và Chương 7 đã nói điều gì xảy ra tiếp: nó dời sang trái, đến vài ppm.

Lí do thứ hai là tốc độ. Một phân tử alcohol chỉ níu lấy một láng giềng trong một khoảnh khắc. Rồi nó buông ra và níu lấy láng giềng khác. Việc đó xảy ra nhiều triệu lần trong một giây. Máy cần một phần đáng kể của một giây để nghe một tín hiệu. Vì vậy nó không thể thấy riêng OH tự do và OH đang níu. Nó nghe trung bình của cả hai:

$$ \delta = p_\text{tự do}\,\delta_\text{tự do} + p_\text{níu}\,\delta_\text{níu}, \qquad p_\text{tự do} + p_\text{níu} = 1. $$ {#eq:exh-mean}

::: example ex:exh-mean-place (Một chỗ không thuộc về ai)
Giả sử OH tự do của một alcohol đứng ở 0,8 ppm và OH đang níu đứng ở 5,0 ppm. Trong một dung dịch loãng, 20 phần trăm đang níu, và trong một dung dịch đặc là 70 phần trăm. Tín hiệu ở đâu? (Các con số là tự đặt cho trang này.)

*Loãng.* $0{,}8 \times 0{,}8 + 0{,}2 \times 5{,}0 = 0{,}64 + 1{,}00 = 1{,}64$ ppm.

*Đặc.* $0{,}3 \times 0{,}8 + 0{,}7 \times 5{,}0 = 0{,}24 + 3{,}50 = 3{,}74$ ppm.

*Hãy nhìn.* Vẫn chất ấy, dung môi ấy và máy ấy. Chỉ có lượng chất trong ống thay đổi, và tín hiệu đã dời đi 2,1 ppm. Ở 1,64 không có lấy một OH nào "đứng ở 1,64". Có những OH tự do và những OH đang níu, và chỗ ở giữa chúng là một trung bình.
:::

::: figure fig:exh-chain {fig=a2-09-chain-of-oh width=1}
Nhiều láng giềng và ít láng giềng. Trong một dung dịch đặc, phần lớn các nhóm OH níu lấy một nhóm khác. Trong một dung dịch loãng, phần lớn tự do. Các đường gạch đứt là liên kết hydrogen. Hình vẽ, không đúng tỉ lệ.
:::

Bây giờ bạn báo trước được chiều của mỗi bước dời.

- *Có nhiều chất hơn trong ống*: có nhiều liên kết hydrogen hơn, và tín hiệu đi sang trái.
- *Một dung môi nhận liên kết hydrogen*, như DMSO: gần như OH nào cũng níu lấy nó, và tín hiệu đứng xa về bên trái. Ở đó tín hiệu hầu như không tuỳ vào lượng chất.
- *Ống ấm hơn*: các liên kết ấy mở ra thường xuyên hơn, và tín hiệu đi sang phải.
- *Có nước trong ống*: nước cũng có OH. Nếu hai bên đổi chỗ nhanh, chúng có chung một tín hiệu, ở trung bình của tất cả.

Điểm cuối có một nhân chứng. Trong bản ghi 540, một alcohol nhỏ trong $\ce{CDCl3}$, ngọn đồi của OH có diện tích 1,6 thay vì 1. 0,6 hydrogen kia ở đâu ra? Ống không sai, và công thức cũng không sai. Trong dung môi đã có một chút nước, và nó nấp trong cùng ngọn đồi ấy. Chúng tôi không chứng minh được điều này từ bản ghi. Nhưng đó là cách đọc đơn giản nhất, và chưa ai cho một giọt nước nặng vào để thử.

## Một ngọn đồi hay một cái lược {#sec:exh-hill-or-comb}

@fig:exh-sharp đặt hai alcohol cạnh nhau. Cả hai có nhóm $\ce{CH2-OH}$. Trong $\ce{CDCl3}$, OH tạo ra một ngọn đồi rộng 32 Hz. Trong DMSO, nó tạo ra một cái lược có ba răng sắc nét.

::: figure fig:exh-sharp {fig=a2-09-sharp-in-dmso width=1}
Hai hydrogen trên oxygen, vẽ với cùng một bề rộng tính bằng héc. Bên trái: một ngọn đồi rộng ở 1,85, (3-methylphenyl)methanol trong $\ce{CDCl3}$, bản ghi 540. Bên phải: ba răng ở 4,42, cách nhau 5,1 Hz, nhóm alcohol của 3-(4-hydroxy-3-methoxyphenyl)propan-1-ol trong DMSO, bản ghi 585. Số đo: BMRB, cả hai do Francisca Jofre, Mark Anderson và John Markley làm, 500 MHz [@bmrb2026].
:::

Cái lược cho bạn biết gì? Ba răng nghĩa là hai láng giềng: nhóm $\ce{CH2}$ ở nhà bên cạnh. Muốn cảm thấy các láng giềng, hydrogen phải ở lại với họ một thời gian. Trong một phân tử mà nó rời đi sau một phần nghìn giây, nó không biết được gì về $\ce{CH2}$. Vậy trong DMSO, OH này ở lại, một phần mười giây hoặc lâu hơn. Nguyên tử oxygen của DMSO giữ nó bằng một liên kết hydrogen, và ở đó có ít nước, acid hay base giúp nó đi sang nơi khác.

Trong $\ce{CDCl3}$, OH không có thời gian. Nó đi từ nhà này sang nhà khác, và các láng giềng nhoè đi.

Có một nhân chứng thứ hai cho điều này. Nếu OH cảm thấy $\ce{CH2}$, thì $\ce{CH2}$ phải cảm thấy OH. Trong bản ghi 585 đúng là như vậy: $\ce{CH2}$ ở 3,40 có bốn vạch. Ở nhà bên cạnh, nó có $\ce{CH2}$ kia của mạch *và* OH, tất cả ba hydrogen. Trong nước nặng, nó sẽ mất một răng. Vậy một giọt nước nặng thay đổi cả những tín hiệu ở lại. Các cái lược của chúng trở nên đơn giản hơn, và đó thường là manh mối tốt hơn.

::: check chk:exh-wanders
1. Một chất chưa biết trong $\ce{CDCl3}$ có một tín hiệu rộng ở 3,1. Nhà hoá học lấy lượng chất bằng một nửa rồi đo lại. Bây giờ tín hiệu đứng ở 2,4, còn mọi tín hiệu khác ở lại chỗ cũ. Điều này cho bạn biết gì, và có cần nước nặng để biết không?
2. Một người bạn đọc: "OH ở 5,3, vậy đó là một phenol, vì bảng của tôi ghi 4 đến 7 cho phenol". Bạn trả lời thế nào?
3. Trong một tờ phổ đo trong DMSO, một cái lược có *hai* răng đứng ở 4,35, với diện tích 1, và nó rời đi khi có nước nặng. Có bao nhiêu hydrogen sống ở nhà bên cạnh OH này? Nó có thể là chất nào trong ba chất: ethanol, propan-1-ol, propan-2-ol?
:::

Vậy đừng bao giờ dựa kết luận vào chỗ của một OH. Hãy dựa nó vào những gì OH *làm*. OH rời đi khi có nước nặng. Tín hiệu của nó dời chỗ khi dung dịch loãng hơn hoặc ấm hơn. Tín hiệu ấy lớn lên khi có nước vào. Không hydrogen nào trên carbon làm bất cứ điều gì trong số đó.

Trong mục này, một từ cứ trở lại mãi: *nhanh*. Nhanh đối với ai? Ranh giới giữa "tôi thấy hai" và "tôi thấy một" nằm ở đâu?
