---
title: Kim loại nào trả lời?
source: content/A1-quantitative-analysis/07-complexes-and-hard-water/05-which-metal-speaks.md
source_hash: 6d6a576a
translator: agent:vi-2026-12
reviewed_by: ""
---

EDTA lấy gần như mọi kim loại có hai điện tích trở lên. Đó là một món quà khi trong cốc có một kim loại, và là một gánh nặng khi có hai. Cái càng không chọn. Vậy nhà hoá học phải chọn.

## Để pH chọn {#sec:edt-choose-ph}

Bảng các giá trị pH thấp nhất ở @sec:edt-lowest-ph đọc được theo hai chiều. Nó nói từ đâu trở đi thì chuẩn độ được một kim loại. Và nó nói ở đâu thì một kim loại còn im lặng. Ở pH 5, kẽm được giữ với $10^{10{,}07}$ và magnesium với $10^{2{,}36}$. Hãy chuẩn độ một hỗn hợp của hai kim loại này ở pH 5, và chỉ có kẽm trả lời. Magnesium bơi quanh trong cùng cái cốc, muốn nhiều bao nhiêu cũng được, và các càng đi ngang qua nó.

Hai kim loại phải cách nhau bao xa? Ở đây cảm giác là chưa đủ, vì một kim loại im lặng mà có mặt với lượng lớn vẫn có thể lấy một hai cái càng.

::: derivation der:edt-six-units (Cách nhau sáu đơn vị) {lean="none: một phép suy ra trên giấy với một phép gần đúng"}
Kim loại 1 phải trả lời, và kim loại 2 phải im lặng. Cả hai có nồng độ $c$. Kim loại 2 giữ một số trong những càng tự do. Với nó, các càng ấy vẫn tính là tự do, còn với kim loại 1 thì chúng đã mất, như một cái càng có proton. Vậy hằng số của kim loại 1 nhỏ đi thêm một lần:
$$ K''_1 = \frac{K'_1}{1 + K'_2 c} . $$ {#eq:edt-neighbour}
Nếu kim loại 2 giữ nhiều càng thì có thể bỏ số 1, và $K''_1 c = K'_1/K'_2$. Để có một điểm cuối tốt, con số này phải ít nhất là $10^6$ (@eq:edt-ten-to-six). Vậy hai hằng số phải cách nhau sáu đơn vị:
$$ \log_{10} K'_1 - \log_{10} K'_2 \ge 6 . $$ {#eq:edt-six-units}
Nếu kim loại 2 hầu như không giữ cái càng nào thì $K'_2 c$ nhỏ hơn 1 rất nhiều, và chỉ còn điều kiện cũ: $K'_1 c \ge 10^6$.
:::

Kẽm và magnesium ở pH 5 cách nhau 7,7 đơn vị, và như thế là dư. Kẽm và calcium cách nhau 5,8, hơi dưới đường ranh giới. Bây giờ hãy nhìn calcium và magnesium. Ở mọi pH chúng cách nhau 1,9 đơn vị, vì các proton lấy của cả hai cùng một phần. Không có pH nào trên đời tách được chúng theo cách này. Nhôm và kẽm còn tệ hơn, với 0,2.

## Để một thứ rơi ra {#sec:edt-fall-out}

Calcium và magnesium cần một ý khác, và bạn đã gặp nó ở Chương 2 (@sec:sep-take-out). Phòng thí nghiệm nâng pH lên 12 bằng một base mạnh. Một base như vậy làm bỏng da và mắt, nên đây cũng là việc phải có kính bảo hộ và người được đào tạo. Ở pH 12, hydroxide của magnesium chỉ tan rất ít, với $K_\mathrm{sp} = 6{,}9 \times 10^{-12}$ (@ex:sto-mgoh2). Với 0,010 mol/L ion hydroxide, nhiều nhất chỉ có
$$ [\ce{Mg^2+}] = \frac{\qty{6.9}{} \times 10^{-12}}{(\qty{0.010}{})^2} = \qty{6.9}{} \times 10^{-8}\ \mathrm{mol/L} $$
có thể ở lại trong nước. Nước của làng dưới đã có $9{,}0 \times 10^{-4}$. Vậy trong mười nghìn ion magnesium, không còn đến một ion. Những ion kia nằm trong một chất rắn trắng mịn ở đáy bình, và một cái càng ở pH 12 để yên chúng ở đó trong khoảng thời gian ngắn của một phép chuẩn độ (@fig:edt-magnesium-out). Calcium hydroxide tan tốt hơn nhiều, và calcium ở lại.

Hãy làm phép tính ấy cho pH 10, và bạn sẽ ngạc nhiên. Với $1{,}0 \times 10^{-4}$ mol/L ion hydroxide, giới hạn là $6{,}9 \times 10^{-4}$ mol/L, ít hơn lượng của làng dưới một chút. Vậy pH 10 không nằm sâu trong vùng yên ổn. Nó là đường biên. Các càng giúp một tay, vì mỗi cái khép lại đưa một ion magnesium ra khỏi phép tính này. Nhưng một cái bình đã có dung dịch đệm thì không nên để đứng đợi.

::: figure fig:edt-magnesium-out {fig=a1-07-magnesium-falls-out width=1}
Cùng một thứ nước ở pH 10 và ở pH 12. Bên trái, cả hai kim loại đều bơi và đều được một cái càng. Bên phải, magnesium nằm trong chất rắn, và chỉ calcium trả lời.
:::

::: example ex:edt-two-metals (Hai kim loại trong hai lần chạy)
50,00 mL nước của làng dưới lấy 12,50 mL EDTA 0,0100 mol/L ở pH 10. Một phần thứ hai, cũng 50,00 mL, lấy 8,00 mL ở pH 12.

**Lần chạy ở pH 12.** Chỉ có calcium: $0{,}0100 \times 8{,}00/50{,}00 = 1{,}60$ mmol/L. Đó là $1{,}60 \times 40{,}08 = 64$ mg/L calcium.

**Lần chạy ở pH 10.** Cả hai: 2,50 mmol/L.

**Hiệu.** $2{,}50 - 1{,}60 = 0{,}90$ mmol/L magnesium, hay $0{,}90 \times 24{,}305 = 22$ mg/L.

**Kiểm tra lại.** Magnesium là một hiệu nhỏ giữa hai con số lớn hơn. Nếu mỗi thể tích đúng đến 0,05 mL thì hiệu đúng đến $\sqrt{0{,}05^2 + 0{,}05^2} = 0{,}07$ mL. Đó là 1,6 phần trăm của 4,50 mL, dù mỗi thể tích tốt đến 0,6 phần trăm hoặc hơn.
:::

::: figure fig:edt-two-runs {fig=a1-07-two-runs-two-metals interactive=choose-the-conditions width=1}
Hai cuốn sổ cho một thứ nước. Lần chạy ở pH 10 đếm cả hai kim loại, và lần chạy ở pH 12 đếm calcium. Trong bản web bạn chọn một cái cốc có hai kim loại, chọn pH và một chất che, rồi xem ai trả lời.
:::

Chất màu cũng phải là một chất khác. Calmagite chỉ có màu xanh giữa pH 8,5 và 11 [@harveyedta2026]. Murexide là một chất được dùng cho calcium đến pH 13 [@harveyedta2026].

## Giấu nó đi {#sec:edt-hide-it}

Cách thứ ba là một chất che (@def:sep-masking). Đó là một bạn cặp giữ thứ kim loại bạn không muốn còn chặt hơn cả EDTA, hoặc có mặt nhiều đến mức EDTA không có cơ hội nào. Bạn đã thấy việc này xảy ra một cách tình cờ ở @sec:edt-ammonia, nơi ammonia của dung dịch đệm lấy mất năm đơn vị của kẽm và chín đơn vị của đồng. Hãy cố ý chọn một bạn cặp mạnh hơn, và một kim loại biến mất khỏi cuốn sổ trong khi nó vẫn bơi trong cốc.

Nhôm bên cạnh kẽm là trường hợp kinh điển. Không pH nào tách được chúng, nhưng fluoride ngồi xuống quanh nhôm và không đụng đến kẽm. Mục 2.5 có bức hình, và cũng có lời cảnh báo: các muối fluoride có độc, và gặp acid thì chúng tạo thành hydrofluoric acid, chất đi xuyên qua da (@sec:sep-masking). Đây là việc của những người được đào tạo, trong một phòng thí nghiệm có quy định viết sẵn cho nó.

## Đường quay về {#sec:edt-way-back}

Còn nhôm khi không có kim loại nào bên cạnh thì sao? Ngay cả khi ấy nó cũng khó. Nó phản ứng chậm với EDTA, và nó khoá chất màu [@yang2006]. Hai lí do tốt để bỏ cuộc. Lối ra là đi từ phía bên kia.

::: definition def:edt-back-titration (Chuẩn độ ngược) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **chuẩn độ ngược**, người ta thêm một lượng đã biết của thuốc thử, chắc chắn là quá nhiều. Khi nó đã phản ứng xong, người ta chuẩn độ phần còn thừa. Phần hiệu đã đi vào mẫu.
:::

Bây giờ sự chậm chạp không còn gây hại, vì các càng có tất cả thời gian chúng cần, và phòng thí nghiệm hâm ấm cái bình để giúp chúng. Khi mọi ion nhôm đã có càng, một dung dịch kẽm chảy ra từ burette. Kẽm thì nhanh. Nó lấy từng cái càng tự do một. Nó có thể cướp một cái càng của nhôm không, khi hằng số của nó cũng lớn chừng ấy? Nếu có nhiều thời gian thì có thể. Nhưng một cái càng khép lại chậm và giữ chặt thì mở ra còn chậm hơn nữa, và phép chuẩn độ xong trước đó. Khi các càng tự do đã hết, ion kẽm đầu tiên không tìm được cái nào làm chất màu đổi màu. Chất màu không bao giờ gặp một ion nhôm tự do (@fig:edt-way-back).

::: figure fig:edt-way-back {fig=a1-07-way-back width=1}
Đường quay về, vẽ thành ba thanh cùng một thang chia. Toàn bộ EDTA đã cho vào, phần mà kẽm tìm lại được, và hiệu. Hiệu ấy là nhôm, và các càng của nó vẫn khép trong lúc kẽm đến.
:::

::: example ex:edt-back (Nhôm trong một viên thuốc)
Một viên thuốc chữa ợ nóng có hydroxide của nhôm và của magnesium. Một phòng thí nghiệm đã hoà tan nó và làm việc ở pH 5. Một phần nhỏ của dung dịch, đã đo thể tích, nhận 25,00 mL EDTA 0,0100 mol/L. Sau phản ứng chậm, phần còn thừa cần 9,35 mL dung dịch kẽm 0,0100 mol/L.

**Đã cho vào.** $25{,}00 \times 0{,}0100 = 0{,}2500$ mmol EDTA.

**Còn thừa.** $9{,}35 \times 0{,}0100 = 0{,}0935$ mmol.

**Nhôm.** Nó đã lấy phần hiệu, 0,1565 mmol. Đó là $0{,}1565 \times 26{,}982 = 4{,}22$ mg.

**Còn magnesium?** Ở pH 5, $\log_{10} K'$ của nó là 2,36, so với 9,87 của nhôm. Nó im lặng [@yang2006].

**Kiểm tra lại.** Kết quả này không đòi hỏi phản ứng phải nhanh hay chất màu phải dùng được với nhôm. Nó đòi hỏi cả hai dung dịch đều đúng, vì nó là một hiệu. Nếu thật ra EDTA chỉ có 0,0098 mol/L thì nhôm sẽ ra cao hơn 3 phần trăm.
:::

::: check chk:edt-plan-it
@fig:edt-check-plan có ba hỗn hợp và bốn kế hoạch.

1. Kế hoạch nào hợp với hỗn hợp nào? Có một kế hoạch bị thừa.
2. Vì sao kế hoạch bị thừa thất bại với cả ba?
3. Sắt(III) và nhôm ở trong cùng một cốc ở pH 2. $\log_{10} K'$ là 11,64 cho sắt và 2,84 cho nhôm. Ai trả lời?
:::

::: figure fig:edt-check-plan {fig=a1-07-check-plan-it width=1}
Dùng cho phần kiểm tra. Ba hỗn hợp, trong đó kim loại cần tìm được gạch chân, và bốn kế hoạch.
:::

Với pH, một chất rắn, một chất che và một đường quay về, bạn có thể làm cho phần lớn các kim loại trả lời hoặc im lặng. Còn người bạn vẫn nói "Nhưng hằng số là mười luỹ thừa mười một mà" thì sao?
