---
title: Đọc các cột
source: content/A2-structure-determination-by-spectroscopy/02-missing-mass/02-read-the-sticks.md
source_hash: 22d4d87d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một phổ thật {#sec:mas-ethanal}

Empa, một viện nghiên cứu ở Thuỵ Sĩ, đo những vết khí trong không khí. Để nhận ra chúng, viện giữ một bộ sưu tập phổ, mỗi khí tinh khiết một phổ, và cho mọi người dùng tự do [@empaei2025]. @fig:mas-ethanal là phổ của ethanal, $\ce{CH3CHO}$, trong bộ sưu tập ấy. Hãy xem thong thả.

::: figure fig:mas-ethanal {fig=a2-02-ethanal-sticks width=1}
Ethanal, với mọi pic cao ít nhất bằng 3 phần trăm pic cao nhất. Số liệu đo: Empa, bản ghi MSBNK-Empa_Air_Pollution-EAP__ACETALDEHYDE của MassBank, CC BY; chúng tôi vẽ lại các cột từ danh sách.
:::

Hãy đọc từ dưới lên trên. Trục ngang là $m/z$. Mọi ion ở đây mang một điện tích, nên bạn có thể đọc nó như khối lượng của ion, tính bằng u. Chiều cao của một cột cho biết có bao nhiêu ion loại ấy đã đến. Số ion còn tuỳ vào lượng khí đi vào và thời gian đếm, nên tự nó chẳng nói được mấy. Cột cao nhất được gán số 100, và các cột khác được ghi theo phần trăm của nó.

::: definition def:mas-base-peak (Pic cơ sở) {lean="none: tên gọi của cột cao nhất"}
**Pic cơ sở** của một phổ khối lượng là pic cao nhất. Chiều cao của nó được đặt là 100, và mọi chiều cao khác được ghi theo phần trăm của nó.
:::

Trong bài viết, ta ghi một pic kèm chiều cao trong ngoặc. Vậy ethanal có các pic 29 (100), 44 (95), 43 (52), 42 (16), 41 (7), 26 (6), 27 (5) và 28 (4).

Phân tử ở đâu? Hai nguyên tử carbon, bốn hydrogen và một oxygen nặng 44 u. Ở 44 có một cột cao, nhưng không phải cột cao nhất. Mọi thứ ở bên trái nó đều là mảnh. Các ion ở 43 đã mất một nguyên tử hydrogen. Ion ở 29 đã mất 15 u, và $\ce{CHO^+}$ hợp với khối lượng này: liên kết giữa hai nguyên tử carbon đã đứt, và $\ce{CH3}$ đã đi mất. Trong nguồn ion, chuyện này xảy ra nhiều hơn mọi chuyện khác.

Còn cột nhỏ ở 28 thì sao? Mất 16 u thì còn lại 28, chẳng hạn mất một $\ce{CH4}$. Ý này hay, nhưng sai. Hãy giữ câu hỏi ấy đến @sec:mas-empa-compare.

::: check chk:mas-hidden-half
Ethanal vỡ ở giữa hai nguyên tử carbon. Một mảnh là $\ce{CHO}$, mảnh kia là $\ce{CH3}$. Thiết bị này chỉ đếm từ 19 trở lên.

1. Trong phổ bạn thấy mảnh nặng 29 u. Mảnh kia đã rời nguồn ion ở dạng nào?
2. Có thể có những phân tử vỡ sao cho $\ce{CH3^+}$ mang điện tích không? Bạn có thấy chúng ở đây không?
:::

## Ba cái tên trên một phổ {#sec:mas-three-names}

::: figure fig:mas-three-names {fig=a2-02-three-names width=1}
Propane với ba cái nhãn. Hai nhãn nói về khối lượng, một nhãn chỉ nói về chiều cao. Số liệu đo: Empa, bản ghi MSBNK-Empa_Air_Pollution-EAP__PROPANE của MassBank, CC BY; chúng tôi vẽ lại các cột từ danh sách.
:::

Propane, $\ce{C3H8}$, cũng nặng 44 u. Trong @fig:mas-three-names, ion phân tử ở 44 (72). Pic cơ sở ở 29. Và có các mảnh: 43 (72), 41 (37), 39 (42) và những mảnh khác. Mỗi cái tên trong ba cái tên ấy trả lời một câu hỏi khác nhau.

| Tên | Câu hỏi | Propane |
| --- | --- | --- |
| ion phân tử | Pic nào là cả phân tử nguyên vẹn? | 44 |
| mảnh | Những pic nào là mảnh của nó? | 43, 42, 41, 39, 29, 28, 27 |
| pic cơ sở | Pic nào cao nhất? | 29 |

Hai tên đầu cho biết ion *là gì*. Tên thứ ba cho biết nó được đếm nhiều đến đâu. Pic cơ sở có thể là một mảnh, mà cũng có thể là ion phân tử. Chữ "cơ sở" không hề nói rằng phân tử ở đó.

## Trở lại phần dự đoán {#sec:mas-predict}

Bây giờ bạn phân xử được trường hợp chất lỏng tinh khiết có phân tử 72 u và pic cao nhất ở 43. Đó là 2-methylbutane, $\ce{C5H12}$, và bản ghi của nó có 43 (100), 42 (89), 41 (84), 57 (67), 29 (29) và 72 (10) [@empaei2025]. Thiết bị không đo sai, và chất lỏng thì sạch. Cứ mười ion phân tử thì chín hoặc hơn đã vỡ dọc đường. Các ion ở 57 đã mất một $\ce{CH3}$, và các ion ở 43 đã mất một $\ce{C2H5}$.

Vậy một pic cao cho biết ion ấy hay được tạo ra và nó bền. Nó không cho biết phân tử có khối lượng ấy.

## Khi không thấy phân tử {#sec:mas-missing}

Thế thì bạn tìm pic cuối cùng ở bên phải, phải không? Phân tử là thứ nặng nhất trong hộp, nên nó phải ở đó. Nhiều khi cách này đúng. @fig:mas-not-there cho thấy lúc nó không đúng.

::: figure fig:mas-not-there {fig=a2-02-ion-that-is-not-there width=1}
Tetrachloromethane (cacbon tetraclorua). Chỗ của phân tử bỏ trống. Số liệu đo: Empa, bản ghi MSBNK-Empa_Air_Pollution-EAP__CCL4 của MassBank, CC BY; chúng tôi vẽ lại các cột từ danh sách.
:::

Phân tử tetrachloromethane, $\ce{CCl4}$, nặng ít nhất 152 u: 12 của carbon và bốn lần 35. Thiết bị đã đếm đến 300, và ở 152 nó không thấy gì. Những cột cao cuối cùng đứng ở 117 (99,5), 119 (100) và 121 (32). Đó là $\ce{CCl3^+}$, xuất hiện ba lần, vì chlorine có hai đồng vị (Chương 3). Theo những gì danh sách này cho thấy, ion phân tử nào cũng đã mất một nguyên tử chlorine trước khi kịp được đếm.

Nếu bạn chỉ có phổ mà không có tên, bạn có nhận ra không? Hãy lấy nhóm cuối cùng ở bên phải và hỏi ba câu.

1. *Nó có thể là một phân tử không?* Phân tử mà mọi liên kết đều khép kín thì có số vòng và liên kết đôi $D$ là số nguyên. Với $\ce{CCl3}$, @eq:ske-unsaturation cho $D = (2 + 2 - 3)/2 = \tfrac{1}{2}$. Không có nửa cái vòng nào cả. Vậy manh mối này loại trừ việc 117 là phân tử. Nó là một mảnh, và đã từng có thứ gì đó nặng hơn.
2. *Pic kế bên trái có thể sinh ra từ nó không?* Một ion có thể mất 1 u (một nguyên tử hydrogen), 15 u ($\ce{CH3}$) hoặc 18 u (nước). Nhưng không mảnh nào gồm carbon, hydrogen, nitơ và oxygen nặng từ 5 u đến 11 u. Nếu pic cuối cùng cách pic kế nó 8 u thì nó không phải là nơi sinh ra pic kia, hoặc có chỗ nào khác không ổn.
3. *Có nhân chứng nào nói khác không?* Danh sách carbon có thể cho thấy nhiều nguyên tử carbon hơn mức mà khối lượng chứa nổi.

Pic nào qua được cả ba câu hỏi thì vẫn còn trong danh sách. Nó hợp, và chỉ thế thôi. Nếu thiết bị có cách tạo ion nhẹ tay hơn thì kiểm tra được vụ này, và Tập A5 có vài cách như vậy. Một cách gắn thêm một proton vào phân tử và cho ion [M+H]⁺, ion này hiếm khi vỡ.

## Vì sao có phân tử còn nguyên {#sec:mas-fragile}

Ion phân tử cao bao nhiêu là tuỳ cách các nguyên tử nối nhau. Trong @fig:mas-fragile có ba hydrocarbon đứng thành hàng.

::: figure fig:mas-fragile {fig=a2-02-fragile-to-tough width=1}
Ion phân tử của decane, methylbenzene và benzene, tô bằng màu của nhân chứng. Mọi pic khác đều nhạt. Số liệu đo: Empa, các bản ghi DECANE, TOLUENE và BENZENE của MassBank, CC BY; chúng tôi vẽ lại các cột từ các danh sách.
:::

Decane là một mạch có chín liên kết giữa các nguyên tử carbon. Đứt một liên kết là hai mảnh văng ra hai phía, và phân tử không còn nữa. Ion phân tử của nó có 11 phần trăm. Trong benzene, các nguyên tử carbon làm thành một vòng. Đứt một liên kết của vòng thì ion vẫn liền một khối, với cùng khối lượng. Hơn nữa, các electron giữa những nguyên tử của vòng trải ra khắp vòng, nên thiếu một electron thì mỗi liên kết chỉ yếu đi một chút. Ở đây ion phân tử cũng chính là pic cơ sở. Methylbenzene (toluen) có một vòng với một nhánh ngắn: ion phân tử của nó có 56, còn pic cơ sở ở 91 đã mất một nguyên tử hydrogen.

Từ đó có một quy tắc áng chừng. Ion phân tử cao thì hợp với phân tử có vòng. Ion phân tử thấp, hoặc không thấy, thì hợp với phân tử mạch hở, và cũng hợp với một liên kết yếu ở chỗ rẽ nhánh hoặc ở một nguyên tử nặng.

::: figure fig:mas-find-m {fig=a2-02-check-find-m width=1}
Cho câu hỏi bên dưới. Ba phổ đo được: A là fluorobenzene, $\ce{C6H5F}$, B là chlorobenzene, $\ce{C6H5Cl}$, và C là trichloromethane (clorofom), $\ce{CHCl3}$. Số liệu đo: Empa, các bản ghi FLUOROBENZENE, CHLOROBENZENE và CHCL3 của MassBank, CC BY; chúng tôi vẽ lại các cột từ các danh sách.
:::

::: check chk:mas-find-m
Hãy xem @fig:mas-find-m. Lần này các công thức đã cho sẵn.

1. Tính khối lượng của mỗi phân tử với các đồng vị nhẹ nhất: 12, 1, 19 cho fluorine và 35 cho chlorine.
2. Cột nào là ion phân tử trong A, trong B và trong C?
3. Trong B, cột cuối cùng không phải là cột bạn đã tính. Nó có thể là gì?
4. Với phổ nào trong ba phổ, một người mới học, cứ lấy cột cao cuối cùng làm phân tử, sẽ sai nhiều nhất?
:::

Tất cả đều là số liệu trong một bộ sưu tập, và không có số nào là lí do để mua chất ấy. Tetrachloromethane độc khi nuốt, khi hít và khi dính vào da, benzene có thể gây ung thư, và trichloromethane độc khi hít phải [@pubchem2026]. Bạn làm việc với danh sách, còn cái chai thì ở lại với những người có quyền dùng nó.
