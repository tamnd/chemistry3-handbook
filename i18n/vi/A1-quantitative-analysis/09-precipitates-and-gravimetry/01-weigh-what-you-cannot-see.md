---
title: Cân thứ bạn không nhìn thấy
source: content/A1-quantitative-analysis/09-precipitates-and-gravimetry/01-weigh-what-you-cannot-see.md
source_hash: 54a83c84
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhãn của một chai nước khoáng ghi rằng trong một lít có 400 mg sulfate. Làm sao ai biết được điều đó? Nước thì trong, và sulfate nằm trong đó dưới dạng những ion riêng lẻ giữa chừng $10^{25}$ phân tử nước.

## Cho ion một bạn cặp {#sec:grv-partner}

Đây là ý tưởng cổ nhất của phân tích hoá học. Hãy cho ion một bạn cặp mà khi đi cùng thì nó không ở lại trong nước được. Với sulfate, bạn cặp ấy là ion barium:
$$ \ce{Ba^2+(aq) + SO4^2-(aq) -> BaSO4(s)}. $$
Nước nằm trên barium sulfate rắn chỉ giữ khoảng 2,5 mg chất ấy trong một lít. Vì vậy gần như toàn bộ sulfate rơi ra thành bột trắng, ngay khi có đủ barium.

Một thứ bột thì cầm giữ được. Giấy lọc hứng nó. Một lần rửa lấy dung dịch ra khỏi nó. Nhiệt đuổi nước đi, và cái cân làm phần còn lại (@fig:grv-three-views).

::: figure fig:grv-three-views {fig=a1-09-three-views-silver-chloride width=1}
Một đám mây trắng nhìn theo ba cách, ở đây với bạc và chloride. Những ion ở lại trong nước không được viết trong phương trình.
:::

::: definition def:grv-gravimetry (Phân tích khối lượng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phân tích khối lượng** là phân tích hoá học bằng cách cân. Người ta đưa chất phân tích, đưa tất cả, vào một chất rắn tinh khiết có công thức đã biết, và khối lượng của chất rắn nói đã có bao nhiêu chất phân tích. Chất rắn rơi ra khỏi một dung dịch gọi là *chất kết tủa*.
:::

Có một cách thứ hai, không cần chất kết tủa. Người ta đun nóng một chất rắn, một thứ trong đó rời đi dưới dạng khí, và khối lượng mất đi nói đã có bao nhiêu thứ ấy. Bạn sẽ gặp cách này ở @sec:grv-heat.

Bây giờ cái cân cho thấy một khối lượng. Nhưng đó là khối lượng của barium sulfate, còn câu hỏi là về sulfate.

## Hệ số {#sec:grv-factor}

Con đường từ thứ này sang thứ kia đi qua lượng chất, như mọi khi (@fig:grv-path). Khối lượng của chất rắn cho lượng chất của nó, tính bằng mol. Công thức nói trong một đơn vị của chất rắn có bao nhiêu ion. Lượng chất của ion cho khối lượng của ion.

::: figure fig:grv-path {fig=a1-09-path-of-the-factor width=1}
Từ chất rắn đến ion trong ba bước, và cũng con đường ấy trong một bước. Bên dưới có thêm một dòng cho một chất rắn có hai nguyên tử của chất phân tích trong công thức.
:::

Lần nào ba bước này cũng như nhau. Vì vậy các nhà hoá học làm chúng một lần, cho một gam, rồi giữ lấy kết quả.

::: definition def:grv-gravimetric-factor (Hệ số chuyển) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số chuyển** $F$ của một chất phân tích trong một chất rắn là khối lượng chất phân tích có trong một gam chất rắn ấy. Nếu một đơn vị của công thức có $n$ đơn vị chất phân tích thì
$$ F = \frac{n\,M(\text{chất phân tích})}{M(\text{chất rắn})}. $$ {#eq:grv-factor}
:::

::: law law:grv-solid-of-known-formula (Chất rắn có công thức đã biết) {evidence=lab:grv-silver-of-1905 lean="none: nửa đầu là một khẳng định về chất rắn thật, được thử bằng phép đo; nửa sau là một phép nhân"}
Nếu tất cả chất phân tích nằm trong một chất rắn tinh khiết có công thức đã biết thì khối lượng của chất phân tích là
$$ m(\text{chất phân tích}) = F\,m(\text{chất rắn}), $$ {#eq:grv-mass}
và $F$ đúng cho mọi phần, lớn hay nhỏ, do bất cứ ai làm ra.
:::

Nghe như việc ghi sổ. Nhưng nó không chỉ có thế. Nó nói rằng lần nào thiên nhiên cũng làm ra cùng một chất rắn, với cùng những tỉ lệ. Ở @lab:grv-silver-of-1905 bạn có thể thử điều đó với mười phần, và nó đúng đến hai phần trong một trăm nghìn.

::: example ex:grv-sulfate (Sulfate trong một chai nước khoáng)
Một phòng thí nghiệm lấy 250,0 mL nước khoáng và đưa toàn bộ sulfate của nó vào barium sulfate. Chất rắn khô nặng 0,2453 g. Trong một lít có bao nhiêu sulfate?

Một đơn vị $\ce{BaSO4}$ có một ion sulfate. Với $M(\ce{SO4}) = 96{,}06$ g/mol và $M(\ce{BaSO4}) = 233{,}38$ g/mol, hệ số là
$$ F = \frac{\qty{96.06}{}}{\qty{233.38}{}} = \qty{0.4116}{} . $$
Vậy chất rắn chứa $0{,}4116 \times \qty{245.3}{mg} = \qty{101.0}{mg}$ sulfate. Chừng ấy đến từ một phần tư lít, và một lít chứa
$$ \frac{\qty{101.0}{mg}}{\qty{0.2500}{L}} = \qty{404}{mg/L} . $$
*Nhìn lại.* Chưa đến một nửa chất rắn là sulfate, vì nguyên tử barium nặng. Điều đó khớp.
:::

@fig:grv-one-gram cho thấy hệ số của sáu chất rắn mà ngày nào các phòng thí nghiệm cũng cân [@harveyac21grav, Section 8.2]. Hãy nhìn sắt. Chất rắn là $\ce{Fe2O3}$, nên có *hai* nguyên tử sắt trong một đơn vị, và $n = 2$. Ai quên điều này thì chỉ tìm thấy một nửa số sắt.

::: figure fig:grv-one-gram {fig=a1-09-one-gram-of-solid width=1}
Một gam của mỗi chất trong sáu chất rắn, và bao nhiêu trong đó là thứ người ta hỏi đến. Nickel và kali có một bạn cặp hữu cơ rất lớn.
:::

## Vì sao một bạn cặp nặng lại có ích {#sec:grv-heavy}

Có lẽ bạn muốn một chất rắn gần như toàn là chất phân tích. Với cái cân thì ngược lại.

Một cái cân tốt trong phòng thí nghiệm chắc chắn về một hiệu số đến khoảng 0,2 mg. Sai số này nằm trong khối lượng của *chất rắn*. Trong khối lượng của ion, nó lớn gấp $F$ lần, mà $F$ bao giờ cũng nhỏ hơn một. Khi hệ số nhỏ, từ ít chất phân tích có nhiều chất rắn, và cũng 0,2 mg ấy lại bớt đáng kể (@fig:grv-heavy-partner).

::: figure fig:grv-heavy-partner {fig=a1-09-lighter-share-better width=1}
Sai số 0,2 mg trên cái cân gây ra điều gì cho 10 mg chất phân tích, với những chất rắn có hệ số khác nhau. Nickel được một bạn cặp hữu cơ lớn bắt lấy. Điểm của kali là tốt nhất trong số này, với 0,2 phần trăm.
:::

Muối kali trong hình là một ví dụ hay. Bạn cặp là một nguyên tử boron có bốn vòng carbon và hydrogen ở quanh nó. Từ 10 mg kali, nhà hoá học có 92 mg chất rắn, và chừng ấy thì dễ cân.

Cũng từ lập luận này có một quy tắc để lập kế hoạch. Nếu một kết quả phải tốt đến một phần nghìn, và cái cân tốt đến 0,1 mg, thì trên đĩa cân phải có ít nhất 100 mg [@harveyac21grav, Section 8.2]. Muốn có 100 mg silver chloride, bạn cần 25 mg chloride. Một lượng vết trong nước sông còn xa mới tới đó. Vậy phân tích khối lượng là phương pháp cho những phần chính của một mẫu, còn lượng vết thì dành cho các phương pháp khác.

Nhưng không phải lúc nào hệ số nhỏ nhất cũng thắng. Chất rắn phải qua được bốn phép thử:

1. Nó hầu như không tan, để tất cả chất phân tích nằm trong nó.
2. Nó tinh khiết, hoặc có thể làm cho tinh khiết.
3. Các hạt của nó đủ lớn để giấy lọc giữ lại.
4. Trên đĩa cân, nó có *một* công thức đã biết.

Mục 9.2 và 9.3 nói về phép thử thứ hai và thứ ba. Phần kiểm tra dưới đây nói về phép thử thứ tư.

::: check chk:grv-which-solid
@fig:grv-check-solids cho thấy ba chất rắn có magnesium.

1. Một mẫu có 10,0 mg magnesium. Từ đó có thể có bao nhiêu miligam của mỗi chất rắn?
2. Cái cân tốt đến 0,2 mg. Với mỗi chất trong ba chất, sai số ấy là bao nhiêu phần trăm?
3. Các nhà hoá học cho kết tủa chất rắn thứ ba, nung mạnh nó, rồi cân chất rắn thứ hai. Vì sao họ không cân chất thứ ba, là chất có hệ số nhỏ nhất?
:::

::: figure fig:grv-check-solids {fig=a1-09-check-which-solid width=1}
Dùng cho phần kiểm tra. Ba chất rắn có magnesium, và điều xảy ra với mỗi chất khi bị nung nóng.
:::
