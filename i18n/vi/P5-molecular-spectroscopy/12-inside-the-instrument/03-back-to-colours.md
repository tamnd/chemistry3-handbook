---
title: Trở về với các màu
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/03-back-to-colours.md
source_hash: c4843fb0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mỗi lần hỏi một màu {#sec:ftr-ask-one}

Bạn có một tín hiệu, và bạn muốn biết trong đó có những màu nào. Bạn không thấy được chúng. Nhưng bạn có thể *hỏi* từng màu một.

Bạn muốn biết 2500 cm⁻¹ có trong ánh sáng không? Hãy vẽ cái sóng mà màu này sẽ làm ra, gọi là *sóng thử*. Nhân tín hiệu với sóng thử, từng chỗ một, rồi cộng mọi tích lại. Nếu màu ấy có mặt, tín hiệu và sóng thử cùng lên và cùng xuống. Lên nhân lên là số dương, và xuống nhân xuống cũng là số dương. Mọi tích kéo về một phía, và tổng thì lớn. Nếu màu ấy không có mặt, hai sóng chạy lệch nhau. Tích lúc thì dương, lúc thì âm, và tổng chẳng còn gì.

Đó là toàn bộ phương pháp. Nó là trung bình của một mũi tên quay ở @sec:wav-mean, nay mặc quần áo đi làm.

::: example ex:ftr-three-by-hand (Ba màu, mười hai chỗ)
Một đầu dò đã ghi tín hiệu ở mười hai chỗ, mỗi µm của $\delta$ một chỗ: 6; 1; −3; −2; −3; 1, rồi lại đúng sáu con số ấy. Trong các màu 1667, 2500 và 3333 cm⁻¹, những màu nào có trong đó?

**Lời giải.** Trong 12 µm, các màu này có 2, 3 và 4 sóng trọn, nên giá trị của chúng ở mười hai chỗ là những con số đơn giản (@fig:ftr-multiply). Hãy nhìn sáu chỗ đầu tiên:

- *1667 cm⁻¹:* $6\times1 + 1\times0{,}5 + 3\times0{,}5 + 2\times1 + 3\times0{,}5 + 1\times0{,}5 = 12$. Sáu chỗ còn lại cũng cho 12. Tổng là 24.
- *2500 cm⁻¹:* sáu chỗ đầu tiên cho $6 + 0 + 3 + 0 - 3 + 0 = 6$, và sáu chỗ kia cho $-6$. Tổng là 0.
- *3333 cm⁻¹:* $6 - 0{,}5 + 1{,}5 - 2 + 1{,}5 - 0{,}5 = 6$, hai lần. Tổng là 12.

Một sóng có độ cao 1, nhân với chính nó, sẽ cho 6 trên mười hai chỗ này. Vậy ta chia cho 6 và được các độ cao 4, 0 và 2.

*Trong ánh sáng có hai màu, và một màu thì không có.* Hãy kiểm tra: bốn lần sóng thứ nhất cộng với hai lần sóng thứ ba cho 6; 1; −3; −2; −3; 1. Không thừa lại gì.
:::

::: figure fig:ftr-multiply {fig=p5-12-multiply-and-add width=1}
Tín hiệu của ví dụ, ba sóng thử, các tích và tổng của chúng. Tính ra.
:::

Trong bảng này không hiện ra phổ nào, chỉ có ba con số. Nhưng không ai cấm bạn hỏi một trăm màu, hay sáu mươi nghìn màu. Hãy vẽ tổng theo số sóng của sóng thử, và *đó* là phổ của bạn (@fig:ftr-sum-trial).

::: figure fig:ftr-sum-trial {fig=p5-12-sum-against-trial width=1}
Tổng cho từng sóng thử giữa 0 và 5000 cm⁻¹, với mười hai con số của ví dụ. Ba chấm là ba màu của bảng. Tính ra.
:::

Các ngọn đồi trong hình này rộng, hơn 500 cm⁻¹. Mười hai micrômét là một quãng đường ngắn. @sec:ftr-out-of-step nói về điều đó.

::: law law:ftr-back (Đường trở về) {evidence=lab:ftr-from-the-raw-signal lean="none: định lí Fourier cho cosin, mà thư viện Mathlib có theo dạng riêng của nó"}
Độ sáng ở mỗi số sóng, sai khác một thừa số chung, là tổng của tín hiệu nhân với sóng thử của số sóng ấy:
$$ S(\tilde\nu) \propto \sum_k I(\delta_k)\,\cos(2\pi\tilde\nu\delta_k). $$ {#eq:ftr-back}
Ở đây $\delta_k$ là những chỗ mà tín hiệu đã được đọc, ở cả hai phía của cú vọt.
:::

Hãy so nó với @eq:ftr-sum. Hai công thức gần như là một. Tấm gương nhân mỗi màu với một cosin và cộng trên các màu. Bạn nhân với chính cosin ấy và cộng trên các *quãng đường*. Làm cùng một việc hai lần thì đưa bạn trở về.

::: check chk:ftr-trial-wave
@fig:ftr-check-trial có một tín hiệu mới ở chính mười hai chỗ ấy, và một sóng thử.

1. Hãy tính các tích và tổng. Màu này có trong ánh sáng không?
2. Tín hiệu thuộc về một màu duy nhất. Nó có bao nhiêu sóng trọn trong mười hai chỗ, và số sóng của nó là bao nhiêu?
3. Một người bạn được một tổng nhỏ, không bằng 0, cho một màu không có trong ánh sáng. Bạn ấy đã làm tròn mọi con số. Bạn ấy có sai không?
:::

::: figure fig:ftr-check-trial {fig=p5-12-check-trial-wave width=1}
Một tín hiệu, một sóng thử, và một dòng trống cho các tích của bạn. Tính ra.
:::

## Cây thước làm bằng ánh sáng {#sec:ftr-ruler}

Phép cộng cần các số đo ở những *bước bằng nhau* của quãng đường. Nhưng không động cơ nào chạy đều. Làm sao cái máy biết gương của nó đang ở đâu, chính xác đến một phần của micrômét?

Nó hỏi một ánh sáng. Một chùm đỏ mảnh có màu đã biết đi qua chính tấm tách chùm ấy và chính hai tấm gương ấy. Nó chỉ có một màu, nên tín hiệu của nó là một sóng đều đặn không dứt (@fig:ftr-red). Mỗi lần nó đến cùng một điểm trên sóng của mình, máy đọc đầu dò hồng ngoại một lần. Nếu gương vội, các vạch đến nhanh hơn, và các bước vẫn bằng nhau. Ánh sáng đỏ được nhốt kín trong vỏ máy, và chẳng bao giờ ai phải nhìn nó: nắp cứ để đóng.

::: figure fig:ftr-red {fig=p5-12-laser-counts-the-way width=1}
Một chùm sáng đỏ đo quãng đường của gương. Mỗi sóng của tín hiệu đỏ cho một lần đọc tín hiệu hồng ngoại. Hình vẽ phỏng, không đúng tỉ lệ.
:::

Đó cũng là lí do vì sao vị trí trong một phổ như thế tốt đến vậy. Cây thước không làm bằng thép, thứ dài ra khi căn phòng ấm lên. Nó là một sóng ánh sáng, và độ dài của sóng ấy người ta biết đến nhiều chữ số.

Nhưng các bước của cây thước đặt ra một giới hạn. Muốn biết một sóng thì cần *hai số đo*: một cho lên và một cho xuống. Nếu nó dao động nhanh hơn, nó trốn vào giữa các số đo và hiện ra ở một chỗ sai, như một sóng chậm hơn mà thật ra không có (@der:wav-nyquist).

::: law law:ftr-points-per-wave (Mỗi sóng hai số đo) {evidence=xp:ftr-gas-library lean="none: một vòng trọn là 1, điều mà thư viện Mathlib có"}
Một tín hiệu được đọc mỗi bước $\Delta\delta$ một lần chỉ cho vị trí đúng đến
$$ \tilde\nu_\text{lớn nhất} = \frac{1}{2\,\Delta\delta}. $$ {#eq:ftr-points}
Một tấm lọc phải giữ mọi ánh sáng có số sóng cao hơn giới hạn này không cho đến đầu dò.
:::

::: example ex:ftr-largest-wavenumber (Thang đo kéo đến đâu?)
Ánh sáng đỏ có 15 798 sóng trong một xentimét, đo trong chân không. Cứ mỗi sóng ấy, máy đọc một lần. Bạn tin được phổ của nó đến số sóng nào? Nó cần bao nhiêu số đo cho 4,15 cm quãng đường?

**Lời giải.** Mỗi bước là $1/15\,798$ cm, tức là 0,633 µm. Vậy
$$ \tilde\nu_\text{lớn nhất} = \tfrac12\times\qty{15798}{}\ \mathrm{cm^{-1}} = 7899\ \mathrm{cm^{-1}}. $$
Bậc đầu tiên của mọi dao động nằm dưới 4500 cm⁻¹, nên chỗ còn đủ rộng. Các số đo: $4{,}15\times15\,798$, khoảng 65 500.

*Sáu mươi nghìn điểm là từ đây mà ra.* F5 Chương 7 có 7901 cm⁻¹ cho chính ánh sáng đỏ này. Ở đó người ta dùng độ dài sóng trong không khí, 632,8 nm. Trong không khí, một sóng ngắn hơn trong chân không một chút, ba phần mười nghìn, và trong mỗi xentimét có thêm vài sóng. Các số sóng trong bảng là số sóng trong chân không.
:::

## Từ tín hiệu thô đến dải phổ {#sec:ftr-to-the-band}

Bây giờ hãy làm việc ấy với tín hiệu ở đầu chương. Lần này có bốn bước (@fig:ftr-to-hcl).

::: figure fig:ftr-to-hcl {fig=p5-12-from-raw-to-hcl width=1}
Từ tín hiệu thô đến dải của hydrogen chloride. Đầu tiên là tín hiệu, rồi ánh sáng ở từng số sóng khi có chất khí, và mảnh, xám ở phía sau là ánh sáng ấy khi không có chất khí, rồi tỉ số của hai cái, và cuối cùng là độ hấp thụ. Các mảnh phóng to cho thấy một cặp sinh đôi. Tính ra với mọi điểm.
:::

1. *Hai tín hiệu.* Máy ghi một tín hiệu với chất khí và một tín hiệu với cái ống rỗng.
2. *Hai lần cộng.* Máy tính hỏi từng màu, trong cả hai tín hiệu. Cái thu được chưa phải là cái bạn quen thấy trong sách. Nó là ánh sáng đến được đầu dò: đường cong của thanh nóng, bị tấm tách chùm và đầu dò uốn đi, với những vết cắt mảnh ở chỗ có chất khí. Người ta gọi nó là một *phổ một chùm* (single beam).
3. *Một tỉ số.* Máy tính chia đường cong có chất khí cho đường cong không có, từng màu một. Thanh nóng biến mất, tấm tách chùm biến mất, đầu dò biến mất. Còn lại là phần $I/I_0$ mà *chất khí* cho đi qua.
4. *Một logarit.* [[absorbance|Độ hấp thụ]] là $-\log_{10}(I/I_0)$. Bây giờ bạn so được các độ cao với một lượng chất.

Thật tiếc nếu có người chỉ cho bạn xem bức hình cuối cùng! Phổ là thứ được *làm ra*, không phải được chụp lại. Đó không phải là lí do để nghi ngờ nó. Bước nào cũng đi ngược lại được, và không có gì được thêm vào. Nhưng ở mỗi bước, có người đã chọn một điều: ống rỗng nào, bao nhiêu điểm, kết thúc tín hiệu ra sao. Hai mục tiếp theo nói về những lựa chọn này.

(Công thức của bước thứ hai cần tín hiệu ở cả hai phía của cú vọt. Nhiều máy ghi một phía và dùng nó hai lần. Trong một cái máy thật, hai phía hơi khác nhau, vì một tấm tách chùm thật làm mỗi màu chậm lại một lượng riêng. Một phép hiệu chỉnh nhỏ lo việc ấy, và chúng tôi bỏ qua nó.)
