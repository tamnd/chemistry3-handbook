---
title: Bài tập
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/exercises.md
source_hash: 4a106485
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần đến hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Phần mol không có đơn vị, hệ số cũng không, nên các áp suất cứ để bằng mmHg, miễn là tất cả cùng một đơn vị. Trước khi tính với một hoạt độ, hãy viết ra nó được đếm từ trạng thái nào. Hằng số khí là 8,314 J/(mol K).

## Những bước đầu {#sec:mix-short-ones}

::: exercise exr:mix-ideal-vapour {level=1 kind=computation}
Hai chất bromide ở @sec:mix-fewer-leave có 127,2 mmHg (A, dibromopropane) và 172,6 mmHg (B, dibromoethane) ở 85,05 °C. Một hỗn hợp có $x_\mathrm{A} = 0{,}8005$. Hãy tính hai phần, áp suất chung và $y_\mathrm{A}$. Zawidzki đo được 102,5 và 34,3 mmHg, và 0,7494 trong hơi. Với mỗi phần, định luật Raoult lệch bao nhiêu?
:::

::: exercise exr:mix-river {level=1 kind=data}
@fig:mix-problem-river cho lượng oxygen nhiều nhất mà nước ngọt giữ được dưới không khí, và ba mẫu nước sông tưởng tượng A, B và C. (a) Hãy đọc lượng nhiều nhất ở 5 °C và ở 25 °C. (b) Với mỗi mẫu, nói nó đầy oxygen đến bao nhiêu phần trăm. (c) Một mẫu có nhiều hơn mức mà đường cong cho phép. Sao lại thế được, và để trong một cái xô thì nó sẽ ra sao?
:::

::: figure fig:mix-problem-river {fig=p3-10-problem-river width=0.9}
Dùng cho @exr:mix-river. Đường cong được tính bằng công thức của [@usgs2011]. Ba mẫu nước là tưởng tượng.
:::

::: exercise exr:mix-four-references {level=1 kind=context}
Một cái cốc có nước với một ít đường và một ít oxygen hoà tan, và nước đá nổi ở trên. Hãy lập một bảng bốn hàng: nước, đường, oxygen trong nước, và nước đá. Với mỗi thứ, cho biết các nhà hoá học đếm hoạt độ của nó từ trạng thái nào, và một giá trị ước chừng của hoạt độ: gần 1, hay nhỏ hơn 1 rất nhiều? Oxygen ở phía trên cốc là hàng thứ năm. Ở đó có gì khác?
:::

## Hai ý {#sec:mix-two-ideas}

::: exercise exr:mix-henry-from-rows {level=2 kind=data}
Ở đầu kia của bảng trong @sec:mix-eleven-rows, acetone là chất hiếm. Hãy tính $p_\mathrm{B}/x_\mathrm{B}$ cho các hàng có $x_\mathrm{A}$ = 0,6622; 0,8022 và 0,9177. Tìm hằng số Henry của acetone trong chloroform bằng cách đi tiếp đến $x_\mathrm{B} = 0$, một lần với đường thẳng qua hai hàng cuối, một lần với đường thẳng qua hàng đầu và hàng cuối. Kết quả của bạn chắc chắn đến đâu? Với một vết acetone, $\gamma$ đếm từ acetone tinh khiết là bao nhiêu?
:::

::: exercise exr:mix-gas-leaves {level=2 kind=estimation}
Một chai đầy chứa nửa lít nước có gas. Carbon dioxide dưới nắp có áp suất khoảng 3 bar ở 25 °C. Hãy ước lượng bao nhiêu lít khí, ở 1 bar, sẽ đi ra cho đến khi nước yên hẳn. Lượng khí ấy làm đầy được mấy chai cỡ này? Vì sao cái chai không nổ, dù tất cả chỗ khí ấy đang ở trong nó?
:::

::: exercise exr:mix-p-to-a {level=2 kind=computation}
Carbon disulfide (A) và acetone (B) ở 308,32 K, với $x_\mathrm{A} = 0{,}3502$: hai phần là 358,3 và 263,9 mmHg, còn hai chất lỏng tinh khiết có 512,3 và 343,8 mmHg. Hãy tính cả hai hoạt độ, cả hai hệ số và $G_\mathrm{m}^\mathrm{E}$. $\Delta_\mathrm{mix}G_\mathrm{m}$ dương hay âm? Nếu nó dương thì điều đó nói gì?
:::

::: exercise exr:mix-which-sign {level=2 kind=data views=true}
@fig:mix-problem-strange-pair cho áp suất của hai hỗn hợp M và N, và ba hộp có các phân tử. (a) Với mỗi hỗn hợp, nói các hệ số lớn hơn hay nhỏ hơn 1. (b) Hộp nào là của M, hộp nào của N, và hộp nào không của ai? (c) Viết dấu của $\Omega$ cho mỗi hỗn hợp. (d) Khi bạn trộn, một hỗn hợp ấm lên và hỗn hợp kia lạnh đi. Nếu năng lượng giữa các láng giềng quyết định, thì hỗn hợp nào ra sao?
:::

::: figure fig:mix-problem-strange-pair {fig=p3-10-problem-strange-pair width=1}
Dùng cho @exr:mix-which-sign. Trên: áp suất chung của hai hỗn hợp, với đường thẳng của Raoult. Dưới: ba cái hộp. Thanh đậm giữa hai phân tử nghĩa là hút nhau mạnh, thanh mảnh nghĩa là hút nhau yếu.
:::

::: exercise exr:mix-one-number-two-curves {level=2 kind=derivation}
Trong một hỗn hợp nào đó, các giá trị đo được theo $\ln\gamma_\mathrm{A} = \Omega\,(1 - x_\mathrm{A})^2/(RT)$. Hãy dùng @eq:mix-duhem-gamma để tìm $\ln\gamma_\mathrm{B}$ như một hàm của $x_\mathrm{B}$. Sau đó chứng tỏ rằng hằng số Henry của B là $p_\mathrm{B}^*\,e^{\Omega/(RT)}$. Hãy thử công thức cuối với $\Omega = 4{,}09$ kJ/mol và với các hằng số mà @lab:mix-zawidzki tìm ra. Bạn kết luận gì về mô hình?
:::

::: exercise exr:mix-two-valleys {level=2 kind=computation}
Một cặp chất lỏng theo @mod:mix-regular. Hai lớp có thành phần $x$ và $1 - x$, ở nơi @eq:mix-first-slope bằng không. (a) Chứng tỏ rằng $\Omega/(RT) = \ln\frac{1-x}{x}/(1 - 2x)$. (b) Tính $\Omega/(RT)$ với $x$ = 0,02; 0,07; 0,15; 0,25; 0,35 và 0,45. (c) Với $\Omega = 6{,}0$ kJ/mol, đổi mỗi giá trị thành một nhiệt độ rồi vẽ vùng hai lớp. (d) Bạn trộn hai chất, mỗi thứ một nửa, ở 0 °C. Hai lớp là gì?
:::

::: exercise exr:mix-a-paper {level=2 kind=data}
**Đánh giá một bài báo.** Một bản tóm tắt tưởng tượng: "Chúng tôi đã đo hơi ở trên các hỗn hợp của hai chất lỏng A và B ở 298 K. Tại $x_\mathrm{A} = 0{,}50$, cả hai hệ số hoạt độ đều là 0,80, đếm từ chất lỏng tinh khiết. Tương tác mạnh giữa các phân tử khác loại dẫn đến một cái bướu trong năng lượng Gibbs của sự trộn, và hỗn hợp tách thành hai lớp ở dưới 310 K." Hãy tính $G_\mathrm{m}^\mathrm{E}$ và, theo quy tắc một con số, tính $\Omega/(RT)$. Câu nào không thể đúng cùng với các con số? Hãy nêu một phép đo duy nhất mà bạn sẽ đòi các tác giả làm.
:::

## Ba sao {#sec:mix-take-your-time}

::: exercise exr:mix-two-paths {level=3 kind=derivation}
**Hai con đường.** Hãy tìm hệ số của acetone tại $x_\mathrm{A} = 0{,}4934$ bằng hai cách chung nhau càng ít càng tốt.

*Con đường 1.* Từ áp suất của acetone trong bảng ở @sec:mix-eleven-rows.

*Con đường 2.* Không nhìn cột acetone. Tính $\ln\gamma_\mathrm{A}$ của chloroform cho mọi hàng đến 0,4934, và dùng $K_\mathrm{H} = 148$ mmHg cho điểm đầu tại $x_\mathrm{A} = 0$. Khi đó @eq:mix-duhem-gamma cho $\ln\gamma_\mathrm{B}$ dưới dạng một diện tích. Hãy cộng nó bằng các hình thang.

Hai kết quả cách nhau bao xa, và bạn tin con đường nào hơn?
:::

::: exercise exr:mix-azeotrope {level=3 kind=derivation}
Chứng tỏ rằng một hỗn hợp hai chất lỏng có áp suất chung cao nhất hoặc thấp nhất đúng ở nơi $x_\mathrm{A} = y_\mathrm{A}$. Hãy bắt đầu từ @eq:mix-duhem-pressures và coi hơi là lí tưởng.
:::

::: exercise exr:mix-diver {level=3 kind=context}
Đây là một bài tính trên giấy về một cốc nước, không phải là quy tắc để lặn. Ở độ sâu 30 m, áp suất là 4 bar, và không khí có 78 % nitơ. Với nitơ trong nước, $k$ là 0,00065 mol/(kg bar) ở 25 °C, và nó thay đổi theo nhiệt độ với thừa số $\exp[1300\,\mathrm{K}\,(1/T - 1/298{,}15\,\mathrm{K})]$. (a) 1 kg nước ở 37 °C giữ bao nhiêu nitơ, ở mặt nước và ở 30 m, khi nó đã có đủ thời gian để cân bằng? (b) Khoảng chênh ấy là bao nhiêu mililít khí, ở 37 °C và 1 bar? (c) @fig:mix-diver cho thấy đường thẳng. Vì sao nó thẳng, và điều gì xảy ra trong nước khi có ai bỏ áp suất đi thật nhanh? Hãy kể một điều trong cơ thể mà bài tính này bỏ qua.
:::

::: figure fig:mix-diver {fig=p3-10-diver width=0.8}
Dùng cho @exr:mix-diver. Lượng nitơ nhiều nhất mà 1 kg nước ở 37 °C giữ được, theo độ sâu. Tính cho nước. Một cơ thể không chỉ có nước.
:::

::: exercise exr:mix-vapour-to-excess {level=3 kind=data views=true}
@fig:mix-problem-vapour-to-excess cho hai phần của áp suất ở trên các hỗn hợp của cặp Q và R ở 300 K, và một tờ giấy trống bên cạnh. (a) Đọc cả hai phần tại $x_\mathrm{Q}$ = 0,25; 0,50 và 0,75 rồi tính $G_\mathrm{m}^\mathrm{E}$. (b) Vẽ ba điểm lên tờ giấy, và một đường cong đi qua chúng. (c) Có một $\Omega$ nào hợp với cả ba không? (d) Nói trong một câu các phân tử làm gì. (e) Nếu $\Omega$ không đổi thì khi làm lạnh xuống 250 K, cặp này có tách thành hai lớp không?
:::

::: figure fig:mix-problem-vapour-to-excess {fig=p3-10-problem-vapour-to-excess width=1}
Dùng cho @exr:mix-vapour-to-excess. Trái: các phần của áp suất ở 300 K, cho một cặp tưởng tượng. Phải: giấy cho kết quả.
:::

::: exercise exr:mix-regular {level=3 kind=derivation}
Hãy bắt đầu từ $G_\mathrm{m}^\mathrm{E} = \Omega\,x_\mathrm{A}x_\mathrm{B}$ và tìm $\ln\gamma_\mathrm{A}$ và $\ln\gamma_\mathrm{B}$. Với các lượng bất kì, phần dư là $G^\mathrm{E} = \Omega\,n_\mathrm{A}n_\mathrm{B}/(n_\mathrm{A} + n_\mathrm{B})$, và $RT\ln\gamma_\mathrm{A}$ là độ dốc của nó khi thêm một chút A mà giữ nguyên $n_\mathrm{B}$. Kiểm tra kết quả bằng @eq:mix-duhem-gamma. Sau đó dùng nó để nói một hệ số cư xử thế nào ở gần $x_\mathrm{A} = 1$: đường cong đến 1 với một độ dốc, hay đến một cách nằm ngang? Định luật nào của chương này suy ra từ câu trả lời?
:::
