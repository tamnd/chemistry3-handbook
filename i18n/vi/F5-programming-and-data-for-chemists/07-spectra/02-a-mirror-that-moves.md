---
title: Tấm gương di chuyển
source: content/F5-programming-and-data-for-chemists/07-spectra/02-a-mirror-that-moves.md
source_hash: c27b3ffe
translator: agent:vi-2026-12
reviewed_by: ""
---

Thả hai hòn đá xuống ao. Nơi các vòng sóng gặp nhau, có chỗ nước dâng cao gấp đôi, có chỗ nước nằm phẳng. Ánh sáng cũng làm như vậy. Hai chùm sáng từ một cái đèn đi theo hai đường rồi gặp nhau, chúng có thể cộng vào nhau, và cũng có thể dập tắt nhau. Máy đo phổ hồng ngoại ghi lại điều này, và chỉ điều này.

## Hai đường đến một đầu dò {#sec:fou-two-ways}

@fig:fou-two-mirrors vẽ bên trong thiết bị, nhìn từ trên xuống. Ánh sáng của đèn chiếu vào một tấm cho một nửa đi qua và hắt nửa kia sang bên, gọi là *tấm tách chùm*. Mỗi nửa gặp một tấm gương rồi quay về. Tấm ấy nhập hai nửa lại, và chúng cùng đi qua mẫu đến đầu dò. Cách bố trí này mang tên Albert Michelson [@wikipediamichelson2026].

::: figure fig:fou-two-mirrors {fig=f5-07-two-mirrors width=1}
Giao thoa kế nhìn từ trên xuống. Một tấm gương đứng yên. Tấm kia dời đi một khoảng $d$, mà ánh sáng trên đường này vừa đi vừa về, nên đường đi dài thêm $2d$. Hình vẽ không theo tỉ lệ.
:::

Nếu hai đường dài bằng nhau, hai nửa đến nơi cùng nhịp. Đỉnh sóng gặp đỉnh sóng, và đầu dò nhận hết ánh sáng. Bây giờ một tấm gương lùi lại một phần tư bước sóng. Ánh sáng vừa đi vừa về, nên đường của nó dài thêm nửa bước sóng. Đỉnh sóng gặp đáy sóng, và đầu dò không nhận được gì. Lùi thêm một phần tư nữa thì lại sáng.

Điều đáng kể là hai đường dài hơn kém nhau bao nhiêu, gọi là *hiệu đường đi* $x$. Với ánh sáng có bước sóng $\lambda$, hễ $x$ là một số nguyên lần bước sóng thì sáng, còn ở chính giữa hai chỗ ấy thì tối. Vì vậy, trong lúc gương trượt, đầu dò viết ra một sóng, trọn một dao động cho mỗi $\lambda$ của hiệu đường đi.

::: figure fig:fou-one-colour {fig=f5-07-one-colour-one-wave width=1}
Hai cái đèn, mỗi đèn một màu. Bước sóng 10 µm cho một sóng trong bản ghi, còn bước sóng 5 µm cho một sóng dao động dày gấp đôi. Cả hai đều là hồng ngoại, nên màu trong hình chỉ là cách đặt tên.
:::

Giờ bạn thấy thiết bị làm gì. Ánh sáng hồng ngoại dao động quá nhanh cho mọi đầu dò, khoảng $3 \times 10^{13}$ lần trong một giây. Tấm gương di chuyển biến mỗi màu thành một sóng chậm trong bản ghi, chậm đến mức một cây bút chì cũng vẽ kịp. Sóng ấy vẫn nhớ màu của mình: nó cho biết có bao nhiêu bước sóng nằm vừa trong một xentimét của hiệu đường đi. Con số này gọi là *số sóng*. Với 10 µm, nó là 1000 trên một xentimét, viết là \qty{1000}{cm^{-1}}.

Ở @sec:fou-multiply-and-add, ta hỏi về số vòng trong bản ghi. Ở đây câu hỏi là "có bao nhiêu sóng trong một xentimét?", và câu trả lời là trục ngang của phổ hồng ngoại mà nhà hoá học dùng. Lấy số vòng chia cho độ dài của bản ghi thì được số sóng.

## Hai màu, và một phách {#sec:fou-beat}

Nếu đèn phát ra hai màu gần nhau, 1000 và 1100 sóng trên một xentimét, thì sao? Đầu dò cộng ánh sáng của cả hai. Tại $x = 0$, hai sóng cùng nhịp. Xa hơn một chút, sóng thứ hai đi trước một phần mười dao động, rồi hai phần mười. Sau năm dao động, nó đi trước nửa dao động. Sóng này lên thì sóng kia xuống, và bản ghi nằm phẳng. Sau mười dao động, chúng lại cùng nhịp.

::: figure fig:fou-two-colours {fig=f5-07-two-colours-beats width=1}
Bản ghi của hai màu, 1000 và 1100 sóng trên một xentimét. Nó lịm đi ở hiệu đường đi 0,005 cm, trở lại ở 0,01 cm, và cứ thế mãi mãi.
:::

Đó là phách, như với hai nốt nhạc (@sec:wav-beats). Khoảng cách từ chỗ mạnh này đến chỗ mạnh sau là một chia cho hiệu của hai số sóng, ở đây là $1/100 = \qty{0.01}{cm}$. Hai màu khác nhau 1 cm⁻¹ thì phải trọn một xentimét mới có một phách. Hãy nhớ điều này khi đến @sec:fou-length.

## Cú vọt ở giữa {#sec:fou-burst}

Đèn trong máy đo phổ là một thanh nóng, và nó phát ra mọi màu hồng ngoại cùng một lúc. Mỗi màu làm ra sóng của riêng mình. Tổng trông thế nào?

Tại hiệu đường đi bằng 0, tất cả đều đang ở đỉnh, bất kể bước sóng. Chúng cộng lại thành một cú vọt cao. Đi xa vài micrômét, các sóng ngắn đã dao động được một nửa, còn các sóng dài mới chỉ bắt đầu. Cái lên, cái xuống, và tổng thì nhỏ. Càng nhiều màu tham gia, cú vọt càng tắt nhanh.

::: figure fig:fou-burst {fig=f5-07-burst-in-the-middle width=1}
Bảy sóng của bảy màu, vẽ cái này trên cái kia, và tổng của chúng. Chúng chỉ đồng ý với nhau tại 0.
:::

::: definition def:fou-interferogram (Giao thoa đồ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Giao thoa đồ** là bản ghi của đầu dò trong một giao thoa kế: độ sáng ứng với mỗi hiệu đường đi $x$ giữa hai chùm sáng. Bỏ phần không đổi ra, nó là một tổng của các sóng,
$$ y(x) = \sum_i h_i \cos(2\pi\,\tilde\nu_i\,x). $$ {#eq:fou-interferogram}
Mỗi màu $i$ có trong ánh sáng góp một sóng, với số sóng $\tilde\nu_i$ và độ cao $h_i$. Hiệu đường đi lớn nhất trong bản ghi được gọi là $L$.
:::

::: figure fig:fou-walk {fig=f5-07-walk-the-mirror width=1 interactive=walk-the-mirror}
Gương đi đến đâu, bản ghi dài ra đến đấy. Ở đây đèn có nhiều màu, và hiệu đường đi đã được 30 µm về mỗi phía. Trên trang web, bạn tự tay dời gương, với một, hai và nhiều màu.
:::

Vậy chất khí nằm ở đâu trong chuyện này? Giả sử carbon dioxide đứng trong chùm sáng. Nó lấy đi ánh sáng ở gần 667 và gần 2349 sóng trên một xentimét. Vậy trong tổng thiếu những sóng ấy, và một sóng bị thiếu thì làm thay đổi các gợn sóng ở xa chính giữa. Trong @fig:fou-opening bạn thấy điều đó: những dao động nhỏ ở hai bên đến từ hai khoảng trống. Cú vọt cho biết đèn sáng đến đâu. Các gợn sóng cho biết cái gì đứng chắn.

Nhà hoá học không muốn xem cái đèn. Vì thế thiết bị làm hai bản ghi, một không có mẫu và một có mẫu. Chương trình biến cả hai thành phổ, rồi chia phổ thứ hai cho phổ thứ nhất. Cái còn lại là phần ánh sáng mà mẫu cho đi qua, ở từng số sóng.

## Ánh sáng đỏ làm thước {#sec:fou-ruler}

Chương trình cần các số đo ở những bước bằng nhau của hiệu đường đi. Đồng hồ không cho được điều ấy, vì không động cơ nào chạy đủ đều. Vì vậy có một ánh sáng thứ hai đi qua đúng hai tấm gương ấy, ánh sáng đỏ của một laser nhỏ, bước sóng 632,8 nm. Nó chỉ có một màu, và sóng của nó trong bản ghi đều tăm tắp. Mỗi lần sóng ấy đi qua 0 theo cùng một hướng, thiết bị đọc ánh sáng hồng ngoại một lần [@wikipediaftir2026].

::: figure fig:fou-laser {fig=f5-07-laser-as-a-ruler width=1}
Sóng của ánh sáng đỏ cho các vạch chia, và ở mỗi vạch, ta đọc ánh sáng hồng ngoại. Nếu có lúc gương đi chậm lại, các vạch đến muộn hơn, và bước của hiệu đường đi vẫn đều.
:::

Khi ấy mỗi bước là một bước sóng của ánh sáng đỏ, 632,8 nm. Nhiều thiết bị dùng cả hai hướng đi qua 0 và đọc dày gấp đôi [@herres1984]. Vì cái thước làm bằng ánh sáng, trục của phổ đúng đến nhiều chữ số sau dấu phẩy. Người ta gọi đó là lợi thế Connes, theo tên Janine Connes, người đã dùng cách này để ghi carbon dioxide trên Sao Kim năm 1966 [@wikipediaftir2026].

Ánh sáng đỏ của laser ở lại bên trong thiết bị đóng kín. Hãy để nguyên nắp: không ai nhìn vào đó.

Cái lợi thứ hai là thời gian. Lăng kính cho xem từng màu một, và trong lúc ấy ánh sáng của mọi màu khác bị bỏ phí. Ở đây, lúc nào đầu dò cũng nhận đủ mọi màu. Peter Fellgett nhận ra rằng nhờ thế phổ ít nhiễu hơn, nếu nhiễu đến từ đầu dò [@wikipediaftir2026].

::: misconception mis:fou-what-the-detector-saw (Phổ là cái mà đầu dò đã thấy)
*Ý nghĩ:* thiết bị nhìn lần lượt từng số sóng và ghi ở đó có bao nhiêu ánh sáng. Đường cong trên màn hình là phép đo.

*Sự thật:* đầu dò đã thấy tổng của mọi màu, ở lần lượt từng hiệu đường đi. Đường cong trên màn hình là do tính ra từ đó. Ai đó đã chọn độ dài của bản ghi, bước đo, cách xử lí hai đầu và cỡ của trục (@sec:fou-burst). Không vì thế mà phổ thành sai. Nhưng hai phổ của một mẫu có thể trông khác nhau dù trong mẫu không có gì thay đổi, và khi ấy nơi cần xem trước tiên là các lựa chọn. Chúng tôi không biết nghiên cứu nào đã hỏi người học về ý nghĩ này.
:::

::: figure fig:fou-check-record {fig=f5-07-check-record width=1}
Dùng cho phần tự kiểm tra: ba bản ghi ở bên trái và ba phổ ở bên phải, theo một thứ tự khác.
:::

::: check chk:a-mirror-that-moves
1. Bản ghi nào trong @fig:fou-check-record đi với phổ nào? Hãy nêu lí do cho từng cặp.
2. Gương dời đi 1 mm. Hiệu đường đi thay đổi bao nhiêu? Ánh sáng có 2000 sóng trên một xentimét dao động bao nhiêu lần trong bản ghi?
3. Hai màu cho một phách, từ chỗ mạnh này đến chỗ mạnh sau là 0,05 cm. Hai số sóng khác nhau bao nhiêu?
4. Động cơ của gương bị kẹt một phần mười giây. Laser giúp gì cho bản ghi?
:::

Gương thật không đi mãi được, và bản ghi thật không phải là một đường mà là một hàng điểm. Vì thế phổ mất những gì?
