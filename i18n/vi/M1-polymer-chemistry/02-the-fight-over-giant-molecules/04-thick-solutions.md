---
title: Những dung dịch đặc sánh
source: content/M1-polymer-chemistry/02-the-fight-over-giant-molecules/04-thick-solutions.md
source_hash: 19dff3ac
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mật ong hay nước {#sec:gnt-honey}

Cho một thìa đường vào một cốc nước và khuấy. Bạn không cảm thấy khác gì. Bây giờ hãy nghĩ đến nước xốt. Người nấu đã cho vào đó một thìa tinh bột, và khi nóng nó đặc sánh lại. Cả hai đều làm từ các vòng đường. Trong đường chúng bơi từng đôi, còn trong tinh bột hàng nghìn vòng nối liền nhau.

Một sợi dài trong chất lỏng đang chảy thì rất vướng. Đầu trước của nó bị một lớp chảy nhanh kéo đi, đầu sau bị một lớp chảy chậm giữ lại. Nó quay, nó lôi chất lỏng theo, và nó làm thế trong một khoảng không rộng hơn chính sợi ấy rất nhiều. Vì vậy một nhúm mạch dài làm đặc sánh được cả một lít.

::: figure fig:gnt-honey {fig=m1-02-honey-or-water width=1}
Hai dung dịch chảy xuống trên một tấm kính, cùng một khối lượng phân tử nhỏ ở bên trái và mạch dài ở bên phải. Vạch dấu cho thấy mỗi bên đã đi được bao xa trong cùng một thời gian. Hình vẽ.
:::

Staudinger biến điều này thành một dụng cụ. Thời gian một chất lỏng cần để chảy qua một ống thuỷ tinh hẹp có thể đo bằng đồng hồ bấm giây. Cách này không cần vách, không cần phản ứng, cũng không cần kiên nhẫn đợi nhiều ngày. Ông cần một con số thuộc về *mạch*, không thuộc về độ đậm đặc của dung dịch.

## Một con số cho một mạch {#sec:gnt-viscosity-number}

Gọi $\eta_0$ là độ nhớt của dung môi tinh khiết và $\eta$ là độ nhớt của dung dịch. Phần mà dung dịch nhớt thêm lên là $(\eta - \eta_0)/\eta_0$. Có gấp đôi polymer thì phần này lớn khoảng gấp đôi, vậy hãy chia cho khối lượng $\rho$ của polymer trong một đơn vị thể tích. Gần xong rồi. Nhưng những mạch chạm vào nhau thì cản nhau, và thương số nhích dần lên theo $\rho$. Vậy hãy kéo nó trở về một dung dịch mà trong đó mỗi mạch ở một mình (@fig:gnt-viscosity-number).

::: definition def:gnt-limiting-viscosity (Độ nhớt đặc trưng) {lean="none: định nghĩa của một giới hạn; giới hạn có tồn tại hay không là chuyện của phép đo"}
**Độ nhớt đặc trưng** là
$$ [\eta] = \lim_{\rho \to 0} \frac{\eta - \eta_0}{\eta_0\,\rho} . $$ {#eq:gnt-eta}
Nó có đơn vị của một thể tích chia cho một khối lượng, và chúng tôi cho nó bằng mL/g. Hai dấu ngoặc vuông thuộc về kí hiệu. Trong tiếng Anh, tên của nó là *limiting viscosity number*, và nhiều sách gọi nó là *intrinsic viscosity*.
:::

::: figure fig:gnt-viscosity-number {fig=m1-02-viscosity-number width=1}
Cách tìm giới hạn: bốn dung dịch, và một đường thẳng kéo về không. Mẫu do chúng tôi đặt ra.
:::

Một con số như thế cho cảm giác gì? Mẫu dài nhất của bài giảng có $[\eta] = \qty{521}{mL/g}$. Một gam trong một lít làm dung dịch nhớt thêm $0{,}521$, tức là thêm một nửa. Nếu cũng một gam ấy được vo thành những viên bi nhỏ và cứng, một định luật của Einstein sẽ đúng, $[\eta] = 2{,}5\,V$, trong đó $V$ là thể tích của một gam [@wikipediaintrinsicviscosity2026]. Với một chất có 1,3 g/mL thì đó là 1,9 mL/g, và một gam trong một lít chỉ làm nó nhớt thêm hai phần nghìn. Mạch làm được gấp 270 lần. Nó không thể là một viên bi nhỏ và cứng. Nó phải vươn ra rất xa trong chất lỏng.

## Tám mẫu và một đường thẳng {#sec:gnt-eight-samples}

Bây giờ đến cây cầu. Với những mẫu ngắn của trang mở đầu, độ dài đã được biết bằng hai phương pháp. Staudinger cũng đo độ nhớt đặc trưng của chúng, và ông thấy rằng mỗi mắt xích góp thêm một lượng như nhau. Rồi ông lấy những mẫu dài hơn, có từ 79 đến 780 mắt xích. Độ dài của chúng chỉ biết được từ áp suất thẩm thấu. Nếu chúng là mạch cùng loại, chỉ dài hơn, thì cùng quy tắc ấy phải đúng. Còn nếu chúng là cụm thì có lí do gì để nó đúng?

::: figure fig:gnt-eight-samples {fig=m1-02-staudingers-eight-samples width=1}
Tám mẫu cellulose acetate: độ nhớt đặc trưng theo số mắt xích. Đường thẳng đi qua điểm không. Một điểm nằm thấp. Số đo, từ Bảng 6 của bài giảng [@staudinger1953, page 406].
:::

Quy tắc đúng. Số mắt xích gấp mười thì con số lớn khoảng gấp mười. Nó không đúng đến chữ số cuối: các mẫu ngắn cho khoảng 0,60 mL/g cho mỗi mắt xích, và các mẫu dài cho khoảng 0,65. Một trong tám điểm nằm lệch khỏi đường thẳng, và chính bạn sẽ lo việc ấy trong @sec:gnt-staudingers-table. Bây giờ hãy để nó sang một bên.

::: law law:gnt-staudinger (Định luật Staudinger) {evidence=lab:gnt-staudingers-table lean="none: một quy tắc kinh nghiệm, một đường thẳng qua các điểm đo"}
Với những mạch cùng loại trong cùng một dung môi, độ nhớt đặc trưng tăng theo số mắt xích. Với một số mạch cứng, như mạch của cellulose acetate, nó tăng theo tỉ lệ thuận:
$$ [\eta] = K_\mathrm{m}\,x . $$ {#eq:gnt-staudinger}
Với phần lớn các mạch, nó tăng chậm hơn, theo một luỹ thừa của khối lượng mol:
$$ [\eta] = K M^{a} . $$ {#eq:gnt-power}
Các hằng số $K_\mathrm{m}$, $K$ và $a$ thuộc về một polymer trong một dung môi ở một nhiệt độ. Chúng phải được đo.
:::

::: example ex:gnt-line-of-1953 (Hai điểm cho độ dốc)
Lấy mẫu ngắn nhất và mẫu dài nhất trong tám mẫu. Chúng có 79 mắt xích với 52,8 mL/g và 780 mắt xích với 521 mL/g. Số mũ $a$ là bao nhiêu?

Số mắt xích tăng $780/79 = 9{,}87$ lần, độ nhớt đặc trưng tăng $521/52{,}8 = 9{,}87$ lần. Hai thừa số bằng nhau, vậy
$$ a = \frac{\log \qty{9.87}{}}{\log \qty{9.87}{}} = \qty{1.00}{} . $$

Và hằng số là $K_\mathrm{m} = \qty{521}{mL/g}/780 = \qty{0.67}{mL/g}$ cho mỗi mắt xích.

*Kiểm tra:* một đường thẳng qua cả bảy điểm tốt có độ dốc 1,01 (@fig:gnt-log-log). Nếu hai điểm cho đúng như bảy điểm đến chữ số cuối cùng thì mới là lạ.
:::

::: figure fig:gnt-log-log {fig=m1-02-log-log-of-1953 width=1}
Cũng những mẫu ấy trên hai trục logarit. Độ dốc của đường thẳng qua bảy điểm đặc là 1,01. Điểm rỗng được bỏ ra. Số đo, từ cùng bảng ấy.
:::

Bây giờ hãy xem đường thẳng này là gì, và không là gì. Nó không phải là một định luật mà ai đó đã suy ra từ chuyển động của các sợi trong chất lỏng. Nó là một đường thẳng đi qua các điểm. Nó cho bạn biết độ dài của một mẫu mới từ một đồng hồ bấm giây, *nếu* mẫu ấy cùng loại và *nếu* trước đó có người đã đo những mẫu khác bằng một cách khác. Độ nhớt không đếm gì cả. Áp suất thẩm thấu đã dạy nó đếm.

## Que hay cuộn? {#sec:gnt-rod-or-coil}

Staudinger đúng về mạch. Về hình dạng của nó, ông chỉ đúng một phần. Hãy lấy trường hợp đơn giản nhất. Một cái que mảnh dài gấp đôi thì quét qua một hình tròn có diện tích gấp bốn. Với những que cứng, số mũ $a$ thậm chí sẽ là 2. Với một mạch mềm dẻo, co lại thành một cuộn lỏng, $a$ nằm giữa 0,5 và 0,8 [@wikipediamarkhouwink2026]. Cellulose, với những vòng cứng của nó, nằm giữa hai loại ấy, và vì thế số 1,0 của nó là chuyện tình cờ của riêng loại mạch này, không phải định luật tự nhiên.

::: figure fig:gnt-rod-or-coil {fig=m1-02-rod-or-coil width=1}
Khoảng không mà một phân tử quét qua thay đổi ra sao khi nó dài gấp đôi. Một cái que quét thêm rất nhiều, một cuộn quét thêm một ít. Hình vẽ, với các số mũ lấy từ bài.
:::

Đến năm 1953, chính Staudinger cũng nói như vậy. Tỉ lệ thuận đơn giản đúng cho một số chất, "nhất là các polysaccharide" (polisaccarit), còn với những chất khác thì có một hệ thức phức tạp hơn. Trong dung dịch, sợi "cuộn lại", và cuộn nhiều hơn trong một dung môi kém so với trong một dung môi tốt [@staudinger1953, pages 411-412]. Thật hay khi đọc thấy một người có thể thắng một cuộc tranh cãi dài mà vẫn sửa lại đường thẳng của mình.

Một cuộn lấp khoảng không của nó ra sao là câu hỏi cho Tập M4. Với ta, một lời cảnh báo là đủ. Độ nhớt đặc trưng chỉ biến thành khối lượng mol khi có các hằng số của đúng polymer ấy trong đúng dung môi ấy.

::: check chk:gnt-read-the-line
@fig:gnt-check-line là một đường thẳng giống như trong @fig:gnt-eight-samples.

1. Một mẫu cellulose acetate trong cùng dung môi có 200 mL/g. Nó có bao nhiêu mắt xích? Khối lượng mol của nó là bao nhiêu?
2. Có người dùng đường thẳng này cho một mẫu cao su trong xăng. Bạn nói gì với người ấy?
:::

::: figure fig:gnt-check-line {fig=m1-02-check-read-the-line width=1}
Cho @chk:gnt-read-the-line. Đường thẳng là $[\eta] = \qty{0.66}{mL/g} \times x$. Kết quả tính.
:::
