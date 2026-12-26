---
title: Một cái dịch, một cái đứng yên
source: content/A1-quantitative-analysis/12-electrodes-in-use/01-one-that-moves-one-that-stays.md
source_hash: e9ef33e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tháo máy đo ra trong đầu. Bạn thấy một que thuỷ tinh, một dây cáp và một cái hộp. Cái hộp là một vôn kế. Nó cũng có thể chỉ điện áp của một cục pin. Vậy thì dù cái que làm gì đi nữa, cuối cùng nó cũng cho ra một điện áp.

## Bốn trạm {#sec:elc-stations}

::: figure fig:elc-stations {fig=a1-12-volt-in-the-middle width=1}
Từ ion đến con số qua bốn trạm, cho một mẫu. Điện cực làm ra trạm thứ hai. Các dung dịch đệm làm ra trạm thứ ba.
:::

@fig:elc-stations vẽ con đường của một số chỉ. Trước hết có một ion trong mẫu, với một hoạt độ nào đó. Nó làm thay đổi một *điện áp*. Đó là điều duy nhất mà điện cực biết về mẫu của bạn. Rồi đến một *đường thẳng*, nó cho biết bao nhiêu milivôn ứng với một đơn vị pH, và điểm 0 ở đâu. Máy giữ đường thẳng này trong bộ nhớ. Với đường thẳng ấy, nó làm ra một *con số* và hiện con số trong ô cửa.

Hãy nhìn trạm thứ ba một lần nữa. Đường thẳng không do điện cực làm ra. Một người đã làm ra nó, bằng hai cái chai, có thể là sáng nay và có thể là mùa hè năm ngoái. Khi người ấy làm dở thì điện cực đúng và con số sai. Cốc nước chanh ở trang đầu bị ghi 2,9 là vì thế.

## Một độ cao cần có bờ {#sec:elc-shore}

Một vôn kế có hai sợi dây. Nó không thể cho bạn biết thế của một vật. Nó cho bạn biết hiệu giữa hai vật.

Chuyện này giống như hai con thuyền trên hồ. Từ con thuyền thứ nhất, bạn nói được lá cờ của con thuyền thứ hai cao hơn bao nhiêu. Khi con số thay đổi, bạn không biết con thuyền nào đã nhấp nhô (@fig:elc-shore). Vì thế bạn đo so với bờ. Bờ có thể cao hay thấp. Nó chỉ cần ở nguyên chỗ của nó.

::: figure fig:elc-shore {fig=a1-12-why-one-must-stay width=1}
Hai độ cao so với nhau, và một độ cao so với bờ. Trong cả hai hình, hiệu lớn lên cùng một lượng. Chỉ ở bên phải bạn mới biết cái nào đã dịch. Các đường cong do chúng tôi đặt ra.
:::

Trong một pin, bờ là một điện cực có thế không phụ thuộc vào mẫu.

::: definition def:elc-reference-electrode (Điện cực so sánh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Điện cực so sánh** là điện cực mà thế của nó giữ nguyên, ở cùng một nhiệt độ, dù cặp điện cực được nhúng vào dung dịch nào.
:::

Cái kia trong cặp trả lời một ion trong mẫu. Tên của nó là *điện cực chỉ thị*. Bạn không cần đọc thế của điện cực so sánh. Không ai hỏi bờ hồ cao hơn mặt biển bao nhiêu. Bạn cần nó đứng yên trong một giờ, và từ dung dịch đệm đến mẫu.

## Một sợi dây có áo {#sec:elc-silver-coat}

Làm thế nào để có một vật giữ nguyên dù gặp gì đi nữa? Bạn cho nó một biển nhỏ của riêng nó.

Hãy lấy một sợi dây bạc. Trong nước, thế của nó đi theo các ion bạc quanh nó, vì nửa phản ứng $\ce{Ag+ + e- <=> Ag}$. Ít ion bạc thì thế thấp. Bây giờ hãy khoác cho sợi dây một lớp áo bằng silver chloride rắn và đặt nó vào một dung dịch potassium chloride đặc. Chất rắn giữ cho tích của bạc và chloride cố định, $a_{\ce{Ag}} \, a_{\ce{Cl}} = K_\mathrm{sp}$. Chloride thì có nhiều, và lượng của nó không đổi. Vậy các ion bạc cũng không đổi được, và thế đứng yên (@fig:elc-silver-chloride).

::: figure fig:elc-silver-chloride {fig=a1-12-silver-with-its-chloride width=1}
Một sợi dây bạc có áo silver chloride trong dung dịch potassium chloride của riêng nó. Khi có gì đó lấy đi các ion bạc, lớp áo cho ra ion mới. Khi có ion bạc được thêm vào, chúng bám lên lớp áo. Hình vẽ.
:::

Giả sử một ít ion bạc bị mất đi. Khi đó chất rắn cho ra ion mới cho đến khi tích trở lại như cũ. Một dòng điện nhỏ lấy bạc ra khỏi lớp áo cũng chẳng làm gì được: áo vẫn còn. Thế chỉ dịch đi khi có người thay đổi lượng chloride. Với \qty{3.5}{mol/L} potassium chloride, điện cực này đứng cao hơn điện cực hydrogen 0,205 V ở 25 °C, và với một dung dịch bão hoà là 0,197 V [@harveyacpotentiometry2026]. Bạn gặp sợi dây ấy trong hầu hết mọi que đo pH. Một loại cũ hơn cũng làm việc như thế với thuỷ ngân và chloride của nó, và được gọi là calomel.

Nhưng biển nhỏ ấy phải chạm vào mẫu ở một chỗ nào đó. Không có chỗ tiếp xúc thì không có mạch điện. Chỗ tiếp xúc là một cái nút nhỏ bằng đá xốp hoặc một khe hẹp, và potassium chloride rỉ qua đó rất chậm. Đó là cầu muối của P2, được làm ngắn hết mức.

Ở cái nút này có một điện áp nhỏ mà không ai yêu cầu. Ở chỗ hai dung dịch gặp nhau, các ion nhanh chạy lên trước còn các ion chậm ở lại phía sau, và trong một lát các điện tích tách khỏi nhau. Nó được gọi là [thế khuếch tán]{.idx}. Giữa hydrochloric acid 0,1 mol/L và muối ăn 0,1 mol/L, nó là 33 mV, vì oxonium chuyển động nhanh hơn sodium nhiều [@harveyacpotentiometry2026]. Potassium và chloride thì nhanh gần bằng nhau. Vì thế, khi trong nút có nhiều potassium chloride thì điện áp này nhỏ đi. Nó không về đến 0, và trong mỗi mẫu nó hơi khác một chút. Yung Chi Wu, William Koch và Richard Durst ở Cục Tiêu chuẩn Quốc gia của Hoa Kỳ gọi cái nút này có lẽ là nguồn khó khăn lớn nhất trong một pin đo pH [@wu1988]. Hãy nhớ đến nó khi cái que đứng trong nước cất (@exr:elc-distilled).

## Quả cầu thuỷ tinh {#sec:elc-ball}

Bây giờ đến sợi dây kia, sợi dây trả lời.

Ở đầu que có một quả cầu bằng thuỷ tinh mỏng, dày chừng 50 µm, bằng bề dày một sợi tóc. Bên trong là một chất lỏng có lượng acid và chloride cố định, và trong đó có một sợi dây bạc thứ hai với lớp áo của nó. Vậy sợi dây này cũng có biển nhỏ của riêng nó và không cảm thấy mẫu. Thứ duy nhất nằm giữa mẫu và biển bên trong này là thuỷ tinh (@fig:elc-inside).

::: figure fig:elc-inside {fig=a1-12-inside-the-probe width=1}
Một que đo pH được cắt dọc. Ở giữa là nửa trả lời, trong vành quanh nó là nửa đứng yên. Cả hai ở trong một thân thuỷ tinh, nên cái que trông như một điện cực. Hình vẽ, và quả cầu thuỷ tinh được vẽ dày hơn thật rất nhiều.
:::

Thuỷ tinh thường là một tấm lưới silicon và oxygen, có các ion sodium trong những cái lỗ của lưới. Thuỷ tinh của quả cầu được làm với nhiều sodium. Một công thức phổ biến có 22 phần trăm sodium oxide và 6 phần trăm calcium oxide [@harveyacpotentiometry2026]. Trong nước, lớp da của nó trương lên, chỉ sâu chừng mười nanômét. Trong lớp da này, các ion sodium rời chỗ của chúng, và các proton từ nước ngồi vào. Khi chất lỏng bên ngoài có nhiều ion oxonium thì nhiều chỗ bị chiếm hơn là khi nó có ít. Mỗi proton trên một chỗ là một điện tích dương trên lớp da (@fig:elc-ball-views).

::: figure fig:elc-ball-views {fig=a1-12-three-views-glass-ball width=1}
Quả cầu thuỷ tinh, ba cách nhìn. Bạn thấy một quả cầu ướt. Trên lớp da của nó, các proton ngồi vào những chỗ trong thuỷ tinh, bên ngoài nhiều hơn bên trong. Đường thẳng có một điện áp cho sự chênh lệch ấy.
:::

Bên trong cũng xảy ra đúng như thế, và ở đó lượng acid không bao giờ thay đổi. Vậy có hai lớp da với số proton khác nhau, và giữa chúng có một điện áp. Không proton nào đi xuyên qua thuỷ tinh. Cũng không electron nào. Chỉ một ít ion phải chuyển chỗ cho đến khi có điện áp, chừng một trăm triệu (@exr:elc-how-many). Trong một giọt nước muối loãng, số ion còn nhiều hơn mười nghìn triệu lần. Rồi mọi thứ đứng yên, và máy có thể đọc.

Có thể thật không? Thuỷ tinh mỏng, nhưng vẫn là thuỷ tinh. Điện trở của nó là hàng chục đến hàng trăm megaôm [@wu1988]. Một vôn kế thường sẽ lấy nhiều dòng điện đến mức điện áp sụp xuống. Vì vậy máy đo pH là một hộp điện tử chứ không phải một cây kim trên một cái lò xo.

::: check chk:elc-who-moves
@fig:elc-check-moves có hai pin.

1. Trong mỗi pin, điện cực nào đứng yên, và điện cực nào trả lời? Nó trả lời cái gì?
2. Trong pin A, có người thêm muối ăn vào mẫu. Điện áp có thay đổi không?
3. Trong pin B, điện cực so sánh đã rỉ mất một nửa lượng potassium chloride, và nước đã vào thay. Thế của nó đi lên hay đi xuống?
4. Một sinh viên nói: "Điện cực có dấu cộng là điện cực trả lời." Với pin A, điều ấy có đúng không? Và với mọi dung dịch trong pin A?
:::

::: figure fig:elc-check-moves {fig=a1-12-check-who-moves width=1}
Dùng cho phần kiểm tra. Hai pin với mẫu của chúng. "So sánh" là sợi dây bạc có áo trong potassium chloride 3,5 mol/L. Trong pin A, cái nút của nó chứa đầy potassium nitrate.
:::
