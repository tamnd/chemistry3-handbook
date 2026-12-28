---
title: Calcite vào và ra
source: content/E4-geochemistry/11-water-underground/04-calcite-in-and-out.md
source_hash: 1bb8dc48
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đá tách ra trong một chai đậy kín {#sec:gwt-bottle}

Đây là cái chai của mạch nước Blackbird Creek, vào ngày đầu và sau sáu tháng [@hem1985, Table 11].

| tính bằng mg/L | tại mạch nước | sáu tháng sau | đã mất |
|:--|--:|--:|--:|
| calcium | 93 | 22 | 71 |
| hydrogencarbonate | 556 | 297 | 259 |
| magnesium | 58 | 54 | 4 |
| natri | 15 | 15 | 0 |
| chloride | 16 | 17 | −1 |
| pH | 7,54 | 8,40 | |

Table: Một thứ nước, hai lần đo. Bản báo cáo nói rằng calcium carbonate đã tách ra trong chai.

Chuyện gì đã xảy ra? Nhiều người sẽ nói: một phần nước đã bay hơi, nên không còn chỗ cho đá. Hãy nhìn natri và chloride. Nếu một nửa nước đã mất thì phải có 30 mg/L natri. Ở đây có 15. *Không có nước nào rời khỏi chai.* Vậy mà 71 trong 93 mg calcium đã thành đá.

Hẳn là một thứ khác đã rời đi. Hãy đọc phương trình của Tập P2 từ phải sang trái (@rxn:sto-cave):
$$ \ce{Ca^2+ + 2HCO3- -> CaCO3 + CO2 + H2O} . $$
Khí đi, và đá phải theo. Trong chai, việc này diễn ra trong vòng sáu tháng. Ở gờ đá của một con suối, khí thoát ra nhanh hơn nhiều, vì nước đang rơi có nhiều bề mặt.

::: figure fig:gwt-gas-leaves {fig=e4-11-the-gas-leaves-the-stone-stays width=1}
Một giọt nước trong không khí ẩm đến mức không gì khô đi được. Khí rời khỏi nó. Giọt nước vẫn to như cũ, và calcite lớn lên ở mép.
:::

::: figure fig:gwt-three-views {fig=e4-11-three-views-a-drop-builds width=1}
Một giọt nước ở đầu một nhũ đá, ba lần: như bạn nhìn thấy, như các ion và một phân tử đang rời đi, và như một phương trình.
:::

## Bốn áp suất, bốn thứ nước {#sec:gwt-third-root}

Nước chứa được bao nhiêu calcite? Điều đó tuỳ vào lượng khí đang cân bằng với nó. @der:sto-calcite-co2 có phép tính. Đây là kết quả cho bốn nơi.

::: example ex:gwt-four-waters (Bốn thứ nước bão hoà calcite)
Nước tinh khiết nằm trên calcite ở 25 °C, dưới bốn áp suất carbon dioxide. Nó chứa những gì?

| nơi có không khí như thế | áp suất, bar | calcium, mg/L | calcite, mg/L | pH |
|:--|--:|--:|--:|--:|
| ngoài trời | $4{,}2 \times 10^{-4}$ | 19,6 | 49 | 8,18 |
| một lớp đất | 0,010 | 56 | 139 | 7,26 |
| một lớp đất giàu khí hơn | 0,030 | 80 | 201 | 6,95 |
| mức giàu nhất còn thường gặp | 0,10 | 120 | 299 | 6,60 |

Table: Tính với nồng độ thay cho hoạt độ. Nước thật chứa nhiều hơn 10 đến 20 phần trăm (@sec:sto-six).

*Điều này có nghĩa là:* cả bốn thứ nước đều có chỉ số bằng không. Thứ nào cũng bão hoà, mỗi thứ trong không khí của riêng nó. Khí quyết định thế nào là "bão hoà".
:::

Bây giờ đến chữ cái của bạn. Một trăm lần áp suất ngoài trời là 0,042 bar. Ở đó một lít nước chứa 224 mg calcite, còn ngoài trời là 49. Như vậy là gấp 4,6 lần, nên B đúng.

Vì sao chỉ có thế? Mỗi bước của phản ứng tạo ra một $\ce{Ca^2+}$ và hai $\ce{HCO3-}$. Nước càng đầy thì *cả hai* càng cản bước tiếp theo. Nếu chỉ có khí để bù lại, lượng khí phải tăng theo luỹ thừa bậc ba. Viết ra, với $P$ là áp suất của khí,
$$ [\ce{Ca^2+}] = \sqrt[3]{\frac{K\,P}{4}} , \qquad \text{tính bằng mg/L vào khoảng } 258\,\sqrt[3]{P/\qty{1}{bar}} . $$ {#eq:gwt-calcite-with-gas}
Đây lại là @eq:sto-cube. Nó đúng cho nước chỉ mới gặp calcite và khí, ngoài ra không gặp gì khác.

::: figure fig:gwt-calcite-gas {fig=e4-11-calcite-against-gas width=1 interactive=calcite-against-gas}
Calcium trong nước bão hoà calcite, theo áp suất của carbon dioxide. Đường cong lúc đầu dốc, về sau thoải dần. Các chấm là bốn thứ nước của @ex:gwt-four-waters.
:::

Đường cong cho chỉ số một ý nghĩa thứ hai. Hãy giữ nguyên lượng khí và chỉ nhìn calcium. Tích số ion cũng tăng theo luỹ thừa bậc ba của nó. Vậy một thứ nước có calcium gấp đôi mức mà lượng khí của nó cho phép thì có chỉ số $3 \times \log 2 = 0{,}9$, và
$$ \mathrm{SI} = 3 \log \frac{[\ce{Ca^2+}]}{[\ce{Ca^2+}]_\text{bão hoà}} . $$ {#eq:gwt-si-cube}
Chỉ số +1 nghe như thừa gấp mười lần. Tính theo calcium thì chỉ gấp 2,2 lần.

## Khí trước, đá sau {#sec:gwt-first-gas}

Hãy theo thứ nước ở hàng thứ ba, từ 0,030 bar, ra khỏi ngọn đồi. Nó gặp không khí ngoài trời. Có hai việc phải xảy ra, và một việc nhanh hơn việc kia.

::: example ex:gwt-curtain (Một lít để lại gì ở gờ đá)
*Khí.* Giả sử chưa có đá nào tách ra. Calcium và hydrogencarbonate giữ nguyên, còn khí giảm từ 0,030 bar xuống $4{,}2 \times 10^{-4}$. Mỗi lần áp suất giảm còn một phần mười, pH tăng gần một đơn vị, và theo @eq:gwt-si-short thì chỉ số cũng vậy. Áp suất giảm còn 1/71, mà logarit của 71 là 1,85. Phép tính đầy đủ cho pH 8,78 và chỉ số +1,81.

*Đá.* Bây giờ calcite tách ra cho đến khi chỉ số trở lại bằng không. Thứ nước rời ngọn đồi với 80,3 mg/L calcium cuối cùng còn 19,6. Hiệu là 60,8 mg calcium, tức là 152 mg calcite từ mỗi lít.

*Một tấm rèm.* Một mét vuông rèm đá dày 1 cm nặng 27 kg. Đó là toàn bộ calcite của 180 000 lít. Một con suối chảy mỗi giây một lít mang đến chừng ấy trong hai ngày.

*Kiểm tra.* Rèm đá không dày thêm một xentimét trong hai ngày. Phần lớn đá không tách ra ở gờ đá. Nó tách ra ở phía dưới, hoặc không kịp tách ra chút nào trước khi con suối gặp một dòng sông.
:::

Vậy từ cửa đến gờ đá, nước đã quá mức bão hoà rất xa mà vẫn trong. Đó là việc của khí.

Có thấy được điều này ở những mạch nước thật không? Các bản phân tích không ghi lượng khí, nhưng bạn tính được nó từ hydrogencarbonate và pH.

| mạch nước | đá | khí trong nước, bar | gấp mấy lần ngoài trời | chỉ số của calcite |
|:--|:--|--:|--:|--:|
| Big Spring, Alabama | đá vôi | 0,0042 | 10 | −0,18 |
| Blackbird Creek, California | không ghi | 0,012 | 28 | +0,42 |
| cũng thứ nước ấy sau sáu tháng | một cái chai | 0,0011 | 2,5 | +0,67 |
| Blue Springs, Arizona | đá vôi | 0,24 | 580 | +0,10 |

Table: Tính từ các bản phân tích trong [@hem1985], có kể hoạt độ và các cặp ion. Cái chai được lấy ở 25 °C. pH của Blue Springs được đo trong phòng thí nghiệm, nên ở chính mạch nước có thể có nhiều khí hơn và chỉ số thấp hơn.

Tất cả đều có nhiều khí hơn không khí, nên ra ngoài thì tất cả đều phải mất khí. Blue Springs để lại nhiều đá đến mức đá phủ kín lòng con sông ở phía dưới [@hem1985]. Còn cái chai sau nửa năm vẫn ở +0,67: ngay cả calcite cũng thong thả.

Thứ đá ấy gọi là *travertine*. Nó lớn lên ở chỗ nước bắn tung toé, vì ở đó khí thoát ra dễ nhất [@wikipediatravertine2026]. Cây cỏ trong suối cũng giúp vào, vì chúng cũng lấy carbon dioxide.

## Hang động hình thành thế nào {#sec:gwt-cave}

::: figure fig:gwt-cave {fig=e4-11-a-cave-in-four-steps width=1}
Bốn bước. Mưa nhận khí trong đất. Nước làm một khe nứt rộng ra. Khe nứt thành hang, và mặt nước ngầm hạ xuống. Không khí tràn vào, và giờ đây cũng loại nước ấy lại xây.
:::

Cùng một thứ nước vừa đào vừa xây. Cái thay đổi là không khí. Khi khe nứt còn đầy nước, khí không có lối ra, và nước đói ăn dần vách khe. Khi thung lũng bên ngoài sâu thêm, mặt nước ngầm hạ xuống và hang cạn nước. Không khí có ít carbon dioxide tràn vào. Từ đó, mỗi giọt nước rỉ qua trần hang đều mất khí và để lại đá.

*Ở đây xem hình là đủ.* Trong một chỗ trũng dưới lòng đất, khí này có thể dồn lại đến mức không khí ở đó nguy hiểm đến tính mạng. Tập E5 giải thích điều này.

Nhưng có một điều lạ. Khe nứt thì dài và hẹp. Nước đói đi vào khe hẳn phải bão hoà ngay sau mấy mét đầu, rồi không làm được gì nữa. Vậy làm sao một cái hang lớn lên được ở sâu trong lòng núi?

## Hai thứ nước bão hoà {#sec:gwt-mixing}

Một câu trả lời nằm ở đường cong uốn (@sec:sto-mixing). Hãy lấy hai thứ nước từ hai khe nứt, cả hai đều bão hoà calcite. Nước A đã cân bằng với 0,0030 bar và chứa 93 mg calcite trong một lít. Nước B đã cân bằng với 0,10 bar và chứa 299 mg. Chúng gặp nhau, mỗi thứ một lít.

::: figure fig:gwt-mix {fig=e4-11-two-full-waters-mix width=1 interactive=two-full-waters-mix}
Calcium theo lượng carbon dioxide tự do trong nước. Mọi thứ nước bão hoà đều nằm trên đường cong. Mọi hỗn hợp của A và B nằm trên đoạn thẳng nối chúng, phía dưới đường cong. Một hỗn hợp hoà tan calcite và đi theo mũi tên ngắn cho đến khi về lại đường cong.
:::

Hỗn hợp có 196 mg/L, là giá trị trung bình. Với lượng khí của nó, nó có thể chứa 240. Vậy chỉ số của nó là $3 \log (196/240) = -0{,}26$: nó đang đói. Mỗi lít lấy thêm 29 mg từ vách hang. Nó không lên đến 240, vì hoà tan thêm đá thì tốn khí.

Hai thứ nước đã làm xong việc lại bắt đầu lần nữa ở chỗ các khe của chúng gặp nhau. Ở đó, sâu trong lòng đá, gian hang có thể lớn lên. Hãy thử lần lượt từng tỉ lệ trong @fig:gwt-mix. Một phần nhỏ nước B đánh thức một phần lớn nước A tốt hơn là ngược lại.

::: check chk:gwt-dissolve-or-build
@fig:gwt-check-dissolve nêu bốn chỗ trong một ngọn đồi đá vôi. Với mỗi chỗ, hãy nói calcite tan ra, lớn thêm hay giữ nguyên, và điều gì làm chỉ số thay đổi.
:::

::: figure fig:gwt-check-dissolve {fig=e4-11-check-dissolve-or-build width=1}
Cho câu tự kiểm tra ở trên. Bốn chỗ trong một ngọn đồi.
:::
