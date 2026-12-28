---
title: Bài tập
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/exercises.md
source_hash: 22fa5819
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Mọi bài đều làm trên giấy với bút chì. Số liệu không ghi nguồn là của một mô hình.

## Những bước đầu tiên

::: exercise exr:clm-plates-by-hand {level=1 kind=computation}
**Số đĩa của một pic.** Một pic ra ở 6,40 phút và rộng 0,080 phút ở nửa chiều cao. Cột dài 150 mm.

- *(a)* Pic này cho thấy bao nhiêu đĩa?
- *(b)* Nó rộng bao nhiêu ở chân, nếu nó có hình đường cong phân bố chuẩn?
- *(c)* Một đĩa dài bao nhiêu? So nó với một sợi tóc dày 0,07 mm.
:::

::: exercise exr:clm-two-guests {level=1 kind=computation}
**Chất nào đã nghỉ?** Trên một cột, $t_0$ là 1,20 phút. Hai chất ra ở 1,80 và 4,80 phút.

- *(a)* Mỗi chất đã nghỉ mất bao nhiêu phần thời gian của nó?
- *(b)* Cứ mỗi phút trôi thì mỗi chất bị giữ bao lâu?
- *(c)* Có người cho bơm chạy nhanh gấp đôi. Bạn dự đoán cái gợn và hai pic ở đâu?
:::

::: exercise exr:clm-can-it-fly {level=1 kind=context views=true}
**Hai vị khách trong căn phòng nóng.** Đường ăn và chất tạo mùi chuối được nhỏ vào lối vào nóng của một cột cho chất khí.

- *(a)* Vẽ điều xảy ra với mỗi chất theo ba cách nhìn: mắt sẽ thấy gì ở lối vào, sáu phân tử của mỗi chất làm gì, và sắc kí đồ cho thấy gì.
- *(b)* Có người chạy hỗn hợp này và viết: "Mẫu không có đường." Bạn nói gì?
- *(c)* Chọn khí hay lỏng cho từng chất: chất tạo mùi táo, muối ăn, caffeine, benzoic acid. Dùng @fig:clm-who-can-fly, và nêu một lí do cho mỗi chất.
:::

::: exercise exr:clm-late-and-wide {level=1 kind=computation views=true}
**Muộn và rộng.** Hai chất ra ở 3,0 và 9,0 phút từ một ống dài 150 mm. Cả hai có số đĩa 14 400, có lượng bằng nhau và được đầu dò đáp ứng như nhau.

- *(a)* Mỗi pic rộng bao nhiêu ở chân?
- *(b)* So sánh hai chiều cao.
- *(c)* Vẽ hai dải *bên trong* ống, mỗi dải vào lúc chỗ giữa của nó tới cuối ống. Hãy vẽ theo ba cách nhìn của @fig:clm-three-views. Mỗi dải dài bao nhiêu milimét? Bạn có ngạc nhiên không?
:::

## Hai ý cùng lúc

::: exercise exr:clm-lemon-pair {level=2 kind=data}
**Hai pic của vỏ chanh.** Mùi thơm của một vỏ chanh đã đi qua một cột sắc kí khí dài 30 m. @fig:clm-lemon cho thấy hai láng giềng trong lượt chạy ấy.

::: figure fig:clm-lemon {fig=a3-09-problem-lemon-pair width=1}
Hai láng giềng từ mùi thơm của vỏ chanh, theo một mô hình. Hình ghi bề rộng của chúng ở nửa chiều cao.
:::

- *(a)* Tính độ phân giải của cặp này. Các bề rộng trong hình không phải là bề rộng dùng trong @eq:clm-gap.
- *(b)* Pic thứ nhất cho thấy bao nhiêu đĩa?
- *(c)* Bạn muốn có độ phân giải 1,5 bằng một ống dài hơn cùng loại. Nó phải dài bao nhiêu, và khi đó pic thứ hai ra lúc nào?
- *(d)* Bạn sẽ thử điều gì rẻ hơn trước?
:::

::: exercise exr:clm-shoulder {level=2 kind=estimation}
**Nếu không có nó.** Pic trong @fig:clm-shoulder không phải là một ngọn đồi chuẩn.

::: figure fig:clm-shoulder {fig=a3-09-problem-shoulder width=1}
Một pic ở 5,0 phút, theo một mô hình. Sườn bên phải của nó có gì đó không ổn.
:::

- *(a)* Nếu chỉ có một chất thì pic trông thế nào? Dùng sườn bên trái để vẽ.
- *(b)* Ở đây có một chất thứ hai đang trốn. Từ hình, ước lượng đỉnh của nó nằm ở đâu và nó cao bao nhiêu so với chất thứ nhất.
- *(c)* Sườn bên phải cũng có thể là đuôi của một chất duy nhất. Hãy nêu một thí nghiệm phân định được, và nói mỗi câu trả lời trông thế nào.
- *(d)* Chương trình coi cả ngọn đồi là một chất. Lượng của chất thứ nhất bị tính dư bao nhiêu phần trăm?
:::

::: exercise exr:clm-three-offers {level=2 kind=context}
**Bạn sẽ trả tiền cho cái gì?** Một phòng thí nghiệm chạy 40 mẫu mỗi ngày. Một lượt chạy mất 8 phút ở 100 bar, và bơm đạt được đến 300 bar. Hai pic có độ phân giải 0,9, mà cần 1,5. Có ba lời chào hàng trên bàn.

*Phương án A* là một ống dài hơn với cùng chất nhồi. *Phương án B* là một ống dài như cũ với các hạt nhỏ bằng một nửa. Nhà sản xuất hứa số đĩa gấp đôi. *Phương án C* là một chất nhồi khác. Có thể nó dời pic thứ hai từ 0,30 đến 0,50 phút sau pic thứ nhất. Phải có người thử nó trong một tuần.

- *(a)* Phương án A cần gì về thời gian, về áp suất và về số giờ mỗi ngày?
- *(b)* Phương án B đem lại gì? Bơm có làm nổi không?
- *(c)* Phương án C cho độ phân giải bao nhiêu, nếu nó thành công và các bề rộng giữ nguyên?
- *(d)* Bạn sẽ trả tiền cho cái gì, và sẽ hỏi điều gì trước?
:::

::: exercise exr:clm-every-day-earlier {level=2 kind=data}
**Cái hộp nào?** Sáng nào phòng thí nghiệm cũng chạy cùng một dung dịch đã biết. Cái gợn của $t_0$ ngày nào cũng ra ở 1,50 phút.

| Ngày | 1 | 2 | 3 | 4 | 5 |
| ------------------ | ------ | ------ | ------ | ------ | ------ |
| Thời gian của pic (phút) | 6,42 | 6,31 | 6,18 | 6,07 | 5,95 |

- *(a)* Với mỗi ngày, tính thời gian bị giữ ứng với mỗi phút trôi. Bạn thấy gì?
- *(b)* Một máy đo có năm cái hộp: nguồn, mẫu, bộ chọn, đầu dò và con số. Một người bạn nghi cái bơm. Con số nào gỡ tội cho nó?
- *(c)* Bạn tìm trong cái hộp nào, và ở đó có thể đã xảy ra chuyện gì?
- *(d)* Chương trình gọi một pic là "caffeine" khi nó ra ở 6,42 ± 0,10 phút. Ngày 2 nó sẽ báo gì, và vì sao điều đó nguy hiểm?
:::

::: exercise exr:clm-two-teas {level=2 kind=data}
**Trà đen và trà xanh.** Trong nghiên cứu ở @ex:clm-tea-in-a-cup, trà được ngâm hai phút trong nước 80 °C [@ayakdas2025]. Bảng ghi trung bình của nhiều loại trà cùng sai số chuẩn của nó, tính bằng miligam caffeine trong 200 mL.

| Trà | Số loại trà | Caffeine | Sai số chuẩn |
| ------------ | ------------ | ------------ | ------------ |
| đen | 41 | 14,0 | 1,0 |
| xanh | 12 | 11,0 | 2,1 |
| trắng | 5 | 5,8 | 0,7 |

- *(a)* Trà đen và trà xanh khác nhau bao nhiêu sai số chuẩn? Còn trà đen và trà trắng?
- *(b)* Từ các con số này, bạn được phép viết gì về trà đen và trà xanh?
- *(c)* Các tác giả dùng một phép kiểm định riêng và gọi cả ba khác biệt là có ý nghĩa thống kê. Bạn muốn hỏi họ điều gì?
- *(d)* Một đầu dò tốt hơn nhìn thấy được lượng caffeine nhỏ hơn mười lần. Con số nào ở đây tốt lên nhờ thế?
:::

::: exercise exr:clm-news {level=2 kind=context}
**Đã tìm thấy một pic.** Một tờ báo viết: "Báo động! Các nhà hoá học tìm thấy pic của một phẩm màu bị cấm trong nước chanh. Máy chính xác đến bốn chữ số."

- *(a)* Máy đã thấy gì, và không thấy gì?
- *(b)* Hãy hỏi các nhà hoá học ba câu trước khi bạn tin dòng tít ấy.
- *(c)* Câu nói về bốn chữ số cho bạn biết điều gì, và nó im lặng về sai số nào?
- *(d)* Viết một dòng tít và một câu mà bạn dám kí tên.
:::

## Bài khó hơn

::: exercise exr:clm-flanks {level=3 kind=derivation}
**Hai sườn gặp đáy ở đâu.** Một ngọn đồi có dạng $y = h\,\mathrm{e}^{-x^2/2\sigma^2}$.

- *(a)* Sườn dốc nhất ở $x$ nào? Ở đó ngọn đồi cao bằng bao nhiêu phần của $h$?
- *(b)* Vẽ đường thẳng tiếp xúc với sườn tại điểm ấy. Nó gặp đáy ở đâu?
- *(c)* Từ đó chứng tỏ rằng bề rộng ở chân là $w = 4\sigma$.
- *(d)* Bao nhiêu phần diện tích nằm ngoài bề rộng này? Vậy sao không ai nói rằng pic kết thúc ở đó?
:::

::: exercise exr:clm-bad-second-tube {level=3 kind=derivation}
**Cái ống thứ hai.** Bạn nối hai ống liền nhau. Một chất cần các thời gian $t_1$ và $t_2$ để đi qua chúng, với độ phân tán $\sigma_1$ và $\sigma_2$.

- *(a)* Chứng tỏ rằng số đĩa của cả bộ là $N = (t_1 + t_2)^2/(\sigma_1^2 + \sigma_2^2)$.
- *(b)* Chứng tỏ rằng hai ống giống nhau có số đĩa gấp đôi một ống.
- *(c)* Ống thứ nhất có 10 000 đĩa, còn ống thứ hai đã cũ và có 1000. Cả hai giữ chất ấy lâu như nhau. Cả bộ có bao nhiêu đĩa?
- *(d)* Ống thứ hai ít nhất phải tốt đến đâu để cả cặp không kém ống thứ nhất đứng một mình?
:::

::: exercise exr:clm-how-many-stops {level=3 kind=estimation}
**Một phân tử ngồi xuống bao nhiêu lần?** Một chất ra ở 6,0 phút từ một ống dài 150 mm, và $t_0$ là 1,5 phút. Số đĩa là 10 000. Giả sử các lần dừng là nguyên nhân duy nhất làm pic rộng ra. Nếu một phân tử dừng $n$ lần, mỗi lần trung bình dài $\tau$, và cả số lần lẫn độ dài đều do ngẫu nhiên, thì tổng thời gian nghỉ của nó có độ phân tán $\sqrt{2n}\,\tau$.

- *(a)* Một phân tử nghỉ tất cả bao lâu? Hãy viết điều đó theo $n$ và $\tau$.
- *(b)* Tìm $n$.
- *(c)* Trung bình một lần dừng dài bao lâu, và giữa hai lần dừng phân tử trôi được bao xa?
- *(d)* Đi lang thang và nhiều đường đi cũng làm pic rộng ra. Vậy $n$ của bạn quá lớn hay quá nhỏ?
:::

::: exercise exr:clm-two-base-lines {level=3 kind=data}
**Nó kết thúc ở đâu?** Một pic có đuôi cho các số đọc sau, cứ 0,1 phút một số (@fig:clm-tail vẽ một pic loại này).

| Thời gian (phút) | 5,0 | 5,1 | 5,2 | 5,3 | 5,4 | 5,5 | 5,6 | 5,7 | 5,8 | 5,9 | 6,0 | 6,1 | 6,2 |
| ------ | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Tín hiệu | 10 | 12 | 40 | 110 | 160 | 130 | 84 | 52 | 33 | 22 | 16 | 13 | 12 |

- *(a)* Tính diện tích phía trên một đường nền thẳng nối số đọc đầu tiên với số đọc cuối cùng.
- *(b)* Tính diện tích phía trên một đường nền nối số đọc đầu tiên với số đọc ở 5,9 phút, và dừng ở đó.
- *(c)* Hai kết quả khác nhau bao nhiêu phần trăm? So điều này với độ phân tán 0,5 phần trăm giữa hai lần bơm mẫu.
- *(d)* Một dung dịch chuẩn có cái đuôi y như thế và lượng gấp đôi được xử lí theo cùng một cách. Sai số ở câu (c) ra sao trong kết quả, và với điều kiện nào?
:::

::: exercise exr:clm-hidden-tenth {level=3 kind=estimation}
**Một phần mười trong bóng của pic lớn.** Cạnh một pic lớn có một pic nhỏ chỉ cao bằng một phần mười. Cả hai rộng như nhau.

- *(a)* Cách đỉnh của mình bao xa thì ngọn đồi lớn hạ xuống còn một phần mười chiều cao? Hãy tính theo $\sigma$.
- *(b)* Vậy độ phân giải phải vào khoảng bao nhiêu thì pic nhỏ mới có đỉnh riêng? So với hai ngọn đồi bằng nhau, vốn hiện ra hai đỉnh ngay khi $R_\mathrm{s}$ lớn hơn 0,5.
- *(c)* Tại đỉnh của pic nhỏ, ngọn đồi lớn cộng thêm bao nhiêu phần của chiều cao pic nhỏ, khi $R_\mathrm{s} = 0{,}8$ và khi bằng 1,2?
- *(d)* Một cột cho $R_\mathrm{s} = 0{,}7$ với một cặp như thế. Hãy nêu hai cách để vẫn tìm ra pic nhỏ.
:::
