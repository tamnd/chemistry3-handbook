---
title: Nơi một công tắc dừng lại
source: content/P9-photochemistry/09-bonds-that-turn/03-where-a-switch-comes-to-rest.md
source_hash: 01f4b518
translator: agent:vi-2026-12
reviewed_by: ""
---

Chất màu của mắt bạn đi một chiều, rồi các enzym đưa nó về bằng một đường vòng. Những phân tử khác đi đi về về trong cùng một bình, và ánh sáng làm được cả hai việc. Người ta gọi một phân tử như thế là *công tắc ánh sáng*. *Nếu ánh sáng bật nó lên và ánh sáng tắt nó đi, thì nó dừng ở đâu?*

## Một công tắc với hai màu {#sec:ret-switch}

Công tắc được biết đến nhiều nhất là *azobenzene*: hai vòng benzene với một cái cầu gồm hai nguyên tử nitơ. Liên kết N=N là một liên kết đôi, nên nó có một dạng thẳng và một dạng cong, giống như C=C (@def:cpx-cis-trans).

::: figure fig:ret-switch {fig=p9-09-switch-with-two-colours width=1}
Azobenzene, thẳng và cong. Các mũi tên thẳng là ánh sáng và mũi tên lượn sóng là lối đi trong tối. Hai nguyên tử carbon ở hai đầu xa nhất cách nhau 9,0 Å ở dạng thẳng và 5,5 Å ở dạng cong [@merino2012].
:::

Ánh sáng tử ngoại gần, từ 320 đến 350 nm, biến phần lớn các phân tử thẳng thành cong. Ánh sáng xanh lam, từ 400 đến 450 nm, đưa phần lớn chúng trở lại [@merino2012]. Ánh sáng tử ngoại có thể làm hại mắt và da, và đèn phát ra nó thuộc về những người đã được đào tạo trong phòng thí nghiệm. Chất này cũng không thuộc về tay bạn: nó có hại và có thể gây ung thư [@wikipediaazobenzene2026]. Ở đây nó là một hình vẽ.

Dạng cong được gì và mất gì? Dạng thẳng thì phẳng và có năng lượng thấp hơn, khoảng 50 kJ/mol. Dạng cong ngắn hơn trên một phần ba, và có một phía dương mạnh và một phía âm mạnh. Vậy với một liều ánh sáng nhỏ, một phân tử dài và phẳng trở thành một phân tử ngắn và dày. Nếu bạn gắn nó vào một chất dẻo, vào một lớp màng hay vào cái khoá của một protein, sẽ có thứ gì đó chuyển động.

Cả hai chiều đều là sự đồng phân hoá quang. Và mỗi dạng trong hai dạng đều nhận ánh sáng của *cả hai* màu, chỉ là không tốt như nhau.

::: figure fig:ret-spectra {fig=p9-09-spectra-of-both-forms width=1}
Những gì hai dạng của azobenzene nhận: một hình vẽ phác, không phải phép đo. Chiều cao và chỗ gần đúng của bốn ngọn đồi lấy từ một bài tổng quan [@merino2012]: khoảng 25 000 và 400 cho dạng thẳng, 8500 và 1500 cho dạng cong, tính bằng L/(mol cm). Bề rộng và chỗ chính xác là của chúng tôi. Trục đứng đi theo từng hệ số mười.
:::

Hãy tìm hai vạch đứng. Ở 340 nm, dạng thẳng nhận nhiều photon hơn dạng cong rất nhiều. Ở 440 nm thì ngược lại. Không ở đâu một trong hai dạng bằng 0. Mọi rắc rối nằm ở đó.

## Trò kéo co {#sec:ret-tug}

Hãy chiếu ánh sáng một màu vào các phân tử thẳng. Chúng xoay, và những phân tử cong đầu tiên xuất hiện. Những phân tử này cũng nhận ánh sáng, và chúng xoay trở lại. Lúc đầu có ít phân tử cong. Rồi chúng nhiều lên, dòng trở về lớn dần, trong khi dòng đi mỏng dần. Ở một hỗn hợp nào đó hai dòng bằng nhau, và từ đó không còn gì thay đổi mà bạn nhìn thấy được.

::: definition def:ret-photostationary (Trạng thái quang dừng) {concept=photostationary-state lean="none: một định nghĩa, không có gì để chứng minh"}
Một hỗn hợp dưới ánh sáng đều ở trong **trạng thái quang dừng** (*photostationary state*) khi cứ mỗi phân tử được ánh sáng xoay theo một chiều thì trong cùng thời gian ấy có một phân tử khác xoay trở lại. Khi đó các phần giữ nguyên như thế chừng nào ánh sáng còn chiếu.
:::

::: figure fig:ret-streams {fig=p9-09-two-streams-at-rest width=1 interactive=two-streams-at-rest}
Hai dòng giữa hai cái hồ, với những con số đã chọn của màu thứ nhất ở dưới. Bề rộng của một mũi tên là số phân tử xoay trong một giây. Hãy dời phần của dạng cong cho đến khi hai mũi tên rộng bằng nhau. Một mô hình.
:::

Đó là hỗn hợp nào? Bốn con số quyết định.

::: derivation der:ret-mixture (Hỗn hợp lúc dừng) {lean="none: đặt hai tốc độ bằng nhau; một mô hình với các giả thiết của vật lí"}
*Một phân tử nhận gì.* Trong một dung dịch loãng dưới ánh sáng một màu, số photon mà một dạng nhận thì tỉ lệ với nồng độ của nó và với $\varepsilon$ của nó (@def:sol-absorbance). Gọi dạng thẳng là $t$ và dạng cong là $c$.

*Nó làm gì với chúng.* Trong số photon của mình, dạng thẳng dùng phần $\Phi_{t\to c}$ để xoay, và dạng cong dùng phần $\Phi_{c\to t}$.

*Hai tốc độ.* Với một hệ số $q$ cho độ mạnh của đèn, như nhau cho cả hai,
$$ r_{t\to c} = q\,\varepsilon_t\,\Phi_{t\to c}\,[t], \qquad r_{c\to t} = q\,\varepsilon_c\,\Phi_{c\to t}\,[c]. $$

*Lúc dừng, chúng bằng nhau.* Hệ số $q$ biến mất:
$$ \frac{[c]}{[t]} = \frac{\varepsilon_t\,\Phi_{t\to c}}{\varepsilon_c\,\Phi_{c\to t}}. $$

*Viết thành một phần.* Với $x_\mathrm{pss} = [c]/([c]+[t])$,
$$ x_\mathrm{pss} = \frac{\varepsilon_t\,\Phi_{t\to c}}{\varepsilon_t\,\Phi_{t\to c} + \varepsilon_c\,\Phi_{c\to t}}. $$ {#eq:ret-mixture}

*Những gì chúng tôi đã bỏ qua.* Lối trở về trong tối, những phản ứng khác của chất màu, và ánh sáng của một màu thứ hai. Nếu điều thứ nhất không chậm so với ánh sáng, hãy xem @exr:ret-dark-way-back.
:::

Hãy đọc to công thức: *trong mọi lần xoay có thể xảy ra, phần nào đi đến dạng cong?* Lại là cuộc đua của các dòng chảy, lần này giữa hai phân tử. Với mỗi dạng chỉ có một tích là đáng kể, "nó nhận photon thường xuyên đến đâu" nhân với "nó dùng photon ấy thường xuyên đến đâu".

Và hãy nhìn xem cái gì không có trong đó. Độ mạnh của đèn đã biến mất. Một ngọn đèn sáng hơn đưa bạn đến cùng một chỗ, chỉ là sớm hơn.

::: example ex:ret-two-colours (Một công tắc, hai màu)
*Câu hỏi.* Một công tắc tự nghĩ ra có những con số này. Ở 340 nm: $\varepsilon_t = 20\,000$, $\varepsilon_c = 1500$, $\Phi_{t\to c} = 0{,}15$, $\Phi_{c\to t} = 0{,}35$. Ở 440 nm: 400, 1500, 0,25 và 0,50. Nó dừng lại ở đâu?

*Tính.* Ở 340 nm, hai tích là $20\,000 \times 0{,}15 = 3000$ và $1500 \times 0{,}35 = 525$. Vậy $x_\mathrm{pss} = 3000/3525 = 0{,}85$.

Ở 440 nm, chúng là $400 \times 0{,}25 = 100$ và $1500 \times 0{,}50 = 750$. Vậy $x_\mathrm{pss} = 100/850 = 0{,}12$.

*Kiểm tra.* Ở 340 nm dạng thẳng nhận nhiều ánh sáng hơn, và dạng cong thắng trong hỗn hợp. Điều đó đúng, vì *ai nhận ánh sáng thì người ấy rời đi*.

*Điều này có nghĩa là gì.* Công tắc không bao giờ bật hẳn và không bao giờ tắt hẳn. Nó đi từ 12 đến 85 phần trăm rồi trở lại.
:::

Các công tắc có thật cũng làm như thế. Một bài tổng quan liệt kê những phân tử có một phần azobenzene. Một trong số đó có 89 phần trăm dạng cong trong ánh sáng 350 nm, và với ánh sáng trên 400 nm vẫn còn 54 phần trăm cong. Một phân tử khác lên đến 78 phần trăm và trở về 37 [@merino2012].

Bây giờ bạn trả lời được câu hỏi mà bạn đã viết ra trước mục đầu tiên. Sau một ngày trong ánh sáng một màu, bạn tìm thấy một hỗn hợp, và màu đặt ra hỗn hợp ấy. Câu trả lời là *C*.

## Bao lâu, và mạnh đến đâu? {#sec:ret-how-long}

::: figure fig:ret-time {fig=p9-09-mixture-against-time width=1}
Phần của dạng cong theo thời gian cho công tắc tự nghĩ ra ở 340 nm, đi từ cả hai đầu. Nét liền: một ngọn đèn. Nét đứt: một ngọn đèn mạnh bằng một nửa. Cả bốn đường đều kết thúc ở 0,85. Một mô hình; đơn vị thời gian là thời gian để ngọn đèn thứ nhất đưa công tắc đến gần chỗ dừng hơn e lần.
:::

Hỗn hợp đến gần chỗ của mình như một tách trà nguội dần về nhiệt độ của căn phòng: lúc đầu nhanh, rồi chậm hơn. Hằng số tốc độ của sự tiến gần này là *tổng* của cả hai lối, $q\,(\varepsilon_t\Phi_{t\to c} + \varepsilon_c\Phi_{c\to t})$. Vậy một lối trở về mạnh không làm công tắc chậm đi. Nó làm công tắc dừng sớm hơn.

Đây là chỗ mà một quy tắc của nhiệt động lực học cám dỗ chúng ta. Một hỗn hợp giữ nguyên, với hai chiều nhanh như nhau: đó chẳng phải là một cân bằng sao?

::: figure fig:ret-standstill {fig=p9-09-equilibrium-or-standstill width=1}
Một cân bằng và một sự đứng yên trong ánh sáng. Cả hai trông đều yên tĩnh, và chúng không giống nhau.
:::

Không. Một cân bằng không cần tiếp tế. Nó giữ nguyên khi bạn đóng hộp lại và về nhà, và chỉ năng lượng của hai dạng đặt ra hỗn hợp của nó. Xét theo năng lượng, azobenzene trong tối gần như không có dạng cong: với 50 kJ/mol giữa hai dạng, đó là khoảng hai phân tử trong một tỉ. Trong ánh sáng, đó là 85 phần trăm của công tắc của chúng ta. Ánh sáng giữ nó ở trên cao, như một cái máy bơm giữ nước trong một đài phun. Hãy tắt máy bơm, và tất cả chảy về.

Vì thế một trạng thái quang dừng phải trả giá. Lúc nào cũng có photon được nhận, có phân tử xoay qua xoay lại, và có hơi ấm đi ra.

::: check chk:ret-compute (Tính hỗn hợp)
@fig:ret-check-compute cho bốn con số của một công tắc tự nghĩ ra khác.

1. Tính $x_\mathrm{pss}$.
2. Đèn được làm mạnh gấp mười lần. Bây giờ $x_\mathrm{pss}$ là bao nhiêu?
3. Bạn phải nâng phần của dạng cong lên mà không có màu khác. Bạn muốn thay đổi con số nào trong bốn con số, và theo chiều nào?
4. Đèn tắt. Sau một tuần bạn tìm thấy gì?
:::

::: figure fig:ret-check-compute {fig=p9-09-check-compute-the-mixture width=1}
Cho @chk:ret-compute. Cả hai dạng dưới ánh sáng một màu. Các con số tự nghĩ ra.
:::
