---
title: Vạch bốn mươi lăm độ
source: content/P7-electrochemistry/11-listening-to-an-electrode/03-the-line-at-forty-five-degrees.md
source_hash: 34216cb6
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ đầu đến giờ, mỗi khi một electron muốn bước qua thì chất phản ứng đã có sẵn ở đó. Nhưng hạt nào đã phản ứng thì không còn nữa, và hạt tiếp theo phải đến từ trong chất lỏng. Hạt ấy không có chân và không có bản đồ. Nó đi loạng choạng, và việc ấy mất thời gian (Chương 9). Một sóng cảm thấy gì ở chuyện này?

## Một vùng vơi chạy theo {#sec:imp-hollow}

Hãy cho điện thế đu đưa lên xuống. Trong một nửa dao động, kim loại dùng bớt dạng khử, và trong nửa kia, nó trả lại. Vậy nồng độ ở kim loại cũng đu đưa. Dao động ấy lan vào chất lỏng, nhưng không đi được xa. Vùng vơi chưa kịp đi khỏi thì một ngọn đồi đã đến sau và lấp đầy nó.

::: figure fig:imp-a-hollow-that-follows {fig=p7-11-a-hollow-that-follows width=1}
Nồng độ gần kim loại đu đưa thế nào, ở tám thời điểm của một sóng. Trái: 100 Hz. Phải: 1 Hz, với cùng một sóng dòng điện 0,2 mA/cm². Sóng chậm vươn xa gấp mười và đu đưa cao gấp mười. Tính với $D = 7\times10^{-10}$ m²/s; thang đứng ở hai bên như nhau.
:::

Nó đi được bao xa? Trong thời gian $t$, việc tự đi đi được chừng $\sqrt{Dt}$. Thời gian mà một sóng để cho là khoảng $1/\omega$. Phép tính chính xác cho độ sâu
$$ \ell = \sqrt{\frac{2D}{\omega}}, $$ {#eq:imp-depth}
và cách kim loại một đoạn $\ell$, dao động đã giảm còn 37 phần trăm. Với $D = 7\times10^{-10}$ m²/s, đó là 1,5 µm ở 100 Hz, 15 µm ở 1 Hz và 150 µm ở 0,01 Hz. Chậm hơn một trăm lần nghĩa là xa hơn mười lần. Lại là căn bậc hai.

## Một câu trả lời muộn một phần tám vòng {#sec:imp-why-forty-five}

::: law law:imp-slow-walk (Việc tự đi trả lời thế nào) {lean="none: một nghiệm của định luật Fick thứ hai cho một sóng, thử lại bằng cách thay vào"}
Khi cả hai chất phản ứng tự đi đến một kim loại phẳng qua một chất lỏng đứng yên đủ sâu, việc tự đi thêm vào tổng trở
$$ Z_\mathrm{w} = \sigma_\mathrm{w}\,\frac{1-\mathrm{i}}{\sqrt\omega}, \qquad \sigma_\mathrm{w} = \frac{RT}{F^2\sqrt2}\left(\frac{1}{c_\text{ox}\sqrt{D_\text{ox}}} + \frac{1}{c_\text{red}\sqrt{D_\text{red}}}\right). $$ {#eq:imp-warburg}
*Đúng khi* sóng nhỏ, có một electron, và chừng nào $\ell$ còn nhỏ hơn nhiều so với độ sâu của chất lỏng đứng yên.
:::

Nó gọi là [tổng trở Warburg]{.idx}, theo tên Emil Warburg, người đã viết về nó năm 1899 [@warburg1899]. Trên đồ thị, hai phần của nó bằng nhau ở mọi tần số. Vậy nó là một vạch thẳng nghiêng 45°, và sóng càng chậm thì nằm càng xa.

Vì sao đúng 45°? Điện trở trả lời không chậm chút nào, và lớp chậm một phần tư vòng. Việc tự đi đứng ở giữa, chậm *một phần tám* vòng. Đó không phải là tình cờ.

::: derivation der:imp-why-an-eighth (Một nửa của một phần tư vòng) {lean="none: định luật Fick thứ hai cho một mũi tên đang quay"}
*Sóng ở kim loại.* Gọi dòng điện là $j_1\mathrm{e}^{\mathrm{i}\omega t}$. Ta tìm một dao động của nồng độ tắt dần khi đi vào chất lỏng:
$$ \Delta c(x,t) = c_1\,\mathrm{e}^{-kx}\,\mathrm{e}^{\mathrm{i}\omega t}. $$

*Quy tắc của việc tự đi.* Định luật Fick thứ hai nói rằng thay đổi theo thời gian bằng $D$ lần độ cong. Độ dốc theo thời gian đem đến thừa số $\mathrm{i}\omega$, và độ cong đem đến $k^2$. Vậy
$$ \mathrm{i}\omega = Dk^2, \qquad k = \sqrt{\mathrm{i}}\,\sqrt{\omega/D}. $$

*Căn bậc hai của một phần tư vòng.* Mũi tên nào nhân với chính nó thì cho $\mathrm{i}$? Các góc cộng lại, nên nó phải có một nửa góc, 45°. Nó là $\sqrt{\mathrm{i}} = (1+\mathrm{i})/\sqrt2$, và $k = (1+\mathrm{i})/\ell$ với độ sâu của @eq:imp-depth.

*Dòng hạt.* Ở kim loại, dòng chất phản ứng là $Dkc_1$, và nó mang $F$ cho mỗi mol. Vậy $c_1 = j_1/(FDk)$. Ta chia cho $k$, nên dao động của nồng độ đến *sau* dòng điện một phần tám vòng.

*Điện áp.* Theo định luật Nernst, một thay đổi nhỏ của nồng độ dời điện thế đi $RT\,\Delta c/(Fc)$. Từ đó, mỗi chất phản ứng cho
$$ \frac{RT}{F^2c}\,\frac{1}{Dk} = \frac{RT}{F^2c\sqrt D}\,\frac{1}{\sqrt{\mathrm{i}\omega}} = \frac{RT}{F^2c\sqrt{2D}}\,\frac{1-\mathrm{i}}{\sqrt\omega}. $$
Phần của hai chất cộng lại.
:::

::: figure fig:imp-why-forty-five {fig=p7-11-why-forty-five width=1}
Ba câu trả lời cho cùng một dòng điện. Điện trở trả lời ngay. Lớp trả lời muộn một phần tư vòng, vì nó phải cộng dồn điện tích. Việc tự đi làm mỗi điều một nửa, và nó trả lời muộn một phần tám vòng.
:::

Bạn có thấy vì sao là một nửa không? Lớp cộng dồn điện tích đi đến, và không có gì rời khỏi nó. Vùng vơi trong chất lỏng cũng cộng dồn. Nhưng trong lúc ấy, việc tự đi mang bớt một phần ra xa, và càng lâu thì mang đi càng nhiều. Vậy nó chỉ giữ lại căn bậc hai của phần mà một lớp sẽ giữ.

## Vòng tròn và vạch đi cùng nhau {#sec:imp-together}

Hạt nào muốn bước qua thì trước hết phải đến nơi. Vậy việc tự đi nối tiếp với bước qua, và cả hai song song với lớp:
$$ Z = R_\mathrm{s} + \frac{1}{\mathrm{i}\omega C_\mathrm{d} + \dfrac{1}{R_\mathrm{ct} + Z_\mathrm{w}}}. $$ {#eq:imp-randles}
Người ta hay gọi mạch này là [mạch Randles]{.idx}, theo tên J. E. B. Randles, người nghiên cứu các phản ứng nhanh ở điện cực năm 1947 [@randles1947].

::: figure fig:imp-circle-and-line {fig=p7-11-circle-and-line width=1}
Bước qua và việc tự đi trong một phổ. Nửa vòng tròn kết thúc bằng một vạch nghiêng 45°. Kéo ngược vạch ấy lại, nó gặp trục ở hơi về bên trái chân của cái cung. Tính với các con số của @ex:imp-way-decides.
:::

::: example ex:imp-way-decides (Chỗ việc tự đi giành quyền)
Cả hai chất phản ứng có 1,0 mmol/L và $D = 7\times10^{-10}$ m²/s, và $R_\mathrm{ct} = 25{,}7$ ôm cm². Ở tần số nào thì việc tự đi nặng bằng bước qua?

*Lời giải.* Thừa số đầu của $\sigma_\mathrm{w}$ là $RT/(F^2\sqrt2) = 1{,}88\times10^{-7}$, trong đơn vị SI. Với $c = 1{,}0$ mol/m³ và $\sqrt D = 2{,}65\times10^{-5}$, mỗi chất có $1/(c\sqrt D) = 3{,}78\times10^4$, và cả hai có gấp đôi. Vậy
$$ \sigma_\mathrm{w} = \qty{1.42}{}\times10^{-2}\ \text{ohm m}^2\,\text{s}^{-1/2} = 142\ \text{ohm cm}^2\,\text{s}^{-1/2}. $$
Phần nằm ngang của $Z_\mathrm{w}$ bằng $R_\mathrm{ct}$ khi $\sqrt\omega = 142/25{,}7 = 5{,}53$. Vậy $\omega = 30{,}5\ \text{s}^{-1}$, và $\nu = \qty{4.9}{Hz}$.

*Đọc kết quả.* Trên 5 Hz, bước qua ở kim loại là phần chậm. Dưới 5 Hz thì con đường mới là phần chậm. Đỉnh của cái cung ở 310 Hz, đủ xa, nên ta phân biệt được cái cung với vạch.
:::

Không phải lúc nào cũng phân biệt được. Lấy một bước qua nhanh hoặc một dung dịch loãng, và việc tự đi bắt đầu trước khi nửa vòng tròn vẽ xong. Khi ấy bạn thấy một cái bướu ngả sang một bên, hoặc chỉ thấy một vạch.

::: figure fig:imp-turn-the-supply {fig=p7-11-turn-the-supply width=1 interactive=turn-the-supply}
Nồng độ và dòng trao đổi làm gì với phổ. Nguồn cung ít thì vạch bắt đầu sớm, và bước qua nhanh thì cái cung nhỏ. Trong một chất lỏng thật, nồng độ cũng làm dòng trao đổi thay đổi. Ở đây, bạn xoay riêng từng thứ. Tính từ @eq:imp-randles.
:::

## Phần nào chậm? {#sec:imp-which-part}

Đó là câu hỏi của Chương 7 và của Chương 9, và bây giờ một đường cong trả lời nó cho mọi tốc độ cùng một lúc. Hãy lấy một tần số và nhìn xem đường cong đang ở đâu. Ở bên trái, chất lỏng cản sóng. Trong cái cung, lớp và bước qua chia nhau công việc. Trên vạch, đó là con đường.

Đường cong này còn nói cái gì sẽ cản một dòng điện *một chiều*. Dòng ấy là một sóng có tần số bằng 0, nên hãy đi dọc đường cong đến đầu chậm của nó. Giả sử điện cực đứng trong một chất lỏng sâu và yên. Nếu thứ cuối cùng bạn thấy là một vạch nghiêng khoảng 45° vẫn còn đi lên, thì con đường quyết định, và khuấy sẽ có ích. Nếu sau cái cung, đường cong hạ xuống trục rồi ở lại đó, thì bước qua quyết định, và chỉ một kim loại tốt hơn hoặc một nhiệt độ cao hơn mới có ích.

Có hai trường hợp trông giống nhau mà không phải là một. Một vạch *đứng thẳng* nói rằng gần như không có gì bước qua, như ở tụ điện. Và trong một chất lỏng được khuấy, vạch 45° cũng cong xuống trục. Ở đó, bạn phải so bề rộng của hai phần (@exr:imp-thin-layer).

Muốn thấy đầu chậm thì phải đợi bao lâu? Một dao động ở 0,01 Hz mất 100 s. Người ta lấy vài dao động cho mỗi điểm, và trong thời gian ấy, điện cực không được thay đổi. Vậy đầu chậm là phần đắt của một phổ, và cũng là phần có nhiều sai số.

::: figure fig:imp-check-who-is-slow {fig=p7-11-check-who-is-slow width=1}
Ba điện cực cho các câu hỏi bên dưới, cả ba cùng một thang. Các chấm đánh dấu 1 Hz. Hình tính ra.
:::

::: check chk:the-line-at-forty-five-degrees
1. Trong @fig:imp-check-who-is-slow, phần nào cản một sóng 1 Hz nhiều nhất: chất lỏng, bước qua hay con đường? Hãy trả lời cho từng điện cực.
2. Trong ba điện cực, bạn sẽ mua kim loại tốt hơn cho điện cực nào? Mua máy khuấy cho điện cực nào?
3. Một sóng 0,1 Hz vươn bao xa vào chất lỏng?
4. Bạn làm cả hai chất phản ứng đặc gấp một trăm lần. Ở 1 Hz, vạch ngắn đi bao nhiêu lần?
:::
