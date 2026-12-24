---
title: Iodine, người trung gian
source: content/A1-quantitative-analysis/08-redox-titration/02-iodine-the-middleman.md
source_hash: 717f0cce
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà hoá học muốn đếm dichromate, oxygen, chlorine, iodate hay đồng(II) có thể học năm phương pháp. Phần lớn chỉ học một. Họ để cho chất ấy tạo ra iodine, rồi họ đếm iodine.

::: definition def:rdx-iodometry (Phép chuẩn độ iodine) {lean="none: một định nghĩa của một phương pháp, không có gì để chứng minh"}
Trong **phép chuẩn độ iodine**, chất phân tích lấy electron của iodide, chất có mặt với lượng dư. Iodine sinh ra được chuẩn độ bằng thiosulfate.
:::

@fig:rdx-made-and-counted cho thấy hai nửa của phương pháp. Người ta cũng có thể nhỏ thẳng iodine loãng vào một chất nhường electron. Trong tiếng Anh, cách trên có tên là iodometry, và nhiều cuốn sách gọi cách trực tiếp này là iodimetry, chỉ khác một chữ cái. Nó xuất hiện ở Mục 8.5.

::: figure fig:rdx-made-and-counted {fig=a1-08-iodine-made-and-counted width=1}
Hai nửa của phép chuẩn độ iodine. Bên trái, chất phân tích tạo ra iodine từ một lượng iodide nhiều hơn mức nó dùng được. Bên phải, thiosulfate từ burette đếm iodine.
:::

Hãy để ý điều bạn không cần biết: lượng iodide. Người cầm thìa có thể cho vào gấp đôi, và kết quả vẫn như cũ. Chỉ chất phân tích quyết định có bao nhiêu electron rời iodide. Phần iodide còn lại đứng đó và chờ.

## Vì sao nhiều iodide đến thế? {#sec:rdx-triiodide}

Nếu lượng iodide không cần chính xác thì vì sao các quy trình lại đòi nhiều như thế? Vì iodine tan kém trong nước. Nhưng một phân tử iodine và một ion iodide giữ lấy nhau, và cùng nhau chúng tạo thành một ion tan tốt (@fig:rdx-triiodide):
$$ \ce{I2 + I- <=> I3-} $$ {#eq:rdx-triiodide}

::: figure fig:rdx-triiodide {fig=a1-08-triiodide-holds-iodine width=0.8}
Một phân tử iodine, và ion triiodide mà nó tạo thành với iodide. Ion này là một hàng thẳng gồm ba nguyên tử.
:::

Vậy màu nâu trong bình phần lớn là của triiodide [@harvey94]. Với cuốn sổ thì không có gì thay đổi. Một $\ce{I3-}$ giữ một $\ce{I2}$, và nó lấy hai electron để trở thành ba ion iodide. Chương này viết $\ce{I2}$, như phần lớn mọi người, và muốn nói cả hai.

## Thiosulfate lấy con số của nó từ đâu {#sec:rdx-standard}

Không thể cân thiosulfate để làm chất chuẩn. Dung dịch của nó phân huỷ chậm, và một số vi khuẩn thậm chí còn sống bằng nó [@harvey94]. Vì vậy người ta đo nồng độ của nó, bằng một chất đáng tin. Một trong những chất ấy là potassium dichromate. NIST bán một chai 60 g kèm giấy chứng nhận: 99,9954 phần trăm, với độ không đảm bảo đo mở rộng là 0,0044 phần trăm. Giấy ấy yêu cầu mỗi phần cân phải từ 250 mg trở lên [@srm136f].

::: example ex:rdx-dichromate (Một con số cho burette)
Dichromate độc và có thể gây ung thư. Việc cân và việc chuẩn độ thuộc về một phòng thí nghiệm có người hướng dẫn, còn ở đây bạn làm phép tính.

Người ta cân một phần 0,2551 g. Với $M = \qty{294.18}{g/mol}$, đó là
$$ n = \frac{\qty{0.2551}{g} \times \qty{0.99995}{}}{\qty{294.18}{g/mol}} = \qty{0.8671}{mmol}. $$
Mỗi ion dichromate lấy sáu electron, theo con đường qua iodine, và mỗi thiosulfate nhường một. Vậy cái bình cần
$$ 6 \times \qty{0.8671}{mmol} = \qty{5.203}{mmol} $$
thiosulfate. Ở điểm cuối, burette chỉ 47,30 mL. Nồng độ là $5{,}203/47{,}30 = \qty{0.1100}{mol/L}$.
:::

Bây giờ burette đã có một con số, và nó nợ con số ấy của dichromate. Mỗi kết quả của những tuần sau đều treo vào một cái chai đó.

## Từ nâu đến không màu {#sec:rdx-starch}

Làm sao bạn thấy điểm cuối? Iodine giúp bằng chính màu của nó (@fig:rdx-straw). Lúc đầu cái bình có màu nâu. Từng giọt một, nó nhạt dần, cho đến khi vàng như rơm. Một lúc sau nó không còn màu, nhưng không ai nói được là ở giọt nào. Một màu vàng nhạt đang biến mất là một tín hiệu tồi.

Vì thế, khi bình có màu vàng rơm, người ta cho tinh bột vào. Chất lỏng lập tức chuyển thành xanh lam đậm. Vài giọt sau, màu xanh biến mất, từ giọt này sang giọt kế tiếp. Đó là điểm cuối.

::: figure fig:rdx-straw {fig=a1-08-straw-yellow-then-starch width=1}
Cái bình ở năm thời điểm, từ trái sang phải: nâu, vàng rơm, xanh sau khi có tinh bột, vẫn xanh khi còn một giọt nữa là đến điểm cuối, và không màu. Màu thật, trong một hình vẽ.
:::

Tinh bột làm gì? Một trong hai loại phân tử của nó là một chuỗi dài cuộn thành hình lò xo, và iodine nằm trong đường hầm bên trong (@fig:rdx-coil). Nó nằm ở đó thành một hàng nguyên tử iodine mang điện tích âm, nên việc này cần có iodide. Hàng ấy được xây chính xác ra sao thì người ta vẫn còn đang nghiên cứu [@wikipediastarchtest2026]. Màu rất mạnh, và mắt nhận ra nó khi trong một lít chỉ có 20 µmol iodine [@wikipediastarchtest2026].

::: figure fig:rdx-coil {fig=a1-08-coil-of-starch interactive=coil-of-starch width=0.8}
Một đoạn chuỗi tinh bột cuộn thành lò xo, với một hàng iodine trong đường hầm. Bạn có thể xoay mô hình. Đây là một mô hình để nhìn, và vị trí của các nguyên tử không lấy từ một phép đo.
:::

@fig:rdx-three-views đặt ba điều cạnh nhau: điều bạn thấy, việc các hạt làm, và điều bạn viết.

::: figure fig:rdx-three-views {fig=a1-08-three-views-iodine-end width=1}
Giọt cuối cùng trong ba cách nhìn. Bạn thấy màu xanh biến mất. Các hạt iodine rời cuộn lò xo và trở thành iodide. Phương trình đếm hai thiosulfate cho mỗi iodine.
:::

Vì sao không cho tinh bột vào ngay từ đầu? Khi bình còn nâu thì có rất nhiều iodine, và nó chui vào các cuộn lò xo nhiều đến mức thứ màu sẫm ấy vón lại thành cục. Iodine ở giữa một cục gặp thiosulfate rất muộn. Màu xanh biến mất, một lúc sau trở lại, và burette đã đi tiếp mất rồi (@fig:rdx-too-early). Ở màu vàng rơm thì chỉ còn lại một ít, và các cuộn lò xo trả nó lại rất nhanh.

::: figure fig:rdx-too-early {fig=a1-08-starch-too-early width=1}
Tinh bột ngay từ đầu và tinh bột gần điểm cuối. Bên trái, nhiều iodine bị nhốt trong các cục, và thiosulfate chỉ đến được mặt ngoài. Bên phải, vài cuộn lò xo giữ vài iodine. Hình vẽ ý tưởng, không theo tỉ lệ.
:::

## Hai lỗ hổng trong hàng {#sec:rdx-leaks}

Định luật của cuốn sổ đòi hỏi không ai lấy đồng xu ra khỏi hàng và không ai bỏ thêm vào. Trong một cái bình mở, cả hai chuyện đều xảy ra (@fig:rdx-leaks).

**Iodine bỏ đi.** Nó dễ bay hơi, nên một phần của nó đi vào không khí ở trên chất lỏng. Thứ đã bỏ đi thì không được đếm. Bạn cần quá ít thiosulfate.

**Không khí đi vào.** Oxygen lấy electron của iodide, chậm thôi, nhưng nhanh hơn trong acid và dưới ánh sáng mạnh:
$$ \ce{O2 + 4I- + 4H+ -> 2I2 + 2H2O} $$ {#eq:rdx-air}
Iodine này không do chất phân tích tạo ra, thế mà nó vẫn được đếm. Bạn cần quá nhiều thiosulfate.

::: figure fig:rdx-leaks {fig=a1-08-two-leaks width=1}
Hai lỗ hổng. Iodine thoát ra không khí, còn oxygen đi vào và tạo ra thứ iodine mà không ai đặt mua. Một cái nút, một chỗ mát và tối, cùng với ít thời gian, bịt được cả hai.
:::

Một bên làm mất và bên kia làm thêm. Chúng có triệt tiêu nhau được không? Đôi khi có, vào một ngày may mắn. Nhưng hai bên phụ thuộc vào những thứ khác nhau: vào luồng gió trên miệng bình, vào acid, vào ánh sáng. @fig:rdx-leak-clock cho thấy một cái bình do chúng tôi đặt ra, trong đó hai sai lệch thậm chí không giữ nguyên thứ tự.

::: figure fig:rdx-leak-clock {fig=a1-08-leak-clock width=1}
Sai lệch trong một bình mở và trong một bình đậy kín, theo từng phút. Các con số do chúng tôi đặt ra. Quy tắc mà chúng cho thấy là chờ đợi thì đắt hơn vội vàng, và một cái nút có ích.
:::

Cách chữa rất rẻ: một cái nút trên bình, nhiều iodide (nó giữ iodine lại), một cái tủ tối trong lúc iodine hình thành, rồi chuẩn độ mà không nghỉ uống cà phê.

::: example ex:rdx-bleed (Một phần trăm bay vào không khí)
Trong @ex:rdx-dichromate, 1 phần trăm iodine bỏ đi trước khi được đếm. *Nồng độ của thiosulfate* sai về phía nào?

Burette dừng sớm 1 phần trăm, ở 46,83 mL. Lượng 5,203 mmol đến từ cái cân và không thay đổi. Vậy nồng độ tính ra là $5{,}203/46{,}83 = \qty{0.1111}{mol/L}$, *cao* hơn 1 phần trăm.

Tuần sau, cũng burette ấy được dùng cho một mẫu. Nếu bình đó được đậy kín thì thể tích của nó đúng, nó được nhân với một nồng độ quá cao, và kết quả *cao* hơn 1 phần trăm. Nếu mẫu cũng bị rò thì thể tích của nó nhỏ hơn 1 phần trăm, và hai sai lệch triệt tiêu nhau.
:::

Đó là một bài học lạ. Cùng một lỗ hổng làm chất chuẩn quá cao và làm mẫu quá thấp. Khi cả hai rò như nhau thì kết quả đúng, vì một lí do mà không ai biết. Rồi một đồng nghiệp cẩn thận đậy nút bình đựng mẫu, và kết quả lại xấu đi! Vì vậy, hãy làm chất chuẩn và mẫu theo cùng một cách, hoặc bịt lỗ hổng ở cả hai.

::: check chk:rdx-early-or-late
@fig:rdx-check-early có bốn hàng: một chỗ rò, trong bình của chất chuẩn hoặc trong bình của một mẫu.

1. Với mỗi hàng, burette dừng quá sớm hay quá muộn?
2. Rốt cuộc, kết quả của mẫu quá cao hay quá thấp? Ở hàng có chỗ rò trong bình chất chuẩn, chính mẫu được chuẩn độ không có lỗi nào.
3. Ở hàng nào thì không khí giúp cho người muốn tìm thấy nhiều oxygen trong một con sông?
:::

::: figure fig:rdx-check-early {fig=a1-08-check-early-or-late width=1}
Dùng cho phần kiểm tra. Hai chỗ rò và hai cái bình, với những ô để trống.
:::
