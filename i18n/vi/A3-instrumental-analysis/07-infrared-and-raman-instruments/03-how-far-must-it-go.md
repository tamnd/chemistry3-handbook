---
title: "title: Phải đi xa đến đâu?"
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/03-how-far-must-it-go.md
source_hash: 44c7c113
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy tính đặt câu hỏi của mình cho hết số sóng này đến số sóng khác. Nó có thể hỏi 2100, rồi 2100,001, và cứ thế thấy những thứ mịn hơn mãi không? Hỏi thì được. Nhưng cái tổng có thể không có gì để trả lời. Bạn thấy được mịn đến đâu không do máy tính quyết định. Đường ray mà tấm gương chạy trên đó quyết định điều ấy.

## Câu trả lời cho phần dự đoán {#sec:ift-path-and-detail}

Hai vạch cách nhau $\qty{1}{cm^-1}$. Trong một xentimét hiệu đường đi, vạch này có 2100 sóng, vạch kia có 2101. Dừng lại sau 0,2 cm thì sóng thứ hai mới vượt trước một phần năm vòng. Hai sóng vẫn gần như đúng nhịp. Không có gì trong bản ghi cho bạn biết rằng có hai sóng. Sau 0,5 cm chúng ngược nhau lần đầu, và tổng đã lịm đi. Nhưng một vạch rộng duy nhất cũng lịm đi như thế. Sau 1 cm tổng lại dâng lên, và điều này thì không một vạch đơn nào làm được.

::: figure fig:ift-further {fig=a3-07-further-is-finer width=1}
Vẫn hai vạch ấy, sau bốn hiệu đường đi khác nhau. Các đường nét đứt cho biết hai vạch đứng ở đâu.
:::

Vậy lựa chọn thứ hai đúng: khoảng 1 cm. Cây đàn ghi-ta đã nói trước rồi.

::: law law:ift-path-and-detail (Quãng đường và độ mịn) {lean="none: một quy tắc kinh nghiệm; gần đến mức nào là đủ gần thì do thoả thuận"}
Chi tiết mịn nhất mà một giao thoa kế cho thấy được vào khoảng một chia cho hiệu đường đi dài nhất:

$$\Delta\tilde\nu \approx \frac{1}{\delta_\mathrm{max}}.$$ {#eq:ift-path-and-detail}
:::

Có chữ "khoảng" là vì một lí do. Cái hõm giữa hai ngọn đồi phải sâu đến đâu thì bạn mới nói là "hai"? Mỗi người trả lời một khác, và các nhà sản xuất máy cũng vậy. Nhưng không ai đi được từ 1 xuống 0,1 nhờ một máy tính tốt hơn.

::: example ex:ift-one-centimetre (Tấm gương đi bao xa?)
*Câu hỏi.* Gương phải đi bao xa để tách hai vạch cách nhau $\qty{1}{cm^-1}$? Còn với $\qty{4}{cm^-1}$, một mức hay chọn cho chất rắn?

*Hiệu đường đi trước.* $1/1 = \qty{1}{cm}$, và $1/4 = \qty{0.25}{cm}$.

*Rồi đến gương.* Nó đi một nửa của quãng này: 0,5 cm, và 0,125 cm. Quãng sau chỉ hơn một milimét một chút.

*Nhìn lại.* Với $\qty{0.001}{cm^-1}$ thì hiệu đường đi là 10 m, và những máy như vậy có bán [@wikipediaftir2026]. Chúng không nhỏ.
:::

Có phải lúc nào bạn cũng muốn đi quãng dài nhất không? Không. Các dải của một chất rắn hay một chất lỏng rộng 10 hoặc $\qty{20}{cm^-1}$. Sóng của chúng đã lịm đi sau một milimét hiệu đường đi, và từ đó trở đi đầu dò chỉ còn viết ra nhiễu. Ai cứ đi tiếp thì gom thêm nhiễu, và trả cho nó bằng thời gian.

## Tia laser làm thước {#sec:ift-laser-ruler}

Bây giờ đến một nỗi lo. Mọi điều trên chỉ dùng được nếu ở mỗi lúc bạn biết gương đang ở đâu, chính xác đến một phần nhỏ của micrômét. Một đường ray có vạch chia milimét thì không đủ. Có thứ gì vừa mịn, vừa đều đến thế?

Có, đó là ánh sáng. Máy cho ánh sáng đỏ của một laser nhỏ đi qua chính các gương ấy. Ánh sáng này chỉ có một màu, nên nó viết một sóng (@law:ift-one-colour), và mỗi đỉnh của sóng ấy nói: hiệu đường đi vừa tăng thêm một bước sóng. Đầu dò kia đọc một số ở mỗi vạch như thế [@wikipediaftir2026].

::: remark rem:ift-closed-laser (Tia laser và mắt bạn)
Ánh sáng của tia laser trong một máy như vậy có thể làm mù mắt trong khoảnh khắc; máy đóng kín, và một công tắc tắt ánh sáng khi có người mở máy ra. Một tia laser mạnh làm hại mắt nhanh hơn một cái chớp mắt, và với ánh sáng không nhìn thấy thì có khi bạn còn không hay biết [@wikipedialasersafety2026]. Trong chương này, các tia laser chỉ có trong lời văn và hình vẽ.
:::

::: figure fig:ift-laser-ruler {fig=a3-07-laser-as-a-ruler width=1}
Tia laser viết một sóng nhanh ở phía dưới. Cứ đến một đỉnh của nó, máy lại đọc ánh sáng hồng ngoại ở phía trên.
:::

::: example ex:ift-laser-ruler (Có bao nhiêu vạch trong một xentimét?)
*Câu hỏi.* Ánh sáng đỏ có bước sóng 632,99 nm. Có bao nhiêu vạch trong 1 cm hiệu đường đi, và bao nhiêu vạch khi gương đi 1 cm?

*Đếm sóng.* $\qty{1}{cm}$ là $\qty{10000000}{nm}$, và $10\,000\,000/632{,}99 = 15\,798$ cho mỗi xentimét hiệu đường đi.

*Gương.* Nó đi 1 cm trong khi hiệu đường đi tăng 2 cm: 31 596 vạch.

*Để làm gì?* Một sóng cần ít nhất hai số đọc trong mỗi vòng, nếu không sẽ bị nhầm với một sóng khác (@law:fou-half-the-rate). Mỗi vạch đọc một số thì đọc được tới $15\,798/2 = \qty{7899}{cm^-1}$. Các liên kết kết thúc ở gần 4000, vậy còn dư nhiều chỗ.
:::

Ở đây có một món quà. Thang đo của phổ bây giờ dựa vào bước sóng của một tia laser, và bước sóng ấy ngày nào cũng như ngày nào. Ở một máy đo phổ có cách tử, thang đo dựa vào ốc vít và ổ trục.

## Những cái chân từ đâu ra {#sec:ift-feet}

Đến cuối đường ray, gương dừng lại, và bản ghi dừng theo. Nếu lúc ấy một sóng còn đang mạnh thì nó bị cắt như bằng dao. Máy tính không biết là có ai đã cắt. Nó phải giải thích một sóng đang có rồi bỗng nhiên không còn, và nó giải thích bằng một vạch có những gợn sóng nhỏ ở chân.

::: figure fig:ift-cut {fig=a3-07-cut-off-too-soon width=1}
Bên trái, một sóng bị cắt ngang, và vạch của nó. Bên phải, vẫn sóng ấy, nhưng được làm cho lịm dần trước khi hết.
:::

Cái chân sâu nhất xuống dưới mặt đất một đoạn bằng 22 phần trăm độ cao của vạch. Có người sẽ tưởng đó là một vạch nhỏ, hay là ánh sáng âm. Cách chữa là cho bản ghi lịm dần trước khi hết: nhân các số đọc với một số giảm từ 1 xuống 0. Khi ấy các chân chỉ còn cao 5 phần trăm. Nhưng hãy nhìn bề rộng. Vạch đã rộng gấp rưỡi. Ở đây không có gì cho không (@sec:fou-feet kể nhiều hơn).

## Không khí giữa các gương {#sec:ift-air}

Trong Chương 1, ta hỏi mỗi máy: *nó nói gì khi không có mẫu?* Vậy hãy lấy mẫu ra. Còn lại là ngọn đèn, nhìn qua không khí trong hộp.

::: figure fig:ift-air {fig=a3-07-air-in-the-beam width=1}
Chùm sáng trống. Các độ cao là một mô hình. Vị trí của các khoảng trống thì biết được từ phép đo [@shimanouchi1972].
:::

Carbon dioxide lấy đi ánh sáng ở 667 và $\qty{2349}{cm^-1}$, còn hơi nước lấy đi ở gần 1595 và ở giữa 3650 và 3760. Ngày nào trong năm những thứ này cũng có mặt trên đường đi của chùm sáng. Máy xử lí chúng bằng phép chia: đầu tiên một bản ghi không có mẫu, rồi một bản ghi có mẫu, và lấy phổ thứ hai chia cho phổ thứ nhất. Nếu không khí ở cả hai lần như nhau thì nó mất đi.

*Nếu.* Trong lúc đặt mẫu vào, bạn thở ra nước và carbon dioxide. Khi ấy bản ghi thứ hai có cả hai chất nhiều hơn bản ghi thứ nhất, và phổ cho thấy một dải nhỏ ở gần 2349 là của bạn. (@sec:ifr-air cho xem một dấu vết như thế trông ra sao trong một phổ đã làm xong.) Vì vậy hộp được đóng kín, hoặc có một dòng khí khô không chứa carbon dioxide thổi qua, và thỉnh thoảng người ta đo lại chùm sáng trống.

## Tất cả cùng một lúc {#sec:ift-all-at-once}

Mà bày ra cả công phu này để làm gì? Một cách tử cho bạn phổ ngay lập tức. Không ai phải nhân với cộng.

Hãy nghĩ đến thời gian. Giả sử bạn có 256 chỗ trong phổ và có một phút. Với một cái khe, mỗi chỗ được một phần tư giây, còn suốt phần còn lại của phút ấy, ánh sáng của nó rơi vào miếng kim loại cạnh khe và làm miếng ấy nóng lên. Với tấm gương, chỗ nào cũng ở trên đầu dò trọn cả phút.

::: figure fig:ift-all-at-once {fig=a3-07-all-at-once-wins width=1}
Vẫn ba vạch ấy, cùng thời gian, cùng nhiễu của đầu dò. Bên trái dùng khe, bên phải dùng gương chạy. Số liệu do tính toán, với nhiễu lấy từ một chương trình gieo số ngẫu nhiên.
:::

Nếu nhiễu là của đầu dò và có sáng hay không có sáng thì nhiễu vẫn thế, thì thời gian dài gấp $M$ lần cho lợi gấp căn bậc hai của $M$. Đo $M$ chỗ cùng một lúc thì nhiều nhất được lợi

$$G = \sqrt{M}.$$ {#eq:ift-gain}

Trong sách giáo khoa, điều này gọi là lợi thế Fellgett, theo tên Peter Fellgett.

*Nhiều nhất.* Máy đơn giản của @fig:ift-beam-splits không đạt tới mức ấy. Có hai thứ lấy đi một phần. Một nửa ánh sáng về lại ngọn đèn, nên sóng của mỗi màu chỉ cao bằng một nửa mức có thể có. Và một cosin không phải lúc nào cũng ở đỉnh. Gần chỗ nó bằng 0, một số đọc gần như không nói gì về màu này, và ta mất thêm một thừa số $\sqrt 2$. Gộp lại:

$$G_\mathrm{simple} = \sqrt{M}\cdot\frac{1}{2}\cdot\frac{1}{\sqrt 2} = \sqrt{\frac{M}{8}}.$$ {#eq:ift-gain-simple}

Với 256 chỗ của @fig:ift-all-at-once, con số này là 5,7, và đó là điều bạn thấy trong hình.

::: example ex:ift-nine-hundred (Từ 4000 đến 400 thì được lợi bao nhiêu?)
*Câu hỏi.* Một phổ đi từ 4000 đến $\qty{400}{cm^-1}$, mỗi bước 4. Gương tốt hơn khe bao nhiêu lần, trong cùng thời gian và với cùng đầu dò?

*Đếm số chỗ.* $(4000 - 400)/4 = 900$.

*Nhiều nhất* là $\sqrt{900} = 30$ lần. *Ở máy đơn giản* là $\sqrt{900/8} = 10{,}6$ lần.

*Tính ra thời gian.* Một cái khe phải đo lâu gấp $10{,}6^2 = 112$ lần mới có hình như thế. Việc gương làm trong một phút thì khe làm gần hai giờ.
:::

Có phải lúc nào cũng thế không? Không, và đây là một câu hay để hỏi người bán hàng. Phần lợi có được là nhờ thứ nhiễu vẫn còn đó khi không có chút ánh sáng nào. Hơi ấm yếu ớt của vùng hồng ngoại là một trường hợp như vậy. Với ánh sáng nhìn thấy thì khác. Ở đó đầu dò tốt đến mức nhiễu là nhiễu của chính ánh sáng, tức cơn mưa photon của Chương 2. Khi ấy mọi màu cùng đến thì mang theo mọi thứ nhiễu của chúng, và nhiễu trải ra khắp phổ. Chúng tôi đã thử trong mô hình: với loại nhiễu này, máy gương đơn giản chỉ tốt bằng một nửa cái khe, nếu ánh sáng của ngọn đèn trải đều mọi chỗ. (Nếu chỉ có vài vạch hẹp trên một nền tối thì ngược lại. Nhiễu của chúng trải ra mọi chỗ, còn các vạch thì không, và vạch cao nhất có thể được lợi.) Vì thế không ai dựng máy đo phổ cho ánh sáng nhìn thấy theo cách này nếu không có lí do đặc biệt.

## Một giọt trên viên kim cương {#sec:ift-diamond}

Còn một điều phải nói về mẫu. Phần lớn chất rắn và nhiều chất lỏng quá tối đối với ánh sáng hồng ngoại. Một lớp nước dày bằng tờ giấy, ở vài chỗ của phổ, gần như không cho gì đi qua. Ngày trước người ta ép những viên mỏng hay những tấm phim mỏng. Ngày nay ở giữa máy thường có một tinh thể nhỏ, và người ta đặt lên đó một giọt hay một mẩu vụn.

::: figure fig:ift-diamond {fig=a3-07-drop-on-a-diamond width=1}
Ánh sáng quay lại ở mặt trên của tinh thể. Nhưng nó vươn ra ngoài một chút, vào trong giọt. Bên phải, ánh sáng yếu dần ở đó ra sao. Không vẽ theo tỉ lệ.
:::

Ánh sáng ở lại trong viên kim cương và bị hắt lại ở mặt trên, giống như khi ở dưới bể bơi nhìn lên, bạn thấy mặt nước như một tấm gương. Thế nhưng nó không quay lại đúng ngay tại mặt ấy. Nó vươn vào trong giọt, khoảng 0,5 đến 2 µm, và ở đầu dò sẽ thiếu mất phần mà giọt ấy lấy đi [@wikipediaatr2026]. Lớp mẫu lúc nào cũng đủ mỏng, vì chính ánh sáng làm cho nó mỏng.

Từ đó có hai hệ quả, và bạn sẽ gặp cả hai. Với ánh sáng 10 µm, chúng tôi tính được độ sâu 2,0 µm, còn với 3,3 µm thì chỉ 0,7. Vậy trong một phổ như thế, các dải ở gần 3000 thấp hơn so với trong phổ đo qua một tấm phim mỏng, và đó là do lí do này chứ không phải do mẫu. Còn bản thân viên kim cương lấy ánh sáng ở giữa 1900 và $\qty{2600}{cm^-1}$ [@wikipediaatr2026]. Một chút nhiễu ở đó không phải là tin tức gì.

::: figure fig:ift-check-far {fig=a3-07-check-how-far width=1}
Ba máy và hiệu đường đi dài nhất của chúng.
:::

::: check chk:ift-far
Hãy nhìn @fig:ift-check-far.

1. Chi tiết mịn nhất mà mỗi máy cho thấy là bao nhiêu?
2. Một chất dẻo có những dải rộng khoảng $\qty{20}{cm^-1}$. Máy nào là đủ?
3. Hai vạch của một chất khí cách nhau $\qty{0.3}{cm^-1}$. Máy nào tách được chúng?
4. Gương của C đi bao xa, và trên quãng ấy tia laser đỏ cho bao nhiêu vạch?
5. Có người nói: "Vậy lúc nào tôi cũng lấy máy C." Bạn trả lời thế nào?
:::
