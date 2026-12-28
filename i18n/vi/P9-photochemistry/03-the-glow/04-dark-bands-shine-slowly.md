---
title: Dải yếu phát sáng chậm
source: content/P9-photochemistry/03-the-glow/04-dark-bands-shine-slowly.md
source_hash: e0230b52
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cái bình đứng trong ánh sáng. Mỗi xentimét khối của chúng chứa cùng một số phân tử chất màu. Bình thứ nhất tối đến mức bạn không nhìn xuyên qua được. Bình thứ hai thì nhạt, như nước trà loãng. Bây giờ tất cả các phân tử bị kích thích cùng một lúc. Bình nào cho ánh sáng của mình đi sớm hơn?

Đó là bình tối, nếu cả hai chất màu đều phát sáng được. Một phân tử nhận ánh sáng một cách háu ăn thì trả lại nhanh. Trong mục này bạn sẽ thấy vì sao, rồi bạn sẽ tính một khoảng thời gian vài nanô giây từ diện tích dưới một đường cong. Không cần đồng hồ nào.

## Cùng một cánh cửa cho cả hai chiều {#sec:glo-same-door}

Khi một phân tử nhận một photon, đám mây của nó phải đung đưa cùng nhịp với ánh sáng. Nó làm được việc này tốt đến đâu thì có một con số cho biết, đó là [[transition-dipole|moment lưỡng cực chuyển mức]] của hai trạng thái (@def:jmp-transition-dipole). Đó là một tính chất của *cặp* trạng thái, và nó không có chiều trong thời gian. Lên hay xuống cũng là một con số ấy.

::: figure fig:glo-same-door {fig=p9-03-same-door-both-ways width=1}
Một cánh cửa giữa hai căn phòng. Cánh cửa rộng cho nhiều người vào, và nó làm căn phòng vơi đi nhanh. Cánh cửa hẹp thì không làm được cả hai. Cánh cửa là moment lưỡng cực chuyển mức, và hai căn phòng là hai trạng thái.
:::

Vậy một cánh cửa rộng có hai tác dụng. Nhìn từ dưới, nó có nghĩa là hấp thụ mạnh. Nhìn từ trên, nó có nghĩa là chờ ngắn. Nếu bạn đã đo điều thứ nhất, bạn biết điều thứ hai.

Có một điểm khác nhau giữa hai phía. Khi đi lên, phân tử cần ánh sáng từ bên ngoài. Khi đi xuống, nó không cần, và ở đó màu sắc giúp thêm: tốc độ lớn lên theo luỹ thừa ba của số sóng (@sec:jmp-cube). Einstein tìm ra mối liên hệ này năm 1917, trước khi có ai tính được một moment lưỡng cực chuyển mức (@der:wlt-einstein).

::: derivation der:glo-area-to-rate (Từ một diện tích đến một tốc độ) {lean="none: hai công thức của P5 chia cho nhau"}
**Ta muốn gì.** Hằng số tốc độ $k_\mathrm{f}$ của sự phát sáng, từ sự hấp thụ của cùng hai trạng thái ấy.

**Bước 1. Hai công thức cũ.** Với một bước nhảy ở số sóng $\tilde\nu$ có moment lưỡng cực chuyển mức $\mu$, P5 đã cho tốc độ đi xuống và diện tích của vạch đi lên. Với $\tilde\nu$ tính bằng cm⁻¹ và $\mu$ tính bằng debye (@eq:jmp-handy và @eq:jmp-area):
$$ k_\mathrm{f} = \qty{3.136e-7}{}\,\mu^2\,\tilde\nu^3 , \qquad \text{diện tích của } \sigma = \qty{4.162e-19}{}\,\mu^2\,\tilde\nu . $$

**Bước 2. Chia.** Moment lưỡng cực mất đi, và nó phải thế, vì nó là cánh cửa mà ta chỉ muốn hai căn phòng:
$$ k_\mathrm{f} = \qty{7.535e11}{}\;\tilde\nu^2 \times \text{diện tích của } \sigma . $$

**Bước 3. Đơn vị của nhà hoá học.** Cái bóng $\sigma$ của một phân tử là $3{,}82\times10^{-21}\,\varepsilon$ (@eq:wlt-shadow). Vậy
$$ k_\mathrm{f} = \qty{2.88e-9}{}\;\tilde\nu^2 \int \varepsilon\,\mathrm{d}\tilde\nu . $$ {#eq:glo-one-line}

**Bước 4. Từ một vạch đến một dải.** Một chất màu có một dải rộng đi lên và một dải rộng khác đi xuống. Khi đi lên, mỗi mẩu của dải được tính với $\varepsilon/\tilde\nu$ của riêng nó, vì đó là phần thuộc về cánh cửa. Khi đi xuống, mỗi mẩu của sự phát sáng được tính với $\tilde\nu^3$, và người ta cần đúng loại trung bình. Trong một chất lỏng, ánh sáng đi chậm hơn trong khoảng không, và tốc độ lớn lên theo bình phương của chiết suất $n$. Gộp lại:
$$ k_\mathrm{f} \approx \qty{2.88e-9}{}\; n^2\, \langle\tilde\nu_\mathrm{f}^{-3}\rangle^{-1} \int \frac{\varepsilon}{\tilde\nu}\,\mathrm{d}\tilde\nu . $$ {#eq:glo-strong-is-quick}

**Kiểm tra.** Với một vạch hẹp ở một chỗ, và $n = 1$, trung bình là $\tilde\nu^3$ và tích phân là $\frac{1}{\tilde\nu}\int\varepsilon\,\mathrm{d}\tilde\nu$. Như thế ta được lại bước 3.
:::

Phương trình ở cuối đã được S. J. Strickler và Robert Berg in ra năm 1962, với chính con số ấy, $2{,}880\times10^{-9}$ [@stricklerberg1962]. (Chúng tôi đã đọc phần tóm tắt của bài báo, không phải cả bài.) Các bước 1 đến 3 là của chúng tôi, từ P5. Việc phải lấy trung bình trên sự phát sáng theo đúng cách này, và hệ số $n^2$, chúng tôi lấy từ họ.

Đừng sợ các dấu ngoặc nhọn. $\langle\tilde\nu_\mathrm{f}^{-3}\rangle^{-1}$ gần bằng luỹ thừa ba của số sóng ở giữa sự phát sáng. Với protein màu lục của chúng ta, trung bình chính xác là $6{,}80\times10^{12}$ cm⁻³. Luỹ thừa ba của $10^7/528$ là chính con số ấy, và 528 nm nằm ở giữa sự phát sáng của nó.

## Một diện tích trở thành một thời gian {#sec:glo-area}

::: figure fig:glo-area {fig=p9-03-area-under-a-band width=1 interactive=area-under-a-band}
Đường vào của protein màu lục, với $\varepsilon/\tilde\nu$ hướng lên và số sóng hướng sang phải. Diện tích tô màu là tích phân của @eq:glo-strong-is-quick. Đường cong là một phổ kích thích [@fpbasespectra2026], đặt bằng 55 900 L/(mol cm) ở đỉnh [@fpbaseegfp2026]. Trên trang web, bạn dời mép của diện tích.
:::

::: example ex:glo-area-to-rate (Protein màu lục, không cần đồng hồ)
*Câu hỏi.* EGFP nhận ánh sáng với $\varepsilon = 55\,900$ L/(mol cm) ở chỗ tốt nhất. Một phân tử kích thích sẽ chờ bao lâu, nếu ánh sáng là lối ra duy nhất của nó?

*Đoán trước đã.* Dải này mạnh, mà mạnh nghĩa là nhanh. Vài nanô giây.

*Diện tích.* Từ 350 nm đến cuối dải, chương trình cộng được 7890 L/(mol cm).

*Thay số.* Với $n = 1{,}33$ cho nước:
$$ k_\mathrm{f} = \qty{2.88e-9}{} \times \qty{1.33}{}^2 \times \qty{6.80e12}{} \times \qty{7890}{} = \qty{2.7e8}{}\ \mathrm{s^{-1}} . $$

*Thời gian.* $\tau_\mathrm{n} = 1/k_\mathrm{f} = 3{,}7$ ns. Đây là *thời gian sống tự nhiên*, thời gian khi không có lối ra nào khác.

*Bây giờ với một đồng hồ.* FPbase có hiệu suất 0,60 và thời gian sống 2,6 ns. Từ đó $k_\mathrm{f} = \Phi_\mathrm{f}/\tau = 0{,}60/(2{,}6\times10^{-9}) = 2{,}3\times10^{8}\ \mathrm{s^{-1}}$.

*Nhìn lại.* Hai con số khác nhau 18 phần trăm. Một con số đến từ việc một dung dịch tối đến đâu, con số kia đến từ các ánh chớp và các số đếm. Không có đồng hồ nào ở gần con số thứ nhất.
:::

Bạn thậm chí có thể nhẩm trong đầu. Hãy thay diện tích bằng một cái hộp: độ cao ở đỉnh, nhân với bề rộng ở nửa độ cao, chia cho chỗ của đỉnh. Với EGFP, các điểm ở nửa độ cao nằm tại 452 và 504 nm, nên bề rộng là 2280 cm⁻¹. Cái hộp là $55\,900 \times 2280/20\,450 = 6230$ L/(mol cm), và nó cho $2{,}2\times10^{8}\ \mathrm{s^{-1}}$. Cho cái nhìn đầu tiên thì thế là đủ tốt.

::: figure fig:glo-strong-quick {fig=p9-03-strong-is-quick width=1}
Ba protein. Sang phải là hằng số tốc độ từ hiệu suất và thời gian sống, lên trên là hằng số từ diện tích. Các dấu chấm ứng với mép diện tích ở 350 nm. Các vạch dọc cho thấy những mép hợp lí khác sẽ cho gì. Trên đường thẳng, hai số bằng nhau. Các đường mảnh cách đó một hệ số 1,5.
:::

## Tin nó đến đâu {#sec:glo-trust}

@fig:glo-strong-quick có ba protein. Với mép ở 350 nm, cả ba dấu chấm gần đường thẳng hơn một hệ số 1,5. Protein màu vàng nằm ngay trên đường, protein màu lục ở trên nó, và protein màu xanh lam ở dưới. Với mép ở 410 nm, protein màu xanh lam sẽ tụt xuống 1,4, và như thế là xa hơn nữa. Vì sao chúng không tốt hơn?

*Cái mép.* Một dải kết thúc ở đâu? Ở phía đỏ thì dễ, vì ở đó đường cong đi xuống đến hết. Ở phía xanh lam, dải tiếp theo bắt đầu trước khi dải thứ nhất kết thúc. Phải có người kẻ một đường. @fig:glo-band-end cho thấy lựa chọn ấy gây ra điều gì.

::: figure fig:glo-band-end {fig=p9-03-where-does-the-band-end width=1}
Hằng số tốc độ cho bốn cách chọn mép xanh lam. Bên dưới: đường vào của protein màu lục với bốn mép. Giữa 350 và 420 nm, kết quả giảm từ 2,7 xuống 2,3 × 10⁸ s⁻¹.
:::

*Đường cong.* Chúng tôi đã dùng một phổ kích thích thay cho một đường hấp thụ. Theo hai quy tắc của Mục 3 thì chúng khớp nhau. Nếu quy tắc Vavilov bị phá đi một chút thì chúng không khớp.

*Con số trên trục.* Độ cao $\varepsilon$ đếm tất cả các phân tử trong bình. Nếu một số cái thùng chứa một chất màu bị hỏng, độ cao thật còn lớn hơn. Chiết suất bên trong một protein không phải là chiết suất của nước. Với 1,40 thay cho 1,33, cả ba tốc độ tăng 11 phần trăm.

*Tấm gương.* Hệ thức này đòi hai thung lũng giống nhau. Với quinine, hay với protein của con sứa, có một thứ lớn dời chỗ giữa lúc đi vào và lúc đi ra, và bạn không nên tin nó.

Các tác giả cũng nói thế: hệ thức đúng cho những dải *được phép mạnh*, và kém đúng hơn cho những dải yếu [@stricklerberg1962]. Với một dải yếu, ánh sáng thường vào bằng cửa sau, nhờ một sự rung mượn độ mạnh từ một trạng thái khác, và khi ấy hình ảnh đơn giản về một cánh cửa không còn dùng được.

Dù vậy, hãy xem nó làm được gì trên một khoảng rộng. Với cùng một bề rộng và ở cùng một chỗ, một dải 50 L/(mol cm) ứng với một lần chờ cỡ micrô giây, và một dải 50 000 ứng với một lần chờ cỡ nanô giây. Không sai số nào của đồng hồ và không cái mép nào che được một hệ số một nghìn.

*Trong một dòng:* bóng tối trong bình là sự vội vã trong phân tử.

::: figure fig:glo-check-pale {fig=p9-03-check-pale-or-dark width=1}
Cho @chk:glo-pale-or-dark. Sự hấp thụ của hai chất tự nghĩ ra, trên một thang luỹ thừa của mười.
:::

::: check chk:glo-pale-or-dark
1. Trong hai chất ở @fig:glo-check-pale, chất nào cho photon của mình đi sớm hơn? Sớm hơn mấy lần?
2. Chất tối có thời gian sống tự nhiên 4 ns. Chất nhạt sẽ chờ bao lâu nếu ánh sáng là lối ra duy nhất của nó?
3. Thật ra một phân tử kích thích của chất nhạt sống 12 ns. Phần nào của các phân tử của nó phát sáng? Hãy nói trong một câu vì sao các dải yếu thường thuộc về những chất không sáng.
:::
