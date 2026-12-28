---
title: Quả cầu, cây gậy và những phân tử méo
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/04-balls-sticks-and-crooked-ones.md
source_hash: bbac180f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cây gậy chỉ quay theo một kiểu: đầu này đuổi đầu kia. Phần lớn phân tử không phải là cây gậy. Hãy lấy một phân tử trong tưởng tượng, đẩy nó một cái, và nó có thể lăn, lộn nhào hay xoay tít như con quay. Khi ấy chiếc lược của nó trông ra sao?

## Ba trục, ba con số {#sec:rgd-three-axes}

Vật nào cũng có ba trục đặc biệt đi qua khối tâm, vuông góc với nhau. Quay quanh một trục thì dễ nhất, và quay quanh một trục khác thì khó nhất. Vì vậy một phân tử có ba moment quán tính, và theo @eq:rgd-constant là ba hằng số, $\tilde A$, $\tilde B$ và $\tilde C$, từ lớn nhất đến nhỏ nhất. Điều duy nhất đáng kể là có mấy hằng số bằng nhau (@fig:rgd-four-shapes).

- **Một phân tử thẳng**, như $\ce{CO2}$: hai moment bằng nhau, và quanh trục dọc thì gần như không có gì để quay.
- **Một con quay**, như $\ce{NH3}$: hai moment bằng nhau, moment thứ ba thì khác.
- **Một quả cầu**, như $\ce{CH4}$: cả ba bằng nhau.
- **Một phân tử méo**, như $\ce{H2O}$: cả ba khác nhau.

::: figure fig:rgd-four-shapes {fig=p5-03-four-shapes width=1 interactive=four-shapes}
Carbon dioxide, ammonia, methane và nước cùng ba trục của chúng. Các trục bằng nhau có cùng kiểu nét. Các phân tử được vẽ theo hình dạng đo được.
:::

(Ammonia là chất khí làm bỏng mắt và phổi, còn methane thì cháy và có thể nổ khi trộn với không khí. Ở đây chúng ta cũng chỉ cần các con số.)

::: definition def:rgd-symmetric-top (Con quay đối xứng) {lean="none: một định nghĩa"}
**Con quay đối xứng** là một phân tử có hai moment quán tính bằng nhau và moment thứ ba khác hai moment kia, nhưng không bằng 0.
:::

Một phân tử không thẳng mà có trục bậc ba hoặc bậc cao hơn thì luôn là một con quay như thế hoặc một quả cầu. Nhìn hình dạng là bạn biết, không cần con số nào.

::: definition def:rgd-asymmetric-top (Con quay bất đối xứng) {lean="none: một định nghĩa"}
**Con quay bất đối xứng** là một phân tử có ba moment quán tính khác nhau.
:::

## Con quay có hai con số {#sec:rgd-top}

Năng lượng của một vật đang quay gồm ba phần, mỗi trục một phần: $L_a^2/2I_a + L_b^2/2I_b + L_c^2/2I_c$. Với một con quay, chỉ cần hai dòng là sắp xếp xong.

::: derivation der:rgd-top-levels (Các mức của một con quay đối xứng)
Gọi trục đặc biệt là $c$, còn hai trục kia có moment $I_b$. Khi ấy
$$ E = \frac{L_a^2 + L_b^2}{2I_b} + \frac{L_c^2}{2I_c} = \frac{L^2 - L_c^2}{2I_b} + \frac{L_c^2}{2I_c}. $$
Độ dài của moment động lượng thì chúng ta đã biết từ Q1, $L^2 = \hbar^2J(J+1)$. Phần của nó dọc theo trục của *phân tử* cũng phải là một số nguyên gói, vì sóng phải khép kín sau một vòng quanh trục này. Chúng ta gọi số ấy là $K$, vậy $L_c = K\hbar$. Phần không thể dài hơn toàn thể, nên $K$ chạy từ $-J$ đến $J$. Chia cho $hc$:
$$ \tilde F(J,K) = \tilde B\,J(J+1) + (\tilde C - \tilde B)\,K^2 . $$ {#eq:rgd-top}
:::

Vậy $J$ nói phân tử quay nhiều đến đâu, còn $K$ nói bao nhiêu phần trong đó là quay quanh trục của chính nó. Với $K$ = 0, con quay lộn nhào đầu này đuổi đầu kia. Với $K = J$, nó gần như xoay quanh trục của mình. $K$ cộng và $K$ trừ là hai chiều xoay, và chúng có cùng năng lượng.

Với ammonia, $\tilde B$ = 9,947 và $\tilde C$ = 6,228 cm⁻¹ [@jplcatalog2026]. Ammonia là một con quay dẹt, có ba nguyên tử hydrogen nằm xa trục. Vì vậy xoay nó khó hơn lộn nhào nó, $\tilde C$ nhỏ hơn $\tilde B$, và một mức có $K$ lớn thì nằm thấp hơn (@fig:rgd-ammonia-levels). Với một con quay dài như $\ce{CH3Cl}$ thì ngược lại.

::: figure fig:rgd-ammonia-levels {fig=p5-03-top-with-two-numbers width=1}
Các mức của ammonia đến $J$ = 3, mỗi $K$ một cột. Các mũi tên là các vạch: chúng đi lên trong một cột và không bao giờ sang cột khác. Mọi mũi tên có cùng $J$ thì dài bằng nhau. Tính bằng @eq:rgd-top cho một phân tử cứng. Ở đây bỏ qua sự tách nhỏ do phân tử lộn ngược như cái ô.
:::

Ánh sáng nhìn thấy gì? Lưỡng cực của ammonia nằm *trên* trục. Hãy xoay phân tử quanh trục này, và lưỡng cực không nhúc nhích. Ánh sáng không có chỗ bám, nên nó không đổi được $K$. Nó đổi được $J$ một đơn vị. Đưa điều này vào @eq:rgd-top, và phần có $K$ biến mất:
$$ \tilde\nu = 2\tilde B\,(J+1). $$
Đó lại là chiếc lược của một cây gậy. Con số thứ hai $\tilde C$ hoàn toàn không lộ ra. Đây là một lời cảnh báo: *một chiếc lược sạch sẽ không chứng minh được rằng phân tử thẳng.*

Hãy nhìn các răng thật bằng một dụng cụ sắc nét hơn, và răng nào cũng bị tách ra. Có hai lí do. Một con quay xoay nhanh quanh trục của nó bị kéo dãn khác với một con quay lộn nhào, nên các vạch có $K$ khác nhau tách xa nhau một chút. Và ammonia làm một việc lạ: hình chóp của nó có thể lộn ngược, như cái ô gặp gió. Điều này biến mỗi mức thành hai mức. Răng thứ hai của ammonia không phải là một vạch ở 39,8 cm⁻¹ mà là một nhóm có các thành viên ở 38,98; 40,52 và 40,54 [@jplcatalog2026].

Bản thân bước nhảy giữa hai mức của cái ô ấy cũng là một vạch vô tuyến, gần bước sóng 1,2 cm. Cả ngành này bắt đầu từ vạch ấy. Năm 1934, Claud Cleeton và Neal Williams cho những sóng dài khoảng 1,1 cm đi qua ammonia, và đó là phổ vi ba đầu tiên của một phân tử [@wikipediarotspec2026].

## Quả cầu thì im lặng {#sec:rgd-ball}

Đối với chuyển động quay, methane là một quả cầu. Bốn nguyên tử hydrogen của nó đứng đều đến mức lưỡng cực của bốn liên kết cộng lại thành không có gì. Khi nó quay, không có điện tích nào đung đưa. Một sóng vô tuyến chạy qua, và không có gì xảy ra (@fig:rgd-ball-is-silent). Nó quay hăng hái như các phân tử bên cạnh, nhưng nó không kể ra.

::: figure fig:rgd-ball-is-silent {fig=p5-03-ball-is-silent width=1}
Vì sao carbon monoxide lên tiếng còn methane im lặng. Ở trên, một lưỡng cực đang quay: nhìn từ bên cạnh, đầu cộng của nó lên rồi xuống. Ở dưới, methane (carbon màu xám, hydrogen màu trắng): sau một phần của vòng quay, hình các điện tích đã khác, nhưng không đầu nào dương hơn đầu nào.
:::

$\ce{CO2}$, $\ce{N2}$ và $\ce{H2}$ cũng thế. Vì vậy hydrogen trong các đám mây lạnh rất khó nghe thấy, và vì vậy các kính thiên văn lắng nghe chút carbon monoxide nằm xen trong đó.

Đừng kết luận rằng những phân tử này không có phổ. Chúng cũng dao động, và các Chương 4 đến 7 sẽ tìm thấy chúng ở đó.

## Một rừng vạch {#sec:rgd-wood}

Nước là một phân tử méo. Ba hằng số của nó là 27,88; 14,52 và 9,28 cm⁻¹ [@jplwater2026]. Không trục nào đặc biệt, nên $K$ đã mất ý nghĩa. Một mức vẫn có số $J$ của nó và tách thành $2J + 1$ mức, nhưng không có công thức ngắn nào cho chỗ đứng của chúng. Phải viết một bảng nhỏ cho mỗi $J$ rồi tìm các trị riêng của nó.

Các vạch không có trật tự đơn giản nào. Từ 88 đến 278 cm⁻¹, mười hai vạch mạnh nhất trong danh mục là
$$ \qty{88.1}{}\;\; \qty{100.5}{}\;\; \qty{121.9}{}\;\; \qty{127.0}{}\;\; \qty{150.5}{}\;\; \qty{170.4}{}\;\; \qty{202.7}{}\;\; \qty{208.5}{}\;\; \qty{227.8}{}\;\; \qty{247.9}{}\;\; \qty{254.0}{}\;\; \qty{278.3}{} . $$
Hãy tìm một chiếc lược trong đó. Không có chiếc nào (@fig:rgd-four-combs). Vậy mà vạch nào cũng sắc nét, và máy tính tìm được cả ba hằng số từ một khu rừng như thế. Với $\tilde A$, $\tilde B$ và $\tilde C$, người ta biết nhiều hơn so với bất cứ chiếc lược nào: ba moment quán tính.

::: figure fig:rgd-four-combs {fig=p5-03-combs-of-four-shapes width=1}
Bốn hình dạng trông ra sao dưới sóng vô tuyến. Carbon monoxide có chiếc lược đều. Các răng của ammonia bị tách. Methane không có răng nào. Nước có một rừng vạch. Các vạch lấy từ danh mục [@jplco2026; @jplcatalog2026; @jplwater2026], và vạch mạnh nhất của mỗi chất khí có độ cao 1. Các độ mạnh là ở 300 K.
:::

## Kẻ lạ lùng: oxygen {#sec:rgd-oxygen}

Oxygen có hai nguyên tử giống nhau và không có lưỡng cực. Theo quy tắc thì nó phải im lặng. Nhưng sóng vô tuyến 60 GHz không đi xa được trong không khí, và chính oxygen lấy mất chúng. Các vệ tinh lợi dụng điều này: ở gần 60 GHz, chúng lắng nghe oxygen ở cao trên đầu chúng ta và biết được nhiệt độ ở đó [@wikipediaehf2026].

Quy tắc có sai không? Không. Quy tắc nói về mặt *điện* của ánh sáng. Một phân tử oxygen có hai electron với spin song song (P1, và lí do thì ở Q1), nên nó là một nam châm nhỏ. Ánh sáng cũng có mặt từ, và mặt ấy bám được vào nam châm này. Nam châm có thể nằm theo vài hướng khác nhau so với chuyển động quay của phân tử, với năng lượng hơi khác nhau. Những bước nhảy giữa chúng làm thành một nhóm vạch từ khoảng 54 đến 66 GHz và một vạch đứng riêng ở 118,75 GHz (@fig:rgd-oxygen) [@jplcatalog2026].

::: figure fig:rgd-oxygen {fig=p5-03-oxygen-is-the-exception width=1}
Các vạch từ của oxygen giữa 50 và 125 GHz. Vạch mạnh nhất có độ cao 1. Vị trí và độ mạnh lấy từ danh mục [@jplcatalog2026]. Vạch của một lưỡng cực điện sẽ mạnh hơn hàng nghìn lần.
:::

Trong tập này, quy tắc nào cũng có mấy chữ "chừng nào mà" ở bên trong. Nếu có một vạch đứng ở chỗ đáng lẽ không có vạch, hãy hỏi chữ nào của quy tắc đã không còn đúng. Các spin làm việc ấy ra sao là chuyện của P15.

::: check chk:rgd-shape-from-comb
@fig:rgd-check-shape cho thấy ba phổ, K, L và M. Có bốn phân tử: $\ce{HCN}$, $\ce{CH4}$, $\ce{H2O}$ và $\ce{NH3}$.

1. Phổ nào là của phân tử nào?
2. Phân tử nào không có phổ ở đây, và vì sao?
3. Một người bạn nói: "K là một chiếc lược đều, vậy phân tử phải thẳng." Bạn trả lời thế nào?
:::

::: figure fig:rgd-check-shape {fig=p5-03-check-shape-from-comb width=1}
Cho @chk:rgd-shape-from-comb. Ba phổ, và vạch mạnh nhất của mỗi phổ có độ cao 1. Hydrogen cyanide là một trong những chất độc ghê gớm nhất; ở đây nó chỉ là một hình vẽ. Các vạch lấy từ danh mục [@jplcatalog2026; @jplwater2026].
:::
