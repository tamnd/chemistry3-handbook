---
title: Từ một chuyến đi đến một dòng điện
source: content/M2-solid-state-chemistry/11-ions-that-walk/03-from-walk-to-current.md
source_hash: c6cdafe3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chỗ trống đi không có kế hoạch thì không chở dòng điện nào. Nó nhảy sang phải nhiều lần bằng sang trái. Bây giờ có người đặt một điện áp lên tinh thể. Điều gì thay đổi? Ít hơn bạn nghĩ.

## Điện trường làm nghiêng những ngọn đồi {#sec:hop-tilt}

Điện trường kéo một ion dương về một phía. Đi xuôi theo điện trường, ion được thêm năng lượng, còn đi ngược thì nó mất bớt. Vậy cả dãy đồi bị nghiêng đi (@fig:hop-tilt). Đỉnh đồi cách ion nửa bước. Với điện tích $q$ và điện trường $E$, ngọn đồi phía trước thấp đi $qEs/2$, và ngọn đồi phía sau cao thêm cũng một đoạn như thế.

::: figure fig:hop-tilt {fig=m2-11-tilted-hills width=1 interactive=tilted-hills}
Cùng những ngọn đồi ấy khi không có và khi có điện trường. Trong hình động, bạn chọn điện trường, và hình đếm các cú nhảy xuôi và ngược theo nó.
:::

Độ nghiêng này lớn bao nhiêu? Hãy lấy 100 V trên một tinh thể dài một mét, tức 1 V trên một xentimét. Khi ấy một bước được thêm $4 \times 10^{-8}$ eV. Ngọn đồi cao 0,80 eV. Vậy điện trường hạ nó xuống một phần bốn mươi triệu. Không ai thấy được điều này trên hình vẽ. Ở 1000 K, ứng với mười triệu cú nhảy ngược theo điện trường có khoảng mười triệu lẻ năm cú xuôi theo nó. Năm cú ấy là toàn bộ dòng điện.

::: derivation der:hop-tilted (Từ độ nghiêng đến một tốc độ) {lean="none: một phép dẫn với độ nghiêng nhỏ; bước từ sinh sang một đường thẳng là bước quen thuộc"}
*Ta cần:* mỗi cú nhảy theo đúng @eq:hop-rate, và độ nghiêng nhỏ hơn nhiều so với $k_\mathrm{B}T$.

1. Trước hết hãy xét một đường thẳng. Khi không có điện trường, trong một giây ion nhảy $\Gamma/2$ lần về mỗi phía.
2. Khi có điện trường, chúng thành $\tfrac12\Gamma\,\mathrm{e}^{+u}$ xuôi theo nó và $\tfrac12\Gamma\,\mathrm{e}^{-u}$ ngược theo nó, với $u = qEs/2k_\mathrm{B}T$.
3. Khi $u$ nhỏ, hiệu là $\tfrac12\Gamma\,(\mathrm{e}^{u} - \mathrm{e}^{-u}) \approx \Gamma u$.
4. Mỗi cú nhảy thắng ấy đem lại một bước $s$. Vậy tốc độ trung bình là $v = \Gamma u s = \Gamma s^2\,qE/2k_\mathrm{B}T$.
5. Trên một đường thẳng, $\langle x^2\rangle = \Gamma s^2 t = 2Dt$, nên $\Gamma s^2/2 = D$. Từ đó
$$ v = \frac{qD}{k_\mathrm{B}T}\,E . $$ {#eq:hop-speed}

Trong không gian, các cú nhảy đi theo nhiều hướng, và mỗi cú chỉ được tính bằng phần dọc theo điện trường của nó. Điều này làm $v$ và $D$ thay đổi cùng một thừa số, và @eq:hop-speed vẫn như cũ.

*Nó nói gì.* Ngọn đồi đã ra khỏi kết quả. Mọi thứ làm cho cú nhảy hiếm hay nhiều đều nằm trong $D$.
:::

Bạn đã gặp @eq:hop-speed rồi. Tốc độ ứng với điện trường 1 V/m là độ linh động (@def:mob-mobility), và hệ thức Einstein buộc nó với $D$ trong nước cũng như ở đây (@der:mob-einstein). Trong nước, lực cản giữ ion lại, còn ở đây là một ngọn đồi. Định luật không bận tâm đó là cái nào trong hai cái.

Bây giờ hãy đếm điện tích. Trong mỗi mét khối có $n$ hạt tải mang điện tích $q$. Mỗi giây có $nqv$ đi qua một mét vuông. Chia cho điện trường, bạn có độ dẫn điện.

::: law law:hop-nernst-einstein (Nernst và Einstein) {lean="none: suy ra từ tốc độ trong một điện trường và phép đếm các hạt tải"}
Khi trong một đơn vị thể tích có $n$ hạt tải, mỗi hạt mang điện tích $q$ và nhảy độc lập với nhau với hệ số khuếch tán $D$, thì độ dẫn điện của chất rắn là
$$ \kappa = \frac{nq^2D}{k_\mathrm{B}T} . $$ {#eq:hop-nernst-einstein}
:::

::: figure fig:hop-chain {fig=m2-11-from-d-to-current width=1}
Lối đi từ một ngọn đồi đến một dòng điện. Bạn cũng có thể đi ngược lại, từ một độ dẫn điện đo được về $D$.
:::

Chữ *độc lập* là điểm yếu. Trong muối, các chỗ trống ở xa nhau đến mức điều ấy đúng khá tốt. Trong các chất rắn của Mục 11.4, các ion đẩy nhau, và ở đó định luật chỉ cho một cái nhìn đầu tiên.

## Định luật có khớp với muối không? {#sec:hop-test}

Năm 1950, hai nhà vật lí công bố tốc độ của những chỗ trống của sodium trong một điện trường, từ 250 đến 400 °C [@etzel1950]. Ở 400 °C, độ linh động là $1{,}3 \times 10^{-5}$ cm²/(V s). Còn từ các cú nhảy thì chúng ta được gì?

Với $10^{13}$ lần thử và 0,80 eV, các công thức của chúng ta cho một giá trị nhỏ hơn 270 lần. Đây không phải là một sai sót nhỏ. Nó từ đâu ra?

Nó đến từ con số tròn của các lần thử. Năm 1962, các cú nhảy trong muối được đo cẩn thận [@dreyfus1962]. Gộp tất cả lại, chúng nhiều như khi có $1{,}5 \times 10^{15}$ lần thử trong một giây, gấp 150 lần con số $10^{13}$ của chúng ta. Một phần là chuyện đếm đơn giản. Một chỗ trống trong muối có mười hai hàng xóm, và hàng xóm nào cũng thử. Phần còn lại đến từ tinh thể quanh cái cửa sổ. Một ion ở đỉnh đồi làm các hàng xóm của nó lỏng ra, nên có nhiều cách để ở đó hơn. Theo ngôn ngữ của Tập P3, đó là một entropy.

Với các cú nhảy đo được, định luật cho $0{,}7 \times 10^{-5}$, và tỉ số là 1,8. Ở 250 °C tỉ số là 1,4. Hai phòng thí nghiệm cách nhau mười hai năm khớp nhau trong phạm vi một thừa số hai, trong khi chính độ linh động thay đổi 52 lần giữa hai nhiệt độ ấy.

Hãy giữ lại hai điều. Số mũ quyết định gần như mọi thứ, nên $10^{13}$ là đủ tốt để so sánh các ngọn đồi. Còn muốn có một khoảng cách thật thì cần con số đo được. Với nó, chỗ trống của chúng ta trong @ex:hop-hour đi xa 9 mm trong một giờ, không phải 0,73 mm.

## Hai độ dốc, đọc lại lần nữa {#sec:hop-kappa-t}

Hãy ghép các mảnh lại. Các cú nhảy đi vào $D$, và $D$ đi vào $\kappa$. Khi ấy
$$ \kappa T = \frac{nq^2s^2\nu_0}{6k_\mathrm{B}}\,\mathrm{e}^{-E_\mathrm{m}/k_\mathrm{B}T} . $$ {#eq:hop-kappa-t}
Vậy chính *tích* $\kappa T$ mới theo đúng một hàm mũ, và đó là lí do ở Chương 9 chúng ta đã vẽ nó (@sec:vac-two-slopes). Chữ $T$ đứng trước đến từ độ nghiêng, vì một ion nóng ít bận tâm hơn đến lực kéo nhỏ.

Trong @fig:hop-slopes, bây giờ bạn gọi tên được cả hai phần của đường. Ở phía lạnh, $n$ do các ion lạ định sẵn, và độ dốc là ngọn đồi, 0,80 eV. Ở phía nóng, tinh thể tự làm ra các chỗ trống. Khi ấy $n$ cũng có một hàm mũ, với 1,06 eV, và độ dốc là $1{,}06 + 0{,}80 = \qty{1.86}{eV}$.

::: figure fig:hop-slopes {fig=m2-11-two-slopes-read-again width=1}
Muối có 20 ion lạ trong một triệu, tính bằng máy. Đường nét đứt là một tinh thể tinh khiết.
:::

Để tìm một năng lượng, hãy lấy hai điểm của một phần thẳng rồi chia:
$$ E = \frac{k_\mathrm{B}\ln\bigl(\kappa_2T_2/\kappa_1T_1\bigr)}{1/T_1 - 1/T_2} . $$ {#eq:hop-energy}
Nhiều bài báo vẽ $\ln\kappa$ không có $T$. Ở gần 700 K, điều đó làm năng lượng nhỏ đi $k_\mathrm{B}T$, khoảng 0,06 eV. Vẽ như thế không sai, nhưng phải nói rõ đó là cái nào.

## Mười bốn luỹ thừa của mười {#sec:hop-ruler}

Các chất rắn dẫn điện bằng ion giỏi đến đâu? @fig:hop-ruler có tám chất rắn và ba chất lỏng trên cùng một trục.

::: figure fig:hop-ruler {fig=m2-11-ruler-of-conductors width=1}
Độ dẫn điện trên một trục luỹ thừa của mười. Các vòng rỗng là số tính ra: muối có $10^{17}$ chỗ trống trong một xentimét khối với độ linh động đo được [@etzel1950], và hai chất rắn nóng tính từ ngọn đồi của chúng. Các nguồn khác: beta-alumina [@fielder1974], iodide phosphate [@takahashi1972], silver iodide [@zhang2015agi], bạc [@wikipediaresistivityphysics2026], nước [@wikipediaelectrolytic2026].
:::

Muối ở 250 °C dẫn điện kém hơn cả loại nước tinh khiết nhất. Ở 1000 K nó đã lên thêm bốn luỹ thừa của mười, vậy mà một dung dịch potassium chloride (kali clorua) loãng vẫn dẫn tốt hơn. Nhưng có hai chất rắn đứng bên phải nước biển, và một chất thứ ba ở sát nó. Hai trong ba chất ấy làm được điều này ở 25 °C. Đó là những chất rắn của mục tiếp theo.

Và tít bên phải là một kim loại. Ion không bao giờ tới được đó. Một ion bạc nặng gấp hai trăm nghìn lần một electron, và bước nào nó cũng phải leo. Vì thế silver iodide nóng dẫn điện kém kim loại bạc 600 000 lần. Không ai làm dây điện từ nó. Nó có ích vì lí do ngược lại: nó cho ion đi qua, và chặn electron lại.

::: figure fig:hop-check-line {fig=m2-11-check-take-the-hill width=0.8}
Một chất rắn bịa ra. Hai vòng rỗng là hai điểm để đọc.
:::

::: check chk:hop-take-the-hill
1. Ngọn đồi của chất rắn trong @fig:hop-check-line cao bao nhiêu, nếu số hạt tải của nó không đổi?
2. Độ dẫn điện của nó ở 500 K và ở 1000 K là bao nhiêu?
3. Có người tìm được 0,80 eV cho một tinh thể muối và 1,86 eV cho một tinh thể muối khác, cả hai ở 850 K. Làm sao cả hai cùng đúng được?
4. Một tinh thể có số ion lạ gấp đôi một tinh thể thứ hai. Cả hai đều lạnh. Đường của chúng khác nhau ở độ cao hay ở độ dốc?
:::
