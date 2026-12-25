---
title: Bài tập
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/exercises.md
source_hash: 2aadfc06
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Hãy bắt đầu mỗi bài bằng một đường bao và hai cuốn sổ. Các con số là số tròn của chúng tôi, trừ khi bên cạnh có ghi nguồn. Với nước, hãy lấy $c_p = 4{,}18$ kJ/(kg K), còn với hơi nước thì dùng bảng ở @sec:enf-steam-table.

## Những bước đầu tiên

::: exercise exr:enf-which-terms-are-zero {level=1 kind=context}
Đường bao đi quanh từng vật. Với $\dot Q$ và với $\dot W_\mathrm{s}$, hãy nói nó lớn hơn không, nhỏ hơn không hay bằng không. Rồi nói cái hộp có ở trạng thái dừng không.

- *(a)* Một máy sấy tóc đã chạy được một phút.
- *(b)* Một lò sưởi chứa nước ấm chảy qua, lưu lượng không đổi.
- *(c)* Một tuabin dưới chân đập nước.
- *(d)* Một tủ lạnh trong bếp. Đường bao đi quanh cả tủ, kể cả mặt sau đang ấm.
- *(e)* Vòi phun ở đầu ống tưới vườn.
- *(f)* Một ấm điện trong phút đầu tiên.
:::

::: exercise exr:enf-a-bath {level=1 kind=computation}
Một bồn tắm cần 120 kg nước ở 38 °C. Vòi nóng cho nước 60 °C và vòi lạnh cho nước 12 °C.

- *(a)* Mỗi vòi cho bao nhiêu kilôgam?
- *(b)* Nước nóng được đun lên từ nước 12 °C. Việc ấy tốn bao nhiêu nhiệt, tính bằng megajun và bằng kilôoát giờ?
- *(c)* Hãy kiểm tra bằng chính bồn tắm: trong đó có bao nhiêu nhiệt, tính từ 12 °C?
- *(d)* Lượng nhiệt này đủ cho bao nhiêu phút vòi sen ở @ex:enf-shower?
:::

::: exercise exr:enf-soup-kitchen {level=1 kind=computation}
Trong một bếp ăn đông người, một cái nồi lớn có áo hơi. Nó đun 200 kg súp từ 15 lên 95 °C. Súp có $c_p = 3{,}9$ kJ/(kg K). Trong áo hơi, hơi nước khô ở 120 °C ngưng thành nước ở 120 °C.

- *(a)* Súp cần bao nhiêu nhiệt?
- *(b)* Đó là bao nhiêu kilôgam hơi nước?
- *(c)* Việc đun mất 40 phút. Như vậy là bao nhiêu kilôoát? Bằng mấy cái ấm điện?
- *(d)* Một người nấu bếp hỏi: "Sao không thổi thẳng hơi nước vào súp?" Sổ thứ nhất thay đổi điều gì, và sổ thứ hai thay đổi điều gì? Hãy tính lượng hơi nước. Ở 95 °C, nước lỏng có 398 kJ/kg.
:::

::: exercise exr:enf-through-the-valve {level=1 kind=computation}
Từ một nồi hơi có hai ống đi ra. Trong một ống là hơi nước khô ở 120 °C, trong ống kia là nước ở 120 °C. Mỗi ống có một cái van, và phía sau van là áp suất của không khí.

- *(a)* Trước và sau mỗi van, $h$ là bao nhiêu?
- *(b)* Sau van, hơi nước nóng bao nhiêu? Hãy lấy $c_p = 2{,}0$ kJ/(kg K).
- *(c)* Bao nhiêu phần nước thành hơi?
- *(d)* Có người thay cái van thứ nhất bằng một tuabin nhỏ. Số hạng nào không còn bằng không nữa, và $h_2$ lớn hơn hay nhỏ hơn trước?
:::

::: exercise exr:enf-a-river-falls {level=1 kind=computation}
Một con sông đổ qua một bậc cao 50 m. Mỗi giây có 1000 kg nước rơi xuống.

- *(a)* Nước ở chân thác ấm hơn bao nhiêu, nếu tất cả năng lượng ở lại trong nước?
- *(b)* Thác phải cao bao nhiêu thì nước mới ấm lên một kelvin?
- *(c)* Người ta đặt một tuabin thay cho cái thác. Nó cho nhiều nhất bao nhiêu kilôoát?
- *(d)* Nếu làm nguội chính con sông ấy 1 K, bạn được bao nhiêu nhiệt? Hãy so với câu (c). Ở đây chương này còn để ngỏ câu hỏi nào?
:::

## Hai ý cùng một lúc

::: exercise exr:enf-heat-from-the-drain {level=2 kind=computation}
Vòi sen của @ex:enf-shower có thêm một cái hộp thứ hai (@fig:enf-problem-heat-from-the-drain). Nước trong cống ở 35 °C. Nó chảy dọc một bên của cái vách, còn nước lạnh trên đường đến bộ đun chảy dọc bên kia, theo chiều ngược lại. Nước cống đi ra ở 20 °C. Đây là một phép tính trên giấy. Những cái hộp như thế do thợ đường ống lắp, vì nước thải và nước sạch không bao giờ được gặp nhau.

::: figure fig:enf-problem-heat-from-the-drain {fig=t1-08-problem-heat-from-the-drain width=1}
Cho @exr:enf-heat-from-the-drain. Nước lạnh đi ngang qua cống rồi mới đến bộ đun. Còn thiếu hai con số.
:::

- *(a)* Bao nhiêu kilôoát đi qua vách?
- *(b)* Nước lạnh đến bộ đun ở nhiệt độ nào?
- *(c)* Bây giờ bộ đun phải mạnh cỡ nào? Tiết kiệm được bao nhiêu phần trăm?
- *(d)* Ở mỗi đầu của vách, nhiệt độ hai bên chênh nhau bao nhiêu?
- *(e)* Bây giờ cho hai dòng chảy *cùng* chiều. Khi ấy nhiều nhất có thể tiết kiệm được bao nhiêu?
:::

::: exercise exr:enf-from-books-to-bands {level=2 kind=data views=true}
Trong một giờ, một nồi hơi nhỏ có các dòng sau.

| Dòng | kg | °C | kJ/kg |
| ------------------------- | ---: | ---: | ---: |
| nước mới, đi vào | 100 | 20 | 83,9 |
| hơi nước khô, đi ra | 90 | 100 | 2675,6 |
| nước được xả ra | ? | 100 | 419,1 |

- *(a)* Hãy làm cho sổ thứ nhất khớp. Rồi điền số megajun của mỗi dòng.
- *(b)* Bao nhiêu nhiệt phải đi vào qua vách, tính bằng megajun trong một giờ và bằng kilôoát?
- *(c)* Hãy vẽ cuốn sổ thành các dải, 1 mm cho 4 MJ. Mỗi dải trong bốn dải rộng bao nhiêu?
- *(d)* Ở mỗi ống trong ba ống, bạn *thấy* gì? Các phân tử trong mỗi ống làm gì?
- *(e)* Nồi hơi không biến tất cả nước thành hơi. Nếu làm thế thì thứ gì sẽ tích lại trong nồi? Chương nào có cuốn sổ cho việc này?
:::

::: exercise exr:enf-a-net-of-steam {level=2 kind=data}
@fig:enf-problem-steam-net vẽ hơi nước của một nhà máy nhỏ trong một giờ. Nồi hơi làm ra 1000 kg hơi nước khô ở 180 °C. 600 kg đi đến máy sấy. 400 kg đi qua một cái van, xuống một áp suất mà ở đó nước sôi ở 120 °C. Ở đấy người ta phun vào một ít nước 20 °C, vừa đủ để hơi nước khô và ở đúng 120 °C. Hơi này đun một cái nồi.

::: figure fig:enf-problem-steam-net {fig=t1-08-problem-steam-net width=1}
Cho @exr:enf-a-net-of-steam. Một dòng chưa có số. Trong máy sấy và trong nồi, tất cả hơi nước ngưng thành nước ở cùng nhiệt độ.
:::

- *(a)* Vì sao hơi nước sau cái van lại quá nóng, dù chẳng có ai đun nó?
- *(b)* Phải phun vào bao nhiêu nước?
- *(c)* Máy sấy được bao nhiêu nhiệt, và cái nồi được bao nhiêu?
- *(d)* Nước quay về nồi hơi: 600 kg ở 180 °C, và 400 kg trong số nước từ cái nồi, ở 120 °C. Phần còn lại xả ra. Nồi hơi cần bao nhiêu nhiệt?
- *(e)* Hãy kiểm tra bằng đường bao quanh cả nhà máy.
:::

::: exercise exr:enf-three-pans {level=2 kind=computation}
1000 kg nước mía của @ex:enf-evaporator đi qua ba nồi, ở 100, 80 và 60 °C. Tổng cộng 769,2 kg nước phải bay đi. Nồi thứ nhất làm bay hơi 239,7 kg.

- *(a)* Hãy viết sổ thứ hai quanh phần nước mía trong nồi thứ hai, và tìm xem nồi ấy làm bay hơi bao nhiêu.
- *(b)* Hãy làm như thế với nồi thứ ba. Rồi kiểm tra bằng sổ thứ nhất.
- *(c)* Nồi thứ nhất cần bao nhiêu hơi mới ở 120 °C?
- *(d)* Mỗi lần sang nồi sau, nước mía nguội đi 20 K. Trong số kilôgam của nồi thứ ba, bao nhiêu là nhờ nhiệt này?
- *(e)* Chúng tôi đã cho bạn con số 239,7 kg. Nếu không ai nói, bạn tìm nó bằng cách nào?
:::

::: exercise exr:enf-air-for-a-workshop {level=2 kind=data}
Một máy nén khí nuôi các dụng cụ của một xưởng. Các số đo này là bịa ra.

| Đại lượng | Số đo |
| -------------------------------- | ---: |
| điện | 7,5 kW |
| không khí | 0,020 kg/s |
| không khí đi vào | 20 °C, 1 bar |
| không khí sau bộ làm nguội | 30 °C, 8 bar |

- *(a)* Hãy đặt đường bao quanh máy nén và bộ làm nguội của nó. Trong 7,5 kW, không khí mang theo bao nhiêu? Hãy lấy $c_p = 1{,}00$ kJ/(kg K).
- *(b)* Phần còn lại ở đâu, và là bao nhiêu phần trăm?
- *(c)* Cái máy tốt nhất, không làm nguội dọc đường, cần bao nhiêu kilôoát? Hãy dùng @ex:enf-two-pumps. Đó là bao nhiêu phần trăm của 7,5 kW?
- *(d)* Một phần mười không khí mất qua những chỗ rò nhỏ, ngày cũng như đêm, suốt cả năm. Như vậy là bao nhiêu kilôoát giờ?
- *(e)* Vào mùa đông, cái xưởng có thể làm gì với đáp số của câu (b)?
:::

::: exercise exr:enf-two-kettles {level=2 kind=data}
Chương trình đứng sau @fig:enf-data-kettle được chạy thêm một lần nữa, với nửa kilôgam nước. Công suất vẫn là 2,20 kW, và lúc đầu nước ở 15 °C.

| Nước, kg | Sôi sau, s |
| ---: | ---: |
| 1,00 | 187 |
| 0,50 | 103 |

- *(a)* Vì sao thời gian thứ hai dài hơn một nửa thời gian thứ nhất?
- *(b)* Hãy vẽ hai điểm, thời gian theo lượng nước, và một đường thẳng qua chúng. Đường ấy cắt trục thời gian ở đâu? Số giây ấy có nghĩa gì?
- *(c)* Số giây ấy đáng giá bao nhiêu kilôjun?
- *(d)* Với 0,25 kg, đường của bạn cho bao nhiêu? Chương trình cho 62 s.
- *(e)* Bạn muốn pha một cốc trà, 0,25 kg. Nếu không đổ đầy cả một kilôgam vào ấm thì bạn tiết kiệm được bao nhiêu phần trăm điện?
:::

::: exercise exr:enf-from-a-curve-to-a-box {level=2 kind=data views=true}
Có người đã đo nhiệt độ ở hai bên vách trong một bộ trao đổi nhiệt dài 4 m. Các số đo là do chúng tôi bịa ra.

| Vị trí, m | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bên A, °C | 120 | 120 | 120 | 120 | 120 |
| Bên B, °C | 20 | 46 | 65 | 79 | 90 |

- *(a)* Hãy vẽ cả hai đường. Bên nào cho nhiệt?
- *(b)* Bên A cho nhiệt mà không nguội đi. Thứ gì chảy ở đó, và các phân tử của nó làm gì ở vách?
- *(c)* Ở bên B có 2,0 kg/s nước chảy. Bao nhiêu nhiệt đi qua vách?
- *(d)* Hãy vẽ cái hộp với đường bao và bốn nhãn. Mỗi giây nó cần bao nhiêu kilôgam hơi nước?
- *(e)* Ở mét nào nhiệt đi qua vách nhiều nhất? Hãy so với chênh lệch nhiệt độ ở đó.
:::

## Ba sao

::: exercise exr:enf-derive-the-balance {level=3 kind=derivation}
Với một khối vật chất kín, định luật thứ nhất nói: năng lượng của nó tăng đúng bằng nhiệt và công đi vào. Bây giờ hãy từ đó tìm ra phép cân bằng của một cái hộp ở trạng thái dừng.

- *(a)* Hãy lấy làm khối vật chất tất cả những gì ở trong hộp, *cộng với* một mẩu nhỏ có khối lượng $\Delta m$ đang đứng trước cửa vào và sắp đi vào. Năng lượng của khối ấy là bao nhiêu, nếu ở cửa vào một kilôgam có $u_1$?
- *(b)* Sau một khoảng thời gian $\Delta t$, mẩu ấy đã ở bên trong, và một mẩu bằng thế đã đi ra ở cửa ra. Năng lượng của khối đã thay đổi bao nhiêu?
- *(c)* Những phần vật chất bên cạnh đã thực hiện công nào lên khối ở cửa vào và ở cửa ra? Hãy để ý dấu.
- *(d)* Hãy cộng thêm nhiệt $\dot Q\,\Delta t$ và công của trục, rồi viết tất cả thành một dòng. $h$ hiện ra ở đâu?
- *(e)* Ở bước nào bạn đã dùng đến việc cái hộp ở trạng thái dừng?
- *(f)* Hãy thêm độ cao và tốc độ. Khi ấy cái gì đứng ở chỗ của $h$?
:::

::: exercise exr:enf-the-zero-drops-out {level=3 kind=derivation}
Mỗi con số $h$ trong bảng được thay bằng $h + a$, với cùng một $a$ cho tất cả.

- *(a)* Hãy chứng tỏ rằng với một cái hộp ở trạng thái dừng có bao nhiêu dòng cũng được, @eq:enf-flow vẫn cho $\dot Q + \dot W_\mathrm{s}$ như trước.
- *(b)* Để làm việc này, bạn cần đến phép cân bằng nào nữa?
- *(c)* Một dòng có hai chất, chẳng hạn nước mía có đường và nước. Mốc không của đường dời đi $a$, còn của nước dời đi $b$. Hãy chứng tỏ rằng đáp số vẫn giữ nguyên, nếu không có gì phản ứng.
- *(d)* Có người để sót 5 phần trăm số kilôgam đi ra trong sổ thứ nhất. $\dot Q$ thay đổi bao nhiêu khi mốc không dời từ 0 °C xuống $-273$ °C? Trong phép tính này, hãy lấy 1 kg/s nước với 4,18 kJ/(kg K).
- *(e)* Trong câu (c), điều gì xảy ra khi đường biến thành chất khác?
:::

::: exercise exr:enf-showers-of-a-town {level=3 kind=estimation}
Một thành phố có 100 000 người. Nhiều người trong số họ tắm vòi sen từ sáu đến tám giờ sáng.

- *(a)* Hãy ước lượng có bao nhiêu lần tắm, và mỗi lần kéo dài bao lâu.
- *(b)* Như vậy là bao nhiêu nhiệt, tính bằng megaoát giờ? Hãy dùng @ex:enf-shower.
- *(c)* Tính trung bình trong hai giờ thì là bao nhiêu megaoát?
- *(d)* Một tuabin gió lớn cho chừng 3 MW khi gió tốt. Các vòi sen cần bao nhiêu tuabin như thế?
- *(e)* Trong ước lượng của bạn, con số nào kém chắc chắn nhất? Bạn có thể làm gì để có con số tốt hơn?
:::

::: exercise exr:enf-can-it-be-solved {level=3 kind=data}
Hãy đếm trước khi tính. Với mỗi trường hợp, viết ra có bao nhiêu số chưa biết và bao nhiêu phương trình thật sự mới. Rồi nói: có một đáp số, biết quá ít, hay biết quá nhiều.

- *(a)* Trộn hai dòng nước, 3 kg/s ở 70 °C và 2 kg/s ở 20 °C. Cần tìm lưu lượng và nhiệt độ của hỗn hợp.
- *(b)* Một bộ trao đổi nhiệt có nước ở cả hai bên. Đã biết hai lưu lượng và hai nhiệt độ ở cửa vào. Cần tìm hai nhiệt độ ở cửa ra.
- *(c)* Một bộ trao đổi nhiệt có 2 kg/s nước nóng nguội từ 80 xuống 50 °C, và 3 kg/s nước lạnh ấm từ 10 lên 30 °C.
- *(d)* Một dòng nước đi ra từ một cái ống. Đồng hồ đo áp suất chỉ 101,4 kPa, và nhiệt kế chỉ 100 °C. Cần tìm $h$.
- *(e)* Một cái van. Đã biết áp suất và nhiệt độ của hơi nước khô trước van, và áp suất sau van. Cần tìm nhiệt độ sau van.
:::

::: exercise exr:enf-more-heat-than-electricity {level=3 kind=context}
*Có thật được không?* Chúng tôi viết hai lời quảng cáo cho cuốn sách này. Lời thứ nhất: "Lò sưởi của chúng tôi cắm vào ổ điện nào cũng chạy. Từ một kilôoát giờ, nó làm ra ba kilôoát giờ nhiệt, nhờ một loại dây mới." Lời thứ hai: "Lò sưởi của chúng tôi có một nửa đứng ngoài nhà. Với mỗi kilôoát giờ lấy từ ổ điện, bạn được ba kilôoát giờ nhiệt trong phòng."

- *(a)* Hãy vẽ một đường bao quanh lò sưởi thứ nhất. Nó có những mũi tên nào? Cuốn sổ nói gì?
- *(b)* Hãy vẽ một đường bao quanh lò sưởi thứ hai. Mũi tên nào là mới?
- *(c)* Lò thứ hai lấy 2,0 kW từ ổ điện. Bao nhiêu nhiệt phải đến từ bên ngoài?
- *(d)* Nhiệt này đến từ không khí nguội đi 5 K. Mỗi giây cần bao nhiêu kilôgam không khí, và bao nhiêu mét khối? Ở 0 °C, một mét khối có 1,29 kg.
- *(e)* Cuốn sổ có cho biết vì sao là ba chứ không phải ba mươi không?
- *(f)* Bạn gửi câu hỏi nào cho nhà sản xuất lò sưởi thứ hai?
:::

::: exercise exr:enf-the-pan-that-feeds-itself {level=3 kind=data}
*Tìm chỗ hỏng.* Một bạn đã xem @fig:enf-evaporator-widths và đưa cho bạn trang giấy này.

> Cái nồi cần 1811,7 MJ trong một giờ. Hơi nước của chính nó, 769,2 kg ở 100 °C, cho 1735,7 MJ khi ngưng thành nước. Vậy tôi dẫn hơi ấy vào áo hơi của *chính* cái nồi đó. Chỉ còn thiếu 76,0 MJ. Tôi lấy số ấy từ nước nóng và si-rô nóng đi ra, vì chúng có thừa. Vậy một khi đã chạy, cái nồi của tôi chẳng cần chút hơi mới nào.

- *(a)* Hãy kiểm tra các phép tính. Chúng có đúng không? Nước rời áo hơi với 419,1 kJ/kg, còn si-rô mang theo 57,6 MJ, như trong hình. Tất cả tính từ 0 °C.
- *(b)* Sổ có khớp không?
- *(c)* Vậy mà vì sao cái nồi vẫn đứng yên?
- *(d)* Bây giờ người ta lắp một máy nén vào ống. Nó nén hơi nước 100 °C lên 198,7 kPa và thực hiện 124 kJ công cho mỗi kilôgam, theo mô hình không ma sát. Hơi nước đi ra ở 165 °C. Hàng nào của bảng cho bạn biết rằng bây giờ nó đun sôi được nước mía?
- *(e)* Trong một giờ, cái trục cần bao nhiêu megajun? Hãy so với hơi mới của một nồi và của hai nồi. Điều này có chứng tỏ rằng máy nén rẻ hơn không?
:::
