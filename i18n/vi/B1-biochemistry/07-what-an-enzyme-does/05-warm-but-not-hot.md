---
title: Ấm nhưng đừng nóng
source: content/B1-biochemistry/07-what-an-enzyme-does/05-warm-but-not-hot.md
source_hash: d82944f7
translator: agent:vi-2026-12
reviewed_by: ""
---

Sữa để trong tủ lạnh thì giữ được lâu hơn, và một quả trứng không tự tiêu hoá mình trong chảo. Cả hai chuyện đều có phần của enzyme. Ở chuyện thứ nhất, enzyme quá chậm. Ở chuyện thứ hai, enzyme không còn nữa. Vậy đâu đó ở giữa phải có một nhiệt độ tốt nhất. Có thật không?

## Hai tác động chống lại nhau {#sec:enz-two-effects}

Bạn đã biết cả hai tác động từ Tập P2 (@sec:cat-too-warm). Hơi ấm giúp từng phân tử qua được ngọn đồi, và hơi ấm cũng mở cuộn gấp ra. Bây giờ ta đặt cả hai vào một công thức. Tốc độ là tích của hai thứ: một enzyme còn cuộn gấp làm việc nhanh đến đâu, và bao nhiêu phần enzyme còn cuộn gấp.

Ta lấy một enzyme tự đặt ra, có ngọn đồi cao \qty{50}{kJ/mol} và đã mở ra một nửa ở 55 °C (@fig:enz-warm-hot). Từ 25 °C trở lên nó nhanh dần, 1,4 lần ở 30 °C và 2,6 lần ở 40 °C. Ở 50 °C nó nhanh gấp 4,0 lần so với ở 25 °C, và đã có 15 phần trăm mở ra. Thêm mười độ nữa thì cứ sáu phân tử chỉ còn một phân tử cuộn gấp, và tốc độ chỉ còn một phần ba lúc trước. Ở 70 °C thì gần như chẳng còn tốc độ nào.

::: figure fig:enz-warm-hot {fig=b1-07-warm-then-hot width=1}
Tốc độ của một enzyme còn cuộn gấp tăng theo nhiệt độ, còn phần enzyme cuộn gấp thì giảm. Tích của chúng có một đỉnh. Một enzyme tự đặt ra cho trang này, lấy tốc độ ở 25 °C làm 1. Tính ra.
:::

Hãy nhìn dáng của đường cong. Bên trái đi lên từ từ, còn bên phải rơi xuống như một vách đá. Bạn biết vì sao từ Chương 5 của tập này: nhiều chỗ tiếp xúc yếu cùng giữ cuộn gấp, và chúng buông ra cùng một lúc. Ngọn đồi của phản ứng là một bước, còn sự mở ra là hàng trăm bước nhỏ xảy ra một lượt.

Cái đỉnh ấy *không* phải là tính chất của riêng enzyme. Nhiều protein đã mở ra trong hơi nóng thì vón lại và không bao giờ trở về, mà việc đó cần thời gian. Sau mười phút, đỉnh thấp hơn và lệch sang trái nhiều hơn so với sau mười giây. Khi một cuốn sách nói "tốt nhất ở 37 °C", bạn hãy hỏi họ đã chờ bao lâu.

Còn enzyme của một suối nước nóng thì sao? Nó cũng có đúng hai mươi loại amino acid ấy, và có nhiều chỗ tiếp xúc giữ cuộn gấp hơn. Vách đá của nó nằm xa hơn về bên phải. Để làm bột giặt, người ta tìm những enzyme còn cuộn gấp trong nước ấm, và cả những enzyme làm việc nhanh trong nước lạnh (@exr:enz-washing).

## Đúng điện tích {#sec:enz-right-charge}

Giấm trên một miếng táo không hề ấm, vậy mà mặt cắt vẫn trắng lâu hơn. Acid làm gì với một enzyme?

Hãy trở lại với bộ ba. Histidine chỉ lấy được H của serine nếu nitơ của nó có một cặp electron *tự do*. Trong acid, vòng đã có sẵn một proton và mang điện dương. Khi đó nó không nhận thêm được proton nào nữa, và màn 1 không bắt đầu. Bạn tính được bao nhiêu phần histidine đã sẵn sàng. Khi nằm trong một chuỗi, $\mathrm{p}K_\mathrm{a}$ của nó là 6,54 [@thurlkill2006]. Ở pH 7,2, nó tự do trong 82 phần trăm số enzyme, ở pH 6 trong 22 phần trăm, và ở pH 5 trong 3 phần trăm.

Nhiều enzyme còn cần một nhóm thứ hai *có* proton của nó vào cùng lúc ấy. Khi đó tốc độ cũng giảm ở phía bên kia, lúc proton này đi mất (@fig:enz-bell). Cho một enzyme tự đặt ra cần một histidine không có proton (6,54) và một lysine có proton (10,40). Phần enzyme có đủ cả hai là
$$ s = \frac{1}{1 + 10^{\qty{6.54}{} - \mathrm{pH}}} \times \frac{1}{1 + 10^{\mathrm{pH} - \qty{10.40}{}}} . $$ {#eq:enz-bell}

::: figure fig:enz-bell {fig=b1-07-ph-bell width=1}
Phần enzyme có histidine không mang proton (đường đi lên) và phần enzyme có lysine còn mang proton (đường đi xuống), cùng với tích của hai phần. Cho một enzyme tự đặt ra cho trang này, với các giá trị của một nhóm nằm trong chuỗi. Tính ra.
:::

Đường cong này gọi là *đường hình chuông*. Chính giữa của nó nằm giữa hai giá trị kia, ở pH 8,47, và ở đó 98 phần trăm số enzyme đã sẵn sàng. Ở pH 6,54 nó là một nửa, và ở 10,40 cũng thế. Vậy từ một đường hình chuông đo được, bạn đọc ra hai con số, và chúng gợi ý những mạch bên nào đang làm việc. Một giá trị gần 6,5 khiến người ta nghĩ đến histidine. Đó là một gợi ý chứ không phải một chứng minh, vì một láng giềng có thể làm giá trị ấy dời đi (Chương 3 của tập này).

Trên đường đi tới một pH gần 1 có hai chuyện xảy ra, và đừng lẫn chúng với nhau. Trước hết, nhóm đang làm việc nhận nhầm một proton. Chuyện này làm lại được: trở về đúng pH thì enzyme lại làm việc. Đi xa hơn nữa, cả protein nhận quá nhiều điện tích cùng dấu, và cuộn gấp mở ra. Khi đó quay về có thể cũng không cứu được.

*Pepsin* cho thấy pH tốt nhất có thể nằm xa số 7 đến đâu. Nó làm việc trong dạ dày và tốt nhất ở pH từ 1,5 đến 2,5. Từ pH 6,5 trở lên nó không làm gì cả, và chỉ gần pH 8 nó mới hỏng hẳn [@wikipediapepsin2026]. Ở nơi làm việc của nó có hai aspartate chứ không có bộ ba nào [@wikipediaasparticprotease2026], và một trong hai phải giữ được proton của mình. Trong một chuỗi, $\mathrm{p}K_\mathrm{a}$ của aspartate là 3,67 [@thurlkill2006]. Vậy gần pH 2 thì phần lớn các mạch bên này có proton của chúng, còn ở pH 7 thì hầu như không mạch nào có. Với một nhóm như thế, nước chua mới là nước hợp.

::: check chk:warm-but-not-hot
1. Người ta làm lạnh một enzyme từ 40 xuống 4 °C rồi làm ấm lại. Một enzyme khác thì bị đun nóng từ 40 lên 90 °C rồi để nguội lại. Sau đó enzyme nào làm việc được, và vì sao?
2. Ở pH nào thì enzyme tự đặt ra của @eq:enz-bell làm việc tốt ngang như ở pH 7,54?
3. Một enzyme có pH tốt nhất là 5. Nhóm làm việc của nó có thể là một histidine bắt buộc không có proton hay không?
4. Một nhãn ghi "tốt nhất ở 60 °C". Bạn muốn biết điều gì trước khi tin nó?
:::
