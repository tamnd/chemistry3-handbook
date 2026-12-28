---
title: Những mạch biết ngủ
source: content/M1-polymer-chemistry/10-control/03-chains-that-sleep.md
source_hash: 21236824
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cặp electron là một đầu tốt cho mạch, nhưng nó đòi một cái bình không có nước, không có không khí, và không có monomer nào còn proton để cho. Các gốc tự do không kiêu kì đến thế. Chúng lớn lên trong nước, chúng không bận tâm vì một nhóm O$-$H, và chúng nhận gần như mọi monomer có liên kết đôi. Giá như chúng đừng chết.

Suốt bốn mươi năm, dường như ta phải chọn một trong hai: trật tự hoặc dễ dàng. Các gốc tự do hút nhau. Bạn không thể cấm chúng gặp nhau. Vậy có thể làm gì?

## Quy tắc của các bình phương {#sec:ctl-squares}

Hãy nhìn lại xem một gốc tự do làm gì. Nó có thể nhận một đơn vị, với tốc độ $k_\mathrm{p}[\mathrm{M}][\mathrm{M}\bullet]$, hoặc nó có thể gặp một gốc khác, với tốc độ $2k_\mathrm{t}[\mathrm{M}\bullet]^2$. Trong biểu thức đầu có một gốc, và trong biểu thức sau có hai.

::: figure fig:ctl-squares {fig=m1-10-deaths-go-with-the-square width=1}
Sự lớn lên và các cái chết theo mức của các gốc tự do đang thức, cả hai lấy bằng 1 ở mức của một cái bình thường. Ở một phần mười mức ấy, sự lớn lên còn một phần mười, và các cái chết chỉ còn một phần trăm. Kết quả tính.
:::

Vậy nếu bạn hạ mức của các gốc tự do xuống một phần mười, sự lớn lên giảm còn một phần mười và các cái chết giảm còn một phần trăm. Tính cho mỗi đơn vị gắn vào, số cái chết *ít đi* mười lần. Ít gốc tự do thì các gốc sống yên lành.

Nhưng ít gốc tự do cũng có nghĩa là ít mạch, hay có vẻ như vậy. Hãy lấy cái bình thường và hạ mức của nó xuống. Khi ấy các mạch dài, và chúng vẫn lần lượt ra đời. Chúng không cùng tuổi. Muốn có trật tự, ta cần *nhiều* mạch cùng lớn lên từ phút đầu tiên, và ta cần ít gốc tự do. Làm sao có thể có nhiều mạch đang lớn mà lại ít đầu đang lớn?

## Chúng thay phiên nhau {#sec:ctl-turns}

Chúng có thể thay phiên nhau.

::: definition def:ctl-dormant (Mạch ngủ) {lean="none: một định nghĩa"}
**Mạch ngủ** mang một chiếc nắp ở đầu đang lớn của nó. Nó không lớn lên được và nó không chết được. Nhưng liên kết với chiếc nắp cứ mở ra hết lần này đến lần khác, và khi ấy mạch thức trong một thoáng.
:::

::: figure fig:ctl-one-awake {fig=m1-10-one-awake-many-asleep width=1}
Một đám đông có một mạch đang thức. Những chiếc nắp xám đóng mọi mạch khác lại. Trong một cái bình thật, ứng với mỗi mạch đang thức không phải là vài chục mạch ngủ mà là một trăm nghìn.
:::

Ở thời điểm nào thì gần như mọi mạch cũng đang ngủ. Đâu đó một chiếc nắp rời ra, mạch nhận một hai đơn vị, rồi một chiếc nắp đóng nó lại. Một giây sau thì đến lượt một mạch khác. Qua nhiều giờ, mạch nào cũng thức thường xuyên như mạch nào. Vậy tất cả đều lớn lên, và tất cả có gần như cùng một tuổi, tính bằng *thời gian thức*. Đó mới là điều quan trọng với @eq:ctl-poisson.

::: figure fig:ctl-sleep-and-grow {fig=m1-10-sleep-and-grow interactive=sleep-and-grow width=1}
**Hãy cho sáu mạch thay phiên nhau.** Ở mỗi bước, một mạch mất chiếc nắp, nhận từ một đến ba đơn vị rồi lấy lại chiếc nắp. Hãy đọc các độ dài. Mạch nào dẫn đầu sau bốn bước, và mạch nào sau mười hai bước? Ở đây các lượt được chia sẵn, mỗi mạch hai lượt. Nếu bốc thăm thì phải qua nhiều lượt, các độ dài mới gần bằng nhau *khi so với chính độ dài của chúng*.
:::

Một mạch thức trong bao lâu? Hãy lấy một cái bình mà ta biết các hằng số.

::: example ex:ctl-awake (Một phần sáu giây)
Hãy lấy cái bình của Chương 7 có dodecyl methacrylate (đođexyl metacrylat), với ít chất khơi mào đến mức các gốc tự do chỉ còn một phần năm mức ở đó, $\qty{2.66e-8}{mol/L}$. Monomer có 0,67 mol/L và $k_\mathrm{p} = \qty{1281}{L/(mol s)}$. Có nhiều mạch mang nắp đến mức mỗi mạch nhận 100 đơn vị trong khi một nửa monomer mất đi. Ứng với một mạch đang thức có bao nhiêu mạch ngủ, và mỗi mạch thức trong bao lâu?

*Số mạch.* Một nửa monomer là 0,335 mol/L. Với 100 đơn vị cho mỗi mạch, có $0{,}335/100 = \qty{3.35e-3}{mol/L}$ mạch. Ứng với một mạch đang thức có $3{,}35\times10^{-3}/2{,}66\times10^{-8} = 126\,000$ mạch ngủ.

*Thời gian.* Monomer có chu kì bán huỷ $\ln 2/(k_\mathrm{p}[\mathrm{M}\bullet]) = 0{,}693/(1281 \times 2{,}66\times10^{-8}) = \qty{20340}{s}$, tức là 5,65 h.

*Lúc thức.* Mỗi mạch được hưởng $1/126\,000$ của thời gian này. Đó là 0,16 s.

*Nhìn lại.* Một mạch nằm trong cái bình này gần sáu giờ. Nó thức một phần sáu giây, và trong thời gian ấy nó nhận một trăm đơn vị của mình. Trong Chương 7, một mạch của monomer này có chừng một phần năm giây, liền một mạch, rồi chết. Ở đây một khoảng thời gian gần như thế được cắt thành từng lát.
:::

::: figure fig:ctl-cap-energy {fig=m1-10-equilibrium-of-the-cap width=1}
Năng lượng của một mạch mang nắp và của một mạch để mở. Thung lũng của các mạch ngủ sâu hơn nhiều. Đường đi lên là sự đứt của một liên kết yếu, và đường trở về hầu như không có ngọn đồi nào. Hình phác hoạ, không có số.
:::

Sự cân đối giữa ngủ và thức là một cân bằng hoá học (@def:far-equilibrium), và nó nằm lệch hẳn về phía các mạch ngủ. Với một chiếc nắp Y rời ra dưới dạng một gốc tự do hay một thứ tương tự,

$$ \ce{P-Y <=> P^. + Y}, \qquad K = \frac{[\mathrm{P}\bullet][\mathrm{Y}]}{[\mathrm{P{-}Y}]} , \qquad [\mathrm{P}\bullet] = K\,\frac{[\mathrm{P{-}Y}]}{[\mathrm{Y}]} . $$ {#eq:ctl-balance}

Còn cần một điều nữa, và nó dễ bị quên. Các lượt phải *ngắn*. Nếu một mạch vừa thức dậy nhận 500 đơn vị trước khi chiếc nắp trở về, thì có mạch đã được một lượt và có mạch chưa được lượt nào, và đám đông lại rộng ra. Một chiếc nắp tốt trở về sau nhiều nhất là vài đơn vị.

## Cái giá {#sec:ctl-price}

Các mạch đang thức là gốc tự do, và chúng được tự do gặp nhau. Chiếc nắp không cấm điều đó. Nó làm điều đó hiếm đi. Vậy trong mọi sự lớn lên có điều khiển của các gốc tự do đều có một số mạch chết, và ta có thể đếm trước chúng.

::: law law:ctl-price (Cái giá của sự điều khiển) {lean="none: một phép đếm mạch"}
Gọi $X_{\mathrm{n},0}$ là độ dài trung bình mà cùng cái bình ấy, ở cùng mức gốc tự do, sẽ cho nếu không có nắp. Nếu các mạch được điều khiển có $X_\mathrm{n}$ đơn vị, thì phần của các mạch chết là khoảng
$$ \frac{X_\mathrm{n}}{X_{\mathrm{n},0}} . $$ {#eq:ctl-price}
Và mỗi gốc tự do mà chất khơi mào đem vào làm ra nhiều nhất là một mạch chết: một, nếu khi chết có một nguyên tử hydrogen (hiđro) di chuyển; một nửa, nếu hai mạch nối lại (@law:rdc-pairs-or-single).
:::

*Vì sao lại thế.* Không có nắp thì cứ $X_{\mathrm{n},0}$ đơn vị gắn vào lại có một mạch chết. Phép đếm này không hỏi xem gần đó có những mạch khác đang ngủ hay không. Trong thời gian mà mỗi mạch của ta nhận $X_\mathrm{n}$ đơn vị, ứng với mỗi mạch lại có $X_\mathrm{n}/X_{\mathrm{n},0}$ mạch chết.

::: example ex:ctl-dead-chains (Sáng ra, ai đã chết?)
Cái bình ở @ex:ctl-awake, nếu không có nắp, lúc đầu sẽ làm ra những mạch chừng 1000 đơn vị. Khi các mạch có 100 đơn vị thì phần nào đã chết? Và phần nào sẽ chết với chất khơi mào và styrene (stiren) của Chương 7, nơi các mạch có 17,6 đơn vị?

Con số 1000 đơn vị đúng cho lúc đầu tiên. Đến khi các mạch có 100 đơn vị, một nửa monomer đã mất, và khi monomer ít đi thì các mạch ngắn lại. Trung bình trong thời gian này là $1000 \times 0{,}5/\ln 2 = 720$ đơn vị. Vậy phần chết là $100/720 = 0{,}14$. Cứ bảy mạch thì một mạch chết.

Với cái bình kia, quy tắc cho $100/17{,}6$, tức là lớn hơn một. Điều này có nghĩa là gần như mọi mạch sẽ chết trước khi kịp dài. Ở đó nắp không giúp được gì.

*Nhìn lại.* Sự điều khiển muốn ít gốc tự do, và ít gốc tự do thì chậm. Bạn trả bằng thời gian. Và nó muốn những mạch ngắn. Sự lớn lên có điều khiển đến 100 đơn vị thì dễ, còn đến 10 000 đơn vị thì khó.
:::

Vì vậy, hiệp hội quốc tế của các nhà hoá học đề nghị đừng nói "sống" cho sự lớn lên bằng gốc tự do. Hiệp hội nói đến *sự polymer hoá gốc với sự khử hoạt thuận nghịch*: những chiếc nắp cho các mạch đi nghỉ, rồi lại trả chúng về [@wikipediardrp2026]. Nhiều nhà hoá học nói "có điều khiển". Chúng ta cũng nói thế.

## Chiếc nắp không bao giờ chết {#sec:ctl-extra}

Còn một câu đố nữa. Trong @eq:ctl-balance, mức của các mạch đang thức tuỳ thuộc vào mức của những chiếc nắp tự do, $[\mathrm{Y}]$. Ai định ra mức ấy? Chẳng ai rót nắp vào cẩn thận đến thế.

Cái bình tự làm lấy. Hãy nhìn một cái bình mà lúc đầu chỉ có các mạch mang nắp. Các liên kết mở ra, và mỗi lần mở cho một mạch và một chiếc nắp. Bây giờ hai mạch gặp nhau và chết. Hai chiếc nắp còn lại. Chúng không còn mạch nào để trở về, và *một chiếc nắp không nối được với một chiếc nắp khác*. Vậy cứ mỗi cặp cái chết lại thêm hai chiếc nắp tự do, và chúng ở lại.

Nhiều nắp tự do hơn có nghĩa là mạch đang thức nào cũng bị đóng lại sớm hơn. Vậy ít mạch thức hơn, và ít mạch chết hơn. Các cái chết tự làm mình chậm lại (@fig:ctl-extra). Sau khi cứ trăm mạch có vài mạch chết, cái bình yên ổn.

::: figure fig:ctl-extra {fig=m1-10-the-extra-radical-wins width=1}
Nắp tự do, mạch đang thức và mạch chết theo thời gian trong một cái bình lúc đầu chỉ có các mạch mang nắp. Thang của cả hai trục đi theo từng bước mười lần. Số nắp tăng lên và số mạch thức giảm xuống, và trong mười giờ, cứ trăm mạch chỉ có chừng một mạch chết. Kết quả tính với các hằng số do chúng tôi chọn.
:::

Các nhà hoá học gọi điều này là *hiệu ứng gốc bền*. Hai người trong số họ gặp nó năm 1936, rất lâu trước khi có ai nghĩ đến polymer. Họ đun nóng một phân tử vỡ thành hai gốc tự do khác nhau, và hầu như không có gì xảy ra: 87 phần trăm của nó vẫn còn. Một trong hai gốc có thể nối với đồng loại của mình, còn gốc kia, họ hàng với gốc của Gomberg (@sec:rad-bottle), thì không. Vậy là gốc lười biếng ở lại cho đến khi nó có dư, và nó bắt lấy từng bạn ghép trước khi hai bạn ghép kịp gặp nhau [@wikipediapersistentradical2026].

::: check chk:ctl-who-is-awake (Ai đang thức?)
::: figure fig:ctl-check-awake {fig=m1-10-check-who-is-awake width=1}
Ba đám mạch nhỏ. Nắp xám nghĩa là đang ngủ, chấm sáng là đang thức. Đầu đen là đã chết.
:::

1. Ở đám nào thì cái chết tiếp theo dễ xảy ra nhất?
2. Ở đám nào thì mọi mạch đều có cơ hội trở nên dài bằng nhau?
3. Ở đám P, hai mạch đang thức gặp nhau và nối lại. Số mạch, số đầu đang thức và số nắp tự do thay đổi thế nào?
:::
