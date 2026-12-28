---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/11-crystals-filters-and-dryers/exercises.md
source_hash: b293fd79
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Hãy bắt đầu mỗi bài bằng một trong hai câu hỏi: "vải hay bánh lọc?" hoặc "không khí hay bên trong?". Ở đây, nước có độ nhớt $1{,}0\times10^{-3}$ Pa s, và đường có 1590 kg/m³. Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:scd-size-from-seeds {level=1 kind=computation}
Một nồi nấu làm ra 1000 kg tinh thể. Các mầm rộng 0,10 mm, và không có hạt mới nào ra đời.

- *(a)* Mầm chiếm 2 phần trăm khối lượng cuối. Tinh thể rộng đến bao nhiêu?
- *(b)* Khách hàng đòi 0,60 mm. Bạn cân bao nhiêu kilôgam mầm?
- *(c)* Có người lỡ tay cho vào gấp tám lần chừng ấy. Bề ngang nào sẽ ra?
:::

::: exercise exr:scd-three-times-the-juice {level=1 kind=computation}
Một bộ lọc làm việc với độ chênh áp suất không đổi, và tấm vải gần như không đáng kể. 10 L đầu chảy qua trong 20 phút.

- *(a)* Tính từ lúc đầu, khi nào thì 20 L đã qua, và khi nào thì 30 L đã qua?
- *(b)* Trong 30 L ấy, 10 L *cuối* mất bao lâu?
- *(c)* Năm phút đầu có bao nhiêu chất lỏng chảy qua?
:::

::: figure fig:scd-problem-towels {fig=t2-11-problem-towels width=0.9}
Cho @exr:scd-read-the-bend. Nước trong một mẻ vải trên dây phơi. Các con số là bịa ra.
:::

::: exercise exr:scd-read-the-bend {level=1 kind=data views=true}
Một mẻ vải có khối lượng khô 10 kg. Bảng và @fig:scd-problem-towels cho lượng nước trong vải, khi gió thổi đều.

| Thời gian, h | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nước, kg | 8,00 | 6,50 | 5,00 | 3,50 | 2,32 | 1,60 | 1,17 | 0,75 | 0,59 | 0,51 |

- *Đường cong:* chỗ uốn ở đâu, tính theo giờ và theo lượng nước $X_\mathrm{c}$? $X^*$ vào khoảng bao nhiêu?
- *Kí hiệu:* trước chỗ uốn, tốc độ là bao nhiêu kilôgam mỗi giờ? Từ giờ thứ 6 đến giờ thứ 8 thì là bao nhiêu?
- *Các hạt:* vẽ một đoạn sợi vải cùng với nước của nó, lúc 1 h và lúc 8 h. Nước nằm ở đâu?
:::

::: exercise exr:scd-wood-in-the-year {level=1 kind=data}
Hãy dùng @fig:scd-water-that-stays. Ở độ ẩm tương đối 30, 50, 65, 80 và 90 phần trăm, gỗ giữ lượng nước bằng 6,2; 9,2; 12,0; 16,0 và 20,5 phần trăm khối lượng khô của nó [@wikipediaemc2026].

- *(a)* Một cái bàn có 12 kg gỗ khô. Mùa đông nó đứng trong căn phòng có sưởi với 30 phần trăm, mùa hè thì trong căn phòng ẩm với 80 phần trăm. Nó nhận thêm bao nhiêu nước?
- *(b)* Một người thợ mộc cần những tấm ván không nở và không co trong các căn phòng có 50 phần trăm. Người ấy phải để ván khô đến lượng nước nào?
- *(c)* Muối ăn để hở trong căn phòng ẩm. Chuyện gì xảy ra với nó, và vì sao cái bàn không bị như thế?
:::

::: exercise exr:scd-hundred-kilograms {level=1 kind=computation}
Phải lấy 100 kg nước ra khỏi một chất rắn ướt. Hãy tính nhiệt theo megajun và theo kilôoát giờ cho các cách sau. Dùng các con số của chương này.

- *(a)* máy sấy của @ex:scd-heat-account
- *(b)* vẫn máy sấy ấy, nhưng dùng lại không khí, 3,3 MJ cho mỗi kilôgam
- *(c)* năm nồi thành một hàng, nếu nước có thể đến đó
- *(d)* Một máy ép ở 5 bar cần bao nhiêu công cho việc này?
:::

## Hai ý cùng một lúc

::: exercise exr:scd-spoon-of-sugar {level=2 kind=estimation}
Trên một thìa cà phê đường có bao nhiêu tinh thể? Lấy 4 g và coi tinh thể là hình lập phương. Hãy đoán bề ngang bằng thước, hoặc nhìn trên bao đường. Nếu bề ngang bạn đoán nhỏ hơn thật một phần tư thì câu trả lời thay đổi bao nhiêu?
:::

::: exercise exr:scd-thin-cakes {level=2 kind=derivation}
Bộ lọc nhỏ của @ex:scd-two-constants cần $t = aV^2 + bV$, với $a = 198$ s/L² và $b = 43$ s/L. Bạn cần 2 L. Bạn có thể lọc hết trong một lần, hoặc chia thành $n$ lần bằng nhau, và lần nào cũng kết thúc bằng một lần rửa mất 120 s.

- *(a)* Chứng minh rằng tổng thời gian là $aV^2/n + bV + n\,t_\mathrm{c}$, trong đó $t_\mathrm{c}$ là thời gian của một lần rửa.
- *(b)* Tính nó cho $n$ = 1, 2, 3 và 4. Cách nào tốt nhất?
- *(c)* Trong ba số hạng, số hạng nào không quan tâm đến $n$, và vì sao?
:::

::: exercise exr:scd-cracked-cake {level=2 kind=context}
Một bánh lọc giữ 10 L nước muối trong các lối đi của nó. Bạn rửa nó bằng nước sạch. Trong một bánh lọc tốt, 10 L đầu đẩy nước muối ra như một cái nút. Nhưng bánh lọc này có những vết nứt như trong @fig:scd-channels-in-a-cake, và ba phần tư nước rửa chảy qua đó mà không chạm vào gì.

- *(a)* Bạn rót 10 L. Bao nhiêu nước muối đã ra?
- *(b)* Bạn phải rót bao nhiêu thì cả cái nút mới ra hết?
- *(c)* Có người dừng bộ lọc, khuấy bánh lọc trong 10 L nước sạch rồi lọc lại. Nếu bánh lọc lại giữ 10 L thì còn bao nhiêu phần muối? Hãy so với câu (a), và nói khi nào thì bạn làm cách này.
:::

::: exercise exr:scd-a-wetter-day {level=2 kind=computation}
2 kg vải bông khô phơi trên dây, có 3 m² mặt ướt. Vải bắt đầu với $X_0 = 0{,}60$, và được cất vào tủ khi $X = 0{,}15$. Chỗ uốn ở $X_\mathrm{c} = 0{,}25$. Mọi con số đều bịa ra, nhưng giống với hai ngày thật ở 20 °C.

| | Độ ẩm tương đối | $w_0$, kg/(m² h) | $X^*$ |
| --- | ---: | ---: | ---: |
| ngày khô | 50 % | 0,100 | 0,06 |
| ngày ẩm | 80 % | 0,040 | 0,12 |

- *(a)* Tính cả hai thời gian bằng @thm:scd-drying-time.
- *(b)* Trong phần thời gian dài thêm, bao nhiêu là do $w_0$ nhỏ hơn, và bao nhiêu là do $X^*$ lớn hơn? Hãy tính lại ngày ẩm với $X^* = 0{,}06$.
- *(c)* Một người khó tính đòi $X = 0{,}10$. Vào ngày ẩm, bạn nói gì với người ấy?
:::

::: figure fig:scd-problem-two-curves {fig=t2-11-problem-two-curves width=1}
Cho @exr:scd-wind-or-patience. Hai chất rắn, mỗi chất có một tấm mỏng và một tấm dày. Các con số là bịa ra.
:::

::: exercise exr:scd-wind-or-patience {level=2 kind=data views=true}
*Trở lực nào?* Trong @fig:scd-problem-two-curves, mỗi chất rắn được sấy hai lần, một lần là tấm 1 cm và một lần là tấm 2 cm, trong cùng một thứ không khí. Các đường cong cho phần nước vẫn còn lại.

- *Đường cong:* với mỗi chất rắn, hãy đọc xem khi nào một nửa nước đã đi, trong tấm mỏng và trong tấm dày. Hai thời gian ấy gấp nhau bao nhiêu lần?
- *Kí hiệu:* trong hai tỉ số ấy, cái nào thuộc về $m_\mathrm{s}/(A w_0)$, và cái nào thuộc về $L^2/2D$?
- *Các hạt:* với mỗi chất rắn, vẽ nước bên trong một tấm khi một nửa đã đi.
- Bạn có một cái quạt mạnh hơn và một con dao sắc hơn. Bạn dùng cái nào cho K, và cái nào cho M?
:::

::: exercise exr:scd-press-first {level=2 kind=computation}
Một nhà máy nhận 100 kg sợi khô cùng với 150 kg nước. Phải đưa nó xuống $X = 0{,}05$. Máy sấy cần 4,29 MJ cho mỗi kilôgam nước.

- *(a)* Nếu làm tất cả trong máy sấy thì cần bao nhiêu nhiệt?
- *(b)* Trước hết, một máy ép đưa nó xuống $X = 0{,}60$. Bây giờ cần bao nhiêu nhiệt?
- *(c)* Máy ép làm việc với 5 bar. Hãy ước lượng công của nó, và so với phần nhiệt mà nó tiết kiệm được.
- *(d)* Vì sao không ai ép xuống tận $X = 0{,}05$?
:::

::: exercise exr:scd-a-cake-that-packs {level=2 kind=data}
*Làm cho nó gãy.* Hai huyền phù đi qua cùng một bộ lọc, lần nào cũng 10 L. Tấm vải gần như không đáng kể. Các con số là bịa ra.

| Độ chênh áp suất, kPa | 50 | 100 | 200 | 400 |
| --- | ---: | ---: | ---: | ---: |
| huyền phù F, thời gian, phút | 40 | 20 | 10 | 5,0 |
| huyền phù G, thời gian, phút | 40 | 35 | 30 | 26 |

- *(a)* Huyền phù nào theo đúng @eq:scd-filtration với $r_\mathrm{c}$ không đổi?
- *(b)* Với huyền phù kia, trở lực tỉ lệ với $\Delta p^{\,n}$. Hãy tìm $n$.
- *(c)* Nếu $n = 1$ thì người mua một cái bơm mạnh hơn được gì?
- *(d)* Hãy nêu hai điều giúp được huyền phù G nhiều hơn là áp suất.
:::

## Cho một buổi tối dài

::: exercise exr:scd-how-to-cool {level=3 kind=derivation}
Những mầm có bề ngang $L_\mathrm{s}$ lớn đến bề ngang $L_\mathrm{f}$ trong thời gian $t_\mathrm{f}$. Chúng phải lớn với một tốc độ *không đổi* suốt thời gian ấy, và không có hạt mới nào ra đời.

- *(a)* Chứng minh rằng sau phần thời gian $\tau = t/t_\mathrm{f}$, dung dịch phải nhả ra phần
$$ \frac{L^3 - L_\mathrm{s}^3}{L_\mathrm{f}^3 - L_\mathrm{s}^3} , \qquad L = L_\mathrm{s} + \tau\,(L_\mathrm{f} - L_\mathrm{s}) , $$
của toàn bộ chất rắn.
- *(b)* Tính phần ấy cho những mầm 0,1 mm lớn đến 0,5 mm, ở một phần tư, một nửa và ba phần tư thời gian.
- *(c)* Độ tan giảm theo một đường thẳng với nhiệt độ, và nồi đi từ 70 xuống 30 °C. Ở ba thời điểm ấy, nhiệt độ là bao nhiêu? Hãy vẽ phác.
- *(d)* So với @ex:scd-cooling, nơi khối lượng mầm được coi như không có. Trong hai cách, cách nào bắt đầu nhanh hơn?
:::

::: exercise exr:scd-when-to-stop {level=3 kind=derivation}
Một bộ lọc cần $t = aV^2 + bV$ cho thể tích $V$, rồi cần một lần rửa mất $t_\mathrm{c}$. Bạn cho nó chạy suốt ngày. Mỗi lần lọc nên dừng khi nào?

- *(a)* Viết thể tích thu được trong mỗi giờ, tính cả lúc rửa. Chứng minh rằng nó lớn nhất khi $aV^2 = t_\mathrm{c}$.
- *(b)* Nói quy tắc ấy bằng lời, cho một người chỉ có cái đồng hồ. Còn $b$ đã đi đâu?
- *(c)* Lấy $a = 198$ s/L², $b = 43$ s/L và $t_\mathrm{c} = 600$ s. Thể tích tốt nhất là bao nhiêu, và mỗi giờ được bao nhiêu lít?
- *(d)* Nếu dừng ở một nửa hoặc ở gấp đôi thể tích tốt nhất thì bạn mất bao nhiêu?
:::

::: exercise exr:scd-half-lives-of-a-towel {level=3 kind=derivation}
Trong mô hình của @thm:scd-drying-time, phần sau của một lần sấy là một hàm mũ. Vậy nó có một thời gian giảm một nửa.

- *(a)* Chứng minh rằng phần nước vượt quá $X^*$ giảm một nửa trong thời gian $t_{1/2} = \ln 2\; m_\mathrm{s}(X_\mathrm{c} - X^*)/(A\,w_0)$.
- *(b)* Tính thời gian ấy cho cái khay của @ex:scd-dryer. Từ 0,15 xuống 0,05 thì cần bao nhiêu lần như thế?
- *(c)* Thử mô hình trên bảng của @exr:scd-read-the-bend. Lấy $X^* = 0{,}05$, và vẽ logarit của phần nước vượt quá mức ấy theo thời gian. Bạn thấy gì trước 3 h, và gì sau đó?
- *(d)* Nếu bạn lấy nhầm $X^* = 0{,}055$ thì đồ thị trông ra sao?
:::

::: exercise exr:scd-air-used-again {level=3 kind=computation}
Trong @fig:scd-problem-air-again, không khí mới 20 °C với $Y = 0{,}0073$ gặp không khí đã dùng. Hỗn hợp được đun lên 80 °C và đi qua chất rắn ướt. Nó ra đi với 45 °C và $Y = 0{,}040$. Một phần quay lại đi thêm vòng nữa.

- *(a)* Vẽ một cái hộp quanh cả máy. Máy cần bao nhiêu kilôgam không khí mới cho 1 kg nước?
- *(b)* Năng lượng của không khí ẩm, tính từ 0 °C và nước lỏng, là $h = 1{,}006\,t + Y(2501 + 1{,}86\,t)$, theo kJ cho mỗi kilôgam không khí khô, với $t$ theo °C. Chất rắn ướt mang nước của nó vào ở 20 °C, tức là 84 kJ/kg. Bộ phận đun cấp bao nhiêu nhiệt cho 1 kg nước?
- *(c)* Nếu không khí mới chiếm 45 phần trăm hỗn hợp thì không khí gặp chất rắn với $Y$ bằng bao nhiêu?
- *(d)* Chất rắn là gỗ, và phải xuống đến 10 phần trăm. Không khí ở lối ra có độ ẩm tương đối 64 phần trăm. Hãy nhìn @fig:scd-water-that-stays để có câu trả lời thô: gỗ *đã xong* nên nằm ở lối ra của không khí, hay ở lối vào?
:::

::: figure fig:scd-problem-air-again {fig=t2-11-problem-air-again width=1}
Cho @exr:scd-air-used-again. Đường đi của không khí, với các con số của đề bài.
:::

::: exercise exr:scd-ten-minutes {level=3 kind=context}
*Điều này có đúng được không?* Một trang bán hàng rao một cái máy sấy: "Sấy khô quần áo của bạn trong mười phút, nhẹ nhàng, ở 20 °C. Cắm vào ổ điện nào cũng được." Một mẻ giữ 2 kg nước.

- *(a)* Làm bay hơi 2 kg ở 20 °C thì cần bao nhiêu nhiệt, với 2,45 MJ cho mỗi kilôgam? Trong mười phút, đó là công suất bao nhiêu?
- *(b)* Một ổ điện trong nhà cho khoảng 2 đến 3,5 kW. Nếu không mất gì khác thì mẻ ấy cần ít nhất bao lâu?
- *(c)* Giả sử nhiệt đến từ không khí trong phòng chứ không từ ổ điện. Không khí 20 °C và 50 phần trăm nhận được khoảng 2,5 g nước cho mỗi kilôgam trước khi đầy. Trong mười phút phải có bao nhiêu mét khối đi qua? Không khí có 1,2 kg/m³.
- *(d)* Hãy viết hai câu cho người bán. Hãy nói bạn cần thấy gì thì mới tin.
:::
