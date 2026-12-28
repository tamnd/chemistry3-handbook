---
title: Nhìn bằng electron
source: content/M3-materials-chemistry/03-how-to-look-inside/03-seeing-with-electrons.md
source_hash: d28b1af3
translator: agent:vi-2026-12
reviewed_by: ""
---
## Chỗ ánh sáng phải dừng lại {#sec:lok-light-stops}

Lá thư thứ hai là một bức ảnh xám. Trước khi đọc nó, hãy hỏi vì sao nó xám, và vì sao không ai lấy chiếc kính hiển vi quen thuộc có đèn và thấu kính.

Ánh sáng là sóng, và sau thấu kính, một sóng tụ lại thành một đốm nhỏ chứ không bao giờ thành một điểm. Hai điểm sáng quá gần nhau cho hai đốm nhoè vào nhau thành một. Với một thấu kính, khoảng cách nhỏ nhất còn phân biệt được vào khoảng

$$d_\mathrm{min} = \frac{\qty{0.61}{}\,\lambda}{n\,\sin\alpha}$$ {#eq:lok-smallest-distance}

Ở đây $\alpha$ là nửa góc của hình nón ánh sáng mà thấu kính nhận vào, còn $n$ là chiết suất của thứ nằm giữa thấu kính và vật. Con số 0,61 dành cho hai điểm cạnh nhau. Sách khác viết 0,5, dành cho dãy sọc mảnh nhất [@wikipediatem2026]. Đừng tranh cãi về nó: quy tắc này nói lên một cỡ, không nói đến chữ số thứ ba.

::: figure fig:lok-two-stripes {fig=m3-03-two-stripes-too-close width=1}
Hai điểm sáng qua cùng một thấu kính. Ở trên, chúng cách nhau gấp đôi mức mà @eq:lok-smallest-distance đòi hỏi. Ở giữa, chúng nằm đúng giới hạn, và ở dưới là một nửa giới hạn. Bên phải là độ sáng dọc theo đường đi qua cả hai điểm, bên trái cũng thế nhưng vẽ bằng các sắc xám. Mô hình dùng đốm sáng của một thấu kính tròn.
:::

Hãy lấy ánh sáng lục, 550 nm. Lấy thấu kính tốt nhất có dầu ở phía trước, và cho $n\sin\alpha$ bằng 1,4. Khi đó $d_\mathrm{min} = 0{,}61 \times 550/1{,}4 = \qty{240}{nm}$, khoảng một phần tư micrômét.

Bạn muốn phóng to bức ảnh bao nhiêu cũng được. Cái bạn nhận được là một vệt mờ to hơn.

Có hai lối ra. Một là làm thấu kính tốt hơn: nhưng $\sin\alpha$ không bao giờ vượt quá 1, và với chất lỏng thì $n$ chỉ khoảng 1,5. Vậy lối này đã đóng. Hai là làm cho sóng ngắn đi.

## Một sóng mà bạn chọn được {#sec:lok-electron-wave}

Một electron đang chạy có bước sóng, $\lambda = h/p$. Điện áp làm nó chạy nhanh, và điện áp là một cái núm trên máy. Vặn núm là bạn chọn sóng cho mình.

::: derivation (Bước sóng đứng sau một điện áp) {lean="none: một bước dùng một định luật vật lí, trong hoá học không có gì để chứng minh"}
Một electron chạy qua điện áp $U$ thì nhận được năng lượng $eU$. Với electron chậm, năng lượng này là $p^2/2m_\mathrm{e}$, nên $p = \sqrt{2m_\mathrm{e}eU}$.

Electron trong kính hiển vi không chậm. Ở 200 000 vôn, chúng chạy bằng 70 phần trăm tốc độ ánh sáng, và ở đó quy tắc đơn giản về năng lượng không còn đúng. Thuyết tương đối có quy tắc đúng: động lượng tuân theo $p^2c^2 = (eU)^2 + 2eU\,m_\mathrm{e}c^2$. Chia cho $c^2$ rồi đưa số hạng cũ ra ngoài:

$$p^2 = 2m_\mathrm{e}eU\left(1 + \frac{eU}{2m_\mathrm{e}c^2}\right).$$

Bây giờ đặt nó vào $\lambda = h/p$:

$$\lambda = \frac{h}{\sqrt{2m_\mathrm{e}eU\left(1 + \dfrac{eU}{2m_\mathrm{e}c^2}\right)}}$$ {#eq:lok-electron-wave}

*Kiểm tra lại.* Với điện áp nhỏ, dấu ngoặc bằng 1, và quy tắc cũ trở lại. Với điện áp cực lớn, số hạng đầu trong $p^2c^2$ thắng, và $\lambda = hc/eU$, đúng là quy tắc của ánh sáng.
:::

Khi thay các hằng số vào và tính điện áp bằng vôn, công thức ngắn đủ để bỏ túi:

$$\lambda = \frac{\qty{1226.4}{pm}}{\sqrt{U\,(1 + U/1\,022\,000)}}$$ {#eq:lok-pocket}

::: figure fig:lok-wave {fig=m3-03-wave-of-an-electron width=1}
Bước sóng của một electron theo điện áp, tính ra. Đường nét đứt bỏ qua dấu ngoặc. Cho đến vài chục nghìn vôn, không ai thấy khác biệt. Cả hai trục đi theo bước mười lần.
:::

::: example ex:lok-electron-wave (Hai cái máy)
*Bước sóng của electron là bao nhiêu ở 15 kV, như trong nhiều ảnh quét, và ở 200 kV, như trong ảnh chiếu qua lát mỏng?*

*Tính.* Với 15 000 V: $1226{,}4/\sqrt{15\,000} = \qty{10.01}{pm}$. Dấu ngoặc là $1 + 15/1022 = 1{,}0147$, và căn của nó là 1,0073. Vậy $\lambda = \qty{9.94}{pm}$.

Với 200 000 V: $1226{,}4/\sqrt{200\,000} = \qty{2.742}{pm}$. Dấu ngoặc là 1,1957, căn của nó là 1,0935, và $\lambda = \qty{2.51}{pm}$.

*Nhìn lại.* Một ion aluminium và oxygen hàng xóm của nó cách nhau khoảng 190 pm. Sóng của máy thứ hai ngắn hơn 75 lần. Nếu chỉ có quy tắc về khoảng cách nhỏ nhất, ta đã có thể dùng nó mà nhìn *vào trong* một nguyên tử.
:::

Ta không làm được thế, và lí do là thấu kính. Thấu kính cho electron là những nam châm có lỗ, và chúng bẻ các tia ở phía ngoài quá mạnh. Vì vậy người ta chỉ dùng một hình nón hẹp quanh chính giữa, với góc khoảng một phần trăm thay cho 1,4. Đặt vào quy tắc: $0{,}61 \times 2{,}51/0{,}01 = \qty{153}{pm}$. Đó là cỡ của một nguyên tử. Vậy kính hiển vi điện tử là một thấu kính kém đi với một sóng cực ngắn, và cả hai cộng lại vẫn hơn ánh sáng cả nghìn lần. Những máy sửa được lỗi của thấu kính đã xuống đến dưới 50 pm [@jiang2018].

## Quét, hay chiếu xuyên qua {#sec:lok-two-ways}

::: definition def:lok-electron-microscope (Kính hiển vi điện tử) {concept=electron-microscope lean="none: tên của một dụng cụ, không có gì để chứng minh"}
**Kính hiển vi điện tử** tạo ảnh bằng một chùm electron nhanh thay cho ánh sáng. Kính hiển vi điện tử *quét* đưa một chùm mảnh đi trên bề mặt, hết hàng này đến hàng khác, và đếm những gì quay về từ mỗi điểm. Kính hiển vi điện tử *truyền qua* chiếu một chùm xuyên qua một lát mỏng, dày chưa đến một phần mười micrômét, rồi các thấu kính tạo ảnh từ những gì ló ra ở phía bên kia.
:::

::: figure fig:lok-two-ways {fig=m3-03-scan-or-shine-through width=1 interactive=scan-or-shine-through}
Hai con đường đến một bức ảnh. Bên trái, một chùm tia đi trên bề mặt và bức ảnh lớn lên từng điểm một. Bên phải, tất cả hiện ra cùng lúc, như một cái bóng. Hãy đi từng bước qua cả hai.
:::

Quét giống như một ngón tay đọc trang giấy trong bóng tối. Ở mỗi điểm nó hỏi: có bao nhiêu quay về? Câu trả lời thành một sắc xám, và bức ảnh là một bảng số. Vì thế nó xám: nó không có màu nào để cho, và khi bạn thấy một bức có nhiều màu thì đã có người tô lên.

Con đường kia giống như một chiếc lá đặt trước cửa sổ. Lát mẫu phải mỏng đến mức electron nhanh xuyên qua được, thường là dưới 100 nm [@wikipediatem2026]. Làm một tấm alumina mỏng đến thế là việc rất nhọc, và những gì rơi ra dọc đường thì mất luôn.

Một câu hỏi quyết định chọn bên nào. *Bề mặt trông ra sao, các hạt to bao nhiêu?* Hãy quét. *Giữa hai hạt có gì, các hàng ion chạy ra sao?* Hãy chiếu qua một lát mỏng.

## Đọc các sắc xám {#sec:lok-reading-grey}

Sáng không có nghĩa là "trắng", và tối không có nghĩa là "đen". Nó có nghĩa là: từ chỗ này có nhiều electron quay về, hoặc có ít.

*Mép thì sáng.* Chùm tia đánh bật những electron chậm ra khỏi chất rắn. Chúng có ít năng lượng đến mức chỉ thoát ra được từ vài nanômét trên cùng [@wikipediasem2026]. Ở chỗ phẳng, chúng có một lối ra. Ở mép, chúng có hai.

::: figure fig:lok-edges {fig=m3-03-edges-look-bright width=1}
Chùm tia đi vào một chỗ phẳng và một chỗ ở mép. Các chấm là electron chậm; những chấm nằm đủ gần một bề mặt thì thoát ra được. Bên dưới là sắc xám trong bức ảnh. Hình vẽ, không theo tỉ lệ.
:::

*Nặng thì sáng.* Một số electron của chùm tia quay ngược lại khi đến gần một hạt nhân và trở về vẫn nhanh. Hạt nhân có điện tích lớn hơn thì làm nhiều electron quay lại hơn. Vậy trong bức ảnh làm từ *những* electron này, hạt có nguyên tử nặng sáng hơn các hàng xóm nhẹ của nó [@wikipediasem2026].

::: figure fig:lok-heavy {fig=m3-03-heavy-looks-bright width=1}
Một vùng, hai bộ đếm. Bên trái, các electron chậm cho thấy biên giới và lỗ. Bên phải, các electron nhanh cho thấy một chất rắn thứ hai có nguyên tử nặng hơn. Vùng này do chúng tôi nghĩ ra.
:::

Với cái tấm của chúng ta còn thêm một chuyện. Nó là chất cách điện, và electron của chùm tia ở lại trên nó. Chỉ một lúc là nó tích điện và đẩy chùm tia ra. Vì vậy người trong phòng thí nghiệm phủ lên mẫu như thế một lớp màng kim loại hoặc carbon trước khi nhìn. Cách này được việc, và nó có một cái giá mà cách đây hai mục nữa bạn sẽ phải trả: thứ gì có trong lớp màng thì sẽ hiện lên ở các vạch tia X.

Bây giờ hãy đọc lá thư thứ hai. Nó cho thấy những hạt vài micrômét có biên giới thẳng, ép sát vào nhau, và đây đó là những lỗ nhỏ sẫm màu. Không có sợi, không có lớp. Đó là một chất rắn từng là bột và đã lớn dính vào nhau. Người ta đo các hạt như thế bằng một đường thẳng cắt qua biên giới, cách làm có ở @sec:spo-line. Còn các hạt ấy làm bằng gì thì bức ảnh không nói. Cũng bức ảnh ấy có thể là của magnesium oxide, hay của một thứ sứ tốt.

::: figure fig:lok-check-picture {fig=m3-03-check-which-picture width=1}
Dành cho @chk:lok-picture. Hai bức ảnh của cùng một cái tấm, do chúng tôi vẽ.
:::

::: check chk:lok-picture
1. Trong @fig:lok-check-picture, bức nào là ảnh quét, bức nào chiếu qua một lát mỏng? Điều gì cho bạn biết?
2. Vạch thước trong bức bên trái dài 5 µm. Các hạt to khoảng bao nhiêu?
3. Trong bức bên trái có một hạt sáng hơn hẳn các hàng xóm, ở giữa cũng như ở mép. Người ta đã dùng bộ đếm nào, và bạn ngờ điều gì?
4. Điện áp tăng từ 50 kV lên 200 kV. Nếu bỏ qua dấu ngoặc thì bước sóng giảm bao nhiêu lần? Dấu ngoặc làm nó giảm nhiều hơn hay ít hơn?
:::
