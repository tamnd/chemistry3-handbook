---
title: Một phần para, ba phần ortho
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/03-one-to-three.md
source_hash: 5b95829d
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong chất khí có hai loại phân tử. Mỗi loại bao nhiêu? Và cả hai cùng nhận bao nhiêu nhiệt? Cả hai câu hỏi chỉ cần đến hai cái tổng $q_\mathrm{even}$ và $q_\mathrm{odd}$.

## Phần của para {#sec:oph-share}

Trước hết, giả sử chất khí có bao nhiêu thời gian cũng được. Khi đó các phân tử tìm được đường đến mọi trạng thái, trên cả hai cái thang, và tỉ lệ của chúng là tỉ lệ của Boltzmann.

::: law law:oph-equilibrium-share (Phần para sau khi nghỉ lâu) {lean="none: một phần là một mảng của cái tổng chia cho cả cái tổng"}
Hydrogen đã nghỉ đủ lâu ở nhiệt độ $T$ có phần para là
$$ p_\mathrm{para} = \frac{q_\mathrm{even}}{q_\mathrm{even} + 3\,q_\mathrm{odd}}. $$ {#eq:oph-share}
:::

::: example ex:oph-share (Bảy nhiệt độ)
Lấy 77,36 K, nhiệt độ sôi của nitơ. Ở đó $\theta_\mathrm{r}/T = 1{,}1033$. **Đếm trước đã.** Ba số hạng là đủ:

- $J = 0$ cho 1;
- $J = 1$ cho $3\,\mathrm{e}^{-2{,}2066} = 0{,}3302$, và ba lần số này là 0,9907;
- $J = 2$ cho $5\,\mathrm{e}^{-6{,}620} = 0{,}0067$.

Vậy $p_\mathrm{para} = 1{,}0067/(1{,}0067 + 0{,}9907) = 50{,}4$ %. Một chương trình đã làm như thế cho các nhiệt độ khác. Dòng cuối lấy từ bảng số năm 1948 [@woolley1948].

| $T$ (K) | 20,39 | 50 | 77,36 | 100 | 150 | 200 | 298,15 |
| ---------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| $q_\mathrm{even}$ | 1,0000 | 1,0002 | 1,0067 | 1,0299 | 1,1646 | 1,3881 | 1,9269 |
| $3\,q_\mathrm{odd}$ | 0,0021 | 0,2962 | 0,9907 | 1,6334 | 2,9069 | 3,9588 | 5,7596 |
| para (%) | 99,79 | 77,15 | 50,40 | 38,67 | 28,60 | 25,96 | 25,07 |
| bảng năm 1948 | 99,789 | 77,054 | không có | 38,620 | 28,603 | 25,974 | 25,075 |

Table: Phần hydrogen para sau khi nghỉ lâu.

*Nhìn lại.* Hai dòng cuối khớp nhau đến một phần mười phần trăm. Cả hai đều được tính từ phổ, nên ở đây ta thử phép tính của mình chứ không thử thiên nhiên. Các tác giả còn cho phân tử dãn ra, còn ta thì không.
:::

::: figure fig:oph-share {fig=p6-06-share-against-temperature width=1}
Phần hydrogen para sau khi nghỉ lâu, với bảy nhiệt độ của @ex:oph-share. Dưới 20 K, gần như tất cả là para. Khi ấm, phần ấy dừng lại ở một phần tư.
:::

Vì sao một phần tư chứ không phải một nửa? Khi ấm, hai cái tổng bằng nhau, vì các bậc không còn quan trọng nữa (@ex:stp-half-the-states). Chỉ còn lại các trọng số, một và ba. Vậy hydrogen ấm có một phần tư là para và ba phần tư là ortho. Hỗn hợp này gọi là hydrogen *thường* (@fig:oph-hundred).

::: figure fig:oph-hundred {fig=p6-06-quarter-and-three-quarters width=1}
Một trăm phân tử hydrogen. Trái: ở 298 K. Phải: ở 20 K, sau khi nghỉ lâu. Dấu tô đầy là ortho, dấu rỗng là para.
:::

::: law law:oph-hot (Giới hạn nóng) {lean="none: giới hạn của hai cái tổng, được kiểm tra bằng số trong bài"}
Trong một chất khí ấm, các mức chẵn giữ một nửa của $T/\theta_\mathrm{r}$, và các mức lẻ cũng giữ một nửa. Vậy cả cái tổng là $4\times\tfrac12\,T/\theta_\mathrm{r}$. Số 4 đếm các trạng thái của spin, và các bảng số bỏ nó ra ngoài. Một phần hai chính là số đối xứng của @law:stp-symmetry.
:::

Đó là lí do của số 2 mà Chương 5 đã phải lấy ra từ một hình vẽ. Nửa vòng quay không sinh ra trạng thái mới, vì cái dấu chỉ ghép mỗi cách quay với một phần các trạng thái spin.

## Ba nhiệt dung {#sec:oph-three-heats}

Bây giờ hãy làm lạnh chất khí. Trên mỗi cái thang, các phân tử theo kịp ngay, vì va chạm nào cũng có thể đưa chúng lên hoặc xuống. Nhưng không ai sang được thang bên kia. Chất khí lấy từ một căn phòng ấm, khi đã lạnh, vẫn có một phần tư para và ba phần tư ortho. Đó là hỗn hợp của hai chất khí không phản ứng với nhau. Với hỗn hợp như thế, ta cộng các nhiệt dung.

::: law law:oph-frozen-mixture (Hỗn hợp giữ nguyên) {evidence=lab:oph-four-curves lean="none: hai chất khí không chuyển thành nhau; bài thực hành thử điều này bằng các điểm đo"}
Hydrogen thường, khi không có thời gian để chuyển, có nhiệt dung
$$ C_\mathrm{rot} = \tfrac14\,C_\mathrm{para} + \tfrac34\,C_\mathrm{ortho}. $$ {#eq:oph-frozen}
:::

::: example ex:oph-by-hand (Hydrogen para ở 100 K)
Trên cái thang chẵn, $J = 0$ có số hạng 1, và $J = 2$ có $5\,\mathrm{e}^{-5{,}121} = 0{,}02985$. Số hạng của $J = 4$ nhỏ hơn một phần triệu. Vậy phần của $J = 2$ là $0{,}02985/1{,}02985 = 0{,}02899$, và năng lượng của nó là $6\,\theta_\mathrm{r} = \qty{512.1}{K}$ nhân với $k$.

Khi có hai mức, nhiệt dung là bình phương của bậc tính theo đơn vị $kT$, nhân với hai phần (@der:prt-hump):
$$ \frac{C_\mathrm{para}}{R} = \left(\frac{\qty{512.1}{}}{100}\right)^{2}\times\qty{0.02899}{}\times\qty{0.97101}{} = \qty{0.738}{}. $$

Trên cái thang lẻ, bậc đầu tiên là $(12 - 2)\,\theta_\mathrm{r} = 10\,\theta_\mathrm{r}$. Tính như trên, ta được $C_\mathrm{ortho}/R = 0{,}033$. Hỗn hợp có $\tfrac14\times0{,}738 + \tfrac34\times0{,}033 = 0{,}210$.

*Nhìn lại.* Có lạ không, khi ở $J = 2$ chỉ có vài phân tử mà nhiệt dung lại lớn đến thế? Chỉ 2,9 % ở trên đó. Nhưng mỗi phân tử ấy mang hơn năm lần $kT$, và thêm một độ thì có thêm nhiều phân tử nữa lên theo.
:::

::: figure fig:oph-two-heats {fig=p6-06-para-and-ortho-heat width=1}
Nhiệt dung của chuyển động quay cho hydrogen para, cho hydrogen ortho, và cho hỗn hợp 1 : 3 không thay đổi.
:::

@fig:oph-two-heats vẽ các đường cong trọn vẹn. Para lên trước và vượt quá một $R$. Ortho lên muộn hơn nhiều. Hỗn hợp nằm gần ortho hơn, vì ortho nhiều gấp ba. Cái bướu của para vẫn có mặt trong tổng, nhưng ortho chậm chạp che nó đi.

Còn các điểm đo? @fig:oph-measured đặt chúng lên đường cong của hỗn hợp.

::: figure fig:oph-measured {fig=p6-06-measured-points-of-1948 width=1}
Lại là các nhiệt dung đo được của @fig:oph-points. Đường cong là hỗn hợp 1 : 3 không thay đổi. Không con số nào trong đó được chỉnh cho khớp với các điểm.
:::

Chỗ lệch đã biến mất. Trung bình, các điểm nằm cách đường cong 0,04 $R$, đúng cỡ sai số khi đọc từ một hình vẽ cũ. Bài báo năm 1948 đã xem cũng những điểm ấy cẩn thận hơn. Bài viết rằng ở nhiệt độ phòng và thấp hơn, hai bên khớp nhau tốt, từ khi Dennison đưa ra đường cong đúng vào năm 1927 [@woolley1948].

## Đường cong không ai đo thấy {#sec:oph-follow}

Con đường sai cũng đáng để nhìn qua, vì những người giỏi đã đi vào đó. Hãy đặt hai trọng số 1 và 3 vào *một* cái tổng, như trong @eq:oph-full-sum. Lấy logarit rồi lấy độ dốc, như mọi khi. Bạn được nhiệt dung của một chất khí *theo kịp*: ở mỗi nhiệt độ, nó có đúng tỉ lệ mà một thời gian nghỉ dài sẽ đem lại.

::: figure fig:oph-fast-or-slow {fig=p6-06-fast-or-slow width=1}
Hỗn hợp giữ nguyên và hỗn hợp theo kịp. Hỗn hợp thứ hai có một cái bướu 2,07 $R$ ở 49 K. Các điểm đo như trong @fig:oph-points.
:::

::: example ex:oph-three-curves (Bốn thứ hydrogen)
Nhiệt dung của chuyển động quay theo đơn vị $R$, từ các tổng đầy đủ:

| $T$ (K) | 50 | 77,36 | 100 | 150 | 200 | 298,15 |
| ------------------- | ----: | ----: | ----: | ----: | ----: | ----: |
| toàn para | 0,019 | 0,288 | 0,738 | 1,425 | 1,394 | 1,091 |
| toàn ortho | 0,000 | 0,005 | 0,033 | 0,251 | 0,562 | 0,913 |
| giữ nguyên 1 : 3 | 0,005 | 0,076 | 0,210 | 0,545 | 0,770 | 0,957 |
| theo kịp | 2,067 | 1,317 | 0,885 | 0,687 | 0,791 | 0,957 |

Table: Một chất khí, bốn nhiệt dung.

*Nhìn lại.* Cũng phân tử ấy, cũng các mức ấy, cũng các trọng số ấy. Cái làm nên sự khác nhau là thời gian. Khi lạnh, hai dòng cuối cách nhau rất xa, còn trên 200 K thì chúng gần như là một. Vậy chỉ một phép đo ở nhiệt độ thấp mới phân biệt được chúng.
:::

Cái bướu từ đâu ra? Khi chất khí theo kịp, mỗi độ tăng thêm còn chuyển vài phân tử từ para sang ortho, lên cái bậc 171 K. Gần 49 K, việc này nhận nhiều nhiệt hơn mọi thứ khác cộng lại. Trong chất khí được đo, bậc này không xảy ra.

::: figure fig:oph-averages {fig=p6-06-mix-heats-not-sums width=1}
Hai cách gộp hai chất khí, ở 100 K. Hàng trên: tính các nhiệt dung trước, rồi lấy trung bình. Hàng dưới: lập một cái tổng trước, rồi tính nhiệt dung của nó. Đó là câu trả lời cho hai câu hỏi khác nhau.
:::

::: pitfall pit:oph-one-sum (Một cái tổng cho cả hai)
Một tổng thống kê có nghĩa là: phân tử nào cũng đến được trạng thái nào. Trước khi viết ra một cái tổng như thế, hãy hỏi điều đó có đúng cho mẫu của bạn, trong khoảng thời gian của bạn không. Nếu không đúng, hãy viết một cái tổng cho mỗi phần đóng kín.
:::

Năm 1927, Friedrich Hund đã có hai nhóm mức, nhưng ông đặt cả hai vào một cái tổng. Để đến gần các điểm đo, ông phải thay đổi các trọng số và thay đổi cả phân tử. Hydrogen của ông có momen quán tính $1{,}54\times10^{-41}$ g cm² [@dennison1927]. Ánh sáng cho $4{,}72\times10^{-41}$. Liên kết của ông sẽ dài 43 pm chứ không phải 75. Cùng năm ấy, David Dennison giữ phân tử đúng như ánh sáng cho thấy. Ông coi hai nhóm là hai chất khí, và đường cong đi qua các điểm.

::: figure fig:oph-cool {fig=p6-06-cool-it-slowly width=1 interactive=cool-it-slowly}
Các mức được lấp thế nào ở 50 K. Trái: chất khí được làm lạnh nhanh từ một căn phòng ấm và giữ nguyên 1 : 3. Phải: nó có thời gian để theo kịp. Trong hình động, bạn chọn nhiệt độ.
:::

Bây giờ bạn có thể kiểm tra điều mình dự đoán ở trang đầu. Sau một phút, các phân tử para đã xuống hết đến $J = 0$. Các phân tử ortho đã xuống đến $J = 1$, và ngồi lại đó. Vậy *một phần tư* số phân tử ở mức thấp nhất. Sau khi nghỉ lâu, con số ấy là 99,8 %.

::: check chk:oph-read-kind
@fig:oph-check-kind cho thấy nhiệt dung của chuyển động quay cho ba mẫu hydrogen. Một mẫu là hydrogen thường, một mẫu gần như là para nguyên chất, và một mẫu có một nửa là para lúc được làm ra. Mẫu nào là mẫu nào?
:::

::: figure fig:oph-check-kind {fig=p6-06-check-read-the-kind width=1}
Nhiệt dung của chuyển động quay cho ba mẫu không thay đổi trong lúc đo.
:::
