---
title: Một muối cho một loại thuốc
source: content/O2-organic-chemistry-ii/12-amines/03-a-salt-for-a-medicine.md
source_hash: a9ae5d28
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại chiếc đĩa. Giờ bạn biết rằng nguyên tử nitơ của trimethylamine có một cặp electron tự do, và bạn đôi của nó có con số 9,80. Điều này nói gì về một giọt nước chanh? Và nó liên quan gì đến nhà thuốc?

## Phần nào là tự do? {#sec:amn-free-share}

Một amine trong nước lúc nào cũng là hai thứ cùng một lúc: một số phân tử có proton, một số thì không. pH quyết định mỗi loại có bao nhiêu.

::: derivation der:amn-free-share (Phần tự do) {lean="none: two lines of algebra from the balance of an acid"}
Gọi amine tự do là B và bạn đôi của nó là BH⁺. Bạn đôi là một acid, và hằng số của nó là
$$ K_\mathrm{a} = \frac{[\ce{B}]\,[\ce{H3O+}]}{[\ce{BH+}]}. $$

*Bước thứ nhất.* Đưa hai dạng về một vế rồi lấy mười luỹ thừa các logarit, như trong @der:buf-ratio:
$$ \frac{[\ce{BH+}]}{[\ce{B}]} = \frac{[\ce{H3O+}]}{K_\mathrm{a}} = 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}. $$

*Bước thứ hai.* Phần $f$ của amine tự do là B chia cho cả hai cộng lại. Chia cả trên lẫn dưới cho $[\ce{B}]$:
$$ f = \frac{[\ce{B}]}{[\ce{B}] + [\ce{BH+}]} = \frac{1}{1 + 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}}. $$ {#eq:amn-free}

*Kiểm tra.* Nếu pH bằng p$K_\mathrm{a}$ thì luỹ thừa là $10^0 = 1$ và $f$ là một nửa. Nếu pH tăng thì luỹ thừa nhỏ đi và $f$ tiến về 1. Trong một chất lỏng có ít proton, amine tự do, và đó đúng là điều bạn đoán sẽ gặp.
:::

::: figure fig:amn-free-ph {fig=o2-12-free-against-ph width=1 interactive=free-and-salt}
Phần tự do của ba loại thuốc theo pH. Ba đường cong có cùng một dáng và đứng ở ba chỗ. Đường nào cũng đi qua một nửa ở nơi pH bằng con số của bạn đôi. Trên màn hình, bạn thay đổi được pH và bạn đôi.
:::

Hãy nhìn dáng của các đường trong @fig:amn-free-ph. Mọi thay đổi xảy ra trong một cửa sổ hẹp, khoảng hai đơn vị ở mỗi bên của con số. Ngoài cửa sổ ấy, amine gần như toàn là muối hoặc gần như toàn là tự do. Nhưng "gần như toàn bộ" không phải là "toàn bộ", và phần còn lại nhỏ bé có thể mới là phần quan trọng.

::: example ex:amn-lemon (Một giọt trên con cá)
*Bạn đôi của trimethylamine có 9,80 [@iupac2026]. Nước chanh có pH từ 2,0 đến 2,6 [@fda2007]. Phần nào của amine là tự do ở pH 7,0, và phần nào ở pH 2,5?*

*Hãy đoán trước.* Phần ấy sẽ giảm còn một nửa, còn một phần trăm, hay còn ít hơn nữa?

*Ở pH 7,0.* Luỹ thừa là $10^{9{,}80 - 7{,}0} = 10^{2{,}80} = 631$, và
$$ f = \frac{1}{1 + 631} = \qty{0.0016}{}. $$
Đó là 0,16%. Trong khoảng 630 phân tử có một phân tử tự do. Bạn ngửi thấy cá nhờ phân tử ấy.

*Ở pH 2,5.* Luỹ thừa là $10^{7{,}30} = \qty{2.0e7}{}$, nên trong hai mươi triệu phân tử có một phân tử tự do. Phần ấy là 0,000005%.

*Tỉ số.* $\qty{1.58e-3}{} / \qty{5.0e-8}{} \approx \qty{32000}{}$. Cái bay vào không khí chỉ đến từ dạng tự do. Nếu mọi điều khác như nhau, phía trên đĩa có ít hơn khoảng ba mươi nghìn lần.

*Kiểm tra.* Từ pH 7,0 đến 2,5 là 4,5 đơn vị, và $10^{4{,}5} = \qty{32000}{}$. Ở xa con số của mình, amine mất một hệ số mười cho mỗi đơn vị.
:::

::: figure fig:amn-lemon-numbers {fig=o2-12-lemon-in-numbers width=1}
Cùng một lượng trimethylamine ở hai pH. Trước khi có chanh, trong 630 phân tử có một phân tử tự do, và nó rời nước được. Khi có chanh thì trong hai mươi triệu mới có một. Không phân tử nào bị phá huỷ.
:::

Đừng coi con số 32 000 là một lời hứa. Trên một chiếc đĩa thật, nước chanh trộn với cá, và cá nhận lấy một phần acid. Vì thế ở chỗ hai thứ chạm nhau, pH cao hơn pH của nước chanh. Còn có những phân tử khác có mùi, và không phải tất cả đều là amine. Chanh lại có mùi mạnh của riêng nó. Con số ấy cho biết hướng đi và cho thấy còn rộng chỗ đến đâu. Mũi nhận ra được bao nhiêu trong đó là câu hỏi cho bài thực hành ở nhà.

## Hộp thuốc nói gì {#sec:amn-hydrochloride}

Hãy lấy một hộp thuốc mua ở nhà thuốc và đọc dòng chữ nhỏ. Ở đó thường có một cái tên gồm hai phần, và chữ thứ hai là *hydrochloride*.

::: figure fig:amn-packet {fig=o2-12-packet-says-hydrochloride width=1}
Một hộp thuốc do chúng tôi nghĩ ra, cho một amine mà chúng tôi không nêu tên. Chữ thứ nhất là amine. Chữ thứ hai nói rằng trên nó có một proton, và một ion chloride đi cùng.
:::

Bây giờ bạn đọc được chữ này (@fig:amn-packet). Một amine đã nhận một proton của hydrogen chloride, HCl. Nó là một ion mang dấu cộng, và bên cạnh nó có một ion chloride. Cả hai gộp lại là một muối. Hơn hai trăm chất trong cuốn sách về thuốc của châu Âu mang chữ ấy [@wikipediahydrochloride2026].

Nó có ích gì? Lại là chuyện quả chanh.

- *Amine tự do* thường là một chất dầu hoặc một chất rắn mềm. Nó trộn tốt với chất béo và kém với nước, nếu phần carbon của nó lớn.
- *Muối* gồm các ion. Nó là một chất rắn thường để được lâu hơn, và nó thường trộn với nước tốt hơn nên vào các chất lỏng trong ruột dễ hơn [@wikipediahydrochloride2026].

Vậy chữ ấy cho bạn biết chất nằm *trong hộp* ở dạng nào. Nó không nói chất ấy ở dạng nào trong cơ thể bạn. Việc đó do một thứ khác quyết định, và bạn biết là gì.

Đây là điểm dễ bỏ sót. Trong máu, pH luôn được giữ ở 7,4 (@sec:buf-blood-ph). Một amine đi vào dưới dạng muối và một amine đi vào dưới dạng tự do, sau một khoảnh khắc, có cùng một cân bằng ở đó. Trong cả hai trường hợp, @eq:amn-free cho biết phần tự do, và công thức ấy hỏi pH và con số của bạn đôi. Nó không hỏi chất ấy đã đến bằng cách nào.

## Một bức tường chất béo {#sec:amn-wall-of-fat}

Mỗi tế bào của cơ thể bạn có một lớp da mỏng. Phần trong của lớp da này làm bằng những mạch dài của chất béo, và nó chỉ dày vài nanômét. Ion không thích ở đó. Trong nước, quanh nó có một đám đông phân tử nước, còn trong chất béo nó sẽ phải đứng một mình không có chúng.

::: figure fig:amn-wall {fig=o2-12-wall-of-fat width=1}
Hình vẽ đầu tiên về một bức tường chất béo giữa hai nơi có nước. Amine tự do đi qua. Ion ở lại trong nước. Khi một phân tử tự do đã đi, một trong các ion cho proton của mình đi và thế vào chỗ ấy.
:::

Một loại thuốc phải đi từ bên này sang bên kia cần cả hai dạng. Nó cần dạng muối để nước chở đi. Nó cần dạng tự do để lách qua chất béo (@fig:amn-wall). Và một proton duy nhất là việc thay áo giữa hai dạng ấy.

::: example ex:amn-blood (Dự đoán của bạn)
*Một loại thuốc là amine, và bạn đôi của nó có 9,0. Phần nào là tự do trong dạ dày, ở pH 1,5, và phần nào trong máu, ở pH 7,4?*

*Trong dạ dày.* $f = 1/(1 + 10^{7{,}5}) = \qty{3.2e-8}{}$. Đó là 0,000003%, một phân tử trong ba mươi triệu.

*Trong máu.* $f = 1/(1 + 10^{1{,}6}) = 1/40{,}8 = 0{,}025$. Đó là 2,5%, một phân tử trong bốn mươi.

*Vậy* phần tự do trong máu lớn hơn gần 800 000 lần. Một amine đi qua thành dạ dày rất kém.

*Hai chất khác trong máu.* Bạn đôi có 8,0 thì cho 20%. Pyridine, với 5,23, tự do đến 99%.

*Kiểm tra.* Chất thứ nhất cách con số của mình 7,5 đơn vị, và $10^{-7{,}5} = \qty{3.2e-8}{}$. Hai trường hợp nằm ở phía acid theo đúng quy tắc ngắn. Pyridine ở phía bên kia, nên gần như toàn bộ nó phải tự do.
:::

Hãy xem lại dự đoán của bạn ở đầu chương. Bạn có chọn đúng nơi không? Và về độ lớn, bạn có sai xa như phần lớn chúng ta không? Nhiều người đoán "một nửa" cho máu, vì 7,4 và 9,0 trông như láng giềng. Chúng cách nhau một hệ số bốn mươi.

Giờ đến một nỗi lo. Nếu chỉ 2,5% của một loại thuốc đi qua được, 97,5% kia có mất không? Không. Khi một phân tử tự do đã đi qua tường, cân bằng ở bên này bị xáo trộn, và một ion cho proton của mình đi. Proton di chuyển nhanh. Vậy các ion là cái kho, và các phân tử tự do là cánh cửa. Phần tự do nhỏ thì đường đi chậm, chứ không phải là không đi được.

Hình ảnh này chỉ là hình ảnh đầu tiên. Cơ thể còn những cánh cửa khác. Giữa các tế bào có khe, và có những protein chở một phân tử qua. Với một số loại thuốc, những thứ này quan trọng hơn chất béo. pH cho bạn biết một bức tường làm gì, chứ không cho biết một cơ thể làm gì.

## Vì sao nha sĩ phải chờ {#sec:amn-dentist}

Một chiếc răng đau dữ dội. Mô quanh nó bị viêm. Nha sĩ tiêm một mũi, và mũi tiêm không có tác dụng tốt như mong muốn. Chuyện này có xảy ra, và một lí do của nó là pH.

Những chất làm tê một phần nhỏ trong miệng là các base yếu, và phần lớn được bán dưới dạng hydrochloride. Chúng phải đi *vào* dây thần kinh, và chỉ dạng tự do qua được thành của nó. Ở bên trong, một phần lại nhận proton, và chính ion này đóng cánh cửa mà tín hiệu vẫn chạy qua [@wikipedialocalanesthetic2026]. Vậy phân tử cần cả hai dạng của mình, dạng này rồi đến dạng kia.

::: figure fig:amn-dentist {fig=o2-12-dentist-and-inflamed-tooth width=1}
Cùng một amine bên cạnh một dây thần kinh trong mô khoẻ và trong mô viêm. Ở nơi chua hơn, ít phân tử tự do hơn, và ít phân tử vào được hơn. Bên trong dây thần kinh, ion làm việc.
:::

Mô viêm chua hơn mô khoẻ. Hãy lấy lidocaine, chất mà các nha sĩ dùng nhiều [@wikipedialidocaine2026]. Bạn đôi của nó có khoảng 7,9 [@pubchemlidocaine2026]. Ở pH 7,4, phần tự do là 24%. Nếu pH giảm xuống 6,4 thì phần ấy là 3,1%. Một đơn vị làm mất một hệ số khoảng tám. (Con số 6,4 chỉ dùng cho phép tính. Chúng tôi không có pH đo được nào của một chiếc răng viêm.)

Lidocaine có hai nguyên tử nitơ. Một nguyên tử là phần của một amide, còn nguyên tử kia là một amine bậc ba. Không cần bảng, bạn cũng biết nguyên tử nào có con số 7,9.

pH có phải là toàn bộ câu chuyện không? Bài viết mà chúng tôi đọc rất thận trọng. Bài ấy nói rằng mô chua làm giảm tác dụng *một phần*, và điều đó *một phần* là do các ion. Vậy hai lần bài ấy đều để chỗ cho một thứ khác. Một câu chuyện hay chỉ có một nguyên nhân thường mới là một nửa sự thật.

::: check chk:amn-stomach-blood
Ba loại thuốc và hai nơi nằm trong @fig:amn-check-stomach. Hãy cho phần tự do với nhiều nhất hai chữ số có nghĩa.

1. Propranolol là một loại thuốc cho tim. Bạn đôi của nó có 9,5 [@pubchempropranolol2026]. Bao nhiêu phần tự do ở pH 1,5, và bao nhiêu ở pH 7,4?
2. Trimethoprim có tác dụng chống vi khuẩn. Bạn đôi của nó có 7,1 [@iupac2026]. Bao nhiêu phần tự do ở hai nơi ấy?
3. Phân tử thứ ba có một nguyên tử nitơ với *bốn* láng giềng carbon. Bao nhiêu phần tự do, và điều này cho bạn biết gì về một bức tường chất béo?
4. Có người nói: "Hydrochloride là một muối, nên nó lúc nào cũng mang điện tích, và nó không bao giờ vào được một tế bào." Sai ở đâu?
:::

::: figure fig:amn-check-stomach {fig=o2-12-check-stomach-or-blood width=1}
Cho câu 1 đến 3. Ba loại thuốc, một dạ dày và một giọt máu.
:::
