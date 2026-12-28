---
title: Vẫn những bộ phận ấy, với nhiều tiền hơn
source: content/A3-instrumental-analysis/04-build-a-spectrometer/05-the-same-parts-for-more-money.md
source_hash: ae9f4bb1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chỉ một màu đi ra {#sec:grt-monochromator}

Một máy tách ánh sáng và cho một con số ở mỗi bước sóng là một **máy đo phổ**. Cái hộp của bạn là một máy đo phổ, vì nó có thang đo. Giờ ta mở cái máy ra, trên giấy. Bộ phận đầu tiên là một khe hở, và sau nó là một cách tử. Cả hai bạn đều biết. Rồi đến một thứ mới: một khe hở thứ hai (@fig:grt-slit-grating-slit).

::: figure fig:grt-slit-grating-slit {fig=a3-04-slit-grating-slit width=1}
Một bộ đơn sắc nhìn từ trên xuống. Ánh sáng trắng vào qua khe thứ nhất. Một gương cong làm các tia đi song song, cách tử tách chúng ra, và một gương thứ hai hắt các màu lên một vách có khe thứ hai. Chỉ một màu đi ra. Khi cách tử quay, một màu khác gặp cái khe.
:::

Trong hộp của bạn, mọi màu nằm cạnh nhau và máy ảnh nhận tất cả cùng một lúc. Ở đây, chỗ đáng lẽ có máy ảnh là một cái vách, và trên vách có một khe hở. Một mẩu nhỏ của phổ đi ra qua đó. Mọi thứ còn lại đập vào vách, và vách màu đen.

::: definition def:grt-monochromator (Bộ đơn sắc) {lean="none: định nghĩa một thiết bị, không có gì để chứng minh"}
**Bộ đơn sắc** là một cái hộp có một khe, một cách tử và một khe thứ hai. Ánh sáng trắng đi vào, và một dải bước sóng hẹp do bạn chọn đi ra.
:::

Chọn bằng cách nào? Hai cái khe đứng yên. Bạn quay cách tử. Nó là một cái gương có những vạch trên mặt, ánh sáng đến với góc $\alpha$ và rời đi với góc $\beta$. Khi ấy cả hai phía đều có một đoạn đi thêm, và quy tắc trở thành $d(\sin\alpha + \sin\beta) = m\lambda$. Với tấm phim của bạn, ánh sáng vào vuông góc, nên $\alpha$ bằng 0.

::: figure fig:grt-turn {fig=a3-04-turn-the-grating interactive=turn-the-grating width=1}
Quay cách tử. Trên bản in, bạn thấy ba vị trí và màu gặp cái khe ở mỗi vị trí. Trên bản web, bạn tự quay, và bạn thấy vị khách nào từ bậc hai cũng đi qua.
:::

Một động cơ nhỏ quay cách tử từng bước rất nhỏ, và ở mỗi bước đầu dò đọc ánh sáng. Vậy là cái máy đi từng bước qua phổ (@fig:grt-turn). Như thế chậm, một phút hoặc hơn cho một phổ. Nhưng mỗi lúc mẫu chỉ nhận một màu, và đầu dò có thể là loại tốt nhất hiện có, vì bạn chỉ cần một cái.

## Mọi màu cùng một lúc {#sec:grt-row-of-detectors}

Cách kia là cách của cái hộp. Bỏ khe thứ hai đi, để cách tử đứng yên, và đặt một dãy đầu dò nhỏ ở chỗ các màu rơi xuống (@fig:grt-row). Có thể có một nghìn đầu dò hoặc hơn nằm cạnh nhau, trên một con chip dài vài xentimét. Mỗi đầu dò đọc màu của riêng mình, tất cả cùng một lúc.

::: figure fig:grt-row {fig=a3-04-row-of-detectors width=1}
Không có khe thứ hai. Các màu rơi vào một dãy đầu dò, và mỗi đầu dò đọc một mẩu của phổ trong cùng một khoảnh khắc. Dãy này vẽ 16 đầu dò; dãy thật có một nghìn hoặc hơn.
:::

Cách nào tốt hơn? Còn tuỳ bạn muốn gì.

| | Từng màu một qua khe | Một dãy đầu dò |
| --- | --- | --- |
| Thời gian cho một phổ | chừng một phút | chưa đến một giây |
| Bộ phận chuyển động | cách tử quay | không có |
| Ánh sáng lạc | ít, vì vách chặn phần còn lại | nhiều hơn, vì mọi màu cùng ở trong hộp |
| Hợp với việc gì | mẫu tối, giá trị chính xác | những thứ thay đổi nhanh, nhiều mẫu |

Với dãy đầu dò, mẫu đứng *trước* cách tử, trong ánh sáng trắng. Trong cái máy chậm, mẫu đứng sau khe thứ hai, trong ánh sáng một màu. Như thế nhẹ nhàng hơn với một mẫu dễ hỏng vì ánh sáng.

## Cái hộp của bạn và cái máy {#sec:grt-cardboard}

Giờ hãy đặt hai thứ cạnh nhau (@fig:grt-cardboard). Năm cái hộp của tập sách này có trong cả hai.

::: figure fig:grt-cardboard {fig=a3-04-cardboard-beside-machine width=1}
Cái hộp bìa và một cái máy của phòng thí nghiệm. Các bộ phận giống nhau có màu giống nhau: nguồn, mẫu, bộ chọn, đầu dò, con số. Cái máy gửi một nửa ánh sáng qua mẫu trắng.
:::

| Bộ phận | Hộp của bạn | Một cái máy | Tiền mua được gì |
| --- | --- | --- | --- |
| Ánh sáng | một ngọn đèn sau tờ giấy | một ngọn đèn có nguồn điện ổn định, và một ngọn thứ hai cho tia tử ngoại | ánh sáng không đổi, và nhiều màu hơn |
| Khe | hai miếng bìa, 0,5 mm | kim loại cắt, nhỏ đến 0,02 mm | một dải hẹp |
| Bộ chọn | tấm phim có 500 vạch trong 1 mm | cái gương có 1200 vạch trong 1 mm, trên một quãng đi dài hơn | còn nhiều ánh sáng hơn khi dải hẹp |
| Bóng tối | băng dính và giấy đen | vách kim loại đen, các tấm lọc, thường có hai bộ đơn sắc | một cái trần cao |
| Mẫu trắng | một bức ảnh thứ hai | một chùm sáng thứ hai, cùng một lúc | không bị trôi (@sec:noi-two-beams) |
| Đầu dò | con chip của điện thoại, nó bẻ cong các giá trị | một con chip hay một cái ống có số đọc tỉ lệ với ánh sáng | những con số không cần đường cong |
| Thang đo | một cây thước | một động cơ, kiểm tra bằng đèn có các vạch đã biết | một phần mười nanômét |

Các con số ở cột thứ ba là giá trị thường gặp của một máy mô hình, không phải của một máy nào cụ thể.

Vậy tiền đã mua được gì? Không phải một ý tưởng mới. Quy tắc vẫn thế, và tấm phim của bạn không tệ. Tiền mua những cái khe hẹp mà sau đó vẫn đủ ánh sáng, bóng tối, và một thang đo có người kiểm tra. Thêm một chùm sáng thứ hai, để không ai phải đổi cốc bằng tay.

Tiền không mua thêm điểm ảnh. @sec:grt-more-pixels nói vì sao điều đó chẳng giúp được gì.

## Một máy thật có thang đo sai {#sec:grt-open-instrument}

Một máy có khe mảnh hơn thì luôn đúng chăng? Đây là một máy mà bạn nhìn được vào trong, vì những người dựng nó đã công bố tất cả.

Một nhóm nhà thiên văn, phần lớn ở Việt Nam, đã dựng một máy đo phổ cho một kính thiên văn nhỏ [@phanthanh2025]. Vách của nó làm bằng máy in 3D. Nó có một khe 0,025 mm, một cách tử 1200 vạch trong một milimét, các thấu kính và một máy ảnh. Các tác giả công bố bản vẽ, và công bố cả ảnh lẫn tệp số liệu [@nguyenlamp2025]. Một trong các tệp là phổ của một ngọn đèn huỳnh quang đặt trước kính thiên văn. Ta vẽ lại nó ở @fig:grt-mercury.

::: figure fig:grt-mercury {fig=a3-04-spectrum-of-mercury width=1}
Phổ của một ngọn đèn huỳnh quang trong tệp mở, từ 409,6 đến 646,7 nm. Các dấu chỉ chỗ bốn vạch của thuỷ ngân phải nằm [@barreto2019]. Lớp phủ trong đèn tạo ra những ngọn đồi rộng. Vạch nhỏ gần 615 nm không có trong bảng của ta, và ta không gọi tên nó. Các tác giả nối các bức ảnh bằng tay, với một chỗ nối gần 475 nm, và chỉnh độ sáng của mỗi mảnh cho khớp với mảnh bên cạnh bằng mắt. Vậy ở đây ta so được các vị trí, chứ không so được chiều cao của những vạch nằm xa nhau. Điểm cuối cùng của tệp, một cú nhảy ở mép, đã được bỏ ra. Số liệu của [@nguyenlamp2025], vẽ lại.
:::

Trong một ngọn đèn như thế có thuỷ ngân, và các vạch của nó đã được đo kĩ đến mức người ta dùng chúng làm mốc. Vậy không ai phải tin suông vào thang đo của máy. Ngọn đèn kiểm tra nó.

::: example ex:grt-hanoi (Bốn vạch và bốn sai lệch)
Tệp đặt bốn vạch ở đâu, và lệch bao nhiêu? Ta đọc mọi vạch theo cùng một cách: chỗ giữa của hai vị trí mà ở đó vạch cao bằng một nửa, tính từ ánh sáng ngay bên cạnh nó.

| Vạch trong bảng, nm | Vị trí trong tệp, nm | Sai lệch, nm | Bề rộng trong tệp, nm |
| --: | --: | --: | --: |
| 435,83 | 435,79 | −0,04 | 1,35 |
| 546,07 | 545,94 | −0,13 | 1,81 |
| 576,96 | 576,87 | −0,09 | 0,46 |
| 579,07 | 579,10 | +0,03 | 0,44 |

Vậy thang đo đúng đến chừng một phần mười nanômét (@fig:grt-four-errors).

*Có hợp lí không?* Một phần mười nanômét tốt hơn cái hộp của bạn bảy mươi lần. Thế mà nó vẫn lớn hơn điều cái tệp có vẻ hứa hẹn: các điểm của nó chỉ cách nhau 0,02 nm. *Bước giữa hai điểm không phải là sai số của thang đo.*
:::

::: figure fig:grt-four-errors {fig=a3-04-four-lines-four-errors width=1}
Các sai lệch của @ex:grt-hanoi, với một thanh cho bề rộng của mỗi vạch ở nửa chiều cao. Ba vạch bị đọc quá thấp và một vạch quá cao, nên không phép dời chung nào sửa được thang đo.
:::

Giờ hãy nhìn các dấu. Ba vạch nằm quá thấp và một vạch nằm quá cao. Hai trong số đó là láng giềng, cặp vạch vàng, mà ngay cả hai vạch này cũng lệch về hai phía ngược nhau. Nếu bạn dời cả thang đo đi 0,1 nm, vạch này tốt lên còn vạch kia tệ đi. Điều đó từ đâu mà ra?

Các tác giả kể họ đã làm thang đo thế nào. Họ so các vạch trong ánh sáng mặt trời với một tập bản đồ vạch phổ và đặt các mốc bằng tay. Một mốc đặt bằng tay chỉ chính xác đến một phần bề rộng của vạch. Giữa hai mốc, thang đo là một sự phỏng đoán. Đây là công việc trung thực, và vì cái tệp để mở, ai cũng tìm ra được một phần mười nanômét ấy. Ở @lab:grt-four-mercury-lines, bạn tự làm việc này.

Vạch lục còn cho một bài học thứ hai. Nó không cân: nó ngả về một bên. Nếu bạn đọc điểm cao nhất chứ không phải chỗ giữa, bạn được 546,16 nm, và sai lệch là +0,09 chứ không phải −0,13. Cùng một vạch trong cùng một tệp thì quá cao hay quá thấp, tuỳ vào quy tắc của bạn. Vậy hãy nói rõ bạn đã dùng quy tắc nào.

## Một trang số liệu {#sec:grt-page-of-data}

Bạn không thể mở mọi cái máy, và cũng không cần. Nhà sản xuất in một trang số liệu. Sau chương này, bạn đọc được nó.

| Dòng trên trang | Nghĩa là gì | Hãy hỏi |
| --- | --- | --- |
| Khoảng đo | các bước sóng mà máy với tới | dải của tôi có nằm trong đó không? |
| Bề rộng dải phổ | ảnh của cái khe (@def:grt-bandwidth) | nó có bằng một phần mười dải của tôi không? |
| Sai số của bước sóng | thang đo có thể sai bao nhiêu | với câu hỏi của tôi, điều đó có quan trọng không? |
| Ánh sáng lạc, ở một bước sóng ghi rõ | cái trần (@sec:grt-lost-light) | mẫu tối nhất của tôi có nằm thấp hơn hẳn cái trần không? |
| Khoảng của màn hình | những con số nó in ra được | nó có cao hơn trần không? Nếu có thì phần trên cùng là rỗng. |
| Số điểm trong một nanômét | hình vẽ mịn đến đâu | gần như chẳng cần hỏi gì |

::: check chk:grt-page
@fig:grt-check-page là trang số liệu của một máy mô hình. Bạn muốn đo một dải rộng 20 nm, và mẫu đậm nhất của bạn có độ hấp thụ chừng 2,3. Hai dòng nào trên trang cho bạn biết cái máy này không hợp?
:::

::: figure fig:grt-check-page {fig=a3-04-check-page-of-data width=0.9}
Dùng cho @chk:grt-page. Một trang do chúng tôi đặt ra, theo kiểu một nhà sản xuất sẽ in.
:::

Giờ bạn biết một cái khe, một cách tử và bóng tối làm được gì. Chúng cho một dải ánh sáng hẹp. Ở Chương 5, đầu dò dời sang bên cạnh chùm sáng và tìm thứ ánh sáng do chính mẫu phát ra. Chương 6 cần ánh sáng hẹp hơn mức mà bất cứ cái khe nào làm được. Còn Chương 7 làm một điều nghe như điên rồ: nó bỏ cái khe đi, cho mọi màu vào cùng một lúc, rồi sau đó tách chúng ra bằng một phép tính.
