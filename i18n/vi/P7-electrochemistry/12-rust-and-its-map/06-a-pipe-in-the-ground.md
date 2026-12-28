---
title: Chiếc ống dưới đất
source: content/P7-electrochemistry/12-rust-and-its-map/06-a-pipe-in-the-ground.md
source_hash: 7593df98
translator: agent:vi-2026-12
reviewed_by: ""
---

Dưới một con phố có một ống dẫn khí bằng thép. Nó có lớp phủ bằng nhựa hoặc nhựa đường, và lớp phủ có vài cái lỗ, vì lớp phủ nào cũng có. Bạn không thấy các lỗ, và cũng không tới được chỗ chúng. Làm sao giữ cho sắt trong những cái lỗ ấy đừng ra đi?

## Kẽm ở đầu một sợi dây {#sec:pou-zinc-at-a-wire}

Bằng lời thì bạn đã biết câu trả lời từ Tập P2: nối sắt với một kim loại dễ nhường hơn. Với một chiếc ống, kim loại ấy không cần phải là lớp phủ. Nó có thể nằm trong đất cách đó vài mét, với một sợi dây ở giữa.

::: figure fig:pou-pipe-with-zinc {fig=p7-12-pipe-with-zinc width=1}
Một chiếc ống có lỗ trên lớp phủ, một khối kẽm và một sợi dây. Electron chạy qua dây tới ống. Trong đất, các ion khép vòng lại. Ở cái lỗ, oxygen lấy electron của kẽm. Hình phác.
:::

Bây giờ hãy nói điều ấy bằng hai đường. Oxygen đi tới cái lỗ ở mức trần của nó và lấy 21,6 µA/cm². Trước đây, tất cả đến từ sắt. Bây giờ kẽm gửi electron vào, điện thế của ống giảm, và dòng của sắt giảm theo. Oxygen không nhận ra điều gì. Lúc nào nó cũng có đủ phần của mình. Cái thay đổi là ai trả tiền.

::: figure fig:pou-pull-it-down {fig=p7-12-pull-it-down width=1 interactive=pull-it-down}
Một dòng điện từ bên ngoài kéo giao điểm xuống. Thanh đặc là phần oxygen mà sắt còn phải trả, và thanh rỗng là phần đi tới qua sợi dây. Trên giấy bạn thấy bốn chặng. Trên trang mạng bạn kéo dòng điện. Các đường do chúng tôi đặt ra, như trong @fig:pou-two-lines-cross.
:::

::: example ex:pou-how-far-down (Xa bao nhiêu là đủ?)
Các kĩ sư ở Hoa Kỳ giữ một ống thép ở −0,85 V hoặc thấp hơn, so với một nửa pin đồng và đồng sulfat [@cfr192d]. Việc này làm thứ sắt do chúng tôi đặt ra chậm đi bao nhiêu?

*Số không.* Chính quy định ấy cho giá trị này so với điện cực calomel bão hoà: −0,78 V [@cfr192d]. Với 0,244 V cho điện cực ấy, ta được $-0{,}78 + 0{,}244 = \qty{-0.536}{V}$ so với SHE.

*Quãng đi xuống.* Giao điểm khi để tự do là −0,453 V. Vậy ống đi xuống 0,083 V.

*Phần mất.* Đường của sắt nhân mười cho mỗi 0,118 V, nên phần mất giảm $10^{0{,}083/0{,}118} = 5{,}1$ lần. Từ 251 µm trong một năm còn lại 50.

*Dòng điện.* Sắt còn trả 4,2 trong số 21,6 µA/cm². Sợi dây phải mang tới 17,4 còn lại.
:::

Một phần mười vôn là bảy lần. Vì thế một chút xê dịch trên máy đo lại đáng giá đến vậy. Cũng bộ quy định ấy chấp nhận mức dịch 0,100 V là đủ cho thép [@cfr192d].

## Cả hai trục cùng lúc {#sec:pou-both-axes}

Hãy nhìn −0,536 V trên bản đồ của sắt. Nó vẫn *cao hơn* vùng "an toàn" 0,05 V. Các kĩ sư dừng lại quá sớm chăng?

Còn một tác dụng thứ hai, và nó đi dọc theo trục kia. Ở nơi oxygen lấy electron, hydroxide được tạo ra:
$$ \ce{O2(aq) + 2H2O(l) + 4e- -> 4OH-(aq)}. $$
Trước đây, ion sắt mang nó đi thành gỉ. Bây giờ không có ion sắt nào tới, và hydroxide ở lại. Trong cát hay đất ướt nó chỉ rò đi được chậm chạp. Vì thế chất lỏng ở sát thép trở nên kiềm và nghèo oxygen, và bên dưới đó một lớp phim oxide có thể lớn lên [@martinelliorlando2024].

Vậy một khối kẽm đưa ống đi *xuống*, và dần dần đưa nó sang *phải*. Oxygen cũng ít đi. Cả ba điều đều có ích. Vì thế về sau một chiếc ống có thể cần ít dòng điện hơn ngày đầu.

::: figure fig:pou-both-axes {fig=p7-12-both-axes width=0.9}
Điều kẽm làm cho một chiếc ống, trên bản đồ của sắt. Bước đầu đi xuống, trong vài phút. Bước thứ hai đi sang phải và chậm hơn, khi hydroxide gom lại ở thép. Độ dài của bước thứ hai là một lời đoán, và hình vẽ nó bằng mũi tên nét đứt.
:::

Bạn đã gặp mặt kia của chuyện này trong Tập P2. Trên lớp đồng của những con tàu, nước kiềm làm một lớp vỏ kết tủa, và rong rêu bám lên được.

## Thừa một điều tốt {#sec:pou-too-much}

Vì sao không kéo ống xuống hẳn một vôn cho chắc? Hãy nhìn bản đồ lần nữa. Dưới đường phía dưới của mình, nước cho hydrogen. Khi ấy bạn trả tiền cho những electron làm ra khí và chẳng bảo vệ gì. Khí có thể đẩy lớp phủ bong khỏi ống, và nguyên tử hydrogen có thể len vào thép cường độ cao và làm nó giòn (Tập M8).

Và có một kim loại mà với nó, quá thấp tự nó đã nguy hiểm. Bộ quy định cảnh báo về nhôm: dưới −1,20 V trên cùng thang ấy nó có thể bị ăn mòn, vì kiềm tích tụ trên mặt kim loại [@cfr192d]. Nghe thì ngược đời, nhưng bản đồ có chỗ cho điều này. Nhôm chỉ có lớp màng ở giữa hai giá trị pH, và quá nhiều kiềm đưa nó ra khỏi vùng màng ở phía bên phải. Trong @exr:pou-aluminium bạn sẽ tính hai giá trị ấy.

## Ai trả, và trả bao nhiêu? {#sec:pou-who-pays}

Electron không miễn phí. Kẽm trả bằng chính mình.

::: example ex:pou-zinc-bill (Hoá đơn cho thép trần)
Một bức vách thép trần đứng trong nước mặn đứng yên. Một mét vuông cần bao nhiêu kẽm trong một năm, nếu kẽm trả cho toàn bộ oxygen?

*Dòng điện.* Cái trần là 0,216 A/m².

*Điện tích của một năm.* $0{,}216 \times 3{,}156\times10^{7} = \qty{6.82e6}{C}$ cho mỗi mét vuông.

*Kẽm.* Hai electron cho mỗi nguyên tử, nên $6{,}82\times10^{6}/(2 \times 96{\,}485) = 35{,}3$ mol, tức là 2,3 kg.

*Khi có sơn.* Nếu sơn che hết, chỉ trừ một phần trăm, hoá đơn là 23 g.
:::

Vậy lớp phủ và dòng điện đi cùng nhau. Lớp phủ làm hoá đơn nhỏ đi, còn dòng điện chăm lo các lỗ. Đây là câu trả lời tốt hơn từng thứ riêng lẻ. Kẽm không cần ở gần mỗi cái lỗ, nhưng đất phải dẫn điện: trong cát khô, tầm với rất ngắn.

Nếu bạn không muốn trả bằng kẽm, một nguồn điện từ bên ngoài có thể lo việc đẩy, với một cục vật dẫn khác trong đất làm cực thứ hai. Khi ấy nối nhầm cực thì phải trả giá đắt. Nếu ống được nối vào phía sai, nó tan ra, và theo @eq:cor-faraday mỗi ampe lấy đi 9,1 kg sắt trong một năm. Một chiếc ống khác trong cùng khu đất cũng có thể bị hại, khi dòng điện đi tắt qua nó. @exr:pou-neighbour đi theo dòng điện ấy.

::: check chk:a-pipe-in-the-ground
1. Kẽm được nối với ống. Dòng điện của *oxygen* ở ống nhỏ đi, lớn lên hay giữ nguyên? Hãy nói vì sao.
2. Máy đo chỉ −1,10 V cho một ống thép so với nửa pin đồng và đồng sulfat, mà thế của chính nửa pin này là +0,31 V. So với SHE thì ống ở đâu, và ở phía nào của đường hydrogen, nếu pH ở sát thép là 10?
3. Sau một năm, kẽm của một con tàu vẫn như mới. Đây có phải tin tốt không?
4. Một lớp sơn và một lớp kẽm đều có vết xước. Hãy so sánh điều xảy ra trong hai vết xước. Hãy dùng chữ "điện thế".
:::

Bây giờ bạn có hai đường, một tấm bản đồ, một cái thang và một cách dời một điểm. Đã đến lúc dùng chúng cho một thứ đang gỉ. Mục sau dành cho bàn bếp, và mục sau nữa trở lại sông Mississippi.
