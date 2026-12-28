---
title: Kho phải trả
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/03-the-store-pays.md
source_hash: a10fedab
translator: agent:vi-2026-12
reviewed_by: ""
---

Mẫu trên bàn của bạn không cô lập. Nó trao đổi năng lượng với cái cốc, cốc với bàn, và bàn với căn phòng. Vậy ta không đếm một đám đông nữa. Ta nhìn vào *một* phân tử, và gọi mọi thứ còn lại là cái kho. (Các sách khác gọi nó là "bể nhiệt".)

Phân tử và kho gộp lại thì cô lập. Với cả hai, giả thiết của Chương 1 đúng: mỗi cách của toàn bộ có cùng một xác suất (@law:thr-equal-ways). Bây giờ hãy hỏi phân tử ở một trạng thái cho trước, có năng lượng $\varepsilon$, thường xuyên đến đâu. Khi ấy kho có ít đi một năng lượng $\varepsilon$. Và ứng với mỗi cách của kho có một cách của toàn bộ, vì phân tử ngồi ở đúng một trạng thái và không có gì để sắp xếp.

::: law law:bol-store (Kho quyết định) {lean="none: suy ra trong một dòng từ giả thiết rằng mọi cách có cùng một xác suất"}
Một phân tử tiếp xúc với một cái kho, và toàn bộ có năng lượng $E$. Xác suất tìm thấy phân tử ở *một* trạng thái $i$ tỉ lệ với số cách của kho:
$$ p_i \propto W_\text{kho}(E - \varepsilon_i). $$
:::

Hãy đọc chậm, vì điều này lật ngược câu chuyện quen thuộc của ta. Ta hay nói phân tử nằm ở dưới thấp vì ở đó dễ chịu. Ở đây phân tử không có tiếng nói nào. Ở một trạng thái thấp, nó để lại nhiều năng lượng hơn cho kho, và kho có nhiều năng lượng hơn thì có nhiều cách hơn. Trong @fig:bol-the-store-pays, bạn thấy hoá đơn cho ba bậc.

::: figure fig:bol-the-store-pays {fig=p6-02-the-store-pays width=1}
Một phân tử cạnh một cái kho. Mỗi khi phân tử lên một bậc, kho trả một gói và mất một phần số cách của mình. Các cột là số cách còn lại, cho một kho lớn có một gói cho mỗi chỗ. Ở đây kho được vẽ nhỏ.
:::

## Một cái kho năm chỗ {#sec:bol-store-of-five}

Kho mất bao nhiêu? Hãy đếm cho một kho nhỏ. Nó có năm chỗ với các gói bằng nhau, và tất cả có năm gói. Phân tử lấy 0, 1, 2 gói hoặc nhiều hơn.

::: example ex:bol-small-and-large-store (Một kho nhỏ và một kho lớn)
Một kho có $N$ chỗ và $M$ gói thì có $(N+M-1)!/(M!\,(N-1)!)$ cách. Với năm chỗ và 5, 4, 3, 2, 1, 0 gói, đó là 126, 70, 35, 15, 5 và 1. Vậy gói thứ nhất để lại $70/126 = 0{,}556$ số cách, và gói thứ hai để lại $35/70 = 0{,}500$ của phần ấy.

| Phân tử lấy gói thứ | 1 | 2 | 3 | 4 |
| ----------------------------- | ------: | ------: | ------: | ------: |
| 5 chỗ, 5 gói | 0,556 | 0,500 | 0,429 | 0,333 |
| 20 chỗ, 20 gói | 0,513 | 0,500 | 0,487 | 0,472 |
| 100 chỗ, 100 gói | 0,5025 | 0,5000 | 0,4975 | 0,4949 |
| 1000 chỗ, 1000 gói | 0,5003 | 0,5000 | 0,4997 | 0,4995 |

*Nhìn lại.* Kho nhỏ nghèo đi sau mỗi gói, và gói sau làm nó thiệt hơn gói trước. Kho lớn thì chẳng nhận ra gì. Lần nào nó cũng mất một nửa số cách.
:::

::: figure fig:bol-bigger-store {fig=p6-02-bigger-store width=1 interactive=bigger-store}
Phần số cách mà kho giữ lại khi phân tử lấy một gói, rồi gói thứ hai, thứ ba và cứ thế. Bốn cỡ kho, kho nào cũng có một gói cho mỗi chỗ.
:::

Trong @fig:bol-bigger-store, các chấm của kho lớn nhất nằm trên một đường nằm ngang. Ta chỉ cần có thế. Một cái kho lớn mất *cùng một phần số cách cho mỗi đơn vị năng lượng*, và điều này giải được câu đố của mục trước. Khi phân tử nhảy qua hai đơn vị, phần ấy bị mất hai lần.

## Phần ấy có một cái tên: nhiệt độ {#sec:bol-temperature}

Một kho có một gói cho mỗi chỗ thì mất một nửa số cách. Kho có ba gói cho mỗi chỗ mất một phần tư. Kho chỉ có một gói cho cả nghìn chỗ mất 999 phần trong 1000. Vậy phần bị mất cho biết kho giàu đến đâu. Kho giàu chỉ nhún vai, còn kho nghèo thì gần như phá sản.

Nghe giống như nóng và lạnh, và đúng là thế. P3 có những lời chính xác. Ở thể tích cố định, $\mathrm{d}U = T\,\mathrm{d}S$ (@eq:gib-fundamental), nên $1/T$ là độ dốc của entropy theo năng lượng. Với $S = k\ln W$, câu ấy trở thành một câu nói về số cách.

::: definition def:bol-temperature (Nhiệt độ, theo phép đếm)
Ở thể tích cố định
$$ \frac{1}{kT} = \frac{\partial \ln W}{\partial U}. $$ {#eq:bol-temperature}
Nói bằng lời: $1/(kT)$ là phần số cách mà một vật được thêm cho mỗi đơn vị năng lượng nhỏ nó nhận vào, hoặc mất đi cho mỗi đơn vị nó đưa ra.
:::

::: example ex:bol-what-a-joule-buys (Một gói làm căn phòng mất bao nhiêu)
Lấy một gói $u = \qty{1e-23}{J}$ từ một căn phòng ở $T = \qty{298.15}{K}$. Logarit của số cách của phòng giảm đi
$$ \frac{u}{kT} = \qty{0.00243}{}. $$
Vậy căn phòng mất 0,24 % số cách. Với một kho ở 10 K, cũng gói ấy lấy mất 7,0 % số cách, còn với một kho ở 1000 K thì chỉ 0,07 %.

*Nhìn lại.* Số cách của một căn phòng là một con số có hơn $10^{23}$ chữ số. Mất 0,24 % thì nó vẫn khổng lồ. Điều quan trọng là tỉ lệ, không phải phần còn lại. @fig:bol-hot-and-cold so sánh hai cái kho.
:::

::: figure fig:bol-hot-and-cold {fig=p6-02-hot-and-cold-store width=1}
Hai cái kho cho đi cùng một gói năng lượng. Kho lạnh mất một nửa số cách, kho nóng mất một phần trăm.
:::

Bây giờ bạn nói được điều gì xảy ra khi hai vật chạm nhau. Một gói đi từ A sang B. A mất một phần số cách, và B được thêm một phần. Nếu phần B được nhiều hơn phần A mất thì sau khi chuyển có nhiều cách hơn, và nhiệt đi từ A sang B. Nhiệt dừng lại khi một gói làm A mất đúng bằng phần nó đem lại cho B. *Nhiệt độ bằng nhau là giá bằng nhau.* Nó không có nghĩa là năng lượng bằng nhau.

P2 còn để ngỏ một trường hợp: hai chất rắn có các gói cỡ khác nhau (@sec:why-equal-temperature). Cho A có 100 chỗ với gói một đơn vị, và B có 100 chỗ với gói hai đơn vị. Cả hai có 200 đơn vị. @fig:bol-two-stores-touch cho thấy phép đếm.

::: figure fig:bol-two-stores-touch {fig=p6-02-two-stores-touch width=1}
Hai chất rắn có gói khác nhau chia nhau 200 đơn vị năng lượng. Trái: logarit của số cách của cả hai gộp lại. Phải: phần số cách mà mỗi chất rắn giữ lại khi cho đi hai đơn vị. Chỗ hai đường cắt nhau chính là chỗ tổng ở bên trái đạt đỉnh.
:::

Phép đếm có đỉnh ở 118 đơn vị trong A và 82 trong B. Chúng có số chỗ bằng nhau mà năng lượng thì không. Nhưng hãy nhìn cái giá. Với một đơn vị, A giữ lại 0,544 số cách, nên với hai đơn vị là $0{,}544^2 = 0{,}30$. Với một gói hai đơn vị, B giữ lại 0,29. Hai mẫu 100 chỗ thì chỉ khớp nhau được đến thế. @exr:bol-two-kinds nhờ bạn tìm cái đỉnh ấy bằng bút chì.

## Từ những phần bằng nhau đến số e {#sec:bol-to-e}

Còn một bước nữa. Nếu mỗi đơn vị năng lượng nhỏ làm kho mất cùng một phần, thì sau một gói lớn còn lại bao nhiêu? Hãy cắt gói lớn ra từng miếng. Giả sử giá của cả gói là "một", khi trả bằng những miếng nhỏ. Vậy hai miếng thì mỗi miếng giá một nửa, mười miếng thì mỗi miếng một phần mười, và một trăm miếng thì mỗi miếng một phần trăm. @fig:bol-exponential theo dõi phần còn lại.

::: figure fig:bol-exponential {fig=p6-02-exponential-from-equal-shares width=1}
Trả cùng một cái giá bằng 2, 4, 10 và 100 miếng. Mỗi miếng lấy phần của nó từ những gì còn lại. Càng nhiều miếng, các điểm càng đến gần đường cong trơn.
:::

Miếng nào cũng lấy phần của nó từ những gì *còn lại*, nên kho không bao giờ cạn về không. Sau hai lần một nửa còn $0{,}5\times0{,}5 = 0{,}25$. Sau bốn lần một phần tư còn 0,316, sau mười lần một phần mười còn 0,349, và sau một trăm lần một phần trăm còn 0,366. Dãy ấy dừng ở $\mathrm{e}^{-1} = 0{,}368$. Con số $\mathrm{e}$ đi vào hoá học từ đây: một cái giá được trả bằng những miếng thật nhỏ.

::: law law:bol-share-per-step (Mỗi đơn vị năng lượng một tỉ lệ) {lean="none: giới hạn của một kho lớn, trong bài đã kiểm tra bằng phép đếm"}
Một phân tử tiếp xúc với một kho lớn ở nhiệt độ $T$. Xác suất tìm thấy nó ở *một* trạng thái có năng lượng $\varepsilon_i$ là
$$ p_i \propto \mathrm{e}^{-\varepsilon_i/(kT)}. $$ {#eq:bol-factor}
Biểu thức $\mathrm{e}^{-\varepsilon/(kT)}$ là **thừa số Boltzmann**. Phân bố của một đám đông tuân theo nó là **phân bố Boltzmann**.
:::

::: derivation der:bol-factor (Thừa số suy ra từ cái kho) {lean="none: phép tính vi phân với một giới hạn, kho được coi là lớn"}
1. Xác suất tỉ lệ với $W_\text{kho}(E-\varepsilon)$. Hãy viết logarit, vì logarit của số cách thì dễ bảo.
2. Theo @eq:bol-temperature, mỗi đơn vị năng lượng đi ra làm logarit giảm $1/(kT)$:
$$ \ln W_\text{kho}(E-\varepsilon) = \ln W_\text{kho}(E) - \frac{\varepsilon}{kT}. $$
3. Điều này đúng khi $T$ của kho không đổi trong lúc nó trả, nên kho phải lớn.
4. Lấy hàm mũ:
$$ W_\text{kho}(E-\varepsilon) = W_\text{kho}(E)\;\mathrm{e}^{-\varepsilon/(kT)}. $$
Thừa số thứ nhất như nhau cho mọi trạng thái của phân tử. Phần còn lại là thừa số Boltzmann.
:::

Vậy thừa số ấy là *số cách chia cho số cách*. Đó là phần số cách mà kho còn giữ khi đã trả cho phân tử. Hãy nhớ câu này, vì nó là câu hay bị đánh rơi. Smith, Mountcastle và Thompson đã hỏi sinh viên về thừa số này, và nhiều người không nối nó với số cách [@smith2015]. (Chúng tôi chỉ đọc phần tóm tắt.)

F1 đã đi con đường này trong năm dòng (@der:cha-boltzmann). Vậy có gì mới? Các bậc không cần bằng nhau, kho có thể là bất cứ thứ gì, và $T$ không lấy từ nhiệt kế. Nó được định nghĩa bằng phép đếm.

## Kho nào cũng được {#sec:bol-any-store}

Có phải điều này chỉ đúng với những kho gồm các chỗ và các gói? Hãy lấy một chất khí có $N$ nguyên tử. Theo @eq:one-gas-entropy, ở thể tích cố định, entropy của nó tăng theo $\tfrac32Nk\ln T$, còn năng lượng thì tỉ lệ với $T$. Vậy số cách của nó tỉ lệ với $E^{3N/2}$. Trông chẳng giống dấu chấm và vạch chút nào. Cho một phân tử lấy năng lượng $kT$ từ chất khí ấy. Hàm mũ nói rằng còn lại $\mathrm{e}^{-1} = 0{,}3679$ số cách.

| Số nguyên tử trong kho | 2 | 5 | 10 | 100 | 1000 |
| -------------------- | -----: | -----: | -----: | -----: | -----: |
| Phần số cách còn lại | 0,296 | 0,342 | 0,355 | 0,3666 | 0,3678 |

Với mười nguyên tử, kho lệch 4 %, và với một nghìn thì không ai thấy được nữa. Kho có thể là một chất khí, một tinh thể, một cốc nước hay bàn tay đang cầm cái cốc. Phân tử không có cách nào biết đó là thứ gì.

## Vặn nhiệt độ {#sec:bol-turn}

Với hai trạng thái đơn, thừa số chung mất đi.

::: law law:bol-ratio (Hai trạng thái) {lean="none: thương của định luật ngay trước nó"}
Với hai trạng thái đơn $i$ và $j$ của một phân tử, hoặc của một đám đông các phân tử như nhau,
$$ \frac{n_j}{n_i} = \mathrm{e}^{-(\varepsilon_j-\varepsilon_i)/(kT)}. $$ {#eq:bol-ratio}
Nếu một mức có nhiều trạng thái cùng năng lượng thì phải đếm từng trạng thái.
:::

Chỉ có *hiệu* của các năng lượng là quan trọng. Bạn đặt mốc không ở đâu cũng được, và ta đặt nó ở mức thấp nhất của phân tử. Với một mol, hãy viết $R$ thay cho $k$, và năng lượng tính bằng J/mol.

::: example ex:bol-one-kilojoule (Khoảng cách một, năm và mười kilôjun)
Một trạng thái nằm cao hơn một trạng thái khác $\Delta E = \qty{5}{kJ/mol}$. Ở $T = \qty{300}{K}$
$$ \mathrm{e}^{-\Delta E/(RT)} = \qty{0.135}{}. $$
Vậy cứ một trăm phân tử ở dưới thì có 13 hoặc 14 phân tử ở trên. Cũng phép tính ấy cho các khoảng cách và nhiệt độ khác:

| Khoảng cách | 100 K | 300 K | 1000 K | 3000 K |
| ----------- | ------: | ------: | ------: | ------: |
| 1 kJ/mol | 0,300 | 0,670 | 0,887 | 0,961 |
| 5 kJ/mol | 0,0024 | 0,135 | 0,548 | 0,818 |
| 10 kJ/mol | $6\times10^{-6}$ | 0,018 | 0,300 | 0,670 |

*Nhìn lại.* Mười kilôjun ở 3000 K cho cùng một con số với một kilôjun ở 300 K. Chỉ thương của hai đại lượng là đáng kể.
:::

::: figure fig:bol-share-and-temperature {fig=p6-02-share-of-ways-and-temperature width=1}
Thừa số Boltzmann của ba khoảng cách theo nhiệt độ. Đường nào cũng bắt đầu từ không, và không đường nào lên đến một.
:::

@fig:bol-share-and-temperature có hai đầu đáng nhìn. Khi lạnh, tất cả nằm ở trạng thái thấp nhất. Đó lại là định luật thứ ba (@law:why-third-law). Khi nóng, các trạng thái trở nên đông *như nhau*, nhưng trạng thái trên không bao giờ vượt trạng thái dưới. Thêm nhiệt thì đám đông đều hơn. Nhiệt không lật ngược được nó. Bạn có thể tự vặn nhiệt độ trong @fig:bol-temperature-slider.

::: figure fig:bol-temperature-slider {fig=p6-02-temperature-slider width=1 interactive=temperature-slider}
Một trăm phân tử trên một cái thang có các bậc bằng nhau, và một trăm trên các mức 0, 1 và 3, ở ba nhiệt độ. Nhiệt độ được cho bằng $kT$, lấy một bậc làm đơn vị.
:::

::: check chk:bol-which-is-hotter
@fig:bol-check-hotter có hai mẫu của cùng một loại phân tử. Mẫu nào nóng hơn? Và bạn phải biết thêm điều gì để nói nó nóng *bao nhiêu*?
:::

::: figure fig:bol-check-hotter {fig=p6-02-check-which-is-hotter width=1}
Hai mẫu của cùng một loại phân tử. Các cột là tỉ lệ số phân tử ở năm mức đầu tiên.
:::
