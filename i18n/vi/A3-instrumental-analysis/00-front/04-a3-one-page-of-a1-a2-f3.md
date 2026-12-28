---
title: Bốn ý từ những cuốn sách khác
source: content/A3-instrumental-analysis/00-front/04-a3-one-page-of-a1-a2-f3.md
source_hash: 01e37b0f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đến từ một cuốn sách khác? Vậy có thể bạn đã biết hết những điều này, và bạn chỉ cần mười lăm phút để xem chúng ta có dùng cùng những từ ấy không. Bốn ý này trở lại trong mọi chương. Các Tập A1, A2 và F3 trình bày chúng đầy đủ.

::: figure fig:a3-one-page {fig=a3-00-one-page width=1}
Độ hấp thụ, đường chuẩn, độ phân tán và phổ.
:::

## Độ hấp thụ {#sec:a3-page-absorbance}

Ánh sáng đi qua một cái cốc, và chỉ một phần mười đi ra. Cái cốc thứ hai cùng loại lấy chín phần mười của *phần ánh sáng đến được nó*, nên còn lại một phần trăm. Phần ánh sáng đi qua được là độ truyền qua $T$ (@def:bee-transmittance). Các phần thì nhân với nhau, và điều ấy thật phiền. Vì thế người ta lấy logarit:

$$
A = -\log_{10} T.
$$

Một phần mười có độ hấp thụ 1, một phần trăm có độ hấp thụ 2, và độ hấp thụ của hai cái cốc cộng lại với nhau. Với ánh sáng một màu và dung dịch loãng, độ hấp thụ tỉ lệ với nồng độ và với chiều dài quãng đường ánh sáng đi trong dung dịch (@law:bee-beer-lambert). Cả hai điều kiện đều quan trọng. Chương 4 có một cái máy vi phạm điều kiện thứ nhất.

## Đường chuẩn {#sec:a3-page-standards}

Cái máy không biết miligam là gì. Bạn cho nó xem ba hay bốn dung dịch mà bạn đã biết, gọi là các *chất chuẩn*, rồi vẽ một đường thẳng đi qua các số đọc (@eq:cal-line). Sau đó bạn đi ngược lại: từ số đọc của dung dịch chưa biết, đi ngang đến đường thẳng, rồi đi xuống đến nồng độ.

Đường thẳng không bắt đầu ở 0. Chỗ nó bắt đầu là số đọc của *mẫu trắng*, một mẫu có đủ mọi thứ trừ chất cần đo (@def:tru-blank). Độ dốc cho biết số đọc tăng bao nhiêu ứng với mỗi miligam trong một lít. Nếu một thứ khác trong mẫu làm đổi độ dốc, người ta cho chất chuẩn vào ngay trong mẫu. Đó là phương pháp thêm chuẩn (@def:cal-standard-addition).

## Độ phân tán {#sec:a3-page-scatter}

Bạn đọc cùng một thứ mười lần và được mười con số. Độ lệch chuẩn $s$ cho biết một số đọc như thế thường nằm cách điểm giữa bao xa (@def:sca-standard-deviation). Khi nhiều nguyên nhân nhỏ cộng lại, các số đọc tạo thành một hình chuông, và 68 phần trăm số đọc nằm cách điểm giữa không quá một $s$ (@mod:sca-bell).

Ba quy tắc làm phần lớn công việc trong cuốn sách này:

- Giá trị trung bình của $n$ số đọc có độ phân tán $s/\sqrt{n}$ (@law:sca-mean-of-many). Bốn số đọc làm độ phân tán còn một nửa, và một trăm số đọc đưa nó xuống còn một phần mười.
- Hai sai số độc lập cộng với nhau theo bình phương, nên 3 và 4 cho 5, không phải 7 (@eq:sca-squares-add).
- Dù đo lặp lại bao nhiêu lần, bạn cũng không bỏ được một sai số lần nào cũng như nhau. Một mẫu trắng hoặc một mẫu đã biết có thể cho thấy nó (@def:tru-trueness).

## Phổ {#sec:a3-page-spectrum}

Phổ là một đường cong vẽ trên một trục, và với ánh sáng thì trục ấy là bước sóng $\lambda$. Ánh sáng nhìn thấy đi từ khoảng 400 nm, màu tím, đến khoảng 700 nm, màu đỏ. Một photon mang năng lượng $hc/\lambda$ (@law:lin-photon), nên photon tím mang nhiều năng lượng hơn photon đỏ. Nguyên tử và phân tử nhận một photon khi năng lượng của nó vừa khít khoảng cách giữa hai mức của chúng, và vì thế mỗi loại có một hình riêng.

Với ánh sáng hồng ngoại, người ta đếm theo chiều ngược lại, bằng số bước sóng nằm vừa trong một xentimét. Đó là số sóng (@def:ifr-wavenumber). Số sóng tăng theo năng lượng. Ánh sáng 10 µm có một nghìn bước sóng trong một xentimét, nên số sóng của nó là 1000 cm⁻¹.

Phổ khối lượng có một trục khác: khối lượng của một ion chia cho điện tích của nó, $m/z$ (@sec:mas-push). Trong đó không có ánh sáng nào. Nó mang tên ấy vì hình của nó cũng cho thấy một hàng vạch.
