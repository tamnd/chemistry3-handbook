---
title: Carnot
source: content/P3-chemical-thermodynamics/04-the-one-way-street/03-carnot.md
source_hash: d52a00bf
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một câu hỏi từ năm 1824 {#sec:one-1824}

Năm 1824, một sĩ quan Pháp trẻ tuổi tên là Sadi Carnot (@fig:one-carnot-1824) cho in một cuốn sách nhỏ về sức chuyển động của lửa. Khi ấy máy hơi nước đã bơm nước ra khỏi hầm mỏ và đẩy tàu thuyền. Mỗi năm người ta lại chế tạo chúng tốt hơn, bằng cách thử, và như em trai ông viết về sau, gần như là nhờ may rủi [@carnot1824, p. 31]. Carnot hỏi điều mà việc thử không trả lời được. Việc cải tiến ấy có điểm cuối không? Và liệu có chất nào làm tốt hơn hơi nước, chẳng hạn hơi cồn hay một chất khí [@carnot1824, p. 48-50]?

::: figure fig:one-carnot-1824 {fig=p3-04-carnot-1824 width=0.85}
Sadi Carnot năm 17 tuổi, trong bộ đồng phục của trường. Ông coi nhiệt là một chất rơi xuống như nước, vậy mà câu trả lời của ông vẫn đúng. Tranh khắc theo bức hoạ của Louis-Léopold Boilly, 1813; phạm vi công cộng.
:::

Câu trả lời của ông là một hình ảnh và một con số. Hình ảnh: nước sinh công khi nó đổ qua cối xay, và nhiệt sinh công khi nó "rơi" từ một vật nóng xuống một vật lạnh [@carnot1824, p. 60-61]. Nơi nào mọi vật ấm như nhau thì không có chỗ để rơi và không có công, dù chúng chứa bao nhiêu nhiệt đi nữa. Con số thì không đến từ ông, vì ông nghĩ rằng toàn bộ nhiệt đều xuống tới chân dốc, như nước. Ở đó thiếu một phần. Phần ấy đã thành công. Clausius và Thomson sửa lại điều này vào khoảng năm 1850, và chúng ta dùng cách tính của họ.

## Động cơ với hai nguồn {#sec:one-carnot-account}

::: definition def:one-heat-engine (Động cơ nhiệt) {lean="none: một định nghĩa bằng lời"}
Một **động cơ nhiệt** chạy theo chu trình. Mỗi vòng, nó lấy nhiệt từ một nguồn nóng, cho một nguồn lạnh một phần, và sinh công bằng phần còn lại. Sau một vòng, mọi thứ bên trong lại như trước.
:::

@fig:one-engine-between-two-baths vẽ ranh giới. Ta giữ quy tắc dấu: $q_\mathrm{h}$ là nhiệt động cơ nhận từ nguồn nóng, $q_\mathrm{c}$ là nhiệt nó nhận từ nguồn lạnh, và $w$ là công nó nhận. Một động cơ làm đúng việc của mình thì có $q_\mathrm{h} > 0$ và hai đại lượng kia âm. Sau một vòng, năng lượng của nó lại như trước, nên

$$ q_\mathrm{h} + q_\mathrm{c} + w = 0. $$ {#eq:one-round}

Cái ta phải trả tiền là $q_\mathrm{h}$, còn cái ta nhận được là công $-w$. Tỉ số của chúng cho biết bao nhiêu phần của nhiệt đã thành công. Đó là **hiệu suất** của động cơ:

$$ \eta = \frac{-w}{q_\mathrm{h}} = 1 + \frac{q_\mathrm{c}}{q_\mathrm{h}}. $$ {#eq:one-share}

Vì $q_\mathrm{c}$ âm, hiệu suất nhỏ hơn 1. Nó chỉ bằng 1 khi không có nhiệt nào sang nguồn lạnh, và câu của Kelvin cấm điều đó.

::: figure fig:one-engine-between-two-baths {fig=p3-04-engine-between-two-baths width=0.85}
Một vòng của động cơ giữa một nguồn ở 500 K và một nguồn ở 300 K. Bề rộng của các mũi tên vẽ theo đúng các lượng. Đây là động cơ tốt nhất có thể chạy giữa hai nguồn này.
:::

## Chu trình tốt nhất {#sec:one-carnot}

Chu trình nào cho nhiều nhất? Từ @sec:one-sand, bạn biết cái gì làm mất công: một pit-tông không cân bằng, và nhiệt đi qua một khoảng chênh. Vậy ta muốn một chu trình không có cả hai thứ ấy. Nhiệt chỉ đi vào khi khí nóng đúng bằng nguồn nóng, và chỉ đi ra khi khí lạnh đúng bằng nguồn lạnh. Ở giữa, khí phải đổi nhiệt độ mà không có nguồn nào cả. Chỉ có một cách, là đường đoạn nhiệt của Chương 2: khí nằm trong lớp bọc, nở ra, và lạnh đi vì chính công của nó.

Như vậy có bốn kì, và @fig:one-four-strokes vẽ chúng.

1. Khí chạm vào nguồn nóng và nở chậm từ $V_1$ đến $V_2$. Nó nhận nhiệt.
2. Trong lớp bọc, nó nở tiếp từ $V_2$ đến $V_3$ và lạnh đi từ $T_\mathrm{h}$ xuống $T_\mathrm{c}$.
3. Nó chạm vào nguồn lạnh và bị nén chậm từ $V_3$ về $V_4$. Nó toả nhiệt.
4. Trong lớp bọc, nó bị nén tiếp từ $V_4$ về $V_1$ và ấm trở lại đến $T_\mathrm{h}$.

::: derivation der:one-carnot (Hiệu suất lớn nhất)
Lấy $n$ mol khí lí tưởng. Ở kì 1 và kì 3, nhiệt độ của nó giữ nguyên, nên năng lượng của nó cũng giữ nguyên, và nhiệt bằng công mà nó sinh ra (Chương 2):
$$ q_\mathrm{h} = nRT_\mathrm{h}\ln\frac{V_2}{V_1}, \qquad q_\mathrm{c} = nRT_\mathrm{c}\ln\frac{V_4}{V_3}. $$
Ở kì 2 và kì 4 không có nhiệt vào hay ra, và $T V^{R/C_{V,\mathrm{m}}}$ giữ nguyên giá trị. Kì 2 nối $V_2$ với $V_3$, kì 4 nối $V_1$ với $V_4$:
$$ T_\mathrm{h} V_2^{R/C_{V,\mathrm{m}}} = T_\mathrm{c} V_3^{R/C_{V,\mathrm{m}}}, \qquad T_\mathrm{h} V_1^{R/C_{V,\mathrm{m}}} = T_\mathrm{c} V_4^{R/C_{V,\mathrm{m}}}. $$
Chia phương trình đầu cho phương trình sau. Các nhiệt độ mất đi, và $V_2/V_1 = V_3/V_4$. Vậy hai logarit bằng nhau, chỉ khác dấu, và
$$ \frac{q_\mathrm{c}}{q_\mathrm{h}} = -\frac{T_\mathrm{c}}{T_\mathrm{h}}. $$ {#eq:one-heat-ratio}
Cùng với @eq:one-share, hiệu suất là
$$ \eta_\mathrm{max} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}}. $$ {#eq:one-carnot}
:::

::: lean der:one-carnot
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:one-heat-ratio và @eq:one-carnot từ bốn kì của một khí lí tưởng. Rồi nó kiểm tra một điều lớn hơn, với cùng những điều đã cho như ở @sec:one-same-law. Trong tất cả động cơ giữa cùng hai nguồn nhiệt, động cơ chạy ngược được có hiệu suất lớn nhất. Vậy mọi động cơ chạy ngược được đều có cùng một hiệu suất, dù bên trong có gì. Với mọi động cơ khác, Lean chỉ chứng minh rằng hiệu suất của chúng không lớn hơn. Còn việc ma sát làm nó nhỏ đi là vật lí.
:::

::: figure fig:one-four-strokes {fig=p3-04-four-strokes width=1}
Bốn kì của chu trình, với trạng thái ở cuối mỗi kì. Một mol khí có $C_{V,\mathrm{m}} = \frac52 R$, như nitơ, giữa 500 K và 300 K.
:::

Lượng khí không còn trong công thức, các thể tích và nhiệt dung cũng không. Chỉ còn lại hai nhiệt độ, tính bằng kelvin.

@fig:one-carnot-square có một chu trình bằng số. Một mol nhận $\const[4]{R}\times\qty{500}{K}\times\ln 2 = \qty{2882}{J}$ từ nguồn ở 500 K, cho nguồn ở 300 K 1729 J, và sinh 1153 J công. Đó là 40 % của nhiệt, và $1 - 300/500$ cũng là 40 %. Ở mặt phẳng thứ hai, nơi $S$ thay cho áp suất, vẫn chu trình ấy chỉ là một hình chữ nhật. @sec:one-round-trip nói $S$ ấy là gì.

::: example ex:one-largest-share (Hai động cơ hơi nước)
Một máy hơi nước cũ chạy bằng hơi nước 100 °C và nước làm mát 20 °C. Nhiều nhất là
$$ \eta_\mathrm{max} = 1 - \frac{\qty{293.15}{K}}{\qty{373.15}{K}} = \qty{0.214}{}. $$
Trong 1000 J nhiệt, nhiều nhất 214 J thành công, dù máy được chế tạo khéo đến đâu. Một nhà máy điện hiện đại làm nóng hơi nước đến 550 °C và có một con sông ở 30 °C:
$$ \eta_\mathrm{max} = 1 - \frac{\qty{303.15}{K}}{\qty{823.15}{K}} = \qty{0.632}{}. $$
Đừng thay độ Celsius vào. $1 - 20/100$ sẽ hứa hẹn 80 %. Còn với nước đá làm nguồn lạnh, $1 - 0/100$ sẽ hứa hẹn tất cả, mà câu của Kelvin thì cấm.
:::

::: figure fig:one-carnot-square {fig=p3-04-carnot-square width=1 interactive=carnot-square}
Cùng một chu trình trong hai mặt phẳng. (a) Áp suất theo thể tích: diện tích bên trong là công của một vòng, 1153 J. (b) Nhiệt độ theo entropy: chu trình là một hình chữ nhật, và diện tích bên trong cũng là 1153 J.
:::

@fig:one-share-of-work cho hiệu suất lớn nhất ứng với mỗi nhiệt độ của nguồn nóng. Đường cong bắt đầu từ không, vì không có khoảng chênh thì không có công, và nó không bao giờ lên tới 1. Nó cũng nói điều gì làm cho một nhà máy tốt hơn: hơi nước nóng hơn, chứ không phải nhiều hơi nước hơn.

## Vì sao không động cơ nào tốt hơn {#sec:one-no-better}

Ta đã tìm ra hiệu suất cho một chu trình với một chất khí. Biết đâu hơi nước, hay một chu trình khôn khéo, làm được tốt hơn? Giả sử có người chào bán một động cơ lấy 100 J ở 500 K và cho ra 50 J công, với nguồn lạnh ở 300 K. Hiệu suất của chu trình của ta là 40 %.

::: figure fig:one-share-of-work {fig=p3-04-share-of-work width=0.85 interactive=share-of-work}
Phần nhiệt lớn nhất có thể thành công, với nguồn lạnh ở 20 °C. Hai điểm là hai động cơ của ví dụ. Động cơ thứ hai có con sông 30 °C, nên điểm của nó nằm thấp hơn đường cong một chút.
:::

Mỗi bước trong chu trình của ta đều cân bằng, nên nó chạy ngược được. Khi chạy ngược, nó lấy nhiệt từ nguồn *lạnh* đưa sang nguồn nóng, và nó cần công để làm việc này. Hãy để động cơ mới kéo nó, như ở @fig:one-better-than-carnot. Ta làm chu trình của ta lớn đến mức nó cần 40 J công, và khi ấy nó cho nguồn nóng 100 J và lấy 60 J từ nguồn lạnh. Bây giờ cộng lại.

- Nguồn nóng cho động cơ mới 100 J và nhận lại 100 J.
- Động cơ mới thải 50 J sang nguồn lạnh, còn chu trình của ta lấy ra 60 J. Nguồn lạnh mất 10 J.
- Động cơ mới sinh 50 J công, còn chu trình của ta cần 40 J. Vậy dư ra 10 J công.

Nhiệt từ một nguồn đã thành công, và không có gì khác xảy ra. Câu của Kelvin cấm điều đó, nên lời chào hàng là sai. Hai con số 50 và 40 không quan trọng: hiệu suất nào cao hơn của chu trình ta cũng dẫn đến cùng một kết cục. Vậy không động cơ nào chạy giữa hai nguồn có hiệu suất lớn hơn @eq:one-carnot. Nếu động cơ kia cũng có chu trình thuận nghịch thì hai bên đổi vai được: chu trình của ta kéo, còn bên kia chạy ngược. Khi ấy hiệu suất của nó cũng không thể nhỏ hơn của ta. Vậy mọi động cơ có chu trình thuận nghịch đều có cùng hiệu suất, dù bên trong là khí, hơi nước hay cồn. Đó là câu trả lời cho câu hỏi thứ hai của Carnot. Theo lời ông, sức chuyển động của nhiệt "không phụ thuộc vào những chất được dùng để tạo ra nó" [@carnot1824, p. 68].

Trong đó còn nhiều hơn một câu trả lời cho thợ chế tạo máy. Nếu tỉ số của hai lượng nhiệt như nhau với mọi chất, nó là tính chất của hai nhiệt độ và không của thứ gì khác. Vậy @eq:one-heat-ratio có thể dùng làm một nhiệt kế không cần chất nào cả. Kelvin dựa trên điều này, và nhiệt kế khí của Chương 1 khớp với nó, vì chu trình ở trên chạy bằng một chất khí.

::: figure fig:one-better-than-carnot {fig=p3-04-better-than-carnot width=1}
Một động cơ có hiệu suất 50 %, giả sử có thật, kéo chu trình tốt nhất chạy ngược. Nguồn nóng trở về như lúc đầu. Gộp lại, hai chiếc máy lấy 10 J từ nguồn lạnh và biến toàn bộ thành công. Đó lại là con tàu.
:::

## Những nhà máy điện có thật {#sec:one-real-stations}

Người ta đến gần giới hạn được bao nhiêu? @fig:one-real-power-stations có tám nhà máy [@esposito2010]. Nhà máy tốt nhất biến 40 % nhiệt thành công, và giới hạn của nó là 60 %. Phần lớn đạt từ 55 đến 71 % của mức mà định luật cho phép. Chỉ có Calder Hall ở lại rất thấp, với 39 %.

Đây là câu trả lời cho câu hỏi ở đầu chương. Nhà máy chạy than trong hình là West Thurrock. Cứ 1000 J nhiệt thì 640 J đi sang phía lạnh. Định luật đòi $298/838$ số nhiệt, nên 356 J buộc phải sang đó, dù kĩ sư giỏi đến đâu. Còn 284 J kia là cái giá của một nhà máy phải giao công ngay hôm nay.

::: figure fig:one-real-power-stations {fig=p3-04-real-power-stations width=1}
Phần nhiệt đã thành công ở tám nhà máy điện, và hiệu suất lớn nhất giữa hai nhiệt độ của mỗi nhà máy. West Thurrock đốt than, bảy nhà máy kia là điện hạt nhân. Các con số là giá trị quan sát được, lấy từ một bảng của Esposito và cộng sự. Chúng tôi bỏ các dòng không có tên, và bỏ Larderello, nơi nhiệt lấy từ lòng đất.
:::

## Động cơ chạy ngược {#sec:one-heat-pump}

Cho chu trình tốt nhất chạy ngược, bạn có một chiếc tủ lạnh, hoặc một chiếc bơm nhiệt. Hai thứ là một máy. Tủ lạnh có mặt để lấy nhiệt khỏi phía lạnh, còn bơm nhiệt để đưa nhiệt sang phía ấm, vào trong một ngôi nhà.

::: example ex:one-heat-pump (Nhiệt cho một ngôi nhà)
Ở một xứ lạnh, không khí ngoài trời 0 °C, và nước ấm 35 °C chảy dưới sàn nhà. Mỗi jun công đưa được bao nhiêu nhiệt vào nhà? Chu trình chạy ngược, nên mọi dấu đều đảo, nhưng @eq:one-carnot vẫn cho tỉ số giữa công và nhiệt ở phía ấm:
$$ \frac{-q_\mathrm{h}}{w} = \frac{T_\mathrm{h}}{T_\mathrm{h}-T_\mathrm{c}} = \frac{\qty{308.15}{K}}{\qty{35}{K}} = \qty{8.80}{}. $$
Nhiều nhất, 1 J công đưa 8,80 J nhiệt vào nhà. Trong số ấy, 7,80 J đến từ không khí lạnh bên ngoài. Bơm thật thì đạt ít hơn.
:::

Cuốn sổ nằm ở @fig:one-heat-pump-account. Trông như được cho không, nhưng chẳng có jun nào được tạo ra: 7,80 J kia trước đó đã ở bên ngoài. Một lò sưởi điện biến 1 J công thành 1 J nhiệt. Điều đó cũng được phép, chỉ có điều cơ hội lấy thêm nhiệt từ bên ngoài thì đã mất. Năm 1852, Thomson đã tính ra một chiếc bơm như thế để sưởi nhà, trên giấy [@thomson1882, p. 515].

::: figure fig:one-heat-pump-account {fig=p3-04-heat-pump-account width=1}
Sổ của một bơm nhiệt hoàn hảo giữa 0 °C và 35 °C, và sổ của một lò sưởi điện, cho một jun công.
:::

::: check chk:one-carnot
@fig:one-check-engine có một động cơ giữa 600 K và 300 K. Mỗi vòng, nó lấy 1000 J từ nguồn nóng và sinh 300 J công.

1. Bao nhiêu nhiệt đi sang nguồn lạnh?
2. Hiệu suất lớn nhất giữa hai nguồn này là bao nhiêu, và một vòng nhiều nhất có thể sinh bao nhiêu công?
3. Bạn được phép làm nguồn nóng nóng thêm 50 K, hoặc làm nguồn lạnh lạnh thêm 50 K. Cách nào giúp nhiều hơn?
4. Nhà phát minh muốn tiết kiệm nước làm mát nên khoá đường ống sang nguồn lạnh. Chuyện gì xảy ra?
:::

::: figure fig:one-check-engine {fig=p3-04-check-engine width=0.85}
Động cơ của phần kiểm tra ở trên. Còn thiếu một lượng.
:::
