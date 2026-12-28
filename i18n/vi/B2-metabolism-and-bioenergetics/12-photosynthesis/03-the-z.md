---
title: Chữ Z
source: content/B2-metabolism-and-bioenergetics/12-photosynthesis/03-the-z.md
source_hash: 6f0a259e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta làm cho chiếc lá điều mà Chương 10 đã làm cho hơi thở. Ta lấy cái thang thế và xem từng chất mang đứng ở đâu. Trên cao là những chất mang thích cho electron đi. Dưới thấp là những chất giữ chúng thật chặt. Electron tự nó đi *xuống* và cho năng lượng Gibbs. Nó chỉ đi *lên* khi có ai đó trả.

## Xa bao nhiêu? {#sec:psn-uphill}

::: example ex:psn-uphill (Từ nước đến NADPH)
*Câu hỏi.* Đưa các electron của hai phân tử nước đến NADP⁺ thì cần bao nhiêu năng lượng Gibbs? Và mỗi electron một photon thì có trả nổi không?

*Cái thang.* Cặp O₂ và H₂O đứng ở $+\qty{0.82}{V}$, còn cặp NADP⁺ và NADPH ở $-\qty{0.32}{V}$, cả hai ở pH 7 [@johnson2016photosynthesis]. Đường đi lên là 1,14 V.

*Cái giá.* Một mol electron tốn $96{,}5 \times 1{,}14 = \qty{110}{kJ}$. Một O₂ thả ra bốn electron, vậy là 440 kJ cho một mol O₂.

*Cái ví.* Mỗi electron một photon 680 nm thì mang đến 176 kJ. Số này lớn hơn 110 kJ. Hai photon mang đến 352 kJ.

*Hãy nhìn kết quả.* Theo sổ sách thì một photon là đủ. Nhưng chiếc lá dùng hai. Vì sao nó trả gấp đôi?
:::

Câu trả lời nằm ở mục trước. Một photon chỉ nâng được 1,8 V khi không mất gì cả. Nhưng các điện tích phải tách ra thật nhanh, và việc ấy phải trả giá. Chỗ trống để lại phải kéo được electron ra khỏi nước, và muốn thế nó phải khát hơn oxygen nhiều. Chất mang ở trên cùng phải cho được electron cho NADP⁺, và muốn thế nó phải đứng cao hơn NADP⁺. Và dọc đường phải chuyển một ít H⁺, nếu không thì chẳng có ATP. Một photon đỏ không trả nổi cho ngần ấy thứ. Hai photon thì được.

## Hai lần nâng và hai cú rơi {#sec:psn-two-lifts}

::: definition def:psn-z-scheme (Sơ đồ Z) {lean="none: một định nghĩa"}
**Sơ đồ Z** là đường đi của các electron từ nước đến NADPH, vẽ trên cái thang thế. Nó có hai lần nâng nhờ ánh sáng, ở quang hệ II và ở quang hệ I, và giữa hai lần ấy là một cú rơi. Đặt nằm nghiêng, nó trông như chữ Z.
:::

::: figure fig:psn-letter-z {fig=b2-12-letter-z interactive=ride-the-z width=1}
**Đưa một electron từ nước đến NADPH.** Hai lần nâng và hai cú rơi. Các dấu tô kín là số đo hoặc tính từ số đo. Dấu để trống của plastoquinone do chúng tôi đặt vào giữa hai chất bên cạnh, vì chúng tôi chưa đọc được giá trị nào cho nó.
:::

Hãy đi theo một electron trong @fig:psn-letter-z.

*Nó rời nước.* Chỗ trống ở P680 đứng ở khoảng $+\qty{1.25}{V}$ [@shevela2023]. Trong một tế bào sống, không có gì khác khát electron đến thế. Electron từ nước, ở $+\qty{0.82}{V}$, rơi vào đó. (Bốn electron ra khỏi hai phân tử nước bằng cách nào mà không có tai nạn thì là chuyện của @sec:psn-cluster.)

*Lần nâng thứ nhất.* Một photon đến từ ăng-ten. Electron đi lên 1,82 V, đến khoảng $-\qty{0.6}{V}$.

*Cú rơi thứ nhất.* Nó đi từ chlorophyll không có magnesium đến *plastoquinone*. Đây là một cái vòng nhỏ có đuôi béo dài, bơi trong tường. Bạn biết người anh em của nó, chất quinone của Chương 10. Nó nhận hai electron và hai H⁺, và cả hai H⁺ đến từ phía ngoài. Rồi nó bơi đến một protein mà bạn cũng biết, người anh em của Phức hệ III. Ở đó nó cho các electron đi, và H⁺ của nó được thả *vào bọng*. Các electron đi tiếp đến *plastocyanin*, một protein nhỏ màu xanh lam có một ion đồng, ở $+\qty{0.37}{V}$ [@wikipediaplastocyanin2026].

*Lần nâng thứ hai.* Quang hệ I cũng đã mất một electron, và plastocyanin lấp chỗ trống. Một photon thứ hai nâng electron lên khoảng $-\qty{1.2}{V}$ [@wikipediap7002026]. Đây là chỗ cao nhất trong chương. Trong giới sống khó tìm được chất nào cho electron mạnh hơn.

*Cú rơi thứ hai.* Nó đi đến *ferredoxin*, một protein nhỏ có sắt và lưu huỳnh, ở khoảng $-\qty{0.42}{V}$ [@wikipediaferredoxin2026]. Một enzyme lấy electron của hai ferredoxin rồi đặt chúng lên một NADP⁺, cùng một H⁺ từ bên ngoài. Electron đã đến nơi.

Hãy nhìn hai chỗ trống, và bạn thấy vì sao phải có hai quang hệ. Hệ thứ nhất giỏi ở phía dưới: nó kéo được electron ra khỏi nước. Nhưng sau những bước nhanh để tách điện tích, electron của nó đứng quá thấp, không tới được NADP⁺. Hệ thứ hai giỏi ở phía trên, và với nước thì nó quá yếu. Không một sắc tố nào làm được cả hai việc.

## Sổ sách của ánh sáng {#sec:psn-books-of-light}

Một O₂ cho bốn electron. Mỗi electron được nâng hai lần. Vậy chiếc lá cần ít nhất *tám* photon:

$$ 2\,\ce{H2O} + 2\,\text{NADP}^+ \xrightarrow{\ 8\,h\nu\ } \ce{O2} + 2\,\text{NADPH} + 2\,\ce{H+} . $$ {#eq:psn-light-books}

Đó là lời đáp cho câu hỏi ở những trang đầu. Nếu bạn viết một, có lẽ bạn nghĩ một photon làm ra một O₂. Nếu bạn viết bốn, bạn đã đếm các electron và quên lần nâng thứ hai.

Bây giờ đến H⁺. Bốn H⁺ ở lại trong bọng khi hai phân tử nước bị tháo ra. Và bốn electron đi qua cái protein ở giữa chữ Z. Nó nâng hai H⁺ cho mỗi electron, bằng cùng cái mẹo như Phức hệ III, tức là cho một nửa số electron đi thêm một vòng nữa. Thế là tám. Tổng cộng, mỗi O₂ làm trong bọng có thêm 12 H⁺.

| Cho một O₂ | Số lượng |
| --- | --- |
| Photon | 8 |
| Electron | 4 |
| H⁺ vào bọng, từ nước | 4 |
| H⁺ vào bọng, từ bức tường | 8 |
| NADPH | 2 |

Trong chiếc lá, bức tường là một cái bọng kín nằm trong lục lạp. H⁺ dồn lại *bên trong* bọng, và bánh xe đứng trong tường với cái đầu ở bên ngoài (@fig:psn-sacs). Ở nhiều chỗ, các bọng nằm chồng lên nhau như những đồng xu trong một cuộn. Quang hệ II ngồi trong các chồng này. Quang hệ I và bánh xe ngồi ở chỗ bức tường để trống, vì chúng quá dày, không chen vào giữa được [@johnson2016photosynthesis]. Vì thế các chất mang phải đi lại. Việc này có một mặt tốt: quang hệ I, cái bẫy nhanh hơn, không cướp được ánh sáng của hệ kia.

::: figure fig:psn-sacs {fig=b2-12-sacs-in-stacks width=1}
Các trạm đứng ở đâu. Electron đi dọc bức tường, H⁺ dồn vào các bọng, và ATP được làm ra ở bên ngoài, đúng chỗ xưởng carbon cần đến nó. Hình vẽ.
:::

## Một cái vành mười bốn răng {#sec:psn-fourteen-teeth}

::: example ex:psn-atp-of-light (Có đủ làm đường không?)
*Câu hỏi.* 12 H⁺ làm ra bao nhiêu ATP? Xưởng carbon sẽ đòi 3 ATP đi cùng 2 NADPH.

*Bánh xe.* Trọn một vòng quay làm ra ba ATP, như ở Chương 11. Nhưng cái vành của chiếc lá có 14 răng thay vì tám, và mỗi răng nhận một H⁺. Một ATP tốn $14/3 = 4{,}67$ H⁺.

*Phép tính.* $12/4{,}67 = 2{,}57$ ATP, cùng với 2 NADPH.

*Hãy nhìn kết quả.* Thiếu 0,43 ATP. Tính bằng H⁺ thì dễ thấy. Ba ATP cần 14 H⁺, trọn một vòng quay, mà ta có 12. *Thiếu hai H⁺.*
:::

Mười bốn răng trông như một sự phí phạm (@fig:psn-wheel). Ở cái vành, một con vật được một ATP với 2,7 H⁺, còn chiếc lá trả 4,7. Nhưng số nhẹ cũng có mặt tốt. Nếu ATP tốn 50 kJ/mol, mỗi H⁺ của lá chỉ phải mang 10,7 kJ/mol, còn mỗi H⁺ của con vật phải mang 18,8 kJ/mol. Tính bằng vôn thì đó là 0,11 V so với 0,19 V. Vậy bánh xe của lá vẫn quay khi lực đẩy yếu, vào buổi sáng và dưới trời mây. Chúng tôi nói điều này như một hệ quả của các con số. Còn cái vành có phải vì lí do ấy mà có ngần này răng hay không, thì không ai chứng minh được bằng một phép tính.

::: figure fig:psn-wheel {fig=b2-12-wheel-in-the-leaf width=1}
Hai cái vành nhìn từ trên. Ở cả hai, một vòng quay làm ra ba ATP. Cái vành lớn cần nhiều H⁺ hơn cho một vòng, và mỗi H⁺ được phép yếu hơn.
:::

## Đường vành đai {#sec:psn-ring-road}

Thiếu hai H⁺. Lấy chúng ở đâu ra? Hãy nhìn đỉnh của lần nâng thứ hai. Electron không nhất thiết phải đến NADP⁺. Ferredoxin có thể trả nó về cho plastoquinone, và khi ấy nó rơi thêm một lần, qua cùng cái protein ấy, trở lại quang hệ I (@fig:psn-ring-road). Một electron như thế không làm ra NADPH và không làm ra O₂. Nhưng mỗi vòng nó đưa hai H⁺ vào bọng, và nó tốn một photon.

::: figure fig:psn-ring-road {fig=b2-12-ring-road width=1}
Đường vành đai. Chỉ quang hệ I tham gia. Không có nước nào bị tách và không có NADPH nào được làm ra, nhưng H⁺ thì được nâng.
:::

Vậy một electron trên đường vành đai lấp đầy chỗ thiếu: 14 H⁺, 3 ATP, 2 NADPH, và *chín* photon thay vì tám. Chiếc lá có thể vặn con đường này lên hay xuống, tuỳ nó cần thêm ATP hay thêm NADPH. Trong một chiếc lá thật, con đường này chạy bao nhiêu thì người ta còn tranh luận, và có những lối nhỏ khác góp phần. Con số chín chỉ là số nhỏ nhất làm sổ khớp.

::: check chk:psn-z (Thiếu một thứ ánh sáng)
Một chiếc lá nhận thứ ánh sáng chỉ nâng electron ở quang hệ I. @fig:psn-check-z cho thấy bốn bước. Sau một phút, bước nào vẫn chạy? Có O₂ bay ra không? Chiếc lá còn làm ra ATP không?

::: figure fig:psn-check-z {fig=b2-12-check-z width=1}
Chữ Z thiếu lần nâng thứ nhất.
:::
:::
