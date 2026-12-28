---
title: Một cái cây không có điểm dừng
source: content/M1-polymer-chemistry/06-networks-and-gels/02-a-tree-that-does-not-end.md
source_hash: f2541046
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tấm lưới đi từ thành này sang thành kia. Với một phân tử thì các thành cốc ở xa gần như vô tận. Vì vậy ta hỏi một câu đơn giản hơn: khi nào một cái cây ngừng lớn, và khi nào nó cứ lớn mãi?

## Một vào, hai ra {#sec:gel-one-in-two-out}

Hãy đi dạo trên một cái cây gồm các đơn vị có ba cánh tay. Bạn vào một đơn vị bằng một cánh tay. Còn lại hai cánh tay. Sau mỗi cánh tay ấy có một liên kết nối với khả năng $p$, là phần các cánh tay đã phản ứng. Nếu có liên kết nối thì bạn đi tiếp được (@fig:gel-walk-on-the-tree).

::: figure fig:gel-walk-on-the-tree {fig=m1-06-walk-on-the-tree width=1}
Một cuộc đi dạo trên một cái cây gồm các đơn vị có ba cánh tay. Mũi tên đi vào bằng một cánh tay, và hai cánh tay dẫn ra. Mỗi cánh tay trong hai cánh tay ấy có một liên kết nối với khả năng $p$.
:::

Trung bình có bao nhiêu lối dẫn ra? Hai cánh tay, mỗi cánh tay với khả năng $p$, vậy là $2p$. Con số duy nhất này quyết định.

*Nếu $2p$ nhỏ hơn 1* thì mỗi bước gặp ít lối hơn bước trước. Ở $p = 0{,}4$, số lối được nhân với 0,8 sau mỗi bước: 0,8; 0,64; 0,51 và cứ thế. Mọi cuộc đi dạo đều kết thúc, và mỗi cái cây là một phân tử có kích thước hữu hạn.

*Nếu $2p$ lớn hơn 1* thì số lối tăng lên sau mỗi bước. Một số cuộc đi dạo vẫn kết thúc sớm vì không may. Nhưng những cuộc còn lại thì không bao giờ kết thúc.

Ranh giới nằm ở $2p = 1$, tức là $p = \tfrac12$. Hãy xem lại dự đoán của bạn. Một nửa số cánh tay là đủ, và nửa kia vẫn còn tự do.

::: figure fig:gel-tree-at-three-conversions {fig=m1-06-tree-at-three-conversions width=1 interactive=arms-until-it-gels}
Cùng một cái cây ở ba độ chuyển hoá. Mỗi cánh tay nhận một con số ngẫu nhiên. Nó có liên kết nối khi con số ấy nhỏ hơn $p$. Từ giữa cây có thể đi đến các chấm tô kín. Mô phỏng.
:::

Trong @fig:gel-tree-at-three-conversions chỉ có một điều xảy ra với các cánh tay: cái mức để có liên kết nối xê dịch. Ở 0,4 cái cây ở giữa còn nhỏ. Ở 0,6 nó chạm đến rìa của bức hình.

## Quy tắc cho số cánh tay bất kì {#sec:gel-rule-for-arms}

::: definition def:gel-gel-point (Điểm gel)
**Điểm gel** là thời điểm mà phân tử đầu tiên không có giới hạn về kích thước xuất hiện. Độ chuyển hoá lúc ấy là $p_\mathrm{c}$. Một hỗn hợp đã qua điểm này là một [gel]{.idx}: tấm lưới giữ hình dạng, và trong nó vẫn có thể có các phân tử nhỏ.
:::

::: derivation der:gel-tree (Độ chuyển hoá ở điểm gel) {lean="none: một số lối trung bình, một tích"}
*Một bước.* Bạn vào một đơn vị có $f$ cánh tay bằng một trong các cánh tay ấy. Vậy có $f - 1$ cánh tay dẫn đi tiếp.

*Khả năng.* Mỗi cánh tay trong số đó có liên kết nối với khả năng $p$. Trung bình có $(f-1)p$ lối dẫn đến một đơn vị kế tiếp.

*Nhiều bước.* Sau $n$ bước, số lối trung bình là $[(f-1)p]^n$. Nó đi về không khi $(f-1)p < 1$, và tăng không giới hạn khi $(f-1)p > 1$.

*Ranh giới.* Vậy
$$ p_\mathrm{c} = \frac{1}{f-1}. $$ {#eq:gel-critical}
:::

Hãy thử với $f = 2$, mạch thẳng. Ta được $p_\mathrm{c} = 1$. Một mạch thẳng chỉ trở thành vô tận khi *tất cả* các đầu đã phản ứng. @eq:stg-carothers cũng đã nói như vậy.

Có hai giả thiết đứng sau phép đếm này [@wikipediaflorystockmayer2026]. Mọi cánh tay cùng loại phản ứng với cùng một khả năng, và không cánh tay nào biết có gì gắn ở các cánh tay khác. Và không phân tử nào tự cắn mình: mỗi liên kết nối đi đến một đơn vị *mới*. Giả thiết thứ hai là chỗ yếu, và @sec:gel-ring-wastes sẽ trở lại với nó.

@fig:gel-critical-against-arms cho thấy quy tắc với ba đến tám cánh tay. Nhiều cánh tay hơn thì có lưới sớm hơn. Với sáu cánh tay, cứ năm liên kết nối có thể có thì một là đủ.

::: figure fig:gel-critical-against-arms {fig=m1-06-critical-against-arms width=1}
Độ chuyển hoá ở điểm gel theo số cánh tay. Các điểm dưới: những đơn vị nối với nhau. Các điểm trên: những đơn vị nối với một bạn có hai cánh tay. Kết quả tính.
:::

## Cũng phép đếm ấy trong ngọn lửa {#sec:gel-flame}

Bạn đã gặp lập luận này rồi. Trong ngọn lửa hydrogen, một hạt mang tạo ra những hạt mang mới, hoặc nó mất đi. Nếu trung bình mỗi hạt mang tạo ra nhiều hơn một hạt mới thì số hạt vọt lên (@sec:whl-race). Trong cái cây, một liên kết nối dẫn đến những liên kết nối mới, hoặc cánh tay còn tự do. Nếu mỗi liên kết nối dẫn đến nhiều hơn một liên kết nối mới thì cái cây vọt lên (@fig:gel-one-carrier-makes-more-than-one).

::: figure fig:gel-one-carrier-makes-more-than-one {fig=m1-06-one-carrier-makes-more-than-one width=1}
Số liên kết nối trung bình trong mỗi thế hệ khi một cái dẫn đến 0,8; 1,0 và 1,2 cái mới. Trục đi lên theo hệ số mười. Ba đường này cũng đúng cho các hạt mang trong ngọn lửa. Kết quả tính.
:::

Hai câu chuyện khác nhau ở một điểm. Trong ngọn lửa, các bước nối tiếp nhau trong *thời gian*. Trong cái cây, chúng là những bước trong *không gian*, từ đơn vị này sang đơn vị kia, và tất cả cùng có mặt một lúc.

## Một bạn có hai cánh tay {#sec:gel-partner}

Phần lớn các tấm lưới được làm từ hai loại đơn vị. Một loại có nhiều cánh tay, và loại kia có hai. Cánh tay của loại thứ nhất chỉ nối với cánh tay của loại thứ hai. Khi ấy con đường từ nút này sang nút kia có hai liên kết nối chứ không phải một.

::: figure fig:gel-partner-with-two-ends {fig=m1-06-partner-with-two-ends width=1}
Các nút có ba cánh tay và các bạn có hai. Từ một nút sang nút kế tiếp, cuộc đi dạo cần hai liên kết nối, vậy khả năng là tích của hai con số.
:::

::: derivation der:gel-with-a-partner (Điểm gel khi có bạn) {lean="none: tích của hai khả năng"}
*Độ cân đối.* Cho một loại cánh tay là loại thiếu, và gọi $s$ là độ cân đối: số cánh tay của loại thiếu chia cho số cánh tay kia (@sec:stg-left-over). Gọi $p$ là phần các cánh tay của *loại thiếu* đã phản ứng. Mỗi liên kết nối lấy một cánh tay của mỗi loại. Vậy ở loại kia, phần đã phản ứng là $s\,p$.

*Từ nút sang nút.* Hãy đi ra bằng một cánh tay của một nút. Trong hai liên kết nối trên đường này, một cái tính với $p$ và cái kia với $s\,p$. Khả năng đến được nút kế tiếp là $s\,p^2$.

*Ranh giới.* Ở nút kế tiếp có $f - 1$ cánh tay dẫn đi tiếp. Vậy ranh giới là $(f-1)\,s\,p^2 = 1$, và
$$ p_\mathrm{c} = \frac{1}{\sqrt{s\,(f-1)}}. $$ {#eq:gel-critical-partner}
:::

Loại nào trong hai loại là loại thiếu thì cũng thế, vì tích vẫn như nhau.

::: example ex:gel-arms (Ba, bốn và sáu cánh tay)
Tấm lưới xuất hiện ở độ chuyển hoá nào, với những đơn vị nối với nhau, và với những đơn vị có một bạn hai cánh tay khi cân đối?

| Số cánh tay $f$ | Tự nối với nhau | Có bạn, $s = 1$ |
| --- | --- | --- |
| 3 | 0,500 | 0,707 |
| 4 | 0,333 | 0,577 |
| 6 | 0,200 | 0,447 |

*Vì sao cột thứ hai cao hơn?* Cuộc đi dạo cần hai liên kết nối ở chỗ trước kia chỉ cần một. Các con số là căn bậc hai của cột thứ nhất.

*Kiểm tra.* Với $f = 2$ cả hai cột đều cho 1, vì một mạch thẳng có bạn thì vẫn là một mạch thẳng.
:::

::: figure fig:gel-check-critical {fig=m1-06-check-critical width=1}
Ba hỗn hợp P, Q và R trước phản ứng. Cánh tay tô kín chỉ nối với cánh tay để rỗng. Trong P mọi cánh tay cùng một loại.
:::

::: check chk:gel-a-tree-that-does-not-end
1. Mỗi hỗn hợp trong @fig:gel-check-critical có tấm lưới của nó ở độ chuyển hoá nào? Số cánh tay các loại cân đối với nhau.
2. Những đơn vị có năm cánh tay như nhau đã phản ứng đến 22 phần trăm. Có tấm lưới chưa?
3. Ở $p = 0{,}3$ một đơn vị có ba cánh tay đứng ở giữa. Trung bình có bao nhiêu đơn vị trong thế hệ kế tiếp? Bao nhiêu trong thế hệ sau nữa?
4. Trong một hỗn hợp $2p = 1{,}02$. Một người bạn nói: "Vậy gần như cây nào cũng vô tận." Bạn nghĩ sao?
:::
