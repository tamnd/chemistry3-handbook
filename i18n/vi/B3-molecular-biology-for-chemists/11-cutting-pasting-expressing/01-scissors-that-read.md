---
title: Cái kéo biết đọc
source: content/B3-molecular-biology-for-chemists/11-cutting-pasting-expressing/01-scissors-that-read.md
source_hash: df3ef5e4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy bút chì và viết sáu chữ GAATTC. Dưới mỗi chữ, viết chữ ghép đôi với nó. Bây giờ hãy đọc hàng dưới từ đầu 5′ của *chính nó*, tức là từ phải sang trái. Bạn được gì?

## Một từ đọc hai lần vẫn thế {#sec:gtl-same-twice}

Bạn lại được GAATTC. Hai mạch nói cùng một từ, mỗi mạch theo hướng của mình.

::: figure fig:gtl-same-on-both {fig=b3-11-same-on-both-strands width=1}
Sáu cặp, và cùng một từ trên cả hai mạch. Hãy quay ngược trang giấy: hình vẽ không thay đổi. Hai cái dấu chỉ chỗ enzyme cắt.
:::

Một từ như thế trông vẫn y nguyên sau nửa vòng quay. Và protein đọc nó cũng có đúng tính chất ấy. Nó là một đôi gồm hai chuỗi giống hệt nhau [@pingoud2001]. Một chuỗi nhìn vào nửa này của từ, còn chuỗi sinh đôi của nó nhìn vào nửa kia. Vì vậy vi khuẩn chỉ cần gen cho một chuỗi, và mỗi chuỗi chỉ phải biết ba chữ. Cùng nhau, chúng biết sáu chữ.

::: definition def:gtl-restriction-enzyme (Enzyme giới hạn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Enzyme giới hạn** là một enzyme tìm một từ ngắn nhất định trong DNA mạch kép và cắt cả hai mạch ngay tại đó hoặc gần đó.
:::

Cái tên lạ này già hơn enzyme. Khoảng năm 1950, người ta thấy rằng một virus đã lớn tốt trong một loại vi khuẩn lại lớn kém trong một loại khác. Sản lượng của nó giảm từ một nghìn đến một trăm nghìn lần [@wikipediarestrictionenzyme2026]. Loại vi khuẩn thứ hai *giới hạn* nó, và không ai biết bằng cách nào. Năm 1970, người ta tìm ra enzyme đầu tiên cắt đúng ngay tại từ của nó. Tám năm sau, Werner Arber, Daniel Nathans và Hamilton Smith nhận giải Nobel cho công trình này. Ngày nay người ta biết hơn 3600 enzyme như vậy, với hơn 250 từ khác nhau.

Với nhà hoá học, nhát cắt trông thế nào? Nước làm việc đó. Một phân tử nước tấn công nguyên tử phosphorus nằm giữa hai phân tử đường, và liên kết với oxygen ở phía 3′ đứt ra. Một ion magnesium giữ các bộ phận đúng chỗ. Bây giờ một mạch kết thúc bằng nhóm OH 3′, còn mảnh kia bắt đầu bằng một phosphate 5′ [@pingoud2001]. *Hãy nhớ hai đầu này.* Đó chính là hai nhóm mà ligase cần.

## Protein đọc một chữ bằng cách nào {#sec:gtl-fingers}

Các cặp nằm bên trong vòng xoắn, còn protein ở bên ngoài. Nó không mở ra một cặp nào. Vậy nó sờ thấy gì?

Hãy nhìn vào mép của một cặp trong rãnh rộng. Các nhóm ghép với chữ kia đã bận, nhưng những nhóm khác thì chìa ra. A có một nhóm NH ở đó, và bên cạnh là một nitơ có cặp electron tự do. T có một oxygen. G và C có những nhóm khác, theo thứ tự khác. Mỗi cặp cho thấy một mẫu riêng gồm các nhóm cho liên kết hydro và các nhóm nhận liên kết hydro. Một mạch bên có đúng nhóm ở đúng chỗ thì khớp với một mẫu và không khớp với các mẫu khác.

::: figure fig:gtl-turn-the-reader {fig=b3-11-turn-the-reader interactive=turn-the-reader width=1}
Enzyme trên từ của nó. Hai chuỗi có hai màu, và DNA chạy giữa chúng. Trên màn hình bạn có thể xoay nó. Khi đó bạn thấy hai chuỗi ôm quanh vòng xoắn và chạm vào nó trong rãnh rộng. Vẽ từ tinh thể 1ERI [@pdb1eri].
:::

Trong tinh thể, ta có thể theo dõi một "ngón tay" riêng lẻ. Đó là mạch bên của một asparagine, số 141 trong chuỗi. Đầu của nó có một oxygen và một nhóm NH₂, và nó nằm giữa hai chữ A của GAATTC. Oxygen nhận một liên kết hydro từ chữ A thứ nhất và một từ chữ A thứ hai. Nhóm NH₂ cho một hydro đến vòng của chữ A thứ nhất. Chữ G có một oxygen ở nơi A có nhóm NH₂ này. Nó không có hydro nào để cho ở đó, nên một chữ G thay cho chữ A nào trong hai chữ cũng không khớp.

::: figure fig:gtl-fingers {fig=b3-11-fingers-in-the-groove width=1}
Một mạch bên và hai chữ. Trong vòng xoắn, hai chữ nằm chồng lên nhau, còn ở đây chúng được vẽ cạnh nhau. Các khoảng cách nối các nguyên tử nặng, tính bằng ångström, và được đo trong toạ độ của 1ERI [@pdb1eri]. Các đường đứt là liên kết hydro.
:::

Tổng cộng có khoảng 15 đến 20 liên kết như thế từ một enzyme loại này đến các chữ trong từ của nó [@pingoud2001]. Một chữ sai làm mất ít nhất một liên kết. Và còn một phép thử thứ hai: trong khi nắm, enzyme uốn cong DNA của từ, và chỉ từ đúng mới chịu cong ở đúng chỗ. Chỉ khi ấy các nhóm cắt mới gặp nhau. *Nó đọc trước rồi mới cắt, và một từ sai thì không bị cắt.*

Còn nó tìm ra từ ấy giữa hàng triệu từ khác bằng cách nào? Nó bám vào DNA nào cũng được, một cách lỏng lẻo, rồi trượt dọc theo đó. Lúc tốt nhất, nó đi khoảng một triệu bước trong một lần ghé. Nhưng nó lùi cũng thường như tiến, nên nó chỉ đi xa được khoảng 1000 cặp kể từ chỗ nó đáp xuống [@pingoud2001]. Bạn đã gặp kiểu tìm kiếm này với protein ức chế ở Chương 10.

## Bao nhiêu lần? {#sec:gtl-how-often}

Nếu cả bốn chữ đều hay gặp như nhau và nối nhau một cách ngẫu nhiên, thì một chỗ có chữ thứ nhất đúng trong một trên bốn trường hợp, và hai chữ đầu đúng trong một trên 16. Một từ có $k$ chữ đứng ở một chỗ cho trước với xác suất $1/4^k$. Trong một văn bản $n$ chữ có khoảng $n$ chỗ để nó bắt đầu. Vậy ta dự đoán có

$$ N = \frac{n}{4^k} $$ {#eq:gtl-expected-places}

chỗ. Với sáu chữ thì $4^6 = 4096$.

Bạn chỉ cần đếm trên một mạch. Từ ấy đọc trên mạch kia cũng vẫn thế, nên mỗi chỗ là chỗ của cả hai mạch.

::: example ex:gtl-one-in-4096 (Một trong 4096)
**Bạn dự đoán một từ sáu chữ nhất định có mặt bao nhiêu lần trong gen insulin, trong virus ΦX174 và trong virus lambda?** Chúng có 1431, 5386 và 48 502 chữ.

*Gen insulin:* $1431/4096 = 0{,}35$.

*ΦX174:* $5386/4096 = 1{,}3$.

*Lambda:* $48\,502/4096 = 11{,}8$, tức khoảng 12.

*0,35 chỗ nghĩa là gì?* Đó là trung bình trên nhiều từ hoặc nhiều văn bản. Với những sự kiện hiếm, xác suất không tìm thấy lần nào là $\mathrm{e}^{-N}$. Ở đây là $\mathrm{e}^{-0{,}35} = 0{,}71$. Vậy với gen insulin, câu trả lời tốt nhất cho phần dự đoán là *không nhát nào*: bảy trong mười từ hoàn toàn không có mặt trong đó.
:::

::: figure fig:gtl-places-against-length {fig=b3-11-places-against-length width=1}
Số chỗ dự đoán theo độ dài văn bản, cho các từ bốn, sáu và tám chữ. Cả hai thang đều đi theo các bậc nhân mười. Tính bằng @eq:gtl-expected-places. Các chấm là những văn bản của @ex:gtl-one-in-4096 và bộ gen của *E. coli*.
:::

Bây giờ đến văn bản thật. Nó có theo quy tắc không?

::: example ex:gtl-count-in-our-gene (Đếm trong gen của chúng ta)
Chúng tôi cho một chương trình tìm hai từ trong 1431 chữ.

*GAATTC* không có mặt ở đó. Đây là điều ta đã dự đoán.

*CTGCAG* có mặt *bốn* lần, và bắt đầu ở các chữ 112, 419, 1254 và 1281.

Do ngẫu nhiên, một từ chỉ xuất hiện từ bốn lần trở lên trong một trên 2100 văn bản. Đây có phải chuyện lạ không? Hãy nghĩ xem ta đã đến với từ này bằng cách nào. Có 64 từ sáu chữ đọc giống nhau trên cả hai mạch. Chúng tôi đã đếm tất cả, và CTGCAG là từ có nhiều chỗ nhất. Khi bạn xem 64 từ rồi kể cho mọi người về từ giỏi nhất, thì đừng ngạc nhiên rằng nó giỏi. Nhưng 64 dịp trong 2100 vẫn là ít. Lí do kia nằm trong văn bản: G và C chiếm 65 phần trăm gen này. Khi đó một từ có bốn chữ ấy dễ gặp gấp 1,4 lần điều ta đã nói.

*Cả 64 từ gộp lại* có 16 chỗ. Quy tắc dự đoán $64 \times 0{,}35 = 22$. *Ngẫu nhiên báo trước một trung bình và không hứa gì về một từ riêng lẻ.*
:::

::: figure fig:gtl-map-of-our-gene {fig=b3-11-map-of-our-gene width=1}
Gen insulin và các chỗ của sáu từ. Hai trong sáu từ không có mặt trong đó. Đếm trong văn bản của cơ sở dữ liệu [@ensemblinsulin2026].
:::

::: example ex:gtl-words-of-eight (Từ dài hơn)
**Một từ tám chữ nhất định có bao nhiêu chỗ trong 4,64 triệu chữ của *E. coli*?** $4^8 = 65\,536$, và $4{,}64 \times 10^6 / 65\,536 = 71$. Các mảnh dài trung bình 66 000 chữ.

*Với bốn chữ* thì cũng văn bản ấy có 18 000 chỗ, và các mảnh có 256 chữ. Mỗi chữ thêm vào làm các mảnh dài gấp bốn.
:::

::: check chk:gtl-find-the-word
::: figure fig:gtl-check-find {fig=b3-11-check-find-the-word width=1}
Ba mạch kép. Chỉ mạch trên có chữ.
:::

1. Hãy viết ra các mạch dưới. Từ nào trong ba từ P, Q và R đọc giống nhau trên cả hai mạch?
2. Nếu bạn lười, bạn phải kiểm tra bao nhiêu chữ để chắc chắn?
3. Một từ năm chữ không thể đọc giống nhau trên cả hai mạch. Vì sao?
:::

## Vì sao không cắt chính mình? {#sec:gtl-why-not-itself}

Bây giờ trở lại với vi khuẩn. Nó có 4,64 triệu chữ, và quy tắc báo trước 1133 chỗ cho GAATTC. Văn bản của một chủng *E. coli* được nghiên cứu nhiều thì ai cũng mở được, và ở đó chúng tôi đếm được 646 chỗ [@blattner1997; @enaecoli2026]. Bản thân chủng này không mang cái kéo cho GAATTC. Chỉ một số *E. coli* có nó, và chúng tôi lấy văn bản của chủng này thay cho văn bản của chúng. Số đếm được thấp hơn ngẫu nhiên. Nhưng một nhát cắt đã đủ làm đứt một cái vòng, và 646 nhát thì không để lại gì có thể sao chép được.

Câu trả lời là một enzyme thứ hai. Nó đọc *cùng* từ ấy và không cắt. Nó đặt một nhóm methyl lên chữ A thứ hai của GAATTC, trên mỗi mạch [@uniprotmtecori2026]. Với sự ghép đôi, việc này không thay đổi gì, vì nhóm ấy đứng trong rãnh rộng chứ không ở giữa hai mạch. Với cái kéo, nó thay đổi tất cả.

::: figure fig:gtl-why-not-itself {fig=b3-11-why-not-itself width=1}
Bên trái: nhóm NH₂ của chữ A thứ hai cho chữ T ghép đôi với nó một hydro, và cho ngón tay của enzyme hydro còn lại. Bên phải: một nhóm methyl đã chiếm chỗ của hydro thứ hai. Cặp vẫn như trước, còn ngón tay thì không tìm thấy hydro và không có chỗ.
:::

Hãy nhìn lại @fig:gtl-fingers. Liên kết hydro ở bên phải, đến chữ A thứ hai, chính là liên kết bị mất. Nitơ này từng có hai hydro. Một cần cho cặp, còn hydro kia dành cho enzyme. Bây giờ ở đó là một nhóm methyl, một quả cầu bán kính 0,2 nm, nằm đúng nơi oxygen của asparagine phải đến.

Vậy vi khuẩn không nhận ra DNA của mình. Nó *đánh dấu* DNA ấy. Một virus chui vào có cùng những từ đó mà không có dấu, và cái kéo khép lại. Nếu enzyme đánh dấu đến trước thì virus thoát, và con cháu nó cũng thế. Đó là trường hợp hiếm trong các thí nghiệm năm 1950: một trong một nghìn, hoặc một trong một trăm nghìn.

*Câu trả lời cho câu hỏi mở đầu là một nguyên tử carbon với ba hydro, 646 lần trên mỗi mạch.* Cái kéo không được làm ra cho phòng thí nghiệm của chúng ta. Nó là một nửa của một đôi, và nửa kia vẫn ở đó từ đầu đến giờ.
