---
title: Đo một hoạt độ
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/04-measure-an-activity.md
source_hash: d389a15d
translator: agent:vi-2026-12
reviewed_by: ""
---

Jan von Zawidzki cho 100 đến 120 cm³ hỗn hợp vào một bình thuỷ tinh đặt trong một bể có nhiệt độ không đổi. Ông hạ áp suất cho đến khi chất lỏng sôi nhẹ ở nhiệt độ ấy, rồi đọc áp suất trên một áp kế thuỷ ngân. Một chút hơi đi qua một ống được làm lạnh và trở lại thành chất lỏng. Thế là ông có hai mẫu nhỏ, một của chất lỏng trong bình và một của hơi, và ông cho ánh sáng đi qua từng mẫu. Khi thành phần thay đổi, hỗn hợp bẻ cong tia sáng mạnh hơn hay yếu hơn, nên độ bẻ cong cho ông biết $x$ và $y$ (@fig:mix-measure-vapour). Ông làm như thế với nhiều cặp chất lỏng, và bản báo cáo dài 75 trang [@zawidzki1900].

::: figure fig:mix-measure-vapour {fig=p3-10-measure-vapour width=1}
Ý tưởng của phép đo, không phải hình của dụng cụ. Kết quả là ba con số: áp suất chung $p$, thành phần $x$ của chất lỏng và thành phần $y$ của hơi.
:::

Ba con số là đủ. Hơi gần như lí tưởng, nên $p_\mathrm{A} = y_\mathrm{A}\,p$ và $p_\mathrm{B} = y_\mathrm{B}\,p$. Giữa chúng và hoạt độ không có một lí thuyết nào về chất lỏng đứng chen vào.

## Mười một hàng {#sec:mix-eleven-rows}

Đây là bảng cho chloroform và acetone ở 35,17 °C. Ở hai mục trước, chloroform là B. Từ đây trở đi nó là A. Mỗi hàng là trung bình của những lần đo nằm sát nhau [@zawidzki1900, Table 39]. Chúng tôi bỏ năm trong mười sáu hàng, và @fig:mix-table-of-1900 vẽ các hàng còn lại thành cột. Ở hàng 0,2680, bài báo in là 0,2630, nhưng hai lần đo của nó có 0,2657 và 0,2704, và trung bình là 0,2680. Đây không phải lỗi của thợ in: ông cũng dùng 0,2630 khi tính đường cong cho hàng này. Một lỗi của năm 1900, tìm ra nhờ một dòng số học. Mỗi cột là một trung bình riêng, nên ở hai hàng, tổng các phần lệch áp suất chung 0,1.

| $x_\mathrm{A}$ | $p_\mathrm{A}$, mmHg | $p_\mathrm{B}$, mmHg | $p$, mmHg |
| --- | --- | --- | --- |
| 0 | 0 | 344,5 | 344,5 |
| 0,0595 | 9,3 | 322,9 | 332,2 |
| 0,1217 | 20,1 | 299,7 | 319,9 |
| 0,1835 | 31,8 | 275,8 | 307,6 |
| 0,2680 | 50,4 | 240,6 | 291,0 |
| 0,3613 | 72,6 | 200,3 | 272,9 |
| 0,4240 | 89,4 | 173,7 | 263,1 |
| 0,4934 | 111,6 | 143,9 | 255,5 |
| 0,5812 | 139,9 | 108,5 | 248,4 |
| 0,6622 | 169,9 | 79,1 | 249,0 |
| 0,8022 | 224,3 | 37,9 | 262,2 |
| 0,9177 | 266,3 | 13,4 | 279,8 |
| 1 | 293,1 | 0 | 293,1 |

::: figure fig:mix-table-of-1900 {fig=p3-10-table-of-1900 width=1}
Mười một hỗn hợp vẽ thành cột. Phần dưới của mỗi cột là chloroform, phần trên là acetone. Hàng chấm bậc thang là độ cao mà định luật Raoult mong đợi cho cả cột.
:::

::: example ex:mix-activity-of-both (Nửa kia của cùng một hàng)
Ở hàng $x_\mathrm{A} = 0{,}4934$, chloroform có $a_\mathrm{A} = 0{,}381$ và $\gamma_\mathrm{A} = 0{,}77$, đếm từ chất lỏng tinh khiết (@ex:mix-one-liquid-two-numbers). Bây giờ đến acetone ở cùng hàng ấy. Phần của nó là $p_\mathrm{B} = \qty{143.9}{mmHg}$, còn acetone tinh khiết có $p_\mathrm{B}^* = \qty{344.5}{mmHg}$. Khi đó

$$ a_\mathrm{B} = \frac{p_\mathrm{B}}{p_\mathrm{B}^*} = \frac{\qty{143.9}{}}{\qty{344.5}{}} = \qty{0.418}{}, $$
$$ \gamma_\mathrm{B} = \frac{a_\mathrm{B}}{1 - x_\mathrm{A}} = \frac{\qty{0.418}{}}{\qty{0.5066}{}} = \qty{0.82}{}. $$

*Nói bằng lời.* Một nửa số phân tử là acetone, mà nó đẩy ra ngoài như 42 % của một hỗn hợp lí tưởng. Đơn vị của áp suất mất đi trong phép chia, nên không cần đổi một bảng tính bằng mmHg.

*Chắc chắn đến đâu?* Zawidzki cho biết sai số của áp suất là ±0,2 mmHg, tức là 0,1 % của $p_\mathrm{B}$, và sai số của thành phần khoảng 0,0015, tức là 0,3 % của $x_\mathrm{B}$. Vậy chữ số thứ hai của $\gamma$ thì chắc, còn chữ số thứ ba thì không.
:::

@fig:mix-activity-from-vapour vẽ lại chính bước ấy, còn @fig:mix-gamma-of-both cho kết quả của mọi hàng. Mỗi hệ số tiến đến 1 ở nơi chất của nó gần như tinh khiết. Đó là định luật Raoult ở cả hai đầu. Ở nơi chất ấy hiếm, hệ số tiến đến một giá trị ổn định khác 1. Đó là định luật Henry. Với chloroform, giá trị ấy là $148/293 = 0{,}50$.

::: figure fig:mix-activity-from-vapour {fig=p3-10-activity-from-vapour width=1 interactive=activity-from-vapour}
Đọc một hàng. Độ cao của chấm chia cho độ cao ở mép phải là hoạt độ. Độ cao của chấm chia cho độ cao của đường thẳng ở ngay chỗ đó là hệ số.
:::

::: figure fig:mix-gamma-of-both {fig=p3-10-gamma-of-both width=1}
Cả hai hệ số của chloroform và acetone ở 35,17 °C, đếm từ chất lỏng tinh khiết. Tất cả đều nhỏ hơn 1. Các chấm rải rác ở gần hai đầu, nơi một trong hai áp suất nhỏ, cho thấy phép đo tốt đến mức nào.
:::

## Nhỏ hơn một, lớn hơn một {#sec:mix-below-above}

Một hệ số nhỏ hơn 1 nói rằng: chất này ít bị đẩy ra ngoài hơn so với số phân tử của nó. Có cái gì đó giữ nó lại. Trong hỗn hợp của ta, cái gì đó có địa chỉ hẳn hoi. Nguyên tử hydrogen của chloroform gắn vào một nguyên tử carbon có ba nguyên tử chlorine, chúng kéo electron ra xa nó, nên nó mang một chút điện tích dương. Nguyên tử oxygen của acetone có hai cặp electron tự do và một chút điện tích âm. Hai bên gặp nhau như trong @fig:mix-chloroform-holds-acetone, bằng một [[hydrogen-bond|liên kết hydrogen]] yếu. Chloroform tinh khiết không có nguyên tử oxygen nào như thế, và acetone tinh khiết không có nguyên tử hydrogen nào như thế. Chỉ hỗn hợp mới làm được.

::: figure fig:mix-chloroform-holds-acetone {fig=p3-10-chloroform-holds-acetone width=0.8}
Vì sao áp suất thấp. Một liên kết hydrogen từ C-H của chloroform đến oxygen của acetone. Trong hai chất lỏng tinh khiết, không chất nào có liên kết ấy.
:::

Các áp suất không chứng minh được bức tranh này. Chúng chỉ nói rằng các láng giềng khác loại giữ nhau chặt hơn. Liên kết hydrogen là một cách giải thích hợp với chúng.

Điều ngược lại cũng có. Zawidzki trộn carbon disulfide với acetone ở 35,17 °C, cùng một nhiệt độ. Carbon disulfide là chất độc, và hơi của nó bắt lửa ngay cả khi chạm một bề mặt nóng. Khi tinh khiết, hai chất có 512,3 và 343,8 mmHg. Khi gần như mỗi thứ một nửa ($x = 0{,}4933$ carbon disulfide), áp suất là 646,0 mmHg, cao hơn cả hai chất lỏng tinh khiết [@zawidzki1900, Table 28]. Hai hệ số là 1,60 và 1,39. Một phân tử acetone giữa nhiều carbon disulfide đã mất những láng giềng acetone mà lưỡng cực của nó bám vào, và nó ra đi dễ dàng: khi có 96,9 % carbon disulfide, hệ số của nó là 5,9. @fig:mix-raoult-and-real đặt ba hỗn hợp của chương này cạnh nhau.

::: figure fig:mix-raoult-and-real {fig=p3-10-raoult-and-real width=1 interactive=raoult-and-real}
Ba hỗn hợp trong cùng một bài báo [@zawidzki1900], mỗi hỗn hợp có các đường của Raoult. Trái: láng giềng khác loại giữ nhau chặt hơn, và áp suất thấp. Giữa: mọi cặp giữ nhau như nhau. Phải: láng giềng khác loại giữ nhau lỏng hơn, và áp suất cao.
:::

## Bảng số có nói dối được không? {#sec:mix-can-it-lie}

Sẽ không ai đo lại những con số này cho bạn. Bạn có thể tìm ra chúng tốt hay không? Định luật Gibbs-Duhem cho không một phép thử, vì hai hệ số không độc lập với nhau.

::: derivation der:mix-area-test (Phép thử với hai diện tích)
Ta tìm một tổng chạy qua cả bảng mà kết quả buộc phải bằng không.

*Bước 1. Định luật viết cho hoạt độ.* Ở nhiệt độ không đổi, $\mathrm{d}\mu = RT\,\mathrm{d}\ln a$, nên $x_\mathrm{A}\,\mathrm{d}\ln a_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln a_\mathrm{B} = 0$. Đặt $a = \gamma x$ vào. Các phần có $x$ triệt tiêu, vì $x_\mathrm{A}\,\mathrm{d}\ln x_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln x_\mathrm{B} = \mathrm{d}x_\mathrm{A} + \mathrm{d}x_\mathrm{B} = 0$. Vậy
$$ x_\mathrm{A}\,\mathrm{d}\ln\gamma_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln\gamma_\mathrm{B} = 0. $$ {#eq:mix-duhem-gamma}

*Bước 2. Xét một hàm số bằng không ở cả hai đầu.* Lấy
$$ g = x_\mathrm{A}\ln\gamma_\mathrm{A} + x_\mathrm{B}\ln\gamma_\mathrm{B}. $$ {#eq:mix-g-reduced}
Với A tinh khiết, $\gamma_\mathrm{A} = 1$, nên số hạng thứ nhất bằng không. Ở số hạng thứ hai, $x_\mathrm{B} = 0$, còn $\ln\gamma_\mathrm{B}$ vẫn hữu hạn, vì ở đó định luật Henry cho $\gamma_\mathrm{B}$ một giá trị ổn định. Vậy $g = 0$. Với B tinh khiết cũng thế.

*Bước 3. Lấy độ dốc của nó.* Theo quy tắc đạo hàm của tích, với $\mathrm{d}x_\mathrm{B} = -\mathrm{d}x_\mathrm{A}$,
$$ \mathrm{d}g = (\ln\gamma_\mathrm{A} - \ln\gamma_\mathrm{B})\,\mathrm{d}x_\mathrm{A} + x_\mathrm{A}\,\mathrm{d}\ln\gamma_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln\gamma_\mathrm{B}. $$
Hai số hạng cuối có tổng bằng không theo bước 1.

*Bước 4. Cộng độ dốc từ B tinh khiết đến A tinh khiết.* Tổng này là hiệu của $g$ ở hai đầu, và nó bằng không:
$$ \int_0^1 \ln\frac{\gamma_\mathrm{A}}{\gamma_\mathrm{B}}\,\mathrm{d}x_\mathrm{A} = 0. $$ {#eq:mix-area}

Vậy nếu bạn vẽ $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$ theo $x_\mathrm{A}$ thì diện tích ở trên trục phải bằng diện tích ở dưới trục. Nếu không bằng, phép đo có sai sót.
:::

::: lean der:mix-area-test
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:mix-area. Nó dùng @eq:mix-duhem-gamma ở khoảng giữa hai đầu. Nó còn dùng rằng mỗi hệ số hoạt độ bằng 1 khi chất tinh khiết, và ở hai đầu cả hai logarit đều đi tới một giá trị hữu hạn mà không có bước nhảy. Chứng minh chỉ đi theo một chiều. Khi hai diện tích khác nhau thì có gì đó sai. Khi chúng bằng nhau, hai sai số vẫn có thể che nhau.
:::

@fig:mix-consistent-or-not là hình vẽ ấy. Với chloroform và acetone, diện tích ở dưới là 0,20 và ở trên là 0,21. Chúng chênh nhau 2 % của tổng. Với carbon disulfide và acetone, đó là 0,390 và 0,391. Các diện tích này là của một đường cong trơn đi qua các chấm và được kéo dài đến hai mép. Không ai đo ở hai mép, và chúng làm mỗi diện tích thêm khoảng 0,01 không chắc chắn. Với những con số đọc trên một cột thuỷ ngân vào năm 1900, thế là khéo tay.

::: figure fig:mix-consistent-or-not {fig=p3-10-consistent-or-not width=1}
Phép thử Gibbs-Duhem. Trong mỗi hình, diện tích ở trên trục và diện tích ở dưới trục phải bằng nhau. Các chấm lấy từ [@zawidzki1900].
:::

Nhưng hãy biết phép thử này nhìn thấy gì. Trong thương $\gamma_\mathrm{A}/\gamma_\mathrm{B}$, áp suất chung mất đi:

$$ \frac{\gamma_\mathrm{A}}{\gamma_\mathrm{B}} = \frac{y_\mathrm{A}\,x_\mathrm{B}\,p_\mathrm{B}^*}{y_\mathrm{B}\,x_\mathrm{A}\,p_\mathrm{A}^*}. $$

Nếu áp kế chỉ quá 5 % ở mọi hỗn hợp và cả ở hai chất lỏng tinh khiết thì hai diện tích vẫn khớp. Phép thử kiểm tra các thành phần và hai chất lỏng tinh khiết. Bảng nào không qua được thì sai. Bảng nào qua được thì chỉ là chưa bị chứng minh là sai. Phép thử sắc bén hơn chỉ lấy một chất, tính chất kia từ nó theo từng bước, rồi so từng hàng. @exr:mix-two-paths làm điều này.

::: check chk:measure-an-activity
1. Hãy tính cả hai hoạt độ và cả hai hệ số cho hàng $x_\mathrm{A} = 0{,}8022$ của bảng. Hệ số nào gần 1 hơn, và vì sao?
2. Trong @fig:mix-check-gamma, một trong ba hình vi phạm định luật Gibbs-Duhem ở mọi điểm. Hình nào? Hãy nhìn các độ dốc.
3. Hệ số hoạt độ của acetone là 5,9. Có phải trong cốc có nhiều acetone hơn lượng đã cho vào không?
:::

::: figure fig:mix-check-gamma {fig=p3-10-check-gamma width=0.8}
Dùng cho các câu hỏi. Hệ số hoạt độ do ba phòng thí nghiệm đo cho ba hỗn hợp khác nhau, đều đếm từ chất lỏng tinh khiết.
:::
