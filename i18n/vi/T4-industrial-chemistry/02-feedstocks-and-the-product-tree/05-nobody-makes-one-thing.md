---
title: Chẳng ai chỉ làm ra một thứ
source: content/T4-industrial-chemistry/02-feedstocks-and-the-product-tree/05-nobody-makes-one-thing.md
source_hash: 94cc7b79
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đến lò bánh mì, và người thợ nói: "Mỗi ổ bánh, bạn phải lấy kèm nửa lít xúp, vì lò của tôi lúc nào cũng ra cả hai." Trong bếp thì chuyện ấy lạ đời. Trong nhà máy hoá chất, đó là chuyện bình thường.

## Ba từ cho thứ đi kèm {#sec:fed-three-words}

Hãy nhìn phương trình của một sản phẩm lớn, phenol. Điểm xuất phát là cumene (cumen), một chất lỏng làm từ benzene và propene, và oxygen của không khí. Cộng các bước lại, ta có

$$\ce{C9H12 + O2 -> C6H5OH + C3H6O}.$$ {#eq:fed-phenol-and-propanone}

Công thức cuối là propanone, người ta còn gọi là acetone (axeton). Cứ một phân tử phenol thì có một phân tử propanone. Bạn không thể đặt mua cái này mà không lấy cái kia, cũng như không thể đặt mua một mặt của đồng xu. Các nguyên tử của cumene phải đi đâu đó.

::: figure fig:fed-co-by-waste {fig=t4-02-co-by-waste width=1}
Ba từ cho những gì đi ra bên cạnh sản phẩm. Từ thứ nhất là chuyện của phương trình, từ thứ hai là chuyện của một phản ứng phụ, từ thứ ba là chuyện của thị trường.
:::

::: definition def:fed-co-product (Sản phẩm đồng hành) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sản phẩm đồng hành** là sản phẩm thứ hai mà cùng một phản ứng làm ra theo một tỉ lệ cố định với sản phẩm thứ nhất, vì phương trình nói như vậy. *Sản phẩm phụ* đến từ một phản ứng khác chạy bên cạnh, nên lượng của nó tuỳ vào cách vận hành nhà máy.
:::

Khác biệt này có ích thật sự. Có thể làm cho sản phẩm phụ ít đi bằng một chất xúc tác tốt hơn hay một cái lò dịu hơn. Tập T1 gọi điều đó là *độ chọn lọc* (@def:rxb-selectivity). Còn sản phẩm đồng hành thì không cách nào làm cho ít đi, chừng nào bạn còn giữ phản ứng ấy.

Từ thứ ba, *chất thải*, không nói về hoá học. Cùng một chất là sản phẩm đồng hành khi có người mua, và là chất thải khi bạn phải trả tiền để người ta mang nó đi. Chương 1 đã kể về nhựa than đá, lúc đầu là của nợ, về sau là kho báu. Mọi chuyện cũng có thể đi theo chiều ngược lại.

## Một tấn naphtha, nhiều cửa ra {#sec:fed-one-tonne-many-doors}

Lò cracking chạy bằng naphtha là nhà vô địch về chuyện này. Naphtha vào bằng một cửa, và có sáu cửa để đi ra (@fig:fed-naphtha-comes-apart).

::: figure fig:fed-naphtha-comes-apart {fig=t4-02-naphtha-comes-apart width=1}
Những gì đi ra từ 1000 kg naphtha trong một lò cracking hơi nước [@doeethylene2000]. Các công dụng chỉ là ví dụ.
:::

Đây là câu trả lời cho câu hỏi ở đầu chương. Từ một tấn naphtha, có 310 kg đi ra thành ethene. Nếu bạn đã viết 30 phần trăm thì bạn đúng. Nếu bạn viết 90, bạn đã nghĩ đến một cái máy chỉ làm *một* thứ. Cái lò bẻ các mạch dài, và nó không có cách nào bẻ mọi mạch ở cùng một chỗ.

Vậy chủ của một lò cracking bán sáu thứ. Nếu thế giới muốn thêm ethene thì nó cũng nhận thêm propene, dù muốn hay không. Để có một tấn ethene, nhà máy cần 3,2 t naphtha, và 2,2 t thứ khác đi kèm (@ex:crk-naphtha-tonne). Chúng là sản phẩm đồng hành hay sản phẩm phụ? Chúng nằm ở giữa. Không có một phương trình duy nhất nào ấn định tỉ lệ, nhưng cái lò cũng chỉ xê dịch được nó chút ít. Chương 9 cho thấy bao nhiêu (@sec:crk-four-feeds).

## Ai trả tiền cho lượt chạy? {#sec:fed-who-pays}

Bây giờ đến chuyện tiền. Một quá trình cho 1 t chất A và lần nào cũng kèm 0,62 t chất B. Một lượt chạy tốn 131, theo một đơn vị tiền nào đó. Trong đó có nguyên liệu đầu vào, năng lượng, con người và phần của nhà máy. Một tấn A phải có giá bao nhiêu?

Bạn không trả lời được, và không phải vì thiếu số. Lượt chạy có *một* chi phí và *hai* sản phẩm. Hai thứ cộng lại phải đem về 131:

$$ p_{\text{A}} + \qty{0.62}{}\,p_{\text{B}} = 131. $$ {#eq:fed-two-prices}

Một phương trình, hai ẩn số. Cặp giá nào nằm trên đường thẳng của @fig:fed-two-products-one-price cũng trả đủ cho lượt chạy.

::: figure fig:fed-two-products-one-price {fig=t4-02-two-products-one-price width=1 interactive=fed-two-products}
Trái: một tấn A phải đem về bao nhiêu, ứng với mỗi giá của B. Phải: ai trả 131 ấy. Nếu phải trả tiền để người ta mang B đi thì giá của B nằm dưới số không. Các con số do chúng tôi tự nghĩ ra.
:::

::: example ex:fed-two-products (B mất người mua)
*Câu hỏi.* B bán được 50 một tấn. A phải đem về bao nhiêu? Rồi người mua duy nhất của B đóng cửa, và B được cho không. Bây giờ A phải đem về bao nhiêu? Và nếu phải trả cho người ta 40 mỗi tấn B để họ nhận thì sao?

*Kế hoạch.* Đặt giá của B vào @eq:fed-two-prices rồi giải ra A.

*Có người mua.* $p_{\text{A}} = 131 - 0{,}62\times50 = 100$.

*Cho không.* $p_{\text{A}} = 131 - 0 = 131$. Tức là thêm 31 phần trăm.

*Phải trả tiền.* $p_{\text{A}} = 131 + 0{,}62\times40 = 156$.

*Trả lời.* Giá của A đi từ 100 lên 131 rồi lên 156. Trong phản ứng, trong nhà máy hay trong giá nguyên liệu đầu vào chẳng có gì thay đổi.

*Nhìn lại.* Người mua A có thể hỏi B thì dính gì đến mình. Dính nhiều lắm. Và một đối thủ làm A theo cách khác, không kèm chút B nào, bây giờ có thể thắng, tuy trước đó quá trình của họ trông đắt hơn.
:::

Vì thế giá của một hoá chất có thể vọt lên vì một lí do chẳng dính gì đến chính hoá chất ấy. Khi đọc một tin như vậy, hãy hỏi: *còn gì nữa đi ra từ cùng nhà máy ấy?*

> **Đọc hết vế phải.** Trước khi nói một sản phẩm tốn bao nhiêu, hãy đọc mọi thứ đứng ở vế phải của phương trình. Rồi hỏi về từng thứ: ai nhận nó, và với giá nào?

::: figure fig:fed-check-who-pays {fig=t4-02-check-who-pays width=0.97}
Dùng cho phần tự kiểm tra. Hai quá trình cho cùng một sản phẩm A. P làm ra nhiều B đi kèm, còn Q làm ra ít. Các con số do chúng tôi tự nghĩ ra.
:::

::: check chk:nobody-makes-one-thing
1. Một chất xúc tác tốt hơn làm sản phẩm thứ hai giảm còn một nửa. Đó là sản phẩm đồng hành hay sản phẩm phụ?
2. Phenol bán chạy, còn propanone không có người mua. Nhà máy có thể chỉ làm phenol không?
3. Dùng @fig:fed-check-who-pays. Quá trình nào làm ra A rẻ hơn khi B bán được 80? Còn khi B bán được 20?
4. Ở giá nào của B thì hai quá trình bằng nhau?
:::
