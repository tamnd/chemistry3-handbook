---
title: Con số hỏi ai?
source: content/M1-polymer-chemistry/03-counting-chains/02-who-asks-the-number.md
source_hash: 1913581f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mạch quá nhỏ cho cái thước và quá nhẹ cho cái cân. Vì thế không ai xem từng mạch một rồi viết ra một danh sách. Người ta làm một việc gì đó với cả đám đông và đọc *một* tín hiệu. Câu hỏi của phần này luôn là một: khi đám đông trả lời bằng một giọng, thì mỗi mạch đã nói, hay mỗi gam đã nói?

## Mỗi hạt một cú đẩy {#sec:avg-one-push}

Một bức vách cho dung môi đi qua và giữ các mạch lại. Dung môi tinh khiết đứng ở một bên, dung dịch ở bên kia. Dung môi đi vào dung dịch cho đến khi áp suất ở đó đủ cao để chặn nó lại. Đó là [[osmotic-pressure|áp suất thẩm thấu]] (@sec:osm-wall). Trong một dung dịch loãng nó theo quy tắc của @eq:osm-van-t-hoff, $\Pi = cRT$, và $c$ đếm các *hạt*. Nó không hỏi chúng dài bao nhiêu (@fig:avg-osmometer).

::: figure fig:avg-osmometer {fig=m1-03-osmometer-counts width=1}
Cùng một khối lượng mạch trong hai ống, bên trái chia thành nhiều mạch ngắn và bên phải thành vài mạch dài. Nhiều hạt hơn thì đẩy chất lỏng lên cao hơn. Đây là hình vẽ, nhưng hai chiều cao có đúng tỉ số của hai số mạch, bốn trên một.
:::

Nếu bạn biết khối lượng $\rho$ của polymer trong một lít dung dịch, thì lượng mạch trong lít ấy là $\rho/M_\mathrm{n}$, dù hỗn hợp có ra sao. Vậy

$$ \Pi = \frac{\rho R T}{M_\mathrm{n}} . $$ {#eq:avg-osmosis}

Trung bình số tự hiện ra. Mỗi mạch cho một cú đẩy, mạch ngắn cũng như mạch dài.

::: example ex:avg-push-of-1475 (Chúng đẩy mạnh đến đâu?)
Hãy lấy 1,0 g các mạch của cái chai trong một lít ở 298 K. Chất lỏng sẽ dâng cao bao nhiêu?

$M_\mathrm{n} = \qty{18.31}{kg/mol}$, $\rho = \qty{1.0}{kg/m^3}$ và $T = \qty{298}{K}$ cho
$$ \Pi = \frac{\rho R T}{M_\mathrm{n}} = \qty{1.4e2}{Pa} . $$
Đó là một cột nước cao 14 mm. Vẫn một gam ấy nhưng là đường ăn, 342 g/mol, sẽ đẩy nước lên hơn 70 cm.
:::

(Đây là một phép tính trên giấy. Polyethylene không tan ở nhiệt độ phòng, và phòng thí nghiệm đã làm việc ở nhiệt độ cao hơn thế nhiều.)

Ví dụ này cho thấy phương pháp dừng ở đâu. Với mạch 500 000 g/mol, cũng một gam ấy chỉ cho nửa milimét. Còn ở đầu kia thì bức vách bị rò: những mạch ngắn nhất lọt qua. Một mạch đã qua vách thì không đẩy nữa. Nó đã mất lá phiếu của mình. Năm 1972 J. E. Brown và P. H. Verdier đo mười phân đoạn polyethylene theo cách này, từ 7730 đến 355 300 g/mol, và họ theo dõi áp suất suốt một giờ và hơn nữa. Nếu áp suất tụt dần thì có nghĩa là các mạch đang bỏ đi [@brown1972].

## Mỗi mạch hai đầu {#sec:avg-two-ends}

Có một cách đếm mạch còn đơn giản hơn: đếm các đầu của chúng rồi chia cho hai (@fig:avg-ends). Cách ấy dùng được ngay khi một đầu mạch trông khác phần giữa.

::: figure fig:avg-ends {fig=m1-03-ends-count-too width=1}
Dù dài đến đâu, một mạch không nhánh có hai đầu. Vậy số đầu đếm hộ ta số mạch.
:::

Giấy chứng nhận của cái chai có một dòng dễ bị bỏ sót: "0,15 nhóm methyl trên 100 nguyên tử carbon", và nó coi đó là dấu hiệu rằng các mạch gần như không có nhánh [@nbs1475]. Trong polyethylene, phần giữa của mạch làm từ các nhóm $\ce{CH2}$. Nhóm $\ce{CH3}$ nằm ở chỗ mà một mạch hay một nhánh kết thúc. Vậy dòng ấy giấu một phép đếm.

::: example ex:avg-count-the-ends (Số mạch từ số đầu)
Giả sử không có gì phân nhánh và cả hai đầu của mỗi mạch đều là $\ce{CH3}$. Khi ấy 0,15 nhóm methyl thuộc về 0,075 mạch, và các mạch này có 100 nguyên tử carbon. Vậy một mạch trung bình có $100/0{,}075 = 1333$ nguyên tử carbon. Một nhóm $\ce{CH2}$ nặng 14,027 g/mol, và
$$ M_\mathrm{n} \approx 1333 \times \qty{14.027}{g/mol} = \qty{18700}{g/mol} . $$
Cột gel của @sec:avg-large-ones-first cho 18 310 với cùng cái chai ấy. Hai phương pháp không có gì chung, mà chúng khớp nhau trong khoảng 2 phần trăm.
:::

Đừng vui quá. Số "0,15" chỉ có hai chữ số, nên nó có thể là bất cứ gì từ 0,145 đến 0,155, và kết quả có thể là bất cứ gì từ 18 100 đến 19 300. Mỗi nhánh lại mang theo một nhóm methyl của riêng nó, và ta sẽ đếm nhiều đầu hơn số đầu mạch thật. Một mạch kết thúc bằng C=C ở một phía thì mang thiếu một nhóm. Việc hai con số khớp nhau nói rằng cả hai thứ ấy đều không nhiều, và đó đúng là điều mà Cục Tiêu chuẩn muốn nói.

Điểm yếu của phương pháp là điểm mạnh của nó lật ngược lại. Trong mạch dài thì đầu mạch hiếm. Ở 18 000 g/mol, cứ 640 nguyên tử carbon mới có một nguyên tử là đầu mạch. Ở 200 000 thì là một trong 7000, và khi ấy bạn đi mò kim.

## Ánh sáng nhìn thấy kẻ nặng {#sec:avg-light}

Bây giờ đến một phương pháp không đếm. Hãy chiếu ánh sáng qua một dung dịch loãng có các mạch. Một chút ánh sáng đi chệch sang các phía, như trong một tia nắng đầy bụi. Một mạch đưa ra bao nhiêu ánh sáng?

Ánh sáng làm rung các electron của mỗi mắt xích, và mỗi mắt xích phát ra một sóng nhỏ. Các mắt xích của một mạch nằm gần nhau, nên các sóng của chúng đi cùng nhịp và cộng lại. Số mắt xích gấp đôi cho một sóng cao gấp đôi. Nhưng *độ sáng* thì tăng theo bình phương của độ cao của sóng. Vậy một mạch nặng gấp đôi thì sáng gấp *bốn* (@fig:avg-light).

::: figure fig:avg-light {fig=m1-03-light-sees-the-heavy-ones width=1}
Một mạch nặng gấp đôi cho một sóng cao gấp đôi, và vì thế cho ánh sáng gấp bốn. Trong một đám đông, vài mạch dài sáng át nhiều mạch ngắn. Hình vẽ.
:::

Các mạch khác nhau thì ở xa nhau và nằm không trật tự, nên giữa chúng độ sáng chỉ đơn giản cộng lại. Cả đám đông cho ánh sáng tỉ lệ với $\sum N_i M_i^2$. Bạn biết khối lượng mà bạn đã hoà tan, $\sum N_i M_i$. Hãy chia cái này cho cái kia, và @eq:avg-mw hiện ra: *ánh sáng cho trung bình khối*.

(Đây là ý tưởng chứ không phải lí thuyết đầy đủ. Một mạch dài thì rộng bằng một phần đáng kể của bước sóng ánh sáng, và khi ấy các sóng của chính nó không còn hoàn toàn cùng nhịp. Người ta đo ở vài góc và hiệu chỉnh cho điều đó. Các định luật của chuyện này thuộc về Tập M4.)

Với cái chai của ta, ánh sáng cho 52 000 g/mol, với độ lệch chuẩn của trung bình là 2000 [@frolen1972]. Giấy chứng nhận in con số này bên cạnh con số 53 070.

Có một phương pháp thứ hai cũng hỏi các gam. Trong một máy siêu li tâm, dung dịch quay nhanh đến nỗi các mạch chìm ra phía ngoài, cho đến khi sự chìm và sự lang thang trở về cân bằng nhau. Giấy chứng nhận của một mẫu polystyrene (polistiren), SRM 706, có cả hai phương pháp cho cùng một mẫu [@nbs706]. Ánh sáng nói 257 800, còn máy li tâm nói 288 100 g/mol. Hai phương pháp cẩn thận, một trung bình, và 12 phần trăm giữa hai con số. Ta sẽ dùng cặp này khi hỏi các con số của chính ta tốt đến đâu.

## Một dung dịch đặc sánh nằm ở giữa {#sec:avg-thick}

Câu hỏi xưa nhất mà người ta đặt cho các mạch dài là chúng làm một chất lỏng đặc sánh đến đâu. Chương 2 có câu chuyện ấy và [[limiting-viscosity-number>|độ nhớt đặc trưng]]. Với các mạch cùng một loại trong một dung môi, nó theo

$$ [\eta] = K M^{a} , $$ {#eq:avg-viscosity}

với một số mũ $a$ nằm trong khoảng từ 0,5 đến 0,8 cho phần lớn các mạch mềm. Một đám đông cho trung bình trên các gam của nó, vì mỗi gam làm chất lỏng đặc lên theo cách của mình: $[\eta] = K\sum w_i M_i^{a}$.

Từ đó bạn đọc ra khối lượng mol nào? Bạn tìm xem *một* độ dài duy nhất nào sẽ cho con số này. Hãy gọi nó là $M_v$. Nếu $a$ bằng 1 thì đó chính là công thức đầu của @eq:avg-from-shares, và bạn được trung bình khối. Với $a$ nhỏ hơn, các mạch dài được tính nhẹ đi một chút, và $M_v$ nằm thấp hơn. @fig:avg-viscosity cho thấy điều này với 57 dòng của cái chai. Tính từ các dòng ấy, $M_v$ là 38 400 khi $a = 0{,}5$ và 42 700 khi $a = 0{,}7$. Trung bình khối của cùng các dải ấy là 50 000, và trung bình số là 16 800.

::: figure fig:avg-viscosity {fig=m1-03-viscosity-lies-between width=1}
Trung bình mà một dung dịch đặc sánh cho ra, tính từ đường cong đo được của SRM 1475 cho mỗi số mũ $a$. Nó nằm giữa hai trung bình kia, và luôn gần trung bình khối hơn.
:::

Vậy độ nhớt cho bạn một trung bình ngồi giữa hai trung bình kia và tự nó không có nghĩa đơn giản nào. Nó nhanh, nó chỉ cần một ống thuỷ tinh và một cái đồng hồ, và các nhà máy rất thích nó. Nhưng trước đó phải có người xác định $K$ và $a$ bằng một trong các phương pháp khác.

## Sáu phương pháp trên một trang {#sec:avg-six-methods}

@fig:avg-methods đặt các phương pháp cạnh nhau. Hãy đọc nó với một câu hỏi trong đầu: tín hiệu tăng theo cái gì, theo số mạch hay theo thứ khác?

::: figure fig:avg-methods {fig=m1-03-methods-and-averages width=1}
Sáu phương pháp, mỗi phương pháp nhìn thấy gì và cho trung bình nào. Các khoảng là của những phép đo mà chúng tôi dẫn trong chương này. Chúng không phải là giới hạn của các phương pháp.
:::

Dòng cuối thuộc một loại khác. Nó không cho trung bình nào cả. Nó cho cả đám đông, đã xếp theo thứ tự. Đó là phần tiếp theo.

Trước đó là một câu đố nhỏ, với những con số thật. Năm 1972 một phân đoạn hẹp của polyethylene, tên là PE40, được đưa cho cả hai loại phòng thí nghiệm. Áp suất thẩm thấu nói $M_\mathrm{n} = 49\,700$ g/mol, còn ánh sáng nói $M_\mathrm{w} = 49\,400$. Vậy trung bình khối ra *nhỏ hơn* trung bình số, mà bạn có một chứng minh rằng điều ấy không thể có. Đó có phải là chuyện động trời không? Không. Con số thứ nhất có độ lệch chuẩn 1350 và con số thứ hai có 2000 [@brown1972] [@frolen1972]. Hai con số bằng nhau trong phạm vi mà người ta đo được. Điều đó chỉ có nghĩa là các mạch của PE40 gần như giống nhau.

::: check chk:avg-which-average
*Trung bình nào?* Với mỗi thẻ của @fig:avg-check-which hãy nói: số, khối, hay ở giữa. Nêu lí do bằng vài chữ.
:::

::: figure fig:avg-check-which {fig=m1-03-check-which-average width=1}
Năm phép đo. Tín hiệu tăng theo cái gì?
:::
