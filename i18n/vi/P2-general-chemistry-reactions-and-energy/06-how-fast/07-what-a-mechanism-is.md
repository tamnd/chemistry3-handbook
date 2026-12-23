---
title: Cơ chế phản ứng là gì
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/07-what-a-mechanism-is.md
source_hash: c6684363
translator: agent:vi-2026-12
reviewed_by: ""
---

Phương trình $\ce{2N2O5 -> 4NO2 + O2}$ có hai phân tử ở vế trái. Nếu hai phân tử phải gặp nhau thì lượng khí gấp đôi sẽ cho tốc độ gấp bốn. Tốc độ đo được chỉ gấp đôi, như thể mỗi phân tử tự hành động một mình. Phương trình sai, hay phép đo sai?

Không bên nào sai. Phương trình đếm những gì đi vào và những gì đi ra. Nó không nói sự biến đổi diễn ra như thế nào, cũng như tờ hoá đơn nhà hàng không nói bạn đã ăn món nào trước. Muốn thấy thứ tự của các sự kiện, ta phải nhìn vào từng lần gặp.

## Từng sự kiện một {#sec:fas-one-event}

::: definition def:fas-elementary-step (Giai đoạn sơ cấp) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **giai đoạn sơ cấp** là một biến đổi xảy ra trong một sự kiện duy nhất: một phân tử vỡ ra hoặc đổi hình dạng, hoặc hai phân tử gặp nhau và phản ứng ngay trong lần gặp đó. Phương trình của nó nêu tên các hạt tham gia sự kiện.
:::

Với một giai đoạn sơ cấp, bạn viết được phương trình tốc độ phản ứng từ phương trình hoá học. Nếu một phân tử A tự vỡ ra, số phân tử gấp đôi cho số lần vỡ gấp đôi, nên tốc độ là $k\,[\mathrm{A}]$. Nếu A phải gặp B, tốc độ đếm số lần gặp, như trong @sec:why-warm-is-faster, và nó là $k\,[\mathrm{A}]\,[\mathrm{B}]$. Nếu hai phân tử A phải gặp nhau, nó là $k\,[\mathrm{A}]^2$. Với một giai đoạn sơ cấp, các hệ số chính là các bậc. Với mọi phương trình khác thì không nhất thiết như vậy. (Khi một phân tử tự vỡ ra, $k$ còn phụ thuộc một chút vào áp suất của chất khí. Tập P4 cho thấy vì sao.)

Vậy đây là một ý tưởng mà ta kiểm tra được. Giả sử @rxn:fas-n2o5 là một giai đoạn sơ cấp duy nhất, trong đó hai $\ce{N2O5}$ gặp nhau. Khi đó bậc của nó là hai. @fig:fas-ruled-out đặt đường cong này lên các điểm đo, cạnh đường cong của một phân tử tự vỡ ra. Cả hai đường được cố định bằng lần còn một nửa đầu tiên. Sau đó các điểm quyết định, và ý tưởng hai phân tử gặp nhau bị loại.

::: figure fig:fas-ruled-out {fig=p2-06-ruled-out width=1}
Hai ý tưởng với một giai đoạn, cả hai được cố định bằng lần còn một nửa đầu tiên của lần chạy 26 [@daniels1921]. Các điểm phù hợp với một phân tử tự vỡ ra, và chúng loại bỏ ý tưởng hai phân tử phải gặp nhau.
:::

Nhưng một phân tử cũng không thể tự làm cả phản ứng. Để tạo ra một $\ce{O2}$ bạn cần hai $\ce{N2O5}$, vì trong sản phẩm có bốn $\ce{NO2}$ cho mỗi $\ce{O2}$. Vậy phản ứng phải có nhiều hơn một giai đoạn.

## Các giai đoạn cộng lại {#sec:fas-steps-that-add-up}

Một **cơ chế phản ứng** là một tập hợp các giai đoạn sơ cấp dẫn từ chất phản ứng đến sản phẩm. Các giai đoạn, mỗi giai đoạn lấy đủ số lần cần thiết, phải cộng lại thành phương trình. Với $\ce{N2O5}$, các nhà hoá học có cơ chế sau đây.

::: mechanism mech:fas-n2o5 (N2O5 vỡ ra như thế nào) {reaction=rxn:fas-n2o5 intermediates="NO, NO3"}
Giai đoạn 1. Phân tử vỡ ở một liên kết giữa N và O, và hai phần có thể ghép lại với nhau. Trong khí $\ce{N2O5}$ điều này xảy ra liên tục.
$$ \ce{N2O5 <=> NO2 + NO3} $$
Giai đoạn 2. Thỉnh thoảng hai phần gặp nhau theo một cách khác, và $\ce{NO3}$ mất đi một $\ce{O2}$.
$$ \ce{NO2 + NO3 -> NO2 + NO + O2} $$
Giai đoạn 3. $\ce{NO}$ lấy một nguyên tử oxygen của một $\ce{NO3}$ khác.
$$ \ce{NO + NO3 -> 2NO2} $$
Mỗi giai đoạn có ngọn đồi riêng, nên ngọn đồi duy nhất của @fig:fas-profile-n2o5 đại diện cho cả chuỗi. Hai chiều của giai đoạn 1 và giai đoạn 3 đã được đo riêng từng cái một [@atkinson2004, pages 1580, 1589 and 1591]. Harold Johnston, người nghiên cứu chất khí này trong nhiều năm, kể lại việc nhóm của ông chứng tỏ rằng tốc độ đo năm 1921 là kết quả chung của bốn sự kiện như vậy, khi giai đoạn 1 được đếm cả chiều đi và chiều về [@johnston2001, pages 20 and 21].
:::

@fig:fas-n2o5-first-step cho thấy giai đoạn đầu cùng các electron. Liên kết có hai electron, và mỗi phần giữ lại một. Một hạt có một electron đơn lẻ như vậy là một [gốc tự do]{.idx}, và phần lớn các gốc tự do phản ứng với thứ mà chúng gặp.

::: figure fig:fas-n2o5-first-step {fig=p2-06-n2o5-first-step width=1}
Giai đoạn đầu. Liên kết giữa N và O đứt, và mỗi phần giữ một electron. Mỗi hạt được vẽ bằng một công thức cộng hưởng.
:::

Các giai đoạn có cộng lại đúng không? Giai đoạn 2 và giai đoạn 3 mỗi giai đoạn cần một $\ce{NO3}$, nên giai đoạn 1 phải chạy hai lần. Trong @fig:fas-steps-and-sum, mọi thứ có ở cả hai vế đều bị gạch đi. Phần còn lại là phương trình.

::: figure fig:fas-steps-and-sum {fig=p2-06-steps-and-sum width=1}
Các giai đoạn của @mech:fas-n2o5, với giai đoạn đầu được lấy hai lần. Cả hai $\ce{NO3}$, $\ce{NO}$ và một $\ce{NO2}$ có ở cả hai vế và bị gạch đi. Tổng là @rxn:fas-n2o5.
:::

::: definition def:fas-intermediate (Chất trung gian) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **chất trung gian** là một chất mà một giai đoạn tạo ra và một giai đoạn sau dùng hết. Nó không có mặt trong tổng.
:::

Ở đây $\ce{NO3}$ và $\ce{NO}$ là các chất trung gian. Bạn đã gặp một chất trung gian nhìn thấy được: trong đồng hồ iodine, giai đoạn chậm tạo ra $\ce{I2}$, và vitamin C dùng hết nó. Sau lúc chuyển màu không còn vitamin C, nên chất trung gian ở lại và làm cốc chuyển xanh lam.

Nhân tiện, "giai đoạn chậm" của đồng hồ iodine không phải là một giai đoạn sơ cấp. Phương trình của nó, @rxn:fas-slow-step, có năm hạt ở vế trái, và năm hạt không gặp nhau trong một sự kiện. Nó cũng là tổng của nhiều giai đoạn, và đó là lí do các bậc của nó phải được đo.

## Cơ chế có cho bậc một không? {#sec:fas-mechanism-gives-order}

Các giai đoạn cộng lại đúng, nhưng như vậy chưa đủ. Chúng còn phải cho ra phương trình tốc độ phản ứng đã đo.

::: derivation der:fas-n2o5-order (Bậc của một phản ứng có ba giai đoạn) {lean="none: cùng lập luận như trong der:fas-fast-equilibrium, cho một phân tử vỡ làm hai"}
Giả sử giai đoạn 1 nhanh hơn các giai đoạn khác rất nhiều, cả chiều đi lẫn chiều về. Khi đó số phân tử vỡ ra bằng số phân tử được ghép lại. Với các hằng số $k_\mathrm{f}$ và $k_\mathrm{r}$ của hai chiều,
$$ k_\mathrm{f}\,[\ce{N2O5}] = k_\mathrm{r}\,[\ce{NO2}]\,[\ce{NO3}], \qquad\text{nên}\qquad [\ce{NO2}]\,[\ce{NO3}] = K\,[\ce{N2O5}] \quad\text{với } K = \frac{k_\mathrm{f}}{k_\mathrm{r}}. $$
Oxygen chỉ hình thành ở giai đoạn 2, mỗi sự kiện một phân tử. Trong @rxn:fas-n2o5 hệ số của $\ce{O2}$ là 1, nên tốc độ phản ứng là tốc độ của giai đoạn 2:
$$ r = k_2\,[\ce{NO2}]\,[\ce{NO3}] = k_2\,K\,[\ce{N2O5}]. $$ {#eq:fas-n2o5-order}
Bậc là một. Hằng số $k_2 K$ có đơn vị $\mathrm{L/(mol\,s)}$ nhân với $\mathrm{mol/L}$, tức là 1/s.
:::

Vậy bậc một không nói rằng phản ứng là một phân tử vỡ ra. Trong giai đoạn tạo ra oxygen, có hai hạt gặp nhau. Số lượng của chúng do lượng $\ce{N2O5}$ còn lại quyết định, vì thế cả phản ứng trông như một phân tử tự hành động một mình.

Một cơ chế tốt còn cho biết điều gì đó mới. Điều gì xảy ra nếu bạn thêm $\ce{NO}$ ngay từ đầu? Hãy đoán trước: $\ce{N2O5}$ hết nhanh hơn, chậm hơn, hay sau cùng một thời gian?

Theo giai đoạn 3, $\ce{NO}$ lấy đi từng $\ce{NO3}$ trước khi nó tìm thấy một $\ce{NO2}$. Khi đó không còn gì ghép các phân tử đã vỡ lại, và mỗi lần vỡ đều được tính. $\ce{N2O5}$ phải mất đi nhanh đúng bằng tốc độ giai đoạn 1 làm vỡ nó. Ở 25 °C, trong khí nitơ ở 1 bar, điều đó nghĩa là chu kì bán huỷ 16 giây, tính từ các hằng số đã được thẩm định của giai đoạn 1 [@atkinson2004, page 1591]. Không có $\ce{NO}$ thì nó là 5,7 giờ. Nhóm của Johnston đã thêm $\ce{NO}$, và tốc độ họ đo được là tốc độ của giai đoạn đầu [@johnston2001, pages 20 and 21].

## Hai cơ chế, một định luật {#sec:fas-two-mechanisms}

Một cơ chế cho định luật sai thì bị loại. Một cơ chế cho định luật đúng thì có đúng không? Hãy lấy lại khí màu nâu, và tạo ra nó theo một cách khác:
$$ \ce{2NO + O2 -> 2NO2} $$
Định luật đo được là $r = k\,[\ce{NO}]^2\,[\ce{O2}]$ [@atkinson2004, page 1573]. Các bậc chính là các hệ số. Vậy đây có phải là một giai đoạn, với ba phân tử gặp nhau cùng một lúc?

Có thể. Nhưng đây là một cơ chế khác. Hai $\ce{NO}$ ghép thành một cặp rồi lại tách ra, rất nhanh. Thỉnh thoảng một $\ce{O2}$ va vào một cặp trước khi cặp ấy tách ra:
$$ \ce{2NO <=> N2O2}, \qquad \ce{N2O2 + O2 -> 2NO2}. $$

::: derivation der:fas-fast-equilibrium (Một cặp ghép lại rồi tách ra)
Viết $a = [\ce{NO}]$, $b = [\ce{O2}]$ và $i = [\ce{N2O2}]$. Các cặp hình thành với tốc độ $k_\mathrm{f}\,a^2$. Chúng tách ra với tốc độ $k_\mathrm{r}\,i$, và oxygen dùng chúng với tốc độ $k_2\,i\,b$. Lúc nào cũng chỉ có ít cặp, nên số cặp mất đi gần bằng số cặp sinh ra:
$$ k_\mathrm{f}\,a^2 = k_\mathrm{r}\,i + k_2\,i\,b. $$
Nếu một cặp tách ra thường xuyên hơn nhiều so với gặp một $\ce{O2}$ thì $k_2 b$ nhỏ so với $k_\mathrm{r}$. Ta bỏ số hạng cuối và được $i = K a^2$ với $K = k_\mathrm{f}/k_\mathrm{r}$. Tốc độ là tốc độ của giai đoạn hai:
$$ r = k_2\,i\,b = k_2\,K\,a^2\,b. $$ {#eq:fas-fast-equilibrium}
Nếu giữ số hạng cuối, $r$ nhỏ đi theo thừa số $1 + k_2 b/k_\mathrm{r}$. Vậy nếu $k_2 b$ không quá một phần trăm của $k_\mathrm{r}$ thì định luật đúng trong phạm vi một phần trăm.
:::

::: lean der:fas-fast-equilibrium
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra xem phương trình rút gọn tốt đến mức nào. Nếu $k_2 b$ nhiều nhất bằng phần $\varepsilon$ của $k_\mathrm{r}$ thì tốc độ nằm giữa $k_2 K a^2 b/(1 + \varepsilon)$ và $k_2 K a^2 b$. Lean coi số cặp mất đi đúng bằng số cặp sinh ra, còn bài viết nói là "gần bằng". Nó không kiểm tra gần đến đâu, và nó cũng không biết các cặp ấy có thật hay không.
:::

Vẫn định luật ấy, mà không có giai đoạn nào với ba phân tử. @fig:fas-two-mechanisms-one-law đặt hai cơ chế cạnh nhau. Chừng nào các cặp còn tách ra nhanh như thế, không phép đo nồng độ và thời gian nào phân biệt được chúng, dù phép đo tốt đến đâu.

::: figure fig:fas-two-mechanisms-one-law {fig=p2-06-two-mechanisms-one-law width=1}
Hai cơ chế, một định luật. Định luật phù hợp với cả hai, nên nó không chọn được. Việc tìm kiếm $\ce{N2O2}$ có thể giúp.
:::

Nhiệt độ cho một gợi ý. Phản ứng này chậm đi khi ấm hơn, chậm 6 phần trăm từ 25 lên 35 °C [@atkinson2004, page 1573]. Một ngọn đồi duy nhất mà cả ba phân tử phải cùng leo sẽ làm nó nhanh lên. Các cặp giải thích được điều đó: trong khí ấm chúng tách ra sớm hơn, nên một $\ce{O2}$ tìm thấy ít cặp hơn. Nhưng gợi ý chưa phải là kết luận. Năm 1985, một bài báo về phản ứng này vẫn còn cụm từ "a still unsolved problem" (một vấn đề vẫn chưa giải được) trong tựa đề [@olbregts1985].

Vậy phương trình tốc độ phản ứng có thể loại bỏ một cơ chế, và không bao giờ chứng minh được một cơ chế. Muốn đi xa hơn, bạn phải tìm ra chính chất trung gian. Johnston viết như sau (chúng tôi dịch): "Để có một cơ chế không mơ hồ, ta phải từ bỏ các phương pháp gián tiếp thông thường và đo trực tiếp nồng độ của các chất trung gian là gốc tự do." [@johnston2001, page 25]

## Bậc và hệ số {#sec:fas-orders-and-coefficients}

@fig:fas-order-is-not-coefficient đặt hai thứ cạnh nhau cho năm phản ứng. Trong hai phản ứng, các con số khác nhau, và ở đó bạn biết ngay rằng phản ứng có nhiều hơn một giai đoạn. Trong ba phản ứng kia, chúng trùng nhau. Điều này cho phép có một giai đoạn, nhưng không cho thấy là chỉ có một.

::: figure fig:fas-order-is-not-coefficient {fig=p2-06-order-is-not-coefficient width=1}
Hệ số và bậc đo được của các chất phản ứng, từ [@daniels1921], [@perrine1953] và, với ba phản ứng cuối, [@atkinson2004].
:::

::: check chk:what-a-mechanism-is
1. Những hạt nào của @mech:fas-n2o5 không bao giờ xuất hiện trong tổng? Hạt nào có ở cả hai vế của giai đoạn 2, và nó có mặt ở đó để làm gì?
2. Trong đồng hồ iodine, iodide có phải là một chất trung gian không? Hãy theo dõi nó qua hai phản ứng: nó được dùng trước hay được tạo ra trước?
3. Phản ứng $\ce{A + B -> C}$ có định luật $r = k\,[\mathrm{A}]$. Nó có thể là một giai đoạn sơ cấp duy nhất không?
4. Hai người bạn có hai cơ chế, và cả hai đều cho ra định luật đã đo. Làm sao họ tìm ra ai sai?
:::

Cơ chế có ba giai đoạn, và mỗi giai đoạn có tốc độ riêng. Vậy mà ta chỉ đo được một tốc độ. Đó là tốc độ của giai đoạn nào?
