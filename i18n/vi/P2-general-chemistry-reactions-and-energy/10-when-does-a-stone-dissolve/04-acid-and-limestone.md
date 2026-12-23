---
title: Lấy carbonate đi
source: content/P2-general-chemistry-reactions-and-energy/10-when-does-a-stone-dissolve/04-acid-and-limestone.md
source_hash: 113d387b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy thả một mảnh vỏ trứng luộc vào một cốc giấm miệng rộng, để hở. Nhớ đeo kính bảo hộ, vì bọt khí bắn ra những giọt nhỏ, và làm theo khung an toàn của @lab:sto-shell. Không bao giờ được đậy cốc, vì có khí thoát ra. Trong một phút mảnh vỏ phủ đầy bọt, và nó mỏng dần đi trong lúc bạn chờ. Vỏ trứng gần như toàn là đá vôi: trong 100 phần có khoảng 95 phần là calcite, phần còn lại chủ yếu là protein và nước [@athanasiadou2018]. Trong nước thường, cũng mảnh vỏ ấy nằm hàng tuần mà bạn chẳng thấy gì.

Trong giấm không có calcium, cũng không có carbonate. Tích số tan của calcite trong giấm vẫn như trong nước. Vậy acid không thay đổi định luật. Thế nó đã làm gì?

## Rò rỉ ở một phía {#sec:sto-leak}

Hãy đi theo một ion carbonate vừa rời vỏ trứng. Trong nước nó bơi quanh quẩn, và không sớm thì muộn cũng quay lại hòn đá. Trong giấm, nó gặp một ion oxonium trước. Carbonate là một base, và Chương 8 đã cho bạn biết một base làm gì với proton: nó nhận lấy. Bây giờ nó là hydrogencarbonate, $\ce{HCO3-}$. Nó nhận proton thứ hai rồi vỡ ra thành carbon dioxide và nước. Khí ấy ra khỏi cốc.

Ion carbonate đó không bao giờ quay về nữa. Ion calcium đi cùng nó đứng bên hòn đá chờ một ion đi kèm, mà không có ion nào. Hãy nhìn tích số: calcium thì có, còn carbonate gần như hết. $\Omega$ thấp hơn 1 rất nhiều. Hòn đá vẫn thả ra số ion như trước, nhưng số quay về ít hơn. Vậy nó cứ tan tiếp, và acid lại lấy luôn phần carbonate mới. @fig:sto-carbonate-taken cho thấy chỗ rò rỉ ấy.

::: figure fig:sto-carbonate-taken {fig=p2-10-carbonate-taken-away width=1}
Một hòn đá trong nước có acid. Một ion carbonate rời tinh thể, nhận một proton, rồi nhận thêm một proton nữa. Còn lại là một phân tử carbon dioxide, và nó bay đi ở dạng khí. Các ion calcium ở lại trong nước.
:::

::: reaction rxn:sto-acid (Đá vôi và acid)
$$
\ce{CaCO3(s) + 2H3O+(aq) -> Ca^2+(aq) + CO2(g) + 3H2O(l)}
$$
:::

::: example ex:sto-shell (Cần bao nhiêu giấm cho một gam vỏ trứng?)
Một gam vỏ trứng có 0,95 g calcite. Với \qty{100.09}{g/mol}, đó là 9,5 mmol. Mỗi đơn vị cần hai proton, vậy là 19 mmol.

Giấm ở Chương 2 có \qty{0.83}{mol/L} acetic acid. Vậy thể tích ít nhất là $19/0{,}83 = 23$ mL. Đây là một acid yếu, và lúc nào cũng gần như toàn bộ proton còn ở nguyên trên phân tử. Nhưng cứ mỗi proton bị carbonate lấy đi thì một proton mới lại ra thay, nên tất cả đều được tính.

Lượng khí cũng là 9,5 mmol, tức 0,42 g. Ở 25 °C và 1 bar nó chiếm 0,24 L: cả một cốc khí từ một mảnh vỏ trứng đặt vừa trên cái thìa.
:::

## Ở pH nào thì tan bao nhiêu? {#sec:sto-ph}

Rò rỉ không nhất thiết phải là mất hết. Giả sử có gì đó giữ cho nước ở một pH cố định, và toàn bộ carbonate đã tan đều ở lại trong nước. Bao nhiêu đá đi vào nước?

Từ $s$ mol đá có $s$ mol calcium. Còn $s$ mol kia thì chia cho ba dạng: $\ce{CO3^2-}$, $\ce{HCO3-}$ và $\ce{CO2}$. Chỉ dạng đầu tiên có mặt trong tích số. Gọi $\alpha$ là phần của nó. Khi đó $K_\mathrm{sp} = s \times \alpha s$, và
$$ s = \sqrt{\frac{K_\mathrm{sp}}{\alpha}}. $$ {#eq:sto-share}
Ở pH 12 gần như tất cả là carbonate, $\alpha$ gần bằng 1, và bạn gặp lại công thức cũ. Ở pH 7 cứ 2600 phần mới có một phần là carbonate, căn bậc hai của 2600 là 51, và đá tan nhiều hơn 51 lần.

Bạn tìm được $\alpha$ từ hai nấc của Chương 8. Theo @eq:pro-share, mỗi dạng bằng dạng trước nó nhân với $K_\mathrm{a}/h$. Vậy ba dạng tỉ lệ với nhau như $1$, $K_\mathrm{a1}/h$ và $K_\mathrm{a1} K_\mathrm{a2}/h^2$. Bảng dưới đây có kết quả. Trong chương này chúng ta lấy $\mathrm{p}K_\mathrm{a1} = 6{,}35$ và $\mathrm{p}K_\mathrm{a2} = 10{,}33$, từ cùng danh sách với các tích số tan [@ball1991]. Chương 8 lấy 6,37 cho giá trị đầu, từ một danh sách khác. Sự khác nhau ấy làm lượng đá tan lệch chưa đến 3 phần trăm.

| pH | phần của $\ce{CO3^2-}$ | calcite, mg trong mỗi lít |
| --- | --- | --- |
| 12 | 0,98 | 5,8 |
| 11 | 0,82 | 6,3 |
| 10 | 0,32 | 10 |
| 9 | 0,045 | 27 |
| 8 | $4{,}5 \times 10^{-3}$ | 85 |
| 7 | $3{,}8 \times 10^{-4}$ | 290 |
| 6 | $1{,}4 \times 10^{-5}$ | 1500 |

Chúng ta dừng ở 6. Thấp hơn nữa thì nước phải giữ nhiều carbon dioxide đến mức khí sủi ra thành bọt, và lúc đó không còn điểm dừng: đá tan cho đến khi hết đá hoặc hết acid.

Không phải thứ đá nào cũng để tâm đến pH. @fig:sto-against-ph có ba chất. Magnesium hydroxide cho ra $\ce{OH-}$, base mạnh nhất tồn tại được trong nước, và đường của nó dốc nhất. Kế đến là carbonate. Silver chloride thì chẳng hề nhận ra có acid. Vì sao? Chloride là base của một acid mạnh. Nó không nhận proton, nên không có chỗ rò rỉ.

::: figure fig:sto-against-ph {fig=p2-10-solubility-against-ph width=1}
Ba chất rắn trong nước có pH cố định. Tính ở 25 °C, coi như các ion không tác dụng lên nhau, với các hằng số của Cục Khảo sát Địa chất Mỹ [@ball1991].
:::

Vậy chỉ nhìn công thức là bạn nói được acid sẽ làm gì. Hãy hỏi ion âm là ion nào. Nếu nó là base của một acid yếu, như carbonate, hydroxide, fluoride hay phosphate, thì acid giúp chất rắn tan vào nước. Nếu nó là base của một acid mạnh, như chloride, bromide hay iodide, thì không.

::: example ex:sto-mgoh2 (Sữa magnesia)
Thứ sữa trắng trong lọ thuốc ấy là nước có lẫn magnesium hydroxide rắn, $K_\mathrm{sp} = 6{,}9 \times 10^{-12}$, loại một và hai. Trong nước tinh khiết
$$ s = \sqrt[3]{\frac{\qty{6.9}{} \times 10^{-12}}{4}} = \qty{1.2}{} \times 10^{-4}, $$
tức là 7 mg trong một lít. Hydroxide nhiều gấp đôi, $2{,}4 \times 10^{-4}$. Vậy pOH là 3,62, và theo @eq:pro-sum thì pH là 10,38.

Bây giờ hãy giữ nước ở pH 9. Hydroxide được giữ cố định ở $1{,}0 \times 10^{-5}$, và
$$ [\ce{Mg^2+}] = \frac{\qty{6.9}{} \times 10^{-12}}{(\qty{1.0}{} \times 10^{-5})^2} = \qty{0.069}{}. $$
Nhiều hơn gần sáu trăm lần. Dạ dày có pH thấp hơn 9 rất nhiều, nên ở đó thứ sữa này trong ra. Còn khi ở trong lọ thì nó là một base dịu, vì mỗi lúc chỉ có rất ít chất ấy tan.
:::

## Nước cũng lấy một phần {#sec:sto-pure}

Hãy nhìn nước tinh khiết thêm một lần nữa, vì ở đó chúng ta đã phạm một lỗi. @sec:sto-map cho $s = \sqrt{3{,}3 \times 10^{-9}} = 5{,}8 \times 10^{-5}$ với calcite, khoảng 6 mg trong một lít. Cách tính ấy đếm mỗi ion carbonate đúng như lúc nó rời hòn đá. Nhưng carbonate là một base, và chính nước cũng có thể cho nó một proton:
$$ \ce{CO3^2-(aq) + H2O(l) <=> HCO3-(aq) + OH-(aq)}. $$
Hằng số của phản ứng này là $K_\mathrm{w}/K_\mathrm{a2} = 10^{-14{,}00 + 10{,}33} = 2{,}1 \times 10^{-4}$, lớn hơn các nồng độ ở đây. Vậy phần lớn carbonate nhận lời mời ấy.

Gọi hydrogencarbonate là $y$. Khi đó hydroxide cũng bằng $y$, và carbonate còn lại là $y^2/(2{,}1 \times 10^{-4})$. Calcium là tổng của hydrogencarbonate và carbonate. Hãy thử các giá trị của $y$ cho đến khi calcium nhân carbonate bằng $3{,}3 \times 10^{-9}$. Ở $y = 8{,}0 \times 10^{-5}$, carbonate là $3{,}0 \times 10^{-5}$, calcium là $1{,}1 \times 10^{-4}$, và tích số đúng.

Vậy trong một lít có 11 mg tan chứ không phải 6 mg, và cuối cùng nước có pH 9,9 (@fig:sto-pure-water). Một mẩu đá vôi làm nước tinh khiết có tính base gần bằng xà phòng.

::: figure fig:sto-pure-water {fig=p2-10-calcite-pure-water width=1}
Một lít nước tinh khiết có calcite, và không có không khí. Mỗi ô vuông ứng với một phần triệu mol. Trong 110 ion carbonate đã rời hòn đá, 80 ion đã nhận một proton của nước.
:::

"Không có không khí" là một điều kiện mà không dòng sông nào và không ấm nước nào có được. Trong không khí có carbon dioxide, và carbon dioxide trong nước là một acid. Nó làm gì với một ngọn núi, đó là chuyện của mục sau.

::: check chk:acid-and-limestone
1. Chất nào trong số này tan trong acid tốt hơn trong nước: $\ce{BaCO3}$, $\ce{AgBr}$, $\ce{CaF2}$, $\ce{Fe(OH)3}$?
2. Mười gam vỏ trứng được cho vào 100 mL giấm của @ex:sto-shell. Vỏ có tan hết không?
3. Ở pH 8, phần của carbonate là $4{,}5 \times 10^{-3}$. Từ đó hãy tính $s$ cho calcite rồi so với bảng.
4. Vì sao pH của cốc giấm tăng lên trong khi vỏ trứng tan trong đó?
:::
