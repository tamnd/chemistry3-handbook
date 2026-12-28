---
title: Một bánh xe có răng
source: content/B2-metabolism-and-bioenergetics/11-mitchell-and-the-turning-enzyme/03-a-wheel-with-teeth.md
source_hash: 512ac938
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái gì quay và cái gì đứng yên {#sec:mtc-parts}

::: definition def:mtc-atp-synthase (ATP synthase) {lean="none: một định nghĩa, không có gì để chứng minh"}
**ATP synthase** là enzyme làm ra ATP từ ADP và phosphate khi H⁺ chạy xuyên qua nó, từ phía cao của một bức tường sang phía thấp. Một phần của nó quay, còn phần kia đứng yên.
:::

Đó là một cỗ máy theo đúng nghĩa đen. Trong đó có một bánh xe, một cái trục, một cái đầu với ba cái túi, và một tay giữ. @fig:mtc-parts vẽ phác chúng.

::: figure fig:mtc-parts {fig=b2-11-parts-of-the-wheel width=1 interactive=whole-machine}
Các bộ phận, với bên ngoài ở trên và bên trong ở dưới, như ở Chương 10. Màu đậm thì quay, màu nhạt thì đứng yên. Trên trang web, bạn xoay cỗ máy đã đo được trong không gian: các chuỗi của mục 5ARA, lấy từ bò, vẽ thành những sợi chỉ đi qua các amino acid.
:::

- *Cái vành* nằm trong tường. Trong ti thể của chúng ta, vành ghép từ tám protein giống nhau, đứng sát nhau như các thanh ván của một cái thùng. Mỗi protein là một *răng*. Cái vành quay.
- *Cái trục* gắn chặt vào vành và thò xuống trong cái đầu. Trục không thẳng, và mọi cái khéo nằm ở đó. Nó quay cùng với vành.
- *Cái đầu* là một khối tròn gồm sáu protein, giữa chúng có ba cái túi cho ATP. Cái đầu đứng yên.
- *Tay giữ* bắt đầu ở cạnh vành, chạy xuống dọc theo trục, và nắm lấy cái đầu từ bên dưới. Không có tay giữ thì cái đầu sẽ quay theo trục, và chẳng có gì được làm ra. Ở cạnh vành, tay giữ có hai lối thông cho H⁺.

Cả cỗ máy có khối lượng khoảng 600 kg/mol [@zhou2015]. Chúng tôi đã đo nó trong cấu trúc: từ mép trên của vành đến mép dưới của cái đầu là 21 nm. Gần năm trăm cỗ máy như thế xếp chồng lên nhau mới được một phần trăm milimét.

::: figure fig:mtc-ring-of-eight {fig=b2-11-ring-of-eight width=1}
Cái vành nhìn từ bên ngoài, vẽ thành một sợi chỉ đi qua các amino acid của tám protein giống nhau (2XND, lấy từ bò). Các chấm đậm là những nhóm acid chở H⁺. Mỗi nhóm cách trục quay từ 16 đến 17 Å, và nằm ở lưng chừng bức tường.
:::

## Con đường của một proton {#sec:mtc-road}

H⁺ làm quay một bánh xe bằng cách nào? Không phải như nước làm quay cối xay. Chẳng có dòng nước nào đập vào bánh xe từ bên cạnh. Cái mẹo ở đây tinh hơn.

Ở giữa mỗi răng có một nhóm acid. Đó là một glutamate, amino acid có nhóm $\ce{COOH}$ ở cuối mạch bên. Nhóm này có hai trạng thái: $\ce{COO-}$ mang điện, hoặc $\ce{COOH}$ không mang điện. Còn quanh vành là *dầu*. Bạn biết dầu nói gì với một điện tích rồi đấy.

::: figure fig:mtc-road {fig=b2-11-road-of-one-proton width=1}
Vào bằng một lối thông, đi một vòng cùng với vành, ra bằng lối thông kia. Hai lối thông không gặp nhau.
:::

Ở cạnh vành, tay giữ có hai lối thông, và mỗi lối chỉ đi được nửa bức tường. Một lối mở ra bên ngoài, lối kia mở vào bên trong [@zhou2015]. Một H⁺ đi vào thì không thể đi thẳng. Nó làm thế này (@fig:mtc-road).

1. H⁺ từ bên ngoài vào, xuống đến giữa tường, và ở đó gặp một cái răng có $\ce{COO-}$.
2. H⁺ ngồi xuống đó. Bây giờ cái răng có một $\ce{COOH}$ và không mang điện, nên nó được phép đi ra vùng dầu.
3. Vành quay tiếp. H⁺ ngồi trên đó, đi gần trọn một vòng.
4. Ở cuối vòng, cái răng đến lối thông thứ hai. Ở đó H⁺ xuống xe và đi vào bên trong.
5. Cái răng lại mang điện. Nó phải ở gần các lối thông, nơi có nước và một nhóm dương của tay giữ đang chờ. Nó không thể quay lại vùng dầu.

Điều số 5 là điều quan trọng nhất. *Nó tạo ra hướng quay.* Một cái răng mang điện không đi vào dầu được, nên vành không quay lui được. Chỉ cái răng vừa nhận một H⁺ mới được tự do ra đi.

Vậy mỗi H⁺ đi vào làm vành tiến *một* răng. Với tám răng, đó là một phần tám vòng, tức 45°.

::: example ex:mtc-first-proton (H⁺ ngồi trên xe bao lâu?)
Một cái vành có tám răng quay một vòng trong 10 ms. Trong một giây có bao nhiêu H⁺ đi qua, và một H⁺ ngồi trên răng của mình bao lâu?

*Lời giải.* Một giây có 100 vòng, và mỗi vòng nhận tám H⁺. Thế là 800 trong một giây. Một H⁺ đi gần trọn một vòng, vậy là gần 10 ms.

*Kiểm tra.* Lúc nào cũng có khoảng bảy cái răng đang chở H⁺ qua vùng dầu. Bảy H⁺, mỗi hạt đi khoảng 9 ms, cho $7/0{,}009 \approx 800$ trong một giây.
:::

## Một bước tới, một bước lui {#sec:mtc-ratchet}

Vậy cái gì *đẩy* cái vành? Có lẽ bạn nghĩ đến một bàn tay. Chẳng có bàn tay nào. Trong thế giới của protein, mọi thứ rung lắc suốt ngày. Cái vành tự nó giật qua giật lại, một chút sang trái, một chút sang phải. H⁺ chỉ quyết định cú giật nào *được tính*.

::: figure fig:mtc-ratchet {fig=b2-11-ratchet-of-steps width=1}
Một cái vành tiến lên thế nào khi không có bàn tay nào đẩy: một mô hình với các bước ngẫu nhiên. Đường màu xám không có H⁺ và đi lang thang. Đường có màu thì không được lùi lại qua một răng, một khi H⁺ đã đưa nó qua đó.
:::

Một bánh xe có thể rung về cả hai hướng nhưng chỉ được cho qua ở một hướng thì gọi là *bánh cóc*. Những người đã chụp hình cỗ máy này ở bò nói rằng hình của họ hợp với ý ấy [@zhou2015]. Một tính toán năm 2024 thì tìm thấy cả hai: cái vành rung tới trước rồi bị giữ lại ở đó, sau đó một điện tích kéo nó thêm một đoạn [@blanc2024]. Rung chiếm bao nhiêu, và kéo chiếm bao nhiêu? Câu hỏi ấy người ta còn đang nghiên cứu, và chưa ai nói lời cuối cùng.

Có một điều suy ra được mà không cần chi tiết nào. Nếu H⁺ quyết định hướng, thì khi sức đẩy ở hai phía *bằng nhau*, cái vành giật qua giật lại mà chẳng đi đến đâu. Và nếu sức đẩy đến từ phía kia, bánh xe sẽ quay ngược lại.

## Ba cái túi {#sec:mtc-three-pockets}

Bây giờ hãy xuống tầng dưới, vào trong cái đầu. Ở đó có ba cái túi cho ATP. Xét theo amino acid thì chúng giống hệt nhau. Nhưng cái trục ở giữa thì cong. Nó tựa vào túi này, rồi túi tiếp theo, rồi túi thứ ba. Vì vậy, ở mỗi thời điểm, ba cái túi có ba hình dạng khác nhau [@wikipediaatpsynthase2026].

- *Mở.* Túi thả thứ đang ở trong nó, và thứ mới có thể vào.
- *Lỏng.* ADP và phosphate được giữ, nhưng không chặt.
- *Chặt.* Hai thứ ấy bị ép vào nhau, và chúng là ATP.

::: figure fig:mtc-three-pockets {fig=b2-11-three-pockets width=1}
Cái đầu nhìn từ trên xuống, ở ba thời điểm, mỗi thời điểm cách thời điểm trước một phần ba vòng. Hãy lấy ngón tay theo dõi một cái túi: lỏng, chặt, mở.
:::

Hãy quay cái trục một phần ba vòng. Túi đang lỏng thành chặt, túi đang chặt thì mở, và túi đang mở thành lỏng. Một ATP rơi ra. Sau trọn một vòng, mỗi túi đã đi qua cả ba hình dạng, và có *ba* ATP.

Bạn có thấy là chẳng có H⁺ nào đến gần một ATP không? H⁺ đi xuyên qua tường. ATP được làm ra ở cách đó hơn 10 nm. Ở giữa chỉ có một cái trục đang quay. Nếu có ai hỏi năng lượng đi từ proton vào ATP bằng cách nào, bây giờ bạn trả lời được bằng hai chữ: *cơ học*.

## Làm ra thì dễ, buông ra mới khó {#sec:mtc-easy}

Vậy trong cái vòng này, công được trả ở chỗ nào? Gần như ai cũng nói: ở chỗ ADP và phosphate bị ép vào nhau. Nghe đúng quá.

Thật ra thì ngược lại. Trong túi chặt, ATP được làm ra gần như không mất gì! Paul Boyer nói thế này: năng lượng không phải chủ yếu dùng để tạo ra ATP. Nó được dùng để gắn phosphate, và trên hết là để *buông ra cái ATP đang bị giữ chặt* [@wikipediaboyer2026].

::: figure fig:mtc-easy {fig=b2-11-easy-to-make-hard-to-let-go width=1}
Cái giá dọc theo đường đi, vẽ phác. Hai đầu cách nhau khoảng 50 kJ/mol, và điều đó do tế bào định. Đoạn dốc nằm ở đâu giữa hai đầu là việc của enzyme. Các độ cao ở giữa không phải là số đo.
:::

Làm sao enzyme dời được cái giá từ chỗ này sang chỗ khác? Bạn biết câu trả lời từ Chương 3. ATP đắt là đắt *trong nước*. Ở đó các điện tích của ATP đẩy nhau, còn ADP và phosphate thì có nước bao quanh và có nhiều chỗ để chia điện tích (@sec:adp-count-bonds). Trong một cái túi chặt thì hầu như không có nước, và protein có sẵn các nhóm vừa khít với ATP. Trong đó, ATP và cặp ADP với phosphate có giá gần bằng nhau. Nhưng bây giờ cái túi giữ ATP chặt đến nỗi ATP sẽ chẳng bao giờ ra. Mở một cái túi như thế thì tốn công. Cái trục trả giá cho *việc đó*.

::: example ex:mtc-torque (Sức đẩy của cái trục có khớp không?)
Năm 1997, một nhóm ở Nhật Bản đã làm cho người ta nhìn thấy cái trục của một cái đầu riêng lẻ. Họ gắn vào trục một sợi protein phát sáng, đủ dài để nhìn thấy dưới kính hiển vi. Rồi họ cho ATP vào cái đầu. Nó chạy ngược, tách ATP, và sợi protein quay hết vòng này đến vòng khác, hơn một trăm vòng, luôn theo một hướng. Mômen quay ít nhất là 40 pN·nm [@noji1997]. Với một phần ba vòng, đó là bao nhiêu công?

*Lời giải.* Công của một mômen quay là mômen nhân với góc, và một phần ba vòng là $2\pi/3 = 2{,}09$. Vậy $40 \times 2{,}09 = 84$ pN·nm, tức là $8{,}4 \times 10^{-20}$ J cho một ATP. Cho một mol:
$$ \qty{8.4}{} \times 10^{-20} \times \qty{6.022}{} \times 10^{23} = 50\ \text{kJ/mol} . $$

*Kiểm tra.* Hãy so với giá của ATP trong tế bào, khoảng 50 kJ/mol. Một sợi chỉ dưới kính hiển vi và một bảng nồng độ cho cùng một con số! Hai thứ ấy chẳng dính dáng gì đến nhau, trừ một điều là cả hai đều đúng.
:::

Thí nghiệm này còn làm được một việc khác. Cho đến lúc ấy, chuyện quay chỉ là một ý của Boyer và một bức hình của John Walker, người có nhóm nghiên cứu đã tìm ra hình dạng của cái đầu với cái trục cong. Nhờ đó hai ông nhận một nửa giải Nobel Hoá học năm 1997 [@wikipediaatpsynthase2026]. Bây giờ thì người ta *nhìn thấy* nó quay.

Và bạn vừa thấy ở cỗ máy này một điều sắp thành quan trọng. Nó chạy được theo cả hai hướng. Khi H⁺ đẩy mạnh, nó làm ra ATP. Khi H⁺ đẩy yếu và có nhiều ATP, nó tách ATP và bơm H⁺ ra ngoài.

::: check chk:mtc-pockets
@fig:mtc-check-pockets vẽ một cái đầu nhìn từ trên xuống. Cái trục sắp quay một phần ba vòng.

1. Trong bước này, túi nào trong ba túi thả ATP của mình ra?
2. Sau đó, túi nào ở dạng lỏng?
3. Với vành tám răng, bao nhiêu răng phải đi qua để cái trục quay trọn một vòng, và bao nhiêu răng cho một phần ba vòng?
:::

::: figure fig:mtc-check-pockets {fig=b2-11-check-pockets width=1}
Dành cho @chk:mtc-pockets. A đang mở, B đang lỏng, C đang chặt.
:::
