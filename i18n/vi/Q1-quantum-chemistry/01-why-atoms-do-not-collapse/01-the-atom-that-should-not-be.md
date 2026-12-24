---
title: Nguyên tử đáng lẽ không thể có
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/01-the-atom-that-should-not-be.md
source_hash: 4acfbc1e
translator: agent:vi-2026-12
reviewed_by: ""
---

P1 đã kể chuyện này trong năm câu (@sec:lin-a-picture-with-a-hole). Điện tích chạy vòng tròn thì phát ra ánh sáng, ánh sáng mang năng lượng đi, và electron rơi vào hạt nhân. Ở đây ta muốn nhiều hơn một câu chuyện. Ta muốn biết thời gian.

## Một hành tinh phát sáng {#sec:col-planet-that-shines}

Hãy lấy bức tranh đơn giản nhất, một electron chạy trên một vòng tròn quanh một proton. Mặt Trăng cũng chạy quanh Trái Đất như thế, và nó không rơi xuống. Vậy cớ gì electron lại rơi?

Mặt Trăng không mang điện. Còn một điện tích mà bị lắc thì phát ra sóng. Trong ăng-ten của đài phát thanh, rất nhiều electron dao động qua lại, và sóng từ đó đi đến tận gian bếp nhà bạn. Một điện tích chạy vòng tròn, nếu nhìn từ bên cạnh, cũng là đang dao động qua lại. Vậy nó là một cái ăng-ten nhỏ, mà phát sóng thì tốn năng lượng. Năng lượng ấy lấy từ đâu? Chỉ có một nguồn duy nhất: electron phải tiến lại gần hạt nhân hơn (@fig:col-planet-that-sends-light).

::: figure fig:col-planet-that-sends-light {fig=q1-01-planet-that-sends-light width=1}
Nguyên tử vẽ như một hệ hành tinh. Nhìn từ bên cạnh, điện tích dao động lên xuống như dòng điện trong ăng-ten. Sóng mang năng lượng đi, và vòng tròn co lại. Khoảng cách giữa các vòng được vẽ to hơn thật rất nhiều.
:::

Có thể bạn sẽ cãi rằng electron chạy nhanh hơn thì phải có *nhiều* năng lượng chuyển động hơn. Đúng vậy. Nhưng khi vào gần hạt nhân, năng lượng của lực hút lại giảm nhiều gấp đôi phần tăng ấy. Trên vòng tròn, chính lực hút giữ cho electron khỏi bay đi, và điều đó quy định tốc độ của nó:
$$ \frac{m_\mathrm{e}v^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}, \qquad \text{nên} \qquad \tfrac12 m_\mathrm{e}v^2 = \frac{1}{2}\cdot\frac{e^2}{4\pi\varepsilon_0 r}. $$
Năng lượng chuyển động lớn bằng một nửa năng lượng của lực hút, và trái dấu. Cộng hai thứ lại thì còn:
$$ E = -\frac{1}{2}\cdot\frac{e^2}{4\pi\varepsilon_0 r}. $$ {#eq:col-circle-energy}

Trong tập này, ta gặp cụm $e^2/(4\pi\varepsilon_0)$ ở gần như mọi trang. Nó bằng 1440 eV pm, một con số đáng nhớ. Tại $r$ = 52,9 pm, tổng là $-1440/(2 \times 52{,}9) = -13{,}6$ eV. Ở nửa khoảng cách ấy, tổng là $-27{,}2$ eV. Electron đã mất 13,6 eV, dù nó chạy nhanh hơn.

## Rơi mất bao lâu? {#sec:col-how-long}

Định luật về ánh sáng của một điện tích bị lắc có từ trước khi người ta tìm ra electron. Nó cho biết mỗi giây có bao nhiêu năng lượng bay đi:
$$ P = \frac{2}{3}\cdot\frac{e^2}{4\pi\varepsilon_0}\cdot\frac{a^2}{c^3}. $$ {#eq:col-shaken-charge}
Ở đây $a$ là gia tốc. Ta dùng luôn định luật này mà không chứng minh. Nó đúng với ăng-ten, và đúng với những vòng lớn trong đó người ta cho electron chạy để tạo tia X. Với cú rơi của ta, chỉ cần nhớ một điều: công suất tỉ lệ với *bình phương* của gia tốc.

::: derivation der:col-fall-time (Thời gian rơi) {lean="none: đạo hàm của một luỹ thừa, và một định luật vật lí lấy từ bên ngoài"}
Viết $K$ thay cho $e^2/(4\pi\varepsilon_0)$. Gia tốc trên vòng tròn là $a = K/(m_\mathrm{e}r^2)$.

Năng lượng @eq:col-circle-energy là $E = -K/(2r)$. Khi $r$ thay đổi theo thời gian, quy tắc dây chuyền của F1 cho
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = \frac{K}{2r^2}\,\frac{\mathrm{d}r}{\mathrm{d}t}. $$
Vế này phải bằng $-P$, vì electron mất bao nhiêu thì ánh sáng mang đi bấy nhiêu:
$$ \frac{K}{2r^2}\,\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{2}{3}\cdot\frac{K}{c^3}\cdot\frac{K^2}{m_\mathrm{e}^2r^4}. $$
Chia cho $K$, rồi dồn các luỹ thừa của $r$ về một vế:
$$ r^2\,\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{4}{3}\,\frac{K^2}{m_\mathrm{e}^2c^3} = -\frac43\,r_\mathrm{e}^2\,c, \qquad r_\mathrm{e} = \frac{K}{m_\mathrm{e}c^2}. $$
Vế phải không đổi. Vế trái là một phần ba độ dốc của $r^3$. Vậy *lập phương* của khoảng cách giảm đều, như nước chảy ra từ một cái vòi mở nguyên một mức:
$$ r^3 = r_0^3 - 4\,r_\mathrm{e}^2\,c\,t. $$ {#eq:col-cube-falls}
Cú rơi kết thúc khi $r = 0$:
$$ T = \frac{r_0^3}{4\,r_\mathrm{e}^2\,c}. $$ {#eq:col-fall-time}
:::

Độ dài $r_\mathrm{e}$ là một cụm gộp lại cho tiện, bằng 2,82 fm. Trong nguyên tử hydrogen không có gì mang kích thước này, và bạn cứ coi nó là một con số.

::: example ex:col-fall-time (Mười sáu phần triệu của một phần triệu giây)
Một electron xuất phát ở 52,9 pm. Nó sống được bao lâu, và chạy được bao nhiêu vòng?

*Thời gian.* $r_0^3 = \qty{1.48e-31}{m^3}$, còn $4r_\mathrm{e}^2c = 4 \times (\qty{2.82e-15}{m})^2 \times \qty{3.00e8}{m/s} = \qty{9.52e-21}{m^3/s}$. Vậy $T = \qty{1.56e-11}{s}$.

*Vòng đầu tiên.* Tốc độ trên vòng này là $v = \sqrt{K/(m_\mathrm{e}r)} = \qty{2.19e6}{m/s}$. Một vòng dài $2\pi \times \qty{52.9}{pm} = \qty{332}{pm}$. Vậy chạy một vòng mất $\qty{1.52e-16}{s}$.

*Số vòng.* Nếu vòng nào cũng như vòng đầu thì có $1{,}56 \times 10^{-11}/(1{,}52 \times 10^{-16})$, tức 100 000 vòng. Nhưng càng xuống, electron chạy càng nhanh. Nếu cộng lại bằng một tích phân, bạn được đúng gấp đôi, 200 000 vòng.
:::

Hai trăm nghìn vòng nghe như một cuộc đời dài. Với electron, đó là sự hao hụt chậm và đều: lúc đầu, mỗi vòng chỉ làm khoảng cách bớt đi chừng 0,17 fm. Với chúng ta thì chẳng là gì. Trong suốt thời gian của cả cú rơi, chính ánh sáng cũng không đi được quá 5 mm.

::: figure fig:col-spiral {fig=q1-01-spiral-in-200000-turns width=0.85}
Khoảng cách của electron đang rơi theo thời gian, tính từ @eq:col-cube-falls. Trong nửa đầu của đời mình, nó chỉ mất một phần năm khoảng cách. Đoạn cuối thì dốc đứng.
:::

::: figure fig:col-fall-frames {fig=q1-01-fall-frame-by-frame width=1 interactive=fall-frame-by-frame}
Cú rơi chia thành từng khung hình. Hãy kéo đồng hồ, rồi đọc khoảng cách, thời gian chạy một vòng và bước sóng ánh sáng phát ra lúc ấy. Cả cú rơi xong trong 15,6 ps.
:::

Công thức có $r^3$, nên xuất phát gần hơn thì tệ hơn nhiều. Electron trong cùng ở một hạt nhân có điện tích $Z$ xuất phát gần hơn $Z$ lần, và lực hút cũng mạnh hơn $Z$ lần. Gộp lại được hệ số $Z^4$ (@exr:col-inner-electron). Với sắt, $Z$ = 26, thời gian là $\qty{3.4e-17}{s}$. Đó là những con số ghi dưới các vật trong @fig:col-opening.

## Những màu không ai thấy {#sec:col-colours-that-nobody-sees}

Chỉ dựa vào thời gian thì ta có thể bị lừa. Biết đâu định luật sai một chút, và cú rơi kéo dài cả năm? Vậy hãy nhìn vào ánh sáng. Màu của một ăng-ten là số lần dao động trong một giây. Electron trên vòng tròn dao động một lần mỗi vòng. Càng xuống, nó chạy vòng càng nhanh. Vậy ánh sáng phải đi qua mọi màu, không bỏ màu nào, từ đỏ đến tím rồi đi tiếp. Electron xuất phát từ xa thì qua màu đỏ ở 313 pm và qua màu tím ở 225 pm.

Một cái đèn chứa hydrogen không hề làm như thế. Nó cho vài vạch sắc nét, và giữa các vạch là bóng tối (@fig:col-colours). Còn hydrogen để yên trên giá thì không phát ra ánh sáng nào.

::: figure fig:col-colours {fig=q1-01-colours-that-should-smear width=1}
Ánh sáng mà một electron đang rơi đáng lẽ phải phát ra trên quãng từ 330 đến 220 pm, và ánh sáng mà đèn hydrogen thật sự phát ra. Bốn vạch là vạch đo được.
:::

Vậy bức tranh này không phải chỉ sai chút ít. Nó hỏng ở ba chỗ cùng một lúc: nguyên tử thì bền, ánh sáng của nó có vạch, và mọi nguyên tử của nó giống hệt nhau. Điểm cuối cùng dễ bị bỏ sót. Hành tinh chạy ở khoảng cách nào cũng được. Các định luật hấp dẫn không hề nói Trái Đất phải cách Mặt Trời bao xa. Nếu nguyên tử là những mặt trời nhỏ có hành tinh, thì không có hai nguyên tử hydrogen nào cùng kích thước.

::: figure fig:col-what-works {fig=q1-01-what-the-old-laws-get-right width=1}
Bức tranh hành tinh nói đúng điều gì, và nói sai điều gì.
:::

## Còn thiếu một thứ {#sec:col-something-is-missing}

Định luật nào sai? Lực hút giữa các điện tích đã được thử bằng vô số cách, và ánh sáng của ăng-ten cũng vậy. Chỗ yếu là một câu mà không ai viết ra, vì nó có vẻ quá tự nhiên: *lúc nào electron cũng ở một chỗ xác định, và nó chạy theo một đường đi.*

Còn một gợi ý thứ hai, đến từ đơn vị. Giả sử bạn biết điện tích và khối lượng của electron, và muốn ghép chúng thành một độ dài. Chỉ có cụm $K$ và khối lượng thì không làm được. Lấy năng lượng nhân độ dài rồi ghép với khối lượng, thử kiểu gì cũng không ra một độ dài. Nhờ thêm tốc độ ánh sáng thì được $r_\mathrm{e}$, mà nó nhỏ hơn nguyên tử hai mươi nghìn lần. Vậy còn thiếu một hằng số. Nó phải mang theo một đơn vị mới, và độ dài ghép được phải vừa cỡ một nguyên tử.

Bạn đã biết hằng số này từ P1. Đó là hằng số Planck, hằng số cho mỗi electron một sóng.

::: check chk:the-atom-that-should-not-be
1. Electron rơi từ 52,9 pm xuống 26,5 pm. Năng lượng chuyển động của nó tăng hay giảm? Còn tổng @eq:col-circle-energy?
2. Đi hết bao nhiêu phần đời mình thì electron mất một nửa khoảng cách? Hãy dùng @eq:col-cube-falls.
3. @fig:col-check-which-law có ba lập luận về việc vì sao nguyên tử bền. Một lập luận sai. Đó là lập luận nào, và sai ở đâu?
4. Một người bạn nói electron chạy nhanh đến mức không thể rơi. Bạn trả lời thế nào?
:::

::: figure fig:col-check-which-law {fig=q1-01-check-which-law-fails width=1}
Dùng cho câu 3 của phần tự kiểm tra. Ba người giải thích vì sao nguyên tử bền.
:::

Electron chạy theo một đường đi thì không thể tồn tại lâu. Vậy thật ra electron làm gì, và việc ấy tốn bao nhiêu?
