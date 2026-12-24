---
title: Phần trăm của cái gì?
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/04-percent-of-what.md
source_hash: 3b6de9ca
translator: agent:vi-2026-12
reviewed_by: ""
---

Người thợ làm bánh nói "38 phần trăm ổ bánh này là nước". Nhà khoa học nhìn chính ổ bánh ấy và nói "nó có 61 phần trăm nước". Không ai nhầm cả. Họ lấy hai cái tổng khác nhau làm một trăm phần trăm.

## Ướt và khô {#sec:ucf-wet-and-dry}

Người thợ làm bánh chia lượng nước cho *cả ổ bánh*. Nhà khoa học chia nó cho *phần khô của bánh*, tức là tất cả những gì trong ổ bánh không phải là nước. Cách thứ nhất gọi là tính theo *cơ sở ướt*, cách thứ hai là tính theo *cơ sở khô*.

::: example ex:ucf-wet-bread (Một ổ bánh, hai con số)
*Câu hỏi.* Một ổ bánh nặng 1,000 kg, và 38 phần trăm của nó là nước. Cứ mỗi kilôgam phần khô thì có bao nhiêu nước?

*Các phần.* Ổ bánh có 0,380 kg nước và 0,620 kg phần khô.

*Cách khô.*
$$ \frac{\qty{0.380}{kg}}{\qty{0.620}{kg}} = \qty{0.613}{} $$
Vậy cứ mỗi kilôgam phần khô thì có 0,613 kg nước, hay "61 phần trăm theo cơ sở khô".

*Nhìn lại.* Với cách ướt, bạn không bao giờ vượt quá 100 phần trăm. Với cách khô thì có thể: một lát dưa có 90 phần trăm nước thì cứ mỗi kilôgam phần khô có 9 kg nước. Đó là 900 phần trăm. Con số 38 phần trăm là số tròn của chúng tôi cho một ổ bánh mới ra lò.
:::

::: figure fig:ucf-percent-of-what {fig=t1-02-percent-of-what width=1}
Một ổ bánh và hai thanh. Phần nước ở hai thanh như nhau. Thanh trên so nó với cả ổ bánh, thanh dưới so nó với phần khô.
:::

Tại sao lại có người dùng cách khô kì lạ này? Vì phần khô *ở lại*. Khi ổ bánh khô dần trên kệ, nước đi mất và khối lượng cả ổ cũng giảm theo. Với cách ướt, cả hai con số của phân số cùng thay đổi một lúc. Với cách khô, chỉ có nước thay đổi, còn con số dưới gạch phân số đứng yên. Nhờ thế mà tính dễ, như bạn sẽ thấy ở @sec:ucf-what-stays.

Nếu $w$ là phần của nước trong cả ổ thì lượng nước cho mỗi kilôgam chất khô là
$$ \frac{w}{1-w} . $$ {#eq:ucf-dry-basis}
Hãy thử với $w = 0{,}38$, và bạn lại được 0,613.

## Khí ướt và khí khô {#sec:ucf-wet-gas}

Với chất khí cũng xảy ra đúng chuyện này, và ở đó người ta dễ bỏ qua hơn. Khí trong ống khói của một nồi hơi có rất nhiều hơi nước. Nhiều máy đo không chịu được nước, nên khí được làm nguội và làm khô trước khi đo. Khi ấy máy nhìn thấy một chất khí *không có* nước, và mọi phần đều lớn hơn.

::: figure fig:ucf-wet-and-dry-gas {fig=t1-02-wet-and-dry-gas width=1}
Sáu mươi hai phân tử của một khí ống khói, và cũng khí ấy sau khi lấy đi mười phân tử nước. Hai phân tử oxygen vẫn là hai.
:::

Hãy đếm trong @fig:ucf-wet-and-dry-gas. Trong khí ướt, 2 trên 62 phân tử là oxygen, tức 3,2 phần trăm. Trong khí khô là 2 trên 52, tức 3,8 phần trăm. Không có oxygen nào đi thêm vào cả. Một quy định có thể ghi "nhiều nhất 3,5 phần trăm oxygen". Nồi hơi này có đạt không? Bạn không thể nói được khi chưa biết quy định ấy nói về khí nào. Trong một bản báo cáo, chữ "khô" bé nhỏ bên cạnh một phần trăm đáng giá bằng tiền.

## Bao nhiêu phần trong một triệu {#sec:ucf-ppm}

Phần trăm là số phần trong một trăm. Với những thứ hiếm, có một đơn vị mịn hơn: *ppm*, tức phần triệu. Một phần trăm là 10 000 ppm.

::: figure fig:ucf-ppm-square {fig=t1-02-ppm-square width=1}
Một hình vuông nghìn điểm nhân nghìn điểm có một triệu điểm. Một điểm là 1 ppm. Ô cửa sổ nhỏ bên phải cho thấy một góc của nó, phóng to lên rất nhiều.
:::

Không khí khô có khoảng 420 ppm carbon dioxide [@nasaearthfacts2026]. Bạn lại phải hỏi: phần của cái gì, trong một triệu cái gì? Với chất khí, đó là số phân tử trong một triệu phân tử. Với nước, đó hầu như luôn là khối lượng: 1 mg trong một kilôgam nước là 1 ppm. Một lít nước nặng khoảng một kilôgam, nên 1 ppm trong nước là khoảng 1 mg trong một lít.

Số phần nhỏ không có nghĩa là "không có gì". 1 ppm quan trọng đến đâu là tuỳ vào chất, và không đơn vị nào nói được cho bạn điều đó.

## Khi tổng không bằng một trăm {#sec:ucf-not-a-hundred}

Bạn cộng các phần trong một bảng và được 103. Làm gì bây giờ? Đừng bớt con số lớn nhất đi cho đến khi vừa khớp. Trước hết hãy hỏi vì sao. Có ba lí do thường gặp, và @fig:ucf-sum-is-not-hundred cho thấy cả ba.

::: figure fig:ucf-sum-is-not-hundred {fig=t1-02-sum-is-not-hundred width=1}
Một nhãn bánh mì, làm riêng cho cuốn sách này, và ba lí do khiến các phần trong một danh sách cộng lại không ra một trăm.
:::

- *Có thứ được đếm hai lần.* "Tinh bột và đường 44, trong đó đường 3" là một con số và một phần của chính nó. Nếu bạn cộng cả hai, đường nằm trong tổng của bạn hai lần. Trên nhãn này, cả lỗi chỉ là ở đó: bỏ nó đi thì tổng bằng 100.
- *Hai cái tổng khác nhau nằm trong một danh sách.* Nước là phần của cả ổ bánh, còn chất béo là phần của phần khô. Những con số như vậy tuyệt đối không được cộng với nhau.
- *Các con số được làm tròn, hoặc được đo riêng từng cái.* Ba phần bằng nhau, mỗi phần là 33 phần trăm, và tổng của chúng là 99. Trang của NASA có các con số về không khí nói thẳng điều này: chúng cộng lại không đúng bằng 100 [@nasaearthfacts2026]. Khoảng lệch kiểu này thì nhỏ. Nó trung thực, và bạn cứ để nguyên.

Trường hợp thứ tư là tổng *nhỏ hơn* một trăm. Khi đó có một thứ mà chưa ai gọi tên. Đó có thể là dòng hữu ích nhất trong bảng, và Chương 3 biến nó thành một công cụ.

::: figure fig:ucf-check-wet-dry {fig=t1-02-check-wet-dry width=1}
Dành cho câu hỏi 1 dưới đây. Một xe cỏ trước và sau vài ngày phơi nắng. Lần nào nước cũng được ghi là phần của tổng.
:::

::: check chk:ucf-percent-of-what
1. Hãy nhìn cỏ tươi và cỏ khô trong @fig:ucf-check-wet-dry. Ngày đầu, trong xe cỏ có bao nhiêu chất khô? Cuối cùng còn bao nhiêu? Cỏ khô nặng bao nhiêu?
2. Một người bán gỗ bán gỗ "có 25 phần trăm nước, theo cơ sở khô". Có bao nhiêu nước trong 100 kg gỗ này?
3. Một chất khí có 5 phần trăm hơi nước. Phần của oxygen lớn hơn trong khí ướt hay trong khí khô?
4. Một danh sách ghi: 60 phần trăm công nhân đi làm bằng xe buýt, 30 phần trăm bằng ô tô, và 25 phần trăm số người đi ô tô thì đi chung xe. Tổng là 115. Sai ở đâu?
:::
