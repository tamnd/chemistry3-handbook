---
title: Cắt từng hai một
source: content/B2-metabolism-and-bioenergetics/08-fats-and-ketones/02-cut-two-by-two.md
source_hash: 477f502b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một tay cầm cho mạch {#sec:ket-handle}

Palmitic acid có một đầu phản ứng được, đó là nhóm $\ce{COOH}$. Mọi thứ còn lại là $\ce{CH2}$ nối tiếp $\ce{CH2}$, và một nhóm methyl ở đầu xa. Vậy mọi chuyện phải bắt đầu ở phía acid.

Nhưng bản thân acid lại là một chỗ bắt đầu tồi. Trong nước ở pH 7, nó đã mất H⁺, và hai nguyên tử oxygen chia nhau điện tích. Một hạt mang cặp electron riêng đến đó không tìm thấy nguyên tử carbon nào nghèo electron. Ở đây tế bào làm điều nó đã làm với nhóm acetyl: nó treo acid lên nguyên tử lưu huỳnh của coenzyme A.

$$ \ce{RCOO-} + \ce{ATP} + \ce{CoA-SH} \longrightarrow \ce{RCO-S-CoA} + \ce{AMP} + \mathrm{PP_i} $$ {#eq:ket-activate}

Hãy nhìn hoá đơn. Lần này ATP không thành ADP mà thành AMP, và *hai* nhóm phosphate cùng rời đi ở dạng PP$_\mathrm{i}$. Sau đó nước cắt cặp này làm đôi. Muốn làm lại ATP từ AMP, tế bào cần hai liên kết phosphate chứ không phải một. Vì thế chúng ta ghi cái giá là 2 ATP, một lần cho mỗi mạch.

Bây giờ mạch đã có tay cầm và một cái tên, *palmitoyl coenzyme A*, và thioester cho nó hai món quà của @sec:cit-thioester: hãy lấy C=O của tôi, hoặc hãy lấy H của tôi.

::: figure fig:ket-door {fig=b2-08-door-of-the-mitochondrion width=1}
Lối vào ti thể. Mạch dài đổi tay cầm ở màng ngoài, đi qua màng trong trên carnitine, rồi đổi lại ở bên trong. Carnitine trở ra ngoài cho mạch kế tiếp.
:::

Còn một việc phải xảy ra trước khi cắt. Cái kéo nằm bên trong ti thể, mà màng trong không cho mạch dài nào mang coenzyme A đi qua. Vì thế mạch đổi tay cầm ở cửa. Nó chuyển sang một phân tử nhỏ tên là *carnitine*, cùng phân tử này đi qua một cái cổng, và vào trong thì nhận một coenzyme A mới (@fig:ket-door). Các mạch ngắn vào được mà không cần dịch vụ này [@wikipediabetaoxidation2026]. Đây là một chỗ tốt để đặt người gác, và Chương 13 sẽ trở lại chỗ này.

## Bạn sẽ cắt ở đâu? {#sec:ket-where}

Hãy nghĩ như ở Chương 7. Một liên kết C−C đứt được nếu cặp electron ở lại tìm ra ngay một chỗ. Chỗ ấy là một nhóm C=O, và nó phải đứng cách đúng khoảng.

Hãy đánh số các nguyên tử carbon từ phía thioester: C1 là C=O, C2 là alpha và C3 là beta. Bạn muốn cắt giữa C2 và C3, để hai nguyên tử carbon rời ra. Nguyên tử nào giữ cặp electron? Nếu là C2 thì cặp electron trượt vào được C=O của thioester. Đến đây mọi việc đều ổn. Nhưng khi ấy C3 mất cặp electron của nó, và phải có ai mang đến cho nó một cặp mới. Một $\ce{CH2}$ trơ trọi không nhận cặp electron của ai cả. *Một nhóm C=O thì nhận.*

Đó là kế hoạch: *dựng một nhóm C=O ở carbon beta, rồi cắt ngay bên cạnh nó.* Con đường này lấy tên từ chỗ ấy.

## Bốn động tác {#sec:ket-four-acts}

::: figure fig:ket-four-acts {fig=b2-08-four-acts interactive=cut-the-chain width=1}
Một lượt. Hai H sang một khay vuông, nước đến, hai H sang một khay tròn, và một coenzyme A mới cắt. Mạch ngắn đi hai nguyên tử carbon, và nó đã có sẵn tay cầm. Trên màn hình, bạn có thể tháo cả một mạch, từng động tác một.
:::

1. **Lấy hai H.** Một đến từ C2 và một đến từ C3, và giữa chúng còn lại một C=C. Các electron sang FAD, một khay vuông. Liên kết đôi mới là liên kết *trans*, nên mạch vẫn thẳng.
2. **Thêm nước.** OH đến C3 và H đến C2. Vì sao lại ở đó? C=C đứng cạnh C=O của thioester, và điều này làm C3 nghèo electron. Nguyên tử oxygen của nước tấn công vào đấy. Bạn đã biết nó: đó là phản ứng cộng vào một C=C đã được một C=O chuẩn bị sẵn.
3. **Lại lấy hai H.** Lần này chúng đến từ nhóm OH và từ nguyên tử carbon của nó. Nhóm OH trở thành C=O, và NAD⁺, một khay tròn, nhận các electron.
4. **Cắt.** Nguyên tử lưu huỳnh của một coenzyme A *mới* tấn công C=O ở C3. Cặp electron của liên kết C2−C3 sang C2, rồi từ đó vào C=O của thioester. Một H⁺ đến C2. Acetyl coenzyme A rời ra.

| Động tác | Điều xảy ra ở C2 và C3 | Khay |
| --- | ---------------------------------- | -------------- |
| 1 | $\ce{CH2-CH2}$ trở thành $\ce{CH=CH}$ | $\ce{FADH2}$ |
| 2 | $\ce{CH=CH}$ trở thành $\ce{CH2-CH(OH)}$ | |
| 3 | $\ce{CH(OH)}$ trở thành C=O | NADH |
| 4 | liên kết giữa chúng đứt | |

Bạn có nhận ra động tác 4 không? Đó là phản ứng ngưng tụ Claisen chạy ngược (@def:ald-claisen-condensation). Ở đó một ester mất bạn ghép của mình, hai mạch nối vào nhau, và một nhóm C=O thứ hai đứng ở vị trí beta. Ở đây một phân tử như thế tách ra, và lưu huỳnh làm việc của oxygen.

Và hãy xem tế bào đã tiết kiệm được gì. Mạch còn lại không kết thúc bằng một acid trơ trọi. Coenzyme A đã ngồi sẵn trên đó. Vì thế lượt kế tiếp bắt đầu ngay, và không ai phải trả 2 ATP lần nữa.

::: definition def:ket-beta-oxidation (β-oxi hoá) {lean="none: một định nghĩa"}
**β-oxi hoá** là con đường làm một acid béo gắn trên coenzyme A ngắn đi hai nguyên tử carbon sau mỗi lượt. Hai H bị lấy đi, nước được thêm vào, lại hai H bị lấy đi, và một coenzyme A mới cắt giữa carbon alpha và carbon beta. Mỗi lượt cho một acetyl coenzyme A, một $\ce{FADH2}$ và một NADH.
:::

Với một mạch có $n$ nguyên tử carbon, một lượt là

$$ \mathrm{C}_n\text{-CoA} + \ce{FAD} + \ce{NAD+} + \ce{H2O} + \ce{CoA-SH} \longrightarrow \mathrm{C}_{n-2}\text{-CoA} + \text{acetyl-CoA} + \ce{FADH2} + \ce{NADH} + \ce{H+} $$ {#eq:ket-one-round}

$\ce{O2}$ ở đâu? Không ở đâu cả. Cũng như chu trình citric acid, con đường này chỉ làm đầy các khay.

## Bạn đã gặp chuyện này rồi {#sec:ket-same-acts}

Lấy hai H, thêm nước, lấy hai H. Hãy đặt nửa sau của chu trình citric acid bên cạnh (@fig:ket-same-acts). Succinate thành fumarate, fumarate nhận nước và thành malate, rồi malate thành oxaloacetate. Trước hết một khay vuông, rồi không khay nào, rồi một khay tròn, theo cùng thứ tự ấy.

::: figure fig:ket-same-acts {fig=b2-08-same-three-acts width=1}
Ở trên là những bước cuối của chu trình citric acid. Ở dưới là các động tác 1 đến 3 trên một mạch của chất béo. Phần thay đổi thì giống nhau, và các khay cũng thế.
:::

Đây không phải là sự tình cờ trong cách vẽ của chúng tôi. Đó là điều mà người ta *làm được* với một $\ce{CH2-CH2}$ đứng cạnh C=O. Ba bước nhỏ biến nó thành C=O, và không bước nào khó. Người học phải nhớ sáu bước, hoặc một ý.

Vì sao động tác 1 dùng FAD chứ không dùng NAD⁺? Hai nhóm $\ce{CH2}$ giữ các nguyên tử H của chúng chặt hơn một CH(OH). Trên cái thang của Chương 4, cặp electron của chúng đứng thấp hơn. Từ đó nó làm đầy được một khay vuông, nhưng không làm đầy được một khay tròn.

## Một dấu ở cuối mạch {#sec:ket-knoop}

Làm sao người ta tìm ra điều này, từ rất lâu trước khi biết các enzyme? Năm 1904, Franz Knoop có một ý hay [@wikipediaknoop2026]. Ông không đánh dấu được một nguyên tử như bạn đã làm ở Chương 7. Vì thế ông đánh dấu *cuối mạch*. Ông dùng những acid béo có một vòng benzene ở đầu xa. Động vật không đốt cái vòng này. Nó lại đi ra, cùng với phần mạch còn sót lại.

Knoop cho chó những acid như thế rồi tìm cái vòng trong nước tiểu của chúng. Ngày nay một thí nghiệm như vậy phải có giấy phép, và có những cách tốt hơn. Nhưng hãy nhìn lập luận.

- Khi mạch có số nguyên tử carbon *lẻ*, cái vòng đi ra với *một* nguyên tử trong đó, ở dạng benzoic acid.
- Khi con số ấy *chẵn*, cái vòng đi ra với *hai* nguyên tử, ở dạng phenylacetic acid.

(Trong cả hai trường hợp, cơ thể đã gắn glycine lên acid, nên thứ ông tìm thấy trong nước tiểu là hippuric acid và phenaceturic acid [@wikipediabetaoxidation2026].)

::: figure fig:ket-mark {fig=b2-08-mark-at-the-end width=1}
Hai mạch có một cái vòng ở cuối. Các nhát cắt bắt đầu ở phía acid và mỗi nhát lấy hai nguyên tử carbon. Mạch năm để lại một nguyên tử carbon trên vòng, còn mạch bốn để lại hai.
:::

Hãy thử các quy tắc khác trên @fig:ket-mark. Nếu các nguyên tử carbon bị lấy đi từng nguyên tử một thì hai mạch sẽ kết thúc như nhau. Nếu chúng đi từng ba một thì mạch bốn và mạch bảy giống nhau, còn mạch bốn và mạch sáu thì không. Chỉ có *từng hai một* mới làm mọi mạch lẻ giống nhau và mọi mạch chẵn giống nhau.

::: law law:ket-two-by-two (Một mạch bị cắt theo từng cặp) {lean="none: một quy tắc thực nghiệm" evidence=lab:ket-strip-of-sixteen}
Một acid béo bị tháo ra từ đầu acid, mỗi lần hai nguyên tử carbon. Một mạch thẳng có số nguyên tử carbon $n$ chẵn cho $n/2$ nhóm acetyl trong $n/2 - 1$ lượt. *Giới hạn:* bằng chứng cho các cặp là thí nghiệm năm 1904, còn dải giấy chỉ cho thấy phép đếm. Một mạch có số lẻ để lại ba nguyên tử carbon ở cuối. Một liên kết đôi trong mạch cần thêm một hay hai bước.
:::

::: check chk:ket-next-cut
@fig:ket-check-cut cho thấy một acid béo có một cái vòng ở cuối, đang gắn trên coenzyme A.

1. Hãy đánh số các nguyên tử carbon từ phía thioester. Nhát cắt đầu tiên rơi vào đâu, và các nhát sau rơi vào đâu?
2. Cuối cùng còn lại gì trên cái vòng?
3. Ai đó cho cùng con vật ấy một acid dài hơn hai nhóm $\ce{CH2}$. Câu trả lời 2 có đổi không? Còn nếu dài hơn một nhóm?
:::

::: figure fig:ket-check-cut {fig=b2-08-check-next-cut width=1}
Cho @chk:ket-next-cut. Một mạch có một cái vòng ở đầu xa.
:::
