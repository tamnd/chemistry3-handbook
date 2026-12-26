---
title: Khi định luật không còn đúng
source: content/B1-biochemistry/08-michaelis-menten-kinetics/05-when-the-law-fails.md
source_hash: 5fdfbe7d
translator: agent:vi-2026-12
reviewed_by: ""
---

@thm:mmk-law đi kèm ba điều kiện: cơ chất nhiều hơn enzyme rất nhiều, trạng thái dừng, và lúc bắt đầu một lần đo. Đằng sau ba điều ấy còn một điều thứ tư mà không ai viết ra: enzyme vẫn là chính nó. Phá một điều thì dữ liệu đi theo lối khác. Mục này nói về cách nhận ra *điều nào* đã bị phá (@fig:mmk-four).

::: figure fig:mmk-four {fig=b1-08-four-ways-to-fail width=0.97}
Bốn cách hỏng, mỗi cách đặt cạnh định luật vẽ bằng nét đứt (tính với những số tự đặt ra). *a* Enzyme nhiều bằng cơ chất. *b* Những mili giây đầu tiên. *c* Nhiều chỗ cùng làm việc với nhau. *d* Một enzyme chết dần trong lúc đo.
:::

## Quá ít cơ chất {#sec:mmk-tight}

Trong ống nghiệm, một phân tử enzyme có một nghìn hay một triệu phân tử cơ chất. Vài phân tử trong đó ngồi trong túi thì chẳng ai để ý. Trong tế bào, một số enzyme nhiều ngang cơ chất của chúng, và khi ấy chuyện này đáng kể. Hãy lấy hai thứ với lượng bằng nhau, mỗi thứ bằng $K_\mathrm{M}$. Định luật, với toàn bộ cơ chất đặt vào, nói rằng một nửa số túi đang đầy. Nhưng cơ chất nằm trong túi thì không còn ở trong nước nữa. Đếm cho đúng thì chỉ có 38 phần trăm.

*Dấu hiệu:* tốc độ không tăng cùng nhịp với enzyme. Gấp đôi enzyme mà tốc độ chưa được gấp đôi. @eq:hel-error cho biết khi nào phải lo: hãy so lượng enzyme với *tổng* của $K_\mathrm{M}$ và cơ chất.

## Khởi đầu chậm {#sec:mmk-slow-start}

Ở khoảnh khắc đầu tiên, mọi túi đều trống và chưa có sản phẩm nào ra. Trước hết chúng phải đầy lên. Việc này mất khoảng
$$ \tau = \frac{1}{k_1[\mathrm{S}] + k_{-1} + k_\mathrm{cat}} = \frac{1}{k_1([\mathrm{S}] + K_\mathrm{M})}. $$ {#eq:mmk-first-moment}

::: figure fig:mmk-slow-start {fig=b1-08-slow-start width=0.97}
Ba mili giây đầu tiên, tính từ sơ đồ mà không giả định trạng thái dừng (các hằng số tự đặt ra). Các túi đầy lên, rồi sản phẩm tăng theo một đường thẳng. Lần ngược đường thẳng ấy, ta gặp trục ở thời gian $\tau$.
:::

Trong @fig:mmk-slow-start, các con số là $k_1 = 10^7$ L/(mol s), $k_{-1}$ = 990 và $k_\mathrm{cat}$ = 10 mỗi giây, nên $K_\mathrm{M}$ là 0,1 mmol/L. Khi có cơ chất cũng nhiều chừng ấy, khoảnh khắc đầu dài 0,5 ms. Bàn tay bạn với cái pipet chậm hơn mười nghìn lần. Vậy bạn sẽ không thấy khoảnh khắc này, trừ khi có một dụng cụ dành cho nó. Với người có dụng cụ ấy, đây là một món quà: đoạn ngắn này của đường cong cho thấy $k_1$, thứ mà trạng thái dừng giấu đi.

*Dấu hiệu:* một lần đo bắt đầu nằm ngang rồi dốc lên.

## Không phải hyperbol mà là chữ S {#sec:mmk-s-curve}

Một số enzyme có nhiều chỗ cùng mở ra với nhau, như haemoglobin. Đường cong của chúng bắt đầu nằm ngang, dốc hẳn lên rồi cong lại, như một chữ S. Khi đó @eq:mmk-law không khớp, dù bạn lấy những con số nào, và "$K_\mathrm{M}$" chỉ còn là cái tên cho điểm nửa đường. Bạn cần một con số thứ ba, chẳng hạn hệ số Hill của @eq:hbn-hill.

Một enzyme trong gan bạn là ví dụ nổi tiếng. *Glucokinase* gắn một phosphate vào glucose. Nó chỉ có một chỗ, vậy mà đường cong của nó vẫn là một chữ S thoải, có lẽ vì giữa hai lượt, enzyme đổi hình một cách chậm chạp [@wikipediaglucokinase2026].

*Dấu hiệu:* ở đầu loãng, gấp đôi cơ chất cho tốc độ *hơn* gấp đôi. Định luật của Michaelis và Menten không bao giờ cho phép điều đó.

## Một enzyme chết dần {#sec:mmk-dying}

Trong lúc bạn đo, enzyme mở ra, dính vào nhau hoặc bị enzyme khác cắt. Khi đó một lần đo cong lại vì một lí do chẳng liên quan gì đến cơ chất.

Làm sao thấy được điều đó? Hãy so hai lần đo có cùng cơ chất và khác lượng enzyme, chẳng hạn một phần và hai phần. Nếu không có gì chết đi, lần thứ hai chính là lần thứ nhất chiếu nhanh gấp đôi. Vậy đừng vẽ sản phẩm theo thời gian mà vẽ theo *thời gian nhân với enzyme*. Hai lần đo nằm trên cùng một đường. Bây giờ hãy cho enzyme chết dần, với cùng chu kì bán huỷ trong cả hai ống. Để được cùng lượng sản phẩm, lần đo có ít enzyme cần nhiều thời gian hơn, và trong quãng thời gian dài hơn ấy, enzyme của nó chết nhiều hơn. Nó tụt lại phía sau (@fig:mmk-dying).

::: figure fig:mmk-dying {fig=b1-08-dying-enzyme width=0.97}
Sản phẩm theo thời gian nhân với enzyme, cho một phần và hai phần enzyme (tính ra). *Bên trái:* một enzyme bền, đường của nó cong vì cơ chất vơi đi và sản phẩm nhiều lên. Hai lần đo là một đường. *Bên phải:* một enzyme chết dần. Hai lần đo tách nhau ra.
:::

Đây là một phép thử mạnh, vì nó chẳng cần đến định luật. Cơ chất vơi đi và sản phẩm quay lại chỉ tuỳ thuộc vào việc *bao nhiêu* đã phản ứng. Một enzyme chết dần còn tuỳ thuộc vào việc điều đó mất *bao lâu*.

## Ba lí do để một đường cong lại {#sec:mmk-three-bends}

Một đường cong lại là chuyện thường gặp nhất trong phòng thí nghiệm, và có ba lí do quen thuộc.

| Lí do | Bạn thay đổi điều gì | Bạn thấy gì |
| ------------------- | ------------------------------ | ------------------------------ |
| cơ chất vơi đi | bắt đầu với nhiều cơ chất hơn hẳn | đường còn thẳng được lâu hơn |
| sản phẩm chiếm chỗ | cho sản phẩm vào từ đầu | lần đo chậm ngay từ phút đầu tiên |
| enzyme chết dần | hai lượng enzyme, thời gian nhân với enzyme | hai đường chứ không phải một |

Table: Mỗi lí do một thí nghiệm. Cả ba có thể cùng đúng một lúc.

Trong các lần đo của năm 1913, hai lí do đầu có mặt, và @eq:mmk-integrated tính đến cả hai. Lí do thứ ba, theo những gì chúng tôi thấy được, thì không: trong lần đo với 83 mmol/L, mẫu cuối, sau 208 phút, cho cùng một $r_\mathrm{max}$ như mẫu đầu, sau 50 phút.

::: figure fig:mmk-check-failure {fig=b1-08-check-which-failure width=0.97}
Cho câu kiểm tra dưới đây. Ba bộ dữ liệu (tự đặt ra).
:::

::: check chk:when-the-law-fails
1. Bạn thấy cách hỏng nào ở *a*, ở *b* và ở *c* của @fig:mmk-check-failure? Mỗi lần hãy nói rõ dấu hiệu là gì.
2. Trong một ống có 1 µmol/L enzyme, $K_\mathrm{M}$ là 100 µmol/L, và cơ chất là 1 µmol/L. Dùng định luật ở đây có hợp lí không? Hãy tính sai lệch bằng @eq:hel-error.
3. Có người thấy một lần đo cong lại và viết: "Enzyme bị chính sản phẩm của nó ức chế." Bạn đòi hai thí nghiệm nào?
:::
