---
title: Hai phản ứng, một điện thế
source: content/P7-electrochemistry/12-rust-and-its-map/01-two-reactions-one-voltage.md
source_hash: ce762cbf
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc kẹp giấy bằng thép nằm trong cốc nước muối. Không ai nối dây vào nó. Nó có điện thế nào?

Định luật Nernst có vẻ trả lời được ngay. Sắt và ion của sắt có một thế, và bạn tính được. Nhưng trong nước còn có oxygen, và oxygen với nước có thế riêng. Hai giá trị ấy cách nhau hơn một vôn. Một miếng kim loại chỉ có thể có một điện thế. Nó lấy giá trị nào?

## Một miếng, hai luồng qua lại {#sec:pou-two-traffics}

Nó không lấy giá trị nào cả. Hãy coi mặt ngoài của chiếc kẹp là một biên giới có hai luồng qua lại. Ion sắt đi ra nước và để electron lại. Oxygen đến kim loại và mang electron đi. Hai luồng không liên quan gì đến nhau, chỉ có điều chúng dùng chung electron của kim loại.

Bây giờ giả sử sắt nhường nhanh hơn oxygen nhận. Khi ấy electron dồn lại, và điện thế của kim loại giảm. Từ Chương 7 bạn biết việc ấy dẫn đến đâu: điện thế thấp hơn làm mọi sự nhường chậm lại và mọi sự nhận nhanh lên. Giả sử ngược lại thì kim loại cạn dần electron, điện thế của nó tăng, và sự nhường nhanh lên. Trong cả hai trường hợp, điện thế đi tới điểm mà hai luồng bằng nhau. Nó dừng ở đó.

Việc này mất bao lâu? Mặt ngoài của kim loại giữ vài chục micrôculông trên một xentimét vuông cho mỗi vôn (Chương 4). Một dòng vài micrôampe mang đủ số ấy trong vài giây. Vì thế một chiếc kẹp mới tìm được điện thế của mình rất nhanh, và sau đó chỉ còn nhích chậm, trong lúc nước và mặt kim loại thay đổi.

::: definition def:pou-mixed-potential (Thế hỗn hợp) {lean="none: một định nghĩa"}
**Thế hỗn hợp** của một kim loại là điện thế mà ở đó dòng điện của mọi phản ứng trên mặt nó cộng lại bằng không, dù không phản ứng nào trong số đó đang nghỉ.
:::

::: figure fig:pou-three-views-nail {fig=p7-12-three-views-nail width=1}
Một chiếc đinh trong nước muối, qua ba cách nhìn. Thứ bạn thấy là nước nâu sau một ngày. Các hạt làm hai việc cùng lúc: ion sắt ra đi, và oxygen lấy những electron chúng để lại. Các kí hiệu là hai dòng điện bằng nhau về độ lớn và ngược dấu. Hình vẽ, không phải kết quả đo.
:::

Hãy so với một sợi dây bạc trong dung dịch ion bạc. Ở đó, lúc nghỉ, hai luồng cũng bằng nhau. Nhưng chúng là hai chiều của *một* phản ứng, nên rốt cuộc không có gì đổi. Trên chiếc kẹp, hai chiều thuộc về hai phản ứng *khác nhau*. Tổng các dòng điện bằng không, vậy mà sắt vẫn mất đi từ giờ này sang giờ khác.

Bạn đã gặp điều này ở Chương 8. Bức tường của tế bào cho natri vào và kali ra. Dòng điện tổng cộng bằng không, điện áp giữ nguyên, thế nhưng ion nào cũng cứ đi, và phải có một cái bơm đưa chúng về. Không có cái bơm nào đưa sắt về.

::: figure fig:pou-like-the-nerve {fig=p7-12-like-the-nerve width=1}
Trạng thái nghỉ, một bức tường và một chiếc đinh đang gỉ. Cả ba có điện áp giữ nguyên và không có dòng điện tổng cộng. Chỉ ở trường hợp đầu mới không có gì bị dùng hết.
:::

## Hai đường cắt nhau ở đâu {#sec:pou-where-lines-cross}

Để tìm thế hỗn hợp, ta cần dòng điện của mỗi luồng ở mỗi điện thế. Chương 7 đã có các đường ấy: ở xa trạng thái nghỉ, dòng điện của một điện cực lớn gấp mười cho mỗi 118 mV, nếu bước chậm có một electron đi qua và ngọn đồi cân. Trên giấy có trục logarit cho dòng điện, đó là một đường thẳng.

::: figure fig:pou-two-lines-cross {fig=p7-12-two-lines-cross width=1}
Độ lớn của hai dòng điện trên một miếng sắt. Đường nét liền là sắt đang tan. Đường nét đứt là oxygen đang lấy electron, lên tới cái trần do nước đứng yên đặt ra. Ở chỗ hai đường cắt nhau, nhường và nhận bằng nhau. Cả hai đường do chúng tôi đặt ra, với độ dốc như trong Chương 7. Chỉ cái trần là được tính, cho 1 mm nước đứng yên.
:::

Hãy đọc @fig:pou-two-lines-cross từ giao điểm. Đi sang phải, tới điện thế cao hơn: sắt nhường nhiều hơn oxygen nhận, nên electron dồn lại và đẩy bạn về. Đi sang trái: sắt nhường ít hơn, electron thiếu, và bạn leo lên. Giao điểm tự giữ lấy mình, như viên bi trong cái bát. Không ai chọn nó. Nó không có trong bảng thế chuẩn nào, vì nó phụ thuộc vào nước, vào việc khuấy và vào bề mặt.

::: derivation der:pou-corrosion-current (Dòng điện của gỉ từ hai đường) {lean="none: hai đường rút ra từ thực nghiệm là tiền đề, và điều suy ra là giao điểm của chúng"}
Ta cho hai phản ứng dùng chung một miếng kim loại. Ta tìm điện thế mà ở đó chúng cân bằng nhau, và dòng điện của mỗi phản ứng.

*Bước 1. Hai đường.* Gọi $A_1$ là điện thế mà ở đó kim loại đứng một mình cho mật độ dòng điện $j^\ast = 1$ µA/cm², và $b_1$ là số vôn cho một lần nhân mười. Với bên nhận ta viết $A_2$ và $b_2$, và đường của nó đi xuống khi $E$ tăng:
$$ E = A_1 + b_1 \lg\frac{j_1}{j^\ast}, \qquad E = A_2 - b_2 \lg\frac{j_2}{j^\ast}. $$

*Bước 2. Một kim loại.* Kim loại dẫn điện tốt, nên cả hai phản ứng cảm thấy cùng một $E$. Ta giả sử hai phản ứng có cùng diện tích. Không có điện tích nào dồn lại, nên $j_1 = j_2 = j_\mathrm{corr}$.

*Bước 3. Cho chúng bằng nhau.*
$$ \lg\frac{j_\mathrm{corr}}{j^\ast} = \frac{A_2 - A_1}{b_1 + b_2}. $$ {#eq:pou-crossing}

*Bước 4. Khi bên nhận đã chạm trần.* Nếu nước không mang tới nhiều hơn $j_\mathrm{lim}$ thì đường thứ hai nằm ngang, và khi ấy
$$ j_\mathrm{corr} = j_\mathrm{lim}, \qquad E = A_1 + b_1 \lg\frac{j_\mathrm{lim}}{j^\ast}. $$ {#eq:pou-on-the-ceiling}
:::

Mật độ dòng điện này có tên là [dòng ăn mòn]{.idx} (tiếng Anh: *corrosion current*), và chỉ số dưới nói điều đó.

::: example ex:pou-where-they-cross (Chiếc đinh trong nước đứng yên)
Thứ sắt do chúng tôi đặt ra trong @fig:pou-two-lines-cross cho 1 µA/cm² ở −0,610 V, và gấp mười lần cho mỗi 0,118 V. Dưới 1 mm nước đứng yên, bên trên là không khí, nó đi mất nhanh đến đâu?

*Cái trần.* Trong Tập P2 ta đã thấy có $\qty{5.6e-7}{mol/(m^2 s)}$ oxygen đi qua một lớp như thế (@est:cor-how-fast). Mỗi phân tử lấy bốn electron:
$$ j_\mathrm{lim} = 4 \times \qty{96485}{} \times \qty{5.60}{}\times10^{-7} = \qty{0.216}{A/m^2}, \quad\text{hay}\quad \qty{21.6}{}\ \text{µA/cm}^2. $$

*Điện thế.* $E = -0{,}610 + 0{,}118 \lg 21{,}6 = -0{,}610 + 0{,}157 = \qty{-0.453}{V}$.

*Ở đó oxygen có chạm trần không?* Đường của nó cần thấp hơn 0,2 V mới chạm trần, và ta đang ở dưới mức ấy 0,6 V. Vậy là có.

*Phần mất.* Đây chính là dòng điện đã làm mất \qty{0.25}{mm} trong một năm ở Tập P2. Ta sẽ quay lại bước này trong @sec:pou-current-to-thickness.
:::

::: figure fig:pou-find-the-crossing {fig=p7-12-find-the-crossing width=1 interactive=find-the-crossing}
Giao điểm dời chỗ khi bạn đổi oxygen hoặc đổi sắt. Trên giấy: một nửa oxygen, và thứ sắt cho dòng gấp mười ở mỗi điện thế. Trên trang mạng bạn kéo được cả hai. Hãy để ý trong hai thay đổi ấy, cái nào làm đổi dòng điện, và cái nào chỉ làm đổi điện thế. Các đường do chúng tôi đặt ra.
:::

Hãy thử cả hai con trượt, hoặc đọc hai ví dụ trên giấy. Nhiều oxygen hơn dời giao điểm lên trên *và* sang phải, tới điện thế cao hơn và phần mất lớn hơn. Sắt háo hức hơn chỉ dời nó sang trái, tới điện thế thấp hơn. Dòng điện giữ nguyên, vì nước định nó. Thoạt đầu điều này thật lạ. Dưới nước đứng yên, thép kém hơn không gỉ nhanh hơn. Trong @sec:pou-oxygen-sets-the-pace ta sẽ xem điều này đúng đến đâu.

## Dòng điện mà không máy đo nào thấy {#sec:pou-no-meter}

Trên chiếc đinh, mỗi electron sắt để lại đều được oxygen lấy đi, có khi chỉ cách đó một milimét. Bạn có thể cắt kim loại ở đâu để đặt máy đo vào?

::: figure fig:pou-no-wire-no-meter {fig=p7-12-no-wire-no-meter width=1}
Bên trái, một pin có hai kim loại và một sợi dây: electron nào cũng đi qua máy đo. Bên phải, một chiếc đinh: electron đi từ chỗ này sang chỗ kia bên trong kim loại, và không sợi dây nào mang dòng điện của gỉ. Hình phác.
:::

Từ bên trong thì không làm được. Nhưng bạn có thể đẩy từ bên ngoài và xem chiếc đinh chống lại ra sao. Nối đinh với một nguồn điện và một miếng kim loại thứ ba, rồi lấy một dòng điện nhỏ. Nếu đinh có luồng qua lại lớn của riêng nó, một cú đẩy nhỏ hầu như không dời được điện thế. Nếu luồng của nó nhỏ, chính cú đẩy ấy dời điện thế đi xa. Vậy *độ cứng* của điện thế cho biết dòng điện ẩn.

Với những cú đẩy nhỏ, điều này có dạng đơn giản. Khi cả hai đường có độ dốc 118 mV, hai hàm mũ chính là hai hàm của @fig:pou-two-lines-cross, và ở gần giao điểm dòng điện từ bên ngoài là
$$ j \approx j_\mathrm{corr}\,\frac{F}{RT}\,(E - E_\mathrm{corr}). $$ {#eq:pou-small-push}
Đây là công thức mà Chương 7 có cho một cặp đang nghỉ. Dòng trao đổi đã nhường chỗ cho dòng ăn mòn. Còn khi bên nhận đã chạm trần thì chỉ sắt trả lời, và hệ số nhỏ đi một nửa.

Những người ở sông Mississippi làm theo cách khác. Họ đẩy bằng những dòng điện ngày càng lớn, đầu tiên theo chiều này rồi theo chiều kia, và tìm chỗ gãy của đường cong. Một công thức cho hai chỗ gãy đưa ra dòng điện ẩn [@schwerdtfeger1971]. Ta dùng số liệu của họ trong @lab:pou-pipe-in-the-soil. @fig:pou-opening-two-pipes cho thấy cách ấy tốt đến đâu: không hoàn hảo, nhưng vẫn đủ để phân biệt đất tốt với đất xấu mà không cần cái xẻng.

::: example ex:pou-ten-millivolts (Mười milivôn nói lên tốc độ)
Bạn đẩy một chiếc đinh ra khỏi điện thế của nó 10 mV, và có 0,80 µA chạy trên mỗi xentimét vuông. Nước mang oxygen tới, nên chỉ sắt trả lời. Dòng điện ẩn lớn bao nhiêu?

*Một nửa hệ số.* $\frac{F}{2RT} = 38{,}92/2 = 19{,}5$ cho mỗi vôn.
$$ j_\mathrm{corr} \approx \frac{\qty{0.80}{}}{\qty{19.5}{} \times \qty{0.010}{}} = \qty{4.1}{}\ \text{µA/cm}^2. $$

*Nếu cả hai đường cùng trả lời* thì kết quả là một nửa của số này, 2,1 µA/cm². Vậy bạn phải biết ai định nhịp rồi mới tin con số, và một sai số gấp đôi là ước đoán hợp lí cho phương pháp này.
:::

::: figure fig:pou-check-which-crossing {fig=p7-12-check-which-crossing width=0.8}
Cho câu hỏi thứ nhất dưới đây. Điểm đặc là giao điểm trong nước hở. Bốn vòng tròn là các câu trả lời.
:::

::: check chk:two-reactions-one-voltage
1. Oxygen trong nước giảm còn một nửa. Giao điểm đi tới vòng tròn nào của @fig:pou-check-which-crossing?
2. Điện thế của một chiếc kẹp không nhúc nhích suốt một ngày. Một người bạn nói rằng chiếc kẹp đang nghỉ và không gỉ. Sai ở đâu?
3. Thế hỗn hợp của sắt ra sao nếu bạn khuấy nước? Còn phần mất thì sao?
4. Bạn lấy hết oxygen ra khỏi nước trung tính. Bây giờ ai có thể lấy electron? Hãy nhìn lại giọt nước trong Tập P2.
:::

Vậy một chiếc đinh đang gỉ có một điện thế và hai dòng điện, và giao điểm cho biết cả hai. Nhưng các đường trong mục này là do chúng tôi đặt ra. Rốt cuộc sắt có thể nhường electron ở đâu? Để biết điều đó ta không cần tốc độ nào, chỉ cần định luật Nernst, và một trục mới: pH.
