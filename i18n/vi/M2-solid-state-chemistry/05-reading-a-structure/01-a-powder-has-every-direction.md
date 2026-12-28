---
title: Bột có đủ mọi hướng
source: content/M2-solid-state-chemistry/05-reading-a-structure/01-a-powder-has-every-direction.md
source_hash: 7b0bbb29
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một tinh thể thì kén chọn {#sec:pdr-one-crystal}

Đặt một tinh thể vào một tia X. Tia có một bước sóng, và tinh thể đứng yên. Cái gì đi ra? Phần lớn là không có gì. Một chồng mặt phẳng chỉ trả lời khi nó đứng đúng góc với tia (@law:brg-bragg). Một tinh thể đứng thế nào cũng được thì tình cờ có vài chồng đứng đúng góc, hoặc không có chồng nào.

Bây giờ lấy mười tinh thể, mỗi cái xoay một kiểu. Có nhiều cái hơn tình cờ đứng đúng, và mỗi cái cho đốm của riêng nó. Rồi lấy một thứ bột. Trong một milimét khối có chỗ cho 1 000 000 000 hạt có cạnh 1 µm. Với mỗi chồng mặt phẳng, có rất nhiều hạt đứng đúng góc, xoay quanh tia theo đủ mọi hướng. Các đốm của chúng nằm sát nhau và nối thành một vòng.

::: figure fig:pdr-spots-become-rings {fig=m2-05-spots-become-rings width=1 interactive=spots-become-rings}
Muối trong một tia, trên một màn đặt phía sau. Đĩa đen là tia đi thẳng qua. Cách xoay của các tinh thể là những số ngẫu nhiên do máy tính cho, và một mặt phẳng trả lời khi nó lệch không quá 1,2° so với góc đúng. Hãy thay đổi số tinh thể: các vòng hiện ra từ các đốm.
:::

Hãy nhìn hình thứ ba. Các đốm không phủ kín màn. Chúng nằm trên năm đường tròn, vì muối có năm khoảng cách giữa các mặt phẳng trả lời được trong phạm vi của hình này. Thêm tinh thể thì các đường tròn khép kín lại, nhưng không có đường tròn thứ sáu. *Chỗ đứng* của một vòng thuộc về chất rắn. Vòng được lấp đầy đến đâu thì thuộc về thứ bột.

Vì vậy người ta nghiền mẫu. Trong một thứ bột chỉ có ít hạt to, các vòng bị đứt quãng, và một vạch có thể trông yếu chỉ vì có ít hạt đứng đúng góc.

## Từ một vòng đến một vạch {#sec:pdr-ring-to-line}

Một vòng chỉ mang một con số: góc của nó. Vậy không ai cần cả cái màn. Một đầu dò đi dọc theo một cung, từ tia đi thẳng ra phía ngoài, và đếm ở mỗi góc. Khi nó cắt qua một vòng, số đếm vọt lên.

::: figure fig:pdr-ring-to-line {fig=m2-05-ring-to-line width=1}
Một đầu dò đi ngang qua các vòng và đếm. Kết quả là một hàng pic. Góc giữa tia đi thẳng và đầu dò là $2\theta$.
:::

Vì sao trục ghi $2\theta$ chứ không ghi $\theta$? Tia chiếu vào các mặt phẳng ở góc $\theta$, và rời chúng ở góc $\theta$. Vậy nó bị quay đi một góc bằng cả hai cộng lại. Các mặt phẳng nằm trong một hạt, và không ai nhìn thấy chúng. Góc quay so với tia đi thẳng mới là thứ dụng cụ đọc được.

::: definition def:pdr-powder-pattern (Giản đồ nhiễu xạ bột) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Giản đồ nhiễu xạ bột** là số tia X mà một thứ bột phát ra ở mỗi góc $2\theta$ so với tia đi thẳng, với một bước sóng đã biết. Các pic của nó gọi là vạch. *Chỗ đứng* của một vạch là do khoảng cách giữa các mặt phẳng. *Cường độ* của một vạch là do những gì nằm trên các mặt phẳng ấy.
:::

Người ta nói "vạch" vì trên một dải phim hẹp, các vòng trông như những vạch. Trong chương này, phần lớn các giản đồ được vẽ từ những bảng đo vào các năm 1950 bằng tia phát ra từ đồng, dài 154,05 pm [@swanson1953; @swanson1953a; @swanson1955]. Chúng tôi tính với 154,06 pm, giá trị của một bảng mới hơn [@nistxray2026]. Sự khác nhau ấy không làm thay đổi chữ số nào bạn đọc ở đây.

> **Các giản đồ của chúng tôi được vẽ thế nào.** Một vạch có cường độ 4 đứng cạnh một vạch 100 thì như ngọn cỏ đứng cạnh cái cây. Vì vậy độ cao của một pic đi theo *căn bậc hai* của cường độ: vạch có cường độ 25 được vẽ cao bằng nửa vạch 100. Hình nào dùng chính cường độ thì chú thích của hình nói rõ.

> **Một lời cảnh báo.** Tia X làm hại mô sống, và lúc ấy không ai cảm thấy gì. Các dụng cụ đo những vạch này đứng trong hộp kín, và người được đào tạo sử dụng chúng. Chương này đọc kết quả của họ. Nó không nói gì về cách tạo ra những tia ấy.

## Không phải là phổ {#sec:pdr-not-a-spectrum}

Một giản đồ trông giống một phổ. Cả hai là một đường nằm ngang có các pic. Sự giống nhau ấy là một cái bẫy, và người trong nghề cũng mắc. Năm 2024 có 17 723 bài báo dùng chữ "XRD spectrum" hoặc "XRD spectra". Đó là khoảng 19 % số bài có nhắc đến một phổ hay một giản đồ của nhiễu xạ tia X, mà người ta viết tắt là XRD [@casas2026].

::: figure fig:pdr-what-is-on-the-axis {fig=m2-05-what-is-on-the-axis width=1}
Ở trên, một phổ: đèn hydrogen (hiđro) phát ra ba màu, và trục là bước sóng. Ở dưới, một giản đồ: một bước sóng đi vào và chính nó đi ra, và trục là một góc. Độ cao của ba màu là do chúng tôi vẽ.
:::

Hãy hỏi xem trục đếm cái gì.

- Trong một *phổ* có nhiều bước sóng, và mỗi pic nói: *bước sóng này* đã được phát ra hoặc bị giữ lại. Các pic cho biết những bậc năng lượng bên trong nguyên tử hay phân tử.
- Trong một *giản đồ* có một bước sóng, trước cũng như sau. Mỗi pic nói: ở *hướng này* sóng của nhiều nguyên tử cùng nhịp. Các pic cho biết khoảng cách giữa các nguyên tử.

Chỗ khác nhau ấy có ích. Cùng một thứ bột cho những góc khác khi ta đổi bước sóng, vì khoảng cách thì cố định còn góc thì không. Vậy một góc không có nghĩa gì nếu bên cạnh không ghi bước sóng. Một danh sách khoảng cách thì dùng được cho mọi dụng cụ trên thế giới.

Có những dụng cụ giữ nguyên góc và chiếu nhiều bước sóng. Chúng đo cũng những khoảng cách ấy trên một trục khác [@casas2026]. Chương này dùng một bước sóng, và hình nào cũng ghi rõ.

::: check chk:a-powder-has-every-direction
@fig:pdr-check-which-axis cho thấy ba đường cong có pic. Đường nào là giản đồ nhiễu xạ bột? Với mỗi đường, hãy nói một pic có nghĩa là gì.
:::

::: figure fig:pdr-check-which-axis {fig=m2-05-check-which-axis width=1}
Dùng cho @chk:a-powder-has-every-direction. Đường (a) và đường (c) là bịa ra.
:::
