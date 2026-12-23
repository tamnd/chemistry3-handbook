---
title: Hai nhiệt dung
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/04-two-heat-capacities.md
source_hash: ffa0eafe
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn mua nhiệt theo từng jun. Một mol nitơ cần nóng thêm 10 K. Trong một bình thép kín, việc này tốn 208 J. Trong một xi lanh có pit-tông chạy tự do, nó tốn 292 J. Vẫn chất khí ấy, vẫn khối lượng ấy và vẫn 10 K. 84 J kia đi đâu?

## Khoá hay thả {#sec:acc-locked-or-free}

Mục trước đã đủ để bạn trả lời. Ở cùng áp suất, khí nóng lên thì cần nhiều chỗ hơn. Khi pit-tông được thả, khí có chỗ ấy và đẩy không khí ra. Khi pit-tông bị khoá, không có gì bị đẩy. Vậy với pit-tông thả, hoá đơn có hai dòng, còn với pit-tông khoá thì có một dòng (@fig:acc-open-or-shut).

::: figure fig:acc-open-or-shut {fig=p3-02-open-or-shut width=1 interactive=open-or-shut}
Một mol nitơ nóng thêm 10 K. Bên trái: pit-tông bị khoá. Bên phải: pit-tông được thả, và áp suất luôn là 1 bar. Khí ở hai bên nóng như nhau.
:::

Ta đặt tên cho cái giá của mỗi kelvin.

::: definition def:acc-heat-capacity (Nhiệt dung) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nhiệt dung** của một hệ là nhiệt cho một độ tăng nhiệt độ nhỏ, chia cho độ tăng ấy. Giá trị của nó tuỳ vào việc ta giữ cái gì không đổi trong lúc nhiệt đi vào. Hai cách giữ có kí hiệu riêng, cho một hệ không có công nào khác ngoài công thể tích:
$$ C_V = \left(\frac{\partial U}{\partial T}\right)_V \qquad\text{và}\qquad C_p = \left(\frac{\partial H}{\partial T}\right)_p. $$ {#eq:acc-capacities}
$C_V$ dùng khi thể tích không đổi. $C_p$ dùng khi áp suất không đổi, và $H$ là [enthalpy]{.idx} $U + pV$. Cho một mol, ta viết $C_{V,\mathrm{m}}$ và $C_{p,\mathrm{m}}$, tính bằng J/(mol K).
:::

Vì sao hai công thức này cho ra nhiệt? Trước hết xét thể tích không đổi. Khi ấy không có công thể tích, $w = 0$, và toàn bộ nhiệt đi vào $U$. Vậy nhiệt cho mỗi kelvin là độ dốc của $U$. Với áp suất không đổi, @der:hea-constant-pressure cho thấy nhiệt bằng biến thiên của $H$. Vậy nhiệt cho mỗi kelvin là độ dốc của $H$.

Trong này còn một điều nữa. Nhiệt phụ thuộc vào đường đi. Nhưng nếu bạn nói rõ đường nào, "ở thể tích không đổi" hay "ở áp suất không đổi", thì nhiệt trở thành biến thiên của một hàm trạng thái. Nhờ mẹo này mà các nhà hoá học ghi được nhiệt vào bảng.

Với khí lí tưởng, hai độ dốc cho ta hiệu của chúng (@der:var-heat-capacities):
$$ C_{p,\mathrm{m}} - C_{V,\mathrm{m}} = R = \qty{8.314}{J/(mol.K)}. $$ {#eq:acc-cp-cv}
Hiệu này như nhau cho mọi khí lí tưởng ở mọi áp suất. Bây giờ bạn cũng thấy được vì sao. Ở áp suất $p$, một mol khí nóng thêm $\Delta T$ thì nở thêm $R\,\Delta T/p$, và công là thể tích ấy nhân với $p$. Áp suất cao hơn thì khó đẩy hơn, nhưng khí nở ít hơn. Hai điều ấy triệt tiêu nhau. Với 10 K, công là 83 J, còn bảng của nitơ thật ghi 84 J.

Trong @fig:acc-cv-cp, phần nhạt của helium cao bằng phần nhạt của carbon dioxide. Phần đậm thì không. Helium chỉ có chuyển động của các nguyên tử bay trong bình, và nó có $\frac{3}{2}R$. Nitơ còn quay được. Carbon dioxide quay được, và các nguyên tử của nó còn dao động so với nhau. Mỗi kiểu chuyển động mới lấy một phần của nhiệt. Chương 3 dùng các giá trị đo được, còn một tập sau sẽ suy ra chúng.

::: figure fig:acc-cv-cp {fig=p3-02-cv-cp-bars width=0.98}
Hai nhiệt dung ở 25 °C và 1 bar, cho một mol [@nistfluid2026]. Phần đậm là cái giá ở thể tích không đổi. Phần nhạt là phần mà pit-tông thả tự do thêm vào.
:::

Còn nước lỏng? Hai nhiệt dung của nó là 74,5 và 75,3 J/(mol K). Hiệu là 0,8 chứ không phải 8,3, vì nước nóng lên thì hầu như không nở. Với chất lỏng và chất rắn trong bếp, bạn cứ viết một nhiệt dung và quên câu hỏi này đi. Với chất khí thì không được.

::: pitfall pit:acc-which-capacity (C nào đi với ΔU?)
Với khí lí tưởng, $\Delta U = n\,C_{V,\mathrm{m}}\,\Delta T$ đúng trên *mọi* đường, kể cả khi thể tích thay đổi. Chữ $V$ trong kí hiệu cho biết $C_V$ được đo thế nào, chứ không cho biết bạn được dùng nó ở đâu. Cũng vậy, $\Delta H = n\,C_{p,\mathrm{m}}\,\Delta T$ đúng trên mọi đường. Cái phụ thuộc vào đường đi là $q$: nó chỉ bằng đại lượng thứ nhất khi thể tích không đổi, và chỉ bằng đại lượng thứ hai khi áp suất không đổi.
:::

## Một kho cho bình hở {#sec:acc-enthalpy}

Phần lớn hoá học diễn ra trong bình hở. Ở đó áp suất là áp suất của căn phòng, và chất khí nào sinh ra hay mất đi cũng làm xê dịch không khí. Nếu ghi sổ bằng $U$, lần nào bạn cũng phải trừ đi phần công của không khí. Vì thế người ta dùng một kho thứ hai, trong đó công của không khí đã được tính sẵn: enthalpy $H = U + pV$ (@def:hea-enthalpy). @fig:acc-enthalpy so sánh hai cuốn sổ.

::: figure fig:acc-enthalpy {fig=p3-02-what-enthalpy-is-for width=0.96}
Hai cuốn sổ cho một sự việc ở áp suất không đổi. Ghi bằng $U$ thì có hai dòng. Ghi bằng $H$ thì nhiệt là toàn bộ cuốn sổ.
:::

Phần $pV$ thêm vào có nghĩa gì? Hãy nghĩ đến một khối khí nằm trong căn phòng đầy không khí. Muốn đặt nó vào đó, có người đã phải đẩy không khí ra khỏi thể tích $V$, và việc ấy tốn $pV$. Enthalpy là năng lượng của vật cộng với tiền mua chỗ cho nó. Ở áp suất không đổi,
$$ \Delta H = \Delta U + p\,\Delta V. $$ {#eq:acc-h-and-u}

Với chất rắn và chất lỏng, chỗ rất rẻ, nên $\Delta H$ và $\Delta U$ gần bằng nhau. Với chất khí thì $pV = nRT$. Nếu một phản ứng ở nhiệt độ không đổi sinh ra nhiều hơn số khí nó dùng $\Delta n_\mathrm{gas}$ mol, thì
$$ \Delta H = \Delta U + \Delta n_\mathrm{gas}\,RT. $$ {#eq:acc-dn-gas}

::: example ex:acc-boil-one-mole (Phần công ẩn trong hơi nước)
*Hệ.* 1 mol nước, 18 g, trong một chiếc nồi hở ở 100 °C và 1,013 bar. Nước sôi cho đến cạn.

*Những gì đi qua ranh giới.* Nhiệt từ bếp đi vào. Ở áp suất không đổi, nó là $\Delta H = \qty{40.65}{kJ}$. Công đi ra, vì hơi nước đẩy không khí.

*Công.* Ta coi hơi nước là khí lí tưởng và bỏ qua thể tích của chất lỏng:
$$ w = -p\,\Delta V = -RT = -\qty{8.314}{J/(mol.K)} \times \qty{373.1}{K} \times \qty{1}{mol} = \qty{-3.10}{kJ}. $$

*Kho.* $\Delta U = q + w = 40{,}65 - 3{,}10 = \qty{37.55}{kJ}$.

*Nhìn lại.* Thể tích của hơi nước thật và của nước lỏng là 30,14 L và 0,019 L [@nistfluid2026]. Chúng cho 3,05 kJ và 37,60 kJ, nên ở đây khí lí tưởng là đủ tốt. Khoảng 92 phần trăm nhiệt dùng để tách các phân tử ra khỏi nhau. 8 phần trăm còn lại đã đẩy không khí trong bếp đi chỗ khác (@fig:acc-boil).
:::

::: figure fig:acc-boil {fig=p3-02-boil-account width=0.95}
Sổ của 18 g nước sôi cạn. 30 L hơi nước lớn gấp 1600 lần chất lỏng, và không khí phải nhường chỗ cho chúng.
:::

::: example ex:acc-ammonia-shrinks (Một phản ứng được không khí giúp sức)
*Hệ.* 1 mol nitơ và 3 mol hydrogen trong một xi lanh có pit-tông thả tự do, ở 298 K. Chúng biến thành 2 mol ammonia. Đây là chuyện trên giấy: ở 298 K, phản ứng không tự bắt đầu nếu không có gì giúp nó.

*Nhiệt.* Ở áp suất không đổi, nó là $\Delta H = 2 \times (\qty{-45.90}{kJ}) = \qty{-91.80}{kJ}$ [@janaf1998].

*Khí.* Bốn mol còn hai, nên $\Delta n_\mathrm{gas} = -2$. Pit-tông đi vào, và không khí sinh công lên hệ:
$$ w = -\Delta n_\mathrm{gas}\,RT = +2 \times \qty{8.314}{} \times \qty{298.15}{}\;\mathrm{J} = \qty{+4.96}{kJ}. $$

*Kho.* $\Delta U = q + w = -91{,}80 + 4{,}96 = \qty{-86.84}{kJ}$.

*Nhìn lại.* Môi trường nhận 91,80 kJ nhiệt, tuy kho của hỗn hợp chỉ vơi đi 86,84 kJ. 4,96 kJ kia là của không khí đã đẩy vào (@fig:acc-ammonia).
:::

::: figure fig:acc-ammonia {fig=p3-02-ammonia-shrinks width=0.96}
Bốn mol khí còn hai. Không khí đẩy pit-tông vào, và phần công này lại ra ngoài dưới dạng nhiệt.
:::

::: check chk:two-heat-capacities
1. Một mol helium nóng thêm 20 K, một lần trong bình kín và một lần dưới pit-tông thả tự do. Mỗi lần cần bao nhiêu nhiệt? Lấy 12,5 J/(mol K) cho bình kín.
2. Trong mỗi trường hợp của câu 1, $U$ thay đổi bao nhiêu?
3. Với một chất khí ở 100 bar vẫn còn gần lí tưởng, $C_p$ có lớn hơn $C_V$ không? Ở đó hiệu của chúng có lớn hơn không?
4. Đá phấn bị nung nóng, và carbon dioxide thoát ra: CaCO₃ → CaO + CO₂. $\Delta H$ và $\Delta U$, cái nào lớn hơn?
5. Mùa đông, một người bạn sưởi không khí của một căn phòng 50 m³. Nên dùng nhiệt dung nào, và toàn bộ không khí ấm có ở lại trong phòng không?
:::

Bếp lửa, viên nước đá và viên sủi đều dùng một cửa cho nhiệt và một cửa cho công. Ở mục sau, ta đóng cửa của nhiệt lại. Khi ấy chiếc bơm ấm lên.
