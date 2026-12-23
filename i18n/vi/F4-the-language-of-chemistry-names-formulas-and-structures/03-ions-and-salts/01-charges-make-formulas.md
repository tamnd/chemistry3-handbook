---
title: Điện tích tạo nên công thức
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/03-ions-and-salts/01-charges-make-formulas.md
source_hash: 9b0e9999
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đỏ, hai đen: @fig:sal-three-iron-oxides có ba thứ bột. Thứ nào cũng chỉ gồm sắt và oxygen. Nếu ghi nhãn "oxide sắt" thì cả ba đều đúng, và cái nhãn chẳng giúp được gì.

::: figure fig:sal-three-iron-oxides {fig=f4-03-three-iron-oxides width=1}
Ba oxide của sắt. Trên mỗi ảnh là công thức mà tác giả của ảnh ghi. Bột thứ nhất là chất màu, đỏ như gỉ sắt. Nam châm hút được bột thứ hai. Bột thứ ba hầu như lúc nào cũng thiếu một ít sắt.
:::

Công thức phân biệt được chúng. Một thứ có hai sắt cho ba oxygen, một thứ có ba cho bốn, một thứ có một cho một. Bây giờ hãy nghĩ đến những công thức khác mà bạn có thể viết ra: $\ce{FeO2}$, $\ce{Fe5O}$, $\ce{Fe3O2}$. Không đĩa nào trong hình mang nhãn như thế. Vậy phải có điều gì đó quyết định tỉ lệ nào được phép. Điều gì vậy?

Hãy nhìn vào bên trong bột đỏ, ở phần giữa của @fig:sal-three-views. Bạn thấy hai loại ion, không thấy phân tử nào. Mỗi ion sắt có ba điện tích dương, mỗi ion oxide có hai điện tích âm. Cầm bút chì, bạn hãy đi hết bức hình và cộng các điện tích lại.

::: figure fig:sal-three-views {fig=f4-03-three-views-iron-oxide width=1}
Oxide sắt đỏ dưới ba cách nhìn. Phần giữa là hình vẽ phẳng, và các ion không vẽ đúng tỉ lệ. Trong tinh thể thật, mỗi ion sắt có sáu ion oxide xung quanh, theo cả ba chiều.
:::

Có 12 ion sắt, vậy có $12 \times 3 = 36$ điện tích dương. Có 18 ion oxide, với $18 \times 2 = 36$ điện tích âm. Tổng bằng không. Công thức chỉ nói có vậy: hai với ba, vì $2 \times 3 = 3 \times 2$.

## Muối không mang điện {#sec:sal-neutral}

::: law law:sal-neutral (Muối trung hoà về điện) {lean="none: một định luật rút ra từ thí nghiệm; ước lượng bên dưới cho thấy nó đúng đến mức nào"}
Trong một muối, điện tích của tất cả các ion cộng lại bằng không. Nếu một đơn vị công thức có $p$ ion dương, mỗi ion $a$ điện tích, và $q$ ion âm, mỗi ion $b$ điện tích, thì
$$ p\,a = q\,b. $$ {#eq:sal-neutral}
:::

Bạn có thể hỏi điều này đúng đến mức nào. Một hạt muối có thể thiếu vài ion chloride không? Ta hãy xem khi đó chuyện gì sẽ xảy ra.

::: estimate est:sal-one-in-a-million (Thiếu một ion trong một triệu)
Lấy một hạt muối ăn nặng 2,2 mg, cỡ một khối lập phương cạnh 1 mm. Hạt ấy có khoảng $\qty{2.2e-3}{g} / \qty{58.44}{g/mol} = \qty{3.8e-5}{mol}$ ion sodium, tức là $2{,}3 \times 10^{19}$ ion.

Bây giờ cứ một triệu ion chloride thì lấy đi một ion. Khi đó có $2{,}3 \times 10^{13}$ điện tích dương không còn bạn cặp. Mỗi điện tích là $\const{e}$, nên hạt muối tích điện $\qty{3.6e-6}{C}$.

Quả cầu có cùng thể tích có bán kính 0,62 mm. Điện trường ở mặt quả cầu bằng điện tích chia cho bình phương bán kính, rồi nhân với $\qty{8.99e9}{V.m/C}$. Kết quả là khoảng $\qty{8e10}{V/m}$. Không khí chỉ chịu được đến khoảng $\qty{3e6}{V/m}$, quá mức ấy thì tia lửa điện phóng ra. Điện trường của hạt muối lớn gấp hơn hai mươi nghìn lần. Hạt muối sẽ hút điện tích từ không khí, từ cái thìa, từ tay bạn, cho đến khi không còn thiếu gì nữa.
:::

Vì thế chưa ai từng đổ ra khỏi gói một thứ muối tích điện. Thiếu chỉ một ion trong một triệu đã là quá nhiều. Với tỉ lệ trong công thức, tổng bằng không là đúng bằng không, không lệch một chút nào.

## Hai hàng dài bằng nhau {#sec:sal-tiles}

Bạn có thể nhìn thấy tỉ lệ trước khi tính. Hãy vẽ mỗi ion thành một tấm thẻ, thẻ dài đúng bằng số điện tích. Thẻ dương xếp vào hàng trên, thẻ âm xếp vào hàng dưới. Các thẻ ấy ở trong @fig:sal-charge-tiles. Khi hai hàng kết thúc ở cùng một chỗ thì muối đã xong.

::: figure fig:sal-charge-tiles {fig=f4-03-charge-tiles width=1}
Ion vẽ thành thẻ. Chiều dài của thẻ là điện tích, không liên quan đến kích thước của ion. Sodium và chloride khớp một với một. Calcium cần hai chloride.
:::

Hãy thử với nhôm và oxygen, $\ce{Al^3+}$ và $\ce{O^2-}$. Một thẻ dài 3 nằm trên một thẻ dài 2, và hàng trên thò ra. Thêm một oxide thì hàng dưới lại quá dài, 4 so với 3. Thêm một aluminium, rồi thêm một oxide. @fig:sal-tile-builder cho thấy đến đâu thì dừng. Hai thẻ dài 3 vừa bằng ba thẻ dài 2, và công thức là $\ce{Al2O3}$.

::: figure fig:sal-tile-builder {fig=f4-03-cross-rule-tiles width=1 interactive=ion-tiles}
Xếp aluminium oxide bằng thẻ. Sau mỗi bước, bạn thêm một thẻ vào hàng ngắn hơn. Chỗ đầu tiên mà hai hàng cùng kết thúc cho ra công thức.
:::

Hãy nhìn các con số trong kết quả. Số 3 của aluminium đã sang đứng ở oxygen, và số 2 của oxygen sang đứng ở aluminium. Nhiều sách dạy điều này như một mẹo: bắt chéo các điện tích. Mấy dòng sau đây cho thấy vì sao mẹo ấy đúng, và khi nào thì không.

::: derivation der:sal-cross (Tỉ lệ nhỏ nhất)
Ta tìm các số nguyên nhỏ nhất $p$ và $q$ sao cho $p\,a = q\,b$. Gọi $g$ là ước chung lớn nhất của $a$ và $b$, và viết $a = g\,a'$, $b = g\,b'$. Khi đó $a'$ và $b'$ không còn ước chung nào nữa. Chia @eq:sal-neutral cho $g$:
$$ p\,a' = q\,b'. $$
Vế phải chia hết cho $b'$, nên vế trái cũng vậy. Vì $a'$ và $b'$ không có ước chung, số $p$ phải là bội của $b'$. Lựa chọn nhỏ nhất là $p = b'$, và khi đó $q = a'$:
$$ p = \frac{b}{g}, \qquad q = \frac{a}{g}. $$ {#eq:sal-cross}
:::

::: lean der:sal-cross
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng muối trung hoà đúng vào lúc $p$ và $q$ là cùng một bội của $b/g$ và $a/g$. Vậy có một cặp nhỏ nhất, và mọi cặp trung hoà khác đều lặp lại cặp ấy. Điện tích của các ion được đưa vào như dữ kiện có sẵn. Còn việc công thức ghi cặp nhỏ nhất là một quy ước của ngôn ngữ hoá học, không phải là một kết quả.
:::

Khi $a$ và $b$ không có ước chung thì $g = 1$, và các điện tích đổi chỗ chéo nhau. Với aluminium oxide, $g = 1$, nên $p = 2$ và $q = 3$. Với magnesium oxide, gồm $\ce{Mg^2+}$ và $\ce{O^2-}$, bắt chéo sẽ cho $\ce{Mg2O2}$. Ở đây $g = 2$, và tỉ lệ nhỏ nhất là một với một.

Chia cho $g$ có phải chỉ là thói quen không? @fig:sal-smallest-ratio vẽ một phần tinh thể magnesium oxide. Mỗi ion magnesium (magie) có sáu ion oxide xung quanh, tất cả cách nó một khoảng như nhau. Không có cặp nào đứng riêng, cũng không có nhóm bốn nào. Công thức $\ce{Mg2O2}$ sẽ nói rằng trong tinh thể có một thứ gồm bốn ion. Không có thứ ấy, nên công thức chỉ cho tỉ lệ, không nói gì hơn.

::: figure fig:sal-smallest-ratio {fig=f4-03-smallest-ratio width=1}
Một phần tinh thể magnesium oxide. Có thể cắt công thức ra khỏi hình bằng nhiều cách, và lần nào tỉ lệ cũng là một với một. Các ion được vẽ nhỏ để bạn nhìn xuyên qua được.
:::

::: example ex:sal-aluminium-sulfide (Từ ion đến công thức)
*Nhôm và lưu huỳnh.* Các ion là $\ce{Al^3+}$ và $\ce{S^2-}$. Ở đây $a = 3$, $b = 2$ và $g = 1$. Vậy $p = 2$, $q = 3$, và công thức là $\ce{Al2S3}$. Kiểm tra: $2 \times 3 - 3 \times 2 = 0$.

*Calcium và oxygen.* Các ion là $\ce{Ca^2+}$ và $\ce{O^2-}$. Ở đây $g = 2$, nên $p = 1$ và $q = 1$. Công thức là $\ce{CaO}$, và $1 \times 2 - 1 \times 2 = 0$.

*Magnesium và nitơ.* Với $\ce{Mg^2+}$ và $\ce{N^3-}$ ta có $a = 2$, $b = 3$ và $g = 1$. Công thức là $\ce{Mg3N2}$. Kiểm tra: $3 \times 2 - 2 \times 3 = 0$.
:::

Trong công thức, ion dương đứng trước, và ta không viết các điện tích. Chúng đã triệt tiêu nhau, và người đọc nào biết các ion đều tự thêm lại được.

## Các điện tích từ đâu ra {#sec:sal-usual}

Tất cả những điều trên cần một dữ kiện: điện tích của mỗi ion. Với các nhóm chính, bảng tuần hoàn cho bạn biết điều đó, như @fig:sal-ion-charges cho thấy. Nguyên tử nhóm 1 (nhiều sách ghi là nhóm IA) mất một electron, nhóm 2 mất hai, nhôm mất ba. Ở phía bên kia, fluorine (flo) và cả nhóm của nó nhận một electron, oxygen và lưu huỳnh nhận hai, nitơ nhận ba.

::: figure fig:sal-ion-charges {fig=f4-03-ion-charges width=1}
Điện tích thường gặp của ion các nhóm chính, và của ba kim loại hầu như lúc nào cũng tạo cùng một ion: bạc, kẽm và cadmium (cađimi). Bảng để trống các ô khác, vì phần lớn các nguyên tố ấy không tạo ion đơn giản, hoặc tạo nhiều hơn một ion. Sắt là một trong số đó.
:::

Lí do nằm ở năng lượng của các electron, và Tập P1, Chương 9 giải thích điều đó cho muối ăn. Ở đó bạn cũng tìm thấy những điều mà chương này dùng lại: liên kết ion là gì, và vì sao trong tinh thể không có phân tử NaCl. Để gọi tên, bạn chỉ cần biết bảng ấy hoặc biết đọc nó.

::: pitfall
Con số trong công thức và con số ở ion nói hai điều khác nhau. Trong $\ce{Al2O3}$, số 2 nhỏ đếm ion aluminium. Trong $\ce{Al^3+}$, số 3 ở trên đếm điện tích. Dấu cộng hay dấu trừ luôn đi với điện tích, không bao giờ đi với số lượng.
:::

## Nơi số nguyên không còn đúng {#sec:sal-not-whole}

Hãy nhìn lại bột thứ ba trong @fig:sal-three-iron-oxides. Ta viết FeO, một với một. Năm 1933, hai nhà nghiên cứu dùng tia X khảo sát các mẫu của oxide này. Thành phần của chúng đi từ $\mathrm{Fe_{0{,}911}O}$ đến $\mathrm{Fe_{0{,}944}O}$ [@jette1933]. Vậy cứ 1000 ion oxide thì chỉ có từ 911 đến 944 ion sắt.

Như thế có trái với @law:sal-neutral không? Nếu ion sắt nào cũng có hai điện tích thì có. Trong tinh thể thật, một số ion có ba. Cứ hai ion $\ce{Fe^3+}$ làm thay việc của ba ion $\ce{Fe^2+}$, và để trống một chỗ. Tổng điện tích vẫn bằng không. Điều không còn đúng là niềm hi vọng của ta rằng tỉ lệ luôn gồm những số nguyên nhỏ. Với phần lớn các muối thì đúng là vậy, còn FeO là công thức của một tinh thể lí tưởng.

::: check chk:charges
1. Viết công thức muối của $\ce{K+}$ và $\ce{S^2-}$, và muối của $\ce{Al^3+}$ và $\ce{F-}$.
2. Có người viết $\ce{Ca2O2}$ cho calcium oxide. Các điện tích cộng lại bằng không. Vậy sai ở đâu?
3. Ion $\ce{X^3+}$ tạo muối với chloride. Mỗi $\ce{X^3+}$ ứng với bao nhiêu ion chloride, và vì sao X to hay nhỏ cũng không quan trọng?
4. Một mẫu magnesium chloride có $6 \times 10^{20}$ ion chloride. Trong đó có bao nhiêu ion magnesium?
:::
