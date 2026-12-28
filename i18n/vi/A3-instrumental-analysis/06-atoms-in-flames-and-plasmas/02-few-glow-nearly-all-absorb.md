---
title: "title: Ít nguyên tử phát sáng, gần như tất cả hấp thụ"
source: content/A3-instrumental-analysis/06-atoms-in-flames-and-plasmas/02-few-glow-nearly-all-absorb.md
source_hash: 04cac883
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngọn lửa vàng rực. Trông như thể mọi nguyên tử natri (sodium) trong đó đều đang phát sáng. Thật ra là bao nhiêu?

## Leo lên một bậc cao {#sec:flm-high-step}

Nguyên tử phát ra ánh sáng của mình khi rơi từ một mức trên xuống một mức dưới. Vậy trước hết nó phải ở trên đó đã. Trong ngọn lửa, cú đẩy đến từ va chạm. Khí nóng đập vào nguyên tử, và thỉnh thoảng có một cú đủ mạnh để nâng nó lên.

Ánh sáng vàng của natri có bước sóng 589,3 nm, tính trung bình cho hai vạch của nó. Mỗi photon của ánh sáng này có năng lượng 2,10 eV (@law:lin-photon). Đó là chiều cao của bậc. Một ngọn lửa ở 2500 K cho được gì? Năng lượng mà một va chạm thường có để cho đi cỡ bằng $kT$, và ở đây là 0,215 eV. Bậc cao gấp mười lần như thế.

Bạn đã biết quy tắc cho những bậc như vậy (@law:bol-ratio). Quy tắc ấy đếm từng trạng thái một. Một mức có thể có nhiều trạng thái cùng năng lượng, và trạng thái nào cũng được tính. Ta gọi số trạng thái ấy là $g$.

::: law law:flm-excited-share (Phần nguyên tử bị kích thích) {lean="none: quy tắc cho hai trạng thái, nhân với số trạng thái"}
Trong một chất khí ở nhiệt độ $T$, các nguyên tử có một mức dưới với $g_0$ trạng thái và một mức trên với $g^*$ trạng thái, và bậc giữa hai mức là $\Delta E$. Ứng với $N_0$ nguyên tử ở mức dưới, số nguyên tử ở mức trên cho bởi

$$ \frac{N^*}{N_0} = \frac{g^*}{g_0}\,\mathrm e^{-\Delta E/kT}. $$ {#eq:flm-excited-share}
:::

Với natri, mức dưới có 2 trạng thái. Vạch vàng là vạch kép vì có hai mức trên ở sát nhau, với 2 và 4 trạng thái [@kramida2024]. Ta coi hai mức này như một mức có 6 trạng thái, nên $g^*/g_0 = 3$.

::: example ex:flm-one-in-six-thousand (Một trong sáu nghìn)
Ở 2500 K có bao nhiêu nguyên tử natri bị kích thích?

*Chiều cao của bậc, tính theo đơn vị $kT$:* $\Delta E/kT = 2{,}104/0{,}2154 = 9{,}77$.

*Quy tắc:* $N^*/N_0 = 3 \times \mathrm e^{-9{,}77} = 3 \times 5{,}73 \times 10^{-5} = 1{,}7 \times 10^{-4}$.

*Đọc kết quả.* Cứ chừng sáu nghìn nguyên tử thì một nguyên tử ở trên cao. Trong 10 000 nguyên tử, một hoặc hai nguyên tử phát sáng, còn những nguyên tử khác thì tối (@fig:flm-levels).
:::

::: figure fig:flm-levels {fig=a3-06-boltzmann-in-a-flame width=0.9}
Mười nghìn nguyên tử natri ở 2500 K trên hai mức của chúng. Mỗi điểm phía dưới thay cho 100 nguyên tử. Phía trên thì tất cả chỉ có một hoặc hai nguyên tử.
:::

Vậy vì sao ngọn lửa sáng đến thế? Vì những nguyên tử phát sáng cứ làm đi làm lại việc ấy. Một nguyên tử vừa rơi xuống chẳng mấy chốc lại bị va và được nâng lên. Và ngay cả một phần sáu nghìn cũng là một số rất lớn khi mỗi xentimét khối chứa hàng tỉ nguyên tử.

::: misconception mis:flm-glowing-crowd (Ngọn lửa làm phần lớn nguyên tử phát sáng)
**Ý nghĩ:** cả ngọn lửa màu vàng, vậy mọi nguyên tử natri trong đó đều đang phát sáng.

**Sự thật:** ở mỗi thời điểm, trong mười nghìn nguyên tử chỉ có một hoặc hai nguyên tử bị kích thích (@ex:flm-one-in-six-thousand). Với phần lớn các nguyên tố khác còn ít hơn nhiều. Potassium (kali) có bậc thấp hơn, nên nhiều nguyên tử của nó phát sáng hơn, nhưng trong 1000 nguyên tử vẫn có 998 nguyên tử tối. Tất cả những nguyên tử tối ấy đều sẵn sàng hấp thụ (@sec:flm-two-ways). Chúng tôi không biết nghiên cứu nào về ý nghĩ này, nên hãy xem nó như một chỗ dễ nhầm.
:::

::: figure fig:flm-crowd {fig=a3-06-misconception-glowing-crowd width=1}
Hình ảnh sai và một hình ảnh tốt hơn. Ô bên phải có 10 000 hình vuông nhỏ, và hai hình trong đó sáng.
:::

## Kẽm không phát sáng {#sec:flm-zinc}

Bây giờ hãy thay natri bằng kẽm. Vạch mạnh nhất dùng để đo kẽm nằm ở 213,856 nm, sâu trong vùng tử ngoại. Sóng ngắn hơn nghĩa là bậc cao hơn: 5,80 eV.

::: example ex:flm-zinc-does-not-glow (Kẽm trong chính ngọn lửa ấy)
Mức dưới của kẽm có 1 trạng thái và mức trên có 3 [@kramida2024]. Vậy tỉ số của số trạng thái lại là 3.

*Bậc:* $5{,}80/0{,}2154 = 26{,}9$.

*Quy tắc:* $3 \times \mathrm e^{-26{,}9} = 6 \times 10^{-12}$.

*Đọc kết quả.* Trong 160 nghìn triệu nguyên tử chỉ có một nguyên tử bị kích thích. Nếu nước có 1 mg kẽm trong một lít thì mỗi xentimét khối của ngọn lửa chứa chừng 23 nghìn triệu nguyên tử kẽm. Vậy phần lớn thời gian, trong khoảng không ấy không có lấy một nguyên tử nào ở trên cao.
:::

Bậc tăng 2,8 lần, còn phần bị kích thích giảm 28 triệu lần. Hàm mũ là như thế. Một thay đổi nhỏ ở số mũ là một thay đổi lớn ở kết quả.

::: figure fig:flm-share {fig=a3-06-share-against-temperature width=1 interactive=heat-the-flame}
Phần nguyên tử bị kích thích của ba nguyên tố, tính từ @eq:flm-excited-share. Mỗi bậc của thang đo là 100 lần. Bạn có thể chọn nhiệt độ và nguyên tố.
:::

| Nhiệt độ | 2000 K | 2250 K | 2500 K | 7000 K |
| --- | --- | --- | --- | --- |
| natri, 589,3 nm | $1{,}5 \times 10^{-5}$ | $5{,}8 \times 10^{-5}$ | $1{,}7 \times 10^{-4}$ | 0,092 |
| calcium (canxi), 422,673 nm | $1{,}2 \times 10^{-7}$ | $8{,}1 \times 10^{-7}$ | $3{,}7 \times 10^{-6}$ | 0,023 |
| kẽm, 213,856 nm | $7 \times 10^{-15}$ | $3 \times 10^{-13}$ | $6 \times 10^{-12}$ | $2 \times 10^{-4}$ |

Cột cuối thuộc về một plasma. Ở đó kẽm phát sáng như natri trong ngọn lửa.

## Hai cách hỏi {#sec:flm-two-ways}

Một nguyên tử có thể trả lời theo hai cách. Bạn có thể đợi ánh sáng của số ít nguyên tử đang phát sáng. Hoặc bạn gửi ánh sáng qua chất khí rồi xem số đông lấy đi bao nhiêu.

::: definition def:flm-atomic-absorption (Hai cách đọc các nguyên tử tự do) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự phát xạ nguyên tử** là ánh sáng của một vạch mà các nguyên tử tự do bị kích thích phát ra. Càng nhiều nguyên tử thì vạch càng sáng. Trong **phép đo phổ hấp thụ nguyên tử**, một ngọn đèn gửi ánh sáng của một vạch qua các nguyên tử tự do, và máy đo độ hấp thụ của vạch ấy. Càng nhiều nguyên tử thì ánh sáng còn lại càng ít.
:::

Với phép hấp thụ, bạn đã biết định luật. Các nguyên tử là chất màu, ngọn lửa là cuvette, và độ hấp thụ tăng theo số nguyên tử (@law:bee-beer-lambert). Có một điểm khác: không ai biết có bao nhiêu nguyên tử đứng trong ánh sáng. Vì vậy người ta không tính độ dốc. Độ dốc có được từ những dung dịch chuẩn đi qua chính ngọn lửa ấy.

## Nóng thêm mười độ {#sec:flm-ten-degrees}

Ngọn lửa luôn chập chờn. Thêm một chút khí, một luồng gió từ cửa, và nhiệt độ của nó xê dịch vài độ. Điều đó ảnh hưởng thế nào đến hai cách đo?

::: example ex:flm-ten-degrees (Nóng thêm mười độ)
Lấy natri ở 2500 K và ở 2510 K.

*Ánh sáng phát ra* tăng theo $N^*$. Số mũ đi từ 9,766 xuống 9,727, nên

$$ \frac{N^*(\qty{2510}{K})}{N^*(\qty{2500}{K})} = \mathrm e^{\qty{9.766}{}-\qty{9.727}{}} = \mathrm e^{\qty{0.039}{}} = \qty{1.040}{} . $$

Số nguyên tử sáng tăng thêm 4 phần trăm.

*Sự hấp thụ* đến từ $N_0$. Trong một triệu nguyên tử, trước đây có 172 nguyên tử ở trên cao và bây giờ có 179. Vậy 7 nguyên tử đã rời mức dưới, tức 0,0007 phần trăm của mức này.

*Đọc kết quả.* Ánh sáng phát ra thay đổi mạnh gấp gần sáu nghìn lần so với số nguyên tử có thể hấp thụ.
:::

::: figure fig:flm-ten-more {fig=a3-06-ten-degrees-more width=0.9}
Nóng thêm 10 K thì natri ở 2500 K thay đổi thế nào: các nguyên tử sáng và các nguyên tử tối. Cột bên phải chỉ vẽ được thành một vạch, vì không cột nào có thể thấp đến thế.
:::

Đây là câu trả lời cho phần dự đoán. Vậy phép hấp thụ có thờ ơ với nhiệt độ không? Không. Ngọn lửa nóng hơn bẻ gãy nhiều cặp hơn, loãng hơn, và tạo nhiều ion hơn. Tất cả những điều này làm thay đổi số nguyên tử tự do, và cả hai cách đo đều chịu ảnh hưởng. Nhưng hàm mũ thì chỉ đánh vào ánh sáng phát ra.

*Vậy cách nào tốt hơn?* Hãy hỏi cái bậc. Bậc thấp, nằm trong vùng nhìn thấy như của natri, cho đủ ánh sáng trong ngọn lửa, và không cần đèn. Bậc cao, như của kẽm, để ngọn lửa tối. Khi ấy phải đo bằng hấp thụ, hoặc tìm một chỗ nóng hơn nhiều.

::: figure fig:flm-check-glow {fig=a3-06-check-glow-or-absorb width=0.95}
Dùng cho phần tự kiểm tra: ba nguyên tố, bậc của chúng, và hai cách đo trong ngọn lửa 2500 K. Bảng chưa điền.
:::

::: check chk:flm-share
1. Điền bảng của @fig:flm-check-glow. Với nguyên tố nào bạn sẽ dùng ánh sáng phát ra?
2. Trong @ex:flm-one-in-six-thousand, điều gì thay đổi nếu hai mức có số trạng thái bằng nhau?
3. Lại là kẽm: nóng thêm 10 K thì ánh sáng của nó thay đổi nhiều hơn hay ít hơn 4 phần trăm? Hãy trả lời mà không tính.
4. Muốn có độ hấp thụ thì cần một số đọc khi không có mẫu. Ở đây đó là số đọc nào?
:::
