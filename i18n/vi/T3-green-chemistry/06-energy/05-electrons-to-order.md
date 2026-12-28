---
title: Electron theo đơn đặt hàng
source: content/T3-green-chemistry/06-energy/05-electrons-to-order.md
source_hash: 262c3bbf
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều phản ứng cần electron. Hai trăm năm nay, các nhà hoá học mua chúng theo bao. Bột kim loại cho electron của mình đi rồi thành một muối, và muối ấy là chất thải. Ổ cắm cũng bán electron. Nó bán không kèm bao.

## Một tác nhân không có bạn đi cùng {#sec:nrj-no-partner}

::: figure fig:nrj-electron-without-a-partner {fig=t3-06-electron-without-a-partner width=1}
Hai cách đưa hai electron cho một phân tử 150 g/mol. Ở trên: kẽm mang chúng đến và ra đi thành zinc chloride. Ở dưới: một sợi dây mang chúng đến. Mỗi ô vuông là 100 g, cho một kilôgam sản phẩm.
:::

Hãy đếm. Một sản phẩm 150 g/mol cần hai electron cho mỗi phân tử. Một nguyên tử kẽm có hai electron để cho, và nó ra đi thành zinc chloride, 136 g/mol. Cho một kilôgam sản phẩm, đó là $136/150 = 0{,}91$ kg muối, và nhiều hơn nữa nếu lấy dư kẽm (@fig:nrj-electron-without-a-partner). Sợi dây mang đến chính những electron ấy, và cái đống thì trống không.

Nhưng một sợi dây có hai đầu. Nếu electron đi vào ở một điện cực thì những electron khác phải đi ra ở điện cực kia (@def:cor-electrolysis). Ở đó phải có thứ gì cho chúng đi. Đó có thể là nước, và nước thành oxygen. Đó có thể là phản ứng mà người khác đang cần, và ấy là trường hợp tốt nhất. Hoặc đó là một mẩu kim loại rẻ tiền tan ra, và khi ấy muối quay lại, qua cánh cửa kia. Vậy với mỗi bài báo về một phản ứng dùng dòng điện, hãy hỏi: *chuyện gì xảy ra ở điện cực kia?*

## Điện áp là cái giá {#sec:nrj-voltage}

Một mol electron luôn là 96 485 C (@eq:cor-faraday). Số electron đã viết trong phương trình, và không ai mặc cả được. Cái bạn mặc cả được là điện áp, vì năng lượng là điện tích nhân với điện áp. Với $z$ electron cho mỗi phân tử, điện áp $U$ của cả bình điện phân, và phần $\eta$ của các electron vào được sản phẩm:
$$ W = \frac{z\,F\,U}{\eta\,M} . $$ {#eq:nrj-current}

::: example ex:nrj-current (Hai electron ở hai vôn)
*Câu hỏi.* Phản ứng cần hai electron cho mỗi phân tử. Bình điện phân chạy ở 2 V, và 90 phần trăm electron làm đúng việc. Một kilôgam tốn bao nhiêu điện, ở 150 g/mol?

*Cho một mol.* $2\times 96\,485\ \mathrm{C}\times 2\ \mathrm{V} = 386$ kJ. Chia cho 0,90: 0,43 MJ.

*Cho một kilôgam.* 6,67 mol tốn 2,86 MJ, tức 0,79 kWh.

*Nhìn lại.* Chừng ấy ít hơn một lượt máy sấy. Electron thì rẻ. Chính kilôgam ấy, ở 10 phần trăm trong nước, tốn 23,3 MJ nhiệt để sấy, gấp tám lần.
:::

::: figure fig:nrj-voltage-is-the-price {fig=t3-06-voltage-is-the-price width=1}
Năng lượng cho một mol sản phẩm theo điện áp của bình điện phân, với một, hai và bốn electron, nếu không electron nào bị mất. Dấu chấm là bình điện phân của @ex:nrj-current trước khi chia cho 0,90.
:::

Các đường của @fig:nrj-voltage-is-the-price bắt đầu từ số 0, nhưng không bình điện phân nào như thế. Chính phản ứng đã đòi một điện áp tối thiểu (@sec:cor-least). Thêm vào đó là các [[overpotential>|quá thế]] và điện trở của chất lỏng. Một dung dịch loãng không có muối thì dẫn điện kém. Vì thế người ta hoà vào đó một muối không tham gia phản ứng, và về sau phải có người lấy muối ấy ra. Bạn thấy đấy: cái đống trống không chỉ vẽ cho electron chứ không cho thứ gì khác.

## Một kim loại từng đắt như bạc {#sec:nrj-metal}

Có một sản phẩm từ lâu đã làm bằng electron đặt hàng, vì không bao tác nhân nào đủ sức.

::: figure fig:nrj-history-current-makes-metal {fig=t3-06-history-current-makes-metal width=1}
Nhôm, trước và sau dòng điện. Giá năm 1884 [@nps2026], năm 1886 với ba con người của nó, và giá năm 2024 [@usgs2025].
:::

Năm 1884, một ounce nhôm giá 1,10 đô la, bằng một ounce bạc [@nps2026]. Tháng 2 năm 1886, Charles Martin Hall ở Ohio lấy được kim loại từ một muối nóng chảy bằng dòng điện. Chị gái ông, Julia, đã tốt nghiệp cùng trường đại học với ông. Bà theo sát công việc, và về sau là một trong những người làm chứng cho bằng sáng chế [@wikipediajuliahall2026]. Phần của bà lớn đến đâu thì các nhà sử học vẫn còn bàn. Hai tháng sau Hall, Paul Héroult làm được đúng điều đó ở Pháp [@nps2026]. Cả hai ông đều sinh năm 1863 [@wikipediahall2026; @wikipediaheroult2026].

Năm 2024, một kilôgam giá chưa đến 3 đô la [@usgs2025]. Cái khan hiếm khi xưa không phải là kim loại mà là electron. Tập P2 có bình điện phân ấy và hoá đơn của nó: ba electron cho mỗi nguyên tử, chừng 4,6 V, và 14,4 kWh cho một kilôgam [@doe2007] (@sec:cor-aluminium-bill). Đó là gấp mười tám lần 0,79 kWh trong ví dụ của chúng ta. Vì sao? Hãy trở lại @eq:nrj-current. Điện áp hơn gấp đôi một chút, thêm một electron, và $M$ chỉ là 27 chứ không phải 150. Nguyên tử nhẹ là một sản phẩm đắt.

Đây là mặt kia của cái đống trống không. Một nhà máy luyện nhôm không để lại muối của một kim loại khử. Nhưng nó đứng ở nơi điện rẻ, và điện ấy làm từ gì thì quyết định phần lớn những gì có thể nói về nó.

## Lưới điện nào? {#sec:nrj-which-grid}

Hãy lấy năm kilôoát giờ. Đó là 18 MJ, một ngày chạy của một thứ nho nhỏ trong phòng thí nghiệm. Chừng ấy là bao nhiêu carbon dioxide?

::: example ex:nrj-five-kilowatt-hours (Năm kilôoát giờ ở ba nơi)
*Câu hỏi.* 5 kWh nghĩa là bao nhiêu carbon dioxide ở vùng bắc bang New York, ở Vương quốc Anh và ở Puerto Rico?

*Hệ số.* Tính tại các nhà máy điện, cho năm 2023, bằng kilôgam cho một kilôoát giờ: 0,110 và 0,702 cho hai vùng của Hoa Kỳ [@egrid2023], và 0,177 cho Vương quốc Anh [@ukfactors2025]. Cả ba đều tính carbon dioxide cùng một ít methane và nitrous oxide, dưới dạng CO₂e.

*Nhân.* 0,55 kg; 0,89 kg và 3,5 kg.

*Nhìn lại.* Thí nghiệm giống hệt nhau và đồng hồ chỉ cùng một số. Con số lớn nhất gấp hơn sáu lần con số nhỏ nhất.
:::

::: figure fig:nrj-three-grids {fig=t3-06-three-grids width=1}
Cùng năm kilôoát giờ ấy trên ba lưới điện, tính từ các bảng công khai của năm 2023 [@egrid2023; @ukfactors2025].
:::

Các lưới điện khác nhau ở thứ chúng đốt, và ở chỗ bao nhiêu phần dòng điện của chúng không cần đến lửa. Vậy "5 kWh" chưa phải là một câu trả lời trọn vẹn. Đó mới là một nửa, và nửa kia là tên của lưới điện. Cũng hãy nhớ đường ranh giới nằm ở đâu: các hệ số này dừng ở ống khói. Trong Chương 10, hệ số của nước Anh tăng từ 0,177 lên 0,245 khi tính cả các phần mất và quãng đường của nhiên liệu (@sec:lca-kilowatt-hour).

Còn dòng điện so với máy sấy thì sao? 0,79 kWh của @ex:nrj-current nghĩa là từ 0,09 đến 0,56 kg. 23,3 MJ của việc sấy đến từ một lò hơi đốt khí có hiệu suất 85 phần trăm. Đốt khí cho 0,183 kg với mỗi kilôoát giờ [@ukfactors2025], nên việc sấy nghĩa là 1,4 kg. Ngay cả trên lưới điện tệ nhất trong ba lưới, nước vẫn là thanh dài hơn.

## Giờ nào? {#sec:nrj-which-hour}

Một nơi cũng không phải là một con số. Đơn vị vận hành lưới điện ở đảo Anh đưa ra một ước tính cho mỗi nửa giờ [@carbonintensity2026].

::: figure fig:nrj-a-day-of-a-grid {fig=t3-06-a-day-of-a-grid width=1}
Carbon dioxide cho một kilôoát giờ ở đảo Anh ngày 17 tháng 11 năm 2025, theo từng nửa giờ. Ước tính của đơn vị vận hành lưới điện [@carbonintensity2026]. Chúng tôi chọn ngày có dao động lớn nhất của tháng đó.
:::

Vào bốn giờ sáng của ngày thứ Hai ấy là 48 g, và vào bảy giờ rưỡi tối là 215 g (@fig:nrj-a-day-of-a-grid). Cùng năm kilôoát giờ ấy nghĩa là 0,24 kg hoặc 1,1 kg. Giờ giấc đáng kể ngang với việc chọn giữa hai nước.

Chúng tôi chọn ngày ấy vì dao động của nó lớn nhất trong tháng. Ngày 7 tháng 11, cả ngày nằm giữa 169 và 222 g, và chẳng có gì để chọn. Hãy xem ngày của chính bạn trước khi lên kế hoạch.

Cái gì chờ được? Máy sấy chạy một giờ thì có thể chạy ban đêm. Việc khuấy hai ngày thì không, vì nó lấy hết mọi giờ, giờ tốt lẫn giờ xấu. Đây là thêm một cái giá của các phản ứng chậm.

Và bây giờ là một nỗi nghi ngờ mà bạn nên giữ. Tất cả các con số này là *trung bình* trên mọi thứ đang nuôi lưới điện lúc đó. Nếu bạn bật thêm một cái máy, gió không thổi mạnh hơn vì bạn. Một nhà máy điện nào đó còn tăng được sẽ tăng lên. Nhà máy nào? Bảng không nói. Số trung bình thì đúng cho câu "phần của tôi là bao nhiêu?" Còn với câu "tôi làm thay đổi điều gì?" thì cần một con số khác, và nó khó có hơn. Trong sách này chúng tôi dùng số trung bình, và chúng tôi nói rõ như vậy.

::: figure fig:nrj-check-when-to-run {fig=t3-06-check-when-to-run width=1}
Cho câu hỏi 3. Một ngày của lưới điện do chúng tôi đặt ra, và ba vạch, mỗi vạch đánh dấu bốn giờ.
:::

::: check chk:electrons-to-order
1. Một electron cho mỗi phân tử, 3 V, không electron nào bị mất, 100 g/mol. Bao nhiêu kilôoát giờ cho một kilôgam?
2. Một bài báo thay bột kim loại bằng dòng điện. Nó cho thấy một điện cực và không nhắc đến điện cực kia. Chất thải nào có thể đang trốn ở đó?
3. Một nhà máy cần 5 kWh trong bốn giờ liền nhau. Bạn chọn vạch nào trong @fig:nrj-check-when-to-run? Bạn muốn biết gì trước khi gọi khoảng chênh ấy là tiết kiệm?
:::
