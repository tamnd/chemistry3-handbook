---
title: Những đỉnh chung và một hốc lớn
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/01-corners-and-one-big-hole.md
source_hash: 54801339
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã biết một tinh thể chỉ gồm bộ khung và không có gì khác. Trong rhenium trioxide (reni trioxit), $\ce{ReO3}$, mỗi ion rhenium có sáu ion oxide quanh nó, và mỗi ion oxide thuộc về hai hình bát diện (@sec:hol-count-shares). Chúng chỉ có chung đỉnh. Hãy bước vào trong.

## Một bộ khung có những căn phòng {#sec:pvk-frame}

Tám hình bát diện đứng ở các đỉnh của một khối lập phương (@fig:pvk-corners-only). Cạnh của khối là 373,4 pm [@cod1010031]. Ở chính giữa mỗi cạnh có một ion oxide, đúng nửa đường giữa hai ion rhenium. Vậy khoảng cách từ rhenium đến oxygen (oxi) là 186,7 pm.

::: figure fig:pvk-corners-only {fig=m2-13-corners-only width=1}
Rhenium trioxide. Bên trái: tám hình bát diện quanh một ô mạng. Bên phải: vẫn hình ấy, bỏ đi phần phía trước để bạn nhìn vào được căn phòng giữa chúng. Vòng nét đứt đánh dấu điểm chính giữa.
:::

Còn ở chính giữa khối lập phương? Không có gì. Ở đó có một căn phòng, và nó rộng. Tường của nó là mười hai ion oxide trên mười hai cạnh, tất cả cách đều.

::: example ex:pvk-room (Căn phòng rộng bao nhiêu?)
*Câu hỏi.* Ion lớn nhất vừa với điểm chính giữa của khối lập phương ReO₃ có bán kính bao nhiêu?

*Khoảng cách.* Nhìn từ chính giữa khối, điểm giữa một cạnh nằm lệch sang bên $\frac12a$ và lên trên $\frac12a$:
$$ \sqrt{\left(\tfrac12a\right)^2+\left(\tfrac12a\right)^2} = \frac{a}{\sqrt2} = \frac{\qty{373.4}{pm}}{\qty{1.4142}{}} = \qty{264.0}{pm} . $$

*Căn phòng.* Một ion oxide chiếm 140 pm trong đó. Vậy còn lại $264{,}0-140 = 124$ pm.

*So sánh.* Vị khách trong hốc lớn của một chồng ion oxide chỉ có $0{,}414\cdot140 = 58$ pm. Căn phòng này rộng hơn gấp đôi.
:::

Một bộ khung rỗng là chuyện hiếm. Phần lớn các chất rắn sẽ không để trống một căn phòng rộng như thế. Hãy đặt một ion vào!

## Ion lớn dọn vào {#sec:pvk-moves-in}

Ion nào? Nó phải lớn, và nó mang theo điện tích. Vậy một thứ khác phải nhường. Trong ReO₃, rhenium có điện tích +6, và ba ion oxide cân bằng nó. Nếu vị khách mang +2 thì ion trong hình bát diện chỉ được có +4. Titanium có điện tích này, còn strontium thì lớn và có +2:

$$ 2+4+3\cdot(-2) = 0 . $$

Đó là strontium titanate, $\ce{SrTiO3}$. Khối lập phương của nó có cạnh 390,53 pm [@cod9006864]. Ion strontium có mười hai ion oxide ở $390{,}53/\sqrt2 = 276{,}1$ pm (@fig:pvk-twelve-around-one), và titanium có sáu ion oxide ở 195,3 pm.

::: definition def:pvk-perovskite (Cấu trúc perovskite) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chất rắn ABX₃ có **cấu trúc perovskite** nếu các ion B ngồi trong những hình bát diện X có chung mọi đỉnh, mỗi đỉnh chung với một hàng xóm, và các ion A ngồi trong những căn phòng rộng giữa tám hình bát diện. Ở dạng *lí tưởng*, ô mạng là khối lập phương, A có mười hai hàng xóm cách đều, và mỗi chỗ nối B-X-B đều thẳng.
:::

Hãy đọc lại định nghĩa một lần nữa. Nó không đòi khối lập phương. Nó đòi *bộ khung*. Lát nữa bạn sẽ cần điều này.

::: figure fig:pvk-twelve-around-one {fig=m2-13-twelve-around-one width=1}
Quanh một ion strontium: bốn ion oxide ở trên, bốn ở tầng giữa và bốn ở dưới. Cùng với các ion strontium, chúng tạo thành một chồng lập phương.
:::

Mười hai hàng xóm: bạn gặp con số này ở đâu rồi? Trong một chồng bóng bằng nhau (@sec:ccp-cube-in-stack). Strontium và oxide cùng nhau tạo thành đúng một chồng như thế. Cứ bốn quả bóng thì một quả là ion strontium, và nó đứng sao cho không bao giờ chạm vào một ion strontium khác. Titanium ngồi trong các hốc lớn của chồng, nhưng chỉ trong những hốc có *sáu ion oxide* xung quanh. Một hốc có ion strontium trên tường sẽ đưa hai ion dương lại gần nhau.

Hãy đếm bằng các quy tắc của Chương 4. Một A và ba X là bốn quả bóng, và bốn quả bóng có bốn hốc lớn. Một hốc trong số đó được lấp. Vậy perovskite là một chồng lập phương AX₃ có một phần tư số hốc lớn chứa B.

## Hai cách vẽ {#sec:pvk-two-ways}

Mở hai cuốn sách ra, bạn có thể gặp hai hình trông không giống nhau (@fig:pvk-two-ways-to-draw-it). Trong một hình, ion lớn ở chính giữa khối lập phương, và các ion oxide nằm trên các cạnh. Trong hình kia, các ion lớn ở các đỉnh, các ion oxide ở các mặt và ion nhỏ ở chính giữa.

::: figure fig:pvk-two-ways-to-draw-it {fig=m2-13-two-ways-to-draw-it width=1 interactive=two-ways-to-draw-it}
Một tinh thể, hai ô mạng. Bên trái: B ở các đỉnh. Bên phải: A ở các đỉnh. Bước đi giữa hai hình là nửa ô mạng dọc theo cả ba cạnh.
:::

Có hình nào sai không? Không. Ô mạng là cái hộp mà ta đặt lên tinh thể, và ta đặt nó ở đâu cũng được (@def:cub-unit-cell). Đẩy cái hộp đi nửa cạnh theo cả ba hướng thì hình thứ nhất thành hình thứ hai. Không nguyên tử nào di chuyển.

Mỗi hình hợp với một loại câu hỏi. Hình thứ nhất cho thấy bộ khung gồm những hình bát diện. Hình thứ hai cho thấy chính hình bát diện, với ion nhỏ ở giữa. Khi nói về sự nghiêng ta lấy hình thứ nhất, và khi nói về sự dịch chỗ ta lấy hình thứ hai.

::: example ex:pvk-count (Công thức và khối lượng riêng từ cả hai ô mạng)
*B ở các đỉnh.* B: $8\cdot\frac18 = 1$. X: trên 12 cạnh, $12\cdot\frac14 = 3$. A: 1.

*A ở các đỉnh.* A: $8\cdot\frac18 = 1$. X: ở 6 mặt, $6\cdot\frac12 = 3$. B: 1.

*Khối lượng riêng.* Một đơn vị công thức SrTiO₃ có 183,48 g/mol, và khối lập phương có $(\qty{390.53}{pm})^3 = \qty{5.956e-23}{cm^3}$. Vậy
$$ \rho = \frac{\qty{183.48}{g/mol}}{\qty{6.022e23}{mol^{-1}}\cdot\qty{5.956e-23}{cm^3}} = \qty{5.12}{g/cm^3} . $$

*Kết quả nói gì.* Ô mạng chứa một đơn vị công thức là ô nhỏ nhất có thể có. Nếu một perovskite có ô mạng chứa hai, bốn hay nhiều đơn vị hơn, thì trong nó có gì đó đã mất sự lặp lại đơn giản. Hãy nhớ điều này cho mục sau.
:::

::: figure fig:pvk-check-count-the-cell {fig=m2-13-check-count-the-cell width=1}
Dành cho phần tự kiểm tra: một ô mạng có ba loại ion. Các số chỉ ba loại chỗ.
:::

::: check chk:corners-and-one-big-hole
1. Trong @fig:pvk-check-count-the-cell, các chỗ 1, 2 và 3 chứa ba nguyên tố. Mỗi nguyên tố có bao nhiêu ion thuộc về ô mạng? Đâu là A, đâu là B và đâu là X?
2. Lấy hết các ion A ra khỏi một perovskite. Còn lại cấu trúc nào, và B phải có điện tích bao nhiêu nếu X là oxide?
3. Vì sao B không bao giờ ngồi trong một hốc của chồng có ion A trên tường?
:::
