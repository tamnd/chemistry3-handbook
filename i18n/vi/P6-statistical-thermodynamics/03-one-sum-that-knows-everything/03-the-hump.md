---
title: Cái bướu
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/03-the-hump.md
source_hash: defc22c0
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiệt dung cho biết thêm một kelvin thì cần bao nhiêu năng lượng. Ở thể tích cố định, đó là độ dốc của $U$ (@eq:acc-capacities). Hãy nhìn lại @fig:prt-climbs-to-half và đặt thước theo độ dốc. Đường cong nằm ngang ở vùng lạnh, dốc ở gần 50 K, và lại nằm ngang ở vùng nóng. Một độ dốc nhỏ, rồi lớn, rồi nhỏ thì làm thành một cái bướu.

## Quá lạnh, quá nóng {#sec:prt-why-a-hump}

Vì sao lại thế? Hãy hỏi thêm một kelvin thì làm được gì.

*Quá lạnh.* Không ai lên được. Kho sẽ phải đưa ra cả một gói, mà khi lạnh, một gói làm kho mất gần hết số cách. Thêm một kelvin cũng không thay đổi được điều này. Mẫu không nhận gì.

*Quá nóng.* Hai trạng thái đã đông gần như nhau. Thêm một kelvin thì chúng muốn đều hơn nữa, nhưng không còn gì để làm. Mẫu lại không nhận gì.

*Ở giữa hai cảnh ấy*, mỗi kelvin đưa nhiều phân tử lên trên. @fig:prt-why-a-hump có cả ba trường hợp, mỗi trường hợp hai mươi phân tử.

::: figure fig:prt-why-a-hump {fig=p6-03-why-a-hump width=1}
Hai mươi phân tử trên hai trạng thái ở ba nhiệt độ, và điều xảy ra với chúng khi nhiệt độ tăng thêm 10 %. Các con số là trung bình, nên có thể có một phần của phân tử.
:::

Công thức suy ra từ @eq:prt-energy-two.

::: derivation der:prt-hump (Nhiệt dung của hai trạng thái) {lean="none: phép tính vi phân, đạo hàm của một thương"}
1. Năng lượng của một phân tử là $\varepsilon/(\mathrm{e}^{x}+1)$, với $x = \varepsilon/(kT)$. Khi $T$ tăng thì $x$ giảm:
$$ \frac{\mathrm{d}x}{\mathrm{d}T} = -\frac{x}{T}. $$
2. Đạo hàm của $1/(\mathrm{e}^{x}+1)$ là $-\mathrm{e}^{x}/(\mathrm{e}^{x}+1)^2$. Nhân hai đạo hàm ấy với nhau và với $\varepsilon$, rồi viết $\varepsilon/T$ thành $kx$:
$$ C_V = Nk\,\frac{x^2\,\mathrm{e}^{x}}{(\mathrm{e}^{x}+1)^2}, \qquad x = \frac{\varepsilon}{kT}. $$ {#eq:prt-hump}
3. Với một cái thang, cũng các bước ấy cho dấu trừ thay cho dấu cộng:
$$ C_V = Nk\,\frac{x^2\,\mathrm{e}^{x}}{(\mathrm{e}^{x}-1)^2}. $$ {#eq:prt-ladder-heat}
:::

::: figure fig:prt-hump {fig=p6-03-hump-of-two-states width=1}
Nhiệt dung của hai trạng thái theo $kT$ chia cho khoảng cách. Khoảng cách nào cũng có cùng một đường cong. Đỉnh cao 0,439 $R$, ở $kT = 0{,}417\,\varepsilon$.
:::

::: example ex:prt-top-of-the-hump (Cái đỉnh)
Hãy thử vài giá trị của $x$ trong @eq:prt-hump. Với $x = 2$, nhiệt dung là 0,420 $R$; với 2,4 là 0,439; với 3 là 0,407. Vậy đỉnh ở gần $x = 2{,}4$, tức là
$$ \frac{kT}{\varepsilon} = \frac{1}{\qty{2.4}{}} = \qty{0.417}{}. $$
Với khoảng cách 1 kJ/mol, thương $\varepsilon/k$ là 120,3 K, nên đỉnh ở $0{,}417\times\qty{120.3}{K} = \qty{50}{K}$. Chiều cao của nó là $0{,}439\times\qty{8.314}{J/(mol.K)} = \qty{3.65}{J/(mol.K)}$.

Hãy dùng theo chiều ngược lại. Một mẫu có cái bướu với đỉnh ở 12 K. Vậy khoảng cách là $\varepsilon/k = \qty{12}{K}/0{,}417 = \qty{28.8}{K}$.

*Nhìn lại.* Ở đỉnh, chỉ có 8 % số phân tử ở trên. Cái bướu đến sớm hơn nhiều so với lúc hai trạng thái đông như nhau.
:::

Vậy cái bướu là cây thước cho những khoảng cách nhỏ. Vị trí của đỉnh cho khoảng cách. Chiều cao cho biết bao nhiêu phân tử tham gia và có bao nhiêu trạng thái ở trên. Một trạng thái ở trên cho 0,44 $R$. Hai cho 0,76 $R$, ba cho 1,02 $R$ và năm cho 1,44 $R$. @fig:prt-where-humps cho biết phải tìm ở đâu: khoảng cách 100 cm⁻¹ có đỉnh ở 60 K, còn 1 cm⁻¹ thì ở 0,6 K.

::: figure fig:prt-where-humps {fig=p6-03-where-humps-are-measured width=1}
Bốn khoảng cách và bốn cái bướu của chúng, trên một thang nhiệt độ mà mỗi vạch gấp mười lần vạch trước. Tính từ công thức. Từ vị trí của đỉnh, bạn đọc được khoảng cách.
:::

Các muối có nguyên tử từ tính có những khoảng cách nhỏ như thế, và người ta thấy cái bướu ở chúng khi nhiệt độ thấp. Sách gọi nó là dị thường Schottky, theo tên Walter Schottky [@wikipediaschottky2026]. Chúng tôi muốn cho bạn xem một cái bướu đo được ở đây. Chúng tôi không tìm thấy cái nào có bảng số mà ai cũng mở được và chúng tôi đọc được, nên ở đây không có. Đường cong trong mục này là một phép tính. Phần tiếp theo có một phép đo, nhưng chỉ ở *chân* của một cái bướu.

## Chân của cái bướu {#sec:prt-foot}

@fig:prt-hump-and-ladder so sánh hai trạng thái với một cái thang. Ở tận bên trái, hai đường cong trùng nhau. Rồi thang cứ đi lên, vì mỗi phân tử lại tìm thấy thêm một bậc ở phía trên. Nó dừng ở đúng một $R$. Còn hai trạng thái thì quay đầu đi xuống.

::: figure fig:prt-hump-and-ladder {fig=p6-03-hump-and-ladder width=1}
Nhiệt dung của hai trạng thái và của một cái thang vô tận có cùng bậc. Ở bên trái, cả hai có cùng một cái chân. Ở bên phải, thang tiến đến $R$ còn hai trạng thái tiến về không.
:::

Một phép đo ở chân không phân biệt được nó đang thấy cái nào trong hai cái. Nhưng nó kiểm tra được *cái chân*, mà cái chân là do thừa số Boltzmann làm nên. Các nhà hoá học đã làm điều đó với oxygen (oxi), một chất khí mà ai cũng có.

Liên kết của $\ce{O2}$ có bậc thứ nhất là 2239 K. Con số này đến từ ánh sáng: một bảng của Huber và Herzberg, đọc giống như với iodine [@huberherzberg2026]. Ở nhiệt độ phòng, gần như mọi phân tử ở bậc thấp nhất. Vậy dao động hầu như không thêm gì vào nhiệt dung, và một chất khí gồm những cặp nguyên tử như thế phải có $\tfrac72R$ ở áp suất cố định: $\tfrac52R$ cho bay và quay, và một $R$ cho việc đẩy không khí ra (@eq:acc-cp-cv). Ở đây, ta coi $\tfrac52R$ là một điều đo được, và Chương 5 sẽ tìm ra lí do.

Năm 1947, Wacker, Cheney và Scott cho oxygen chảy qua một cái lò sưởi và đo lượng nhiệt cho mỗi kelvin ở ba nhiệt độ [@wacker1947]. Họ làm thế để thử bộ dụng cụ của mình, vì nhiệt dung của oxygen đã biết từ phổ. Ta lật ngược lại, dùng cái lò sưởi của họ để thử phép đếm. Họ tìm được *nhiều hơn* $\tfrac72R$, nhiều nhất là 2,3 phần trăm, và càng nóng thì càng nhiều hơn.

::: example ex:prt-oxygen (Hai phân tử trong một nghìn)
Ở $T = \qty{363.15}{K}$, thừa số của bậc thứ nhất là
$$ \mathrm{e}^{-2239/\qty{363.15}{}} = \qty{0.0021}{}. $$
Trong một nghìn phân tử có hai ở trên. Bây giờ dùng @eq:prt-hump với $x = 6{,}17$:
$$ \qty{6.17}{}^2\times\qty{0.0021}{} = \qty{0.080}{}. $$
Vậy dao động thêm vào 0,080 $R$. (Phần $(1+\mathrm{e}^{-x})^2$ ở mẫu số là 1,004 và chỉ làm đổi chữ số cuối, thành 0,0795.) Họ đo được $3{,}5798\,R$. Bớt đi $\tfrac72R$ thì còn 0,0798 $R$.

| Nhiệt độ tính bằng K | 243,15 | 313,19 | 363,15 |
| ------------------------------------ | ------: | ------: | ------: |
| Số phân tử ở trên, trong một nghìn | 0,10 | 0,79 | 2,1 |
| Hai trạng thái, tính bằng $R$ | 0,0085 | 0,0401 | 0,0795 |
| Thang, tính bằng $R$ | 0,0085 | 0,0402 | 0,0802 |
| Đo được, trừ $\tfrac72R$, tính bằng $R$ | 0,0088 | 0,0423 | 0,0798 |

*Nhìn lại.* Các tác giả ước lượng sai số xác suất chừng 0,07 %, ở đây là 0,0025 $R$. Cả ba điểm đều khớp trong phạm vi ấy. Một con số đến từ ánh sáng, con số kia đến từ một cái lò sưởi.
:::

::: figure fig:prt-oxygen {fig=p6-03-oxygen-starts-to-shake width=1}
Phần nhiệt dung của oxygen vượt quá $\tfrac72R$. Điểm: đo được [@wacker1947], cùng với sai số xác suất. Đường: hai trạng thái với khoảng cách 2239 K lấy từ phổ. Không có gì được chỉnh cho khớp.
:::

Làm sao ít phân tử như thế lại tạo ra một nhiệt dung 0,08 $R$? @fig:prt-few-are-enough cho lí do. Mỗi phân tử ấy mang một gói 18,6 kJ/mol, gấp sáu lần $RT$. Và số lượng của chúng tăng nhanh. Từ 313 đến 363 K, số ấy lớn lên gần ba lần.

::: figure fig:prt-few-are-enough {fig=p6-03-how-few-are-enough width=1}
Một nghìn phân tử oxygen ở 363 K, mỗi phân tử vẽ thành một chấm. Hai trong số đó đang dao động. Hai phân tử này mang toàn bộ năng lượng dao động của mẫu.
:::

Trong @lab:prt-oxygen-starts-to-shake, bạn tự làm phép tính này, và tìm khoảng cách từ các nhiệt dung.

::: check chk:prt-which-gap
@fig:prt-check-gap có nhiệt dung của hai mẫu. Mẫu nào có khoảng cách lớn hơn? Hai khoảng cách ấy lớn bao nhiêu, tính bằng nhiệt độ?
:::

::: figure fig:prt-check-gap {fig=p6-03-check-which-gap width=1}
Nhiệt dung của hai mẫu, mỗi mẫu có hai trạng thái, theo nhiệt độ. Các đường cong là kết quả tính toán.
:::
