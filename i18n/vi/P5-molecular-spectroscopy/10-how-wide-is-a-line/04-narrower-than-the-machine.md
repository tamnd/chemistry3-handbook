---
title: Hẹp hơn cả cái máy
source: content/P5-molecular-spectroscopy/10-how-wide-is-a-line/04-narrower-than-the-machine.md
source_hash: 94fbb28d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái máy nhìn qua một cửa sổ {#sec:wid-window}

Không cái máy nào thấy đúng một màu. Nó thấy một lát. Khi nó nói "đây là ánh sáng ở 6377,4 cm⁻¹", nó đã gom ánh sáng từ một đoạn nhỏ của thang ở quanh con số này, lấy nhiều từ giữa đoạn và ít hơn từ hai mép. Chúng ta gọi đoạn ấy là *cửa sổ* của nó. Rồi cái máy dời cửa sổ đi và lại gom.

Nếu cửa sổ hẹp hơn vạch rất nhiều thì mọi chuyện đều ổn. Nếu nó rộng hơn, cửa sổ chứa cả chỗ giữa tối của vạch lẫn mặt đất sáng ở hai bên. Cái máy không tách được chúng ra. Nó cộng tất cả lại, và vạch hiện ra thấp và rộng (@fig:wid-smear).

::: figure fig:wid-smear {fig=p5-10-machine-smears width=1}
Ánh sáng sau một cái ống, cửa sổ của một cái máy ở ba chỗ, và điều cái máy ghi lại. Vạch rộng 0,13 cm⁻¹ và cửa sổ rộng 0,25 cm⁻¹. Tính ra.
:::

Đây là trường hợp người ta nghĩ đến khi nói rằng một bề rộng là lỗi của máy. Lần này thì đúng là lỗi của máy. Bạn phân biệt nó với ba lí do kia bằng một phép thử: hãy nhìn một vạch mà bạn biết là phải mảnh, chẳng hạn vạch của một chất khí ở áp suất thấp. Nếu nó hiện ra rộng như các vạch khác, thì cái bạn đang nhìn là cửa sổ của mình.

::: example ex:wid-coarse-machine (Một độ cao thật bằng 1)
Một vạch rộng 0,13 cm⁻¹, và chỗ giữa của nó lấy 90 phần trăm ánh sáng. Độ hấp thụ là 1. Bạn nhìn nó với một cửa sổ 0,25 cm⁻¹. Bạn đọc được gì?

**Lời giải.** Việc này cần một phép cộng trên cửa sổ ở từng chỗ, và một chương trình nhỏ làm được. Kết quả: cái máy cho thấy độ cao 0,40 và bề rộng 0,31 cm⁻¹. Diện tích bằng 0,82 diện tích thật.

*Vậy độ cao mất 60 phần trăm, còn diện tích chỉ mất 18.* Vì sao diện tích lại mất? Vì cửa sổ trộn *ánh sáng* chứ không trộn độ hấp thụ. Ở giữa, nơi gần như mọi thứ đều đen, một phần nhỏ của mặt đất sáng lọt vào cửa sổ, và nó nặng cân hơn mức nó đáng có. Với một vạch yếu, điều này không gây hại. Nếu độ cao thật là 0,1, diện tích ra đúng đến khoảng 2 phần trăm, dù độ cao vẫn tụt còn một nửa.
:::

Phòng thí nghiệm năm 2002 cũng đã thấy điều này. Cùng một chất khí, cùng một cái ống, ba cách nhìn [@gilbert2002, page 1]:

| Cửa sổ | Cửa sổ, cm⁻¹ | Độ sâu lớn nhất, đo được | Độ sâu, chúng tôi tính |
| --- | ---: | ---: | ---: |
| một tia laser, hẹp hơn vạch rất nhiều | 0 | 18 % | 18 % |
| 0,05 nm | 0,20 | khoảng 14 % | 12 % |
| 0,1 nm | 0,41 | khoảng 9 % | 8 % |

Ai chỉ đọc hàng cuối sẽ nói rằng chất khí lấy 9 phần trăm, và sẽ sai một thừa số hai. Các con số của chính chúng tôi hơi thấp trong hai hàng dưới. Chúng tôi lấy một cửa sổ có dạng Gauss, và chúng tôi không biết hình dạng thật. Áp suất trong các ống của họ cũng chỉ được biết với độ chính xác một phần năm.

::: figure fig:wid-seen-true {fig=p5-10-seen-against-true width=1}
Độ cao mà một cái máy cho thấy, theo độ cao thật. Vạch rộng 0,13 cm⁻¹. Đường nét đứt là một cái máy hoàn hảo. Tính ra.
:::

@fig:wid-seen-true là lí do khiến đường thẳng của Beer và Lambert cong đi với một chất khí. Trong A1, bạn học định luật ấy cho các dung dịch, nơi một dải thì rộng và cái máy nào cũng đủ sắc. Một vạch của chất khí thường hẹp hơn cửa sổ. Khi ấy độ cao không lớn lên cùng nhịp với lượng chất, và một đường thẳng đi qua hai điểm đầu kể cho bạn một câu chuyện sai về điểm thứ ba.

## Đen ở giữa {#sec:wid-black-middle}

Bây giờ hãy lấy một cái máy hoàn hảo. Còn cách nào để bị lừa nữa không? Có. Hãy đặt ngày càng nhiều phân tử trên đường đi, mà không đổi bề rộng. Chỗ giữa tối dần, cho đến khi ở đó không còn ánh sáng nào. Sau đó nó không thể tối hơn được nữa (@fig:wid-black).

::: definition def:wid-saturated-line (Vạch bão hoà)
**Vạch bão hoà** là vạch mà chỗ giữa của nó lấy gần như hết ánh sáng. Khi ấy, thêm phân tử chỉ làm đổi hai bên của nó.
:::

::: figure fig:wid-black {fig=p5-10-black-in-the-middle width=1}
Ánh sáng đi qua được, với năm lượng của cùng một chất khí. Từ đường cong này sang đường cong tiếp theo, lượng khí tăng gấp ba. Tính cho một vạch có dạng Lorentz.
:::

Một vạch bão hoà có một cái đáy phẳng và đen, nếu cái máy đủ sắc. Với một cái máy cùn, bạn không thấy cái đáy. Bạn thấy một ngọn đồi hiền lành, không cao lắm, và không có gì trong đó cảnh báo bạn. Đó là trường hợp tệ nhất của chương, và bạn sẽ gặp nó trong bài thực hành với dữ liệu.

Còn *phần ánh sáng bị thiếu*, cộng lại trên cả vạch, thì sao? Khi vạch còn yếu, số phân tử gấp đôi lấy lượng ánh sáng gấp đôi. Một khi chỗ giữa đã đen, các phân tử mới chỉ còn tìm được ánh sáng ở hai bên. Với một vạch dạng Lorentz, khi ấy phần ánh sáng bị thiếu tăng theo căn bậc hai: số phân tử gấp bốn, ánh sáng gấp đôi. Với một vạch dạng Gauss, nó gần như dừng lại, vì dạng này không có cánh (@fig:wid-growth).

::: figure fig:wid-growth {fig=p5-10-area-grows-slower width=1}
Lượng ánh sáng mà một vạch lấy, cộng lại trên cả vạch, theo lượng khí. Cả hai thang đều là thang logarit. Hai vạch có cùng bề rộng và khác hình dạng. Tính ra.
:::

Các nhà thiên văn gọi đó là *đường cong tăng trưởng*. Họ cần nó, vì ánh sáng của một ngôi sao đi qua một quãng khí rất dài, và không ai làm cho quãng ấy ngắn đi được.

Trong một phòng thí nghiệm có một lối ra tốt hơn: *hãy lấy một vạch yếu hơn*. Carbon monoxide có nhiều vạch như thế. Vạch ở 6377,4 cm⁻¹ thuộc về bước nhảy từ trạng thái dao động thấp nhất lên trạng thái dao động thứ ba, mà Chương 2 gọi là gần như bị cấm. Tính cho một phân tử, nó lấy ít ánh sáng hơn 23 000 lần so với vạch song sinh của nó trong bậc đầu tiên [@exomolco]. Trên quãng 80 cm của phép đo, vạch song sinh sẽ đen, và không ai đọc được một bề rộng hay một lượng khí từ nó. Vạch yếu cho thấy 18 phần trăm. Một vạch bị cấm không phải lúc nào cũng là một vạch dở.

## Con số nào thì an toàn? {#sec:wid-which-number}

Có bốn con số đọc được từ một vạch: vị trí, độ cao, bề rộng và diện tích. Bạn tin được con số nào?

::: remark rem:wid-what-survives (Cái gì đứng vững)
Vị trí của một vạch đứng vững trước gần như mọi thứ. Diện tích của một vạch *yếu* đếm được các phân tử, với máy sắc cũng như với máy cùn, trong khí tinh khiết cũng như trong hỗn hợp. Độ cao chỉ đếm được chúng khi cả bề rộng lẫn cửa sổ đều không đổi. Trong một vạch bão hoà, không con số đơn giản nào còn đếm được chúng.
:::

Vị trí chỉ đứng vững *gần như* thôi, vì các cuộc gặp cũng đẩy một vạch sang bên một chút. Với vạch ở đầu chương, độ dời này là 2 pm ở 133 kPa, bằng một phần hai mươi bề rộng của nó [@swann2002].

::: check chk:wid-which-number-is-safe
@fig:wid-check-safe có sáu trường hợp. Trong mỗi trường hợp, có người muốn biết trên đường đi có bao nhiêu phân tử. Hãy đánh dấu đúng ở chỗ con số ấy dùng được, và dấu gạch chéo ở chỗ không dùng được.
:::

::: figure fig:wid-check-safe {fig=p5-10-check-which-number-is-safe width=1}
Ba loại vạch, và hai con số đọc được từ mỗi loại.
:::

## Lí do nào thắng? {#sec:wid-which-wins}

Bây giờ bạn có bốn lí do. Bạn đang thấy lí do nào? Trước hết hãy hỏi hai câu: vạch đứng cao bao nhiêu trên thang, và áp suất cao bao nhiêu? @fig:wid-map có câu trả lời cho một phân tử nhỏ trong một căn phòng ấm.

::: figure fig:wid-map {fig=p5-10-which-reason-wins width=1}
Bản đồ của các lí do. Càng sang phải, vạch đứng càng cao trên thang, và càng lên trên, áp suất càng lớn. Tính cho carbon monoxide ở nhiệt độ phòng, lấy mức tăng đo được của một vạch làm mức tăng của mọi vạch. Cửa sổ là một ví dụ, rộng 0,1 cm⁻¹.
:::

Bên dưới đường xiên, các phân tử bay mà không bị làm phiền, và chuyển động thắng. Bên trên nó, đám đông thắng. Dưới đường nằm ngang, vạch của chất khí hẹp hơn một cửa sổ 0,1 cm⁻¹, và cái bạn thấy là cái máy của mình. Thời gian sống của trạng thái không có mặt ở đâu trên bản đồ này, vì với các phân tử ở trạng thái electron thấp nhất, nó không bao giờ thắng. Nó thắng khi một trạng thái chấm dứt vội vàng: khi phân tử vỡ ra, hoặc khi electron đã được nâng lên tìm thấy một lối xuống nhanh. Đó là những vạch rộng của các Chương 8, 9 và 11.

Còn trong một chất lỏng? Ở đó một phân tử bị xô suốt, và mỗi khu lân cận lại hơi khác nhau, nên mỗi phân tử có một vị trí hơi khác trên thang. Điều đó làm một vạch rộng khoảng mười cm⁻¹, và che lấp hẳn chuyển động quay. Vì vậy các phổ hồng ngoại của A2 có dải mà không có chiếc lược nào.

::: figure fig:wid-widths {fig=p5-10-widths-of-this-book width=1}
Mười hai vạch và bề rộng của chúng, từ mảnh nhất đến rộng nhất. Chữ ở bên phải gọi tên lí do thắng. Các bề rộng được tính ra, trừ một bề rộng có ghi là đo được.
:::
