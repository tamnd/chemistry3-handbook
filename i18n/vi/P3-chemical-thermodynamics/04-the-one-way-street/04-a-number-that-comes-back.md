---
title: Một con số quay về chỗ cũ
source: content/P3-chemical-thermodynamics/04-the-one-way-street/04-a-number-that-comes-back.md
source_hash: fccbc08a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái tổng khép kín {#sec:one-round-trip}

Chu trình tốt nhất nhận 2882 J từ nguồn nóng và cho nguồn lạnh 1729 J. Hai lượng nhiệt không triệt tiêu nhau, vì một phần đã thành công. Nhưng hãy nhìn lại @eq:one-heat-ratio. Chuyển các lượng nhiệt sang một vế và các nhiệt độ sang vế kia, nó nói

$$ \frac{q_\mathrm{h}}{T_\mathrm{h}} + \frac{q_\mathrm{c}}{T_\mathrm{c}} = 0. $$ {#eq:one-sum-zero}

Bằng số, $2882/500 = 5{,}76$ và $1729/300 = 5{,}76$. Lấy nhiệt chia cho nhiệt độ ở chỗ nó đi qua: phần đi vào ở kì 1 lại đi ra ở kì 3, và không có gì ở lại. Bảng nằm ở @fig:one-sum-of-q-over-t.

Bạn đã biết kiểu cư xử này. Thể tích làm thế, áp suất làm thế, năng lượng làm thế: đi một vòng rồi trở về thì tất cả lại như cũ, vì chúng thuộc về trạng thái chứ không thuộc về đường đi. Nếu tổng của $q/T$ bằng không trên *mọi* chu trình thuận nghịch, thì đằng sau nó có một hàm trạng thái.

::: figure fig:one-sum-of-q-over-t {fig=p3-04-sum-of-q-over-t width=1}
Bốn kì trong ba cột. Tổng các lượng nhiệt không bằng không, tổng các công cũng không. Tổng của nhiệt chia cho nhiệt độ thì bằng không.
:::

::: derivation der:one-entropy-is-a-state-function (Có một hàm S) {lean="none: nó dựa trên định luật thứ hai; bước cuối là phép thử của vi phân toàn phần"}
**Chu trình nào cũng là nhiều chu trình Carnot nhỏ.** Vẽ một chu trình thuận nghịch của một chất nào đó trên mặt phẳng $p$ và $V$, rồi phủ lên nó một tấm lưới gồm các đường đẳng nhiệt và các đường đoạn nhiệt, như ở @fig:one-round-trip-in-squares. Mỗi mắt lưới là một chu trình Carnot nhỏ, và @eq:one-sum-zero đúng cho nó, dù đó là chất gì (@sec:one-no-better).

**Phần bên trong triệt tiêu.** Cộng các tổng của mọi mắt lưới. Mỗi đoạn ở bên trong được đi hai lần, một lần do mắt lưới bên trái và một lần do mắt lưới bên phải, theo hai chiều ngược nhau. Nhiệt trên đó triệt tiêu. Chỉ còn lại đường viền. Nó là một đường gồm những bậc thang nhỏ. Trên mặt phẳng này, diện tích là công, và khi lưới mau dần thì các diện tích nằm giữa bậc thang và chu trình tiến về không. Cùng với chúng, chênh lệch về công cũng tiến về không, rồi chênh lệch về nhiệt cũng thế, vì ở những chỗ hai đường gặp nhau thì năng lượng như nhau. Vậy chu trình trơn có cùng tổng với các bậc thang, và với mỗi chu trình thuận nghịch
$$ \oint \frac{\mathrm{d}q_\mathrm{rev}}{T} = 0. $$ {#eq:one-loop}
Vòng tròn trên dấu tích phân nghĩa là "đi hết một vòng", còn chỉ số rev nói rằng đường đi là thuận nghịch.

**Hai đường, một con số.** Đi từ trạng thái 1 đến trạng thái 2 theo một đường thuận nghịch, rồi trở về theo một đường khác. Cả chuyến cho không, nên hai đường cho cùng một con số giữa 1 và 2. Con số ấy là độ biến thiên của một hàm trạng thái:
$$ \Delta S = \int_1^2 \frac{\mathrm{d}q_\mathrm{rev}}{T}, \qquad \mathrm{d}S = \frac{\mathrm{d}q_\mathrm{rev}}{T}. $$ {#eq:one-entropy}
:::

$S$ này chính là entropy mà bạn đã biết. Ở tập P2, phép đếm số cách cho $\Delta S = q/T$ với một chút nhiệt, còn ở đây hai câu nói về máy móc cho cùng công thức ấy. Clausius tìm ra nó trên con đường của những chiếc máy, và đặt tên cho nó năm 1865 [@clausius1867, p. 357]. Phép đếm đến sau, và @sec:one-double-the-room cho hai con đường gặp nhau.

::: figure fig:one-round-trip-in-squares {fig=p3-04-round-trip-in-squares width=1}
Một chuyến đi vòng trên tấm lưới gồm các đường đẳng nhiệt và đoạn nhiệt. Đường trơn là chu trình, còn đường gấp khúc là viền của các mắt lưới, tức là bậc thang. Mỗi mắt lưới là một chu trình Carnot nhỏ. Trên mỗi đoạn ở bên trong, hai mắt lưới cạnh nhau đi ngược chiều nhau và triệt tiêu. Đường viền thì còn lại.
:::

Còn một cách thứ hai để thấy điều này, và nó chỉ dài ba dòng. Với khí lí tưởng, một bước thuận nghịch nhỏ nhận $\mathrm{d}q = C_V\,\mathrm{d}T + p\,\mathrm{d}V$. Tập F1 có một phép thử cho những bước nhỏ như thế (@eq:var-exact-test), và $\mathrm{d}q$ không qua được. Bây giờ hãy chia cho $T$ và thay $p = nRT/V$:

$$ \frac{\mathrm{d}q_\mathrm{rev}}{T} = \frac{C_V}{T}\,\mathrm{d}T + \frac{nR}{V}\,\mathrm{d}V. $$ {#eq:one-gas-step}

Thừa số thứ nhất không có $V$, thừa số thứ hai không có $T$, nên cả hai độ dốc của phép thử đều bằng không, và nó qua được. Phép chia cho $T$ đã biến một thứ của đường đi thành một thứ của trạng thái. Khi $C_V$ không đổi, bạn cộng được các bước ngay:

$$ \Delta S = C_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1}. $$ {#eq:one-gas-entropy}

Ở áp suất không đổi, toàn bộ nhiệt là $C_p\,\mathrm{d}T$, với chất khí, với nước và với thép. Khi ấy

$$ \Delta S = C_p\ln\frac{T_2}{T_1}. $$ {#eq:one-warm-entropy}

## Hơi nước có biết điều này không? {#sec:one-steam}

Khí lí tưởng là một nhân chứng dễ dãi, vì phần dẫn ra của ta bắt đầu từ nó. Hãy lấy một chất không lí tưởng, và lấy hai đường. Một mol hơi nước bắt đầu ở 140 °C và 1 bar, kết thúc ở 200 °C và 2 bar. Nó có thể nóng lên trước rồi mới bị nén, hoặc bị nén trước rồi mới nóng lên. @fig:one-steam-two-paths vẽ cả hai, và @fig:one-steam-in-numbers có các tổng của ví dụ. Các con số lấy từ bảng hơi nước của NIST [@nistfluid2026].

::: figure fig:one-steam-two-paths {fig=p3-04-steam-two-paths width=1}
Hai đường cho một mol hơi nước từ 140 °C và 1 bar đến 200 °C và 2 bar. Bên cạnh mỗi chặng là nhiệt của chặng ấy, và bên dưới là entropy của nó.
:::

::: example ex:one-steam-two-paths (Hai đường, hai lượng nhiệt, một entropy)
Ta chỉ lấy năng lượng và thể tích từ bảng, rồi tính nhiệt và $q/T$ từ chúng.

**Nóng lên trước.** Ở 1 bar, enthalpy đi từ 49,663 đến 51,802 kJ/mol, nên hơi nước nhận 2139 J. Trong ba bước 20 K, mỗi bước chia cho nhiệt độ ở giữa bước:
$$ \frac{715}{\qty{423.15}{}}+\frac{712}{\qty{443.15}{}}+\frac{712}{\qty{463.15}{}} = \qty{1.690}{}+\qty{1.607}{}+\qty{1.537}{} = \qty{4.834}{J/K}. $$
Sau đó áp suất tăng ở 200 °C. Diện tích dưới đường cong của $p$ theo $V$ là công, và mười một thể tích của bảng cho $w = \qty{2730}{J}$. Năng lượng giảm 64 J. Vậy $q = -64 - 2730 = \qty{-2794}{J}$, và với 473,15 K thì được $-5{,}905$ J/K. Tổng là $4{,}834 - 5{,}905 = \qty{-1.07}{J/K}$.

**Nén trước.** Ở 140 °C, công là 2384 J và năng lượng giảm 118 J, nên $q = \qty{-2502}{J}$. Chia cho 413,15 K thì được $-6{,}056$ J/K. Sau đó hơi nước nóng lên ở 2 bar và nhận 2205 J, từng bước là $744/423{,}15 + 734/443{,}15 + 727/463{,}15 = \qty{4.984}{J/K}$. Tổng là $4{,}984 - 6{,}056 = \qty{-1.07}{J/K}$.

**So sánh.** Nhiệt là $2139 - 2794 = \qty{-655}{J}$ trên đường này và $2205 - 2502 = \qty{-297}{J}$ trên đường kia. Chúng hơn kém nhau quá hai lần. Entropy thì như nhau.
:::

Phép thử này cho thấy điều gì? Bảng được làm ra từ một phương trình khớp với các phép đo của nhiều phòng thí nghiệm. Những người lập phương trình ấy biết định luật thứ hai, nên bảng tuân theo nó, và phải như thế. Phép thử đối với thiên nhiên nằm sâu hơn: một phương trình tuân theo định luật khớp được với những thể tích và những lượng nhiệt đo bằng nhiều cách khác nhau, ở nhiều nơi khác nhau. Trong bài thực hành với số liệu, bạn sẽ tự làm phép thử này bằng những bước của mình.

::: figure fig:one-steam-in-numbers {fig=p3-04-steam-in-numbers width=1}
Ví dụ dưới dạng sổ. Dòng cuối là entropy mà chính bảng hơi nước in ra, 135,26 trừ 136,33 J/(mol K).
:::

## Nhiệt là một diện tích {#sec:one-ts-area}

Viết ngược @eq:one-entropy lại, ta được $\mathrm{d}q_\mathrm{rev} = T\,\mathrm{d}S$. Vậy trên mặt phẳng có $T$ hướng lên và $S$ hướng sang phải, nhiệt của một đường thuận nghịch là diện tích dưới nó, cũng như công là diện tích trên mặt phẳng $p$ và $V$. @fig:one-ts-area-is-heat vẽ lại chu trình tốt nhất. Diện tích dưới kì 1 là nhiệt từ nguồn nóng, diện tích dưới kì 3 là nhiệt sang nguồn lạnh, và hình chữ nhật ở giữa là công. Bạn đọc hiệu suất từ hai chiều cao: $(T_\mathrm{h}-T_\mathrm{c})/T_\mathrm{h}$. Đó là toàn bộ @eq:one-carnot, không cần logarit nào.

::: figure fig:one-ts-area-is-heat {fig=p3-04-ts-area-is-heat width=1}
Nhiệt là diện tích dưới một đường trên mặt phẳng $T$ và $S$. Nguồn nóng cho cả cột, 2882 J. Phần dưới, 1729 J, đi sang nguồn lạnh, còn phần trên là công.
:::

## Một sự việc nhanh cũng có entropy {#sec:one-fast-events}

@eq:one-entropy đòi một đường thuận nghịch, mà không sự việc có thật nào chạy trên đường như thế. Vậy công thức có vô dụng với sự việc có thật không? Không, vì $S$ thuộc về trạng thái. Hai đầu của một sự việc nhanh là hai trạng thái yên tĩnh, và hệ đã đi từ đầu này sang đầu kia ra sao thì không quan trọng. Vậy hãy lấy hai đầu, quên sự việc đi, và tính dọc theo một đường chậm do bạn chọn. @fig:one-where-to-measure làm điều này cho một chất khí tràn vào bình rỗng. Nhiệt của nó bằng không, nhưng $\Delta S$ của nó thì khác không, vì $q$ của đường *nhanh* không được phép đứng trong công thức.

::: figure fig:one-where-to-measure {fig=p3-04-where-to-measure width=1}
Cách tìm độ biến thiên entropy của một sự việc nhanh. Đường nhanh không cho con số nào. Đường chậm giữa cùng hai đầu thì cho.
:::

Trên một đường có thật, $q/T$ cho gì? Hãy lấy một nhà máy có thật, Sizewell B ở @fig:one-real-power-stations. Cứ 1000 J từ phía nóng ở 581 K thì 640 J đi sang phía lạnh ở 288 K:

$$ \frac{\qty{1000}{J}}{\qty{581}{K}} - \frac{\qty{640}{J}}{\qty{288}{K}} = \qty{1.72}{J/K}-\qty{2.22}{J/K} = \qty{-0.50}{J/K}. $$

Tổng của một chu trình có thật thì nhỏ hơn không. Điều này đúng cho tất cả, vì một động cơ có tổng lớn hơn không sẽ thắng chu trình tốt nhất. Nó cũng đúng cho một chu trình có nhiều hơn hai nguồn. Có thể dùng những chu trình tốt nhất cỡ nhỏ, lấy nhiệt từ một kho chung để nuôi từng nguồn ấy, và nếu tổng lớn hơn không thì cả hệ thống sẽ làm ra công từ nhiệt của một nguồn duy nhất.

Bây giờ hãy đi từ trạng thái 1 đến trạng thái 2 trên đường có thật, và trở về trên một đường chậm. Cả chuyến là một chu trình có thật, nên tổng của nó không lớn hơn không. Đường chậm trở về cho $-\Delta S$. Vậy tổng của $q/T$ trên đường có thật, trừ đi $\Delta S$, không lớn hơn không. Nói cách khác, với nhiệt độ của nguồn, tổng của $q/T$ trên một đường có thật *nhỏ hơn* $\Delta S$, và chỉ trên đường chậm nhất hai bên mới bằng nhau. Bằng lời, một hệ được thêm ít nhất là bằng phần entropy đã đi vào cùng với nhiệt. Đó là bất đẳng thức Clausius. Phần còn lại được sinh ra trên đường đi, ở bên trong, do ma sát, do những cú nhảy, do nhiệt đi qua một khoảng chênh.

::: law law:one-second-law (Định luật thứ hai với một con số) {lean="none: một định luật của thiên nhiên"}
Có một hàm trạng thái $S$ với $\mathrm{d}S = \mathrm{d}q_\mathrm{rev}/T$. Với mọi biến đổi của một hệ nhận nhiệt $\mathrm{d}q$ từ một bể ở nhiệt độ $T$,
$$ \mathrm{d}S \ge \frac{\mathrm{d}q}{T}. $$ {#eq:one-clausius}
Dấu bằng chỉ đúng với đường thuận nghịch. Trong một hệ cô lập, không có nhiệt đi vào, nên $S$ không bao giờ giảm.
:::

Câu cuối là câu nổi tiếng nhất, và nó gồm cả câu của Clausius lẫn câu của Kelvin. Nhiệt $q$ đi từ lạnh sang ấm mà không làm gì khác sẽ thay đổi tổng một lượng $q/T_\mathrm{h} - q/T_\mathrm{c}$, nhỏ hơn không. Nhiệt từ một nguồn thành công mà không làm gì khác sẽ thay đổi tổng một lượng $-q/T$, lại nhỏ hơn không. Cả hai đều bị loại.

::: check chk:one-steam
1. Một chu trình không thuận nghịch. Sau chu trình ấy, entropy của *chất khí* đã thay đổi bao nhiêu?
2. Ở @fig:one-check-two-paths, một chất khí đi từ A đến B theo hai đường. Trên đường nào nó nhận nhiều nhiệt hơn? Trên đường nào entropy của nó thay đổi nhiều hơn?
3. Một chất khí tràn vào một bình rỗng có thành không cho nhiệt đi qua. Lập luận "$q = 0$, vậy $\Delta S = 0$" sai ở chỗ nào?
4. Một lít nước, 4180 J/K, được làm ấm từ 20 °C lên 30 °C. $\Delta S$ của nó là bao nhiêu?
:::

::: figure fig:one-check-two-paths {fig=p3-04-check-two-paths width=0.85}
Hai đường thuận nghịch giữa cùng hai trạng thái trên mặt phẳng $T$ và $S$, dùng cho phần kiểm tra ở trên.
:::
