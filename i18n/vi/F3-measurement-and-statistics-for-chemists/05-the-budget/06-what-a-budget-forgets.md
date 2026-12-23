---
title: Điều bảng thành phần bỏ quên
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/06-what-a-budget-forgets.md
source_hash: 6c33ff65
translator: agent:vi-2026-12
reviewed_by: ""
---

Bảng thành phần là một danh sách, và có người đã viết ra nó. Nó chứa những điều chưa chắc mà người ấy nghĩ đến. Còn những điều khác thì sao?

Bạn không thể viết ra một điều mà bạn chưa nghĩ tới. Nhưng bạn có thể phát hiện rằng đang thiếu một dòng. Trước hết hãy xem một trường hợp mà việc đó mất hai mươi năm.

## Hai phần nghìn {#sec:bud-millikan}

Năm 1913 Robert Millikan công bố giá trị của ông cho điện tích của electron. Bạn đã biết những giọt dầu ấy từ Tập P1 (@sec:nuc-size-of-the-charge). Bảng của ông có 58 giọt, và chúng khớp nhau tốt đến mức độ phân tán chỉ để lại một độ không đảm bảo bằng một phần 3000.

Ông không tin con số ấy lấy một giây. Ông viết rằng "sẽ là sai lầm nếu suy ra" điện tích được biết chính xác đến thế, vì có bốn yếu tố đi vào mọi giọt như nhau [@millikan1913, p. 140]. Ông gọi tên chúng (@fig:bud-millikan-drop) và cho mỗi yếu tố một giới hạn:

- không khí cản giọt dầu mạnh đến đâu, tức độ nhớt của không khí: nhiều nhất 0,1 phần trăm;
- khoảng cách giữa hai bản, 16,00 mm, đúng đến 0,01 mm: dưới 0,1 phần trăm một chút;
- vôn kế: dưới 0,1 phần trăm một chút;
- khoảng cách giữa hai vạch ngắm trong kính ngắm: nhiều nhất 0,1 phần trăm.

::: figure fig:bud-millikan-drop {fig=f3-05-millikan-drop width=0.9}
Bốn điều chưa chắc nằm ở đâu. Một giọt dầu rơi qua không khí giữa hai bản, rồi một điện áp kéo nó lên lại. Người quan sát đo thời gian giọt đi từ vạch ngắm này đến vạch ngắm kia. Cả 58 giọt đều đi qua cùng không khí, giữa cùng hai bản. Hình không theo tỉ lệ.
:::

Rồi ông lấy căn bậc hai của tổng các bình phương, như ta đã làm. Bốn dòng 0,1 cho $\sqrt{4} \times 0{,}1 = 0{,}2$ phần trăm. Kết quả của ông là 4,774 ± 0,009 theo đơn vị thời ấy, tức $10^{-10}$ đơn vị tĩnh điện. Đó là một bảng thành phần mẫu mực. Ông thấy rằng đo lại không giúp gì cho ông. Ông tìm những cái đẩy chung, gọi tên chúng, và cho mỗi cái một độ lớn cùng một lí do.

Ngày nay giá trị ấy là 4,803 [@codata2022]. Chỗ chênh là 0,61 phần trăm, gấp ba lần toàn bộ độ không đảm bảo của ông (@fig:bud-millikan-budget). Chuyện gì đã xảy ra?

::: figure fig:bud-millikan-budget {fig=f3-05-millikan-budget width=0.95}
Bảng thành phần năm 1913 và điều nó bỏ lỡ. (a) Bốn dòng, tổng của chúng và chỗ chênh so với giá trị ngày nay, đều tính bằng phần trăm. (b) Giá trị của Millikan với khoảng của ông, và giá trị ngày nay. Dữ liệu: [@millikan1913, p. 140], [@codata2022].
:::

## Năm con đường và một cái hố {#sec:bud-five-viscosities}

Chỗ sai nằm trong dòng đầu tiên. Millikan biết rằng độ nhớt của không khí là điểm mong manh, và ông đã cho đo nó hết sức cẩn thận. Ông tìm được năm kết quả mà ông tin, từ năm loại dụng cụ, và đưa tất cả về 23 °C [@millikan1913, pp. 113 and 114].

| Ai, năm nào | Cách đo | Độ nhớt, $10^{-5}$ Pa s |
| ------------------------- | --------------------------------- | -------- |
| Rapp, 1913 | dòng chảy qua ống hẹp | 1,8227 |
| Gilchrist, 1913 | trụ quay đều | 1,8257 |
| Hogg, 1905 | trụ dao động | 1,8227 |
| Tomlinson, 1886 | con lắc dao động | 1,8258 |
| Grindley và Gibson, 1908 | dòng chảy qua ống rộng | 1,8232 |
| **trung bình** | | **1,8240** |

Số lớn nhất chỉ cao hơn số nhỏ nhất 0,17 phần trăm. Vì thế ông viết rằng độ nhớt được biết tốt hơn một phần 1000 một chút. Là bạn thì bạn có viết khác không?

Bây giờ hãy đi ngược lại. Điện tích phụ thuộc vào độ nhớt theo luỹ thừa 3/2. Nếu toàn bộ chỗ chênh đến từ đó, độ nhớt thật phải lớn hơn với hệ số $1{,}0061^{2/3} = 1{,}0041$. Như vậy là $1{,}8314\times10^{-5}$ Pa s. Hãy tìm nó trong @fig:bud-five-viscosities. Cả năm kết quả đều nằm về một phía của nó.

::: figure fig:bud-five-viscosities {fig=f3-05-five-viscosities width=0.9}
Năm giá trị cho độ nhớt của không khí ở 23 °C, theo bảng của Millikan, cùng với giới hạn 0,1 phần trăm mà ông cho trung bình của chúng. Đường đứt nét là giá trị mà điện tích ngày nay đòi hỏi. Dữ liệu: [@millikan1913, pp. 113 and 114]; đường đứt nét là do tính ra.
:::

Đó chính là nguyên nhân. Trong những năm 1930, người ta đo điện tích theo một con đường khác, bằng tia X, tinh thể, và dòng điện tách bạc ra khỏi dung dịch. Họ được 4,802, và các giọt dầu không khớp. Sau một cuộc tìm kiếm dài, chỗ sai được tìm thấy ở độ nhớt. Giá trị mà cuối cùng Millikan đã dùng gần như dựa hoàn toàn vào công trình của một học trò của ông, người đã mắc "một sai sót thực nghiệm khá khó thấy" [@nistcharge2026]. Với độ nhớt đã sửa, các giọt dầu cho cùng điện tích như các tinh thể.

Vì sao năm con đường lại cùng dẫn đến một giá trị sai? Ngày nay không ai có thể nói chắc. Nhưng có một mối nguy mà bạn có thể cảm thấy ở chính mình. Khi một kết quả mới khớp với các kết quả cũ, bạn thôi không tìm lỗi nữa. Khi nó không khớp, bạn tìm tiếp. Bằng cách ấy, các kết quả có thể tựa vào nhau, dù không có sợi dây nào nối chúng.

## Ba phép thử {#sec:bud-three-tests}

Điều gì có thể cho thấy dòng bị thiếu sớm hơn? Có ba phép thử, và mỗi phép thử đều có một điều nó không nhìn thấy.

**Một giá trị đã biết.** Bạn làm công việc của mình trên một vật mà giá trị đã biết, rồi xem giá trị ấy có nằm trong khoảng của bạn không. Suốt chương này ta đã làm như thế. @fig:bud-known-value-inside gom bốn kết quả lại. Nếu giá trị đã biết nằm ngoài, cách hai hay ba lần $u$ của bạn, thì có một dòng bị thiếu hoặc quá nhỏ.

::: figure fig:bud-known-value-inside {fig=f3-05-known-value-inside width=0.9}
Bốn kết quả của chương này, mỗi kết quả có một độ không đảm bảo đo chuẩn về mỗi phía, cùng với giá trị trong bảng tra (đứt nét). Nước ở đầu chương, nước sau phép thử với các đồng xu, nước muối đo riêng, và nước muối so với nước. Số hiện: mô phỏng.
:::

Nhưng giá trị đã biết nằm bên trong chưa phải là một giấy chứng nhận. Một khoảng rộng vẫn bắt được nó, ngay cả khi một nửa bảng thành phần là vô nghĩa. Kết quả đầu tiên trong hình có giá trị của bảng tra nằm bên trong, thế mà cái cân vẫn lệch 1,45 phần trăm.

**Độ phân tán so với bảng thành phần.** Có những dòng thay đổi từ lần này sang lần khác, như tay. Có những dòng giữ nguyên, như các vạch. Hãy chỉ cộng bình phương của những dòng thay đổi. Đó là độ phân tán mà bảng thành phần nói trước cho các lần lặp lại của bạn. Bây giờ hãy so nó với $s$ mà bạn tìm được.

Hãy nghĩ đến một cái ca nhà bếp được đổ đầy đến vạch mười lần. Bảng thành phần nói rằng mắt đặt được mực nước đúng đến 0,9 phần trăm, và mọi dòng khác giữ nguyên. Trong @fig:bud-scatter-against-budget có ba lần chạy mô phỏng, mỗi lần mười kết quả. Ở lần thứ nhất, độ phân tán khớp và giá trị đã biết nằm bên trong. Ở lần thứ hai, mười kết quả phân tán 2,2 phần trăm. Có điều gì đó thay đổi theo từng lần đổ mà không có trong danh sách, có lẽ là nước còn bám trên thành ca. Ở lần thứ ba, độ phân tán ổn mà cả mười kết quả đều lệch 5 phần trăm. Ở đây thiếu một dòng không thay đổi, và có lặp lại bao nhiêu lần cũng không thấy được nó.

::: figure fig:bud-scatter-against-budget {fig=f3-05-scatter-against-budget width=1 interactive=scatter-against-budget}
Mười kết quả so với một bảng thành phần, tính bằng phần trăm so với giá trị đã biết (đứt nét). Thanh ngắn là độ phân tán mà bảng nói trước, thanh dài là tổng của bảng cho trung bình. (a) Mọi thứ khớp. (b) Phân tán quá nhiều. (c) Lệch quá xa. Số mô phỏng.
:::

Một giá trị $s$ *nhỏ* hơn hẳn số nói trước cũng đáng chú ý. Hoặc tay bạn khéo hơn bạn nghĩ, hoặc nó đã bắt đầu ngắm theo con số lần trước.

**Một con đường khác.** Cùng một thứ được đo bằng một cách có ít điểm chung nhất với cách đầu. Chính điều này đã bắt được các giọt dầu. Một người thứ hai với cùng dụng cụ có gần như mọi thứ chung với bạn. Một phương pháp thứ hai có ít điểm chung, và nó tốn kém nhất.

| Bạn thấy gì | Điều đó nói gì |
| ------------------------------------ | ------------------------------------------------ |
| giá trị đã biết ở trong khoảng, độ phân tán như nói trước | không có dấu hiệu thiếu dòng nào; cứ làm tiếp |
| độ phân tán lớn hơn hẳn số nói trước | thiếu một dòng thay đổi theo từng lần |
| độ phân tán ổn, giá trị đã biết ở ngoài | thiếu một dòng giữ nguyên |
| độ phân tán nhỏ hơn hẳn số nói trước | dòng của tay quá lớn, hoặc tay đang ngắm theo số trước |
| hai con đường không khớp | thiếu một dòng ở một trong hai, hoặc ở cả hai |

Còn nếu một phép thử không qua thì sao? Cách rẻ tiền là kéo dài dòng lớn nhất cho đến khi mọi thứ khớp. Khi đó bạn có một bảng thành phần hợp với kết quả của mình, và nó không còn nói lên điều gì nữa. Cách trung thực là đi tìm dòng bị thiếu. Nếu không tìm ra, hãy viết chính chỗ chênh vào bảng thành phần, như ta đã làm với thanh kim loại, và nói cho người đọc rằng bạn không biết nguyên nhân của nó.

::: check chk:what-a-budget-forgets
1. Millikan đưa ra các giới hạn 0,1 phần trăm và cộng chúng như các bình phương. Hãy coi mỗi giới hạn là một hình phẳng. Khi đó độ không đảm bảo đo chuẩn của ông là bao nhiêu, và chỗ chênh gấp mấy lần nó?
2. Mười lần đổ đầy một cái ca phân tán 0,9 phần trăm, đúng như nói trước. Điều nào sau đây vẫn có thể xảy ra: một vạch sai, một cái cân sai, một con mắt lúc nào cũng đặt quá cao?
3. Kết quả của bạn có giá trị đã biết nằm trong khoảng, còn của bạn mình thì không. Phép đo của bạn có tốt hơn không?
4. Hai phòng thí nghiệm đo cùng một mẫu nước bằng cùng một kiểu máy và cho kết quả khớp nhau. Đó là phép thử nào, và nó không nhìn thấy điều gì?
:::
