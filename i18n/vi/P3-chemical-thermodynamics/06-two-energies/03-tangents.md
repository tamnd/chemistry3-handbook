---
title: Tiếp tuyến
source: content/P3-chemical-thermodynamics/06-two-energies/03-tangents.md
source_hash: db929d27
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đường cong biết tất cả {#sec:gib-u-of-s}

Có hai chữ mới, $A$ và $G$, mà hai chữ cũ $U$ và $H$ vẫn còn đó. Ta có cần đến bốn năng lượng không? Mục này cho thấy chúng là bốn cách nhìn vào cùng một thứ. Chỉ cần một cây bút chì và một cái thước là đi được từ cách này sang cách kia.

Lấy một mol argon trong một bình cứng. Không có công, nên mọi phần năng lượng đều đi vào dưới dạng nhiệt, và trên một đường chậm thì $\mathrm{d}U = T\,\mathrm{d}S$. Làm nóng bình từ 100 K trở lên, đếm entropy từ đó, rồi vẽ năng lượng theo entropy. @fig:gib-u-of-s cho thấy đường cong. Độ dốc của nó tại một điểm là

$$ \frac{\mathrm{d}U}{\mathrm{d}S} = T. $$ {#eq:gib-slope-is-t}

Thoạt nghe câu này thật lạ. Trên hai trục của đường cong không hề có nhiệt độ, vậy mà điểm nào cũng có một nhiệt độ. Đó chính là độ dốc. Chỗ dốc là chỗ nóng: ở đó nhiều năng lượng đi vào mà chỉ kèm một ít entropy. Đường cong uốn lên suốt cả chiều dài, vì một cái bình nóng hơn là một cái bình có nhiều năng lượng hơn.

::: figure fig:gib-u-of-s {fig=p3-06-u-of-s width=1}
Năng lượng của một mol argon trong bình cứng theo entropy của nó, đếm từ 100 K. Tiếp tuyến tại một điểm có độ dốc 300 J cho 1 J/K. Đó là nhiệt độ ở điểm ấy.
:::

Với argon, đường cong có công thức. Nhiệt dung là $\tfrac32R = 12{,}47$ J/K, nên $U = 12{,}47\,T$ và $S = 12{,}47\ln(T/\qty{100}{K})$. Ở 300 K, chúng cho $U = 3742$ J và $S = 13{,}70$ J/K.

## Chân của tiếp tuyến {#sec:gib-foot}

Đặt một cái thước dọc theo đường cong ở 300 K và đi theo thước sang trái, xuống đến trục nơi $S$ bằng không. Nó gặp trục ở đâu? Cứ mỗi J/K thì nó xuống 300 J, và nó phải đi 13,70 J/K:

$$ 3742 - 300\times\qty{13.70}{} = \qty{-368}{J}. $$ {#eq:gib-foot}

Tính với nhiều chữ số hơn thì được −369 J. Độ cao của chân tiếp tuyến là $U - TS$. Đó là $A$. Năng lượng Helmholtz không phải là một chất mới trong bình. Nó là chỗ cái thước gặp trục. @fig:gib-tangent-legendre có các điểm và các chân của chúng.

::: figure fig:gib-tangent-legendre {fig=p3-06-tangent-legendre width=1 interactive=tangent-legendre}
Hai tiếp tuyến của cùng một đường cong. Độ dốc của mỗi tiếp tuyến là một nhiệt độ, và chân của nó là năng lượng Helmholtz ở nhiệt độ ấy. Điểm càng nóng thì chân càng thấp.
:::

| $T$, K | $U$, J | $S$, J/K | $A = U - TS$, J |
| ----: | ----: | ----: | ----: |
| 100 | 1247 | 0 | 1247 |
| 200 | 2494 | 8,64 | 765 |
| 300 | 3742 | 13,70 | −369 |
| 400 | 4989 | 17,29 | −1927 |
| 500 | 6236 | 20,07 | −3800 |

Bảng và đường cong nói cùng một điều. Đường cong ghi độ cao cho từng điểm, bảng ghi chân cho từng độ dốc. Đi từ đường cong đến các chân thì có mất gì không? @fig:gib-curve-from-tangents trả lời mà không cần công thức. Hãy lấy bảng, vẽ cho mỗi hàng một đường thẳng có độ dốc $T$ và chân $A$, rồi quên đường cong đi. Các đường thẳng ôm quanh một khoảng trống, và mép của khoảng trống ấy chính là đường cong.

::: figure fig:gib-curve-from-tangents {fig=p3-06-curve-from-tangents width=0.85}
Chín đường thẳng, mỗi đường có một độ dốc $T$ và một chân $A$. Không ai vẽ đường cong, mà bạn vẫn nhìn thấy nó.
:::

Thay một đại lượng bằng độ dốc đi với nó, và giữ lấy cái chân, gọi là một **phép biến đổi Legendre**. Phép này dùng được cho mọi đường cong chỉ uốn về một phía. Vì sao ta cần đến nó? Vì không ai giữ được entropy của một cái bình ở giá trị mình muốn. Chẳng có dụng cụ nào có núm vặn cho $S$. Nhưng một cái bể thì giữ $T$ rất dễ. Phép biến đổi này đổi một biến ta không nắm được lấy một biến ta nắm được.

Phải cẩn thận một chút với các con số. Ta đã đếm $S$ từ 100 K. Nếu chọn điểm xuất phát khác thì mỗi chân sẽ dời đi một đoạn bằng $T$ nhân với một hằng số. Vậy một giá trị của $A$ ở một nhiệt độ, đứng một mình, không có nghĩa gì. Hiệu giữa hai trạng thái ở cùng một nhiệt độ thì có nghĩa, và @eq:gib-both-fall cùng @eq:gib-most-work-a chỉ hỏi có thế.

## Bốn năng lượng, một định luật {#sec:gib-four-energies}

Bây giờ hãy để thể tích cũng thay đổi. Trên một đường chậm, nhiệt là $T\,\mathrm{d}S$ và công là $-p\,\mathrm{d}V$. Đặt cả hai vào định luật thứ nhất, và bạn có hai định luật trong một dòng: $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. Mọi thứ trong dòng này đều thuộc về trạng thái. Vì vậy nó đúng giữa hai trạng thái bất kì ở sát nhau, dù con đường giữa chúng chậm hay không.

Ba phương trình kia suy ra từ đó. Từ $A = U - TS$ ta có $\mathrm{d}A = \mathrm{d}U - T\,\mathrm{d}S - S\,\mathrm{d}T$, và các số hạng có $\mathrm{d}S$ triệt tiêu nhau. Cũng theo cách ấy, $H = U + pV$ đổi $V$ lấy $p$, còn $G$ đổi cả hai.

::: law law:gib-fundamental (Bốn phương trình cơ bản)
Với một hệ đứng yên, thành phần không đổi, và không sinh được công nào ngoài công đẩy môi trường:
$$ \begin{aligned} \mathrm{d}U &= T\,\mathrm{d}S - p\,\mathrm{d}V, & \mathrm{d}H &= T\,\mathrm{d}S + V\,\mathrm{d}p, \\ \mathrm{d}A &= -S\,\mathrm{d}T - p\,\mathrm{d}V, & \mathrm{d}G &= -S\,\mathrm{d}T + V\,\mathrm{d}p. \end{aligned} $$ {#eq:gib-fundamental}
Mỗi phương trình là một **phương trình cơ bản**. Nó chứa cùng một hiểu biết như ba phương trình còn lại.
:::

::: lean law:gib-fundamental
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra điều mà @fig:gib-curve-from-tangents cho thấy, ở thể tích không đổi. Hãy lấy một đường cong $U(S)$ cong lên, ở mỗi điểm có một độ dốc $T$. Bỏ đường cong đi và chỉ giữ các con số $A(T) = U - TS$, mỗi độ dốc ấy một số. Khi đó từ các con số ấy, ta được lại cả đường cong $U(S)$: tại mỗi $S$, nó là giá trị lớn nhất của $A(T) + TS$. Lean không kiểm tra bốn phương trình. Phương trình thứ nhất là vật lí, còn ba phương trình kia suy ra từ nó bằng quy tắc cho độ biến thiên của một tích.
:::

Mỗi năng lượng có hai biến của riêng nó, đó là các biến đứng sau chữ $\mathrm{d}$. @fig:gib-four-energies liệt kê chúng. Cặp biến này cho bạn biết hai điều: bạn phải giữ cái gì, và khi bạn giữ như thế thì năng lượng nào quyết định. Giữ $T$ và $p$ thì $G$ giảm đến giá trị thấp nhất của nó. Giữ $T$ và $V$ thì đó là $A$. Trong một bình giữ nhiệt đậy kín và cứng, $U$ và $V$ được giữ, và ở đó entropy quyết định, bằng cách tăng lên.

::: figure fig:gib-four-energies {fig=p3-06-four-energies width=1}
Bốn năng lượng, hai biến riêng của mỗi năng lượng, và trường hợp dùng đến nó.
:::

@fig:gib-which-energy đặt câu hỏi ấy cho bốn chiếc bình. Không bao giờ bạn chọn một năng lượng chỉ vì thích chữ cái của nó. Chiếc bình đã chọn thay bạn rồi.

::: figure fig:gib-which-energy {fig=p3-06-which-energy width=1 interactive=which-energy}
Thành bình chọn năng lượng. Chỉ cần hai câu hỏi: nhiệt có đi qua không, và thành bình có nhường không?
:::

## Độ dốc là dụng cụ đo {#sec:gib-slopes}

Hãy đọc @eq:gib-fundamental như một vi phân toàn phần (@eq:var-total). Cái đứng trước một chữ $\mathrm{d}$ là độ dốc của năng lượng theo biến ấy khi giữ nguyên biến kia.

::: law law:gib-slopes (Quy tắc độ dốc) {lean="none: đọc các độ dốc từ các phương trình cơ bản"}
$$ \left(\frac{\partial G}{\partial T}\right)_p = -S, \qquad \left(\frac{\partial G}{\partial p}\right)_T = V, \qquad \left(\frac{\partial A}{\partial T}\right)_V = -S, \qquad \left(\frac{\partial A}{\partial V}\right)_T = -p. $$ {#eq:gib-slopes}
:::

Vậy ai biết $G$ ở mọi nhiệt độ và áp suất thì cũng biết entropy, biết thể tích, và cùng với chúng là enthalpy $G + TS$ và cả năng lượng nữa. @fig:gib-slopes-as-instruments có bảng kê. Vì thế mà rất nhiều bảng in $G$: phần còn lại chỉ là chuyện độ dốc.

::: figure fig:gib-slopes-as-instruments {fig=p3-06-slopes-as-instruments width=1}
Một độ dốc nói gì. Mỗi hàng ghi một năng lượng, cái núm được vặn, cái núm được giữ, và đại lượng thu được.
:::

Willard Gibbs biết một phương trình như thế đáng giá bao nhiêu. Năm 1876 ông viết rằng chỉ một phương trình loại này đã cho "mọi tính chất nhiệt, cơ học và hoá học" của một vật, miễn là hình dạng của vật không quan trọng [@gibbs1906, p. 86].

::: check chk:gib-tangents
1. Ở @fig:gib-check-foot-of-the-tangent có một tiếp tuyến vẽ tại một điểm của đường cong $U(S)$. Hãy đọc nhiệt độ và $A$.
2. Trong hình ấy, bình nào nóng hơn trong hai bình?
3. Một chất khí nằm kín trong một bình thép cứng đặt trong bể. Năng lượng nào giảm, và khi khí đã đến đích thì đại lượng nào thôi thay đổi?
4. Đường cong của $G$ theo $p$ có độ dốc $V$. Có khi nào đường cong này đi xuống không?
:::

::: figure fig:gib-check-foot-of-the-tangent {fig=p3-06-check-foot-of-the-tangent width=0.85}
Hai điểm trên một đường cong $U(S)$ và một tiếp tuyến, cho câu tự kiểm tra ở trên.
:::
