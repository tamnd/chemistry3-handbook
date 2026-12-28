---
title: Một bức tường biết so sánh
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/01-a-wall-that-compares.md
source_hash: 0e001a0e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai mặt {#sec:sen-two-faces}

Hãy bắt đầu với một bức tường cho một loại ion đi qua và không cho loại nào khác. Bên trái có nhiều ion loại này, bên phải có ít. Chuyện gì xảy ra?

Các ion đi lang thang từ trái sang phải, vì ở bên trái có nhiều ion va vào tường hơn. Mỗi ion mang theo điện tích của nó. Vậy bên phải trở nên hơi dương, và bên trái còn lại hơi âm. Điều này đẩy ion kế tiếp trở lại. Chẳng bao lâu, cú đẩy của điện áp mạnh ngang với cú đẩy của đám đông, và nhìn chung không còn gì di chuyển nữa.

::: figure fig:sen-two-faces-of-a-wall {fig=a3-11-two-faces-of-a-wall width=1}
Mười ion ở một bên và một ion ở bên kia. Các vòng tròn rỗng là những ion đi cặp với chúng. Có thêm vài ion đã sang bên kia: đó là các dấu cộng ở mặt phải, còn các dấu trừ là những ion đi cặp bị bỏ lại phía sau. Bây giờ điện áp giữa hai mặt tường giữ các ion khác lại.
:::

Điện áp này lớn bao nhiêu? Bạn đã biết định luật. Khi hai bên khác nhau mười lần, nó là 59,16 mV ở 25 °C, với ion mang một điện tích (@law:ele-nernst). Nó không hỏi có *bao nhiêu* ion. Một trăm so với mười cho cùng một điện áp như mười so với một. Bức tường chỉ đáp lại một tỉ số.

Lớp da của bầu thuỷ tinh hơi khác: các ion hydrogen bám vào cả hai mặt mà không đi xuyên qua (@sec:wal-bulb). Kết quả thì như nhau. Mỗi mặt có một điện áp của riêng nó, và máy thấy hiệu của hai điện áp ấy.

::: definition def:sen-ion-selective (Điện cực chọn lọc ion) {lean="none: tên của một bộ phận"}
**Điện cực chọn lọc ion** là một điện cực có cái màng đáp ứng chủ yếu với một loại ion. Ở mặt trong của màng, hoạt độ của ion này luôn giữ nguyên. Vì vậy điện áp giữa hai mặt màng cho biết hoạt độ ở mặt ngoài.
:::

Màng có thể là thuỷ tinh, là tinh thể, hoặc là một miếng chất dẻo chứa một chất lỏng như dầu (@sec:elc-doors). Bầu thuỷ tinh đo pH là loại lâu đời nhất và được dùng nhiều nhất.

::: example ex:sen-lemonade-against-seven (Nước chanh)
Chất lỏng trong bầu có pH 7,00, và nước chanh có pH 3,10. Lớp thuỷ tinh so sánh những gì, và ở 25 °C nó cho điện áp bao nhiêu?

Hai pH khác nhau 3,90. Vậy trong mỗi lít, nước chanh có số ion hydrogen gấp $10^{3{,}90} = 7900$ lần chất lỏng bên trong. Điện áp là $3{,}90 \times 59{,}16 = 230{,}7$ mV.

*Hãy nhìn độ lớn.* Đây là một phần sáu của một cái pin nhỏ, và nó sinh ra từ một tỉ số gần tám nghìn. Logarit biến một số lớn thành một số nhỏ. Ta sẽ phải trả giá cho điều này.
:::

## Vì sao có hai điện cực {#sec:sen-floor}

Điện áp là một hiệu. Không ai đo được "điện áp của nước chanh", cũng như không ai nói được một ngọn đồi cao bao nhiêu nếu không nói là cao so với cái gì (@fig:sen-why-two-electrodes).

::: figure fig:sen-why-two-electrodes {fig=a3-11-why-two-electrodes width=1}
Một chiều cao cần một mặt sàn. Nếu sàn lún xuống một bậc thì ngọn đồi như cao thêm một bậc, và nhìn con số thì không ai thấy điều ấy.
:::

Vì vậy trong cùng một cốc phải có một điện cực thứ hai, và điện áp của nó không được phụ thuộc vào những gì có trong cốc. Một sợi dây bạc phủ silver chloride đứng trong dung dịch potassium chloride đặc, và một lỗ nhỏ cho dung dịch này chạm vào mẫu (@sec:sit-stores). Bên trong cái bầu cũng có một sợi dây như thế. Ở phần lớn các que, cả hai điện cực nằm trong một ống, cái nọ bao quanh cái kia.

::: figure fig:sen-inside-an-electrode {fig=a3-11-inside-an-electrode width=1}
Mặt cắt của một cái que. Con số trong hộp là tổng của mọi thứ nằm giữa hai sợi dây. Khi bạn chuyển sang cốc khác, chỉ một phần được phép thay đổi: mặt ngoài của thuỷ tinh.
:::

Hãy đi theo con đường từ sợi dây này đến sợi dây kia. Có lớp phủ của dây thứ nhất, chất lỏng bên trong, hai mặt của thuỷ tinh, mẫu, cái lỗ nhỏ và lớp phủ của dây thứ hai. Máy cộng tất cả các bậc ấy lại. Ta chỉ muốn một bậc. Các bậc khác phải đứng yên, và ta gộp hết chúng vào một hằng số.

::: law law:sen-slope (Một điện cực trả lời thế nào) {lean="none: một định luật của tự nhiên; lí do của nó có trong P7"}
Với một ion có số điện tích $z$ và hoạt độ $a$, điện áp của điện cực chọn lọc ion so với điện cực so sánh của nó là
$$ E = K + \frac{RT \ln 10}{zF}\,\log_{10} a . $$ {#eq:sen-slope}
Hằng số $K$ chứa mọi thứ phải giữ nguyên. Thừa số đứng trước logarit là độ dốc: 59,16 mV với $z = 1$ ở 25 °C, 29,58 mV với $z = 2$, và $-59{,}16$ mV với $z = -1$.
:::

Dấu của độ dốc có ý nghĩa. Khi có nhiều ion dương hơn, điện áp đi lên. Khi có nhiều ion âm hơn, điện áp đi xuống (@fig:sen-slope-of-three-ions). Theo pH thì đường thẳng đi xuống, vì pH cao nghĩa là ít ion hydrogen.

::: figure fig:sen-slope-of-three-ions {fig=a3-11-slope-of-three-ions width=1}
Ba điện cực hoàn hảo ở 25 °C. Mỗi đường thẳng có hằng số riêng, do chúng tôi chọn để chúng gặp nhau. Khi hoạt độ tăng mười lần, điện áp của potassium tăng 59 mV, của calcium tăng 30 mV và của fluoride giảm 59 mV.
:::

## Năm cái hộp ở đâu? {#sec:sen-five-boxes}

Mọi máy đo trong tập này đều có nguồn, mẫu, bộ chọn, đầu dò và con số. Hãy tìm chúng ở đây, và bạn thấy thiếu một cái.

Không có đèn, cũng không có chất khí nào mang mẫu đi. *Chính mẫu* đẩy: các ion của nó tạo ra điện áp. Vậy hai hộp đầu là một. *Bộ chọn* là lớp da của màng. *Đầu dò* là cái máy đo điện áp, và ta mở nó ra ở @sec:sen-divider. *Con số* được tạo ra từ một thang đo do chính bạn lập.

Vì thế máy đo loại này nhỏ, rẻ, và chạy cả năm bằng một cái pin. Nó cũng có cái giá của nó. Với một cái đèn, khi tín hiệu yếu bạn có thể chiếu mạnh hơn. Còn không ai bảo được một cốc nước đẩy mạnh hơn.

::: check chk:sen-which-line
Dùng @fig:sen-check-which-line. Ba điện cực đứng trong các dung dịch của ion riêng của chúng.

1. Đường nào là của calcium? Làm sao bạn biết?
2. Đường nào là của một ion mang điện tích âm?
3. Màng của một điện cực potassium có cùng một dung dịch ở cả hai bên. Điện áp giữa hai mặt của nó là bao nhiêu?
4. Một người bạn nói: "Cái que đếm các ion hydrogen." Thật ra nó làm gì?
:::

::: figure fig:sen-check-which-line {fig=a3-11-check-which-line width=1}
Dùng cho @chk:sen-which-line. Điện áp theo hoạt độ của ba điện cực, một mô hình.
:::
