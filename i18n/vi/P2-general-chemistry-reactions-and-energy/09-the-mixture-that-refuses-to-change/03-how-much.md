---
title: Nhận được bao nhiêu
source: content/P2-general-chemistry-reactions-and-energy/09-the-mixture-that-refuses-to-change/03-how-much.md
source_hash: ca7f0b1b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai dung dịch đệm có thể có cùng pH, mà một trong hai chịu thua chỉ sau vài giọt. @fig:buf-duel-curves theo dõi ba cốc 100 mL trong lúc acid mạnh được cho vào, từng milimol một.

::: figure fig:buf-duel-curves {fig=p2-09-duel-curves width=1 interactive=buffer-duel-curves}
Các đường cong tính toán cho 100 mL nước, 100 mL dung dịch đệm có 1 mmol mỗi chất, và 100 mL dung dịch đệm có 10 mmol mỗi chất. Các dấu chấm đánh dấu chỗ lượng acid đã vào bằng đúng lượng base có sẵn.
:::

Hãy đi theo đường liền. Trong tám milimol đầu, nó nghiêng xuống từ từ, từ 4,76 đến 3,81, chưa đến một bậc. Rồi nó gãy. Từ 8 đến 11 mmol, nó rơi gần hai bậc, và sau đó pH của cốc này đi giống như trong nước. Ở 11 mmol, pH của nó là 2,03, còn nước có 1 mmol thì có pH 2,00. Mười trong số mười một milimol đã được thu nhận, và milimol thứ mười một đến nơi thì không còn ai ở nhà.

Đường đứt có cùng hình dạng, nhưng hẹp hơn mười lần. Vậy đây là câu trả lời đầu tiên, và nó không cần phương trình nào. Một dung dịch đệm có bao nhiêu milimol base của cặp thì nhận được bấy nhiêu milimol acid mạnh, và có bao nhiêu milimol acid của cặp thì nhận được bấy nhiêu milimol base mạnh. Tỉ số cho biết pH đứng ở đâu. Lượng chất cho biết nó đứng ở đó được bao lâu.

## Một con số cho sức chống đỡ {#sec:buf-capacity-number}

Chỗ gãy thì dễ thấy. Nhưng từ lâu trước đó, đường liền đã có chỗ phẳng, có chỗ dốc hơn. Muốn lập công thức pha, chúng ta cần một con số cho chữ "phẳng". Con số nào?

Hãy hỏi một lít cần bao nhiêu base mạnh để đi lên một bậc pH. Nếu câu trả lời là một số lớn thì chất lỏng chống đỡ tốt. Trên đường đi, độ dốc của đường cong thay đổi, nên chúng ta lấy một lượng base thật nhỏ rồi chia cho độ thay đổi thật nhỏ mà nó gây ra.

::: definition def:buf-capacity (Dung lượng đệm) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Dung lượng đệm** $\beta$ của một dung dịch là lượng base mạnh cho vào một lít, chia cho độ tăng của pH, tính cho một lượng nhỏ:
$$ \beta = \frac{\mathrm{d}c_\mathrm{b}}{\mathrm{d}\,\mathrm{pH}}. $$ {#eq:buf-beta}
Ở đây $c_\mathrm{b}$ là lượng base mạnh đã thêm vào, tính bằng mol/L. Một acid mạnh được tính là một lượng base âm.
:::

@fig:buf-capacity-as-slope chỉ ra nó trên một đường cong. $\beta$ lớn ở chỗ đường cong phẳng, vì một đường phẳng cần nhiều base cho mỗi bậc.

::: figure fig:buf-capacity-as-slope {fig=p2-09-capacity-as-slope width=0.85}
pH của một dung dịch đệm có tổng nồng độ hai chất là 0,20 mol/L, khi acid mạnh (bên trái) hoặc base mạnh (bên phải) được cho vào. Hai đường thẳng tiếp xúc với đường cong. Đường dốc hơn ứng với dung lượng nhỏ hơn.
:::

Đường cong phẳng nhất ở đâu? Nhiều người đoán rằng dung dịch đệm tốt nhất phải có base nhiều hơn hẳn acid, ít ra là khi phải chống lại một acid. Hãy đoán trước khi đọc tiếp. Cân bằng điện tích sẽ quyết định.

::: derivation der:buf-capacity (Dung lượng của một dung dịch đệm)
Lấy một dung dịch đệm có tổng nồng độ hai chất là $c$ mol/L, và trong đó có $c_\mathrm{b}$ mol/L ion sodium. Một phần đi vào cùng với muối, một phần đi vào cùng với sodium hydroxide mà chúng ta thêm.

1. *Dung dịch không mang điện.* Như trong Chương 8, $c_\mathrm{b} + h = K_\mathrm{w}/h + [\ce{A-}]$.
2. *$[\ce{A-}]$ là bao nhiêu?* Phần ở dạng base là $K_\mathrm{a}/(K_\mathrm{a} + h)$, nên
$$ c_\mathrm{b} = \frac{c\,K_\mathrm{a}}{K_\mathrm{a} + h} - h + \frac{K_\mathrm{w}}{h}. $$ {#eq:buf-charge}
3. *Nó thay đổi thế nào theo $h$?* Lấy đạo hàm từng số hạng:
$$ \frac{\mathrm{d}c_\mathrm{b}}{\mathrm{d}h} = -\frac{c\,K_\mathrm{a}}{(K_\mathrm{a}+h)^2} - 1 - \frac{K_\mathrm{w}}{h^2}. $$
4. *Chúng ta muốn có pH chứ không phải $h$.* Vì $h = 10^{-\mathrm{pH}}$ nên $\mathrm{d}h/\mathrm{d}\,\mathrm{pH} = -h\ln 10$. Nhân hai đạo hàm với nhau:
$$ \beta = \ln 10\left(\frac{c\,K_\mathrm{a}\,h}{(K_\mathrm{a}+h)^2} + h + \frac{K_\mathrm{w}}{h}\right). $$ {#eq:buf-capacity}
:::

Có ba số hạng, và mỗi số hạng có một ý nghĩa. Số hạng thứ nhất là của dung dịch đệm. Nó tỉ lệ với $c$, nên lượng gấp đôi thì chống đỡ tốt gấp đôi. Hai số hạng kia có mặt cả trong nước, và chỉ góp phần quyết định ở hai đầu của thang.

Bây giờ đến chỗ tốt nhất. Số hạng thứ nhất lớn nhất ở chỗ $K_\mathrm{a}h/(K_\mathrm{a}+h)^2$ lớn nhất. Một bình phương không bao giờ âm, nên $(K_\mathrm{a}-h)^2 \ge 0$. Cộng $4K_\mathrm{a}h$ vào hai vế, bạn có $(K_\mathrm{a}+h)^2 \ge 4K_\mathrm{a}h$. Vậy phân số ấy không bao giờ quá $\frac{1}{4}$, và nó chỉ bằng $\frac{1}{4}$ khi $h = K_\mathrm{a}$. Nói thành lời: chỗ tốt nhất là chỗ pH bằng $\mathrm{p}K_\mathrm{a}$ và hai chất của cặp bằng nhau. Ở đó

$$ \beta \approx \frac{\ln 10}{4}\,c = \qty{0.576}{}\,c. $$ {#eq:buf-best}

::: lean der:buf-capacity
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng độ dốc của @eq:buf-charge theo pH là @eq:buf-capacity, ở mọi pH. Nó cũng kiểm tra rằng số hạng của dung dịch đệm đạt giá trị lớn nhất tại $h = K_\mathrm{a}$ và chỉ tại đó. Điều này đúng với mọi acid yếu. Cân bằng điện tích và hai hằng số được đưa vào nguyên như thế, nên kết quả dùng được cho một dung dịch loãng.
:::

Vì sao có thật nhiều base cũng không tốt hơn? Đúng là một lượng nhỏ acid làm hao một phần base nhỏ hơn, so với lượng base có sẵn. Nhưng nó gặp quá ít acid của cặp, đến mức chất này tăng lên theo một hệ số lớn. pH phụ thuộc vào cả hai. @fig:buf-capacity-curve vẽ ngọn đồi ấy.

::: figure fig:buf-capacity-curve {fig=p2-09-capacity-curve width=1 interactive=capacity-curve}
Dung lượng của hai dung dịch đệm acetate theo pH, từ @eq:buf-capacity. Các nhãn ghi tổng nồng độ của hai chất. Đường đứt là nước.
:::

Cách đỉnh đồi một bậc thì chỉ còn một phần ba, và cách hai bậc thì còn 4 phần trăm. Đó là lí do của quy tắc ở mục trước, rằng một dung dịch đệm làm việc tốt trong khoảng một bậc về mỗi bên. Hãy nhìn cả hai bức tường ở hai bên. Ở pH 1, dung dịch đã có sẵn \qty{0.1}{mol/L} $\ce{H3O+}$, và thêm một ít nữa chẳng thay đổi gì. Vậy acid mạnh và base mạnh cũng chống đỡ, theo cách riêng của chúng. Còn ở giữa, nước không có chút sức chống đỡ nào. Ở pH 7, $\beta$ của nó là \qty{0.0000005}{mol/L}, và vì thế đo pH của nước tinh khiết rất khó. Chỉ một lượng rất nhỏ của bất cứ chất gì cũng làm nó xê dịch.

::: example ex:buf-capacity (Tôi cần bao nhiêu dung dịch đệm?)
*Trước hết là một trường hợp đã biết.* Hỗn hợp ở @sec:both-partners có $c = \qty{0.20}{mol/L}$, mỗi chất một nửa. Vậy $\beta = 0{,}576 \times 0{,}20 = \qty{0.115}{mol/L}$. Lượng \qty{1.0}{mmol} thêm vào 100 mL là \qty{0.010}{mol/L}, và pH dịch đi $0{,}010/0{,}115 = 0{,}087$. Tỉ số đã cho 0,09.

*Bây giờ là một dự tính.* Một phản ứng trong 250 mL sinh ra \qty{2.0}{mmol} acid, và pH được phép dịch nhiều nhất 0,10. Dung dịch đệm phải mạnh đến mức nào? Lượng acid là $2{,}0/250 = \qty{0.0080}{mol/L}$. Vậy $\beta$ phải là $0{,}0080/0{,}10 = \qty{0.080}{mol/L}$, và ở chỗ tốt nhất $c = 0{,}080/0{,}576 = \qty{0.14}{mol/L}$. Như thế là \qty{35}{mmol} trong 250 mL, tức là 17,5 cho mỗi chất.

*Thử lại bằng tỉ số.* $\log_{10}\frac{17{,}5 - 2{,}0}{17{,}5 + 2{,}0} = \log_{10}\frac{15{,}5}{19{,}5} = -0{,}10$.
:::

Nếu chọn một nồng độ khác thì sao? @fig:buf-plan-strength dùng tỉ số để trả lời. Với một phần ba nồng độ ấy, pH rơi xa gấp ba. Còn trên \qty{0.14}{mol/L} thì càng thêm càng được lợi ít.

::: figure fig:buf-plan-strength {fig=p2-09-plan-strength width=0.95}
2,0 mmol acid mạnh làm pH của 250 mL giảm bao nhiêu, với một dung dịch đệm có hai phần bằng nhau và tổng nồng độ hai chất là $c$ mol/L. Tính từ tỉ số.
:::

Dung lượng là một độ dốc, nên chỉ dùng nó cho những thay đổi nhỏ. Với thay đổi lớn, hãy trở về với milimol và tỉ số. Cần bao nhiêu acid để đưa một hỗn hợp hai phần bằng nhau xuống trọn một bậc? Khi đó tỉ số phải là 1 trên 10. Nếu có 22 phần thì lúc đầu là 11 và 11, và lúc cuối là 2 và 20. Vậy trong 11 phần base đã mất 9 phần. Khi pH dịch được một bậc thì bốn phần năm dung dịch đệm đã dùng hết, và chỗ gãy đã gần (@fig:buf-one-step-down).

::: figure fig:buf-one-step-down {fig=p2-09-one-step-down width=1}
Một bậc pH với 22 hạt. Một phần ba đầu của bậc biến bốn ion base thành acid, còn hai phần ba sau chỉ biến năm ion. Những hạt đã đổi có viền màu.
:::

::: simulation sim:buf-titrate (Chỗ gãy trong cốc của riêng bạn) {sim=titrate}
Chương trình cho một acid hoặc một base chảy vào cốc, và ghi lại pH cùng dung lượng trên đường đi. Đường liền của @fig:buf-duel-curves là `-acid ethanoic:0.20:0:4.76 -strong 0.10 -volume 100 -base -1 -to 12`. Ở đây `-strong` là lượng sodium đi vào cùng với muối, và mỗi mililít từ burette mang theo một milimol acid mạnh.

- Cho chương trình bắt đầu với base nhiều hơn acid, bằng `-strong 0.15`. Đoán trước: chỗ gãy đến sớm hơn hay muộn hơn? Dung lượng lúc đầu lớn hơn hay nhỏ hơn?
- Lấy cả hai chất ít đi mười lần, bằng `-acid ethanoic:0.02:0:4.76 -strong 0.01`. pH lúc đầu thay đổi thế nào, và chỗ gãy thay đổi thế nào?
- Lấy một cặp khác với cùng các lượng, `-acid boric:0.20:0:9.24`. Điểm đầu dịch đi. Chỗ gãy có dịch theo không?
:::

::: check chk:how-much
1. Dung dịch đệm P có \qty{5}{mmol} mỗi chất trong 50 mL. Dung dịch đệm Q có \qty{5}{mmol} mỗi chất trong 500 mL. Mỗi dung dịch nhận \qty{1}{mmol} acid mạnh. pH nào dịch nhiều hơn? Và dung dịch nào có $\beta$ lớn hơn?
2. Một cốc có \qty{8}{mmol} $\ce{HA}$ và \qty{2}{mmol} $\ce{A-}$. Nó nhận được bao nhiêu base mạnh trước khi gãy, và bao nhiêu acid mạnh?
3. $\beta$ bằng bao nhiêu khi tổng nồng độ hai chất là \qty{0.30}{mol/L}, ở chỗ tốt nhất? Còn cách chỗ ấy một bậc?
4. Hydrochloric acid \qty{0.10}{mol/L} có pH 1,0 và có $\beta$ lớn. Nó có phải là dung dịch đệm không?
:::

Chúng ta đã cho acid rơi vào một dung dịch đệm và theo dõi pH. Một nhà hoá học làm ngược lại. Chị cho một base rơi vào một acid, chị không biết có bao nhiêu acid, và chỗ gãy trên đường cong cho chị biết điều đó. Bạn đã gặp chỗ gãy này ở đâu rồi?
