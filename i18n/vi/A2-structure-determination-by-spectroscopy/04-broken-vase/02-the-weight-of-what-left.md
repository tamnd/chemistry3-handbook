---
title: Khối lượng của mảnh đã rời đi
source: content/A2-structure-determination-by-spectroscopy/04-broken-vase/02-the-weight-of-what-left.md
source_hash: 70dffc72
translator: agent:vi-2026-12
reviewed_by: ""
---

Danh sách của người phụ việc có số 710 g. Anh không ghi "rơi mất 150 g", nhưng bạn đọc ra được, vì bạn biết cả chiếc lọ. Trong phổ cũng vậy. Các pic là những gì ở lại. Manh mối nằm trong khoảng cách giữa chúng.

## Đọc các khoảng cách {#sec:frg-subtract}

::: definition def:frg-neutral-loss (Mảnh trung hoà bị mất) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Mảnh trung hoà bị mất** là mảnh không có điện tích rời khỏi ion khi ion vỡ. Khối lượng của nó bằng khối lượng của ion trước khi vỡ trừ đi khối lượng của ion sau khi vỡ.
:::

::: example ex:frg-hexane (Hexane đã mất gì?)
Phổ của hexane có những pic này, cùng nhiều pic khác: 86 (23), 71 (6), 57 (100), 43 (59) và 29 (34). Công thức của nó là $\ce{C6H14}$, vậy 86 là ion phân tử. Những mảnh nào đã rời đi?

*Trừ từ trên xuống.* Từ 86 đến 71 là 15, một nhóm $\ce{CH3}$. Từ 86 đến 57 là 29, từ 86 đến 43 là 43, và từ 86 đến 29 là 57.

*Gán công thức cho các mảnh.* 29 có thể là $\ce{C2H5}$ hoặc $\ce{CHO}$. Hexane không có oxygen, nên đó là $\ce{C2H5}$. Cũng như thế, 43 là $\ce{C3H7}$, và 57 là $\ce{C4H9}$.

*Kiểm tra bằng khối lượng chính xác.* Máy cho 86,1096 với ion phân tử và 57,0706 với pic cơ sở. Hiệu số là 29,0390. Khối lượng tính được của $\ce{C2H5}$ là 29,0391, của $\ce{CHO}$ là 29,0027. Số thứ nhất khớp.

Vậy pic cơ sở là $\ce{C4H9+}$, và một gốc $\ce{C2H5}$ đã rời đi. @fig:frg-subtract có cả bốn khoảng cách.
:::

::: figure fig:frg-subtract {fig=a2-04-subtract width=1}
Hexane, số đo. Mỗi mũi tên bắt đầu ở ion phân tử và kết thúc ở một pic, và độ dài của nó là phần đã rời đi. Các pic dưới 5 phần trăm được bỏ đi. Bản ghi: Empa trong MassBank, do Begley và những người khác làm, CC BY.
:::

Hãy luôn bắt đầu từ ion phân tử. Khoảng cách giữa hai pic *nhỏ hơn* có thể chẳng có nghĩa gì.

::: pitfall pit:frg-fourteen (Khoảng cách 14 hầu như không bao giờ là một mảnh bị mất)
Từ 71 đến 57, khoảng cách là 14, khối lượng của $\ce{CH2}$. Có phải ion ở 71 đã mất một $\ce{CH2}$ không? Không. Nhóm $\ce{CH2}$ ở giữa mạch treo trên hai liên kết, và bạn không thể rút nó ra bằng một lần đứt. Hai pic này đến từ *hai phân tử khác nhau*. Một phân tử đứt ở liên kết thứ nhất, phân tử kia đứt ở liên kết thứ hai. Lại là chuyện cái kệ đầy lọ: mảnh 570 g không ra đời từ mảnh 710 g.
:::

Cũng có những lần vỡ nhỏ nối tiếp nhau. Một ion ở 57 có thể mất 28 và thành 29. Bạn chỉ được viết một chuỗi như thế khi mỗi bước lấy đi một mảnh thật sự rời đi được.

## Cái thước của các mảnh bị mất {#sec:frg-ruler}

Vẫn những mảnh nhỏ ấy rời đi, hết lần này đến lần khác. Hãy học cái thước ở @fig:frg-loss-ruler như bạn từng học các nốt của một bài hát, tức là bằng cách dùng nó.

::: figure fig:frg-loss-ruler {fig=a2-04-loss-ruler width=1}
Những gì hay rời đi nhất, trên một trục từ 1 đến 81. Dấu đặc là gốc tự do, do một liên kết đứt. Dấu rỗng là cả một phân tử. Ở chỗ hai mảnh có chung một số, chỉ khối lượng chính xác mới tách được chúng. Tính từ khối lượng của các nguyên tử.
:::

| Khoảng cách | Mảnh | Nó gợi ý |
| --- | --- | --- |
| 1 | $\ce{H}$ | một aldehyde, hoặc nhóm $\ce{CH3}$ trên vòng |
| 15 | $\ce{CH3}$ | nhóm $\ce{CH3}$ ở một chỗ tốt |
| 17 | $\ce{OH}$ | một acid |
| 18 | $\ce{H2O}$ | một alcohol |
| 28 | $\ce{CO}$ hoặc $\ce{C2H4}$ | phải đo chính xác |
| 29 | $\ce{CHO}$ hoặc $\ce{C2H5}$ | một aldehyde, hoặc nhóm ethyl |
| 31 | $\ce{CH3O}$ | một methyl ester (este) |
| 35, 37 | $\ce{Cl}$ | sau đó cặp sinh đôi của chlorine biến mất |
| 42 | $\ce{C2H2O}$ hoặc $\ce{C3H6}$ | nhóm ethanoyl trên oxygen, hoặc một mạch |
| 43 | $\ce{C3H7}$ hoặc $\ce{CH3CO}$ | một mạch, hoặc nhóm $\ce{CH3-C=O}$ |
| 45 | $\ce{C2H5O}$ hoặc $\ce{CO2H}$ | một ethyl ester, hoặc một acid |
| 77 | $\ce{C6H5}$ | một vòng benzene |
| 79, 81 | $\ce{Br}$ | sau đó cặp sinh đôi của bromine biến mất |

Cột cuối nói "gợi ý". Khoảng cách 31 gạch bỏ một nghi phạm không có cách nào mất 31. Nó không khép lại vụ án và tuyên bố đó là methyl ester.

Cũng có những khoảng cách vô lí. Không mảnh thường gặp nào có khối lượng từ 3 đến 14. Nếu khoảng cách đầu tiên của bạn là 5 hoặc 11, thì bạn đã lấy nhầm pic làm ion phân tử, hoặc có chất khác bay cùng chất của bạn.

## Chẵn và lẻ {#sec:frg-even-odd}

Đây là một mẹo nhỏ giúp bạn đỡ mất nhiều thời gian. Hãy lấy một phân tử không có nitơ. Khối lượng của nó là số chẵn (Chương 2). Bây giờ hãy xem pic của mảnh là lẻ hay chẵn.

*Một liên kết đứt* thì lấy đi một gốc tự do, như $\ce{CH3}$ với 15 hoặc $\ce{C2H5}$ với 29. Khối lượng của chúng là số lẻ, vì ở chỗ liên kết cũ có một bàn tay để trống. Chẵn trừ lẻ là lẻ. Vậy các ion do một liên kết đứt đứng ở những số *lẻ*: 71, 57, 43, 29.

*Cả một phân tử* rời đi, như $\ce{H2O}$ với 18 hoặc $\ce{C2H4}$ với 28, thì có khối lượng chẵn. Khi ấy ion ở lại có số *chẵn*. Muốn vậy thì đứt một liên kết là chưa đủ. Phải có ít nhất hai liên kết mở ra và một liên kết mới hình thành.

Trong hexane bạn thấy 56 (74), cao gần bằng 57. Khoảng cách đo được là $86{,}1096 - 56{,}0628 = 30{,}0468$, mà $\ce{C2H6}$ có 30,0469. Cả một phân tử ethane đã rời đi. Vậy một pic chẵn mà cao thì nói rằng đã xảy ra chuyện thú vị hơn một vết cắt. Ta ghi nó lại và chờ. Ở @sec:frg-jump, một pic chẵn sẽ giải được một vụ án.

::: remark rem:frg-nitrogen (Có nitơ thì ngược lại)
Phân tử có một nguyên tử nitơ thì có khối lượng lẻ. Một liên kết đứt cho số chẵn nếu nguyên tử nitơ nằm trong ion, và cho số lẻ nếu nó nằm trong mảnh đã rời đi. Các pic đồng vị không tính ở đây: 58 bên cạnh 57 là do một nguyên tử carbon-13.
:::

## Hai cách mất 28 {#sec:frg-28}

Số 28 có thể là carbon monoxide, cũng có thể là ethene (etilen). Cái thứ nhất nói rằng đã có một nhóm $\ce{C=O}$. Cái thứ hai nói rằng đã có một mạch. Đó là hai câu chuyện khác nhau, và số nguyên không biết mình đang kể chuyện nào.

::: example ex:frg-28 (Carbon monoxide hay ethene?)
Hai ion có cùng khối lượng đều mất 28. Một ion mất $\ce{CO}$, ion kia mất $\ce{C2H4}$. Hai pic cách nhau bao nhiêu?

*Cộng các nguyên tử.* Với $\ce{CO}$: $12 + 15{,}9949 = 27{,}9949$ u. Với $\ce{C2H4}$: $24 + 4 \times 1{,}00783 = 28{,}0313$ u. Hiệu số là 0,0364 u.

*Máy có thấy được không?* Điều đó tuỳ khối lượng mà bạn nhìn. Ở gần 72, hiệu số là $0{,}0364/72$, tức 506 ppm. Muốn tách hai pic thì cần năng suất phân giải khoảng $72/0{,}0364 = 2000$, và ở gần 208 thì cần khoảng 5700. Thiết bị làm các bản ghi của ta có 3000. Nó tách được chúng ở 72 nhưng không tách được ở 208.

*Có cần tách không?* Không phải lúc nào cũng cần. Khi chỉ có *một* trong hai pic, đo xem nó đứng ở đâu là đủ. Sai số 5 ppm ở 208 là 0,001 u, còn khoảng cách giữa hai pic lớn gấp 35 lần.
:::

::: figure fig:frg-co-or-ethene {fig=a2-04-co-or-ethene width=1}
Những mảnh có cùng số nguyên, nhìn dưới kính lúp. Bên trái: hai cách mất 28, số tính. Bên phải: hai *ion* cùng mang tên 43, đo trong hexane và trong ethanal. Các bản ghi: Empa trong MassBank, do Begley và những người khác làm, CC BY.
:::

Với các ion cũng phải cẩn thận như thế. Pic 43 của hexane đứng ở 43,0550, và đó là $\ce{C3H7+}$, tính được 43,0542. Pic 43 của ethanal đứng ở 43,0185, và đó là $\ce{CH3CO+}$, tính được 43,0178 (@fig:frg-co-or-ethene). Cả hai phổ đều "có 43". Nếu chỉ có số nguyên, hãy ghi cả hai công thức vào sổ.

::: example ex:frg-acetyls (Hai lần 42)
Một phân tử $\ce{C11H12O4}$ cho các ion ở 208,0730; 166,0624 và 124,0519. (Đây là khối lượng tính được của các ion. Phân tử này sẽ trở lại trong Chương 14, cùng mọi nhân chứng của nó.) Cái gì rời đi, và mấy lần?

*Trừ.* $208{,}0730 - 166{,}0624 = 42{,}0106$, và $166{,}0624 - 124{,}0519 = 42{,}0105$. Cùng một mảnh rời đi hai lần.

*Gọi tên.* Với khối lượng 42 có propene, $\ce{C3H6}$ với 42,0470, và ketene, $\ce{CH2=C=O}$ với 42,0106. Đó là ketene. Propene lệch đi 0,0364 u, đúng bằng hiệu số lúc nãy, vì ở đây cũng là $\ce{CH4}$ thay cho $\ce{O}$.

*Nó nói gì?* Mỗi lần có cả một phân tử rời đi, nên khối lượng vẫn chẵn. Ketene rời khỏi nhóm $\ce{CH3-C(=O)-O}$ gắn trên vòng, và một nguyên tử hydrogen ở lại trên nguyên tử oxygen. Hai lần 42 nói rằng: đã có hai nhóm như thế. Nó không nói chúng ở đâu trên vòng.
:::

::: check chk:frg-losses
@fig:frg-check-losses có các pic của methyl butanoate, $\ce{CH3CH2CH2-CO-O-CH3}$. Ion phân tử ở 102 nhỏ đến mức không có trong danh sách.

1. Ở 87, ở 71, ở 59 và ở 43 thiếu những mảnh nào? Mỗi lần, liên kết nào đã bị cắt?
2. Có hai pic đến từ cùng một liên kết. Hai pic nào?
3. Có một pic mang số chẵn. Khoảng cách là bao nhiêu, và chữ "chẵn" cho bạn biết gì? Bạn chưa cần giải thích thêm.
4. Một người bạn nói rằng 71 mất 28 và cho 43, vậy phải có ethene. Hãy nêu một cách mất 28 khác, và nói làm sao để quyết định.
:::

::: figure fig:frg-check-losses {fig=a2-04-check-losses width=1}
Cho @chk:frg-losses. Năm pic riêng lẻ của methyl butanoate, và chỗ của ion phân tử. Chiều cao lấy từ NIST WebBook [@linstrom2026]; các pic khác được bỏ đi.
:::
