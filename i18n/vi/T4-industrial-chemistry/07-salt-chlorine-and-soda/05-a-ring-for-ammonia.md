---
title: Một cái vòng cho ammonia
source: content/T4-industrial-chemistry/07-salt-chlorine-and-soda/05-a-ring-for-ammonia.md
source_hash: c3a7d98c
translator: agent:vi-2026-12
reviewed_by: ""
---

Muối có sodium. Đá vôi có carbonate. Cả hai đều rẻ, và cả hai nằm trong lòng đất thành từng núi. Sao không để chúng đổi bạn cho nhau?

$$ \ce{2NaCl + CaCO3 -> Na2CO3 + CaCl2} $$ {#eq:brn-wish}

Đó là điều ước của các nhà hoá học suốt hai trăm năm. Đá vôi nằm trong nước muối, và không có gì xảy ra, một tuần cũng không, một thế kỉ cũng không. Thật ra cuộc đổi bạn đi theo chiều ngược lại. Khi một dung dịch soda gặp một dung dịch calcium chloride (canxi clorua), đá vôi trắng lập tức kết tủa. Theo các bảng, điều ước này tốn khoảng 47 kJ cho mỗi mol soda [@wagman1968]. Vậy mà, xét trên cân bằng, một nhà máy Solvay làm đúng việc ấy. Làm sao nó làm được?

## Đi vòng quanh ngọn đồi {#sec:brn-ring}

Nó không đi qua đỉnh đồi. Nó đi vòng quanh, và một chất thứ ba chỉ đường cho nó: ammonia (amoniac). (Ammonia là một chất khí mùi hắc, làm bỏng mắt và phổi [@njammonia2016]. Nó ở lại bên trong nhà máy.)

::: figure fig:brn-solvay {fig=t4-07-solvay-ring width=1}
Cái vòng. Bốn ô và một ô có lửa. Muối và đá vôi đi vào, soda và calcium chloride đi ra. Ammonia (màu tím) đi vòng quanh và không bao giờ rời đi. Một nửa lượng carbon dioxide (cacbon đioxit) cũng vậy. Dựa theo: [@wikipediasolvay2026].
:::

Hãy đi qua từng ô và chỉ nhìn xem ai đang giữ ai.

1. **Lò nung.** Nhiệt tách đá vôi: $\ce{CaCO3 -> CaO + CO2}$. Ở đây nhà máy trả tiền cho ngọn đồi, trả bằng lửa.
2. **Tháp.** Nước muối đã hút ammonia gặp carbon dioxide, và một thứ bột trắng kết tủa:

$$ \ce{NaCl + NH3 + CO2 + H2O -> NaHCO3 + NH4Cl} $$ {#eq:brn-tower}

3. **Trống sấy.** Bột ấy, sodium hydrogencarbonate (natri hiđrocacbonat), được nung nóng và thành soda: $\ce{2NaHCO3 -> Na2CO3 + CO2 + H2O}$. Carbon dioxide quay về tháp.
4. **Thùng tôi vôi.** Vôi từ lò nung hút nước: $\ce{CaO + H2O -> Ca(OH)2}$.
5. **Tháp chưng.** Vôi đẩy ammonia ra khỏi muối của nó: $\ce{2NH4Cl + Ca(OH)2 -> 2NH3 + CaCl2 + 2H2O}$. Ammonia quay về tháp.

Bây giờ hãy cộng chúng lại, riêng tháp thì tính hai lần. Ammonia vào hai lần và ra hai lần. Nó triệt tiêu. Vôi triệt tiêu, nước triệt tiêu, và một trong hai carbon dioxide cũng triệt tiêu. Còn lại là @eq:brn-wish, điều ước kia.

::: definition def:brn-solvay (Quá trình Solvay) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Quá trình Solvay** làm soda từ muối và đá vôi. Ammonia đi vòng quanh trong đó và không bị dùng hết. Chất thải của nó là calcium chloride tan trong nước.
:::

::: figure fig:brn-ring-steps {fig=t4-07-ring-step-by-step interactive=ring-for-ammonia width=1}
Vẫn cái vòng ấy, từng ô một, kèm một cái túi đựng các nguyên tử. Trong sách trên mạng, một thanh trượt đi từ ô này sang ô khác và cho thấy sau mỗi ô trong túi có gì. Trang in cho thấy trạng thái sau tháp.
:::

Nếu ammonia trở về y như cũ thì nó đã *làm* gì? Nó đã nhận lấy acid. Carbon dioxide trong nước là một acid yếu, và nó cho rất ít ion hydrogencarbonate chừng nào chưa có ai lấy $\ce{H+}$ đi. Ammonia lấy ion ấy và thành $\ce{NH4+}$. Sau đó vôi lại lấy ion ấy từ ammonia. Vậy ammonia chở các ion hydrogen từ tháp đến chỗ vôi, hết chuyến này đến chuyến khác, như một chiếc xe tải. Cuối cùng, chính base mạnh là vôi làm công việc. Chỉ là nó không làm việc ấy trong tháp được, vì ở đó nó sẽ làm carbonate kết tủa thành đá vôi, và chúng ta lại trở về chỗ bắt đầu.

## Vì sao chỉ đúng muối này kết tủa? {#sec:brn-falls-out}

Trong tháp, bốn loại ion bơi trong cùng một thứ nước: $\ce{Na+}$, $\ce{NH4+}$, $\ce{Cl-}$ và $\ce{HCO3-}$. Hai dương và hai âm, vậy có bốn muối có thể kết tủa. Cái vòng sống được là nhờ chỉ có một muối kết tủa thật.

::: figure fig:brn-solubility {fig=t4-07-why-the-salt-falls-out width=1}
Mỗi muối tan được bao nhiêu trong 100 g nước. Sodium hydrogencarbonate thấp hơn hẳn các muối kia. Số liệu: [@wikipediasolubilitytable2026].
:::

Muối ăn và ammonium chloride (amoni clorua) tan nhiều, 36 và 37 gam ở 20 °C. Ammonium hydrogencarbonate (amoni hiđrocacbonat) được 22 gam. Sodium hydrogencarbonate, thứ bạn biết với tên baking soda, chỉ được 10. Hãy đổi sang mol, và dùng tích số tan (@eq:sto-ksp). Một muối có riêng phần nước cho mình thì có số ion dương bằng số ion âm, nên tích ấy là bình phương của độ tan:

| Muối | g trong 100 g nước, 20 °C | mol trong 1 kg nước | tích |
| --- | --- | --- | --- |
| $\ce{NaCl}$ | 35,9 | 6,14 | 37,7 |
| $\ce{NH4Cl}$ | 37,2 | 6,95 | 48,4 |
| $\ce{NH4HCO3}$ | 21,7 | 2,74 | 7,5 |
| $\ce{NaHCO3}$ | 9,6 | 1,14 | 1,31 |

Giả sử tháp đã đưa 6 mol của mỗi loại trong bốn loại ion vào một kilôgam nước. Với cặp nào thì tích cũng là 36. Với hai muối chloride, như thế chưa đủ, vì chúng còn tan cho đến 37,7 và 48,4. Với hai muối hydrogencarbonate, như thế là quá nhiều, và muối vượt giới hạn của mình xa nhất là muối của sodium: 36 so với 1,31. Nó kết tủa. Gọi $n$ là số mol kết tủa, cho đến khi $(6-n)^2 = 1{,}31$. Khi ấy $n = 4{,}86$, vậy 81 phần trăm sodium đã ra khỏi nước thành bột trắng. Bây giờ muối ammonium còn vượt giới hạn của nó không? $6 \cdot 1{,}14 = 6{,}9$, mà giới hạn là 7,5. Nó ở lại trong nước, vừa sát nút.

Đây là một mô hình. Trong một đám đông ion như thế, các tích số không giữ nguyên (@sec:sto-gypsum), và một nhà máy thật thu được ít hơn. Nhưng lí do thì nằm ở đó, và nó là một lí do nhỏ. Cả một ngành công nghiệp dựa vào chuyện baking soda hơi lười tan. Muối cùng loại của kali thì không lười. Vì vậy với kali, cái vòng này hoàn toàn không chạy [@wikipedialeblanc2026].

## Cái tháp {#sec:brn-tower}

Augustin Fresnel, người nổi tiếng với những công trình về ánh sáng, đã nhìn thấy bột trắng ấy năm 1811. Một bằng sáng chế của nước Anh cho nó đến vào năm 1834, và trong những năm sau đó, vài người đã thử dựng một nhà máy từ nó mà chẳng mấy may mắn. Phản ứng thì đúng. Chuyện khó là *ammonia*. Nó đắt, và mỗi chỗ rò trong vòng đều tốn tiền.

::: figure fig:brn-tower {fig=t4-07-tower-of-solvay width=1}
Ý tưởng của cái tháp: chất lỏng đi xuống từ đĩa này sang đĩa khác, và khí sủi bọt đi lên xuyên qua nó. Ở mỗi đĩa, khí gặp một chất lỏng đã gặp ít khí hơn. Hình vẽ không ghi kích thước.
:::

Ernest Solvay đến với bài toán này năm 1861 và, theo như người ta kể, không biết đã có bao nhiêu người thử trước mình. Ông dựng một cái tháp. Nước muối có ammonia chảy xuống trong tháp, và carbon dioxide sủi bọt đi lên. Một cái tháp như thế chạy suốt ngày đêm, và nó kín, nên ít thứ thoát ra. Cái đó, cùng một cách tốt để lấy lại ammonia, là phát minh của ông. Phương trình thì không phải. Năm 1864, ông và em trai có một nhà máy ở Bỉ, và đến năm 1900, chín phần mười soda của thế giới đến từ những cái vòng như của ông [@wikipediasolvay2026; @wikipedialeblanc2026]. Các nhà máy Leblanc không theo kịp.

::: example ex:brn-leak (Cái vòng phải kín đến mức nào?)
Mỗi mol soda cần hai mol ammonia trong tháp. Cho một tấn soda thì bao nhiêu ammonia đi vòng, và được phép mất bao nhiêu, nếu ammonia không được tốn quá 1 phần trăm giá của soda?

$2 \cdot 17{,}03/105{,}99 = \qty{0.321}{t}$ ammonia đi vòng cho mỗi tấn. Giả sử một tấn ammonia giá 500 euro và một tấn soda giá 250 (giá tự nghĩ ra). Một phần trăm giá soda là 2,50 euro, và số tiền ấy mua được 5,0 kg ammonia. Vậy $5{,}0/321 = 1{,}6$ phần trăm được phép rò ở mỗi vòng.

*Nhìn lại.* Một cái vòng giữ được 90 phần trăm ammonia nghe có vẻ tốt. Nhưng khi ấy mỗi tấn soda phải mua thêm 32 kg, hết 16 euro. Một dòng tuần hoàn chỉ tốt đến mức chỗ rò nhỏ nhất của nó cho phép.
:::

Cái vòng có một dòng mà không ai tìm được chỗ nào tốt hơn cho nó: calcium chloride. Người ta bán được một ít, chẳng hạn để làm tan băng trên đường. Phần lớn chảy đi thành nước mặn. Ở Solvay, bang New York, một nhà máy đã chạy từ năm 1884 đến năm 1986, và nó lấp vùng đất bên hồ Onondaga bằng bùn trắng, một tấn rưỡi cho mỗi tấn soda. Cái hồ trở thành một trong những hồ bẩn nhất nước [@wikipediasolvay2026]. Ở đây bạn lại thấy hai vế của @eq:brn-wish. Không có chlorine nào bay đi. Nhưng mỗi ion chloride đã vào cùng với muối đều phải ra, và nó ra cùng với calcium.

Ở Trung Quốc, Hầu Đức Bảng (Hou Debang) lật ngược chuyện này vào những năm 1930. Ông không dùng vôi để giải phóng ammonia. Ông để ammonium chloride kết tủa rồi bán nó làm phân bón. Vậy cái vòng có hai sản phẩm, và lần nào cũng phải mua ammonia mới [@wikipediasolvay2026]. Nó không tốt hơn cũng không dở hơn cái vòng cũ. Nó hợp với một nước cần nitơ trên đồng ruộng.

## Soda có sẵn {#sec:brn-trona}

Cách tốt nhất để làm ra một thứ có khi là khỏi làm nó. Ở những vùng khô hạn, các hồ cổ đã để lại một khoáng vật gần như là soda: trona, $\ce{Na2CO3.NaHCO3.2H2O}$. Năm 1938, người ta tìm thấy một vỉa trona khổng lồ dưới lòng đất bang Wyoming. Người ta đào nó lên hoặc hoà tan nó ngay dưới đất, đun nóng, làm sạch, và có soda:

$$ \ce{2Na2CO3.NaHCO3.2H2O -> 3Na2CO3 + CO2 + 5H2O} $$ {#eq:brn-trona}

Theo phương trình này, một tấn soda cần 1,42 t trona và thả ra 0,14 t carbon dioxide, chưa kể phần của lửa đốt. Không có calcium chloride. Nhà máy ở New York đóng cửa năm 1986, và Wyoming là lí do [@wikipedialeblanc2026].

::: figure fig:brn-ground {fig=t4-07-soda-from-the-ground width=1}
Soda của năm 2024 đến từ đâu, vẽ thành diện tích. Khoảng một phần ba là đào lên, và gần như toàn bộ phần ấy ở hai nước. Số liệu: [@usgssodaash2025], ước tính.
:::

Năm 2024, thế giới làm ra khoảng 73 triệu tấn soda. 24 triệu tấn trong đó lấy từ lòng đất, gần như tất cả ở Hoa Kỳ và Thổ Nhĩ Kỳ, và 49 triệu tấn đến từ các nhà máy [@usgssodaash2025]. Soda đào lên cần ít năng lượng hơn. Vậy sao vẫn còn người chạy một cái vòng? Vì không phải nước nào cũng có một cái hồ đã cạn từ thời xa xưa, và vì soda vừa rẻ vừa nặng, nên tiền tàu tốn bằng tiền bột.

::: figure fig:brn-uses {fig=t4-07-uses-of-soda-ash width=1}
Năm 2024, soda ở Hoa Kỳ được dùng vào việc gì. Số liệu: [@usgssodaash2025].
:::

Gần một nửa thành thuỷ tinh (@fig:brn-uses). Cát nguyên chất phải nóng trắng mới chảy, và soda kéo nhiệt độ ấy xuống. Vậy lần tới khi nhìn qua cửa sổ, bạn đang nhìn xuyên qua thứ muối đã đổi bạn.

::: check chk:brn-ring-check (Đi theo một nguyên tử)
1. Một ion sodium đi vào nhà máy cùng với muối. Hãy kể tên các ô nó đi qua, và nói nó rời đi trong chất nào.
2. Cũng câu ấy cho một ion chloride.
3. Cũng câu ấy cho nguyên tử nitơ của một phân tử ammonia. Khi nào nó rời đi?
4. Một người khách nói: "Ammonia là một nguyên liệu thô của nhà máy này." Giám đốc nói: "Nó là một dụng cụ." Ai đúng, và với cách của Hầu Đức Bảng thì điều gì thay đổi?
:::
