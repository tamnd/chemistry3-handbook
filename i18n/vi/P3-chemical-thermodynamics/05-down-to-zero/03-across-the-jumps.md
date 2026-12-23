---
title: Qua các bước nhảy
source: content/P3-chemical-thermodynamics/05-down-to-zero/03-across-the-jumps.md
source_hash: afabdcf0
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 395,52 K, trong nhiệt lượng kế có chuyện lạ. Bộ đốt nóng cứ chạy, chạy mãi, còn nhiệt kế thì đứng yên. Ba nhà khoa học đưa 18 000 J vào mỗi mol, và nhiệt độ không nhúc nhích [@furukawa1951]. Làm sao tìm entropy của một đợt nhiệt không có $\mathrm{d}T$?

## Bước nhảy là phần dễ nhất {#sec:low-jump}

Nó dễ hơn mọi thứ trước đó. Ta chỉ cần đến tích phân vì nhiệt độ thay đổi. Ở đây nhiệt độ đứng yên, nên bạn chỉ chia một lần.

::: example ex:low-melt (Benzoic acid nóng chảy)
Tinh thể nóng chảy ở 395,52 K và nhận 18,00 kJ/mol. Vậy entropy của nó nhảy lên một đoạn
$$ \frac{\qty{18000}{J/mol}}{\qty{395.52}{K}} = \qty{45.51}{J/(mol K)}. $$
Trước bước nhảy, tinh thể có 215,19 J/(mol K), là tổng tính từ không. Sau bước nhảy, chất lỏng có $215{,}19 + 45{,}51 = 260{,}70$ J/(mol K). *Con số này chắc đến đâu?* Người ta biết lượng nhiệt với sai số 100 J/mol, nên biết bước nhảy với sai số 0,25 J/(mol K). Riêng một đợt này đem theo nhiều sai số hơn tất cả các đợt nhỏ trước nó.
:::

::: figure fig:low-melt-jump {fig=p3-05-jump-at-melting width=1}
Entropy của benzoic acid quanh điểm nóng chảy. Bước nhảy không có bề rộng. Chất lỏng đi tiếp dốc hơn một chút, vì nhiệt dung của nó lớn hơn.
:::

Mà vì sao entropy lại nhảy? Các phân tử của tinh thể có chỗ ngồi. Trong chất lỏng thì không. Ở cùng một nhiệt độ, với cùng tốc độ của các phân tử, bỗng nhiên có nhiều cách tồn tại hơn hẳn.

## Cầu thang của một chất {#sec:low-stairs}

Bây giờ bạn đã có đủ dụng cụ, và có thể đi từ không lên đến chất khí. @fig:low-stairs làm việc ấy cho hai chất. Một chất là nước. Chất kia là butadiene, $\ce{C4H6}$, nguyên liệu làm cao su tổng hợp. Năm 1945, một nhóm ở Washington đo nó từ 15 K trở lên, khi nó là tinh thể, là chất lỏng và là chất khí [@scott1945].

::: figure fig:low-stairs {fig=p3-05-stairs-of-entropy width=1 interactive=p3-stairs-of-entropy}
Hai cầu thang, cho một mol ở áp suất của không khí. Các đoạn dốc là diện tích, còn các bậc là nhiệt chia cho một nhiệt độ. Trong hình động, bạn làm cả hai chất ấm lên. Tính từ [@scott1945; @iapws2009; @cox1989; @webbook2026].
:::

Hãy đọc cầu thang của butadiene từ bên trái. Trên đường lên 164,24 K, tinh thể gom được 85,2 J/(mol K). Nó nóng chảy và được thêm 48,6. Chất lỏng ấm lên đến −4,4 °C và được 52,8. Nó sôi và được 83,6. Chất khí ở trên chất lỏng đang sôi có 270 J/(mol K). Hơn hai phần ba của số ấy đi vào khi chất này ở thể lỏng hoặc đang chuyển thể.

Hãy nhìn đầu bên trái của nước. Đường cong của nó không bắt đầu ở không. Nó bắt đầu ở 3,4. Bộ đốt nóng không tìm ra phần 3,4 này, và ở mục tiếp theo ta sẽ nói ai tìm ra.

## Sôi thì chất nào cũng tốn gần như nhau {#sec:low-trouton}

Trong cầu thang còn một điều bất ngờ thứ hai. Bậc sôi của butadiene là 84. Của argon là 74, và của benzene là 87. Mấy chất này chẳng giống gì nhau. Argon sôi ở 87 K, benzene ở 353 K. @fig:low-trouton có mười hai chất lỏng.

::: figure fig:low-trouton {fig=p3-05-boiling-jumps-alike width=1}
Bước nhảy của entropy ở điểm sôi thường. Nhiều chất lỏng nằm trong một dải từ 72 đến 87 J/(mol K). Tính từ nhiệt và nhiệt độ của [@webbook2026; @scott1945].
:::

Đó là quy tắc Trouton, và bạn có thể nói được vì sao nó đúng. Chất khí có nhiều chỗ đến mức riêng chỗ trống đã quyết định tất cả. Một mol khí ở áp suất của không khí có gần cùng một chỗ trống, dù phân tử của nó là gì. Còn các chất lỏng thì giống nhau ở chỗ gần như không có chỗ trống. Vậy đường từ lỏng sang khí gần như dài bằng nhau với mọi chất.

Quy tắc này tiện để ước lượng. Hexane sôi ở 69 °C, tức là 342 K. Vậy nhiệt hoá hơi của nó phải vào khoảng $85 \times 342 = 29\,000$ J/mol. Giá trị đo được là 28,9 kJ/mol.

Chỗ quy tắc này sai còn đáng giá hơn. Nước có 109, methanol 104 và ammonia 97. Các phân tử của chúng giữ nhau bằng liên kết hydrogen, mà liên kết hydrogen thì có hướng. Vậy những chất lỏng này trật tự hơn các chất lỏng khác, và bậc lên chất khí cao hơn. Ở đầu kia là hydrogen với 44 và helium với 19. Chúng sôi gần không kelvin đến mức chất khí của chúng cũng có ít chỗ trống, và các quy tắc lượng tử bắt đầu có phần.

## Một vòng đi để kiểm tra định luật {#sec:low-test}

Định luật thứ ba nói rằng mọi tinh thể hoàn hảo xuất phát ở cùng một độ cao. Làm sao kiểm tra điều đó, khi không ai đứng được ở 0 K mà nhìn?

Bạn đi một vòng. Thiếc có hai dạng tinh thể. Thiếc trắng là thứ kim loại mà bạn biết. Thiếc xám là dạng bền ở chỗ lạnh. @fig:low-round-trip vẽ đường đi. Bắt đầu với thiếc xám ở gần không kelvin. Làm nó ấm lên đến 25 °C, và đếm diện tích của nó. Cho nó biến thành thiếc trắng ở 25 °C, và tìm entropy của biến đổi này từ nhiệt và năng lượng Gibbs. Rồi làm lạnh thiếc trắng trở về không, và đếm diện tích của nó theo chiều ngược lại. Nếu định luật đúng, bạn trở về đúng độ cao lúc xuất phát.

::: figure fig:low-round-trip {fig=p3-05-third-law-test width=1}
Vòng đi với thiếc, tính bằng J/(mol K). Ba cạnh là số đo. Cạnh thứ tư ở 0 K, và định luật nói nó bằng không.
:::

::: example ex:low-tin (Vòng đi có khép kín không?)
Năm 1923, Gilbert Lewis và Merle Randall có trong tay các phép đo của Brønsted cho vòng này [@lewis1923, page 450]. Chúng tôi đã đổi chúng từ calo sang jun.

| Chặng | Entropy, J/(mol K) |
| ----- | --- |
| thiếc xám, ấm lên từ gần không đến 25 °C | +38,6 |
| từ xám sang trắng ở 25 °C, tính từ nhiệt và năng lượng Gibbs | +7,8 |
| thiếc trắng, lạnh đi từ 25 °C về gần không | −46,7 |

Tổng là −0,3 J/(mol K). *Như thế là chưa đến một phần trăm của các cạnh dài.* Vậy hai tinh thể có cùng entropy ở 0 K, trong phạm vi sai số của phép đo.
:::

::: figure fig:low-two-tins {fig=p3-05-two-crystals-one-element width=1}
Hai tinh thể của thiếc, hai đường cong, một điểm xuất phát. Hai đầu mút là số đo. Hình dạng ở giữa được vẽ bằng một mô hình đơn giản của tinh thể.
:::

Hãy để ý một chi tiết, vì nó dạy ta một điều. Giá trị tốt nhất cho thiếc trắng ngày nay là 51,2 J/(mol K) [@robie1995], còn Lewis và Randall có 46,7. Con số của họ nhỏ quá một phần mười. Vậy mà vòng đi vẫn khép. Nếu cả hai tinh thể được đo bằng cùng một nhiệt kế, và đầu lạnh được phỏng đoán theo cùng một cách cho cả hai, thì hai sai số gần như bằng nhau, và chúng mất đi khi ta lấy hiệu.

Một vòng với thiếc thì chưa đủ cho một định luật. Lewis và Randall kể ra nhiều vòng nữa, với lưu huỳnh, với chlorine, với các muối của bạc và chì. Phần lớn đều khép. Những vòng không khép còn đáng chú ý hơn, và chúng là chuyện tiếp theo.

::: check chk:low-stairs
1. @fig:low-check-stairs có cầu thang của một chất chưa biết. Hãy đọc ra điểm nóng chảy, nhiệt nóng chảy và nhiệt hoá hơi của nó.
2. Với gần như mọi chất, bước nhảy nào lớn hơn, lúc nóng chảy hay lúc sôi? Vì sao?
3. Hãy ước lượng nhiệt hoá hơi của một chất lỏng sôi ở 127 °C và không có liên kết hydrogen.
4. Ở @ex:low-tin, dòng giữa sẽ là 0 nếu biến đổi ấy không có nhiệt và không có năng lượng Gibbs. Khi ấy bạn sẽ nói gì về hai diện tích?
:::

::: figure fig:low-check-stairs {fig=p3-05-check-stairs width=1}
Cho @chk:low-stairs. Entropy của một mol của một chất tưởng tượng.
:::
