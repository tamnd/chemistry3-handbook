---
title: Từ gam sang lít
source: content/S15-moles-and-equations/10-moles-of-gas/02-from-grams-to-litres.md
source_hash: 33f5c30f
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái cân cho số gam, còn chất khí thì chiếm số lít. Làm sao đi từ bên này sang bên kia? Không nhảy một bước được. Bạn đi qua số mol, như với mọi thứ trong tập sách này.

## Lối đi cuối cùng trên bản đồ {#sec:lit-last-road}

Tấm bản đồ của Chương 3 có số mol ở giữa. Từ đó một lối dẫn đến số gam và một lối dẫn đến số hạt. Bây giờ lối thứ ba mở ra.

::: figure fig:lit-map-with-the-gas-road {fig=s15-10-map-with-the-gas-road width=1}
Tấm bản đồ có lối đi cho chất khí. Đi từ giữa ra ngoài thì nhân, đi từ ngoài về giữa thì chia.
:::

::: law law:lit-volume (Thể tích của một chất khí) {lean="none: một sự thật từ kinh nghiệm, đúng đến khoảng một phần trăm với các khí của không khí"}
Thể tích $V$ của một chất khí bằng số mol $n$ nhân với thể tích của một mol:
$$ V = n \times V_\mathrm{m}, \qquad V_\mathrm{m} = \qty{24.79}{L/mol} \text{ ở 25 °C và 1 bar.} $$ {#eq:lit-volume}
:::

Bằng lời: tôi có bao nhiêu mol, và chừng ấy là bao nhiêu khối 24,8 L?

::: example ex:lit-soda (Khí từ 5,0 g baking soda)
**Đã biết gì.** Phép tính của Chương 6 cho 2,62 g carbon dioxide. Khối lượng mol của nó là 44,01 g/mol.

**Bằng lời.** 2,62 g là bao nhiêu mol? Rồi cứ mỗi mol là 24,79 L.

**Với đơn vị.**
$$ n = \frac{\qty{2.62}{g}}{\qty{44.01}{g/mol}} = \qty{0.0595}{mol}, \qquad V = \qty{0.0595}{mol} \times \qty{24.79}{L/mol} = \qty{1.48}{L}. $$

**Tính nhẩm.** 0,06 × 25 = 1,5.

**Câu trả lời.** Khí này cần khoảng một lít rưỡi, bằng một cái chai to. Còn baking soda chỉ là một thìa.
:::

::: figure fig:lit-soda-in-litres {fig=s15-10-soda-in-litres width=0.95}
Từ một thìa chất rắn sinh ra lượng khí mà một cái chai to mới chứa hết. Khí được vẽ bằng nét đứt, không có thành chai, vì không ai đóng kín một cái chai trên nó.
:::

Bây giờ bạn hiểu vì sao baking soda và giấm không bao giờ vào chung một cái chai đóng kín. Một lít rưỡi khí sẽ chen vào một chỗ đã đầy. Chai vỡ tung.

Bạn có đoán cái chai to không? Nhiều người đoán cái cốc. Chất khí loãng đến mức một khối lượng nhỏ cũng chiếm một chỗ lớn. @fig:lit-grams-to-litres để bạn thử với những khối lượng khác và những chất khí khác.

::: figure fig:lit-grams-to-litres {fig=s15-10-grams-to-litres width=1 interactive=grams-to-litres}
Từ gam sang mol và từ mol sang lít, ở 25 °C và 1 bar. Trong hình là carbon dioxide với 1, 5 và 44 g. Các khối lập phương vẽ cùng một tỉ lệ.
:::

## Một lít trên cái cân {#sec:lit-one-litre}

Hãy đảo câu hỏi lại. Một lít của một chất khí nặng bao nhiêu? Một mol có khối lượng $M$ và chiếm thể tích $V_\mathrm{m}$. Vậy hãy chia.

$$ \rho = \frac{M}{V_\mathrm{m}} $$ {#eq:lit-density}

Kí hiệu $\rho$ là chữ Hi Lạp, đọc là "rô". Nó chỉ khối lượng riêng, tức khối lượng của mỗi lít.

::: example ex:lit-density-of-co2 (Một lít carbon dioxide)
**Bằng lời.** 44 g nằm trong khoảng 25 L. Trong một lít có bao nhiêu?

**Với đơn vị.**
$$ \rho = \frac{\qty{44.01}{g/mol}}{\qty{24.79}{L/mol}} = \qty{1.78}{g/L}. $$

**Tính nhẩm.** 44/25 nhỏ hơn 2 một chút.

**So sánh.** Giá trị đo được là 1,784 g/L [@webbook2026]. Một lít nước có khoảng 1000 g, tức gấp 560 lần.
:::

::: example ex:lit-room (Không khí trong một căn phòng)
**Đã biết gì.** Căn phòng dài 4 m, rộng 4 m và cao 2,5 m. Một mol không khí có 28,97 g. Mục sau cho biết con số này từ đâu ra.

**Thể tích.** 4 m × 4 m × 2,5 m = 40 m³, tức 40 000 L.

**Sang mol.** 40 000 L chia cho 24,79 L/mol là 1614 mol.

**Sang gam.** 1614 mol × 28,97 g/mol = 46 800 g, tức 47 kg.

**Tính nhẩm.** 40 000/25 = 1600, và 1600 × 30 = 48 000.

**Câu trả lời.** Không khí trong phòng nặng bằng một đứa trẻ đã lớn. Bạn không cảm thấy nó, vì nó ở mọi phía quanh bạn.
:::

::: example ex:lit-magnesium (Khí từ một mẩu kim loại tí hon)
**Đã biết gì.** Trong phòng thí nghiệm của trường, 0,050 g magnesium (magie) phản ứng với thật nhiều acid. Phương trình là Mg + 2 H⁺ → Mg²⁺ + H₂.

**Sang mol.** 0,050 g chia cho 24,31 g/mol là 0,00206 mol Mg.

**Đi ngang qua phương trình.** Một Mg cho một H₂, vậy có 0,00206 mol H₂.

**Sang lít.** 0,00206 mol × 24,79 L/mol = 0,051 L, tức 51 mL.

**Câu trả lời.** Một mẩu kim loại nhẹ bằng hai hạt gạo cho một li nhỏ đầy khí. Đây là phép tính trên giấy. Hydrogen cháy và có thể nổ, và không ai điều chế hydrogen ở nhà.
:::

::: figure fig:lit-liquid-to-gas {fig=s15-10-liquid-to-gas width=0.9}
Một mol nước ở dạng lỏng, 18 mL, và ở dạng hơi tại 100 °C và 1,013 bar, 30,1 L [@webbook2026]. Hai khối vẽ cùng một tỉ lệ. Hơi nước cần chỗ gấp khoảng 1700 lần.
:::

## Hệ số cũng đếm số lít {#sec:lit-litres-to-litres}

Với chất khí có một lối ngắn, và lối này không cần đến mol. Các hệ số của phương trình đếm phân tử. Thể tích bằng nhau thì có số phân tử bằng nhau. Vậy các hệ số cũng đếm số lít, nếu mọi chất khí có cùng nhiệt độ và cùng áp suất.

::: figure fig:lit-litres-to-litres {fig=s15-10-litres-to-litres width=1}
2 H₂ + O₂ → 2 H₂O, một lần bằng phân tử và một lần bằng lít. Hộp thứ ba dành cho hơi nước, và hơi nước thì nóng. Cả ba chất khí phải có cùng nhiệt độ và cùng áp suất.
:::

::: example ex:lit-burn-hydrogen (Số lít mà không cần mol)
**Câu hỏi.** Cần bao nhiêu lít oxygen để đốt cháy 2 L hydrogen? Cả hai khí ở 25 °C và 1 bar.

**Phương trình.** 2 H₂ + O₂ → 2 H₂O.

**Bằng lời.** Hai phân tử H₂ cần một phân tử O₂. Vậy hai lít H₂ cần một lít O₂.

**Câu trả lời.** 1 L.

**Kiểm tra bằng mol.** 2 L là 0,0807 mol H₂. Chúng cần 0,0403 mol O₂, và chừng ấy là 1,00 L.

**Một lời nhắc.** Nước sinh ra ở 25 °C phần lớn là nước lỏng. Chất lỏng không theo quy tắc này, vì vậy đừng viết "2 L nước". Bài này cũng chỉ dành cho giấy bút: hỗn hợp của hai khí này nổ.
:::

Cách này chỉ dùng được cho số lít khí. Nó không dùng được cho số gam, và Chương 6 đã cho thấy vì sao.

::: check chk:from-grams-to-litres
1. 4,4 g CO₂ ở 25 °C và 1 bar là bao nhiêu lít?
2. Hãy điền các chỗ trống trong @fig:lit-check-volume.
3. N₂ + 3 H₂ → 2 NH₃. 5 L nitơ đi với bao nhiêu lít hydrogen, ở cùng nhiệt độ và cùng áp suất?
:::

::: figure fig:lit-check-volume {fig=s15-10-check-volume width=0.95}
Dùng cho câu hỏi thứ hai. Mọi chất khí ở 25 °C và 1 bar.
:::
