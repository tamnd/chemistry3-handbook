---
title: Đám mây
source: content/P1-general-chemistry-the-structure-of-matter/06-an-electron-is-not-a-planet/03-the-cloud.md
source_hash: b62db73c
translator: agent:vi-2026-12
reviewed_by: ""
---

Electron trong nguyên tử không có đường đi. Nhưng người ta vẫn tìm thấy nó được, và lần nào cũng thấy nó ở một chỗ. Trong mục này, ta gom những chỗ ấy lại.

## Mười nghìn chấm {#sec:orb-ten-thousand-dots}

Hãy lấy một nguyên tử hydrogen ở mức thấp nhất và hỏi nó một câu: electron của bạn đang ở đâu? Bạn nhận được một câu trả lời, một chấm. Đừng hỏi lại chính nguyên tử ấy, vì câu hỏi đã làm nó xáo động rồi. Hãy lấy một nguyên tử mới và hỏi đúng câu ấy. Làm như thế với 10 000 nguyên tử giống hệt nhau. Sau đó vẽ mọi chấm vào một hình, với hạt nhân của mọi nguyên tử đặt trùng vào một điểm.

Đây là một thí nghiệm trên giấy. Chưa có ai làm nó theo cách đơn giản như vậy, và các chấm của @fig:orb-dots-make-a-cloud là do máy tính vẽ. Máy gieo chúng ngẫu nhiên, theo đúng xác suất mà lí thuyết cho.

::: figure fig:orb-dots-make-a-cloud {fig=p1-06-dots-make-a-cloud width=1}
Vị trí của electron trong 1, 10, 100 và 10 000 nguyên tử hydrogen, nhìn từ phía trước. **Hình mô phỏng.** Mỗi khung rộng 460 pm, và dấu ở giữa là hạt nhân, vẽ to hơn thật rất nhiều.
:::

Bạn đã gặp chuyện này ở thí nghiệm hai khe. Một chấm gần như không nói gì. Mười chấm trông như tình cờ. Sau 10 000 chấm thì có một đám mây, tròn, dày ở giữa và thưa ở ngoài, và 10 000 nguyên tử tiếp theo sẽ cho đúng đám mây ấy. Quy tắc không nằm trong một chấm riêng lẻ. Nó nằm trong đám đông.

Giữa hai chấm thì có gì xảy ra? Câu hỏi nghe vô hại, và nó không có câu trả lời. Không có chuyển động nào từ chấm 1 đến chấm 2, vì mỗi chấm thuộc về một nguyên tử khác. Vậy đừng bao giờ nối các chấm bằng một đường. Một đường sẽ là đường đi, mà đường đi thì ta đã bỏ rồi.

## Sóng và bình phương của nó {#sec:orb-the-wave-and-its-square}

Cái gì tạo ra các xác suất ấy? Lại là một sóng. Trong cái hộp của @sec:orb-only-some-waves-fit, sóng bị buộc ở hai bức tường. Trong nguyên tử không có tường. Lực hút của hạt nhân giữ sóng lại, và ra xa thì sóng tắt dần đến không còn gì. Độ cao của nó tại mỗi chỗ là một con số có dấu, viết là $\psi$ và đọc là "psi". Quy tắc cho biết $\psi$ tại mọi chỗ quanh hạt nhân gọi là **hàm sóng**. Năm 1926, Erwin Schrödinger tìm ra phương trình của nó.

Còn từ một sóng thì làm sao đi đến một chấm? Ít lâu sau, Max Born đưa ra câu trả lời. Ông lấy lại một ý mà Einstein đã dùng cho ánh sáng. Ở chỗ sóng ánh sáng mạnh thì có nhiều photon, và "mạnh" được đo bằng bình phương của độ cao. Vậy hãy để bình phương của $\psi$ là xác suất tìm thấy electron [@born1954, p. 262].

::: definition def:orb-density (Mật độ electron) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Mật độ electron** tại một chỗ là $\psi^2$. Nó là xác suất tìm thấy electron trong một mẩu không gian nhỏ ở chỗ ấy, chia cho thể tích của mẩu không gian đó.
:::

Bình phương thì không bao giờ âm, và xác suất cũng phải như thế. Mật độ là xác suất *tính trên mỗi mẩu không gian*, như giá tiền tính trên mỗi kilôgam. Muốn có chính xác suất, hãy nhân với thể tích của mẩu. Với mức thấp nhất của hydrogen, lí thuyết cho
<!-- chb:allow U002 the unit of the wave function has the power -3/2, and the registry of symbols takes whole powers -->
$$ \psi^2 = \frac{1}{\pi a_0^3}\, \mathrm{e}^{-2r/a_0}. $$ {#eq:orb-one-s}

Ở đây $r$ là khoảng cách đến hạt nhân, còn $a_0 = \const[3]{a_0}$, tức 53 pm, là bán kính vòng tròn thứ nhất của Bohr (@sec:lin-a-picture-with-a-hole). Luỹ thừa của $\mathrm{e}$ nói rằng cứ ra xa thêm một nấc như nhau thì mật độ lại chia cho cùng một hệ số. Với mỗi nấc 53 pm, hệ số ấy là $\mathrm{e}^2 = 7{,}4$. Chỉ khoảng cách là đáng kể, hướng nào cũng như nhau, nên đám mây tròn.

::: example ex:orb-small-cube (Mỗi chiều mười picômét)
Một khối lập phương nhỏ, cạnh 10 pm, nằm cách hạt nhân một khoảng $a_0$. Electron có mặt trong đó thường xuyên đến đâu? Mật độ ở đó là
<!-- chb:allow U002 the unit of the wave function has the power -3/2, and the registry of symbols takes whole powers -->
$$ \psi^2 = \frac{\mathrm{e}^{-2}}{\pi \times \const[4]{a_0}^3} = \qty{2.91e-7}{pm^{-3}}. $$
Khối lập phương có thể tích $\qty{1000}{pm^3}$. Vậy xác suất là $2{,}9\times10^{-4}$. Trong 10 000 chấm, bạn sẽ thấy chừng ba chấm nằm trong khối. Đặt cũng khối ấy quanh hạt nhân thì bạn sẽ thấy chừng 18 chấm. Số này chưa đến 7,4 lần, vì ngay bên trong khối mật độ đã giảm rồi.
:::

@fig:orb-density-as-shade cắt một lát mỏng từ đám mây và vẽ mật độ dọc theo một đường thẳng qua hạt nhân. Các chấm và đường cong nói cùng một điều. Đường cong cao ở đâu thì chấm dày ở đó.

::: figure fig:orb-density-as-shade {fig=p1-06-density-as-shade width=0.85}
Ở trên là các chấm từ một lát dày 16 pm. **Hình mô phỏng.** Ở dưới là mật độ $\psi^2$ dọc theo đường kẻ đen. Điểm cao nhất nằm ở hạt nhân.
:::

## Quy tắc cho các chấm {#sec:orb-the-rule-for-the-dots}

Hàm sóng của một electron trong nguyên tử gọi là **orbital**. Trong tiếng Anh, từ này nghe gần giống "orbit", nghĩa là quỹ đạo, và đó là một cái bẫy. Quỹ đạo là một đường để vật chạy theo. Orbital không phải là đường, và không có gì chạy dọc theo nó. Nó cũng không phải một cái hộp để electron ngồi trong, và không phải con đường có hai lề. *Orbital không phải là một chỗ. Nó là quy tắc cho các chấm.*

Hãy phân biệt ba từ. Orbital là $\psi$, là sóng. Mật độ là $\psi^2$, là xác suất tính trên mỗi mẩu không gian. Đám mây là hình vẽ của mật độ, bằng chấm hoặc bằng độ đậm nhạt.

Có phải đám mây nghĩa là electron loang ra như sương mù? Mỗi lần tìm thấy nó, người ta thấy nó nguyên vẹn, với toàn bộ khối lượng và toàn bộ điện tích trong một chấm. Chưa ai từng bắt được một phần tư electron. Nhưng một nguyên tử bên cạnh, nếu đến gần đủ lâu, thì chịu lực đẩy và lực hút của mọi chấm gộp lại. Với nó, điện tích trải ra đúng như đám mây. Bạn sẽ dùng điều này trong Chương 9, khi hai đám mây gặp nhau.

Còn một điều nữa về đám mây của một mức: nó không thay đổi theo thời gian. Hỏi các nguyên tử hôm nay hay một nghìn năm nữa, bức tranh vẫn thế. Trong @sec:lin-a-picture-with-a-hole, electron trên vòng tròn đáng lẽ phải phát ánh sáng rồi rơi vào, như mọi điện tích chạy vòng tròn. Trong đám mây không có gì chạy vòng tròn. Không có đường đi nào để mà co lại.

::: check chk:the-cloud
1. Có người nối mười chấm của khung thứ hai trong @fig:orb-dots-make-a-cloud bằng một đường và gọi đó là đường đi của electron. Sai ở đâu?
2. Tại một chỗ, $\psi$ bằng $-0{,}002$, còn tại chỗ khác nó bằng $+0{,}002$, cùng đơn vị. Ở chỗ nào người ta gặp electron thường xuyên hơn?
3. Từ hạt nhân ra đến khoảng cách 106 pm, mật độ giảm đi bao nhiêu lần?
4. Hãy đặt các từ sau vào đúng chỗ trống: orbital, mật độ, đám mây. "... là một sóng. Bình phương của nó là .... Hình vẽ của bình phương này là ...."
:::
