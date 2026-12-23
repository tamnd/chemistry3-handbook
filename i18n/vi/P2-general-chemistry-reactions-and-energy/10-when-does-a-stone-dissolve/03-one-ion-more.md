---
title: Thêm một ion
source: content/P2-general-chemistry-reactions-and-energy/10-when-does-a-stone-dissolve/03-one-ion-more.md
source_hash: c69e8a10
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong phòng thí nghiệm, một nhà hoá học lắc silver chloride với nước rồi để cho lắng. Lớp nước phía trên chất rắn trắng thì trong. Người ta rót một ít nước ấy sang một chiếc cốc sạch. Bây giờ một nhúm muối ăn rơi vào, và nước đang trong thì hơi đục đi.

Muối ăn tan tốt, vậy vẩn đục ấy không phải là muối ăn. Thứ duy nhất khác có trong cốc là silver chloride, mà không ai thêm bạc vào. Một thứ tan được đi vào, và một thứ khác rơi ra.

## Tích số phải giữ nguyên {#sec:sto-common}

Hãy xem lại tấm bản đồ, lần này cho bạc và chloride. Cốc nước đang ở trên đường cong. Muối ăn mang chloride tới, và chỉ chloride thôi, nên điểm ấy đi thẳng sang phải và rời khỏi đường cong. Bây giờ tích số quá lớn. Số ion quay về chất rắn nhiều hơn số ion rời nó, cứ mỗi ion bạc đi kèm một ion chloride, và điểm ấy trượt xuống theo đường nghiêng 45 độ cho đến khi lại nằm trên đường cong (@fig:sto-common-ion-slide).

::: figure fig:sto-common-ion-slide {fig=p2-10-common-ion-slide width=1}
Silver chloride sau khi thêm một nhúm muối. Cả hai trục tính bằng phần triệu mol trong một lít. Phần chloride thêm vào đẩy cốc nước sang phải, và chất rắn rơi xuống đưa nó về lại đường cong, ở một chỗ có ít bạc hơn.
:::

Ở chỗ mới, nước giữ nhiều chloride hơn trước, nên phải giữ ít bạc hơn. Đó là [hiệu ứng ion chung]{.idx}: khi muối và nước có chung một ion, muối ấy tan ít đi.

::: derivation der:sto-common-ion (Độ tan khi đã có sẵn một ion)
Trước khi silver chloride tan, trong nước đã có chloride với nồng độ $x$. Sau đó $s$ tan thêm. Lượng bạc là $s$, lượng chloride là $x + s$, cả hai là những con số không có đơn vị:
$$ s\,(x + s) = K_\mathrm{sp}. $$ {#eq:sto-common}
Nghiệm dương là
$$ s = \frac{-x + \sqrt{x^2 + 4K_\mathrm{sp}}}{2}. $$
Hãy thử hai đầu. Với $x = 0$, nó cho $\sqrt{K_\mathrm{sp}}$, như trước. Khi $x$ lớn hơn $\sqrt{K_\mathrm{sp}}$ rất nhiều, chữ $s$ nhỏ bé trong ngoặc không còn góp được gì, và
$$ s \approx \frac{K_\mathrm{sp}}{x}. $$ {#eq:sto-excess}
Công thức ngắn này lúc nào cũng cho kết quả hơi quá lớn, vì nó bỏ $s$ ra khỏi ngoặc.
:::

::: lean der:sto-common-ion
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng phương trình có đúng một nghiệm dương, chính là nghiệm bạn thấy ở đây. Nó cũng kiểm tra rằng thêm ion $x$ thì muối luôn tan ít đi, và $K_\mathrm{sp}/x$ luôn quá lớn. Nó chấp nhận sẵn rằng không có gì khác lấy các ion đi. Phần còn lại của mục này cho thấy khi điều ấy không đúng thì chuyện gì xảy ra.
:::

::: example ex:sto-agcl-salt (Silver chloride trong nước muối)
Lấy $x = 1{,}0 \times 10^{-4}$, khoảng 6 mg muối ăn trong một lít. Khi đó
$$ s = \frac{\qty{1.8}{} \times 10^{-10}}{\qty{1.0}{} \times 10^{-4}} = \qty{1.8}{} \times 10^{-6}. $$
Trong nước tinh khiết là $1{,}3 \times 10^{-5}$. Chỉ một lượng muối rất nhỏ đã làm lượng bạc giảm đi bảy lần.
:::

Như vậy một lời hứa của Chương 2 được giữ. Trong @ex:sol-chalk còn lại 2,50 mmol calcium trong 75 mL, tức $x = 0{,}0333$. Bên cạnh nó có thể còn bao nhiêu carbonate? Với hằng số của chương này là $3{,}3 \times 10^{-9}/0{,}0333 = 1{,}0 \times 10^{-7}$. Máy tính ở Chương 2 tìm được $1{,}5 \times 10^{-7}$ với hằng số cũ hơn. Dư một ion thì đuổi ion kia ra khỏi nước, vì tích số phải giữ nguyên.

Các nhà hoá học dùng điều này khi không được để mất chất rắn. Muốn rửa một kết tủa trên giấy lọc, họ lấy thứ nước đã có sẵn một ion của nó.

Nhưng đừng tin @eq:sto-excess đến vô hạn. Nó nói rằng thêm đủ muối thì lượng bạc giảm về không. @fig:sto-common-ion-curve có đường cong tính ra cho đến độ mặn của biển. Lúc đầu lượng bạc giảm đúng như công thức nói. Rồi nó giảm chậm lại, rồi quay ngược lên, và trong nước mặn như nước biển thì bạc tan *nhiều hơn* trong nước tinh khiết. Trong thứ nước ấy có gì đó lấy các ion bạc đi. @sec:sto-chloride sẽ tìm ra nó.

::: figure fig:sto-common-ion-curve {fig=p2-10-common-ion-curve width=0.95}
Toàn bộ lượng bạc tan trong nước nằm trên silver chloride, theo lượng chloride trong nước. Đường đứt nét là @eq:sto-excess. Đường liền tính thêm cả việc chloride làm với một ion bạc, theo các hằng số của Cục Khảo sát Địa chất Mỹ [@ball1991].
:::

## Có rơi xuống không? {#sec:sto-will-it-fall}

Trên bàn có hai chất lỏng trong. Trước khi rót chúng vào nhau, bạn muốn biết: có trắng đục lên không? Ở Chương 2 bạn có một cái bảng ghi "có" và "không". Bây giờ bạn hỏi được là bao nhiêu.

Hãy tính tích các ion như thể chưa có gì xảy ra, ngay sau khi trộn. Đó là thương số phản ứng $Q_\mathrm{r}$ của Chương 5. Chia nó cho hằng số:
$$ \Omega = \frac{Q_\mathrm{r}}{K_\mathrm{sp}}. $$ {#eq:sto-omega}
[Tỉ số bão hoà]{.idx} $\Omega$ này nói nước đang quá bão hoà bao nhiêu lần. @fig:sto-q-over-k cho thấy cách đọc nó.

::: figure fig:sto-q-over-k {fig=p2-10-q-over-k width=1}
Tỉ số bão hoà trên trục logarit. Dưới 1 thì chất rắn tan, ở 1 thì có cân bằng, trên 1 thì chất rắn có thể hình thành. Các điểm là những chất lỏng của chương này, còn hai con sông thì đến trong @lab:sto-rivers.
:::

::: example ex:sto-tap-test (Một giọt để tìm chloride trong nước máy)
Một cốc có 10 mL nước máy, mỗi lít có 20 mg chloride. Một giọt dung dịch silver nitrate \qty{0.10}{mol/L}, 0,05 mL, rơi vào. Nước có đục đi không?

*Sự pha loãng.* Giọt ấy đi vào một thể tích lớn gấp 200 lần nó, nên $[\ce{Ag+}] = 0{,}10 \times 0{,}05/10{,}05 = 5{,}0 \times 10^{-4}$. Chloride hầu như không thay đổi: $0{,}020/35{,}45 = 5{,}6 \times 10^{-4}$.

*Thương số.* $Q_\mathrm{r} = 5{,}0 \times 10^{-4} \times 5{,}6 \times 10^{-4} = 2{,}8 \times 10^{-7}$, và
$$ \Omega = \frac{\qty{2.8}{} \times 10^{-7}}{\qty{1.8}{} \times 10^{-10}} = \qty{1.6}{} \times 10^{3}. $$
Nước quá bão hoà hơn một nghìn lần. Nó đục đi.
:::

Lật ngược câu hỏi lại, bạn có giới hạn của phép thử. Với giọt ấy, muốn $\Omega = 1$ thì cần $[\ce{Cl-}] = 1{,}8 \times 10^{-10}/5{,}0 \times 10^{-4} = 3{,}6 \times 10^{-7}$, tức 0,013 mg trong một lít. Dưới mức này không gì rơi xuống được. Mắt còn cần nhiều hơn thế, vì chất rắn ít như vậy thì không nhìn thấy, và một chất rắn có thể rơi xuống không có nghĩa là nó rơi ngay. Vậy thấy đục là biết có chloride. Còn thấy trong thì chỉ biết là có ít chloride. Silver nitrate làm da đen lại và gây bỏng, nên phép thử này là việc của phòng thí nghiệm.

## Chất nào rơi trước? {#sec:sto-first}

Một dung dịch có chloride và iodide, mỗi ion \qty{0.010}{mol/L}. Các ion bạc đi vào, từng giọt một. Cả hai muối bạc đều hầu như không tan. Chúng có rơi xuống cùng lúc không?

Mỗi chất bắt đầu rơi khi $\Omega$ của riêng nó vượt qua 1. Với iodide, đó là lúc $[\ce{Ag+}] = 8{,}5 \times 10^{-17}/0{,}010 = 8{,}5 \times 10^{-15}$. Chloride thì phải chờ đến $1{,}8 \times 10^{-10}/0{,}010 = 1{,}8 \times 10^{-8}$, nhiều hơn hai triệu lần. Vậy silver iodide màu vàng rơi trước, và cứ thêm một giọt thì iodide trong nước lại ít đi.

Khi hạt chloride đầu tiên rơi xuống thì còn lại bao nhiêu iodide? Lúc đó $[\ce{Ag+}] = 1{,}8 \times 10^{-8}$, và
$$ [\ce{I-}] = \frac{\qty{8.5}{} \times 10^{-17}}{\qty{1.8}{} \times 10^{-8}} = \qty{4.7}{} \times 10^{-9}. $$
Cứ hai triệu phần iodide thì chỉ một phần còn ở trong nước. Hai chất đã tách khỏi nhau. @fig:sto-who-falls-first theo dõi cả hai ion.

::: figure fig:sto-who-falls-first {fig=p2-10-who-falls-first width=0.95}
Chloride và iodide trong cùng một cốc, trong khi lượng ion bạc tự do tăng lên. Đường của mỗi ion nằm ngang cho đến khi muối của nó bắt đầu rơi. Tính từ hai tích số tan, cho những chất rắn không lẫn vào nhau.
:::

Cách này gọi là [kết tủa chọn lọc]{.idx}, và các phòng thí nghiệm đã dùng nó để phân loại kim loại từ rất lâu trước khi có máy móc. Điều kiện ghi dưới hình là quan trọng. Một tinh thể silver iodide thật, lớn lên trong một cốc như thế, có thể nhận vài ion chloride vào trong nó.

## Quá bão hoà mà không có gì rơi xuống {#sec:sto-kidney}

Khi $\Omega$ lớn hơn 1 thì lúc nào cũng có chất rắn chăng? Hãy xem một chất lỏng mà mỗi chúng ta làm ra hằng ngày.

Phần lớn sỏi thận là calcium oxalate, một muối hầu như không tan. Các bác sĩ đo các ion trong nước tiểu 24 giờ của vài nghìn người, có sỏi và không có sỏi, rồi một chương trình tính xem nước tiểu quá bão hoà muối này bao nhiêu lần. @fig:sto-kidney có kết quả [@prochaska2018].

::: figure fig:sto-kidney {fig=p2-10-kidney-stone width=1}
Nước tiểu 24 giờ quá bão hoà calcium oxalate bao nhiêu lần, trong ba nghiên cứu lớn. Xếp mọi người theo thứ tự, mỗi thanh đi từ người ở một phần tư đến người ở ba phần tư của hàng, và vạch bên trong là người đứng giữa [@prochaska2018, Table 2].
:::

Người có sỏi thì con số lớn hơn. Nhưng hãy nhìn những người *không* có sỏi: ở cả ba nhóm, người đứng giữa hàng cũng trên 1. Hơn một nửa số họ đi lại hằng ngày với nước tiểu quá bão hoà, mà không có viên sỏi nào.

$\Omega$ nói điều gì có thể xảy ra, chứ không nói khi nào. Để bắt đầu, vài ion phải gặp nhau và bám lấy nhau cho đến khi thành một tinh thể, và tinh thể đầu tiên ấy mới là chỗ khó. Trong một tinh thể nhỏ, phần lớn các ion nằm ở bề mặt, nơi có ít ion bên cạnh giữ chúng. Vì vậy chỉ khi tinh thể đã đủ lớn thì thêm một ion mới có lợi cho nó. Đây là một ngọn đồi, như những ngọn đồi của Chương 7, và @fig:sto-first-crystal vẽ nó. Nước chỉ hơi quá bão hoà có thể đứng chờ dưới chân đồi hàng giờ hay hàng năm. Một vết xước trên thành cốc hay một hạt bụi làm ngọn đồi thấp đi, còn một tinh thể có sẵn thì xoá luôn ngọn đồi.

::: figure fig:sto-first-crystal {fig=p2-10-first-crystal width=1}
Ngọn đồi trước tinh thể đầu tiên. Một tinh thể nhỏ hơn tinh thể ở đỉnh đồi thì dễ tan rã hơn là lớn lên. Trên một hạt bụi, tinh thể bớt được một phần bề mặt, nên ngọn đồi thấp. Đây là hình phác một ý tưởng: các đường không có số và không thuộc về muối nào.
:::

Trên 1, chất rắn *có thể* hình thành. Khi vượt xa 1, như trong cốc có giọt silver nitrate, bạn không phải chờ lâu.

Còn dưới 1? Phía ấy không có phòng chờ nào cả. Trong nước có $\Omega$ dưới 1, không hòn đá nào tồn tại mãi. Uống nhiều nước là cách dùng giản dị nhất của điều này: nước nhiều gấp đôi thì cả hai ion giảm một nửa, và tích số giảm còn một phần tư.

::: check chk:one-ion-more
1. Bạn thêm sodium nitrate, chứ không phải muối ăn, vào một dung dịch bão hoà silver chloride. Bạn đoán điều gì sẽ xảy ra?
2. Barium sulfate nằm trong nước có \qty{0.010}{mol/L} sodium sulfate. Có bao nhiêu barium tan?
3. Một thứ nước có $\Omega$ bằng 0,2 đối với calcite. Một hạt calcite rơi vào. Chuyện gì xảy ra? Còn trong một thứ nước có $\Omega = 5$ mà không có hạt nào thì sao?
4. Nước nhiều gấp đôi làm $\Omega$ của calcium oxalate, $\ce{CaC2O4}$, còn một phần tư. Với calcium fluoride, $\ce{CaF2}$, thì còn bao nhiêu?
:::
