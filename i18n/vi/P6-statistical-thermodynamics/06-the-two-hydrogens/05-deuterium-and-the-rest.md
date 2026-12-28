---
title: Deuterium và các phân tử khác
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/05-deuterium-and-the-rest.md
source_hash: f004615f
translator: agent:vi-2026-12
reviewed_by: ""
---

Có phải chỉ hydrogen mới có hai loại? Lập luận với cái dấu đúng cho mọi phân tử có hai hạt nhân giống nhau. Vậy ta hãy đếm cho những phân tử khác.

## Hai deuteron {#sec:oph-deuterium}

Hạt nhân của deuterium (đơteri) có một proton và một neutron. Spin của nó bằng một, nên nó đứng được theo ba cách: lên, ngang và xuống. Hạt có spin nguyên theo quy tắc kia của Q1. *Tráo chúng, thì hàm giữ nguyên dấu.* Cả hai phần của lập luận đều thay đổi.

- *Spin có bao nhiêu trạng thái?* Ba nhân ba là chín. Trong ba trạng thái, hai spin đứng giống nhau, và ba trạng thái này giữ nguyên dấu. Sáu trạng thái kia làm thành ba cặp. Mỗi cặp cho một hàm mang dấu cộng và một hàm mang dấu trừ. Vậy sáu hàm giữ nguyên dấu và ba hàm đổi dấu.
- *Cách quay nào đi với hàm nào?* Bây giờ tích phải là dấu *cộng*. Sáu hàm kia đi với $J$ chẵn, còn ba hàm này đi với $J$ lẻ.

::: figure fig:oph-deuterium {fig=p6-06-deuterium-weights width=1}
Hai cái thang của $\ce{D2}$. $J$ chẵn có trọng số sáu, $J$ lẻ có trọng số ba. Loại hay gặp hơn vẫn là ortho, nhưng bây giờ ortho là loại có $J$ chẵn.
:::

::: law law:oph-any-spin (Hai hạt nhân giống nhau) {lean="none: một phép đếm các cặp, làm trong bài"}
Hai hạt nhân giống nhau, mỗi hạt có spin $I$, có $(2I+1)^2$ trạng thái. Khi tráo, $(I+1)(2I+1)$ trạng thái trong đó giữ nguyên dấu, còn $I(2I+1)$ trạng thái đổi dấu. Hai trọng số tỉ lệ với nhau như
$$ (I+1) : I . $$ {#eq:oph-weights}
:::

Với proton, $I = \tfrac12$, đó là ba trên một. Với deuteron, $I = 1$, đó là hai trên một.

::: example ex:oph-deuterium (Deuterium khi ấm và khi lạnh)
Deuterium có $\theta_\mathrm{r} = \qty{43.03}{K}$. Ở 25 °C, cả hai cái tổng đều là 3,636, nên một phần ba là para, 33,33 %. Ở 20 K, cái thang chẵn cho $6\times1$. Cái thang lẻ cho $3\times3\,\mathrm{e}^{-4{,}303} = 0{,}1218$. Vậy $0{,}1218/6{,}1218 = 1{,}99$ % là para, và bảng năm 1948 ghi 1,998 [@woolley1948].

*Nhìn lại.* Hydrogen lạnh thành para hết, còn deuterium lạnh thành gần như toàn ortho. Hai cái tên thì theo số trạng thái của spin. Còn cái lạnh thì theo $J = 0$.
:::

Trong deuterium, chỉ một phần ba số phân tử ngồi nhầm thang, và bậc chỉ cao bằng một nửa. Ở 20 K, sự chuyển toả ra 224 J cho mỗi mol. Con số ấy bằng một phần năm nhiệt trong hydrogen.

HD có hai hạt nhân *khác nhau*. Tráo chúng không phải là một phép đối xứng, nên cái dấu không có gì để nói. HD chỉ có một loại phân tử và có mọi mức, và nhiệt dung của nó có đúng cái bướu mà người ta từng chờ ở hydrogen. Bảng 5 của bài báo năm 1948 ghi 1,10 $R$ ở 50 K [@woolley1948], và cái tổng của ta cũng cho như thế.

## Vì sao không ai nhận ra {#sec:oph-nobody-notices}

@fig:oph-who cho thấy sáu phân tử. Nitơ cũng có hai loại. Hạt nhân của nitơ thông thường có spin bằng một, như deuteron, nên các trọng số của nó là sáu và ba. Vì sao không cuốn sách nào về chất khí báo trước cho bạn?

::: figure fig:oph-who {fig=p6-06-who-has-two-kinds width=1}
Sáu phân tử: spin của các hạt nhân giống nhau, các trọng số, và những gì nhiệt kế và ánh sáng nhìn thấy. Ba đồng vị ở các dòng cuối là các đồng vị thông thường.
:::

Vì $\theta_\mathrm{r}$. Với nitơ, nó là 2,86 K, mà nitơ chỉ là chất khí ở trên 77 K. Ở 77 K, tổng chẵn và tổng lẻ đều là 13,68. Hai loại nhận nhiệt như nhau, một $R$, và tỉ lệ của chúng không bao giờ thay đổi. Hai chất khí giống nhau ở mọi con số thì với nhiệt kế chỉ là một chất khí. Phải xuống dưới 15 K mới thấy sự khác nhau, mà ở đó không còn chất khí nào nữa. Hydrogen là ngoại lệ, vì hai nguyên tử của nó quá nhẹ.

Nhưng *ánh sáng* nhìn từng mức một, và nó không cần lạnh. Trong phổ của nitơ, các vạch của $J$ chẵn mạnh gấp đôi các vạch bên cạnh. Với $\ce{^{15}N}$ nặng hơn, spin bằng một phần hai, và cường độ thành ra một và ba. Còn oxygen thông thường có spin bằng không. Khi đó $I/(I+1)$ bằng không, và *cứ hai vạch thì mất một vạch* [@wikipediarotspec2026]. Trong @fig:oph-lines, bạn thấy cả ba trường hợp.

::: figure fig:oph-lines {fig=p6-06-missing-lines width=1}
Các phân tử trải ra trên các mức thế nào ở 298 K, theo tính toán: $\ce{^{14}N2}$, $\ce{^{15}N2}$ và $\ce{^{16}O2}$. Ánh sáng tìm thấy hoa văn này trong cường độ các vạch.
:::

Ở oxygen, còn lại là các mức lẻ chứ không phải các mức chẵn. Đó là ngoại lệ của quy tắc cho các trường hợp đơn giản. Hai electron không ghép đôi của oxygen (@sec:stp-oxygen-spin) góp một phần đổi dấu, nên chuyển động quay cũng phải đổi dấu.

::: figure fig:oph-hot {fig=p6-06-hot-limit-is-the-two width=1}
Tổng chẵn, tổng lẻ, và trung bình với hai trọng số một và ba, theo $T/\theta_\mathrm{r}$. Trên $T = 3\,\theta_\mathrm{r}$, cả ba đi sát $T/(2\,\theta_\mathrm{r})$. Nhiệt dung thì cần nhiệt độ cao hơn: chừng $5\,\theta_\mathrm{r}$.
:::

@fig:oph-hot là cây cầu nối về Chương 5 cho tất cả các phân tử ấy. Từ $3\,\theta_\mathrm{r}$ trở lên, hai cái tổng khác nhau một phần trăm hoặc ít hơn. Khi đó, tính một cái tổng hay một phần thì bạn không cần trọng số nữa. Bạn chia cho hai là xong. Hydrogen đến được chỗ ấy ở 256 K.

*Nhiệt dung* thì lâu hơn, vì nó làm từ các độ dốc, mà độ dốc để lộ những khác biệt nhỏ. Ở $3\,\theta_\mathrm{r}$, para vẫn nhận 1,19 $R$ và ortho 0,81 $R$. Hỗn hợp nhận 0,91 $R$, còn cách "chia cho hai" nói 1,00 $R$. Ở $5\,\theta_\mathrm{r}$, hai loại chỉ còn khác nhau 0,01 $R$. Với hydrogen, đó là 427 K. Vậy trong một căn phòng ấm, hydrogen có tỉ lệ của giới hạn nóng, nhưng nhiệt dung của nó vẫn là 0,96 $R$.

## Nước cũng vậy {#sec:oph-water}

Nước có hai proton, và nửa vòng quay tráo chúng. Vậy có nước ortho và nước para, ba trên một (@fig:oph-water).

::: figure fig:oph-water {fig=p6-06-water-too width=1}
Một phân tử nước. Nửa vòng quay quanh trục vẽ bằng đường gạch tráo hai proton. Mức thấp nhất của nước ortho nằm cao hơn mức thấp nhất của nước para 23,8 cm⁻¹.
:::

Bậc giữa hai mức thấp nhất là 23,8 cm⁻¹, như các hằng số của @law:stp-water cho biết. Đó là 34 K. Trong hơi nước ấm, không ai thấy nó trong nhiệt dung. Nhưng danh mục các vạch có đếm các spin, và cái tổng của danh mục cho nước ở 300 K là 178,1 [@jplwater2026]. Công thức của ta, không có spin, cho 43,5. Tỉ số là 4,09, do bốn trạng thái của spin và một phần nhỏ còn lại do phân tử dãn ra.

Với nhà hoá học, hai loại nước có khác nhau không? Năm 2018, một nhóm ở Basel tách một chùm phân tử nước lạnh thành hai loại, rồi cho mỗi loại phản ứng với ion $\ce{N2H+}$. Nước para phản ứng nhanh hơn, chừng một phần tư [@kilaj2018]. Nguyên tử như nhau, liên kết như nhau, và sự khác nhau là một cái dấu.
