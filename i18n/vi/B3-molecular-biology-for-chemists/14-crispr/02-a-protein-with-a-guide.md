---
title: Một protein có người dẫn đường
source: content/B3-molecular-biology-for-chemists/14-crispr/02-a-protein-with-a-guide.md
source_hash: 96e0b976
translator: agent:vi-2026-12
reviewed_by: ""
---

Một protein phải tìm một văn bản thì có việc khó. Protein ức chế ở Chương 10 giải việc này bằng các mạch bên của chính nó. Chúng nằm trong rãnh và dò mép của các cặp, và mỗi mạch bên hợp với vài nguyên tử. Cách này chạy tốt, và nó có một nhược điểm. *Với một văn bản khác, bạn cần một protein khác.*

Một vi khuẩn không thể nghĩ ra một protein mới cho mỗi phage mới. Nó có một cách hay hơn.

## Đưa cho nó một mảnh giấy {#sec:cpr-guide}

Protein của chương này tên là Cas9. Mấy chữ ấy viết tắt của *CRISPR-associated*, nghĩa là "đi kèm với CRISPR", vì gen của nó đứng cạnh danh sách. Cas9 có một hình dạng cho mọi kẻ thù. Cái thay đổi là một đoạn RNA mà nó giữ, và trong RNA này có hai mươi chữ chép từ danh sách. Có thể nói protein mang theo một mảnh giấy, và mảnh giấy cho biết phải tìm gì.

::: definition def:cpr-cas9 (Cas9) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cas9** là một protein trong hệ phòng vệ của một số vi khuẩn. Nó giữ một RNA dẫn đường và cắt cả hai mạch của một DNA ở chỗ mà hai mươi chữ của RNA này ghép đôi với một mạch, và có vài chữ cố định đứng bên cạnh.
:::

Vì sao RNA giỏi việc này? Bạn đã biết câu trả lời từ Chương 1. Một mạch RNA có thể ghép đôi với một mạch DNA, từng chữ một: A với T, U với A, G với C. Một văn bản mới không cần hoá học mới. Vậy *protein* làm phần việc lúc nào cũng như nhau, còn *RNA* làm phần việc thay đổi.

Trong tế bào có hai RNA, một mang văn bản từ danh sách và một giữ nó trong protein. Năm 2012, nhóm của Jennifer Doudna và Emmanuelle Charpentier cho thấy trong ống nghiệm rằng Cas9 chỉ cần hai RNA ấy. Họ cũng nối hai RNA thành một, và cách đó cũng chạy được [@jinek2012]. Đây là bước mà hệ phòng vệ của một vi khuẩn trở thành một công cụ. Ai viết được RNA thì giờ viết được mảnh giấy. Năm 2020, hai người phụ nữ ấy nhận Giải Nobel Hoá học vì việc này [@nobelchemistry2020].

Nó trông ra sao? Từ năm 2014 đã có một cấu trúc với đủ các phần nằm đúng chỗ. @fig:cpr-turn cho thấy cấu trúc ấy.

::: figure fig:cpr-turn {fig=b3-14-turn-cas9 interactive=turn-cas9 width=1}
Cas9 với RNA dẫn đường và một mạch của đích. Hồng: RNA. Xanh dương: DNA. Xanh mòng két đậm: nửa protein giữ RNA dẫn đường. Xanh mòng két nhạt: nửa cắt. Chỉ vẽ một trong mỗi hai amino acid, thành một điểm trên một đường. Vị trí lấy từ mục 4OO8 của Protein Data Bank, không giữ bản quyền (CC0 1.0); chúng tôi đã làm trơn các đường [@nishimasu2014].
:::

Hãy xoay nó cho đến khi bạn nhìn vào rãnh. Protein có hai nửa, như một bàn tay có ngón cái. Giữa chúng là hai mươi cặp RNA và DNA, xoắn thành một chuỗi xoắn. Rãnh được lót bằng các điện tích dương, đúng như bạn dự đoán cho một chỗ giữ hai mạch mang điện tích âm. Cả khối rộng khoảng 10 nanômét, và protein có 1368 amino acid.

Tinh thể này cho thấy một protein đã bị làm cho mất khả năng cắt. Hai amino acid của nó đã bị thay, nên nó giữ mà không cắt. Hai amino acid khác được thay để nó dễ dùng hơn trong dung dịch, và hai thay đổi này không ảnh hưởng đến việc cắt [@nishimasu2014]. Và mạch thứ hai của DNA thì không có. *Một cấu trúc cho thấy một khoảnh khắc, và ở đây nó cho thấy một khoảnh khắc được tạo ra cho bức hình.*

## Hai chữ trước đã {#sec:cpr-two-letters-first}

Bây giờ mới đến câu đố thật sự. Các chữ của một DNA nằm khuất bên trong chuỗi xoắn. Muốn so chúng với RNA thì phải có ai đó mở chuỗi xoắn ra. Bộ gen của chúng ta có 6,1 tỉ chỗ để bắt đầu, nếu bạn đếm cả hai mạch. Cas9 có phải mở tất cả, hết chỗ này đến chỗ khác không?

Nó không làm thế. Nó tìm một thứ nhỏ có thể dò được *từ bên ngoài*, không cần mở. Với loại Cas9 được biết rõ nhất, đó là hai chữ G cạnh nhau, đứng cách chỗ kết thúc của văn bản một chữ. Người ta gọi chỗ này là *PAM*. Chúng ta gọi nó là hai chữ cố định. RNA dẫn đường không có tiếng nói nào về hai chữ này, vì chính protein dò chúng trong rãnh, giống như một protein ức chế vẫn làm. (Những protein họ hàng của nó tìm các chữ khác.)

::: figure fig:cpr-two-letters {fig=b3-14-two-letters-first width=1}
Protein tìm như thế nào. Nó gặp DNA do ngẫu nhiên. Ở đâu không có GG, nó rời đi ngay, dù các chữ khác nói gì. Ở đâu có GG, nó ở lại lâu hơn một chút, và chỉ ở đó nó mới mở chuỗi xoắn.
:::

Làm sao chúng ta biết? Samuel Sternberg và các đồng nghiệp kéo căng nhiều phân tử DNA của phage cạnh nhau trên một tấm kính và quan sát từng phân tử Cas9 phát sáng [@sternberg2014]. Họ thấy ba điều.

- Protein không trượt dọc DNA để tìm chỗ của nó. Nó từ trong nước đến, chạm vào, rời đi, rồi lại đến ở một chỗ khác.
- Ở những chỗ sai, nó ở lại vài giây, hiếm khi đến một phút, và chủ yếu là ở nơi có nhiều GG.
- Một văn bản khớp với RNA dẫn đường ở *cả hai mươi chữ* nhưng không có GG bên cạnh thì hoàn toàn không được để ý tới.

Điều thứ ba là hay nhất. Văn bản đúng, mà vẫn chẳng khác gì. *Cái gì không được hỏi trước thì không bao giờ được đọc.*

::: example ex:cpr-first-look (Lần nhìn đầu tiên tiết kiệm được bao nhiêu công việc?)
**Ở bao nhiêu chỗ Cas9 có thể rời đi mà không mở chuỗi xoắn?** *Hãy tính xác suất cho hai chữ cố định, rồi kiểm tra với một DNA thật.*

*Xác suất.* Mỗi chữ trong hai chữ là G với xác suất 1/4. Cả hai là G với xác suất $1/4 \times 1/4 = 1/16$. Vậy 15 trong 16 chỗ được giải quyết xong sau một lần chạm.

*Kiểm tra.* Phage lambda có 48 502 cặp, nên có 97 004 chỗ trên cả hai mạch. Chúng ta dự kiến $97\,004/16 = 6063$ chỗ có GG. Nhóm nghiên cứu đếm được 5677 [@sternberg2014].

*Điều này nghĩa là gì?* Ước lượng cao hơn 7 phần trăm. Các chữ của một DNA thật không đến ngẫu nhiên với tỉ lệ bằng nhau. Nhưng ý này vẫn đúng: *câu hỏi rẻ đến trước, và nó tiết kiệm mười lăm trong mười sáu lần mở.*
:::

## Chuỗi xoắn mở ra {#sec:cpr-helix-opens}

Đã tìm thấy GG. Bây giờ chuỗi xoắn phải mở ra, và ở đây một nhà hoá học hỏi về cái giá. Ở @sec:rpl-open-the-zip, một cỗ máy kéo hai mạch ra khỏi nhau và trả bằng ATP. Cas9 không có ATP. *Ai trả?*

Hãy nhìn một bước trong @fig:cpr-helix-opens. Một cặp của DNA mở ra, và điều đó tốn một ít. Đúng lúc ấy, một mạch của DNA có được một chữ bạn mới, là chữ kế tiếp của RNA. Việc này trả lại gần bằng chừng ấy. Mở một, khép một. Hai mạch của DNA không bị giằng ra khỏi nhau bằng sức. *Một trong hai mạch đổi sang ghép đôi với mạch khác.*

::: figure fig:cpr-helix-opens {fig=b3-14-helix-opens interactive=helix-opens width=1}
Mạch ấy đổi mạch bạn. Việc này bắt đầu cạnh hai chữ cố định ở bên phải và chạy sang trái, từng chữ một. RNA ghép đôi với mạch dưới, còn mạch trên bị bỏ lại. Văn bản tự đặt ra cho trang này.
:::

Nhưng bước đầu tiên thì đắt. Lúc bắt đầu, hai hoặc ba cặp phải mở ra trước khi RNA có chỗ bám tốt. Ở đây protein giúp một tay. Nó bám trên hai chữ G, nới lỏng DNA bên cạnh chúng, và đưa những chữ đầu tiên của RNA ra ở đúng hình dạng. Phần đẩy còn lại đến từ hơi ấm của nước, như với mọi cái khoá kéo ở Chương 2: nó mở rồi khép, mở rồi khép, và mỗi cặp mới với RNA làm cho lối quay về khó thêm một chút.

Vậy việc mở có một *hướng*. Nó bắt đầu cạnh GG và đi về phía đầu xa. Hãy đặt một chữ sai trong @fig:cpr-helix-opens, một lần ở gần GG và một lần ở đầu xa. Điều gì xảy ra? Ở gần chỗ bắt đầu, RNA mới có vài cặp để bám, và một bước tồi đẩy nó trở về. Ở đầu xa thì đã có mười bảy cặp tốt giữ lấy, và một bước tồi dễ dàng được vượt qua. Chúng ta sẽ trở lại chuyện này ở @sec:cpr-near-or-far.

## Vì sao danh sách không bị cắt? {#sec:cpr-why-not-own-list}

Bạn có nhận ra một mối nguy không? RNA dẫn đường được chép từ danh sách. Vậy chính danh sách có một văn bản khớp ở mọi chữ, và nó nằm trong DNA của cùng tế bào ấy. *Vì sao vi khuẩn không cắt vụn danh sách của chính mình?*

::: figure fig:cpr-own-list {fig=b3-14-why-not-its-own-list width=1}
Cùng hai mươi chữ ở hai chỗ. Trong phage, có GG đứng bên cạnh chúng. Trong danh sách, ở đó bắt đầu một đoạn lặp, và nó không có GG ở chỗ này. Các chữ tự đặt ra.
:::

Bạn có đủ mọi thứ để trả lời. Trong danh sách, sau mỗi đoạn là một đoạn lặp, và đoạn lặp không có GG ở chỗ này [@guzman2021]. Vì vậy protein không bao giờ mở chuỗi xoắn ở đó. Nó không biết rằng DNA này là của nhà mình, vì một protein chẳng biết gì cả. Khác biệt nằm ở hai chữ.

Điều này cũng giải thích các chữ cố định dùng để làm gì. Thoạt nhìn, chúng giống như một nhược điểm: vì sao một protein lại không nên tìm được *mọi* văn bản? Nhưng một protein tìm được mọi văn bản thì trước hết sẽ phá huỷ trí nhớ của chính nó.

## Hai nhát cắt {#sec:cpr-two-cuts}

Cả hai mươi cặp đã khép. Chỉ bây giờ protein mới cắt, và nó cắt hai lần. Nó có hai chỗ cho việc này. Một chỗ cắt mạch ghép đôi với RNA. Chỗ kia cắt mạch bị bỏ lại [@jinek2012]. Cả hai nhát cắt đều cách các chữ cố định ba chữ [@wikipediacrispr2026]. Vì vậy khoảng 85 trong 100 đầu là đầu bằng, không có chữ nào nhô ra. Ở phần lớn các đầu còn lại, một nhát cắt nằm xa hơn một chữ [@wikipediacas92026].

::: figure fig:cpr-two-cuts {fig=b3-14-one-cut-in-each-strand width=1}
Một trong hai nhát cắt. Một nguyên tử oxygen của nước đi đến phosphorus, và nguyên tử oxygen ở carbon 3′ rời đi. Một ion magnesium giữ nhóm phosphate, và một base nhận H⁺. Mạch kia bị cắt theo cùng cách ấy ở chỗ làm việc còn lại.
:::

Hãy đi theo các mũi tên trong @fig:cpr-two-cuts. Bạn đã thấy chúng ở @sec:rpl-arrows, chỉ có vị khách là mới. Ở đó, một nhóm OH của một phân tử đường đi đến phosphorus, và chuỗi dài ra. Ở đây *nước* đi đến đó, và chuỗi đứt rời. Một đầu giữ nhóm phosphate ở phía 5′ của nó. Đầu kia có OH ở 3′. Đó chính là những đầu mà một ligase cần. Hãy giữ điều này cho @sec:cpr-two-ways.

::: example ex:cpr-two-bonds (Sổ sách của một nhát cắt)
**Có bao nhiêu liên kết bị cắt đứt khi một mạch kép bị cắt, và việc đó tốn bao nhiêu ATP?** *Hãy đếm cả hai mạch, rồi hỏi hướng nào là hướng xuống dốc.*

*Các mạch.* Ở mỗi mạch, một liên kết giữa phosphorus và oxygen đứt ra. Vậy là hai liên kết, và hai phân tử nước được dùng hết.

*Các cặp.* Nhát cắt nằm giữa hai cặp, và nó không cắt đứt cặp nào. (Khi protein còn ở đó thì các cặp quanh nhát cắt mở ra. Chúng khép lại khi nó đi rồi.)

*Cái giá.* *Nối* hai đầu thì tốn ATP, như bạn đã thấy ở @sec:rpl-seams. Vậy hướng ngược lại, với nước, tự nó đi xuống dốc. Mạch không đứt rời trong nước chỉ vì bước ấy chậm. Protein làm cho nó nhanh, và để làm thế nó *không cần ATP*.

*Điều này nghĩa là gì?* Cắt thì rẻ, còn khép lại thì đắt. Trong cả cuộc tìm và nhát cắt, Cas9 không tiêu gì hết. Về sau tế bào sẽ phải tiêu một ít.
:::

Còn hai điều lạ. Trong tinh thể của @fig:cpr-turn, chỗ làm việc dành cho mạch được ghép đôi nằm cách liên kết mà nó phải cắt hơn 3 nanômét. Vậy phần này của protein phải xoay lại rồi mới làm việc được. Chúng tôi nghĩ đây là một lần kiểm tra nữa: *chuỗi xoắn chưa đủ thì không xoay, không xoay thì không cắt.*

Và sau nhát cắt, protein không buông ra. Nó giữ cả hai đầu, trong một thời gian dài. Trong ống nghiệm, nhóm nghiên cứu phải dùng urea đậm đặc để gỡ nó ra, và một protein cắt một nhát chứ không cắt nhát thứ hai [@sternberg2014]. Với một enzyme thì đó là thành tích kém. Với một người gác thì thế là đủ.

::: check chk:cpr-who-does-what
::: figure fig:cpr-check-who {fig=b3-14-check-who-does-what width=1}
Năm việc phải làm. Ai làm mỗi việc: protein hay RNA?
:::

1. Hãy viết một chữ vào ô trống của mỗi thẻ trong @fig:cpr-check-who: P cho protein, R cho RNA.
2. Bạn muốn cắt ở một chỗ khác. Bạn phải thay đổi cái nào trong hai?
3. Chỗ khác ấy không có GG bên cạnh. Thay đổi của bạn có giúp được không?
:::
