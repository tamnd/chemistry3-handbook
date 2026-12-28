---
title: Đốt nó trong một cái hộp
source: content/B2-metabolism-and-bioenergetics/01-a-calorie-on-the-table/01-burn-it-in-a-box.md
source_hash: f030c06b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái hộp kín và một ít nước {#sec:nut-box}

Làm sao đo được nhiệt của một đám cháy? Không thể cắm nhiệt kế vào đó. Ngọn lửa của cây nến và của một ngôi nhà đang cháy có thể có cùng nhiệt độ, nhưng không cho cùng một lượng nhiệt. Ở Tập P2 bạn đã gặp lối ra: để nhiệt đi vào nước, rồi nhìn nước (@eq:hea-cup). Ở đó một cái cốc xốp là đủ. Với một đám cháy thì cần cái cốc tốt hơn, vì không được để khói mang theo một phần nhiệt mà thoát ra.

@fig:nut-bomb vẽ cái máy người ta dùng. Tên của nó là bom nhiệt lượng, và cái tên nghe đáng sợ hơn đồ vật. "Bom" ở đây là một cái bình nhỏ bằng thép dày, có nắp. Trong bình có một mẩu chất đã cân, và oxygen thì nhiều hơn mức cần. Quanh bình là nước, một que khuấy giữ cho nước luôn chuyển động, và một nhiệt kế tốt đo nước ấy. Một lớp vỏ dày ngăn máy với căn phòng.

::: figure fig:nut-bomb {fig=b2-01-field-bomb width=1}
Một bom nhiệt lượng bổ đôi. Thứ gì ở trong thép thì ở lại đó, chỉ có nhiệt đi ra. Hình này để xem: đây là máy của phòng thí nghiệm, và sách này không chỉ cách vận hành.
:::

Chất cháy, và không có gì rời khỏi bình thép. Carbon dioxide không ra được, nước cũng không. Chỉ nhiệt đi qua thành bình. Cái hộp cùng với nước của nó ấm lên $\Delta T$, và nếu nhiệt dung của nó là $C$ thì nhiệt là $C\,\Delta T$. *Làm sao biết $C$?* Người ta đốt một chất đã biết nhiệt cháy, hoặc đun hộp bằng dòng điện rồi đếm số jun.

Giả sử một máy có $C = 10{,}0$ kJ/K, một con số tròn do chúng tôi đặt ra. Một gam glucose cháy trong đó, và nhiệt kế lên 1,56 K. Vậy một gam đã cho 15,6 kJ. Hãy để ý nhiệt kế nhích lên ít đến mức nào. Vì thế người làm việc này đọc đến phần nghìn độ.

Có một điểm nhỏ cho người đọc kĩ. Bình đóng kín, nên khí bên trong không đẩy lùi được thứ gì. Một hạt cháy ngoài trời thì cháy ở áp suất không đổi. Hai lượng nhiệt ấy khác nhau chút ít nếu phản ứng làm thay đổi số phân tử khí (@sec:hea-constant-pressure). Với glucose, sáu phân tử khí đi vào và sáu phân tử đi ra, nên không có khác biệt. Với chất béo của chương này, khác biệt chưa đến 0,2 phần trăm. Các bảng số liệu đã hiệu chỉnh điều đó rồi.

## Từ mol đến gam {#sec:nut-mole-to-gram}

Nhà hoá học đếm bằng mol, còn gói thực phẩm đếm bằng gam. Muốn đổi từ cách này sang cách kia, hãy chia cho khối lượng mol $M$:

$$ h = \frac{|\Delta_\mathrm{c} H|}{M} . $$ {#eq:nut-per-gram}

Ở đây $\Delta_\mathrm{c} H$ là enthalpy đốt cháy của một mol. Nó âm, vì nhiệt đi ra. Trên gói thực phẩm không ai ghi dấu trừ, nên $h$ chỉ là độ lớn, tính bằng kJ/g.

::: example ex:nut-per-gram (Đường và chất béo, tính cho một mol và cho một gam)
Một mol glucose rắn cho 2805 kJ [@nistglucose2026] và nặng 180,16 g. Một mol palmitic acid (axit panmitic), một mảnh có trong hầu hết các chất béo, cho 9978 kJ [@nistpalmitic2026] và nặng 256,42 g. Trong cả hai trường hợp, nước cuối cùng ở thể lỏng.

- Glucose: $2805/180{,}16 = 15{,}6$ kJ/g.
- Palmitic acid: $9978/256{,}42 = 38{,}9$ kJ/g.

*Có hợp lí không?* Tính cho một mol, palmitic acid cho gấp 3,6 lần glucose. Tính cho một gam thì gấp 2,5 lần. Một phần của khoảng cách ấy chỉ là do kích thước: phân tử của nó lớn hơn. Phần còn lại là thật, và ta phải giải thích.
:::

::: figure fig:nut-mole-gram {fig=b2-01-per-mole-per-gram width=1}
Bốn chất, tính cho một mol và cho một gam. Thứ tự ở hai bên không giống nhau. Dữ liệu: NIST Chemistry WebBook [@nistglucose2026; @nistpalmitic2026; @nistethanol2026; @nistalanine2026]. Các giá trị cho một gam được tính bằng @eq:nut-per-gram.
:::

@fig:nut-mole-gram có thêm hai chất. Ethanol (etanol) là chất cồn trong rượu vang. Alanine (alanin) là một trong các amino acid (axit amin), và trong chương này nó đại diện cho protein (chất đạm). Tính cho một mol, alanine hơn ethanol. Tính cho một gam, nó thua xa. *Vậy con số nào cho biết một nhiên liệu đáng giá bao nhiêu?* Điều đó tuỳ câu hỏi. Nếu bạn đếm phân tử, hãy lấy mol. Nếu bạn vác nhiên liệu trên lưng, hãy lấy gam.

## Phải đếm cả oxygen {#sec:nut-oxygen-counts}

Vì sao một gam chất béo cho gấp 2,5 lần một gam đường? Người ta hay trả lời rằng chất béo chứa nhiều năng lượng hơn. Đó không phải là câu trả lời. Nó chỉ nói lại đúng điều đang hỏi, mà lại còn không đúng. Ở Tập P2 bạn đã thấy nhiệt của một đám cháy thuộc về *cặp* nhiên liệu và oxygen (@sec:hea-cheap-bond). Các cặp electron của $\ce{O2}$ là những cặp yếu. Sau khi cháy, chúng thành những cặp mạnh, trong carbon dioxide và trong nước.

Vậy hãy đếm oxygen. Hãy nhìn hai công thức:

- glucose, $\ce{C6H12O6}$, cần 6 phân tử $\ce{O2}$, vì chất này tự mang theo sáu nguyên tử oxygen;
- palmitic acid, $\ce{C16H32O2}$, cần 23, vì chỉ mang theo hai.

::: figure fig:nut-oxygen {fig=b2-01-where-the-oxygen-counts width=1}
Một gam glucose và một gam palmitic acid trước khi cháy. Oxygen mà chất đã có thì nằm trong ô của chất, còn oxygen phải lấy từ không khí thì đứng bên cạnh. Diện tích tỉ lệ với khối lượng.
:::

Trong một gam glucose, hơn một nửa khối lượng là oxygen, 53 phần trăm. Số oxygen này đã tạo xong những liên kết mạnh của mình, với carbon (cacbon) và với hydrogen (hiđro). Có thể nói rằng đường đã cháy một nửa trước khi bạn châm lửa. Trong palmitic acid, oxygen chiếm 12 phần trăm, và gần như mọi việc còn ở phía trước. Một gam chất này lấy từ không khí 90 phần nghìn mol $\ce{O2}$, còn một gam glucose lấy 33.

::: example ex:nut-heat-of-oxygen (Không tính cho một gam nhiên liệu, mà cho một mol oxygen)
Hãy chia nhiệt cho số mol $\ce{O2}$ đã dùng.

- Glucose: $2805/6 = 468$ kJ cho mỗi mol $\ce{O2}$.
- Palmitic acid: $9978/23 = 434$ kJ.
- Ethanol: $1368/3 = 456$ kJ.
- Alanine, với 3,75 $\ce{O2}$: $1621/3{,}75 = 432$ kJ.

Tính cho một gam, chất tốt nhất và chất kém nhất trong bốn chất chênh nhau 2,5 lần. Tính cho một mol oxygen, chúng chênh nhau 8 phần trăm. *Có hợp lí không?* Với mười nhiên liệu, Tập P2 tìm được độ dốc 418 kJ cho mỗi mol $\ce{O2}$, khi nước ở thể hơi (@fig:hea-heat-per-oxygen). Ở đây nước ở thể lỏng, nên con số lớn hơn một chút.
:::

Phép tính nhỏ này có ích nhất trong chương. Nó nói: *nếu biết bao nhiêu oxygen đã mất đi thì gần như biết nhiệt, và không cần biết nhiên liệu là gì.* Hãy nhớ điều đó cho đến @sec:nut-gas-and-heat. Với một hỗn hợp thức ăn, ta sẽ dùng 460 kJ cho một mol $\ce{O2}$.

::: check chk:nut-which-fuel
@fig:nut-check-fuel có ba chất, mỗi chất có hai nguyên tử carbon: ethane (etan), ethanol và acetic acid (axit axetic). Bạn không cần bảng nào.

1. Để cháy hết, một phân tử của mỗi chất cần bao nhiêu phân tử $\ce{O2}$?
2. Tính cho một gam, chất nào cho nhiều nhiệt nhất, và chất nào ít nhất?
3. Hãy lấy 440 kJ cho một mol $\ce{O2}$ và ước lượng ba lượng nhiệt cho một gam. Các khối lượng mol là 30,07; 46,07 và 60,05 g/mol.
:::

::: figure fig:nut-check-fuel {fig=b2-01-check-which-fuel width=0.9}
Cho @chk:nut-which-fuel. Ba chất, mỗi chất có hai nguyên tử carbon. Từ trái sang phải, chúng mang theo không, một và hai nguyên tử oxygen.
:::
