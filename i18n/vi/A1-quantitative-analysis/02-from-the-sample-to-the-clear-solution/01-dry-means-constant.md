---
title: Khô nghĩa là không đổi nữa
source: content/A1-quantitative-analysis/02-from-the-sample-to-the-clear-solution/01-dry-means-constant.md
source_hash: 20903af1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai phòng thí nghiệm nhận lá từ cùng một cái giỏ. Một phòng báo cáo 3,0 mg sắt trong 100 g. Phòng kia báo cáo 16,7 mg trong 100 g. Người nông dân nổi giận và muốn biết phòng nào không biết tính.

Cả hai đều biết. Phòng thứ nhất cân lá như lúc nhận được. Phòng thứ hai sấy khô lá trước đã.

## Cùng một lượng sắt, hai con số {#sec:sep-basis}

Một chiếc lá tươi phần lớn là nước, mà nước thì không phải là một phần cố định của nó. Nước rời lá vào một buổi chiều ấm và trở lại trong đêm. Sắt thì không đi đâu cả. Vậy mọi phần trăm và mọi "miligam trên 100 gam" đều lên xuống theo thời tiết, trong khi thứ bạn muốn biết không hề thay đổi (@fig:sep-two-units).

::: figure fig:sep-two-units {fig=a1-02-leaf-in-two-units width=1}
100 g lá tươi, và chính chiếc lá ấy sau khi sấy khô. Sắt vẫn là 3,0 mg như cũ. Chỉ có khối lượng ở dưới nó thay đổi.
:::

::: example ex:sep-dry-basis (Từ lá tươi đến lá khô)
Một chiếc lá có 82 phần trăm nước và 3,0 mg sắt trong 100 g. (Các con số do chúng tôi đặt ra.) Trong 100 g lá khô có bao nhiêu sắt?

Trong 100 g lá tươi có 82 g nước và 18 g chất khô. Tất cả sắt nằm trong 18 g ấy. Vậy 100 g chất khô chứa
$$ \qty{3.0}{mg} \times \frac{\qty{100}{g}}{\qty{18}{g}} = \qty{16.7}{mg}. $$
:::

Viết bằng chữ: nếu $w$ là hàm lượng của mẫu như lúc nhận được, và $x$ là tỉ lệ nước trong đó, thì hàm lượng của chất khô ($w_\text{dry}$, dry là khô) là
$$ w_\text{dry} = \frac{w}{1 - x}. $$ {#eq:sep-dry-basis}

Phép tính thì nhỏ, mà nó có thể làm kết quả thay đổi đến năm lần. Vậy một kết quả không nói rõ cơ sở của nó thì mới là nửa kết quả. Nó tính *trên khối lượng khô*, hay tính *trên mẫu như nhận được*, nghĩa là như lúc vật được bán hoặc được gửi đi? Bản báo cáo phải nói ra.

Cách nào cũng có chỗ dùng. Nếu bạn muốn biết một đĩa rau cho mình bao nhiêu sắt, bạn ăn cả nước, vậy hãy lấy khối lượng tươi. Nếu bạn muốn so một thửa ruộng ướt với một thửa ruộng khô, hãy lấy khối lượng khô. Một giấy chứng nhận tốt cho cả hai. Có lần viện National Institute of Standards and Technology (NIST) gửi thức ăn khô cho mèo đến nhiều phòng thí nghiệm, để xem họ tìm iodine trong đó giỏi đến đâu. Thức ăn ấy có 3,38 mg/kg tính trên khối lượng khô và 3,23 mg/kg như nhận được, vì nó có 4,36 phần trăm nước [@phillips2016, page 6]. Bạn kiểm tra được: $3{,}38 \times (1 - 0{,}0436) = 3{,}23$. Đến cả thức ăn "khô" cho mèo cũng không khô.

## Khi nào thì khô? {#sec:sep-when-dry}

Bạn không nhìn ra được, nhưng cái cân thì nhìn ra. Trong phòng thí nghiệm, một phần mẫu nhỏ nằm trong tủ sấy vài giờ, để nguội, rồi được cân. Sau đó nó trở lại tủ. Khi hai lần cân khớp nhau trong một giới hạn đã định trước, phần mẫu đã đạt khối lượng không đổi, và không ai còn cãi nhau về chữ "khô" nữa (@fig:sep-drying-curve).

::: figure fig:sep-drying-curve {fig=a1-02-drying-curve width=1}
Một phần mẫu lá trong tủ sấy của phòng thí nghiệm, với các con số do chúng tôi đặt ra. Hai lần cân cuối khác nhau ít hơn giới hạn 2 mg. Phần mẫu đã mất 82 phần trăm khối lượng.
:::

Bây giờ hãy xem cái cân *không* nói gì. Nó cho thấy có thứ gì đó đã rời đi. Nó không nói được đó là thứ gì (@fig:sep-what-leaves).

::: figure fig:sep-what-leaves {fig=a1-02-what-leaves-first width=1}
Những gì có thể rời một chất rắn ấm. (a) Nước trên bề mặt đi trước. (b) Nước trong tinh thể có chỗ của nó, và cần nhiều nhiệt hơn. (c) Một thứ không phải nước cũng đi theo. Cái cân chỉ thấy khối lượng nhỏ đi.
:::

Bạc hà cho thấy rõ điều này. Khi một chiếc lá bạc hà khô dần trong không khí ấm, cả phòng thơm ngát. Mùi thơm ấy là menthol và những chất họ hàng của nó đang rời khỏi lá. Giả sử menthol là chất phân tích của bạn. Vậy cái tủ sấy vừa làm hai việc. Nó đã làm khô mẫu, và nó đã ném một phần câu trả lời ra khắp phòng.

Vì thế các phòng thí nghiệm có một thói quen gọn gàng. Họ không sấy phần mẫu mà họ phân tích. Họ lấy hai phần từ cùng một thứ bột đã trộn đều, vào cùng một lúc. Một phần vào tủ sấy và cho biết có bao nhiêu nước. Phần kia được phân tích nguyên như thế, và @eq:sep-dry-basis nối hai phần lại với nhau. Khi đó tủ sấy muốn thổi bay thứ gì thì tuỳ nó.

Cách này cũng có giá của nó. Nếu có thứ khác rời đi cùng với nước, tủ sấy tính nó là nước. Với bạc hà, đó là một sai số nhỏ ở $x$. Còn ở menthol thì nó đã là một sai số lớn.

## Không khí đòi lại {#sec:sep-air-back}

Bột đã khô, và bạn đặt nó lên đĩa của một cái cân tốt. Chữ số cuối tăng lên. Bạn chờ nó đứng yên, và nó lại tăng.

Cái cân không hỏng gì cả. Bạn đang xem nước từ không khí trở lại với một thứ bột có bề mặt lớn (@fig:sep-air-back). Con số sau một phút khác con số sau mười phút, vậy kết quả phụ thuộc vào việc bạn ghi nhanh đến đâu.

::: figure fig:sep-air-back {fig=a1-02-air-takes-back width=1}
Một gam bột khô trên đĩa cân để hở, với các con số do chúng tôi đặt ra. Sau mười phút nó nặng thêm 25 mg, mà không có chút chất phân tích nào đi vào.
:::

Cách chữa là một cái lọ có nắp. Bột khô trong một lọ thuỷ tinh nhỏ có nút nhám, nguội đi trong một bình kín có chất hút ẩm (@sec:cry-four-ways-to-dry), và được cân khi nút vẫn đậy. Khối lượng sai làm gì với kết quả? Phần mẫu trông nặng hơn thật 2,5 phần trăm, nên hàm lượng tính ra thấp hơn thật khoảng 2,5 phần trăm. Đó là một sai số nhỏ khi đặt cạnh hệ số năm lần của lá tươi. Nhưng một phép phân tích tốt đòi hỏi sai số chỉ vài phần nghìn, và bạn đánh mất nó trong lúc đi tìm cái bút chì.

::: check chk:sep-which-basis
1. @fig:sep-check-basis có ba cái nhãn. Với mỗi nhãn, hãy nói con số tính trên khối lượng khô, tính trên khối lượng lúc bán, hay bạn không biết được.
2. Táo sấy cắt khoanh có 24 phần trăm nước và 1,2 mg sắt trong 100 g. (Các con số do chúng tôi đặt ra.) Trong 100 g chất khô có bao nhiêu sắt?
3. Người ta cân một thứ bột trong đĩa hở vào một ngày ẩm, rồi tìm sắt của nó bằng một phương pháp hoàn hảo. Kết quả quá cao hay quá thấp?
:::

::: figure fig:sep-check-basis {fig=a1-02-check-which-basis width=1}
Cho phần tự kiểm tra. Ba cái nhãn, đều do chúng tôi đặt ra.
:::
