---
title: Bài tập
source: content/P2-general-chemistry-reactions-and-energy/09-the-mixture-that-refuses-to-change/exercises.md
source_hash: 86b1d76e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả buổi tối, và hai bài ấy có gợi ý trong phần lời giải. Trước hết hãy cho phản ứng xảy ra trên giấy, tính bằng milimol, và đoán trước khi tính: pH phải nằm ở phía nào của $\mathrm{p}K_\mathrm{a}$? Hãy dùng 25 °C và các con số của @fig:buf-pick-a-partner, trừ khi bài nói khác. Tất cả đều là phép tính trên giấy.

## Những bước đầu tiên

::: exercise exr:buf-ratio-by-heart {level=1 kind=computation}
Bài này không dùng máy tính. Bạn chỉ cần $\log_{10} 2 = 0{,}30$ và $\log_{10} 3 = 0{,}48$. Hãy cho biết pH của một dung dịch đệm acetate với các tỉ số giữa base và acid sau đây: 1 trên 1, 3 trên 1, 1 trên 10, 1 trên 2 và 6 trên 1. Sau đó đi ngược lại. Một dung dịch đệm của cùng cặp ấy có pH 5,46. Tỉ số của nó là bao nhiêu?
:::

::: exercise exr:buf-five-mixtures {level=1 kind=computation}
Trong năm hỗn hợp sau, hỗn hợp nào là dung dịch đệm? Các lượng tính bằng milimol, trong 100 mL nước. Hãy cho biết pH của những hỗn hợp là dung dịch đệm.

1. 10 $\ce{NH3}$ và 10 $\ce{HCl}$
2. 10 $\ce{NaH2PO4}$ và 4 $\ce{NaOH}$
3. 5 $\ce{HCl}$ và 10 $\ce{NaCl}$
4. 8 $\ce{CH3COONa}$ và 8 $\ce{CH3COOH}$
5. 4 $\ce{CH3COONa}$ và 9 $\ce{HCl}$
:::

::: exercise exr:buf-draw-base {level=1 kind=estimation views=true}
Vẽ một hộp có 8 phân tử $\ce{HA}$ và 4 ion $\ce{A-}$. Không cần vẽ nước và các ion sodium. Bây giờ 3 ion hydroxide đi vào. Vẽ lại hộp. Sau đó bắt đầu lại từ hộp thứ nhất, và lần này cho 10 ion hydroxide đi vào. Bây giờ bạn vẽ gì? Với hai hộp đầu, hãy nói pH cách $\mathrm{p}K_\mathrm{a}$ bao xa.
:::

::: exercise exr:buf-rank {level=1 kind=computation}
Ba dung dịch đệm acetate đứng cạnh nhau. A có \qty{4}{mmol} acid và \qty{6}{mmol} base trong 100 mL. B có \qty{10}{mmol} mỗi chất trong 100 mL. C có \qty{10}{mmol} mỗi chất trong 400 mL. Hãy xếp thứ tự ba lần: theo pH, theo số milimol acid mạnh mà cả cốc nhận được trước khi gãy, và theo dung lượng $\beta$. Ba thứ tự ấy có giống nhau không?
:::

::: exercise exr:buf-mistake-volume {level=1 kind=computation}
Một bạn cùng lớp có 100 mL dung dịch đệm với acetic acid \qty{0.10}{mol/L} và acetate \qty{0.10}{mol/L}. 50 mL hydrochloric acid \qty{0.050}{mol/L} được thêm vào đó. Bạn ấy viết
$$ \mathrm{pH} = \qty{4.76}{} + \log_{10}\frac{\qty{0.10}{} - \qty{0.050}{}}{\qty{0.10}{} + \qty{0.050}{}} = \qty{4.28}{}. $$
Chỗ sai ở đâu? pH đúng là bao nhiêu?
:::

::: exercise exr:buf-naoh-phosphate {level=1 kind=computation}
Một lít nước có \qty{0.100}{mol} $\ce{NaH2PO4}$. Tính trên giấy, bao nhiêu gam sodium hydroxide (\qty{40.00}{g/mol}) đưa nó đến pH 7,40? Trong dung dịch thật, máy đo pH sẽ không chỉ 7,40. Con số trên máy sẽ ở phía nào, và vì sao?
:::

## Hai ý cùng một lúc

::: exercise exr:buf-soda-vinegar {level=2 kind=context}
Giấm có \qty{0.83}{mol/L} acetic acid, và baking soda là $\ce{NaHCO3}$ với \qty{84.01}{g/mol}. Bao nhiêu gam baking soda biến 100 mL giấm thành một dung dịch đệm có pH 5,00, nếu toàn bộ carbon dioxide thoát ra? Như thế là bao nhiêu lít khí, với \qty{24.8}{L/mol} ở 25 °C và 1 bar? Phép tính ấy cũng cho biết vì sao không bao giờ được trộn hỗn hợp này trong một cái chai đậy kín. Vì sao vậy?
:::

::: exercise exr:buf-match {level=2 kind=data views=true}
@fig:buf-problem-match có ba đường cong chuẩn độ, và ba hộp cho thấy còn lại những gì khi một nửa acid đã hết. Hộp nào ứng với đường cong nào? Một trong ba acid không chuẩn độ tốt được bằng chất chỉ thị. Đó là acid nào, và nhìn vào đâu thì biết?
:::

::: figure fig:buf-problem-match {fig=p2-09-problem-match width=1}
Dùng cho @exr:buf-match. (a) Ba acid, mỗi acid 25 mL với nồng độ 0,10 mol/L, và sodium hydroxide có cùng nồng độ. Tính toán. (b) Trong mỗi hộp còn sáu trong mười hai hạt acid. Nước và các ion sodium không được vẽ, còn chloride chỉ vẽ ở Y.
:::

::: exercise exr:buf-powder {level=2 kind=data}
Một phòng thí nghiệm có một chất bột trắng không nhãn. Nó là một acid. Người ta hoà tan \qty{0.122}{g} chất này trong 50,0 mL nước rồi chuẩn độ bằng sodium hydroxide \qty{0.100}{mol/L}. @fig:buf-problem-powder vẽ đường cong. Hãy tìm khối lượng mol và $\mathrm{p}K_\mathrm{a}$, rồi chọn trong bảng. Bạn đã phải giả sử điều gì?

| Acid | $M$ (g/mol) | $\mathrm{p}K_\mathrm{a}$ |
| ------------------ | ------ | ------ |
| formic acid | 46,03 | 3,74 |
| acetic acid | 60,05 | 4,76 |
| lactic acid | 90,08 | 3,83 |
| benzoic acid | 122,12 | 4,20 |
:::

::: figure fig:buf-problem-powder {fig=p2-09-problem-powder width=1}
Dùng cho @exr:buf-powder. Đường cong của acid chưa biết. Nó được tính ra, không phải đo.
:::

::: exercise exr:buf-dye {level=2 kind=computation}
Một chất chỉ thị đổi màu quanh pH 5,2. Hãy coi nó là một acid yếu có $\mathrm{p}K_\mathrm{a}$ 5,2. Bao nhiêu phần của nó có màu của dạng base ở pH 4,2, và bao nhiêu phần ở pH 6,2? Bây giờ có người chuẩn độ 25,0 mL acetic acid \qty{0.100}{mol/L}, dùng chất chỉ thị này, và dừng lại ở pH 6,2. Base cũng có \qty{0.100}{mol/L}. Bao nhiêu phần trăm acid bị bỏ sót? Nếu dùng một chất chỉ thị đổi màu xong ở pH 8,2 thì bỏ sót bao nhiêu?
:::

::: exercise exr:buf-warm {level=2 kind=data}
Hai dung dịch đệm đều có acid và base bằng nhau. Một dung dịch làm từ acetic acid, có $\mathrm{p}K_\mathrm{a}$ 4,76 ở 25 °C và 4,79 ở 50 °C [@iupac2026]. Dung dịch kia làm từ ion ammonium, có 9,245 và 8,539 [@bates1949]. Cả hai được làm ấm từ 25 lên 50 °C. pH của mỗi dung dịch thay đổi thế nào? Khi nóng, dung dịch đệm ammonia có nhiều $\ce{H3O+}$ hơn hay ít hơn, và theo hệ số nào? Bạn được chọn một trong hai cho một thí nghiệm sẽ nóng lên. Trước hết bạn vẫn phải hỏi câu gì?
:::

::: exercise exr:buf-blood-to-seven {level=2 kind=estimation}
Bao nhiêu acid mạnh sẽ đưa một người từ pH 7,4 xuống pH 7,0, nếu chỉ có dung dịch đệm hydrogencarbonate nhận nó? Lấy 5 L máu có \qty{24}{mmol/L} $\ce{HCO3-}$ và \qty{1.23}{mmol/L} $\ce{CO2}$ tan, và $\mathrm{p}K_\mathrm{a}$ 6,10. Trước hết hãy để phổi giữ cho $\ce{CO2}$ ổn định. Sau đó hãy tưởng tượng cũng lượng máu ấy trong một chai kín. So sánh con số lớn hơn với 70 đến \qty{100}{mmol} acid mà thức ăn để lại trong cơ thể mỗi ngày (@sec:buf-open).
:::

::: exercise exr:buf-lakes {level=2 kind=data}
Mưa có pH 4,3 rơi xuống hai cái hồ. Một hồ nằm trên đá vôi, và nước của nó có \qty{2.0}{mmol/L} $\ce{HCO3-}$. Hồ kia nằm trên đá granite và có \qty{0.040}{mmol/L}. Ở cả hai hồ, không khí giữ cho $\ce{CO2}$ tan ở mức \qty{0.0145}{mmol/L}, và $\mathrm{p}K_\mathrm{a}$ là 6,37.

1. Trước cơn mưa, pH của mỗi hồ là bao nhiêu?
2. Bao nhiêu lít nước mưa này dùng hết $\ce{HCO3-}$ của một lít nước hồ?
3. @fig:buf-problem-lakes cho thấy acid mạnh làm gì với hai hồ. Hồ trên đá granite chịu thua ở điểm nào, và vì sao lại ở đó?
4. Có người đo được pH 6,5 trong một hồ thuộc loại này và nói rằng hồ vẫn khoẻ. Bạn sẽ hỏi thêm con số nào nữa?
:::

::: figure fig:buf-problem-lakes {fig=p2-09-problem-lakes width=1}
Dùng cho @exr:buf-lakes. pH của hai hồ theo lượng acid mạnh đã đi vào mỗi lít. Tính với nồng độ $\ce{CO2}$ tan cố định và không có chất đệm nào khác trong nước, nên đây là một mô hình chứ không phải phép đo.
:::

## Cho một buổi tối dài

::: exercise exr:buf-one-step {level=3 kind=derivation}
Một dung dịch đệm bắt đầu với hai phần bằng nhau, mỗi chất $\frac{1}{2}c$. Acid mạnh đi vào và biến một phần $x$ của base thành acid.

1. Chứng tỏ rằng pH thay đổi một lượng $\Delta\mathrm{pH} = \log_{10}\dfrac{1-x}{1+x}$. Trong đó không có $\mathrm{p}K_\mathrm{a}$, cũng không có $c$. Vì sao?
2. Với $x$ nào thì pH đã giảm một bậc? Hai bậc?
3. Khi $x$ nhỏ, đường cong là một đường thẳng. Hãy tìm đường thẳng ấy, và từ đó tìm ra $\beta = \frac{\ln 10}{4}c$ mà không cần phần dẫn ra công thức ở @sec:how-much.
4. Đường thẳng ấy còn đúng đến 1 phần trăm cho đến $x$ nào?
:::

::: exercise exr:buf-wide {level=3 kind=computation}
Một acid giữ được pH trong một dải khoảng hai bậc. Một phòng thí nghiệm cần một chai duy nhất chống đỡ được ở mọi chỗ từ pH 3 đến pH 9. Trong chai có citric acid (2,96; 4,38; 5,68), phosphoric acid (2,15; 7,21; 12,34) và ion ammonium (9,25), mỗi thứ \qty{0.010}{mol/L}.

1. Đánh dấu các giá trị $\mathrm{p}K_\mathrm{a}$ trên một đường thẳng từ 2 đến 13. Giữa 3 và 9, khoảng trống rộng nhất ở đâu? Hãy đoán điểm yếu nhất của chai.
2. Tính $\beta$ tại điểm ấy. Hai giá trị $\mathrm{p}K_\mathrm{a}$ ở hai bên góp gần như toàn bộ.
3. Cần bao nhiêu sodium hydroxide để đưa một lít từ pH 3 đến pH 9? Trên đường đi, giá trị trung bình của $\beta$ là bao nhiêu?
:::
