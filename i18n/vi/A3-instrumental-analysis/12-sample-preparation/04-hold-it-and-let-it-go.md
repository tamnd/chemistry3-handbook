---
title: Giữ lại rồi thả ra
source: content/A3-instrumental-analysis/12-sample-preparation/04-hold-it-and-let-it-go.md
source_hash: 53a45e7e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cột ngắn giữ lại một vị khách {#sec:pre-hold}

Tám lần lắc và tám lần chờ là cả một buổi chiều dài. Mà cuối cùng X nằm trong 120 mL B, loãng hơn lúc trước. Điều ta mong thì ngược lại: ít việc, và cuối cùng có một dung dịch *đặc hơn*.

Ý tưởng là đóng đinh chất lỏng thứ hai xuống một chỗ. Hãy hình dung một cái ống ngắn, dài bằng ngón tay, bên trong có một lớp hạt mịn. Các hạt mang một lớp áo mà X thích. Bây giờ không ai phải lắc rồi tách hai lớp nữa. Nước mang X chảy qua, và X ở lại trên các hạt. Đó là [[stationary-phase|pha tĩnh]] của một bản lớp mỏng (@def:tlc-stationary-phase), nhưng với một mục đích khác. Trên lớp mỏng ai cũng đi, có người đi nhanh hơn người khác. Ở đây X không được đi chút nào. Rồi sau đó, với một chất lỏng khác, nó phải đi ngay lập tức.

::: definition def:pre-solid-phase-extraction (Chiết pha rắn) {lean="none: định nghĩa của một cách làm, không có gì để chứng minh"}
Trong phép **chiết pha rắn**, một mẫu lỏng chảy qua một lớp hạt ngắn, và lớp hạt giữ lại chất ta cần. Một chất lỏng thứ hai rửa trôi những thứ bị giữ yếu. Một chất lỏng thứ ba, mà chất ta cần thích ở trong đó, lấy chất ấy ra khỏi các hạt trong một thể tích nhỏ.
:::

::: figure fig:pre-load-wash {fig=a3-12-load-wash-let-go width=1}
Nạp, rửa, thả ra. Các chấm là X, còn các ô vuông gạch chéo là những thứ sẽ làm phiền máy đo. Hình vẽ không theo kích thước.
:::

Cũng có thể làm ngược lại. Các hạt giữ những kẻ đi cùng và cho X chảy qua. Khi ấy kẻ đi cùng ở lại trong ống, còn X vẫn loãng như trước, nhưng sạch.

Ai ở lại và ai đi thì tuỳ vào chất lỏng cũng nhiều như tuỳ vào các hạt. Ở @fig:pre-hold-and-go, bạn chọn chất lỏng và theo dõi hai vị khách.

::: figure fig:pre-hold-and-go {fig=a3-12-hold-and-let-go interactive=hold-and-let-go width=1}
Cùng những hạt ấy với ba chất lỏng. Trong chất lỏng thứ nhất cả hai vị khách đều bị giữ, trong chất lỏng thứ hai chỉ có X, trong chất lỏng thứ ba không ai bị giữ. Trên trang web, bạn chọn chất lỏng. Một mô hình.
:::

## Một lít vào hai mililít {#sec:pre-litre}

Hãy cho một lít nước chảy qua ống. Toàn bộ X của nó bây giờ nằm trên các hạt. Rồi thả X ra bằng 2 mL chất lỏng thứ ba. Lượng chất vẫn thế, còn thể tích nhỏ đi 500 lần. Vậy dung dịch đặc gấp 500 lần, trừ đi phần đã mất:

$$ c_\mathrm{end} = R \, \frac{V_\mathrm{sample}}{V_\mathrm{end}} \, c_\mathrm{sample} . $$ {#eq:pre-enrich}

Ở đây chỉ số "sample" là mẫu, "end" là lúc cuối. Với độ thu hồi 0,90, hệ số ấy là 450 (@fig:pre-litre).

::: figure fig:pre-litre {fig=a3-12-litre-into-a-drop width=1}
Dung dịch đặc lên bao nhiêu lần khi chất trong một thể tích nước được giữ lại rồi thả ra trong 2 mL. Đường trên ứng với độ thu hồi bằng 1, đường dưới với 0,90. Số liệu do tính toán.
:::

Việc ấy giúp gì cho giới hạn phát hiện? Cái máy ở Chương 6 thấy được mangan (manganese) từ 1,4 µg/L trở lên. Một lít được giữ lại rồi thả ra trong 2 mL sẽ đưa giới hạn ấy, tính cho nước hồ, xuống $1{,}4/450 = 0{,}003$ µg/L. Không có cái máy nào tốt hơn 450 lần để mà mua, thế mà ở đây chỉ là một cái ống đựng hạt.

Nhưng khoan ăn mừng. Cái ống không biết bạn muốn gì. Nó giữ *tất cả* những gì thích lớp áo của nó, và làm cho tất cả đặc lên 500 lần. Trong đó có những kẻ đi cùng gây phiền, nếu bước rửa không lấy chúng đi. Trong đó có những vết nằm sẵn trong acid, trong chất lỏng rửa và trong chính cái ống. Vậy một giới hạn trước đây do nhiễu của máy quyết định thì nay do mẫu trắng quyết định, và mẫu trắng phải được làm với một lít nước sạch nhất có thể có.

Và cái ống có thể đầy. Các hạt của nó chỉ có chừng ấy chỗ. Nếu một mẫu mang đến quá nhiều thì phần cuối của X chảy qua như thể không có hạt nào, và con số quá thấp. Trên màn hình không ai thấy điều đó. Bạn thấy được nếu hứng lấy phần đã chảy qua và cho nó đi qua một cái ống thứ hai. Ống thứ hai phải không giữ được gì.

## Các phần nhân với nhau {#sec:pre-chain}

Cái ống nhận X vào, được rửa, rồi trả X ra. Mỗi việc trong ba việc làm mất một ít.

::: example ex:pre-chain (Ba bước tốt)
95 phần trăm X được giữ lại. Bước rửa để lại 90 phần trăm của chỗ ấy. Chất lỏng cuối cùng lấy ra 98 phần trăm của chỗ vẫn còn. Độ thu hồi của cả chuỗi là bao nhiêu?

Mỗi bước chỉ nhận được cái mà bước trước để lại. Vậy các độ thu hồi nhân với nhau:
$$ R = R_1 R_2 R_3 = \qty{0.95}{} \times \qty{0.90}{} \times \qty{0.98}{} = \qty{0.838}{} . $$ {#eq:pre-chain}

Nếu báo cáo tìm thấy 4,2 µg/L và không ai hiệu chỉnh thì thật ra đã có $4{,}2/0{,}838 = 5{,}0$ µg/L.

*Có hợp lí không?* Cả chuỗi kém hơn mắt xích kém nhất của nó. Không thể khác được, vì con số nào cũng nhỏ hơn 1.
:::

::: figure fig:pre-chain {fig=a3-12-chain-of-recoveries width=1}
X còn lại bao nhiêu sau mỗi bước. Bước rửa làm mất nhiều nhất. Một mô hình.
:::

Bạn sẽ bỏ công vào đâu? Vào bước rửa. Nếu nó giữ lại 98 phần trăm chứ không phải 90 thì cả chuỗi sẽ có 0,912. Cũng chừng ấy công bỏ vào bước cuối thì chỉ đưa được từ 0,838 lên 0,855, kể cả khi bước ấy trở nên hoàn hảo.

A1 cho thấy tìm $R$ thế nào: thêm vào từ đầu một lượng đã biết rồi tìm lại nó ở cuối. Với máy đo thì có một nhân chứng đi cùng. Trước bước đầu tiên, nhà hoá học thêm vào một chất cư xử gần giống X nhưng máy phân biệt được với X. Đó là một [[internal-standard|chất nội chuẩn]] (@def:cal-internal-standard). Nó đi bên cạnh X, mất ở nơi X mất, và cuối cùng con số của chính nó cho biết bao nhiêu phần đã đến nơi. Cách này dùng được cho từng mẫu, không chỉ cho trung bình.

*Khi nào thì nó nói dối?* Mỗi khi nó đi một con đường khác với X. X có thể nằm bên trong một mẩu lá vụn, còn nhân chứng thì chỉ được rót lên trên (@sec:sep-witness).

## Khi mẫu phải cháy {#sec:pre-burn}

Cho đến giờ ta đã rất cẩn thận để X còn nguyên vẹn. Với một số câu hỏi thì không cần thế. Nếu bạn muốn biết trong một cái lá có bao nhiêu *sắt*, thì cái lá mất đi cũng được. Nhiệt, hoặc acid, hoặc cả hai lấy carbon đi dưới dạng khí, và các kim loại ở lại trong một dung dịch trong suốt. A1 có bốn cánh cửa cho việc này (@sec:sep-four-doors).

Còn nếu bạn muốn đếm carbon thì chính khí ấy là thứ phải bắt lấy. Một lượng nhỏ chất tinh khiết cháy trong một dòng oxygen tinh khiết. Carbon của nó thành carbon dioxide, hydrogen của nó thành nước. Hai cái bẫy, mỗi cái bắt một chất, và cả hai nặng thêm (@fig:pre-burn-weigh). Justus von Liebig đã biến cách làm này thành phương pháp chuẩn sau năm 1822, và ngày nay các máy tự động vẫn làm thế với chưa đến một miligam [@wikipediacombustionanalysis2026]. Trong oxygen tinh khiết, những thứ hầu như không cháy trong không khí cũng cháy, vì vậy việc này diễn ra bên trong một cái máy kín, và không ở đâu khác.

::: figure fig:pre-burn-weigh {fig=a3-12-burn-and-weigh width=1}
Ý tưởng của việc đốt rồi cân: một mẫu trong dòng oxygen, và hai cái bẫy nặng thêm. Hình phác không theo kích thước. Đây không phải là bản vẽ để dựng máy.
:::

::: example ex:pre-caffeine-burned (Hai miligam caffeine)
Caffeine là $\ce{C8H10N4O2}$, khối lượng mol 194,19 g/mol. Khi 2,00 mg cháy, hai cái bẫy nặng thêm bao nhiêu?

2,00 mg là $2{,}00/194{,}19 = 0{,}01030$ mmol. Mỗi phân tử cho 8 phân tử $\ce{CO2}$ và 5 phân tử $\ce{H2O}$.

- Carbon dioxide: $8 \times 0{,}01030 \times 44{,}01 = 3{,}63$ mg.
- Nước: $5 \times 0{,}01030 \times 18{,}02 = 0{,}93$ mg.

Cộng lại là 4,56 mg, hơn gấp đôi 2,00 mg mà ta đã đốt.

*Có hợp lí không?* Hai cái bẫy cân cả oxygen của dòng khí. Trong 3,63 mg chỉ có 0,99 mg là carbon. Đó là 49,5 phần trăm của caffeine, đúng như công thức đòi hỏi: $8 \times 12{,}011/194{,}19 = 0{,}495$.
:::

Hãy nhìn xem phép tính này làm được gì. Nó không cần đường chuẩn và không cần ánh sáng. Nó cần một cái cân và một công thức. Đổi lại, nó đòi một mẫu *tinh khiết*. Một nhúm đường lẫn trong caffeine cũng cháy tốt như thế, và hai cái bẫy không biết mình đã bắt được carbon của ai.

::: check chk:pre-recovery
@fig:pre-check-recovery là một trang trong sổ của một phòng thí nghiệm. Một lượng X đã biết đi hết con đường, và sau mỗi bước có người đo xem còn lại bao nhiêu.

1. Hãy tính độ thu hồi của từng bước và của cả chuỗi.
2. Bạn sẽ sửa bước nào trước?
3. Một đồng nghiệp đề nghị dùng một lít thay cho nửa lít, "để bù chỗ mất". Việc ấy có làm thay đổi độ thu hồi không?
:::

::: figure fig:pre-check-recovery {fig=a3-12-check-recovery width=0.9}
Dùng cho @chk:pre-recovery. Lượng còn lại của 10,0 µg X. Một mô hình.
:::
