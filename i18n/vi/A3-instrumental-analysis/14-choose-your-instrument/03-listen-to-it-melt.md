---
title: Lắng nghe nó nóng chảy
source: content/A3-instrumental-analysis/14-choose-your-instrument/03-listen-to-it-melt.md
source_hash: 2894cccf
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai cái khay trong một cái lò {#sec:pik-two-pans}

Hàng cuối của bảng không có ngọn đèn nào. Nó chỉ hỏi một điều: mẫu lấy vào bao nhiêu nhiệt khi nóng lên?

Hãy hình dung một cái lò nhỏ, kín, bên trong có hai cái khay bằng kim loại mỏng. Một khay đựng vài miligam mẫu. Khay kia để trống. Mỗi phút lò lại nóng thêm một nấc bằng nhau, và cả hai khay phải theo kịp. Khi chưa có gì xảy ra, hai khay cần lượng nhiệt gần như nhau. Rồi mẫu bắt đầu nóng chảy. Nóng chảy thì cần nhiệt, và nhiệt độ của một chất rắn đang nóng chảy không chịu tăng (@sec:mel-tube). Muốn giữ cho hai khay bằng nhau, lúc này phải cấp thêm nhiệt cho mẫu. Máy ghi lại phần thêm ấy (@fig:pik-two-pans-one-oven).

::: figure fig:pik-two-pans-one-oven {fig=a3-14-two-pans-one-oven width=1}
Hai khay trong một lò. Trong lúc chất rắn nóng chảy, nhiệt đi vào khay có mẫu nhiều hơn. Đường cong cho thấy hiệu của hai bên, và nó tạo thành một ngọn đồi.
:::

::: definition def:pik-calorimetry (Phép đo nhiệt lượng quét vi sai) {lean="none: tên của một phương pháp"}
Trong **phép đo nhiệt lượng quét vi sai** (differential scanning calorimetry, DSC), một mẫu và một khay trống được làm nóng cùng nhau với nhịp đều, và máy ghi lại hiệu của lượng nhiệt chảy vào chúng [@wikipediadsc2026]. Đường cong của hiệu này theo nhiệt độ cho biết mẫu nóng chảy khi nào và cần bao nhiêu nhiệt.
:::

Cái tên dài nói lên điều ấy bằng ba phần. *Vi sai*: hiệu của hai khay. *Quét*: đi qua hết nhiệt độ này đến nhiệt độ khác. *Đo nhiệt lượng*: thứ được đo là nhiệt.

Năm cái hộp ở đâu? Nguồn là bộ phận đun nóng. Mẫu tự làm bộ chọn cho mình, vì chính nó quyết định sẽ nóng chảy ở nhiệt độ nào. Đầu dò so sánh hai nhiệt kế. Con số là một diện tích: ngọn đồi, từ chân bên trái đến chân bên phải, là nhiệt nóng chảy.

## Ngọn đồi nghiêng về bên trái {#sec:pik-hill}

Ngọn đồi nói gì về *độ tinh khiết*? Từ F2 bạn biết rằng một phân tử lạ trong phần lỏng làm hạ nhiệt độ nóng chảy (@law:mel-lowering). Định luật ấy nói về tinh thể cuối cùng. Ngọn đồi cho thấy cả con đường dẫn đến đó.

Hãy đi theo con đường ấy từ đầu. Vài tinh thể nóng chảy, và mọi phân tử lạ đi vào giọt đầu tiên nhỏ xíu này. Trong một giọt nhỏ, chúng chen chúc nhau, nên giọt ấy đã lỏng ở nhiệt độ thấp hơn $T_0$ rất nhiều. Thêm chất rắn nóng chảy, giọt lớn lên, và vẫn những phân tử lạ ấy bị pha loãng dần. Vậy các tinh thể tiếp theo cần nhiệt độ cao hơn. Cuối cùng tất cả đều lỏng, các phân tử lạ loãng hết mức có thể, và tinh thể cuối cùng biến mất.

::: law law:pik-purity (Điểm cuối của sự nóng chảy) {lean="none: một định luật cho chất lỏng lí tưởng; lí do của nó là phần suy dẫn bên dưới"}
Một chất rắn nóng chảy ở $T_0$ khi nó tinh khiết, và để nóng chảy thì một mol cần nhiệt $\Delta H$. Giả sử một phần nhỏ $x$ của tất cả các phân tử là phân tử lạ, chúng tan trong phần lỏng và không đi vào tinh thể. Khi ấy phần rắn cuối cùng biến mất ở một nhiệt độ thấp hơn, với độ hạ
$$ T_0 - T_\text{end} = \frac{R\,T_0^2}{\Delta H}\,x . $$ {#eq:pik-end}
Khi một phần $F$ của chất rắn đã nóng chảy, độ hạ của nhiệt độ là
$$ T_0 - T = \frac{R\,T_0^2}{\Delta H}\,\frac{x}{F} . $$ {#eq:pik-half-melted}
Lúc đã chảy một nửa, $F = \tfrac12$, độ hạ này gấp đôi độ hạ ở điểm cuối.
:::

Chỉ số "end" ở $T_\text{end}$ nghĩa là điểm cuối.

::: derivation der:pik-purity (Vì sao lúc chảy một nửa thì độ hạ gấp đôi) {lean="none: một định luật đã biết và một phép chia"}
*Bước 1. Lấy định luật đã biết.* Với nước đá, P3 đã tìm ra rằng một phần lỏng có phần $x_\text{melt}$ là phân tử lạ thì cân bằng với tinh thể của nó ở một nhiệt độ thấp hơn, và độ hạ là $R\,T_0^2\,x_\text{melt}/\Delta H$ (@der:osm-freezing, bước 4, trước khi nồng độ molan đi vào). Chỉ số "melt" nghĩa là trong phần lỏng. Trong đó không có gì là riêng của nước.

*Bước 2. Đếm các phân tử lạ trong phần lỏng.* Giả sử có tất cả $n$ phân tử, và $x\,n$ trong số đó là phân tử lạ. Nếu không phân tử lạ nào đi vào tinh thể thì cả $x\,n$ đều ở trong phần lỏng ngay từ giọt đầu tiên. Phần lỏng chứa khoảng $F\,n$ phân tử. Vậy
$$ x_\text{melt} = \frac{x\,n}{F\,n} = \frac{x}{F} . $$

*Bước 3. Thay vào.* Ta được @eq:pik-half-melted. Với $F = 1$ thì đó là @eq:pik-end, và với $F = \tfrac12$ thì gấp đôi.

*Nó đúng ở đâu?* Phần $x_\text{melt}$ phải nhỏ. Với $x = 0{,}01$ và $F = 0{,}1$, nó đã là một phần mười, và định luật bắt đầu cong đi. Với giọt đầu tiên, khi $F$ gần bằng 0, định luật cho kết quả vô nghĩa.
:::

::: example ex:pik-one-percent (Một phần trăm trong benzoic acid)
Benzoic acid tinh khiết nóng chảy ở 395,52 K, và việc ấy cần 18,0 kJ/mol [@linstrom2026]. Một phần trăm số phân tử là phân tử lạ. Điểm cuối của sự nóng chảy ở đâu, và chỗ chảy một nửa ở đâu?

*Hệ số:*
$$ \frac{R\,T_0^2}{\Delta H} = \frac{\qty{8.314}{} \times \qty{395.52}{}^2}{\qty{18000}{}} = \qty{72.3}{}\ \text{K} . $$

*Điểm cuối* thấp hơn $72{,}3 \times 0{,}01 = 0{,}72$ K, tức là ở 394,80 K.

*Lúc chảy một nửa*, độ hạ gấp đôi, 1,45 K, tức là ở 394,07 K. Khi mới chảy một phần mười, độ hạ là 7,2 K.

*Nhìn vào độ lớn.* Một phân tử lạ trong một trăm phân tử dời điểm cuối chưa đến một độ. Nhưng ngọn đồi bắt đầu sớm hơn nhiều độ. *Hình dạng* cho biết nhiều hơn vị trí.
:::

::: figure fig:pik-hill-of-melting {fig=a3-14-hill-of-melting width=1 interactive=add-an-impurity}
Các ngọn đồi tính từ @eq:pik-half-melted cho benzoic acid có 0,2 và 1 phần trăm phân tử lạ, một mô hình với cái lò hoàn hảo. Phần nhiệt dưới 388 K được bỏ qua. Trong sách trên trang web, bạn tự chọn phần phân tử lạ.
:::

Vậy ta có thể đọc ngược một ngọn đồi. Hãy đo nhiệt độ ở vài phần $F$, vẽ nó theo $1/F$, và bạn được một đường thẳng. Độ dốc của đường ấy cho $x$, và điểm bắt đầu của nó ở $1/F = 0$ cho $T_0$. Để làm việc này bạn cần nhiệt nóng chảy, nhưng không cần một chất chuẩn đã cân của chất lạ. Trong tập này, đó là điều hiếm có.

## Những gì ngọn đồi không thấy {#sec:pik-not-seen}

Cách này có ba điểm mù. F2 đã gặp chúng với một cái ống và một con mắt (@sec:mel-what-counts), và hai cái khay cũng không thoát được.

::: figure fig:pik-what-melting-does-not-see {fig=a3-14-what-melting-does-not-see width=1}
Hai thứ lạ trong một chất rắn đang nóng chảy. Bên trái, chúng tan trong phần lỏng và làm hạ nhiệt độ. Bên phải là một hạt cát. Nó không tham gia, và ngọn đồi trông như của chất tinh khiết.
:::

- Một chất lạ *không tan* trong phần lỏng thì không làm thay đổi gì. Một thứ bột có 5 phần trăm cát cho ngọn đồi của một chất rắn tinh khiết. Ngọn đồi ấy chỉ nhỏ đi 5 phần trăm.
- Một phân tử lạ lọt được *vào trong tinh thể* thì phá hỏng bước 2 của phần suy dẫn. Nó thậm chí có thể làm nhiệt độ tăng lên.
- Một chất *bị phân huỷ* trong lúc nóng chảy cho một ngọn đồi vô nghĩa.

Và ngọn đồi không biết tên ai. Nó đếm các phân tử lạ mà không nói chúng là gì. Muốn biết tên thì đã có những hàng khác.

Đây là câu trả lời cho một ý nghĩ nghe rất chắc chắn: "Chúng tôi đã tìm và không thấy gì, vậy nó tinh khiết." Bạn đã tìm bằng *một* cái máy. Nó chỉ tìm được những gì nó nhìn thấy được. @mis:pik-not-found-is-pure sẽ quay lại chuyện này.

::: example ex:pik-four-calorimeters (Nhiều giá trị cho một lượng nhiệt)
Trang WebBook liệt kê mười giá trị cho nhiệt nóng chảy của benzoic acid. Ba giá trị được đo cẩn thận nhất là 18,00; 18,01 và 18,06 kJ/mol. Ba giá trị đo bằng hai cái khay là 16,99; 17,1 và 17,3 kJ/mol [@linstrom2026]. Điều này cho bạn biết gì về cái máy nhanh?

*So với 18,0.* Ba giá trị ấy thấp hơn 5,6; 5,0 và 3,9 phần trăm. Các giá trị cẩn thận khớp nhau trong vòng 0,4 phần trăm.

*Đọc kết quả.* Ba giá trị nhanh phân tán khoảng 1 phần trăm, và tất cả lệch về cùng một phía. Đó là độ chệch, không phải nhiễu (@def:tru-trueness).

*Cách nhanh có tồi không?* Nó cần vài miligam và chưa đến một giờ, còn cách cẩn thận cần một ngày trở lên. Các thời gian này là chúng tôi đoán. Nếu câu hỏi của bạn cho phép sai số 6 phần trăm thì cách nhanh đủ tốt. Nếu không, nó cần một chất chuẩn. *Nhìn thêm một điều nữa:* ba nhiệt độ ghi bên cạnh các giá trị này trải từ 394,4 đến 396,9 K. Khoảng ấy lớn bằng độ hạ mà 3 phần trăm phân tử lạ gây ra. Vậy nhiệt kế của lò cũng cần một chất chuẩn, trước khi có ai nói đến độ tinh khiết.
:::

## Một tinh thể cho thấy các góc của nó {#sec:pik-angles}

Có thể hỏi một chất rắn thêm một câu nữa, và câu ấy có những tập riêng của nó (S14 và A6). Đây là tinh thể nào? Ở đây bạn chỉ cần một trang về chuyện này, đủ để đọc được một bản báo cáo.

Tia X có một bước sóng duy nhất chiếu vào một thứ bột. Các lớp nguyên tử cách nhau khoảng $d$ phản xạ tia ấy ở những góc theo quy tắc Bragg, $\lambda = 2d\sin\theta$ (@law:brg-bragg). Trong một thứ bột, các hạt nằm theo mọi hướng, nên mỗi khoảng cách cho vạch của mình. Một tinh thể có nhiều loại lớp, và các vạch của chúng hợp lại giống như một dấu vân tay.

::: figure fig:pik-angles-of-a-crystal {fig=a3-14-angles-of-a-crystal width=1}
Sáu vạch đầu tiên của muối ăn, tính cho một cạnh dài 5,640 Å và tia X của đồng, 1,5406 Å. Vị trí của chúng do cạnh ấy quyết định, và không do gì khác. Các vạch được vẽ cao bằng nhau, vì chúng tôi chỉ tính vị trí.
:::

Hãy lấy vạch mạnh nhất của muối ăn. Khoảng cách giữa các lớp của nó bằng nửa cạnh, $d = 5{,}640/2 = 2{,}820$ Å. Khi ấy $\sin\theta = 1{,}5406/(2 \times 2{,}820) = 0{,}2732$, nên $\theta = 15{,}85°$. Các báo cáo ghi gấp đôi góc này, 31,70°. Nếu một thứ bột trắng cho các vạch ở 27,37; 31,70 và 45,45 độ thì bạn có thể viết "các vạch của muối ăn". Ngọn lửa hẳn đã nói "natri", và điện cực hẳn đã nói "chloride". Các góc cho biết hai thứ ấy xếp cạnh nhau như thế nào.

Trong tập này, đây là một hàng mà bạn gửi đi nơi khác, như gửi một lá thư. Nó có một giới hạn thuộc loại khác: thuỷ tinh, chất lỏng và phân tử trong dung dịch không có lớp, nên chúng không cho vạch nào.

::: check chk:pik-which-is-purer
Hãy nhìn @fig:pik-check-which-is-purer. Ba mẫu của cùng một chất đã được làm nóng chảy trong hai cái khay.

1. Mẫu nào tinh khiết nhất? Bạn dựa vào dấu hiệu nào?
2. Mẫu C có cùng hình dạng với A và có diện tích nhỏ hơn. Hãy nêu một lí do có thể có.
3. Một người bạn nói: "A nóng chảy ở đúng một nhiệt độ, nên trong đó không có cát." Bạn ấy có đúng không?
4. Phần phân tử lạ là 2 phần trăm. Điểm cuối của sự nóng chảy của benzoic acid thấp hơn bao nhiêu?
:::

::: figure fig:pik-check-which-is-purer {fig=a3-14-check-which-is-purer width=1}
Dùng cho @chk:pik-which-is-purer. Ba ngọn đồi, một mô hình.
:::
