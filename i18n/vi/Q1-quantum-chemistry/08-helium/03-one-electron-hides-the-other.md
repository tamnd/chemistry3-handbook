---
title: Electron này che electron kia
source: content/Q1-quantum-chemistry/08-helium/03-one-electron-hides-the-other.md
source_hash: 6fd6561f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bước thứ nhất dùng đám mây của những electron không thấy nhau. Nhưng chúng có thấy nhau. Hãy đứng ở chỗ của một electron và nhìn về phía hạt nhân. Bạn thấy hai proton, và thấy một phần của electron kia ở trước chúng. Tính trung bình, lực hút yếu hơn lực hút của hai proton một chút. Trong một lực hút như thế, đám mây sẽ không hẹp đến vậy. Vậy ta hãy cho đám mây một kích thước thay đổi được, rồi tìm kích thước tốt nhất.

## Ba khoản và một cái núm {#sec:hli-knob}

Hãy lấy cùng một hàm cho cả hai electron, và để ngỏ kích thước của nó:
$$ \Phi = \mathrm{e}^{-\zeta r_1}\,\mathrm{e}^{-\zeta r_2} = \mathrm{e}^{-\zeta(r_1 + r_2)} . $$ {#eq:hli-one-size}

Đây là một họ phỏng đoán có một con số để vặn, như ở Chương 7. Với một $\zeta$ nào đó, nguyên tử phải trả gì? Có ba hoá đơn.

- *Chuyển động.* Một đám mây hẹp gấp đôi thì cong gấp bốn. Mỗi electron có $\tfrac12\zeta^2$, và hai electron có $\zeta^2$.
- *Lực hút.* Một đám mây hẹp gấp đôi thì gần hạt nhân gấp đôi. Mỗi electron có $-Z\zeta$, và hai electron có $-2Z\zeta$. Với helium, $Z$ trong số hạng này là 2, và *nó vẫn là 2*. Hạt nhân không mất proton nào.
- *Lực đẩy.* Theo @eq:hli-five-eighths, nó là $\tfrac58\zeta$.

Cộng lại:
$$ E(\zeta) = \zeta^2 - 2Z\zeta + \tfrac58\zeta . $$ {#eq:hli-three-bills}

Hãy vặn cái núm trong @fig:hli-turn-the-charge. Hãy làm đám mây rộng hơn một chút so với khi $\zeta = 2$. Lực hút yếu đi, và việc đó tốn năng lượng. Chuyển động bớt tốn, và lực đẩy cũng bớt tốn. Trong một đoạn, hai phần tiết kiệm ấy lớn hơn phần mất. Sau đó thì không còn như thế.

::: figure fig:hli-turn-the-charge {fig=q1-08-turn-the-charge width=0.97 interactive=turn-the-charge}
Ba khoản của helium theo kích thước của đám mây, và tổng của chúng. Điểm thấp nhất của tổng nằm bên trái $\zeta = 2$. Trên trang web, bạn vặn kích thước và đọc ba hoá đơn. Tính ra.
:::

::: law law:hli-best-charge (Kích thước tốt nhất của đám mây) {evidence=lab:hli-one-family lean="none: điểm thấp nhất của một parabol"}
Với một hạt nhân có điện tích $Z$ và hai electron ở trong cùng một hàm $\mathrm{e}^{-\zeta r}$, năng lượng thấp nhất khi
$$ \zeta = Z - \tfrac5{16}, \qquad E = -\left(Z - \tfrac5{16}\right)^2 \text{ hartree.} $$ {#eq:hli-best}
:::

Chứng minh chỉ dài một dòng. Độ dốc của @eq:hli-three-bills là $2\zeta - 2Z + \tfrac58$, và nó bằng 0 ở $\zeta = Z - \tfrac5{16}$. Hãy thay giá trị này trở lại vào ba hoá đơn. Chúng cộng lại thành $\zeta^2 - 2\zeta \cdot \zeta = -\zeta^2$.

::: example ex:hli-second-step (Bước thứ hai)
*Với helium*, $\zeta = 2 - 0{,}3125 = 1{,}6875$, và
$$ E = -\qty{1.6875}{}^2 = -\qty{2.8477}{}\ E_\mathrm{h} = -\qty{77.49}{eV}. $$
Trong 4,17 eV còn thiếu, ta đã tìm được 2,66, và còn lại 1,52 eV. Bây giờ electron thứ nhất tốn $77{,}49 - 54{,}42 = 23{,}07$ eV, còn bảng nói 24,59 eV.

*Ai đã trả?*

| Tính bằng hartree | Chuyển động | Lực hút | Lực đẩy | Tổng |
| --- | ---: | ---: | ---: | ---: |
| $\zeta = 2$ | 4,000 | −8,000 | 1,250 | −2,750 |
| $\zeta = 1{,}6875$ | 2,848 | −6,750 | 1,055 | −2,848 |
| Thay đổi | −1,152 | +1,250 | −0,195 | −0,098 |

Hãy nhìn hàng cuối. Ba thay đổi lớn gần như khử nhau, và còn lại một phần mười hartree. Chính lực đẩy tiết kiệm được ít nhất. Đám mây rộng ra vì lực đẩy đã làm lệch thế cân bằng giữa chuyển động và lực hút.
:::

Đỉnh đồi của đám mây dời từ 26,5 đến 31,4 pm (@fig:hli-two-clouds-compared). Nguyên tử đã lớn thêm một phần năm.

::: figure fig:hli-two-clouds-compared {fig=q1-08-two-clouds-compared width=0.9}
Xác suất tìm thấy một electron ở khoảng cách $r$, cho hai đám mây. Hạt nhân vẫn là một, và trong cả hai trường hợp nó có hai proton. Tính ra.
:::

## 1,69 không phải là gì {#sec:hli-not-the-nucleus}

Nhiều cuốn sách nói: "Electron cảm thấy điện tích 1,69 chứ không phải 2." Hãy cẩn thận với câu này. Hãy trở lại ba hoá đơn. Nếu 0,31 proton đã biến mất, ta phải viết 1,69 ở *lực hút*. Ở đó ta đã viết 2. Con số 1,6875 là kích thước của một đám mây, không hơn (@fig:hli-one-electron-hides-the-other).

::: figure fig:hli-one-electron-hides-the-other {fig=q1-08-one-electron-hides-the-other width=0.95}
Trái, một đám mây có $\zeta = 2$. Phải, đám mây tốt nhất, có $\zeta = 1{,}69$. Hạt nhân trong cả hai hình vẫn có hai proton. Cái đã thay đổi là đám mây.
:::

Đây là một phép thử bắt được lỗi ấy. Giả sử mỗi electron chuyển động quanh một điện tích 1,6875 và không có lực đẩy. Khi ấy năng lượng sẽ là $2 \times (-\tfrac12 \times 1{,}6875^2) = -2{,}848$ hartree. Đúng là con số ấy! Vậy rốt cuộc bức tranh này đúng ư? Hãy xem các hoá đơn của nó: chuyển động 2,848 và lực hút −5,695. Trong nguyên tử, lực hút là −6,750 và lực đẩy là +1,055. Tổng thì khớp, còn lực hút thì không. Vậy bức tranh này là một cách để nhớ một con số. Nó không phải là điều xảy ra.

Và còn một con số thứ hai có tên gần giống. Trong P1, điện tích hiệu dụng đến từ *cái giá* của một electron (@eq:pul-road). Với helium, cái giá là 24,587 eV, và $\sqrt{24{,}587/13{,}606} = 1{,}344$. Thế là cuốn sách này nói 1,69 và cuốn sách kia nói 1,34. Cả hai đều đúng.

| Câu hỏi | Đáp án cho helium |
| --- | ---: |
| Điện tích nào có đám mây một electron với *kích thước* này? | 1,69 |
| Điện tích nào có nguyên tử một electron với *cái giá* này? | 1,34 |

Vì sao chúng cách xa nhau như vậy? Lực đẩy thuộc về *cặp* electron. Khi bạn tìm kích thước tốt nhất, mỗi electron tính một nửa lực đẩy, và con số $\zeta$ giảm $\tfrac5{16}$, nên đám mây rộng ra. Khi một electron rời đi, nó mang theo toàn bộ lực đẩy $\tfrac58\zeta$. Hãy giữ nguyên electron kia, với $\zeta = 1{,}6875$, rồi cộng những gì rời đi: lực hút 3,375, chuyển động 1,424 và lực đẩy 1,055 hartree. Cái giá là $3{,}375 - 1{,}424 - 1{,}055 = 0{,}896$ hartree, hay 24,4 eV, và số này đã cho 1,34. Sau đó electron ở lại co đám mây của nó từ 1,69 thành 2. Việc ấy trả lại 1,3 eV và chỉ dời con số đi một chút, đến 1,30. (Bảng cho 1,34, vì cái giá trong bảng cao hơn của ta đúng 1,52 eV còn thiếu.) Một con số cho "điện tích mà electron cảm thấy" thuộc về một câu hỏi. Hãy hỏi xem câu hỏi là gì trước đã.

::: check chk:hli-charge
1. @fig:hli-check-charge có ba đám mây cho một nguyên tử. Một trong ba là đám mây tốt nhất. Đám mây nào quá hẹp, và với nó thì hoá đơn nào trong ba hoá đơn quá cao?
2. Với Li⁺, $\zeta$ tốt nhất và năng lượng là bao nhiêu?
3. Trong đám mây tốt nhất của helium, lực hút lớn bao nhiêu nếu bạn đặt sai 1,6875 cho hạt nhân? Thật ra nó lớn bao nhiêu?
4. Lực đẩy giữa các electron được tắt đi từ từ. $\zeta$ tốt nhất thay đổi thế nào?
:::

::: figure fig:hli-check-charge {fig=q1-08-check-charge width=0.9}
Cho câu 1 của phần tự kiểm tra. Xác suất tìm thấy một electron ở khoảng cách $r$, cho ba đám mây quanh cùng một hạt nhân.
:::
