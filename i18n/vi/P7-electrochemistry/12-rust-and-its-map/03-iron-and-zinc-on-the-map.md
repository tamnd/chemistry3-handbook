---
title: Sắt và kẽm trên bản đồ
source: content/P7-electrochemistry/12-rust-and-its-map/03-iron-and-zinc-on-the-map.md
source_hash: 9271581a
translator: agent:vi-2026-12
reviewed_by: ""
---

Thả một chiếc kẹp sắt vào cốc nước. Chiếc kẹp có một điện thế, và cốc nước có một pH. Hai số ấy hợp lại thành một điểm trên bản đồ. Nhưng nước cũng có tiếng nói về chỗ của điểm này, vì chính nước có thể nhường và nhận electron.

## Hai đường biên của nước {#sec:pou-water-lines}

Kéo electron ra khỏi nước đủ mạnh thì nước cho oxygen. Đẩy electron vào đủ mạnh thì nước cho hydrogen. Mỗi việc có một đường, và cả hai đường nghiêng như nhau, một $\ce{H+}$ cho mỗi electron.

::: law law:pou-water-lines (Hai đường của nước) {lean="none: hai định luật Nernst với các giá trị lấy từ bảng"}
Ở 25 °C, khi cả hai khí ở 1 bar, nước bền giữa hai đường:
$$ E_{\ce{O2}} = \qty{1.229}{} - \qty{0.0592}{}\,\mathrm{pH}, \qquad E_{\ce{H2}} = -\qty{0.0592}{}\,\mathrm{pH} \qquad (\text{tính bằng vôn, so với SHE}). $$ {#eq:pou-water}
Trên đường phía trên, nước có thể cho oxygen. Dưới đường phía dưới, nước có thể cho hydrogen. Khoảng cách giữa hai đường là 1,229 V ở mọi pH.
:::

::: figure fig:pou-water-has-two-lines {fig=p7-12-water-has-two-lines width=0.9}
Giữa hai đường, nước bền. Kim loại nằm dưới đường phía trên có thể mất electron cho oxygen. Nằm dưới đường phía dưới thì có thể mất cho chính nước. Hình tính ra từ [@wagman1968].
:::

Hãy đọc hình từ phía kim loại. Oxygen lấy được electron của mọi kim loại có điện thế *thấp hơn* đường phía trên. Nước lấy được của mọi kim loại nằm dưới đường phía dưới. Vậy đường phía trên thuộc về một bên nhận cần có không khí, và đường phía dưới thuộc về một bên nhận lúc nào cũng có mặt.

::: example ex:pou-water-at-seven (Nước trung tính)
Ở pH 7 hai đường nằm ở đâu? Nước hoàn toàn không có không khí có tấn công sắt được không?

*Hai đường.* $E_{\ce{O2}} = 1{,}229 - 7 \times 0{,}05916 = \qty{0.815}{V}$ và $E_{\ce{H2}} = \qty{-0.414}{V}$. Bạn biết cả hai từ giọt nước trong @sec:cor-two-halves.

*Sắt.* Với $10^{-6}$ mol/L $\ce{Fe^2+}$, đường của sắt nằm ở −0,586 V. Như thế là thấp hơn đường của hydrogen 0,17 V. Vậy sắt có thể nhường electron cho nước trung tính, và hydrogen sẽ bay ra. Sắt làm việc ấy thật, nhưng chậm đến mức bạn không thấy bọt khí nào. Bản đồ nói "có thể". Nó không nói "bạn sẽ thấy".
:::

## Bản đồ của sắt {#sec:pou-map-of-iron}

Bây giờ hãy đặt hai đường ấy lên tấm bản đồ của mục trước.

::: figure fig:pou-map-of-iron {fig=p7-12-map-of-iron width=1}
Sắt trong nước ở 25 °C với $10^{-6}$ mol/L sắt tan. Trong vùng thấp nhất, kim loại an toàn. Trong các vùng sáng, nó tan. Trong các vùng tô đậm, một oxide rắn bền, và oxide ấy có thể thành một lớp màng. Hai nét đứt mảnh là hai đường của nước. Hình tính ra từ [@wagman1968], chỉ với các ion, $\ce{Fe3O4}$ và $\ce{Fe2O3}$.
:::

Tên các vùng rất ngắn, nên hãy nói rõ chúng có nghĩa gì:

- **An toàn.** Kim loại có năng lượng thấp nhất. Nó không tan, dù để bao lâu.
- **Tan.** Một ion có năng lượng thấp nhất. Kim loại có thể đi ra nước.
- **Màng.** Một chất rắn có năng lượng thấp nhất. Kim loại có thể biến thành chất ấy. Nếu chất rắn bám chặt và không có lỗ, nó chặn phần còn lại.

Hãy tìm một chỗ mà ở đó sắt an toàn và nước cũng bền. Không có chỗ nào. Đường của sắt chỉ gặp đường của hydrogen ở pH 9,91, mà ở đó kim loại đã thua magnetite rồi. Từ đó trở đi đường biên của magnetite tiếp quản, và nó chạy thấp hơn đường của hydrogen 87 mV ở mọi pH. Vậy sắt không bao giờ tự nó an toàn trong nước. Chiếc đinh nào cũng chỉ là đồ đi mượn.

Đồng thì khác. Đường biên của đồng với $\ce{Cu^2+}$ ở $10^{-6}$ mol/L nằm gần +0,16 V, cao hơn hẳn đường của hydrogen. Vậy có một dải rộng mà trong đó đồng an toàn *và* nước bền. Nước tinh khiết không có oxygen không tấn công được đồng. Vì thế đồng kim loại có thể nằm thành cục trong lòng đất, còn sắt thì thường ra khỏi mỏ ở dạng oxide.

Bản đồ của ta thiếu hai thứ, và ta nói thẳng ra. Trong kiềm mạnh, sắt lại có thể tan, thành một ion có oxygen gắn vào. Còn gỉ trên một chiếc đinh thật không phải là $\ce{Fe2O3}$. Phần lớn nó là $\ce{FeOOH}$, và gỉ mới thì ướt và xốp. Các năng lượng gần nhau, nên các đường biên chỉ dời đi ít, nhưng chất rắn là một chất khác.

## Cốc của bạn ở đâu? {#sec:pou-where-is-your-glass}

Bạn biết pH của nhiều loại nước. Như thế có cho bạn một điểm trên bản đồ không?

::: figure fig:pou-glasses-on-the-map {fig=p7-12-glasses-on-the-map width=1}
Năm loại nước trên bản đồ của sắt: giấm ở pH 2,4, nước mưa ở 5,6, nước biển ở 8,1, soda giặt ở 11,6 và nước vôi trong ở 12,6, thay cho phần nước bên trong bê tông. pH cho một đường đứng thẳng, không cho độ cao. Các thanh cho thấy điện thế của sắt có thể nằm ở đâu, từ đường của sắt đến đường của oxygen.
:::

Nó cho bạn nửa điểm. pH là một đường đi từ đáy lên đỉnh. Sắt ngồi cao bao nhiêu trên đường ấy thì bạn phải đo, hoặc tìm từ hai luồng như trong @sec:pou-where-lines-cross. Một máy đo và một điện cực so sánh làm việc ấy trong một phút, và đó là thứ các kĩ sư trong thung lũng sông Mississippi đã có.

Vậy mà chỉ riêng đường ấy cũng cho biết vài điều. Trong giấm, nó đi qua "an toàn" và "tan", và chỉ gặp một lớp màng ở gần +0,6 V. Không chiếc kẹp nào trong cốc lên tới đó. Trong soda giặt, nó hoàn toàn không chạm vào vùng của các ion. Từ −0,77 V trở lên, trên sắt có một chất rắn, đầu tiên là $\ce{Fe3O4}$, và trên −0,47 V là $\ce{Fe2O3}$.

Đây là lí do vì sao thép có thể bền bên trong bê tông. Vôi trong những lỗ xốp ướt giữ pH ở gần pH của nước vôi trong, nằm sâu trong vùng của các chất rắn. Tập M8 kể vì sao ở đó lớp màng vẫn có thể mất đi.

## Kẽm có mái nhà hẹp {#sec:pou-map-of-zinc}

Đây là loại bản đồ ấy cho thứ kim loại bảo vệ sắt.

::: figure fig:pou-map-of-zinc {fig=p7-12-map-of-zinc width=1}
Kẽm trong nước ở 25 °C, với $10^{-6}$ mol/L kẽm tan. Kim loại chỉ an toàn ở dưới −0,94 V. Đường biên đứng thẳng ở pH 8,77 ngăn ion với oxide. Ở pH cao oxide lại tan, và ta không vẽ đường biên ấy vì bảng của ta không có giá trị cho ion được tạo thành. Hình tính ra từ [@wagman1968].
:::

Đường nằm ngang ở $-0{,}762 - 0{,}177 = -0{,}940$ V, thấp hơn đường của sắt 0,35 V. Oxide bắt đầu từ pH 8,77, và đường biên của nó với kim loại là $E = -0{,}421 - 0{,}0592\,\mathrm{pH}$. Vậy kẽm còn kém an toàn hơn sắt. Với nước mưa, bản đồ nói "tan". Thế mà một lớp kẽm phủ trên thép bền hàng chục năm ngoài trời (@sec:cor-how-long).

Sai ở chỗ nào? Bản đồ của ta chỉ biết kẽm, nước và các ion của chúng. Trong không khí có carbon dioxide, và với chất này kẽm tạo thành một chất rắn không có trên bản đồ. Bản đồ chỉ cho thấy những quốc gia mà người vẽ đã đưa vào. Nếu thiếu một chất rắn, bản đồ không thể báo cho bạn.

## Hai cách để còn sáng {#sec:pou-two-ways-to-stay-bright}

Hãy trở lại hai chiếc kẹp ở đầu chương. Bạn đã viết ra một chữ cái. Câu trả lời là B, và bản đồ cho thấy vì sao.

Chiếc kẹp có kẽm đã bị *kéo xuống*. Kẽm nhường electron, và chúng dồn vào chiếc kẹp cho tới khi điện thế của kẹp gần bằng điện thế của kẽm, chừng −0,75 V trong nước muối. Mức này thấp hơn −0,586 V. Vậy chiếc kẹp đứng trong vùng "an toàn". Nó sáng vì nó là sắt và không thể thôi làm sắt.

Chiếc kẹp trong nước soda giặt đã *dời sang phải*. Ở pH 11,6 vùng của các ion không còn nữa. Chiếc kẹp đứng dưới một lớp màng rắn dày vài nanômét, mỏng đến mức bạn không thấy. Nó sáng vì nó đã gỉ rồi, gỉ một chút, và gỉ đúng chỗ.

Bạn tin chiếc nào hơn? Lấy kẽm đi thì chiếc thứ nhất leo lên ngay và bắt đầu tan. Làm xước chiếc thứ hai thì nó tự lành. Nhưng nếu cho muối vào nước soda giặt, lớp màng có thể thủng, còn kẽm thì chẳng bận tâm. Vậy chúng có những kẻ thù khác nhau.

Câu trả lời A chỉ nghĩ đến một kiểu bảo vệ. Bản đồ có chỗ cho nhiều hơn, vì nó có hai trục. Bạn có thể đi xuống, hoặc đi sang phải. Còn cách thứ ba là đi lên. Nếu phía trên một kim loại có vùng màng, nhiều oxygen hơn có thể nâng nó lên vùng ấy. Ta sẽ nói về việc này ở @sec:pou-more-oxygen.

## Điều bản đồ không nói {#sec:pou-silent}

::: figure fig:pou-what-the-map-is-silent-about {fig=p7-12-what-the-map-is-silent-about width=1}
Cái gì đi vào bản đồ, cái gì đi ra, và ba câu hỏi mà bản đồ không trả lời được: nhanh đến đâu, với những ion nào khác, và chất rắn có bám hay không.
:::

Bản đồ theo điện thế và pH là một hình vẽ các năng lượng. Vì thế nó có cái mạnh và cái yếu của mọi định luật về năng lượng. Khi nó nói "an toàn", bạn có thể tin, miễn là trong nước không có gì mà bản đồ không biết. Khi nó nói "tan", nó cho bạn một chiều, và không cho biết gì về thời gian. Nó không biết có muối trong nước, trừ khi có người đã đưa các chloride vào bảng. Còn khi nó nói "màng", nó chỉ nói rằng một chất rắn bền. Chất rắn ấy phủ lên kim loại như một lớp vecni hay nằm bên cạnh như vụn bánh, bạn phải tự tìm hiểu.

::: figure fig:pou-check-read-the-map {fig=p7-12-check-read-the-map width=0.9}
Cho các câu hỏi dưới đây. Ba điểm trên bản đồ của sắt.
:::

::: check chk:iron-and-zinc-on-the-map
1. Mỗi điểm K, L và M của @fig:pou-check-read-the-map nằm trong vùng nào? Ở đó điều gì có thể xảy ra với sắt?
2. Bạn đưa điểm L xuống 0,3 V mà không đổi nước. Bạn đã làm gì với sắt, và làm bằng cách nào?
3. Một người bạn đọc được "màng" cho nước mưa có nhiều không khí, và nói rằng sắt không gỉ trong mưa. Bạn ấy đã quên câu nào trong ba câu hỏi?
4. Sắt nằm sâu dưới một cánh đồng ướt, nơi oxygen không tới. pH là 7. Bây giờ đường nào của nước là bên nhận duy nhất? Sắt có an toàn không?
:::

Bản đồ đã cho ta biết sắt có thể đi đâu. Những chiếc ống ở sông Mississippi đòi ta nhiều hơn thế, vì chiếc nào cũng có thể mất đi, mà chỉ vài chiếc mất thật. Vậy bây giờ ta hỏi về số micrômét.
