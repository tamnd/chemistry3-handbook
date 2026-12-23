---
title: Một thìa cho cả con tàu
source: content/A1-quantitative-analysis/01-the-question-before-the-balance/03-a-spoon-for-a-ship.md
source_hash: ff86d36b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người thợ xây trộn cát khô với sỏi rồi đổ hỗn hợp thành đống. Hãy nhìn chân đống. Sỏi nằm ở đó. Cát mịn thì nằm ở giữa, dưới đỉnh, dù trước đó hai thứ đã được trộn đều (@fig:qst-heap).

::: figure fig:qst-heap {fig=a1-01-heap-in-layers width=1}
Một đống được đổ từ một chỗ, cắt đôi ra. Hạt to lăn xuống chân đống. Hạt nhỏ ở lại gần giữa. Ba lần xúc cho ba hỗn hợp khác nhau. Hình là một mô hình, không phải một đống đã được đo.
:::

Đã đổ thành đống thì không còn là hỗn hợp đều nữa. Ai xúc ở chân đống, vì đó là chỗ gần nhất, sẽ được sỏi. Người ấy có thể làm mười lần, rất cẩn thận, và cả mười lần đều được sỏi.

Có hai điều xếp loại các hạt. Trên một sườn dốc gồ ghề, hạt to lăn xa hơn hạt nhỏ, vì hạt nhỏ rơi vào ngay chỗ trũng đầu tiên. Và khi một lớp hạt lẫn lộn chuyển động, giữa các hạt luôn có những khe hở mở ra rồi đóng lại. Hạt nhỏ lọt qua được cái khe mà hạt to không lọt. Vậy nên hạt nhỏ đi xuống và hạt to trồi lên, như ở @fig:qst-sift. Những người làm việc với bột gọi đó là sự sàng [@wikipediasegregation2026]. Bạn đã gặp nó ở bàn ăn sáng: vụn bánh nằm dưới đáy túi.

::: figure fig:qst-sift {fig=a1-01-why-small-goes-down width=1}
Ba thời điểm trong một cái túi đang được lắc. Một khe hở mở ra ở dưới, và chỉ hạt nhỏ lọt vào. Không có gì kéo hạt nhỏ xuống mạnh hơn. Chúng chỉ có nhiều lối để rơi hơn.
:::

Trên tàu, ngô được đổ xuống từ một cái ống. Hạt vỡ nhỏ hơn hạt nguyên, và hạt vỡ dễ hỏng hơn. Vậy phần hỏng của hàng không nằm khắp nơi, và đi đến chỗ dễ lấy cũng là đi đến cái túi sai.

## Thế nào là một mẫu tốt {#sec:qst-representative}

Nhìn một cái túi, bạn không thấy được nó có tốt hay không. Hai túi cùng một thứ ngô có thể đã được xúc theo hai cách, một cách cẩn thận và một cách cẩu thả, mà cách cẩu thả lại gặp may. Vì thế, từ dùng cho một mẫu tốt nói về cách lấy chứ không nói về cái túi.

::: definition def:qst-representative (Mẫu đại diện) {lean="none: định nghĩa của một cách chọn, không có gì để chứng minh"}
**Mẫu đại diện** là mẫu được lấy theo cách sao cho mỗi hạt của toàn bộ đều có cơ hội như nhau để vào mẫu.
:::

Đây là một đòi hỏi khó. Mỗi hạt, kể cả hạt ở giữa hầm hàng, dưới mười mét ngô! Vì thế, chỗ tốt nhất để lấy mẫu một chuyến hàng hoàn toàn không phải là hầm hàng. Đó là băng chuyền hoặc cái ống mà ngô đi ra. Ở đó mỗi hạt đi qua trước mặt bạn một lần, và một cái cốc cứ mười phút lại đi ngang qua cả dòng ngô cho hạt nào cũng có cơ hội như nhau.

Có một lối thoát. Các cơ hội có thể không bằng nhau, nếu bạn biết chúng và hiệu chỉnh theo chúng. Ở @sec:qst-plans, một góc nhỏ của thửa ruộng được nhiều thìa hơn phần đất của nó, và khi đó mỗi phần của thửa ruộng phải được tính theo diện tích của nó (@ex:qst-layers).

::: definition def:qst-sampling-error (Sai số lấy mẫu) {lean="none: định nghĩa của một hiệu, không có gì để chứng minh"}
**Sai số lấy mẫu** là hiệu giữa lượng có trong mẫu và lượng có trong toàn bộ, khi phép phân tích mẫu là hoàn hảo.
:::

Nó có hai phần, và hai phần này cư xử khác nhau. Một phần là *độ chệch*, đến từ chỗ lấy và cách lấy: chân đống, góc khô nhất, giờ trong ngày. Phần kia là *độ phân tán*, đến từ may rủi: lần này ba hạt hỏng, lần sau một hạt. Khi bạn lấy nhiều hơn, độ phân tán nhỏ đi. Độ chệch thì không. Nếu bạn xúc một trăm lần ở chân đống, bạn biết rất chắc chắn ở chân đống có gì.

Năm 1936, một tạp chí Mĩ muốn biết ai sẽ là tổng thống. Hơn hai triệu người gửi câu trả lời. Tạp chí nêu tên sai người, vì nó đã lấy tên người được hỏi từ các danh sách, chẳng hạn danh sách người đặt mua chính tạp chí ấy và danh sách người có điện thoại. Trong những danh sách này, một đảng có nhiều người ủng hộ hơn hẳn so với trong cả nước [@wikipediasampling2026]. Hai triệu câu trả lời đã làm độ phân tán bé tí. Chúng chẳng làm gì được độ chệch.

## Con sông có đồng hồ {#sec:qst-river}

Nước tự trộn lẫn, vậy một chai có đủ không? Trong một cái cốc thì đủ. Trong một con sông, @fig:qst-river cho thấy chuyện có thể xảy ra. Ở phía dưới một thị trấn, lượng ammonium trong nước tăng lên vào buổi sáng, khi mọi người thức dậy, và giảm xuống về đêm.

::: figure fig:qst-river {fig=a1-01-river-over-a-day width=1}
Ammonium trong một con sông ở phía dưới một thị trấn, trong hai ngày. Chai lấy mỗi ngày lúc chín giờ lần nào cũng cho 3,0 mg/L. Trung bình của cả ngày là 2,0 mg/L. Đường cong do chúng tôi đặt ra.
:::

Ai lái xe ra sông lúc chín giờ mỗi sáng sẽ có một loạt con số rất khớp nhau. Tất cả đều cao hơn thật một nửa. Sự khớp nhau trông như chất lượng, mà thật ra chỉ là cái đồng hồ. Một máy bơm mỗi giờ lấy một cốc nhỏ, cả ngày lẫn đêm, rồi dồn tất cả vào một chai, sẽ cho trung bình của cả ngày chỉ với một lần phân tích. Nó cũng sẽ che mất đỉnh lúc chín giờ, và nếu bạn hỏi vì lo cho đàn cá thì chính cái đỉnh ấy là điều bạn muốn biết. Vậy một lần nữa, kế hoạch tuỳ thuộc vào câu hỏi.

## Ba kế hoạch cho một thửa ruộng {#sec:qst-plans}

Thửa ruộng không có băng chuyền. Bạn có chín cái túi, và phải quyết định cầm thìa đi đến đâu. @fig:qst-plans có ba cách.

::: figure fig:qst-plans {fig=a1-01-three-plans width=1}
Chín mẫu trong một thửa ruộng, theo ba kế hoạch. Góc sẫm màu có nhiều chất phân tích hơn phần còn lại. Các chỗ của kế hoạch thứ nhất và thứ ba do máy tính rút thăm với một điểm xuất phát cố định, vậy hình này là mô phỏng.
:::

**Ngẫu nhiên.** Bạn rút thăm chín cặp số rồi đi đến đó, cả khi chỗ ấy ướt hoặc xa. Không trật tự ngầm nào của thửa ruộng lừa được bạn. Nhưng may rủi để lại chỗ trống. Trong hình, chưa ai xem góc sẫm màu. Hình được chọn đúng vì điều đó: khi góc ấy là một phần mười thửa ruộng, trong 100 kế hoạch như vậy có 39 kế hoạch bỏ sót nó.

**Theo lưới.** Chín chỗ cách đều nhau. Không có chỗ trống lớn, dễ làm, và sang năm bạn tìm lại được đúng các chỗ ấy. Mối nguy là thửa ruộng có một trật tự lặp lại với đúng bước của lưới.

**Theo tầng.** Bạn đã biết trước đôi điều: góc này từng là chỗ đổ rác, phần kia thì ướt. Vậy bạn chia thửa ruộng thành những phần mà bên trong mỗi phần gần như giống nhau, rồi rút thăm chỗ lấy trong từng phần. Các nhà thống kê gọi đó là lấy mẫu phân tầng. Nếu điều bạn biết là đúng thì đây là cách tốt nhất trong ba cách. Khi đó, muốn tính trung bình của thửa ruộng thì cần diện tích của mỗi phần.

::: example ex:qst-layers (Trung bình của một thửa ruộng có góc sẫm màu)
Góc sẫm màu là một phần mười thửa ruộng. Ba mẫu ở đó có trung bình 200 mg/kg, và sáu mẫu ở phần còn lại có trung bình 40 mg/kg. (Các con số do chúng tôi đặt ra.) Trung bình của thửa ruộng là bao nhiêu?

Cách dễ sa vào là lấy trung bình của chín mẫu: $(3 \cdot 200 + 6 \cdot 40)/9 = 93$ mg/kg. Nhưng góc ấy có một phần ba số mẫu mà chỉ có một phần mười đất. Hãy cho mỗi phần trọng số bằng phần đất của nó:

$$ \qty{0.1}{} \cdot 200 + \qty{0.9}{} \cdot 40 = 56 \text{ mg/kg.} $$

Con số đầu cao hơn thật hai phần ba. Đó là một sai số lấy mẫu được làm ra ở bàn giấy, sau khi cả chín túi đã về đến nhà an toàn.
:::

Còn cách thứ tư, và là cách xưa nhất: một người nhiều kinh nghiệm đi đến chỗ trông xấu nhất rồi lấy mẫu ở đó. Với câu hỏi "Ở đây có gì không?" thì đó là một kế hoạch tốt. Với câu hỏi "Trong thửa ruộng có bao nhiêu?" thì nó vô dụng, vì độ chệch đã nằm sẵn trong cách làm.

### Khi lưới gặp dải

Một cái máy rải phân bón thành từng dải. Ở @fig:qst-stripe, cứ 6 m lại có một dải. Có người đi dọc thửa ruộng và cũng cứ 6 m lại lấy một thìa đất. Mười mẫu khớp nhau gần như hoàn hảo, và trung bình của chúng là 90 mg/kg. Trung bình của thửa ruộng là 50.

::: figure fig:qst-stripe {fig=a1-01-plan-against-stripe interactive=plan-against-stripe width=1}
Mười thìa đất dọc một thửa ruộng có dải. Ở bản in, bước đi là 6 m ở hàng trên và 5 m ở hàng dưới. Ở bản web, bạn chọn bước đi và theo dõi trung bình. Các con số do chúng tôi đặt ra.
:::

Hãy thử bước 5 m, và cái bẫy biến mất. Cả một cái bẫy mà bạn không hề biết là có cũng biến mất, nếu bạn rút thăm chỗ đầu tiên và chọn một bước không trùng với bất cứ thứ gì trên ruộng. Nhân tiện, cái chai lúc chín giờ cũng là chính cái bẫy ấy. Dải ở đó rộng một ngày.

## Từ cái túi đến cái thìa {#sec:qst-divide}

Túi 5 kg đã về đến nhà. Phép phân tích cần 50 g. Bây giờ trên bàn bạn có một con tàu nhỏ, và mọi rắc rối quay lại: túi được mang đi, vậy là nó đã bị lắc, và phần mịn nằm ở đáy. Một thìa lấy ở trên mặt sai vì đúng cái lí do làm cho lần xúc ở chân đống sai.

@fig:qst-quarter cho thấy cách làm xưa, chỉ cần một cái xẻng và một mặt sàn sạch. Người ta đổ vật liệu thành một hình nón, luôn đổ từ trên cùng một điểm, để nó rơi đều về mọi phía. Hình nón được ấn dẹt thành một cái bánh, và cái bánh được cắt làm bốn phần tư. Hai phần tư nằm đối nhau thì bỏ đi, hai phần kia được trộn lại và đổ thành hình nón tiếp theo [@wikipediaconing2026]. Mỗi vòng làm khối lượng còn một nửa. Hình nón cũng bị xếp loại, như mọi đống được đổ. Nhưng nó được xếp loại từ giữa ra mép, mà một phần tư cũng đi từ giữa ra mép. Vậy phần tư nào cũng có đủ phần của mọi thứ.

::: figure fig:qst-quarter {fig=a1-01-cone-and-quarter width=1}
Một hình nón, một cái bánh, bốn phần tư. Ở phần tư nào hạt to cũng nằm phía ngoài, nên phần tư nào cũng có tỉ lệ hạt to như nhau.
:::

Máy nghiền làm được nhiều hơn. Nó biến mỗi hạt to thành nhiều hạt nhỏ, và sau đó một thìa chứa hàng triệu hạt chứ không phải một trăm. Vì sao điều đó giúp nhiều đến thế thì cần tính một chút, và đó là chuyện của mục sau.

::: check chk:qst-which-plan
@fig:qst-check-plan có ba nơi, và câu hỏi mà ai đó đặt ra về mỗi nơi.

1. Chọn một kế hoạch cho mỗi nơi: ngẫu nhiên, theo lưới, theo tầng, hay một cái cốc trong dòng chảy.
2. Một xe tải chở sỏi đỗ lại sau một đoạn đường xóc. Vì sao phần xúc ở trên mặt lại quá thô?
3. Có người xúc 50 lần ở trên mặt xe ấy rồi nói: "Năm mươi là đủ." Việc đó làm nhỏ đi phần nào của sai số lấy mẫu?
:::

::: figure fig:qst-check-plan {fig=a1-01-check-which-plan width=1}
Cho phần tự kiểm tra. Một chuyến hàng trên băng chuyền, một thửa ruộng có một góc ướt, một bức tường gồm 200 thùng giống nhau trong một nhà kho.
:::
