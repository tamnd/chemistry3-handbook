---
title: Đến cuối cái thang
source: content/Q2-computational-chemistry/03-how-many-functions/06-to-the-end-of-the-ladder.md
source_hash: "5bfd3bc7"
translator: agent:vi-2026-12
reviewed_by: ""
---

Không máy tính nào dùng được vô số hàm. Nhưng nếu các bước của một cái thang theo một quy tắc, thì hai bước là đủ để đoán nó kết thúc ở đâu.

## Hai bậc, một giới hạn {#sec:bas-end}

::: definition def:bas-limit (Giới hạn bộ hàm cơ sở) {concept=basis-set-limit lean="none: một giới hạn của những con số tính ra; bài viết nói rõ điều gì được giả định"}
**Giới hạn bộ hàm cơ sở** của một phương pháp là con số mà các kết quả của nó tiến đến khi bộ hàm lớn lên mãi.
:::

Hãy cho mỗi bậc trong cái thang của Dunning một con số: $X = 2$ cho cc-pVDZ, 3 cho cc-pVTZ, 4 cho cc-pVQZ, 5 cho cc-pV5Z. Số hàm tăng xấp xỉ theo $X^3$ (@exr:bas-count-cube). Còn sai số giảm nhanh đến đâu?

::: law law:bas-limit (Phần cuối giảm như một phần lập phương) {evidence=lab:bas-has-it-settled lean="none: một quy tắc tìm ra bằng tính toán; bài viết nói rõ chỗ nó sai"}
Với những phương pháp như MP2 và CCSD(T), phần còn thiếu của năng lượng tương quan giảm xấp xỉ như $1/X^3$:
$$ E_X = E_\infty + \frac{A}{X^3}. $$ {#eq:bas-cube}
Với năng lượng HF, phần còn thiếu giảm nhanh hơn nhiều.
:::

Helgaker, Klopper, Koch và Noga đã nghiên cứu điều này cho nước vào năm 1997. Họ thấy dạng này dùng được cho MP2 và cho các phương pháp chùm tương tác, từ zeta kép lên đến những bộ có hàng trăm hàm [@helgaker1997]. Hai bậc cho hai phương trình, và hai phương trình cho hai ẩn số.

::: derivation der:bas-two-rungs (Từ hai bậc đến điểm cuối)
*Bước 1. Viết cả hai bậc.* Với $E_X$ ở bậc dưới và $E_{X+1}$ ở bậc kế tiếp,
$$ E_X = E_\infty + \frac{A}{X^3}, \qquad E_{X+1} = E_\infty + \frac{A}{(X+1)^3}. $$

*Bước 2. Nhân mỗi dòng với lập phương của nó.* Khi đó $A$ đứng một mình trong cả hai dòng:
$$ X^3E_X = X^3E_\infty + A, \qquad (X+1)^3E_{X+1} = (X+1)^3E_\infty + A. $$

*Bước 3. Trừ rồi chia.* $A$ đã biến mất:
$$ E_\infty = \frac{(X+1)^3E_{X+1} - X^3E_X}{(X+1)^3 - X^3}. $$ {#eq:bas-two-rungs}

*Phép thử.* Nếu hai bậc có cùng năng lượng $E$ thì công thức cho $E$. Nếu $X$ là 3, nó cho $(64E_4 - 27E_3)/37$. Lấy hai thừa số trong đó, mỗi cái chia cho 37, thì hiệu của chúng là một, đúng như phải thế.
:::

::: figure fig:bas-two-rungs {fig=q2-03-two-rungs-one-limit width=1}
Phần MP2 thêm vào năng lượng của nước, vẽ theo $1/X^3$, trên hai cái thang. Cái thang kết thúc ở mép trái, nơi $1/X^3$ bằng không. Mỗi đường thẳng đi qua các bậc 3 và 4, và ô vuông của nó là giá trị ước lượng. Hai ô vuông gần như nằm chồng lên nhau. Bậc 2 không thuộc về đường thẳng, và nó nằm lệch bên cạnh. Từ các năng lượng trong một bảng của người khác [@cccbdbenergy2022].
:::

::: example ex:bas-limit (Nước tính bằng MP2, ba bậc và một điểm cuối)
Bảng này có năng lượng của nước ở ba bậc, tính bằng $E_\mathrm{h}$. Nó lấy từ một bảng của người khác, mỗi con số ở cấu trúc mà chính mức lí thuyết ấy tìm ra [@cccbdbenergy2022]. Vì vậy cột cuối cũng chứa thay đổi nhỏ của hình dạng khi đi từ HF sang MP2. Trong các lần chạy này, MP2 chỉ nâng tám electron ở ngoài.

| Bộ hàm | $X$ | HF | MP2 | Phần MP2 thêm vào |
| --- | --- | --- | --- | --- |
| cc-pVDZ | 2 | −76,02705 | −76,22867 | −0,20161 |
| cc-pVTZ | 3 | −76,05777 | −76,31866 | −0,26089 |
| cc-pVQZ | 4 | −76,06552 | −76,34764 | −0,28212 |

*Điểm cuối từ các bậc 3 và 4.*
$$ E_\infty = \frac{64 \times (\qty{-0.28212}{}) + 27 \times \qty{0.26089}{}}{37} = \qty{-0.2976}{}\ E_\mathrm{h}. $$
Nó thấp hơn bậc 4 là 41 kJ/mol. Bước từ 3 đến 4 là 56 kJ/mol. Vậy ngay cả sau bậc 4 vẫn còn thiếu một phần lớn.

*Phép thử với cái thang thứ hai.* Các bộ có aug đứng trước mang cùng những số $X$. Các bậc 3 và 4 của chúng cho −0,26779 và −0,28524 $E_\mathrm{h}$, và điểm cuối là −0,2980. Hai điểm cuối cách nhau không quá 1 kJ/mol, còn hai bậc 4 thì cách nhau 8 kJ/mol.

*Phép thử với bậc 2.* Với điểm cuối thứ nhất, $A = 27 \times (0{,}2976 - 0{,}2609) = 0{,}99\ E_\mathrm{h}$. Khi đó, ở bậc 2, quy tắc nói rằng phải là $-0{,}2976 + 0{,}99/8 = -0{,}174\ E_\mathrm{h}$. Bảng có −0,2016. Quy tắc trượt khỏi bậc 2 đến 73 kJ/mol.

*Đọc nó.* Hai bậc lúc nào cũng khớp, vì hai điểm luôn nằm trên một đường thẳng. Chỉ có thêm một con số nữa mới cho bạn biết quy tắc có đúng không. Ở đây, điểm cuối từ các bậc 3 và 4 qua được một phép thử. Bậc 2 không nằm trên đường thẳng, vậy đừng dựng một điểm cuối trên nó.
:::

Sáu dòng của một chương trình làm đúng việc ấy.

```go file=examples/Q2/sets/sets.go region=limit
// Limit is the end of the ladder from two rungs that follow each other,
// if the missing part falls as one over the cube of the rung.
func Limit(rung float64, lower float64, upper float64) float64 {
    a := rung * rung * rung
    b := (rung + 1) * (rung + 1) * (rung + 1)
    return (b*upper - a*lower) / (b - a)
}
```

## Một giới hạn nói dối {#sec:bas-lies}

Công thức lúc nào cũng cho một con số. Nó cho cả khi quy tắc không đúng.

Hãy cố ý làm như vậy. Quy tắc lập phương được làm cho phần tương quan. Ta đưa vào đó các năng lượng HF của nước, thứ mà ta đã biết điểm cuối: −76,0676 $E_\mathrm{h}$, với độ ngờ 0,0006 (@sec:bas-trust).

::: figure fig:bas-lies {fig=q2-03-limit-that-lies width=1 interactive=cube-on-hf}
Năng lượng HF của nước theo $1/X^3$. Cái thang kết thúc ở mép trái, nơi $1/X^3$ bằng không. Mỗi đường thẳng đi qua hai bậc liền nhau, và ô vuông của nó là giá trị ước lượng. Đường thứ nhất đi từ cc-pVDZ, điểm này nằm xa bên ngoài, ở góc trên bên phải. Dải màu xanh lá là chỗ có điểm cuối. Chúng tôi tự tính.
:::

| Hai bậc | Bước cuối, kJ/mol | Công thức thêm vào, kJ/mol | Ước lượng, $E_\mathrm{h}$ | Thấp quá, kJ/mol |
| --- | --- | --- | --- | --- |
| D và T | −79,7 | −33,6 | −76,0699 | 6 |
| T và Q | −20,1 | −14,7 | −76,0704 | 7 |
| Q và 5 | −5,9 | −6,2 | −76,0694 | 5 |

Table: Quy tắc lập phương dùng cho các năng lượng HF của nước. Chúng tôi tự tính.

Cả ba ước lượng đều quá thấp, từ 5 đến 7 kJ/mol. Chúng lại còn khớp nhau trong vòng 3 kJ/mol, và chính điều đó làm cho lời nói dối trở nên nguy hiểm. Ai chỉ nhìn thấy ba ước lượng ấy thì sẽ tin chúng. Các bước thì tố giác nó. Theo quy tắc lập phương, bước từ Q đến 5 bằng 36 phần trăm bước từ T đến Q, tức 7,2 kJ/mol. Bước thật là 5,9 kJ/mol. Phần còn thiếu của HF giảm nhanh hơn quy tắc lập phương nói, nên công thức thêm vào một thứ không hề có.

Ba thói quen che chở cho bạn.

- Đừng bao giờ dùng một bậc có $X = 2$ nếu bạn trả nổi $X = 3$ và 4, và hãy thử quy tắc bằng một bậc thứ ba.
- Xử lí riêng HF và phần tương quan. Hai phần giảm theo hai quy tắc khác nhau, và một công thức cho cả tổng sẽ trộn chúng vào nhau.
- Đưa ra bước cuối và giới hạn cạnh nhau. Khi đó ai cũng thấy bao nhiêu trong con số của bạn là do tính, và bao nhiêu là do công thức.

## Quy tắc cho công việc {#sec:bas-one-more}

Phần lớn các phép tính không cần giới hạn. Chúng cần một câu: "thêm một bậc nữa thì kết quả thay đổi từng này."

::: figure fig:bas-one-more {fig=q2-03-rule-of-one-more-rung width=1}
Quy tắc cho công việc. Tính con số bạn muốn có, chứ không phải năng lượng. Lên một bậc nữa. So thay đổi ấy với sai số mà bạn chịu được.
:::

**Thêm một bậc nữa, rồi xem.** Trong quy tắc này có ba chữ nhỏ dễ bỏ sót. *Con số*: hãy thử hiệu số, moment lưỡng cực hay góc mà bạn cần, chứ không phải năng lượng toàn phần. *Một bậc*: hãy đi lên trong cùng một họ, từ zeta ba lên zeta bốn, và đừng nhảy từ họ này sang họ khác. *Xem*: hãy viết thay đổi ấy vào báo cáo.

Nếu phân tử quá lớn để lên thêm một bậc, hãy thử một họ hàng nhỏ của nó. Với một mạch mười hai nguyên tử carbon, propane cho bạn biết gần hết những gì bạn muốn biết về bộ hàm.

## Tin nó đến đâu {#sec:bas-trust}

**HF cho nước: điểm cuối đã biết rõ.** Ba bước cuối của cái thang Dunning là 79,7; 20,1 và 5,9 kJ/mol. Mỗi bước nhỏ hơn một phần ba bước trước nó. Cứ cho là nó tiếp tục như vậy. Khi đó tất cả các bước còn thiếu cộng lại nhiều nhất bằng một nửa bước cuối, vì $\tfrac13 + \tfrac19 + \tfrac1{27} + \dots = \tfrac12$. Vậy điểm cuối nằm giữa −76,06705 và −76,06817 $E_\mathrm{h}$, và ta viết $-76{,}0676 \pm 0{,}0006\ E_\mathrm{h}$. Độ ngờ là 1,5 kJ/mol. Nó dựa trên một giả định, và chúng tôi nói rõ như vậy.

**Một phương pháp có tương quan: điểm cuối còn xa.** Phần mà một phương pháp như thế thêm vào chỉ giảm theo lập phương. Nếu quy tắc đúng, sau cc-pVTZ còn thiếu 42 phần trăm của bước cuối, sau cc-pVQZ còn 73 phần trăm và sau cc-pV5Z còn 105 phần trăm. Với nước tính bằng MP2, 73 phần trăm ấy là 41 kJ/mol (@ex:bas-limit). Vậy với một năng lượng toàn phần, bước cuối là một thước đo khá đúng cho phần còn thiếu. Trong một hiệu số, phần lớn của nó mất đi, và vì thế bạn hãy thử hiệu số.

**Điểm cuối không phải là sự thật.** Với HF, moment lưỡng cực đứng yên ở 1,98 D, còn giá trị đo được là 1,855 D. Giới hạn là câu trả lời tốt nhất của phương pháp. Phương pháp tốt đến đâu là câu hỏi của Chương 2.

::: check chk:bas-end
1. Trong @fig:bas-check-stop có ba con số leo lên cái thang. Bạn cần mỗi con số đúng đến 2 kJ/mol. Với mỗi con số, bạn dừng ở đâu?
2. Năng lượng tương quan ở các bậc 3 và 4 là −100 và −109, theo một đơn vị nào đó. Hãy ước lượng điểm cuối bằng @eq:bas-two-rungs.
3. Vì sao thử propane trong hai bộ hàm lại tốt hơn là không thử gì cả?
:::

::: figure fig:bas-check-stop {fig=q2-03-check-where-to-stop width=1}
Dành cho câu 1 của @chk:bas-end. Ba con số trên bốn bậc. Các con số là do chúng tôi nghĩ ra.
:::
