---
title: Khi tầng hạt bắt đầu lơ lửng
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/06-when-the-bed-begins-to-float.md
source_hash: e932bbc3
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ đầu đến giờ, nước đi xuống qua cát. Bây giờ hãy đảo lại và cho nước đi từ dưới lên, lúc đầu thật chậm.

## Sức đẩy bằng trọng lượng {#sec:pum-push-weight}

Nước mất áp suất trên đường đi lên. Vì thế áp suất ở dưới tầng hạt cao hơn ở trên, và tầng hạt bị đẩy lên. Chừng nào sức đẩy còn nhỏ thì không có gì nhúc nhích, vì trọng lượng của cát giữ nó lại. Cho thêm nước thì sức đẩy lớn lên. Ở một tốc độ nào đó, nó bằng trọng lượng. Rồi sao nữa?

::: figure fig:pum-bed-lifts {fig=t2-06-bed-lifts width=1 interactive=pum-bed-lifts}
Áp suất dưới một tầng cát 0,5 mm, cao 1 m, theo tốc độ của nước từ dưới lên. Do tính ra. Nó tăng cho đến khi đỡ được trọng lượng tầng cát. Sau đó nó giữ nguyên, và đến lượt tầng cát cao lên. Trên màn hình, một thanh trượt thay đổi tốc độ.
:::

Các hạt nhấc lên một chút. Lối đi giữa chúng rộng ra, nên nước mất ít áp suất hơn, và sức đẩy lại trở về bằng trọng lượng. Nhiều nước hơn, lối đi rộng hơn, sức đẩy vẫn thế. Áp suất *đứng yên* ở chỗ của nó, còn tầng hạt thì nở ra (@fig:pum-bed-lifts). Bây giờ dòng nước đỡ từng hạt, chứ không phải hạt bên cạnh đỡ nó.

::: definition def:pum-fluidized-bed (Tầng sôi) {lean="none: một định nghĩa"}
**Tầng sôi** là một tầng hạt mà chất lỏng hay chất khí từ dưới lên nâng đỡ, nên các hạt có thể lách qua nhau. Áp suất mà dòng chảy mất trong đó bằng trọng lượng của các hạt ở trong dòng, tính cho mỗi mét vuông.
:::

::: derivation der:pum-floating (Tốc độ khi tầng hạt bắt đầu lơ lửng) {lean="none: cân bằng lực, bên trong có một công thức thực nghiệm"}
1. Trong một tầng cao $L$, trên mỗi mét vuông có lượng hạt $(1-\varepsilon)L$. Trọng lượng của chúng, trừ đi phần chất lỏng tự đỡ, là $(1-\varepsilon)(\rho_\mathrm{p} - \rho)gL$.
2. Sức đẩy trên mỗi mét vuông là $\Delta p$. Lúc bắt đầu lơ lửng thì
$$ \frac{\Delta p}{L} = (1-\varepsilon)(\rho_\mathrm{p} - \rho)\,g . $$ {#eq:pum-weight}
3. Đặt @eq:pum-ergun vào vế trái. Với hạt nhỏ, chỉ phần thứ nhất của nó là đáng kể, và khi ấy
$$ u_\mathrm{mf} \approx \frac{\varepsilon^3}{150\,(1-\varepsilon)}\,\frac{(\rho_\mathrm{p} - \rho)\,g\,d_\mathrm{p}^2}{\eta} . $$ {#eq:pum-umf}
:::

Dòng 2 là một định luật, một cân bằng lực. Dòng 3 có một công thức thực nghiệm bên trong, nên nó là một ước lượng. Chỉ số mf viết tắt của "minimum of fluidization", nghĩa là mức tối thiểu để có tầng sôi. Hãy nhìn bình phương của cỡ hạt và độ nhớt ở mẫu số: lại là định luật Stokes (@eq:vsc-settling), chỉ có con số đứng trước là khác.

::: example ex:pum-floating (Cát trong nước, cát trong không khí)
Cát xốp có $\varepsilon = 0{,}42$ và 2650 kg/m³.

*Nước, hạt 0,5 mm.* Trọng lượng trong nước là $0{,}58\times1652\times9{,}81 = 9400$ Pa cho mỗi mét tầng hạt. Với cả hai phần của @eq:pum-ergun, sức đẩy đạt giá trị này ở $u_\mathrm{mf} = 3{,}3$ mm/s. (Quy tắc ngắn @eq:pum-umf cho 3,4.)

*Không khí, hạt 0,2 mm.* Ở đây trọng lượng là 15,1 kPa cho mỗi mét, và tốc độ là 4,8 cm/s.

*Được đi đến đâu?* Một hạt đơn lẻ 0,5 mm lắng trong nước đứng yên với khoảng 8 cm/s. Nếu nước lên nhanh hơn thế, nó cuốn cát đi mất. Giữa 3,3 mm/s và 8 cm/s có nhiều chỗ, đến hơn 20 lần.

*Nhìn lại.* Muốn tìm $u_\mathrm{mf}$ với cả hai phần thì phải giải một phương trình bậc hai, hoặc thử số cho đến khi sức đẩy vừa đúng. Sai 0,02 ở $\varepsilon$ làm kết quả lệch gần một phần năm.
:::

Người ta rửa bộ lọc cát đúng theo cách này. Khi nó đầy cặn, nước đi từ dưới lên, ở nhiều nhà máy còn đi cùng không khí, cho đến khi tầng cát lơ lửng. Các hạt cọ vào nhau, cặn tràn qua mép, còn cát ở lại [@wikipediarapidfilter2026]. Nhiều nước quá thì cát cũng tràn qua mép.

## Tầng hạt cư xử như chất lỏng {#sec:pum-like-a-liquid}

::: figure fig:pum-bed-like-a-liquid {fig=t2-06-bed-like-a-liquid width=1}
Cát lơ lửng trong không khí, vẽ theo một bài mô tả. Quả bóng nhẹ thì nổi, quả nặng thì chìm. Nghiêng bình thì bề mặt vẫn nằm ngang. Qua một cái lỗ ở bên hông, cát chảy ra như nước.
:::

Một tầng hạt lơ lửng có tính nết của chất lỏng. Bề mặt của nó nằm ngang. Một mẩu gỗ nổi trên nó, còn viên bi thép chìm xuống đáy, theo định luật Archimedes. Áp suất trong nó tăng theo độ sâu. Nó chảy qua ống từ bình này sang bình khác [@wikipediafluidized2026].

Với nước, các hạt phần lớn giãn ra khá đều. Với không khí thì trông khác. Cho không khí nhiều hơn mức cần một chút, phần dư bay lên thành bọt, như trong nước đang sôi. Các bọt khuấy tầng hạt. Vì thế một hạt nóng lúc này ở đây, lát sau đã ở kia, và cả tầng gần như chỉ có một nhiệt độ. Với một phản ứng toả nhiều nhiệt thì điều này rất đáng giá.

::: figure fig:pum-history-first-fluid-bed {fig=t2-06-history-first-fluid-bed width=1}
Hai tầng xúc tác lơ lửng và một vòng tròn, vẽ thành sơ đồ chứ không phải bản vẽ thiết kế. Trong một tầng, hơi dầu được cắt thành những phân tử nhỏ hơn, và muội than bám vào các hạt. Trong tầng kia, không khí đốt muội than đi. Các hạt chạy vòng.
:::

## Baton Rouge, 1942 {#sec:pum-baton-rouge}

Để làm xăng, người ta cắt những phân tử dầu lớn thành phân tử nhỏ hơn trên các hạt xúc tác. Chỉ sau một thời gian ngắn, các hạt bị phủ muội than và không làm việc nữa. Không khí có thể đốt sạch muội than. Trong những nhà máy đầu tiên, tầng hạt nằm yên. Vì thế phải ngừng dầu, đốt hết muội than, rồi lại cho dầu vào.

Năm 1938, mấy công ti dầu tìm cách cho chính các hạt đi lại. Hai giáo sư của MIT, Warren Lewis và Edwin Gilliland, nói với họ rằng một dòng khí chậm có thể nâng một thứ bột vừa đủ để nó chảy như chất lỏng. Donald Campbell, Homer Martin, Eger Murphree và Charles Tyson xây tiếp trên ý ấy. Nhà máy lớn đầu tiên bắt đầu làm việc ở Baton Rouge, bang Louisiana, ngày 25 tháng 5 năm 1942, và mỗi ngày nhận 13 000 thùng dầu, khoảng 2100 m³ [@wikipediafcc2026]. Bột chạy vòng giữa hai cái bình, một cho dầu và một cho không khí, suốt ngày suốt đêm. Nhà máy ấy chạy 21 năm.

Đó không phải tầng sôi đầu tiên. Fritz Winkler đã dùng một tầng sôi cho than từ năm 1922 [@wikipediafluidized2026]. Chúng tôi kể chuyện này theo hai bài viết phổ thông và chưa mở các tài liệu cũ. Chất xúc tác làm gì với các phân tử là chuyện của Tập T6.

::: check chk:when-the-bed-begins-to-float
1. Một tầng hạt đang lơ lửng, và có người tăng gấp đôi lưu lượng nước. $\Delta p$ thay đổi thế nào, và chiều cao tầng hạt thay đổi thế nào?
2. Người ta cho vào bình lượng cát cùng loại nhiều gấp đôi. $\Delta p$ và $u_\mathrm{mf}$ thay đổi thế nào?
3. Cát 0,5 mm và cát 1 mm nằm lẫn trong một tầng. Nước đi từ dưới lên, càng lúc càng nhanh. Bạn sẽ thấy điều gì trước tiên?
:::
