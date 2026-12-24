---
title: Nước không mang nó đi
source: content/F2-laboratory-practice-and-safety/13-waste-and-storage/02-water-does-not-take-away.md
source_hash: 87878688
translator: agent:vi-2026-12
reviewed_by: ""
---

Bồn rửa ở đầu chương chỉ cách một bước. Một chất lỏng màu xanh chảy vào đó, nước từ vòi chảy theo, và vài giây sau không còn thấy chút xanh nào. Trông như thể nước đã mang đồng đi mất. Có phải thế không, hay nước chỉ chở đồng đến một nơi mà bạn không nhìn?

## Một giọt trong mười cái bát {#sec:was-ten-bowls}

Hãy hình dung mười cái bát xếp thành hàng. Mỗi bát trong chín bát sau có 180 g nước, còn bát đầu có 200 g. Một giọt phẩm màu đỏ rơi vào bát đầu, và có người khuấy. Rồi 20 g nước đỏ ấy sang bát thứ hai, và sau khi khuấy, 20 g của bát thứ hai sang bát thứ ba. Cứ thế đến cuối hàng, như trong @fig:was-ten-bowls.

::: figure fig:was-ten-bowls {fig=f2-13-drop-in-ten-bowls width=1}
Một giọt và mười cái bát. Dưới mỗi bát là phần màu đã đi vào bát ấy.
:::

Mỗi bát chuyển đi một phần mười của những gì nó nhận. Bát thứ hai nhận một phần mười của giọt màu, bát thứ ba một phần trăm, và bát thứ mười nhận một phần nghìn của một phần triệu. Đâu đó quanh bát thứ tư hay thứ năm, con mắt chịu thua. Nếu không thấy giọt màu rơi, bạn sẽ nói rằng mấy bát cuối chỉ có nước sạch.

Dù vậy, trong các bát ấy có bao nhiêu màu? Giả sử giọt ấy chứa 1 mg chất màu, và một mol chất màu này nặng 500 g. Cả hai con số đều là giả định, nhưng có độ lớn hợp lí. Khi đó trong giọt có $1{,}2 \times 10^{18}$ phân tử, và bát thứ mười nhận khoảng $1{,}2 \times 10^{9}$ phân tử. Đó là hơn một tỉ, trong thứ nước trông như chưa từng có chuyện gì.

Phần còn lại ở đâu? Bát đầu giữ chín phần mười, bát thứ hai giữ chín phần trăm, và cứ thế dọc theo hàng. Hãy cộng mười cái bát lại, và bạn có lại cả giọt màu. Không có gì rời khỏi bàn. Con mắt đánh mất màu, còn cái bàn thì không.

## Vẫn con số ấy, chỗ rộng hơn {#sec:was-same-number}

Hãy đem điều đó sang acid ở phần dự đoán. Một lít có 0,10 mol acid mạnh nằm trong một cái bể chứa được mười lít. Trong @fig:was-not-gone, 40 chấm thay cho acid, và nước chảy vào.

::: figure fig:was-not-gone {fig=f2-13-dilute-is-not-gone width=1 interactive=dilute-is-not-gone}
Một lít thành ba lít rồi thành mười lít. Hãy đếm các chấm trong bể đầu và trong bể cuối. Trong hình động, bạn tự cho nước vào.
:::

Mỗi bể có hai con số, và chúng đi theo hai hướng ngược nhau. Nồng độ giảm theo mỗi lít nước. Trong hình vẽ, màu cho thấy điều ấy, còn trong phòng thí nghiệm thì máy đo pH đọc ra. Lượng chất vẫn ở nguyên chỗ cũ. Tập P2, Chương 2 có quy tắc cho việc này, @eq:sol-dilution, và ở đó quy tắc giúp ta pha một dung dịch loãng từ một dung dịch đặc. Ở đây, cũng quy tắc ấy nói một điều về chất thải.

::: law law:was-dilution (Điều mà nước không đổi được) {lean="none: quy tắc pha loãng của Tập P2, đọc như một câu nói về lượng chất"}
Khi thêm nước vào một dung dịch, nồng độ của một chất giảm, còn lượng của chất ấy giữ nguyên:
$$ n = c_1V_1 = c_2V_2 . $$
Quy tắc này đúng khi không có gì phản ứng, không có gì lắng ra thành chất rắn và không có gì bay đi thành khí.
:::

@fig:was-three-views đặt hai con số bên cạnh điều mắt thấy. Ô cửa sổ ở giữa luôn cho thấy cùng một thể tích nhỏ. Sau khi nước vào, trong ô có ít chấm hơn, vì các chấm kia đang ở chỗ khác trong bể.

::: figure fig:was-three-views {fig=f2-13-three-views-dilution width=1}
Nước vào một dung dịch, nhìn theo ba cách. Ở (a) màu nhạt đi. Ở (b) trong hai mươi chấm có hai chấm còn lại trong ô. Ở (c) tích số trước và sau bằng nhau.
:::

Bây giờ bạn có thể so điều mình đoán với phép tính.

::: example ex:was-ph-by-water (Từ pH 1 đến pH 3 bằng nước)
Một lít acid mạnh có pH 1. Cần bao nhiêu nước tinh khiết để đưa nó đến pH 3?

Ở pH 1, nồng độ là $\qty{0.10}{mol/L}$, vậy trong một lít có $\qty{0.10}{mol}$ acid. Ở pH 3, nồng độ phải là $\qty{0.0010}{mol/L}$. Lượng chất giữ nguyên, nên
$$ V_2 = \frac{n}{c_2} = \frac{\qty{0.10}{mol}}{\qty{0.0010}{mol/L}} = \qty{100}{L}. $$
Đã có sẵn 1 L, vậy phải thêm 99 L nước. @fig:was-hundred vẽ cả hai thể tích bên cạnh một người. Khối lập phương một lít có cạnh 10 cm, còn khối lập phương 100 lít có cạnh 46 cm.

Đã mất đi bao nhiêu acid? Không mất chút nào. Trong khối lớn có 0,10 mol, như trong khối nhỏ.
:::

::: figure fig:was-hundred {fig=f2-13-one-to-hundred-litres width=0.8}
Hai bậc pH, chỉ dùng nước mà đi. Người trong hình cao 170 cm.
:::

Nếu bạn viết 3 thì bạn đã đi theo pH, mà pH đếm các thừa số mười chứ không đếm lít. Nếu bạn viết 10 thì bạn đã đi được một trong hai bậc.

Với nước máy, pH sẽ tăng sớm hơn. Ở nhiều nơi, nước máy mang theo một ít hydrogencarbonate, và ion này phản ứng với acid. Giả sử mỗi lít có 0,0020 mol. Khi đó 50 L chứa 0,10 mol, đủ dùng hết acid. Nhưng hãy nhìn xem cái gì đã làm việc. Đó là phản ứng, còn nước chỉ mang ion ấy đến.

Phản ứng làm được điều mà nước không làm được: nó biến acid thành một thứ khác. Trong phòng thí nghiệm, một người đã qua đào tạo, có bản hướng dẫn viết sẵn, cho dung dịch một base yếu vào từng chút một, trong bình để hở. Với một hydrogencarbonate, 0,10 mol acid giải phóng 0,10 mol carbon dioxide. Đó là 2,5 L khí của câu hỏi thứ ba ở đầu chương, và vì thế không ai làm việc này trong một cái chai có nắp.

## Nước cống đi đâu {#sec:was-drain}

Còn dòng sông thì sao? Sông có rất nhiều nước. Ở nhiều thành phố, giữa bồn rửa và dòng sông có một nhà máy xử lí nước thải, và @fig:was-drain cho thấy các phần của nhà máy ấy.

::: figure fig:was-drain {fig=f2-13-where-the-drain-goes width=1}
Từ bồn rửa đến dòng sông, vẽ rất đơn giản. Mỗi bể giữ lại một thứ, và không bể nào giữ lại tất cả.
:::

Trước hết một tấm lưới chặn những gì to. Trong bể tiếp theo nước đi chậm, và sạn cùng các chất rắn khác chìm xuống đáy. Cái gì đã tan thì không chìm. Nước đi tiếp vào một bể đầy vi sinh vật, có không khí thổi qua. Chúng ăn, và nhờ bước này nhà máy có thể lấy đi đến 90 phần trăm chất hữu cơ [@epaprimer2004]. Với đường, xà phòng hay một chút giấm, đó là một kết cục tốt đẹp. Các phân tử bị tháo rời, và phần lớn những gì còn lại là carbon dioxide, nước và thêm nhiều vi sinh vật.

Đồng là một nguyên tố, và không sinh vật nào tháo rời được một nguyên tố. Một phần kim loại có thể đi qua nhà máy rồi ra sông. Phần còn lại nằm trong bùn dưới đáy, và ở nhiều nơi người ta rải bùn ấy lên đồng ruộng làm phân bón [@epapretreatment2011]. Khi có đủ nhiều chất độc, chính các vi sinh vật cũng bị hại, và nhà máy làm việc kém đi cho cả thành phố.

Ta đang nói đến bao nhiêu đồng? Lớp học trong @exr:was-class-plan gom được 180 mL chất lỏng màu xanh. Nếu mỗi lít có 1 mol copper sulfate, trong đó có $\qty{0.180}{mol} \times \qty{63.55}{g/mol} = \qty{11.4}{g}$ đồng. Theo sau là 100 L nước. Màu xanh đã mất, và 11,4 g đồng đang ở trong ống.

Luật của Hoa Kỳ cũng vạch đường ranh như thế. Người giữ chất thải nguy hại không được pha loãng nó thay cho việc xử lí [@epaldr2026]. Pha loãng cho đến khi máy đo hiện một con số vô hại là điều bị cấm, vì con số sẽ là thứ duy nhất đã đổi.

## Thứ gì được đi {#sec:was-may-go}

Vậy bồn rửa không bao giờ đúng sao? Với nhiều thứ thì đúng, và gom nước muối vào chai là chuyện ngớ ngẩn. Ở nhà, với những gì còn thừa của các thí nghiệm trong tập này, hai câu hỏi là đủ (@fig:was-may-it).

::: figure fig:was-may-it {fig=f2-13-may-it-go-down width=0.88}
Hai câu hỏi cho một thứ còn thừa sau thí nghiệm ở nhà. Quy định nơi bạn sống đứng cao hơn hình này.
:::

Muối, đường và phẩm màu làm ra để ăn, và lượng ở đây là lượng của nhà bếp. Dầu ăn cũng làm ra để ăn, nhưng nó đặc lại trong ống lạnh, nên không đổ vào bồn rửa. Khi dầu đã nguội, nó vào thùng rác, trong một đồ đựng đậy kín. Thuốc cũ cũng không đổ vào bồn rửa: cơ quan môi trường của Hoa Kỳ khuyên rất mạnh là đừng làm thế ở bất cứ đâu, chỉ trừ vài trường hợp [@epageneratorfaq2026]. Ở nhiều nơi, nhà thuốc nhận lại thuốc cũ, còn ở nơi khác thì điểm thu gom biết phải gửi đi đâu.

Một sản phẩm tẩy rửa mà bạn không cần nữa thì vẫn ở trong đồ đựng của chính nó, đậy kín, như ở @sec:was-at-home, cho đến khi điểm thu gom nhận. Không ai đổ chung phần thừa của hai sản phẩm, và ở đây ống thoát nước cũng tính là một cái bình, vì hai thứ có thể gặp nhau trong đó. Thuốc tẩy là tệ nhất. Thuốc tẩy không bao giờ được gặp một sản phẩm khác, nhất là acid hay ammonia, vì có thể sinh ra khí độc. Giấm cũng đủ là acid để gây ra chuyện ấy [@poisoncontrolvinegar2026]. Nếu có người đã hít phải khí từ các sản phẩm tẩy rửa, trước hết mọi người hãy cùng ra chỗ thoáng khí, rồi gọi số cấp cứu hoặc trung tâm chống độc. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.

Trong phòng thí nghiệm thì câu hỏi này không hề được trả lời ở bồn rửa. Một danh sách trên tường, hoặc bản hướng dẫn, nói thứ gì được đổ xuống, và người phụ trách chất thải đã viết ra điều đó. Cái gì không có trong danh sách thì vào chai.

::: misconception mis:was-diluted-is-gone (Đủ nước là hết)
"Một giọt trong cả một dòng sông. Coi như không có gì." Câu này có một phần đúng. Một chất làm gì con cá thì tuỳ vào nồng độ, và dòng sông làm cho nồng độ nhỏ đi.

Nhưng câu ấy nói về một giọt trong một ngày. Lớp sau cũng đổ giọt của mình, ngôi trường bên kia sông cũng thế, và kim loại thì không có ngày cuối cùng. Kim loại tích lại trong bùn sông và trong bùn của nhà máy (@sec:was-drain). "Ở đây đặc đến đâu?" và "ở đây có bao nhiêu?" là hai câu hỏi. Nước chỉ đổi câu trả lời cho câu thứ nhất.
:::

::: check chk:water-does-not-take-away
1. Có sáu thứ còn thừa trong @fig:was-which-end. Hãy cho mỗi thứ một kết cục. Thứ nào bạn không quyết định được, và bạn làm gì với nó?
2. Một bình có 0,20 L acid mạnh với pH 2. Ở thể tích nào thì pH là 3, và trước đó và sau đó có bao nhiêu acid?
3. Trong một hàng mười bát khác, mỗi bát chuyển đi một nửa những gì nó nhận. Cuối cùng hai bát nào có cùng một phần màu?
4. "Nhà máy làm sạch nước, nên đổ xuống cống là được." Nhà máy làm gì với đường, và làm gì với đồng?
:::

::: figure fig:was-which-end {fig=f2-13-check-which-end width=1}
Sáu thứ còn thừa vào cuối ngày. Năm thứ có tên.
:::

Vậy đồng vào một cái chai, và acetone cũng thế. Trên kệ cạnh cửa có năm chai chất thải với năm danh sách. Nếu có người lấy đại chai gần nhất thì có sao không?
