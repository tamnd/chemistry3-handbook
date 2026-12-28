---
title: Một cái thang tính bằng vôn
source: content/B2-metabolism-and-bioenergetics/04-electron-carriers/01-a-ladder-in-volts.md
source_hash: 3eaf5b4b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ai lấy của ai? {#sec:nad-who-takes}

Trộn hai chất với nhau. Một chất cho được electron, chất kia nhận được electron. Việc ấy có xảy ra không? Trong P7, bạn đã học cách hỏi một máy đo: dựng một pin từ hai chất ấy rồi đọc điện áp. Nhưng chẳng ai dựng một pin mới cho mỗi câu hỏi. Người ta cho mỗi cặp một con số, đo một lần so với hydrogen, rồi sau đó chỉ so các con số.

Một *cặp* là một chất ở hai dạng. Dạng có thêm electron là dạng đầy, dạng kia là dạng rỗng: NAD⁺ rỗng và NADH đầy, $\ce{O2}$ rỗng và $\ce{H2O}$ đầy. Con số của một cặp là thế của nó. Quy tắc rất ngắn:

*Electron tự đi từ cặp có con số thấp hơn sang cặp có con số cao hơn.*

Nhiều người vấp ở đây, vì mọi vật thường rơi từ cao xuống thấp. Lí do là một dấu có từ thời chưa ai biết đến electron. Electron mang điện tích âm, nên với electron, những chỗ cao là những chỗ âm. Chúng tôi vẽ thang đo sao cho bạn tin được mắt mình. Trong @fig:nad-ladder, các số âm ở trên cùng, và electron rơi xuống.

::: figure fig:nad-ladder {fig=b2-04-ladder width=1 interactive=pick-two-rungs}
Cái thang của tập này ở pH 7 và 25 °C, vẽ đúng tỉ lệ. Cạnh mỗi bậc là dạng rỗng và dạng đầy. Một electron rơi được từ một bậc xuống bất cứ bậc nào ở dưới. Số liệu: các nửa phản ứng trong bộ số liệu của chúng tôi [@wikipediahalfreactions2026; @sarewicz2021; @wikipediacytochromec2026].
:::

Ở trên cùng là một cặp mà hầu như không chất mang nào làm đầy được. Gần trên cùng là các chất mang của chương này, NADH và NADPH. Ở giữa là các nhiên liệu và những thứ chúng trở thành. Ở dưới cùng, thấp hơn hẳn mọi chất khác, là oxygen. Hãy nhìn khoảng trống phía trên nó. Không chất nào khác trong bảng đến gần được oxygen, và mọi sinh vật có hô hấp đều sống nhờ khoảng trống ấy.

::: remark rem:nad-small-stroke (Dấu phẩy nhỏ)
Các bảng dành cho nhà hoá học đúng với 1 mol/L H⁺, tức là với pH 0. Không tế bào nào sống ở đó. Vì vậy các nhà hoá sinh viết $E^{\circ\prime}$, có dấu phẩy, cho thế ở *pH 7*, còn mọi chất khác thì ở trạng thái chuẩn của chúng. Với nhiều cặp, sự khác nhau rất lớn. Chính hydrogen có 0 V ở pH 0 và −0,41 V ở pH 7, còn oxygen đi từ +1,23 V xuống +0,82 V. Cả hai cùng dời 0,41 V (@law:pou-water-lines). Đừng bao giờ lấy mỗi bảng một con số.
:::

## Một bước đáng giá bao nhiêu? {#sec:nad-worth-of-a-step}

Bây giờ hãy đi từ vôn sang năng lượng. Phép tính vẫn là phép tính với viên pin. Một điện tích rơi qua một điện áp, và năng lượng là tích của hai thứ. Với một mol phản ứng có $n$ electron đổi chủ, điện tích là $nF$.

::: law law:nad-volts-to-kilojoules (Từ vôn sang kilôjun) {evidence=lab:ent-one-cell-many-temperatures lean="none: một định luật của tự nhiên, nhắc lại từ Tập P7"}
Nếu $n$ electron đi từ một cặp có thế $E^{\circ\prime}_1$ sang một cặp có thế $E^{\circ\prime}_2$ thì phản ứng có
$$ \Delta G^{\circ\prime} = -nF\,\Delta E^{\circ\prime}, \qquad \Delta E^{\circ\prime} = E^{\circ\prime}_2 - E^{\circ\prime}_1 , $$ {#eq:nad-volts-to-kilojoules}
với $F$ = 96,485 kJ/(V mol). Trong phép trừ, bên nhận đứng trước, và ta trừ đi bên cho.
:::

Bạn đã biết định luật này từ P7 (@sec:ent-volts-to-joules), nơi một cái vôn kế đo được một năng lượng Gibbs. Đây là dạng ngắn để nhớ: *một electron, một vôn, khoảng 96 kJ/mol; hai electron, một vôn, khoảng 193 kJ/mol.* $\Delta E^{\circ\prime}$ dương cho $\Delta G^{\circ\prime}$ âm, nên khi ấy electron tự rơi.

::: figure fig:nad-volt-to-kilojoule {fig=b2-04-volt-to-kilojoule width=1}
Từ một bước tính bằng vôn sang kJ/mol, cho một electron và cho hai electron. Các dấu là ba bước của chương này.
:::

::: example ex:nad-top-to-bottom (Từ NADH đến oxygen trong một cú nhảy)
Hai electron đi từ NADH đến oxygen. Bước ấy đáng giá bao nhiêu, và bằng bao nhiêu ATP?

*Lời giải.* Bước này là $\Delta E^{\circ\prime} = 0{,}82 - (-0{,}32) = 1{,}14$ V. Vậy
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times \qty{1.14}{} = -220\ \mathrm{kJ/mol}. $$
Trong tế bào, một ATP có giá khoảng 50 kJ/mol (Chương 2). Bốn ATP tốn 200, và còn thừa 20.

*Kiểm tra.* Phản ứng là $\ce{NADH + H+ + 1/2 O2 -> NAD+ + H2O}$. Nửa phân tử $\ce{O2}$ nhận hai electron, nên số electron khớp. Và con số này là mức trần. Không cỗ máy nào lấy được tất cả, và Chương 11 sẽ tìm ra khoảng hai ATP rưỡi.
:::

Vậy câu trả lời cho câu hỏi ở đầu chương là "khoảng bốn, trong trường hợp tốt nhất". Bạn đã viết "một hoặc hai"? Có lẽ bạn nghĩ đến tế bào thật. Bạn đã viết "khoảng mười"? Hãy nhìn lại giá của một ATP.

Bây giờ bạn cũng thấy được *vì sao có nhiều bước*. Không phản ứng nào làm ra bốn ATP trong một nhát. Nếu hai electron rơi trong một cú nhảy, một cỗ máy làm ra một ATP sẽ bắt được 50 trong 220 kJ, và phần còn lại thành nhiệt. Như thế là một ngọn lửa. Một cầu thang có nhiều chiếu nghỉ thì cho bạn nhiều dịp để bắt lấy một ít.

::: example ex:nad-succinate (Một nhiên liệu khởi đầu thấp hơn)
Succinate trở thành fumarate và cho đi hai electron. Cú rơi của chúng đến oxygen đáng giá bao nhiêu? Và trên đường đi, succinate có làm đầy được NAD⁺ không?

*Lời giải.* Từ +0,03 V đến +0,82 V là 0,79 V, và
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times \qty{0.79}{} = -152\ \mathrm{kJ/mol}. $$
Đến NAD⁺, bước là $-0{,}32 - 0{,}03 = -0{,}35$ V. Như thế là +67,5 kJ/mol, một lần leo dốc.

*Kiểm tra.* Cú rơi từ NADH và cú rơi từ succinate hơn kém nhau $220 - 152 = 68$ kJ/mol, đúng bằng lần leo dốc ấy. Vậy succinate không làm đầy được NAD⁺. Nó cần một chất mang khác, đứng thấp hơn, và @sec:nad-flavin có chất mang ấy.
:::

::: pitfall pit:nad-volts-do-not-count (Vôn không đếm electron)
Một bước 0,57 V là 55 kJ/mol cho một electron, 110 cho hai và 220 cho bốn. Vôn thuộc về mỗi đơn vị điện tích, còn kilôjun thuộc về tất cả những gì cùng đi. Vì vậy câu hỏi đầu tiên luôn là: phương trình của tôi có bao nhiêu electron? Nhân đôi phương trình thì $\Delta G^{\circ\prime}$ gấp đôi, còn $\Delta E^{\circ\prime}$ giữ nguyên.
:::

## Những gì cái thang không nói {#sec:nad-not-said}

Cái thang là một tấm bản đồ độ cao, và bản đồ độ cao không nói cho bạn mọi điều.

**Nó không nói nhanh bao nhiêu.** Đường đứng cao hơn oxygen rất nhiều, vậy mà một túi đường nằm trong không khí của gian bếp suốt nhiều năm. Không có chất mang và enzyme thì không có lối đi.

**Nó không nói có bao nhiêu.** Các con số đúng khi dạng đầy và dạng rỗng nhiều như nhau. Trong tế bào, điều này gần như không bao giờ đúng. @sec:nad-real-potential sẽ dời các bậc thang.

**Nó không nói rằng một bậc tự mình đáng giá bao nhiêu.** "NADH có −0,32 V" là một độ cao so với mực nước biển. Chỉ có *đường đi xuống* mới sinh lợi, và nó cần có ai đó ở đầu dưới. Không có oxygen thì không có 220 kJ. Khi ấy bên nhận kế tiếp ở gần hơn nhiều, và Chương 6 sẽ cho thấy còn lại ít đến mức nào.

::: check chk:nad-which-runs
@fig:nad-check-which-runs có bốn cặp trên một thang không ghi số.

1. Dạng đầy của B có cho được electron sang dạng rỗng của C không? Còn sang dạng rỗng của A?
2. Hai cặp nào cho $\Delta E^{\circ\prime}$ lớn nhất?
3. Từ A đến B là 0,10 V, và từ B đến D là 0,40 V, mỗi lần hai electron. $\Delta G^{\circ\prime}$ từ A đến D là bao nhiêu?
:::

::: figure fig:nad-check-which-runs {fig=b2-04-check-which-runs width=0.97}
Dành cho @chk:nad-which-runs. Bốn cặp, từ A đến D, cặp có thế âm nhất ở trên cùng.
:::
