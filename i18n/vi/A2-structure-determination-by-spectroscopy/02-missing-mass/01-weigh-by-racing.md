---
title: Cân bằng cách cho chạy đua
source: content/A2-structure-determination-by-spectroscopy/02-missing-mass/01-weigh-by-racing.md
source_hash: 6b43330a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đánh bật một electron {#sec:mas-ionise}

Hãy hình dung ba người chạy trong bóng tối. Bạn không nhìn thấy ai nặng ai nhẹ. Nhưng bạn biết rằng mỗi người đều được cấp đúng một năng lượng như nhau, và bạn nghe được lúc từng người về đích. Người nhẹ về trước. Nếu có một chiếc đồng hồ tốt, bạn tính được khối lượng của từng người từ thời gian chạy.

Phân tử cũng cân được theo cách ấy, nhưng ngay lúc xuất phát đã có một chỗ khó. Làm sao đẩy được một phân tử? Hiệu điện thế đẩy các điện tích, mà phân tử thì không có điện tích.

Vì thế bước đầu tiên hơi thô bạo. Một chút chất đi vào một buồng gần như trống rỗng, ở dạng khí. Một sợi dây nóng phóng electron ngang qua buồng, và hiệu điện thế 70 V đã làm chúng bay rất nhanh. Khi một electron như thế bay sát một phân tử hoặc xuyên qua nó, một electron khác có thể bị đánh bật ra:

$$ \ce{M + e^- -> M^{.+} + 2 e^-} . $$ {#eq:mas-ionise}

M là một phân tử bất kì. Dấu cộng là điện tích dương nay không còn electron để bù lại. Dấu chấm cho biết có một electron không ghép đôi: trong phân tử, các electron đi từng cặp, và một cặp vừa mất đi một electron.

::: figure fig:mas-from-gas-to-ion {fig=a2-02-from-gas-to-ion width=1}
Trong nguồn ion. Hầu hết phân tử không bao giờ bị đập trúng. Một phân tử đã mất một electron và vẫn còn nguyên. Một phân tử khác đã vỡ sau cú đập: một mảnh mang điện tích, mảnh kia thì không.
:::

::: definition def:mas-molecular-ion (Ion phân tử) {lean="none: tên gọi của một hạt"}
**Ion phân tử** là cả phân tử nguyên vẹn, chỉ thiếu một electron. Kí hiệu của nó là $\ce{M^{.+}}$.
:::

Cú đập trúng thì hiếm. Chỉ khoảng một phần nghìn số phân tử trở thành ion [@wikipediaelectronionization2026], phần còn lại bị bơm hút đi. Cú đập ấy cũng rất mạnh. Mỗi electron mang theo 70 eV. Để kéo một electron ra khỏi phân tử propane chỉ cần 10,9 eV [@nistwebbook2026f], và các phân tử khác cũng không khác bao nhiêu. Ion không nhận hết 70 eV, nhưng nhiều khi nó nhận nhiều hơn mức nó cần. Một liên kết đơn giữa hai nguyên tử carbon bền chừng 350 kJ/mol, tức là 3,6 eV cho một liên kết. Vì thế nhiều ion vỡ trước khi kịp ra khỏi buồng. Propane chẳng hạn có thể vỡ như sau:

$$ \ce{C3H8^{.+} -> C2H5^+ + CH3^.} . $$ {#eq:mas-propane-breaks}

Một mảnh giữ điện tích. Mảnh kia là một gốc tự do không mang điện, và không hiệu điện thế nào đẩy được nó. Hãy nhớ điều này để dùng về sau: *mỗi lần phân tử vỡ, thiết bị chỉ thấy một nửa*.

@fig:mas-three-views gom cả ý tưởng vào một trang: màn hình cho thấy gì, các hạt làm gì, và công thức nói gì.

::: figure fig:mas-three-views {fig=a2-02-three-views-weighing width=1}
Cân bằng cách cho chạy đua, nhìn theo ba cách. Pic trên màn hình, các ion trên đường bay, và năng lượng mà mỗi ion đã nhận.
:::

## Cùng một cú đẩy cho tất cả {#sec:mas-push}

Sau buồng là một hiệu điện thế $U$ vài nghìn vôn. Ion có điện tích $ze$ nhận từ đó năng lượng $zeU$, dù nặng hay nhẹ. Toàn bộ năng lượng ấy biến thành chuyển động:

$$ \tfrac{1}{2}\,m v^2 = z e U . $$ {#eq:mas-energy}

Bạn đã gặp kiểu tính này ở chùm tia bị bẻ cong (@sec:nuc-push-from-the-side). Từ đó ta rút ra tốc độ, rồi để ion bay qua một ống trống dài $L$, nơi không còn gì đẩy nó nữa. Nó cần thời gian

$$ t = \frac{L}{v} = L\,\sqrt{\frac{m}{2zeU}} . $$ {#eq:mas-time}

Hãy nhìn căn bậc hai. Năng lượng của mọi ion như nhau, nên ion nặng gấp bốn thì chậm đi một nửa và cần gấp đôi thời gian. Chiều dài và hiệu điện thế là của thiết bị. Thứ duy nhất của riêng ion là $m/z$, khối lượng chia cho số điện tích. Trong sách này, khối lượng trong $m/z$ tính bằng u, nên $m/z$ là một con số không có đơn vị.

::: example ex:mas-the-race (Bốn ion trên một mét)
Bốn ion cùng mang một điện tích có khối lượng 43 u, 44 u, 45 u và 58 u. Chúng nhận cú đẩy 3000 V rồi bay qua 1,000 m. Khi nào chúng đến nơi?

Một u là $1{,}6605 \times 10^{-27}$ kg, và điện tích là $1{,}6022 \times 10^{-19}$ C. Với 44 u, @eq:mas-energy cho
$$ v = \sqrt{\frac{2 \times \qty{1.6022e-19}{} \times 3000}{44 \times \qty{1.6605e-27}{}}} = \qty{1.147e5}{m/s} . $$
Tức là 115 km trong một giây. Một mét mất 8,72 µs.

Với các ion khác bạn không phải tính lại từ đầu. Thời gian tỉ lệ với căn bậc hai của khối lượng, nên 45 u cần $8{,}72 \times \sqrt{45/44} = 8{,}82$ µs. Tương tự, 43 u cần 8,62 µs và 58 u cần 10,01 µs.

Giữa 44 và 45 là một phần mười micrô giây. Nghe thì ngắn, nhưng với một đồng hồ điện tử nhanh thì đó là khoảng thời gian dài.
:::

::: figure fig:mas-the-race {fig=a2-02-the-race width=1 interactive=the-race}
Bốn ion xuất phát cùng lúc với cùng năng lượng. Hãy đọc dọc theo một đường nằm ngang: lúc nào thì ion nào ở đâu? Tính cho 1 m và 3000 V. Trên màn hình bạn có thể thay đổi hiệu điện thế.
:::

Viết ngược @eq:mas-time lại, và đồng hồ trở thành cái cân:

$$ \frac{m}{z} = \frac{2eU}{L^2}\,t^2 . $$ {#eq:mas-clock-to-mass}

Không ai đo $U$ và $L$ đến sáu chữ số. Trước hết thiết bị cân vài ion đã biết khối lượng, và từ chúng có được hệ số đứng trước $t^2$.

Không phải thiết bị nào cũng có đường đua. Thiết bị trong P1 cho các ion chạy theo đường cong trong một nam châm, và có những thiết bị cho chúng lắc qua lắc lại giữa các thanh kim loại. Rốt cuộc tất cả đều tìm ra cùng một thứ: mỗi điện tích gánh bao nhiêu khối lượng. Các phổ trong chương này đến từ một thiết bị có đường đua.

## Vì sao ống phải trống {#sec:mas-vacuum}

Trong không khí của căn phòng bạn, một phân tử nhỏ bay được chừng 70 nm thì va vào một phân tử khác [@wikipediameanfreepath2026]. Trên đường đua dài một mét, ion của ta sẽ gặp hơn mười triệu phân tử. Nó không thể về đích như một người chạy đua. Nó bị xô đẩy như một người giữa đám đông ở nhà ga.

::: figure fig:mas-vacuum {fig=a2-02-why-a-vacuum width=1}
Cùng một ion, khi có không khí và khi không có. Trên đường càng ít phân tử thì quãng đường đến lần va tiếp theo càng dài.
:::

Quãng đường đến lần va tiếp theo dài ra khi có ít phân tử hơn. Ở một phần một trăm triệu áp suất thường, tức 1 mPa, nó dài khoảng 7 m. Khi đó hầu hết ion chạy hết một mét mà không va phải gì. Vì thế máy đo phổ khối lượng nào cũng phải có bơm, và cũng vì thế nó chỉ cần một lượng rất nhỏ của chất. Một hạt nhỏ đến mức bạn khó nhìn thấy đã là quá nhiều.

## Các bộ phận, mỗi bộ phận một câu {#sec:mas-parts}

::: figure fig:mas-parts {fig=a2-02-parts-of-the-instrument width=1}
Năm trạm. Hãy đi theo chất từ trái sang phải, và ở mỗi trạm hãy hỏi trong dòng còn lại những gì.
:::

1. *Cửa vào* cho một lượng rất nhỏ của chất đi vào ở dạng khí. Trước cửa này thường có một máy sắc kí khí. Đó là một ống dài và mảnh, trong đó các chất của một hỗn hợp đi với tốc độ khác nhau, nên chúng ra lần lượt chất này đến chất khác.
2. *Nguồn ion* đánh bật electron và tạo ra ion.
3. *Hiệu điện thế và đường bay* cho mỗi ion cùng một năng lượng rồi để nó chạy.
4. *Đầu dò* ghi lại từng ion bay đến. Một ion làm bật ra cả một trận mưa nhỏ các electron, và trận mưa ấy thì đếm được.
5. *Máy tính* đổi thời gian thành $m/z$, và đổi số ion bay đến thành chiều cao.

Vậy thiết bị nói điều gì, và bỏ sót điều gì? Nó cho biết với mỗi $m/z$ có bao nhiêu ion đã đến. Nó không nói gì về những mảnh không mang điện. Chúng bị bơm hút đi, và ta phải tìm ra chúng bằng suy luận: nếu phân tử có 44 u và một ion có 29 u thì còn thiếu 15 u. Thám tử sẽ nói rằng mảnh bị thiếu đã để lại một lỗ hổng có hình $\ce{CH3}$. Cả Chương 4 dựa vào những lỗ hổng như thế.

::: figure fig:mas-who-arrives {fig=a2-02-check-who-arrives width=1}
Cho câu hỏi bên dưới. Bốn thời điểm đến đích trên đường bay của @ex:mas-the-race, và bốn ion.
:::

::: check chk:mas-who-arrives
Đường bay là đường bay của @ex:mas-the-race. Có bốn loại ion đến đích, ở A, B, C và D. Các ion là $\ce{N2^{.+}}$ (28 u), $\ce{H2O^{.+}}$ (18 u), $\ce{Ar^+}$ (40 u) và $\ce{Ar^{2+}}$.

1. Hãy ghép ion với thời điểm. Có một ion bạn phải nhìn kĩ lần nữa.
2. Vì sao nguyên tử argon mất hai electron không đến cùng lúc với nguyên tử mất một electron?
3. Một phân tử nước đi qua nguồn ion mà không bị đập trúng. Khi nào nó đến đích?
:::
