---
title: Bước biết quay ngược
source: content/T4-industrial-chemistry/06-sulfuric-acid/03-the-step-that-turns-back.md
source_hash: 8a3eaae9
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ khi có núi lửa, sulfur dioxide đã nằm cạnh oxygen của không khí, và hầu như không nhận chút nào. Đun nóng nó, đến một lúc nào đó thì nó nhận. Đun nóng thêm nữa thì trioxide lại tách ra. Có nhiệt độ nào mà cả hai điều đều tốt không?

## Nó đi được bao xa? {#sec:cnt-how-far}

$$ \ce{SO2 + 1/2 O2 <=> SO3} \qquad \Delta H^\circ = \qty{-98.9}{kJ/mol} $$ {#eq:cnt-middle-step}

Một mol rưỡi khí thành một mol. Vậy entropy giảm, 94,0 J/K cho mỗi mol. Một phản ứng toả nhiệt và mất entropy thì chạy khi lạnh, và quay ngược khi nóng (@sec:why-turning-point). Hai phần bằng nhau ở
$$ T_1 = \frac{\Delta H^\circ}{\Delta S^\circ} = \frac{\qty{98890}{J}}{\qty{94.0}{J/K}} = \qty{1052}{K}, $$ {#eq:cnt-turning}
tức 779 °C. Trên nhiệt độ ấy, hằng số cân bằng nhỏ hơn 1. Phép tính này coi như hai con số không thay đổi trên đường đi từ 25 °C. Tính với nhiệt dung của các khí ở 25 °C thì được 756 °C, và thế không phải là khác nhiều.

Nhưng chúng ta không đòi $K = 1$. Chúng ta đòi gần như tất cả. Gọi $x$ là *độ chuyển hoá*, tức phần sulfur dioxide đã thành trioxide. Khi ấy điều kiện cân bằng nói
$$ K = \frac{x}{1-x}\cdot\frac{1}{\sqrt{p_{\ce{O2}}/p^\circ}} . $$ {#eq:cnt-equilibrium}

::: figure fig:cnt-share-against-temperature {fig=t4-06-share-against-temperature width=1}
Bước ấy đi được bao xa, với một khí có 10 phần trăm sulfur dioxide và 11 phần trăm oxygen. Các đường cong được tính từ các bảng nhiệt và entropy, cho các khí lí tưởng.
:::

@fig:cnt-share-against-temperature là bản đồ của chương này. Ở 400 °C, bước ấy đi được đến 99 phần trăm. Ở 500 °C là 93, ở 600 °C là 70, và ở 700 °C chỉ còn 38 phần trăm. *Ở dưới đường cong, khí còn đi tiếp được. Ở trên nó, khí phải quay ngược lại.*

::: example ex:cnt-read-the-map (Hằng số nói gì ở 500 °C?)
Ở 500 °C, hằng số là $K = 50$. Hãy thử $x = 0{,}93$ cho khí của @fig:cnt-share-against-temperature.

*Oxygen còn lại.* Trong 100 mol khí, 9,3 mol dioxide đã dùng 4,65 mol oxygen. Còn lại 6,35 trong 95,35 mol, và ở 1 bar thì $p_{\ce{O2}} = 0{,}067$ bar.

*Thay vào.* $\dfrac{0{,}93}{0{,}07}\cdot\dfrac{1}{\sqrt{0{,}067}} = 13{,}3\times3{,}87 = 51$. Thế là đủ gần 50, vậy 93 phần trăm là đúng.

*Nhìn lại.* Khi cân bằng, cứ 14 phân tử thì một vẫn là dioxide. Thừa số $1/\sqrt{p}$ là lí do vì sao thêm oxygen thì có lợi, và vì sao chỉ lợi một chút.
:::

## Có đẩy nó được không? {#sec:cnt-can-we-push}

Có ba thứ dời được đường cong. Thứ nhất là áp suất. Ở 10 bar, bước ấy đạt 98 phần trăm ở 500 °C thay cho 93. Ammonia sống nhờ cách này. Ở đây, phần lớn khí là nitơ chỉ chạy theo, và phải nén tất cả chỗ ấy. Lợi thì ít, vì bước này vốn đã tốt, nên các nhà máy chạy nó ở áp suất bằng 1 đến 2 lần áp suất của không khí [@wikipediacontactprocess2026]. Thứ hai là hỗn hợp.

::: figure fig:cnt-move-the-gas {fig=t4-06-move-the-gas width=1 interactive=cnt-move-the-gas}
Ba khí có không khí và những lượng sulfur dioxide khác nhau. Khí ít dioxide có nhiều oxygen hơn cho mỗi phân tử, nên nó đi xa hơn. Trên màn hình, bạn dời hai phần ấy và đọc độ chuyển hoá ở một nhiệt độ. Đây là một mô hình tính ra.
:::

@fig:cnt-move-the-gas cho thấy cách ấy làm được ít đến đâu. Giảm dioxide còn một nửa thì độ chuyển hoá ở 600 °C đi từ 70 lên 76 phần trăm. Mà khí loãng thì cần ống to hơn và tháp to hơn cho cùng lượng acid.

Vậy thứ ba là nhiệt độ, và nó dời độ chuyển hoá nhiều hơn cả hai thứ kia. Sao không chạy ở 200 °C, nơi bản đồ ghi 100 phần trăm?

## Quá lạnh cũng tệ như quá nóng {#sec:cnt-too-cold}

Bản đồ nói đi được bao xa. Nó không nói gì về việc đi nhanh đến đâu. Hai chất khí ở 200 °C có thể đi hết con đường, và chúng sẽ cần nhiều năm.

::: figure fig:cnt-melt-on-a-grain {fig=t4-06-melt-on-a-grain width=1}
Từ tầng xúc tác đến chỗ của phản ứng. Hạt xúc tác đầy lỗ xốp, và một lớp màng mỏng nóng chảy phủ lên thành của chúng. Các chất khí tan vào màng, gặp vanadium ở đó rồi rời đi dưới dạng trioxide. Hình vẽ không theo tỉ lệ.
:::

Và chất xúc tác có cái sàn của riêng nó. Nó trông như một hạt khô, nhưng lại làm việc như một chất lỏng (@fig:cnt-melt-on-a-grain). Vanadium oxide tan trong các sulfate kim loại kiềm nóng chảy, thành một lớp màng mỏng trên thành các lỗ xốp [@wikipediavanadiumoxide2026]. Dưới khoảng 420 °C, vanadium đổi sang một dạng có số oxi hoá +4 và chất xúc tác ngừng lại. Trên khoảng 620 °C, nó bắt đầu hỏng. Vậy cửa sổ hẹp, *khoảng 420 đến 620 °C*, và cả hai bức tường đều là của chất xúc tác.

::: figure fig:cnt-why-not-200 {fig=t4-06-why-not-200 width=1}
Bao xa và bao nhanh trong một bức hình. Đường đi xuống là tính ra. Đường đi lên là một mô hình với năng lượng hoạt hoá do chúng tôi tự nghĩ ra, 90 kJ/mol, để cho thấy hình dáng. Các phần màu xám là những nhiệt độ mà chất xúc tác không làm việc.
:::

Hãy nhìn @fig:cnt-why-not-200. Ở 200 °C, mô hình chậm hơn ở 420 °C trên một nghìn lần. Ở 600 °C nó nhanh, nhưng dừng ở 70 phần trăm. *Nhà máy muốn bắt đầu khi nóng, lúc việc chạy nhanh, và kết thúc khi lạnh, lúc nó đi được xa.* Một dòng khí có làm được cả hai không?

::: check chk:the-step-that-turns-back
1. Một khí ở 500 °C có độ chuyển hoá 80 phần trăm. Nó còn đi tiếp được không? Còn ở 600 °C?
2. Có người tìm ra một chất xúc tác làm việc ở 350 °C. Nó thay đổi gì trong bản đồ, và gì trong nhà máy?
3. Một chất xúc tác làm cho đường đến trioxide nhanh hơn một triệu lần. Vì sao nó không dời đường cong?
:::
