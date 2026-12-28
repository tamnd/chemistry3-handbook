---
title: Các phép hoán đổi làm thành một nhóm
source: content/F7-symmetry-and-group-theory-in-chemistry/14-fluxional-molecules/04-exchanges-as-a-group.md
source_hash: 633cb97f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba cái ghế xếp thành một hàng, và ba người ngồi lên đó. Họ có thể ngồi theo bao nhiêu cách? Câu trả lời là sáu, và bạn đã gặp con số này nhiều lần. Đó là số phép của ammonia. Đây không phải là chuyện tình cờ, và mục cuối của tập sách dùng nó để trả lời câu hỏi từ những trang đầu tiên.

## Thứ tự của ba thứ và của bốn thứ {#sec:flx-orders}

Hãy viết các số 1, 2 và 3 lên các góc của một tam giác đều. Phép nào của tam giác cũng đưa góc đến góc, nên phép nào cũng là một phép hoán đổi ba con số. Các phép quay 120° cho (123) và (132). Phép gương đi qua góc 3 để 3 ở nguyên chỗ và cho (12). Hai phép khác nhau cho hai phép hoán đổi khác nhau, và mỗi bên có sáu. Vậy nhóm $\mathrm{C_{3v}}$ và các phép hoán đổi của ba thứ là *một nhóm mang hai cái tên*.

::: figure fig:flx-three {fig=f7-14-orders-of-three width=1}
Sáu phép hoán đổi của ba thứ, và sáu phép của một tam giác.
:::

Mọi phép hoán đổi của $n$ thứ gộp lại làm thành một nhóm. Làm hai phép liền nhau thì cũng là đã làm một phép hoán đổi. Có một phép để mọi thứ ở nguyên chỗ, và phép nào cũng làm ngược lại được. Nhóm này gọi là **nhóm hoán vị** của $n$ thứ. Nó có $n!$ thành viên.

Cách viết ngắn giúp ta tìm các lớp. (123) là một *vòng* ba: 1 đến chỗ của 2, 2 đến chỗ của 3, và 3 trở về chỗ của 1. Số nào không viết ra thì ở nguyên. Bây giờ hãy nhớ lại một lớp là gì: những phép cùng loại, nhìn từ những phía khác nhau (@def:mtb-class). Với các phép hoán đổi, "nhìn từ một phía khác" chỉ có nghĩa là bạn đặt cho các thứ những cái tên khác. Đổi tên thì (123) thành (124) hoặc (243), nhưng không bao giờ thành (12). Vòng ba vẫn là vòng ba. Vậy **hai phép hoán đổi thuộc cùng một lớp nếu các vòng của chúng dài như nhau**.

::: example ex:flx-four-things (Bốn thứ)
*Bao nhiêu phép?* $4! = 24$.

*Sắp xếp theo vòng.* Không có vòng nào: 1. Một vòng hai, như (12): có sáu cặp, vậy 6. Hai vòng hai, như (12)(34): 3. Một vòng ba, như (123): chọn thứ ở nguyên chỗ, 4 cách, rồi đi vòng theo một trong hai chiều, vậy $4 \times 2 = 8$. Một vòng bốn, như (1234): bắt đầu từ 1, rồi các số kia nối theo $3 \times 2 \times 1 = 6$ cách.

*Kiểm tra lại.* $1 + 6 + 3 + 8 + 6 = 24$.

*Tìm hình dạng.* Bạn biết một nhóm có 24 phép trong các lớp 1, 8, 3, 6 và 6. Đó là $\mathrm{T_d}$, nhóm của methane. Bốn nguyên tử hydrogen của nó có thể đứng theo 24 thứ tự, và mỗi thứ tự đến được bằng một phép. Các phép gương là những vòng hai, các phép quay 120° là những vòng ba, các phép quay nửa vòng là những cặp vòng hai, và các phép quay phản xạ $S_4$ là những vòng bốn.
:::

::: figure fig:flx-four {fig=f7-14-orders-of-four width=1}
24 phép hoán đổi của bốn thứ, xếp theo lớp, bên cạnh 24 phép của methane.
:::

Vậy là từ Chương 4 bạn đã mang theo hai nhóm hoán vị mà chưa biết cái tên này. Đến năm thứ thì hết. $\ce{PF5}$ có 12 phép, còn năm nguyên tử có 120 thứ tự. Phần lớn các thứ tự ấy không đến được bằng một phép của hình dạng đứng yên.

## Nhóm của một phân tử không đứng yên {#sec:flx-large-group}

Bây giờ hãy làm với $\ce{PF5}$ như ta đã làm với ammonia. Với một dụng cụ nhìn rất lâu, phép hoán đổi nào của các nguyên tử cũng có thể xảy ra, vì cuộc đi dạo giữa 20 dạng đến được tất cả. Thêm dấu sao, tức phép nghịch đảo tất cả, thì số việc tăng gấp đôi: $2 \times 120 = 240$. Đó là nhóm hoán đổi của phân tử đang chuyển động.

Phân tử đứng yên chỉ làm được mười hai việc trong số đó. Và đây là lúc một định luật cũ của Chương 4 đền đáp ta. Hãy xếp 240 phép ấy thành các hàng theo nhóm mười hai phép (@der:mtb-lagrange). Bạn được $240/12 = 20$ hàng. **Mỗi hàng là một trong hai mươi dạng.** Ta đã đếm chúng bằng $5!/6$, và đây chính là phép đếm ấy: nếu bỏ dấu sao đi, cả hai con số đều còn một nửa.

Ammonia cũng khớp. Nhóm lớn của nó có 12, nhóm khi đứng yên có 6. Vậy có hai hàng, tức là hai hình chóp.

::: proposition prop:flx-which-symmetry (Nó có đối xứng nào?) {lean="none: một quy tắc làm việc, không phải một định lí"}
Trước hết hãy nói bạn nhìn trong bao lâu. Rồi liệt kê những phép mà phân tử làm được trong thời gian ấy.

- Nếu trong thời gian ấy hình dạng không thay đổi, hãy lấy nhóm của hình dạng đứng yên.
- Nếu nó đi qua nhiều hình dạng như nhau, hãy lấy nhóm hoán đổi, với mọi phép hoán đổi mà việc đi lại này có thể gây ra.

Nhóm lớn hơn có ít loại nguyên tử hơn, và có những cái tên tinh hơn cho các mức.
:::

Đây là lời đáp cho câu hỏi ở @sec:kal-move. *Một phân tử có các nguyên tử chuyển động thì có những phép nào?* Đó là những phép đưa phân tử đến một trạng thái mà bạn không phân biệt được với trạng thái cũ, **trong thời gian mà bạn nhìn**. Ở Chương 1, người bạn nhắm mắt, còn bạn làm phép. Bây giờ phân tử tự làm lấy, và chính dụng cụ là người nhắm mắt.

::: figure fig:flx-means {fig=f7-14-what-symmetry-means-now width=1}
Bốn phân tử, thời gian của một phương pháp, và nhóm mà bạn dùng cho nó.
:::

## Một phân tử có hơn một triệu dạng {#sec:flx-bullvalene}

Chuyện này có thể đi xa đến đâu? Năm 1963, người ta nghĩ về một phân tử chưa ai làm ra, và nói trước nó sẽ phải làm gì. Chẳng bao lâu sau, Gerhard Schröder làm ra nó [@bismillah2020]. Nó tên là bullvalene, $\ce{C10H10}$. Cái tên lấy từ "Bull", biệt danh của William Doering, một trong những người đầu tiên nghĩ về nó. Mười nguyên tử carbon làm thành một cái lồng, và mỗi nguyên tử giữ một nguyên tử hydrogen. Ở đáy có một vòng ba nguyên tử, trên đỉnh có một nguyên tử đứng một mình, và ba cánh tay, mỗi cánh tay một liên kết đôi, dẫn từ cái vòng lên đỉnh.

::: figure fig:flx-bullvalene {fig=f7-14-bullvalene-one-step width=1 interactive=bullvalene-one-step}
Một bước của bullvalene. Một liên kết của vòng nhỏ mở ra. Một liên kết mới đóng lại ở đầu kia của hai cánh tay bên cạnh. Hai trong ba liên kết đôi sang chỗ mới.
:::

Bước này trông thật dữ dội, nhưng mỗi nguyên tử chỉ chuyển động một chút. Một liên kết của vòng nhỏ mở ra. Hai nguyên tử carbon ở đầu kia của chính hai cánh tay ấy đến gần nhau, và cùng với nguyên tử trên đỉnh đóng lại thành một vòng ba mới. Các liên kết đôi của hai cánh tay này dịch sang bên. Bạn được gì? Một vòng ba, ba cánh tay mỗi cánh một liên kết đôi, và một nguyên tử trên đỉnh. *Vẫn là bullvalene*, và các nguyên tử đã đổi vai cho nhau. Từ mỗi dạng có ba bước như thế, mỗi liên kết của vòng nhỏ một bước.

::: example ex:flx-bullvalene (Bullvalene)
*Các dạng.* Mười nguyên tử và mười chỗ cho $10! = 3\,628\,800$ thứ tự. Hình dạng này có nhóm $\mathrm{C_{3v}}$, và ba trong sáu phép của nó là phép quay. Vậy có
$$ \frac{3{,}628{,}800}{3} = 1{,}209{,}600 \text{ dạng} . $$

*Nó có đến được tất cả không?* Phép đếm các dạng không trả lời câu này. Chúng tôi cho một chương trình đi từng bước, từ một dạng đến mọi dạng đến được. Nó đã đến từng dạng một trong số 1 209 600 dạng. Dạng xa nhất cách 29 bước, và chỉ có một dạng như vậy.

*Cộng hưởng từ thấy gì?* Khi đứng yên có bốn loại hydrogen: một nguyên tử ở đỉnh, và ba lần ba nguyên tử trong các cánh tay và trong vòng. Khi đủ lạnh thì quả thật có bốn vạch, như một bách khoa toàn thư kể [@wikipediabullvalene2026]. Ở nhiệt độ phòng, nguyên tử nào cũng đi qua cả mười chỗ, và có **một** vạch rộng cho mười nguyên tử hydrogen. Khi chất này ấm hơn nữa, vạch ấy trở nên sắc nét [@bismillah2020].
:::

::: figure fig:flx-million {fig=f7-14-million-forms width=1}
Số dạng của vài phân tử, trên một cây thước chia theo luỹ thừa của mười.
:::

Thế nào mới là *cấu trúc* của bullvalene? Vào mỗi lúc, nó là một cái lồng có một vòng ba. Nhưng bạn không thể nói ba nguyên tử nào ở trong vòng mà không nói vào lúc nào. Với một nhà hoá học có cái chai trên bàn, mười nguyên tử hydrogen là như nhau. Không hình dạng đứng yên nào có mười nguyên tử carbon trong một cái lồng như thế làm được điều ấy. Nhóm hoán đổi thì làm được.

::: misconception mis:flx-no-symmetry (Phân tử chuyển động thì không có đối xứng)
**Ý nghĩ ấy:** "Các nguyên tử chạy lung tung, nên chẳng còn trật tự gì nữa." **Sự thật:** Ngược lại mới đúng. Phân tử đứng yên làm được ít phép hoán đổi, còn phân tử chuyển động làm được nhiều hơn. Nhóm của nó *lớn hơn*. Với ammonia, nhóm đi từ 6 lên 12, và với $\ce{PF5}$ từ 12 lên 240. Cái bạn mất là hình dạng vào một lúc nào đó, còn cái bạn được là có thêm nhiều nguyên tử như nhau (@sec:flx-large-group). (Chúng tôi không biết nghiên cứu nào đếm xem người ta hay nghĩ như thế đến đâu. Chúng tôi ghi lại vì đây là một chỗ dễ nhầm.)
:::

::: check chk:flx-exchanges
1. Trong các phép hoán đổi của năm thứ, có bao nhiêu phép là một vòng năm duy nhất?
2. Một phép hoán đổi đưa 1 đến chỗ của 3, 3 đến chỗ của 1, 2 đến chỗ của 4, và 4 đến chỗ của 2. Hãy viết nó bằng các vòng. Đó là phép nào của methane?
3. Nhóm hoán đổi của một phân tử có 48 thành viên, và nhóm của hình dạng đứng yên có 8. Có bao nhiêu dạng?
4. Từ mỗi dạng của bullvalene có ba bước. Giữa tất cả các dạng có tổng cộng bao nhiêu bước, nếu bạn tính một bước và bước trở lại của nó là một?
:::
