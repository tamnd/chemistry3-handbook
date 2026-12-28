---
title: Tinh khiết hơn và ít hơn
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/03-purer-and-less.md
source_hash: 61293006
translator: agent:vi-2026-12
reviewed_by: ""
---

Đun sôi một lần làm hỗn hợp khá hơn một chút. Vậy hãy làm lại. Biến hơi thành chất lỏng, đun sôi chất lỏng này, lấy hơi của nó, rồi cứ thế. Bạn đi được bao xa, và phải trả giá gì?

## Một chuỗi lần sôi {#sec:eqs-chain-of-boilings}

Hãy bắt đầu với nửa này nửa kia và $\alpha = 2{,}5$. Chỉ cho bay hơi một chút xíu, để chất lỏng không thay đổi. Hơi đầu tiên có $y = 0{,}714$. Bây giờ biến chút hơi này thành chất lỏng. Trong nồi thứ hai có chất lỏng với $x = 0{,}714$, và hơi đầu tiên của nó có 0,862.

Trên hình vuông, bạn không cần công thức nào. Từ $x$, đi thẳng lên cho đến đường cong: đó là lần sôi. Đi ngang đến đường chéo: đó là lần ngưng tụ, vì chất lỏng mới có thành phần của hơi cũ. Lên rồi ngang, lên rồi ngang, và bạn có một cái cầu thang (@fig:eqs-staircase-of-boiling).

::: figure fig:eqs-staircase-of-boiling {fig=t2-08-staircase-of-boiling width=1}
Năm lần sôi, lần nào cũng chỉ lấy chút hơi đầu tiên. Đi lên đến đường cong là một lần sôi, đi ngang đến đường chéo là một lần ngưng tụ. Gần đỉnh, các bước nhỏ dần, vì ở đó đường cong quay về với đường chéo. Tính với $\alpha = 2{,}5$.
:::

Cũng có một công thức ngắn. Mỗi lần sôi làm tỉ số giữa A và B lớn lên $\alpha$ lần. Sau $n$ lần, tỉ số lớn gấp $\alpha^n$.

Điều này trả lời câu hỏi thứ nhất của phần dự đoán. Tỉ số bắt đầu bằng 1. Sau năm bước nó là $2{,}5^5 = 97{,}7$, tức là phần mol $97{,}7/98{,}7 = 0{,}990$. Vậy *năm* là đúng. Sau bảy bước nó là 0,998. Nó không bao giờ bằng 1, nhưng bạn muốn đến gần bao nhiêu cũng được.

## Và được bao nhiêu? {#sec:eqs-and-how-much}

Một chút xíu của một chút xíu của một chút xíu thì chẳng bán được cho ai. Vậy hãy rộng tay hơn, và mỗi lần cho bay hơi *một nửa*. Đó không còn là thứ hơi tốt nhất, nhưng trong nồi có cái để mà lấy.

::: example ex:eqs-chain (Một nửa của một nửa của một nửa)
Hãy bắt đầu với 100 mol, nửa này nửa kia, $\alpha = 2{,}5$. Trong mỗi nồi, một nửa chất lỏng thành hơi, và chỉ có hơi đi tiếp. Sau sáu nồi, bạn có gì?

Mỗi nồi là một bậc như trong @ex:eqs-one-stage, với nguyên liệu mới.

| Nồi | Hơi, mol | Phần mol của A trong hơi | Phần của lượng A ban đầu vẫn còn ở đó |
| ---: | ---: | ---: | ---: |
| 1 | 50 | 0,613 | 61 % |
| 2 | 25 | 0,719 | 36 % |
| 3 | 12,5 | 0,809 | 20 % |
| 4 | 6,25 | 0,877 | 11 % |
| 5 | 3,13 | 0,924 | 5,8 % |
| 6 | 1,56 | 0,955 | 3,0 % |

*Nhìn lại.* Sáu nồi đã làm ra một chất lỏng 95,5 phần trăm, và chỉ có 1,6 mol từ 100 mol. Cứ một trăm phân tử A thì 97 phân tử đang ở chỗ khác. Chúng không bị phá huỷ. Chúng nằm trong sáu cái nồi.
:::

::: figure fig:eqs-purer-and-less {fig=t2-08-purer-and-less width=1}
Bảng của @ex:eqs-chain vẽ thành hai đường. Trong khi độ tinh khiết leo lên thì lượng cứ mỗi lần lại còn một nửa. Do tính ra.
:::

Đây là câu trả lời cho câu hỏi thứ hai của phần dự đoán. Chuỗi không có đường về cho bạn độ tinh khiết *hoặc* lượng, chứ không cho cả hai (@fig:eqs-purer-and-less).

## Cái gì nằm trong các nồi {#sec:eqs-leftovers}

Hãy nhìn những gì ở lại (@fig:eqs-side-streams-pile-up). Nồi thứ nhất giữ 50 mol có 39 phần trăm A. Nồi thứ hai giữ 25 mol có 51 phần trăm. Nồi thứ ba giữ 12,5 mol có 63 phần trăm, rồi đến 74, 83 và 89 phần trăm.

::: figure fig:eqs-side-streams-pile-up {fig=t2-08-side-streams-pile-up width=1}
Sáu nồi thành một hàng, nồi nào cũng còn lại một nửa nguyên liệu của nó. Bề ngang của thanh là lượng, còn màu là phần mol của A. Không nồi nào cạn, và không có hai nồi nào giống nhau. Do tính ra.
:::

Bạn có vứt những phần còn lại này đi không? Phần thứ hai tốt ngang với nguyên liệu ban đầu. Phần thứ ba *tốt hơn* nguyên liệu. Phần thứ sáu tốt hơn hơi của nồi thứ tư. Mọi chỗ A mà bạn thấy thiếu đều ở trong đó.

Vậy lỗi không phải ở việc đun sôi. Lỗi là mỗi phần còn lại nằm trong nồi riêng của nó và không ai dùng đến.

::: figure fig:eqs-build-a-cascade {fig=t2-08-build-a-cascade width=1 interactive=eqs-build-a-cascade}
Các bậc nối thành hàng, lúc đầu không có đường về, rồi có. Trên màn hình, bạn thêm từng bậc một, và đọc độ tinh khiết cùng số mol phải đun sôi để có một mol sản phẩm. Rồi bạn mở đường về.
:::

@fig:eqs-build-a-cascade vẽ cả hai chuỗi. Chuỗi ở dưới là chuyện của mục sau.

::: check chk:purer-and-less
1. Một hỗn hợp có tỉ số một A với bốn B, và $\alpha = 3$. Tỉ số trong lần hơi thứ ba là bao nhiêu, nếu mỗi lần chỉ có một chút xíu bay hơi?
2. Trong @ex:eqs-chain, bạn sẽ đổ phần còn lại nào về nồi nào?
3. "Sau sáu bậc tôi có 95 phần trăm, vậy sau mười hai bậc tôi có hơn 100." Sai ở đâu?
4. Trong @fig:eqs-staircase-of-boiling, bước thứ ba nhỏ hơn bước thứ nhất. Vậy lần sôi thứ ba có kém hơn lần thứ nhất không?
:::
