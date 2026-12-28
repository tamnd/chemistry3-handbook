---
title: Hai màu trên một sợi
source: content/P9-photochemistry/07-energy-that-jumps/01-two-colours-on-a-string.md
source_hash: 09b86de1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rul-three-views {fig=p9-07-three-views-a-jump width=1}
Ba góc nhìn về một cú nhảy. Điều bạn thấy: ánh sáng một màu đi vào, và hai màu đi ra. Thứ có ở đó: hai phân tử ở gần nhau, và phần năng lượng đi từ phân tử này sang phân tử kia. Cách chúng ta viết: hai tấm bản đồ năng lượng cạnh nhau. Một phân tử đi xuống trong lúc phân tử kia đi lên.
:::

Hãy đặt tên cho hai chất màu. Chất nhận ánh sáng của chúng ta là *bên cho* (*giver*). Chất kia là *bên nhận* (*taker*). Trong các bài báo bạn gặp hai từ *donor* và *acceptor*, và đó vẫn là hai bên ấy. Ngôi sao của một phân tử kích thích đứng cạnh chữ cái của nó, nên sự kiện của chương này là

$$ \mathrm{G}^* + \mathrm{T} \longrightarrow \mathrm{G} + \mathrm{T}^* . $$

Hãy đọc chậm. Bên cho đang bị kích thích, và sau đó nó nằm yên. Bên nhận đang nằm yên, và sau đó nó bị kích thích. Không nguyên tử nào chuyển từ bên này sang bên kia, và cũng không electron nào. *Chỉ có năng lượng đã đổi chỗ.* Sau đó bên nhận làm gì là việc của riêng nó. Nó có thể phát sáng, có thể làm ấm nước, có thể phản ứng.

## Ba dấu hiệu {#sec:rul-three-signs}

Làm sao biết điều ấy đã xảy ra? Hãy nhớ lại căn phòng có những cánh cửa ở @sec:jab-three-doors. Bên cho đang bị kích thích có vài lối ra. Một bên nhận ở gần mở thêm một cánh cửa nữa. Từ đó có ba hệ quả, và hệ quả nào cũng đo được.

::: figure fig:rul-three-signs {fig=p9-07-three-signs width=1}
Ba dấu hiệu, cho một cặp mà một nửa năng lượng nhảy sang. Bên trái, sự phát sáng của bên cho đã giảm còn một nửa, và sự phát sáng của bên nhận đã hiện ra bên cạnh. Bên phải, bên cho suy giảm nhanh gấp đôi. Tính từ các phổ mở của hai protein [@fpbasespectra2026] và một thời gian sống 4,0 ns. Một mô hình.
:::

1. **Bên cho mờ đi.** Một phần các phân tử đi ra bằng cánh cửa mới, và những phân tử này không cho ánh sáng có màu của bên cho.
2. **Bên nhận phát sáng.** Nó phát sáng dưới một thứ ánh sáng mà tự nó không nhận.
3. **Bên cho nhanh hơn.** Thời gian sống của nó ngắn hơn, vì trong tổng có thêm một hằng số tốc độ.

Dấu hiệu thứ nhất và thứ ba mang cùng một con số. Gọi $k_\mathrm{T}$ là hằng số tốc độ của cú nhảy, và $\tau_0$ là thời gian sống của bên cho khi không có bên nhận. Mọi lối ra mà nó đã có từ trước nằm trong $1/\tau_0$. Ta viết $\Phi_\mathrm{T}$ cho *phần nhảy sang*. (Các bài báo viết $E$ cho nó và gọi là "hiệu suất" (*efficiency*). Ở đây $E$ là một năng lượng, còn một phần là một $\Phi$, như trong cả tập này.)

::: derivation der:rul-signs (Phần nhảy sang, từ một sự phát sáng hoặc từ một thời gian sống) {lean="none: hai phép chia"}
**Bước 1. Phần nhảy sang.** Cú nhảy là một lối ra bên cạnh những lối khác:
$$ \Phi_\mathrm{T} = \frac{k_\mathrm{T}}{1/\tau_0 + k_\mathrm{T}} . $$ {#eq:rul-share-of-rates}

**Bước 2. Thời gian sống.** Khi có bên nhận, thời gian sống là $\tau = 1/(1/\tau_0 + k_\mathrm{T})$. Vậy $\tau/\tau_0 = (1/\tau_0)/(1/\tau_0 + k_\mathrm{T})$. Đây là phần *không* nhảy, và
$$ \Phi_\mathrm{T} = 1 - \frac{\tau}{\tau_0} . $$ {#eq:rul-share-of-lifetimes}

**Bước 3. Sự phát sáng.** Hằng số tốc độ của sự phát sáng là như nhau khi có và khi không có bên nhận. Vậy hiệu suất của sự phát sáng giảm theo cùng hệ số với thời gian sống (@der:jab-shares). Với sự phát sáng $F$, và sự phát sáng $F_0$ khi không có bên nhận,
$$ \Phi_\mathrm{T} = 1 - \frac{F}{F_0} . $$ {#eq:rul-share-of-glows}

**Kiểm tra.** Khi không có bên nhận, $k_\mathrm{T} = 0$. Khi ấy $\tau = \tau_0$, $F = F_0$, và phần nhảy sang bằng 0.
:::

Hai công thức trông như hai anh em sinh đôi, nhưng một trong hai dễ bị làm hỏng hơn. Với @eq:rul-share-of-glows, bạn cần hai mẫu có *cùng lượng* bên cho, cùng cái đèn và cùng chỗ đặt. Nếu vài phân tử bên cho bị thất lạc dọc đường, sự phát sáng của chúng thiếu đi, và bạn tưởng đó là một cú nhảy. Một thời gian sống thì không hỏi có bao nhiêu phân tử.

Còn sự phát sáng của bên nhận? Đó là nhân chứng tốt nhất cho việc năng lượng *đã đến nơi*. Nhưng nó cũng có thể bị lừa. Bên nhận có thể tự bắt được một ít ánh sáng của đèn, và đuôi đỏ trong sự phát sáng của bên cho rơi vào khe cửa nơi bạn đếm bên nhận. Người cẩn thận đo từng chất màu khi không có chất kia, rồi trừ cả hai phần ấy đi.

::: example ex:rul-share-from-lifetime (Một ống, hai cách)
*Câu hỏi.* Bên cho khi đứng một mình có thời gian sống 4,0 ns và cho 1000 số đếm. Trên sợi có bên nhận, nó cho 440 số đếm, và thời gian sống là 1,8 ns. Phần nào nhảy sang? (Các con số là tự nghĩ ra.)

*Từ sự phát sáng.* $1 - 440/1000 = 0{,}56$.

*Từ thời gian sống.* $1 - 1{,}8/4{,}0 = 0{,}55$.

*Nhìn lại.* Hai kết quả khớp nhau. Đó là một dấu hiệu tốt, vì một sai sót về lượng chất chỉ làm hỏng cách thứ nhất. Hằng số tốc độ của cú nhảy là $1/1{,}8 - 1/4{,}0 = 0{,}31\ \mathrm{ns^{-1}}$. Nó lớn hơn một chút so với mọi lối khác cộng lại, $0{,}25\ \mathrm{ns^{-1}}$, đúng như phải thế với một phần lớn hơn một nửa.
:::

::: figure fig:rul-check-jump {fig=p9-07-check-is-it-a-jump width=1}
Cho @chk:rul-is-it-a-jump. Ba bình có cùng bên cho, mỗi bình được so với bên cho đứng một mình. Các con số tự nghĩ ra.
:::

::: check chk:rul-is-it-a-jump
Trong mỗi bình của @fig:rul-check-jump, một chất thứ hai đã được thêm vào bên cho.

1. Ở bình nào cả ba dấu hiệu khớp với nhau?
2. Điều gì có thể đã xảy ra trong bình A? Thời gian sống cho bạn biết.
3. Trong bình C, bên cho đã mất một thứ gì đó theo một lối mới. Bạn có nói được rằng năng lượng đã sang chất thứ hai không?
:::

## Không có photon ở giữa {#sec:rul-no-photon}

Nhiều người kể chuyện này với một photon bay: bên cho phát sáng, và bên nhận nuốt ánh sáng ấy. Đó là một câu chuyện hay, và trong một bình sâu có nhiều chất màu thì nó còn xảy ra thật. Nhưng trên sợi thì nó sai. Đây là hai lí do.

::: figure fig:rul-no-photon {fig=p9-07-no-photon-between width=1}
Hai câu chuyện về một cặp. Ở trên, một photon rời bên cho và sau đó bị bắt lại. Khi ấy bên cho không biết gì về bên nhận và sống lâu như trước. Ở dưới, năng lượng sang bên kia trong một bước, và bên cho có thêm một lối ra. Các thời gian sống đo được quyết định cho câu chuyện ở dưới.
:::

*Thời gian sống.* Nếu một photon đã rời bên cho, thì bên cho đã đi ra bằng cánh cửa thường ngày của nó. Điều xảy ra với photon về sau không thể quay ngược lại mà làm bên cho nhanh hơn. Nhưng bên cho *có* nhanh hơn. Vậy bên nhận phải tác động lên bên cho trước khi có bất cứ thứ gì rời đi.

*Kích thước của cái đích.* Lí do thứ hai là một phép tính.

::: example ex:rul-target (Bên nhận có bắt được một photon không?)
*Câu hỏi.* Protein mVenus có hệ số $\epsilon = 104\,000\ \mathrm{L/(mol\,cm)}$ ở đỉnh dải của nó [@fpbasemvenus2026]. Nó đứng cách 5,85 nm so với một bên cho phát photon ra mọi hướng. Nó bắt được phần nào của các photon ấy?

*Cái đích.* Hệ số ấy ứng với một tiết diện (@def:wlt-cross-section), là diện tích mà một phân tử dùng để bắt ánh sáng:
$$ \sigma = \frac{2303\,\epsilon}{N_\mathrm{A}} = \frac{2303 \times \qty{104000}{}}{\qty{6.022}{} \times 10^{23}}\ \mathrm{cm^2} = \qty{4.0}{} \times 10^{-16}\ \mathrm{cm^2} = \qty{0.040}{}\ \mathrm{nm^2} . $$

*Mặt cầu.* Các photon trải ra trên một mặt cầu có diện tích $4\pi r^2 = 4\pi \times (5{,}85\ \mathrm{nm})^2 = 430\ \mathrm{nm^2}$.

*Phần bắt được.* $0{,}040/430 = 9 \times 10^{-5}$, khoảng một photon trong mười nghìn.

*Nhìn lại.* Chúng ta đã rộng rãi, vì đã lấy bước sóng tốt nhất cho mọi photon. Thật ra còn ít hơn. Ở chính khoảng cách này, một nửa năng lượng sang được bên kia, như bạn sẽ thấy ở Mục 3. Như vậy là nhiều gấp năm nghìn lần những gì các photon bay có thể mang đến.
:::

Vậy không có gì được ném đi và bắt lấy. Nhưng thế thì làm sao hai phân tử không chạm nhau lại biết đến nhau? Bên cho có một thứ vươn ra khỏi nó. Mục sau sẽ nói đó là gì.
