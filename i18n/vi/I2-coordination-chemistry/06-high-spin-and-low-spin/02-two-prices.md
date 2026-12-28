---
title: Hai cái giá
source: content/I2-coordination-chemistry/06-high-spin-and-low-spin/02-two-prices.md
source_hash: 146ef31b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ các electron đi mua hàng. Đó chỉ là cách nói. Electron không có ví, và cái ta gọi là giá chính là một năng lượng. Nhưng với những số nguyên nhỏ, ta thấy ngay mọi chuyện được quyết định ra sao.

## Hai cửa hàng {#sec:spn-two-shops}

::: figure fig:spn-two-shops {fig=i2-06-two-shops width=1}
Sáu electron, ba chỗ thấp và hai chỗ cao. Ở cửa hàng A, bước lên cao tốn 4 xu, ở cửa hàng B tốn 12 xu. Một cặp tốn 7 xu ở cả hai nơi. Mỗi cửa hàng có hai cách xếp cả sáu electron.
:::

Xem cửa hàng A trước. Nếu sáu electron toả ra cả năm chỗ thì hai electron đứng ở kệ trên, và một chỗ dưới có một cặp. Tất cả là $2 \times 4 + 1 \times 7 = 15$ xu. Nếu cả sáu ở lại dưới thì không ai phải bước lên, nhưng lại có ba cặp: $3 \times 7 = 21$ xu. Toả ra thì rẻ hơn.

Ở cửa hàng B, ba cặp vẫn tốn 21 xu như trước. Nhưng bước lên đã đắt hẳn: $2 \times 12 + 1 \times 7 = 31$ xu. Ở lại dưới thì rẻ hơn.

Vậy câu thứ ba trong phần dự đoán là đúng. Giữa hai cửa hàng, các electron không có gì khác. Cửa hàng nào cũng có sáu electron, và chúng theo cùng một quy tắc: tổng tiền thấp nhất. Chính *giá của bước lên* đã làm kết quả đảo ngược.

::: definition def:spn-high-low (Spin cao và spin thấp) {lean="none: tên của hai cách xếp"}
Khi các electron d của một ion toả ra cả hai kệ trước, rồi mới ngồi chung ở những chỗ dưới, thì ion ở trạng thái **spin cao**. Khi chúng xếp đầy kệ dưới thành cặp trước, rồi mới có electron đi lên, thì ion ở trạng thái **spin thấp**. Phức spin cao có nhiều electron độc thân hơn phức spin thấp của cùng một ion.
:::

::: figure fig:spn-bill {fig=i2-06-pay-the-gap-or-the-pair width=1 interactive=pay-the-gap-or-the-pair}
Với sáu electron, mỗi cách xếp tốn bao nhiêu khi một cặp giá 7 xu còn giá của bước lên tăng dần. Trong hình động, bạn đặt số electron và cả hai cái giá.
:::

Kết quả đổi ở chỗ nào? Trong @fig:spn-bill, hai đường cắt nhau ở 7 xu, đúng chỗ bước lên và một cặp có giá bằng nhau. Trông như thể các con số của ta tình cờ trùng nhau. Không phải tình cờ, và có thể chứng minh được.

::: derivation der:spn-count-the-price (Vì sao ranh giới nằm ở chỗ khe bằng giá của một cặp) {lean="none: đếm bốn cách xếp, làm bằng tay"}
*Bước 1: đếm cả hai cách xếp.* Với bốn đến bảy electron, hãy đếm số electron ở kệ trên và số cặp. Hình vẽ của chúng ở @fig:spn-four-to-seven.

| Số electron | Toả ra: ở trên, số cặp | Dồn xuống dưới: ở trên, số cặp | Số bước tiết kiệm được | Số cặp mới |
| --- | --- | --- | --- | --- |
| 4 | 1; 0 | 0; 1 | 1 | 1 |
| 5 | 2; 0 | 0; 2 | 2 | 2 |
| 6 | 2; 1 | 0; 3 | 2 | 2 |
| 7 | 2; 2 | 1; 3 | 1 | 1 |

*Bước 2: so hai cột cuối.* Dòng nào hai số cũng bằng nhau. Không thể khác được. Electron đi xuống thì thấy chỗ nào ở dưới cũng đã có một electron. Vậy nó tạo ra đúng một cặp.

*Bước 3: viết hiệu.* Giả sử có $m$ electron đi xuống. Mỗi electron tiết kiệm được một khe $\Delta_\mathrm{o}$ và phải trả giá $P$ của một cặp. Vậy
$$E_\text{low} - E_\text{high} = m\,(P - \Delta_\mathrm{o}).$$

*Bước 4: đọc dấu.* Số $m$ dương, nên dấu chỉ còn tuỳ vào dấu ngoặc. Nếu $\Delta_\mathrm{o} < P$, cách xếp spin cao rẻ hơn. Nếu $\Delta_\mathrm{o} > P$, cách xếp spin thấp rẻ hơn.
:::

Đây là câu chính của cả chương, và nó không cần quy tắc nào về việc chỗ nào phải đầy trước: *hãy so khe với giá của một cặp.* Trong bảng quy tắc của nhiều cuốn sách, bạn cũng gặp chính phép so sánh ấy [@libretextscrystalfield2022].

## Từ bốn đến bảy {#sec:spn-four-to-seven}

::: figure fig:spn-four-to-seven {fig=i2-06-four-to-seven width=1}
Hai cách xếp bốn, năm, sáu và bảy electron d. Con số cạnh mỗi cách xếp là số electron độc thân.
:::

Hãy lấy ngón tay lần dọc theo cả hàng trong @fig:spn-four-to-seven. Spin cao cho 4, 5, 4 và 3 electron độc thân. Spin thấp cho 2, 1, 0 và 1. Với cả bốn ion, hai số đều khác nhau, nên một cái cân và một nam châm nói được ion đang xếp theo cách nào.

Còn những ion khác, có một đến ba electron hoặc tám đến mười electron thì sao?

::: figure fig:spn-no-choice {fig=i2-06-no-choice-for-three-and-eight width=1}
Ba electron và tám electron, xếp theo cả hai cách. Kết quả như nhau.
:::

Ba electron gặp ba chỗ thấp. Chúng ngồi mỗi electron một chỗ, và không ai có lí do gì để đi lên. Tám electron thì dù xếp kiểu nào cũng lấp đầy ba chỗ thấp bằng ba cặp, và hai electron cuối vào hai chỗ trên. Không có lựa chọn thì không có câu hỏi. Chromium(III) có ba electron độc thân với bất cứ sáu phối tử nào, và nickel(II) có hai. Khe rộng ra thì màu của những ion này đổi, còn từ tính thì không.

::: figure fig:spn-error-lower-first {fig=i2-06-error-always-lower-first width=1}
"Lấp đầy kệ dưới trước": quy tắc này cho sắt(II) trong nước ba cặp electron. Cái cân không đồng ý. Từ số đọc trên cân đến moment từ là cả một đoạn đường, xem @sec:spn-staircase.
:::

Nhiều người trong chúng ta từng học một quy tắc xếp ô, "lấp từ dưới lên", và ta hay dùng nó quá sớm. @fig:spn-error-lower-first cho thấy chuyện gì xảy ra. Trong ion $\ce{[Fe(H2O)6]^2+}$, lấp từ dưới lên thì không còn electron độc thân nào, vậy muối màu lục phải bị đẩy khỏi từ trường. Thế mà chính nó là muối đã chìm xuống một gam. Quy tắc kia, "bao giờ cũng từng electron một", cũng hỏng không kém ở muối màu vàng. Không quy tắc nào trong hai quy tắc ấy là định luật. Mỗi quy tắc đúng ở một phía của ranh giới, và ranh giới là giá $P$.

## Một cặp giá bao nhiêu {#sec:spn-what-a-pair-costs}

::: definition def:spn-pairing-energy (Năng lượng ghép đôi) {lean="none: một năng lượng phải đo mới biết"}
**Năng lượng ghép đôi** $P$ là năng lượng phải trả trong một ion, tính cho mỗi cặp mới, để đưa electron từ chỗ ngồi riêng vào chỗ ngồi chung ở cùng độ cao.
:::

Vì sao ghép một cặp lại phải trả giá? Có hai lí do.

*Hai electron trong một phòng.* Cả hai electron đều mang điện âm, và trong cùng một orbital, hai đám mây của chúng chồng lên nhau. Chúng đẩy nhau mạnh hơn khi ở hai orbital khác nhau.

*Mất một phần thưởng.* Các electron có spin giống nhau có năng lượng thấp hơn các electron có spin ngược nhau (@sec:spi-charge-on). Một cặp mới thì cần hai spin ngược nhau. Vậy phải có một electron lật spin, và nó mất phần thưởng với tất cả những electron vẫn còn hướng như cũ.

Phần thưởng nhiều hay ít tuỳ vào số bạn cùng spin. Vì thế giá không giống nhau ở mọi ion, thậm chí không giống nhau ở mọi số electron. Bạn đếm được. Năm electron toả ra thì cả năm có cùng spin, tức là có mười đôi spin giống nhau. Ở spin thấp có ba electron hướng lên và hai electron hướng xuống, được $3 + 1 = 4$ đôi. Mất sáu đôi cho hai cặp mới, mỗi cặp ba đôi. Với sáu electron thì mất 4 đôi cho hai cặp, mỗi cặp chỉ hai đôi. Vì thế sắt(III) và manganese(II), với năm electron, giữ spin cao chặt hơn các ion láng giềng có sáu electron.

Chúng tôi đã tìm một bảng số đo của $P$ mà không thấy bảng nào mở được. Điều làm được là kẹp cái giá ấy vào giữa hai bức tường.

::: figure fig:spn-bracket {fig=i2-06-bracket-the-price width=1}
Với mỗi ion trong ba ion, một phức spin cao (chấm đặc) và một phức spin thấp (chấm rỗng) trên trục của khe. Giá nằm giữa hai chấm. Các khe lấy từ hai bảng số [@libretextscrystalfield2022; @libretextslancashire2023].
:::

::: example ex:spn-iron-two-ways (Cái giá của sắt(II))
*Câu hỏi.* Khe của $\ce{[Fe(H2O)6]^2+}$ là $\qty{10400}{cm^-1}$, khe của $\ce{[Fe(CN)6]^4-}$ là $\qty{32800}{cm^-1}$. Cân cho biết: ion thứ nhất spin cao, ion thứ hai spin thấp. Từ đó biết gì về $P$?

*Ion thứ nhất.* Spin cao rẻ hơn khi $\Delta_\mathrm{o} < P$. Vậy $P$ lớn hơn 10 400.

*Ion thứ hai.* Spin thấp rẻ hơn khi $\Delta_\mathrm{o} > P$. Vậy $P$ nhỏ hơn 32 800.

*Gộp lại.* $P$ nằm giữa 10 400 và $\qty{32800}{cm^-1}$, tức là giữa 124 và 392 kJ/mol.

*Con số ấy nói gì.* Khoảng ấy rộng, nhưng trung thực. Ta còn giả thiết thêm một điều: một cặp có giá như nhau trong cả hai phức. Không thể đúng hẳn như thế. Trong phức, các electron d có chỗ rộng hơn một chút so với trong ion tự do, và rộng hơn bao nhiêu thì tuỳ phối tử. Chương 8 nói vì sao.
:::

::: example ex:spn-cobalt-bracket (Một khoảng hẹp hơn cho cobalt(III))
*Câu hỏi.* $\ce{[CoF6]^3-}$ có khe $\qty{13000}{cm^-1}$ và bốn electron độc thân. $\ce{[Co(NH3)6]^3+}$ có khe $\qty{22900}{cm^-1}$ và không có electron độc thân nào. $P$ nằm ở đâu?

*Trả lời.* Giữa 13 000 và 22 900, tức là từ 156 đến 274 kJ/mol.

*Điểm giữa.* Nếu cần một con số thì hãy lấy điểm giữa, khoảng 18 000, sai số 5000 về mỗi phía. Khi đó hãy nói rõ rằng đây là ước lượng.

*Con số ấy nói gì.* Nước cho khe lớn hơn fluoride và nhỏ hơn ammonia. Vậy cobalt(III) với sáu phân tử nước có thể nằm ở phía nào cũng được. Nhìn khoảng này thì chưa nói được, và chúng tôi cũng không có con số nào đáng tin cho khe của ion ấy: bảng duy nhất có ghi số thì lại trái với thứ tự của các phối tử.
:::

## Hai nhóm không cần so sánh {#sec:spn-no-comparison}

::: figure fig:spn-tetrahedra {fig=i2-06-tetrahedra-stay-high width=1}
Các khe đo được khi có bốn và khi có sáu láng giềng. Hàng đầu là ba ion $\ce{[CoX4]^2-}$, với iodide, bromide và chloride từ trái sang phải, và vanadium chloride. Các con số lấy từ những bảng ở Chương 5 [@libretextscrystalfield2022; @libretextslancashire2023].
:::

*Hình tứ diện.* Bốn láng giềng cho một khe nhỏ, bằng khoảng một nửa khe khi có sáu láng giềng, hoặc nhỏ hơn nữa. Bốn ion ở hàng đầu của @fig:spn-tetrahedra có bảy electron d hoặc một electron d, mà với hai chỗ thấp và ba chỗ cao thì cả hai số ấy đều không có gì để chọn. Vậy những ion này không chứng tỏ được rằng hình tứ diện có spin cao. Cái chúng cho thấy là khe lớn đến đâu. Cả bốn khe đều nhỏ hơn nhiều so với các chấm spin thấp, và với ba đến sáu electron, tức là khi có quyền chọn, ta cũng nghĩ sẽ gặp những khe cỡ ấy. Vì thế phức tứ diện của các kim loại hàng thứ nhất gần như bao giờ cũng có spin cao. Bạn không cần hỏi.

*Kim loại nặng hơn.* Đi từ một hàng của bảng tuần hoàn xuống hàng ngay dưới, khe rộng thêm khoảng một nửa. Các đám mây d lớn hơn cũng làm cho một cặp rẻ hơn. Hai điều ấy cùng kéo về một phía, nên phức có sáu phối tử của hàng thứ hai và thứ ba có spin thấp, hầu như không có ngoại lệ [@gutlich2013]. Ở đây bạn cũng không cần hỏi.

Vậy câu hỏi của chương này chỉ dành cho một hàng kim loại, cho bốn đến bảy electron và cho sáu láng giềng. Nghe thì ít. Nhưng sắt và cobalt nằm đúng ở đó, và sắt là thứ chở oxygen trong máu bạn.

::: figure fig:spn-check-five {fig=i2-06-check-fill-five width=1}
Hai ion của sắt(III) với các chỗ còn trống. Độ cao vẽ theo các khe đo được.
:::

::: check chk:spn-five
Hãy xem @fig:spn-check-five.

1. Điền electron vào cả hai. Mỗi ion có mấy electron độc thân?
2. Ở B, spin thấp tiết kiệm được mấy bước lên, và phải trả bao nhiêu cặp mới?
3. Với sắt(III), giá của một cặp nằm giữa hai số nào?
4. Manganese(II) cũng có năm electron d, và với sáu phân tử nước, khe của nó là $\qty{8500}{cm^-1}$. Bạn dự đoán cách xếp nào, và vì sao ở đây bạn chắc hơn ở A?
:::
