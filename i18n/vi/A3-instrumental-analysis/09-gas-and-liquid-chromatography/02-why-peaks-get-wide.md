---
title: Vì sao các pic rộng ra
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/02-why-peaks-get-wide.md
source_hash: 6b911f7a
translator: agent:vi-2026-12
reviewed_by: ""
---

Giọt mẫu đi vào cột trong một hai giây. Cái đi ra lại kéo dài mười hoặc hai mươi giây. Mà mọi phân tử ấy đều thuộc *một* loại. Vậy ai đã chia rẽ chúng?

## Mười phân tử cùng loại {#sec:clm-ten}

::: figure fig:clm-ten {fig=a3-09-ten-molecules-late width=1}
Mười phân tử của một chất và mười thời gian của chúng, theo một mô hình lấy ngẫu nhiên từ máy tính. Bên dưới là ngọn đồi do một trăm nghìn phân tử như thế tạo ra.
:::

Hãy nhìn mười cái dấu trong @fig:clm-ten. Trung bình, chúng cần năm phút. Nhưng không phân tử nào biết đến trung bình. Có phân tử gặp vài lần dừng dài, có phân tử lại gặp may. Một pic là bức hình của những may rủi ấy.

Bạn đã gặp chuyện này với hàng cốc trong Chương 8. Ở đó, mỗi bước là một lần tung đồng xu, và đám đông trải rộng theo căn bậc hai của số bước. Một cột thật không có cốc nào. Nhưng ta có thể hỏi một câu tinh quái: một hàng *bao nhiêu* cốc sẽ cho ngọn đồi rộng đúng như thế này?

::: definition def:clm-theoretical-plate (Đĩa lí thuyết) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **đĩa lí thuyết** là một bước trong một hàng tưởng tượng gồm những bước bằng nhau, hàng này cho cùng một pic như cái cột. Số bước ấy là **số đĩa** $N$. Với một pic ở thời gian $t_\mathrm{R}$ có độ lệch chuẩn $\sigma$, số đĩa là $N = (t_\mathrm{R}/\sigma)^2$.
:::

Cái tên này đến từ những ngọn tháp cao, nơi người ta tách các chất lỏng bằng cách đun sôi. Trong tháp có đĩa thật. Trong một cái cột thì bạn tìm bao lâu cũng không thấy cái đĩa nào. Ở đây, đĩa là một cách đếm.

::: law law:clm-plates (Tính số đĩa từ một pic) {evidence=lab:clm-four-standards lean="none: một quy tắc cho pic có hình đường cong phân bố chuẩn, xem phần suy dẫn bên dưới"}
Với một pic có hình đường cong phân bố chuẩn,
$$ N = \qty{5.54}{} \left(\frac{t_\mathrm{R}}{w_{1/2}}\right)^{2} = 16 \left(\frac{t_\mathrm{R}}{w}\right)^{2} . $$ {#eq:clm-plates}
Một pic có đuôi không thoả điều kiện này, và khi đó hai dạng cho hai kết quả khác nhau.
:::

::: derivation der:clm-half-height (Hai số 5,54 và 16 từ đâu ra) {lean="none: hai bề rộng của đường cong phân bố chuẩn"}
Ngọn đồi là $h\,\mathrm{e}^{-x^2/2\sigma^2}$, trong đó $x$ tính từ đỉnh của nó. Nó còn nửa chiều cao ở chỗ $\mathrm{e}^{-x^2/2\sigma^2} = 1/2$, tức là ở $x = \pm\,\sigma\sqrt{2\ln 2}$. Vậy
$$ w_{1/2} = 2\sqrt{2 \ln 2}\;\sigma = \qty{2.355}{}\,\sigma , \qquad \left(\frac{t_\mathrm{R}}{\sigma}\right)^{2} = 8\ln 2 \left(\frac{t_\mathrm{R}}{w_{1/2}}\right)^{2} , $$
và $8 \ln 2 = 5{,}545$, người ta viết là 5,54. Hai đường thẳng kéo dọc theo hai sườn gặp đáy ở $x = \pm 2\sigma$. (Bạn có thể chứng tỏ điều này trong @exr:clm-flanks.) Vậy $w = 4\sigma$, và $4^2 = 16$.
:::

::: example ex:clm-furan (Một pic thật)
*Một bản ghi mở cho thấy pic của một chất furan, tức là một hợp chất có vòng nhỏ, ở 4,928 phút, và nó rộng 0,0907 phút ở nửa chiều cao [@fischer2023]. Cột này có bao nhiêu đĩa?*

*Lời giải.* Thời gian gấp 54,33 lần bề rộng, và $5{,}54 \times 54{,}33^2 = 16\,354$. Vậy cột làm việc như một hàng khoảng 16 000 bước.

*Kiểm tra.* Con số ấy chắc đến đâu? Đầu dò cứ 0,64 giây, tức là 0,011 phút, lại ghi một số. Vậy bề rộng đúng đến khoảng 0,002 phút. Với 0,0928 thay cho 0,0907 ta được 15 600, còn với 0,0886 là 17 100. Viết ra cả năm chữ số thì thật buồn cười.
:::

Mười sáu nghìn bước trong chưa đầy năm phút! Không ai lắc được ngần ấy cốc. Chiều dài của ống chia cho số đĩa của nó gọi là *chiều cao của một đĩa*, $H$. Với một ống dài 150 mm có số đĩa như trên, nó là 0,009 mm. Điều gì quyết định nó là câu chuyện của Tập A4.

## Ba nguyên nhân {#sec:clm-three-reasons}

May rủi phải có dịp mới xảy ra. Trong một cái cột có ba dịp như thế.

::: figure fig:clm-paths {fig=a3-09-many-paths width=1}
Nhiều đường đi. Ba phân tử xuất phát cùng lúc và đi vòng qua các hạt theo ba đường dài ngắn khác nhau.
:::

*Nhiều đường đi.* Giữa các hạt không phải chỉ có một con đường mà có hàng nghìn (@fig:clm-paths). Phân tử này tìm được lối tắt, phân tử kia phải vòng qua mọi góc. Làm sao cho các đường đi đều nhau hơn? Dùng những hạt nhỏ, cùng một cỡ và nhồi thật khéo. Khi đó mỗi phân tử đổi đường nhiều lần đến mức những đoạn ngắn và đoạn dài bù cho nhau.

::: figure fig:clm-wander {fig=a3-09-wander-and-stand width=1}
Đi lang thang. Một dải hẹp, và chính dải ấy sau khi bơm nghỉ một lúc lâu. Không ai đẩy cả.
:::

*Đi lang thang.* Các phân tử trong chất lỏng hay chất khí không bao giờ đứng yên. Chúng đi lang thang theo mọi hướng, cả tới lẫn lui dọc theo ống, như trong @fig:clm-wander. Bạn chờ càng lâu, dải càng rộng.

::: example ex:clm-pause (Nghỉ ăn trưa)
*Độ phân tán do đi lang thang là $\sqrt{2Dt}$. Trong nước, một phân tử nhỏ có $D$ khoảng $1 \times 10^{-9}$ m²/s, còn trong chất khí thì lớn gấp khoảng mười nghìn lần. Một dải trải rộng bao nhiêu trong năm phút, và bao nhiêu trong một giờ nghỉ?*

*Lời giải.* Năm phút trong chất lỏng cho $\sqrt{2 \times 10^{-9} \times 300} = 7{,}7 \times 10^{-4}$ m, tức là 0,8 mm. Một giờ cho 2,7 mm. Trong chất khí, chỉ một phút đã cho $\sqrt{2 \times 10^{-5} \times 60} = 0{,}035$ m, tức là 35 mm.

*Kiểm tra.* Thời gian gấp mười hai lần cho độ phân tán gấp $\sqrt{12} = 3{,}5$ lần, và $3{,}5 \times 0{,}77 = 2{,}7$. Vậy cột sắc kí lỏng bỏ qua cho một giờ nghỉ. Cột sắc kí khí thì không.
:::

::: figure fig:clm-slow {fig=a3-09-slow-to-let-go width=1}
Đổi chỗ chậm. Các phân tử trong dòng chảy đã chạy lên trước, còn các phân tử trong hạt thì chưa buông ra.
:::

*Buông ra chậm.* Một phân tử phải tìm được lối ra khỏi hạt rồi mới đi tiếp được. Trong lúc ấy, các phân tử khác bị cuốn đi (@fig:clm-slow). Khi bơm chạy chậm, những phân tử ở lại phía sau còn kịp đuổi theo. Khi bơm chạy nhanh, dải bị kéo giãn ra. Ở đây hạt nhỏ lại giúp ta, vì lối ra ngắn.

## Quá chậm, quá nhanh, vừa phải {#sec:clm-speed}

Bây giờ bạn trả lời được câu mà người mới học nào cũng hỏi: nên cho bơm chạy chậm hay nhanh?

| Điều làm pic rộng ra | Bơm chậm hơn | Bơm nhanh hơn | Hạt nhỏ hơn |
| ------------ | ------------ | ------------ | ------------ |
| nhiều đường đi | gần như không đổi | gần như không đổi | tốt hơn |
| đi lang thang | xấu hơn | tốt hơn | gần như không đổi |
| buông ra chậm | tốt hơn | xấu hơn | tốt hơn |

::: figure fig:clm-speeds {fig=a3-09-slow-right-fast width=1}
Một cặp pic ở ba tốc độ, theo một mô hình. Thời gian được tính theo thời gian của pic thứ nhất, để bạn so được các bề rộng.
:::

Một nguyên nhân đòi nhanh, một nguyên nhân đòi kiên nhẫn. Vậy ở đâu đó giữa hai bên phải có một tốc độ tốt nhất, như ở hàng giữa của @fig:clm-speeds. Nó nằm ở đâu thì tuỳ vào các hạt và vào pha động, và Tập A4 có đường cong của nó.

Thế sao không lấy luôn loại bột mịn nhất? Vì phải có ai đó đẩy.

::: figure fig:clm-grains {fig=a3-09-grains-large-and-small width=1}
Hạt to và hạt nhỏ trong cùng một cái ống. Các đường vòng qua hạt nhỏ thì ngắn hơn và hẹp hơn, và bơm phải đẩy mạnh gấp bốn.
:::

Hạt nhỏ đi một nửa thì cần áp suất gấp bốn để giữ nguyên dòng chảy [@harveyac21]. Trong cột cho chất lỏng, các hạt thường nhỏ hơn một phần trăm milimét, và áp suất lên đến khoảng 600 lần áp suất của không khí [@wikipediahplc2026]. Cái giá này sẽ trở lại ở mục sau.

::: figure fig:clm-check-wide {fig=a3-09-check-why-wide width=1}
Ba sắc kí đồ của cùng một hỗn hợp vào một ngày xấu trời, theo một mô hình. Dùng cho @chk:clm-wide.
:::

::: check chk:clm-wide
1. @fig:clm-check-wide có ba cột bị trục trặc: bơm quá chậm, bơm quá nhanh, hoặc chất nhồi có một lỗ hổng khiến một phần dòng chảy đi tắt. Cột nào bị gì?
2. Một pic ra ở 8,0 phút và rộng 0,32 phút ở chân. $N$ bằng bao nhiêu?
3. Bơm dừng mười phút ở giữa lượt chạy rồi chạy tiếp. Với chất khí hay với chất lỏng thì thiệt hại lớn hơn?
4. Hai chất ra ở 4 và 8 phút từ cùng một cột có 10 000 đĩa. Pic nào rộng hơn, và rộng gấp mấy lần?
:::
