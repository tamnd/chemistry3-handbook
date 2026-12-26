---
title: Xoắn và phiến
source: content/B1-biochemistry/04-the-peptide-chain/04-helix-and-sheet.md
source_hash: 84fe1176
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chuỗi cuộn gấp lại, và phần giữa của nó rời khỏi nước. Với các mạch bên như dầu thì tốt, như bạn đã biết từ Chương 2. Với mạch chính thì đó là một rắc rối.

## Hai nhóm thiếu bạn {#sec:pep-hungry}

Mỗi mối nối có một N-H và một C=O. Trong nước, nhóm nào cũng có bạn: H hướng về oxygen của một phân tử nước, còn O nhận hydrogen của một phân tử nước khác. Khi mối nối đi vào trong lòng protein, nó mất hai người bạn ấy. Một liên kết hydrogen đáng giá 6 đến 30 kJ/mol, và mỗi mối nối sẽ mất hai liên kết. Một chuỗi có một trăm mối nối, giấu hết chúng vào trong mà không được gì bù lại, thì sẽ chẳng bao giờ cuộn gấp.

Có một lối ra. *N-H của mối nối này có thể gặp C=O của một mối nối khác trong cùng chuỗi.* Khi đó chẳng mất gì. Nhưng cách ấy phải dùng được cho mọi mối nối ở bên trong, chứ không phải cho một mối nhờ may mắn. Làm sao cho tất cả cùng có một kiểu bạn? Hãy lặp lại. Nếu ở gốc nào chuỗi cũng làm cùng một việc, thì cái gì vừa một lần sẽ vừa ở khắp nơi.

Vậy hãy lấy cùng một cặp φ và ψ ở mỗi khớp. Bạn được hình gì? Bước lên một bậc, xoay một góc như nhau ở mỗi bậc: đó là cầu thang xoắn. *Một chuỗi có cùng một cặp góc ở mọi gốc luôn là một đường xoắn ốc.* Có đường xoắn siết chặt, có đường bị kéo ra gần như phẳng. Hai đường trong số ấy đưa được N-H và C=O lại gần nhau, và cả hai nằm trong vùng mở của bản đồ.

## Xoắn {#sec:pep-helix}

Đặt mọi cặp góc ở gần $-60°$ và $-45°$, chuỗi sẽ cuộn lại như dây của một chiếc điện thoại bàn đời cũ (@fig:pep-helix-atoms).

::: figure fig:pep-helix-atoms {fig=b1-04-helix-from-atoms interactive=helix-from-atoms width=0.98}
Đoạn xoắn của ubiquitin, từ gốc 23 đến gốc 34, theo 1UBQ. *Trước:* mọi nguyên tử của mạch chính với các liên kết hydrogen. *Sau:* cũng đoạn xoắn ấy vẽ thành dải ruy băng. Dải ruy băng là hình vẽ của đường đi, không phải một vật có thật.
:::

::: definition def:pep-alpha-helix (Xoắn α) {lean="none: một định nghĩa"}
**Xoắn α** là một đoạn chuỗi cuộn theo đường xoắn phải, trong đó O của gốc $i$ nhận một liên kết hydrogen từ N-H của gốc $i + 4$. Một vòng có 3,6 gốc và cao 5,4 Å.
:::

Quy tắc "$i$ với $i + 4$" là toàn bộ hoạ tiết. @fig:pep-ladder vẽ nó trên một chuỗi trải phẳng. O của gốc 1 đi đến N của gốc 5, O của gốc 2 đến N của gốc 6, cứ thế. Mọi liên kết này chạy dọc theo trục xoắn, và tất cả cùng hướng về một phía.

::: figure fig:pep-ladder {fig=b1-04-helix-ladder width=1}
Hoạ tiết của một xoắn α trên chuỗi trải phẳng. Mỗi cung là một liên kết hydrogen, từ O của một gốc đến N-H của gốc thứ tư sau nó. Bốn N-H ở đầu amino và bốn C=O ở đầu acid không có bạn trong xoắn.
:::

Ở hai đầu, hoạ tiết dừng lại. Bốn gốc đầu có N-H mà bên dưới không có ai, bốn gốc cuối có C=O mà bên trên không có ai. Một xoắn có $n$ gốc thì có $n - 4$ liên kết như thế. Đó là một lí do khiến một xoắn năm gốc trong nước rã ra: nó chỉ có một liên kết mà phải trả giá cho mọi khớp.

::: example ex:pep-helix-24-33 (Đo xoắn bằng thước)
Trong 1UBQ, mười gốc từ 24 đến 33 có φ trung bình là $-65°$ và ψ trung bình là $-40°$. Khoảng cách từ O của gốc $i$ đến N của gốc $i + 4$ là 2,87 đến 3,09 Å. Dọc theo trục, mỗi gốc thêm 1,53 Å, và quanh trục nó xoay 100°. Điều này có khớp với định nghĩa không?

*Lời giải.* Mỗi gốc 100° thì một vòng đủ cần $360/100 = 3{,}6$ gốc. Vậy vòng ấy cao $3{,}6 \times 1{,}53 = 5{,}5$ Å. Định nghĩa nói 5,4 Å. Một liên kết hydrogen dài khoảng 2,8 đến 3,1 Å từ O đến N, và tất cả đều nằm trong khoảng này.

*Kiểm tra.* Hãy lấy hai đầu. Từ gốc 24 đến gốc 33 có chín bước, nên đoạn xoắn dài $9 \times 1{,}53 = 13{,}8$ Å. Cũng mười gốc ấy trong một chuỗi duỗi thẳng sẽ dài $9 \times 3{,}64 = 32{,}8$ Å.
:::

Các mạch bên ở đâu? Hãy nhìn dọc theo trục (@fig:pep-side-places). Tất cả chĩa ra ngoài và hơi ngả về sau, như cành của một cây thông. Ở giữa không có chỗ cho chúng, vì ở đó đầy mạch chính. *Các liên kết hydrogen giữ xoắn thuộc về mạch chính.* Mạch bên không dự phần. Vì thế hầu hết các mạch bên đều đứng được trong xoắn, và hoạ tiết không đòi chữ cái nào đặc biệt.

::: figure fig:pep-side-places {fig=b1-04-where-side-chains-go width=1}
*Trái:* nhìn dọc theo một xoắn. Mỗi mạch bên đứng cách mạch trước 100° vòng quanh trục. *Phải:* một dải nhìn từ cạnh. Các mạch bên lần lượt chĩa lên và chĩa xuống.
:::

Nhưng các góc thì có đòi một điều. Bảy gốc gần bằng hai vòng đủ, $7 \times 100° = 700°$, chỉ thiếu 20° là 720°. Vì thế mỗi mạch bên có mạch thứ bảy sau nó ở gần như ngay phía trên, và mạch thứ ba, thứ tư cũng ở gần cùng phía. Nếu cứ ba hay bốn chữ cái lại có một mạch bên như dầu, thì một mặt của xoắn như dầu và mặt kia ưa nước. Bạn sẽ cần điều này ở Chương 5.

Còn proline thì phá hoạ tiết. N của nó không có H, nên không cho liên kết hydrogen nào. Vòng của nó lại cần chỗ đúng nơi vòng xoắn trước đang đứng. Ở giữa một xoắn, nó tạo một chỗ gập khoảng 30°. Ở vòng đầu tiên thì nó không gây hại gì, vì ở đó N-H đằng nào cũng không có bạn [@wikipediaalphahelix2026]. Glycine hiếm gặp trong xoắn vì lí do ngược lại. Nó lỏng đến mức có nhiều tự do nhất để mất.

## Phiến {#sec:pep-sheet}

Đám điểm thứ hai trên bản đồ ở gần $-110°$ và $+135°$. Với cặp góc này, đường xoắn bị kéo ra xa đến mức gần như phẳng. Nó là một đường gấp khúc, mỗi gốc khoảng 3,3 Å, và tên nó là *dải β*. Một dải đứng riêng thì không có bạn: N-H và C=O của nó chĩa sang bên, lần lượt sang trái và sang phải. Nhưng hãy đặt một dải thứ hai bên cạnh, và chúng gặp nhau.

::: definition def:pep-beta-sheet (Phiến β) {lean="none: một định nghĩa"}
**Phiến β** gồm hai hay nhiều đoạn duỗi của một chuỗi, hoặc của nhiều chuỗi, nằm cạnh nhau, với liên kết hydrogen từ N-H của dải này đến C=O của dải bên cạnh. Các dải có thể chạy ngược chiều nhau (*đối song song*) hoặc cùng chiều (*song song*).
:::

@fig:pep-sheet có cả hai kiểu. Trong phiến đối song song, hai gốc đứng đối diện nhau và có chung hai liên kết, rồi hai gốc tiếp theo không có chung liên kết nào. Các liên kết ấy thẳng. Trong phiến song song, mỗi gốc nắm tay với hai gốc của dải bên cạnh, và các liên kết nghiêng đi. Trong ubiquitin bạn gặp cả hai kiểu trên cùng một phiến: dải 1 đến 7 và dải 10 đến 17 đối song song, còn dải 1 đến 7 và dải 64 đến 72 song song. Các dải cách nhau khoảng 5 Å.

::: figure fig:pep-sheet {fig=b1-04-sheet-two-ways width=1}
Hai dải nằm cạnh nhau. *Trái:* ngược chiều. *Phải:* cùng chiều. Các nét chấm là liên kết hydrogen từ N-H đến C=O. Các mũi tên sẫm đi từ đầu amino đến đầu acid.
:::

Một phiến có *hai mép*, và ở đó N-H và C=O của dải ngoài cùng vẫn chưa có bạn trong phiến. Đó vừa là rủi ro vừa là cơ hội. Lúc nào cũng có thể có một dải khác đến ghép vào. Ở Chương 5 bạn sẽ thấy điều gì xảy ra khi việc này cứ tiếp diễn không ngừng.

Các mạch bên lần lượt đứng trên và dưới phiến (@fig:pep-side-places). Vì thế một dải mà cứ hai chữ cái lại có một chữ như dầu thì có một mặt như dầu.

| | Xoắn α | Dải β trong một phiến |
| ---------------- | ---------------- | ---------------- |
| φ và ψ thường gặp | $-65°$, $-40°$ | $-110°$, $+135°$ |
| mỗi gốc thêm | 1,5 Å | 3,3 Å |
| ai liên kết với ai | O của $i$ với N của $i + 4$ | một dải bên cạnh, gần hay xa trên chuỗi |
| mạch bên | tất cả hướng ra ngoài | lần lượt lên và xuống |
| không có bạn | bốn N-H và bốn C=O ở hai đầu | hai mép |

Trong hình vẽ của cả một protein, xoắn là một dải ruy băng cuộn, còn dải β là một mũi tên dẹt có đầu nhọn ở phía đầu acid. Từ nay bạn đọc được những hình ấy.

## Trở lại với sợi tóc {#sec:pep-hair}

Bây giờ đến hai sợi của chúng ta. Phần lớn protein trong tóc, *keratin*, là xoắn α. Hai xoắn quấn quanh nhau, và nhiều cặp như thế nằm cạnh nhau trong một thớ mảnh. Quanh các thớ là keratin không có hình đều đặn. Tơ tằm thì ngược lại. Chuỗi dài của nó lặp lại Gly-Ser-Gly-Ala-Gly-Ala, và những đoạn này nằm trong các phiến đối song song, duỗi dọc theo sợi [@wikipediafibroin2026].

Hãy kéo sợi tóc (@fig:pep-wool). Xoắn dài ra được theo một cách: các liên kết hydrogen của nó lần lượt buông ra, và chuỗi chuyển sang dạng duỗi. Khi đó mỗi gốc thêm 3,3 Å chứ không phải 1,5 Å, tức là hơn gấp đôi. Bản thân chuỗi không đứt, và không liên kết nào giữa C và N phải nhường. Vì thế sợi tóc dài thêm được nhiều đến thế mà tải hầu như không đổi. Trong không khí, điều này xảy ra khi sợi tóc đã dài thêm từ khoảng 4 % đến 18 % [@paquin2006].

::: figure fig:pep-wool {fig=b1-04-wool-stretches width=1}
Hình vẽ của ý tưởng, không theo tỉ lệ. Một xoắn bị kéo, vài vòng của nó mở ra thành dải, và chúng có thể cuộn lại khi thôi kéo.
:::

Hãy kéo sợi tơ. Các phiến của nó đã duỗi sẵn. Muốn chúng dài thêm, bạn phải kéo chính các liên kết của mạch chính, mà những liên kết này hầu như không nhường. Thứ chịu nhường là những phần nằm giữa các phiến, và chúng không tự co lại.

Còn nước? Nước mời làm bạn với mọi N-H và C=O nằm ngoài các phần đều đặn. Những mối nối trước đó bám vào nhau thì nay bám vào nước và trượt được. Vì thế cả hai sợi mềm đi khi ướt. Với tóc, đường về trong nước cũng dễ hơn: kéo dài thêm 30 % thì chỉ 8 % ở lại, so với 20 % trong không khí [@paquin2006].

Một lời dặn. Hình vẽ này giải thích được chiều hướng của điều bạn thấy, và phần lớn độ lớn của nó. Dù vậy nó vẫn chỉ là hình vẽ của một ý tưởng. Sợi tóc xếp thành nhiều lớp, và trong một sợi thật chỉ một phần các xoắn mở ra. Sợi chịu tải như thế nào là chuyện của Tập E1 và M1.

Còn gì nữa kéo sợi tóc co lại không? Có. Tóc có một loại liên kết khác, *không* mở ra trong nước, và đó là đề tài của mục sau.

::: check chk:helix-and-sheet
1. Trong @fig:pep-check-errors có hai liên kết hydrogen vẽ sai. Đó là hai liên kết nào, và phải vẽ chúng ra sao?
2. Một xoắn chín gốc có bao nhiêu liên kết hydrogen của mạch chính?
3. Một dải mười gốc và một xoắn mười gốc: cái nào dài hơn, và dài hơn khoảng bao nhiêu?
4. Một chuỗi cứ hai chỗ lại có một mạch bên như dầu. Nếu cần một mặt như dầu, chuỗi ấy nên là dải hay là xoắn?
:::

::: figure fig:pep-check-errors {fig=b1-04-check-find-errors width=1}
Cho câu kiểm tra 1. Một xoắn α trải phẳng, có hai chỗ sai.
:::
