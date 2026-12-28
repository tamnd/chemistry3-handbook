---
title: Bạn nhìn trong bao lâu
source: content/F7-symmetry-and-group-theory-in-chemistry/14-fluxional-molecules/01-how-long-you-look.md
source_hash: c2545984
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có hai bức ảnh chụp cùng một cái quạt. Trên bức này nó có ba cánh. Trên bức kia nó là một cái đĩa xám, và bạn nhìn xuyên qua được đến bức tường phía sau. Bức nào cho thấy cái quạt đúng như nó là?

## Màn trập và cái quạt {#sec:flx-fan}

Cả hai. Người ta chụp chúng trong cùng một buổi tối, bằng cùng một máy ảnh, từ cùng một chiếc ghế. Chỉ có một điều khác nhau: màn trập mở trong bao lâu.

Giả sử quạt quay 20 vòng trong một giây. Đó là 7200 độ trong một giây. Nếu màn trập mở trong một phần nghìn giây, nó thấy các cánh đi được 7 độ. Mép cánh chỉ hơi nhoè, và bạn đếm được ba cánh. Nếu màn trập mở trong một phần sáu mươi giây, nó thấy các cánh đi được 120 độ. Lúc này cánh nào cũng đã đến chỗ của cánh kế tiếp. Mọi chỗ trên vòng tròn đều bị che lâu như nhau, và bức ảnh là một cái đĩa đều.

::: figure fig:flx-fan {fig=f7-14-shutter-and-fan width=1 interactive=shutter-and-fan}
Cùng một cái quạt với ba thời gian mở màn trập. Đây là những ảnh tĩnh, không có gì trong đó nhấp nháy.
:::

Vậy câu hỏi "quạt có ba cánh, hay nó là một cái đĩa?" chưa trọn vẹn. Nó thiếu một khoảng thời gian. Hãy nói "trong một phần nghìn giây nó cho thấy ba cánh, trong một phần sáu mươi giây nó cho thấy một cái đĩa", và sẽ không ai cãi bạn. Nói bằng lời của tập này: bức ảnh với thời gian ngắn có phép quay 120° và không có phép quay nào nhỏ hơn. Bức ảnh với thời gian dài là một cái đĩa, và phép quay nào cũng là phép của nó. *Các phép thuộc về bức ảnh, còn bức ảnh thì tuỳ vào thời gian.*

Chụp một phân tử cũng như vậy, chỉ có điều màn trập không phải là một thứ mà bạn nhìn thấy được.

## Màn trập của một phương pháp {#sec:flx-shutter}

Một dụng cụ nhìn trong bao lâu? Ở phần lớn các phương pháp, không có bộ phận nào mở ra rồi đóng lại. Thời gian đến từ chính *câu hỏi* mà bạn đặt ra.

Hãy nghĩ đến hai cái còi. Một cái phát ra 1000 sóng trong một giây, cái kia 1001. Bạn nghe một trong hai, và phải nói đó là cái nào. Sau một phần mười giây, hai cái chỉ lệch nhau một phần mười sóng, và không ai phân biệt được. Sau một giây, chúng lệch nhau trọn một sóng. Vậy bạn phải nghe khoảng một giây, và tai có thính hơn cũng không giúp bạn bớt được. **Để phân biệt hai tần số lệch nhau một sóng mỗi giây, cần khoảng một giây.** Nếu chúng lệch nhau một nghìn sóng mỗi giây thì một phần nghìn giây là đủ.

Bây giờ hãy để cái còi thay đổi. Nó phát nốt này, nhảy sang nốt kia, rồi nhảy về, và trong lúc bạn nghe nó làm thế rất nhiều lần. Bạn không còn nghe thấy hai nốt nữa. Bạn nghe một nốt, ở giữa.

Đó chính là trường hợp của các nguyên tử fluorine. Một nguyên tử fluorine trong tam giác trả lời ở một tần số, và một nguyên tử trên trục trả lời ở một tần số khác. Nếu nguyên tử nào cũng ở nguyên chỗ đủ lâu, dụng cụ phân biệt được hai tần số. Nếu các nguyên tử đổi chỗ trước khi chỗ khác nhau kịp lộ ra, dụng cụ thấy một tần số, tức là trung bình.

::: proposition prop:flx-shutter (Quy tắc màn trập) {lean="none: chỉ phát biểu; nhà của nó là Tập A2, và phép tính thuộc về Tập P15"}
Hai vạch mạnh như nhau nằm cách nhau $\Delta\nu$, tính bằng số sóng mỗi giây. Các nguyên tử nhảy qua lại giữa hai chỗ, và trung bình mỗi nguyên tử nhảy $k$ lần trong một giây. Khi $k$ tăng, hai vạch rộng ra và tiến lại gần nhau. Chúng là một vạch khi $k$ lớn hơn
$$ \frac{\pi\,\Delta\nu}{\sqrt 2} \approx 2.22\,\Delta\nu . $$ {#eq:flx-shutter}
**Ở đây điều này chỉ được phát biểu, không được chứng minh.** Chương 9 của Tập A2 dùng nó để đo. Chúng ta còn dùng nó như một quy tắc ước chừng cho các phương pháp khác, và cho những vạch không mạnh như nhau.
:::

::: figure fig:flx-two-lines {fig=f7-14-two-lines-meet width=1 interactive=two-lines-meet}
Hai vạch cách nhau 3000 sóng mỗi giây. Từ dưới lên trên, các nguyên tử đổi chỗ ngày càng nhanh.
:::

::: example ex:flx-two-lines-become-one (Hai vạch thành một)
*Câu hỏi.* Hai vạch của fluorine nằm cách nhau 3000 Hz. (1 Hz là một sóng trong một giây.) Một nguyên tử phải đổi chỗ thường xuyên đến đâu để bạn chỉ thấy một vạch?

*Tính.* $2{,}22 \times 3000 = 6700$ lần trong một giây.

*Nói thành thời gian.* Một nguyên tử ở lại một chỗ trong $1/6700$ giây, tức là 0,15 phần nghìn giây. Nếu nó ở lâu hơn thế, có hai vạch. Nếu nó ở ngắn hơn hẳn, có một vạch.

*Cũng câu hỏi ấy cho ánh sáng hồng ngoại.* Hai dải nằm cách nhau 100 cm⁻¹. Tính ra số sóng mỗi giây, đó là $100 \times 3{,}00\times10^{10} = 3{,}0\times10^{12}$. Các nguyên tử sẽ phải đổi chỗ $6{,}7\times10^{12}$ lần trong một giây thì hai dải mới thành một. Ở lại $1{,}5\times10^{-13}$ giây là đủ để hai dải tách nhau. Dao động chậm nhất của $\ce{PF5}$, ở 174 cm⁻¹, cần $1{,}9\times10^{-13}$ giây cho một nhịp.
:::

Bạn thấy hai phương pháp này cách nhau xa đến đâu. Một bên hỏi "bạn đã ở đâu trong một phần mười nghìn giây vừa qua?". Bên kia hỏi đúng câu ấy cho một khoảng thời gian ngắn hơn một nghìn triệu lần. Với một phân tử thay đổi hình dạng vài triệu lần trong một giây, hai bên phải trả lời khác nhau. Cả hai câu trả lời đều đúng.

::: figure fig:flx-clock {fig=f7-14-clock-of-the-methods width=1}
Một cây thước cho tất cả. Phía trên ghi năm phương pháp cần bao lâu. Phía dưới ghi năm phân tử ở lại trong một hình dạng bao lâu. Một phương pháp thấy hình dạng đứng yên nếu dấu của nó nằm bên trái dấu của phân tử.
:::

Các khoảng thời gian ở phía dưới cây thước là ước lượng. Với $\ce{PF5}$ và cyclohexane, chúng được tính từ độ cao của con đường giữa hai hình dạng, bằng một quy tắc đơn giản mà bạn sẽ dùng trong @exr:flx-how-many-steps. Với ammonia, đó là nhịp lật đo được mà mục sau sẽ nói đến.

::: definition def:flx-fluxional (Phân tử linh động) {lean="none: một định nghĩa"}
**Phân tử linh động** là phân tử có các nguyên tử đi lại giữa những hình dạng như nhau nhanh đến mức phương pháp mà bạn dùng để nhìn chỉ thấy trung bình của các hình dạng ấy. Chữ này cần đi kèm phương pháp. Cùng một phân tử có thể linh động đối với cộng hưởng từ và đứng yên đối với ánh sáng hồng ngoại.
:::

Tên tiếng Anh, "fluxional", bắt nguồn từ một chữ Latin nghĩa là *chảy*. Xin đừng nghĩ đến một phân tử mềm, không có hình dạng. $\ce{PF5}$ gần như lúc nào cũng ở gần một hình dạng, và cú nhảy sang hình dạng kế tiếp thì nhanh. Nhưng có nhiều hình dạng như nhau, và nó ghé qua tất cả.

## Một cái vòng tự lộn ra ngoài {#sec:flx-chair}

Cyclohexane, $\ce{C6H12}$, là một vòng sáu nguyên tử carbon có hình cái ghế. Mười hai nguyên tử hydrogen của nó nằm ở hai loại chỗ. Sáu nguyên tử chỉ lên hoặc xuống, dọc theo trục của vòng. Sáu nguyên tử kia chỉ ra ngoài. Ở nhiệt độ phòng, cộng hưởng từ thấy một loại hydrogen. Ở −90 °C nó thấy hai loại [@toreki2026].

Cái vòng lật được. Đầu đang chỉ lên thì đi xuống, đầu đang chỉ xuống thì đi lên, và cái ghế trở thành một cái ghế khác. Hãy chọn một nguyên tử hydrogen trong @fig:flx-chair và nhìn theo nó. Trước khi lật, nó chỉ dọc theo trục. Sau khi lật, nó chỉ ra ngoài. *Mỗi* nguyên tử trong mười hai nguyên tử đều đã đổi loại.

::: figure fig:flx-chair {fig=f7-14-chair-that-flips width=1 interactive=chair-that-flips}
Cyclohexane trước và sau khi lật. Các quả cầu sẫm là chính sáu nguyên tử hydrogen ấy trong cả hai hình.
:::

Lần lật này cần khoảng 43 kJ/mol [@shainyan2020]. Khi trời lạnh, ít phân tử có được chừng ấy, và các nguyên tử ở nguyên chỗ rất lâu. Vậy bạn chọn được bức ảnh mình muốn bằng cái nhiệt kế. Không có gì nhảy từ bức ảnh này sang bức ảnh kia. Ở khoảng giữa, các vạch rộng dần ra, như trong @fig:flx-two-lines.

Hãy so sánh với benzene. Nó cũng chỉ có một loại hydrogen, nhưng vì một lí do khác: vòng của nó đứng yên, và các phép quay 60° đưa nguyên tử hydrogen này đến chỗ nguyên tử hydrogen khác. Không phép nào của cái ghế đưa một nguyên tử hydrogen dọc trục đến chỗ một nguyên tử chỉ ra ngoài. Vậy một vạch có thể đến từ một *phép*, hoặc từ một *chuyển động*. Phổ đo ở một nhiệt độ không cho bạn biết là cái nào.

::: misconception mis:flx-one-is-wrong (Một trong hai phép đo phải sai)
**Ý nghĩ ấy:** "Ánh sáng hồng ngoại thấy hai loại fluorine, cộng hưởng từ thấy một. Cả hai không thể cùng đúng." Nghe rất có lí, vì một vật không thể vừa là hai vừa là một cùng lúc. **Sự thật:** Hai câu ấy không nói về cùng một khoảng thời gian. Câu thứ nhất nói "trong vòng $10^{-13}$ giây". Câu thứ hai nói "trong vòng $10^{-4}$ giây". Trước khi bảo một phép đo là sai, hãy ghi khoảng thời gian bên cạnh mỗi câu (@sec:flx-shutter). (Chúng tôi không biết nghiên cứu nào đếm xem người ta hay nghĩ như thế đến đâu. Chúng tôi ghi lại vì đây là một chỗ dễ nhầm.)
:::

::: figure fig:flx-error-right {fig=f7-14-error-which-is-right width=1}
Hai người bạn và một cái quạt. Mỗi người có một bức ảnh, và người nào cũng nghĩ rằng người kia sai.
:::

::: figure fig:flx-check-see {fig=f7-14-check-what-does-it-see width=1}
Cho phần tự kiểm tra: ba phân tử, và mỗi phân tử ở lại trong một hình dạng bao lâu.
:::

::: check chk:flx-shutter
1. Hãy nhìn @fig:flx-check-see. Phân tử nào trong ba phân tử là đứng yên đối với các dải hồng ngoại cách nhau 100 cm⁻¹? Phân tử nào là đứng yên đối với hai vạch cộng hưởng từ cách nhau 500 Hz?
2. Một cái quạt có bốn cánh và quay 20 vòng trong một giây. Màn trập phải mở trong bao lâu để được một cái đĩa đều?
3. Nam châm mạnh gấp đôi, và khoảng cách giữa hai vạch, tính bằng Hz, cũng lớn gấp đôi. Muốn thấy một vạch thì các nguyên tử phải nhảy nhanh hơn hay chậm hơn trước?
4. Một người bạn thấy một vạch cho sáu nguyên tử hydrogen của benzene và nói: "Vậy benzene linh động." Sai ở đâu?
:::
