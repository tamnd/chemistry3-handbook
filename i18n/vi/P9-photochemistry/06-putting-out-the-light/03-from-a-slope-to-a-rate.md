---
title: Từ độ dốc đến tốc độ
source: content/P9-photochemistry/06-putting-out-the-light/03-from-a-slope-to-a-rate.md
source_hash: f9e708ba
translator: agent:vi-2026-12
reviewed_by: ""
---

Chloride dập tắt quinine với 100 L/mol. Helium chặn acetone ở 302 nm với 142 L/mol. Có phải helium là kẻ trộm giỏi hơn không?

Bạn không thể nói như vậy. Độ dốc trộn lẫn hai thứ.

## Thường xuyên đến đâu, và trong bao lâu {#sec:qch-how-often}

Theo @law:qch-stern-volmer, độ dốc là $K_\mathrm{SV} = k_\mathrm{q}\tau_0$. Thừa số thứ nhất cho biết đối tác tìm thấy và lấy trộm của một phân tử nhanh đến đâu. Thừa số thứ hai cho biết phân tử đứng đó với cái ví để ngỏ trong bao lâu.

::: figure fig:qch-product {fig=p9-06-slope-is-a-product width=1}
Ba cặp tự nghĩ ra có cùng độ dốc 100 L/mol. Ở cặp thứ nhất, phân tử sống lâu và đối tác thì chậm. Ở cặp cuối, phân tử chỉ sống 1 ns, và đối tác sẽ phải nhanh hơn mức mà một chất lỏng cho phép. Trong mỗi cột, một hệ số mười thêm vào thanh một đoạn dài như nhau.
:::

Một phân tử sống lâu gấp mười lần thì mất bấy nhiêu ánh sáng cho một đối tác chậm hơn mười lần. Sự phát sáng như nhau trong cả ba trường hợp, còn hoá học thì không. Vậy chỉ riêng độ dốc nói rất ít về đối tác. *Hãy đo cả thời gian sống, rồi chia.*

$$ k_\mathrm{q} = \frac{K_\mathrm{SV}}{\tau_0} $$ {#eq:qch-rate-from-slope}

Với acetone trong helium, chúng tôi dừng ở đây. Kho dữ liệu mà chúng tôi đã mở không có thời gian sống của phân tử kích thích. Vậy ta có độ dốc mà không có tốc độ, và chúng tôi nói ra như thế.

::: example ex:qch-salt-and-quinine (Bao nhiêu cuộc gặp có kết quả?)
*Câu hỏi.* Một đường thẳng cho quinine trong nước với chloride có độ dốc 100 L/mol. Thời gian sống khi không có muối là 19,3 ns. $k_\mathrm{q}$ lớn bao nhiêu? Bao nhiêu cuộc gặp kết thúc bằng một vụ trộm?

*Đoán trước đã.* Trong nước, hai phân tử nhỏ gặp nhau với khoảng $7 \times 10^{9}$ L/(mol s) (@ex:cro-limit-in-water). Không va chạm nào có thể nhanh hơn thế. Vậy câu trả lời phải nằm dưới mức này.

*Tính.* Theo @eq:qch-rate-from-slope,

$$ k_\mathrm{q} = \frac{100\ \mathrm{L/mol}}{\qty{19.3}{} \times 10^{-9}\ \mathrm{s}} = \qty{5.2}{} \times 10^{9}\ \mathrm{L/(mol\,s)} . $$

Giới hạn từ @eq:cro-limit là $7{,}4 \times 10^{9}$ L/(mol s). Tỉ số là $5{,}2/7{,}4 = 0{,}70$.

*Nhìn lại.* Nếu bạn tin công thức từng chữ một, thì bảy trong mười cuộc gặp chấm dứt sự phát sáng. Chloride là một kẻ trộm giỏi. Mười lần thì nó trượt ba lần.
:::

Nhưng ta có nên tin công thức từng chữ một không? Công thức ấy dành cho hai quả cầu trung hoà có kích thước bằng nhau. Trong acid mạnh, quinine mang hai điện tích dương (@fig:glw-quinine), còn chloride mang một điện tích âm. Chúng hút nhau, nên chúng gặp nhau thường xuyên hơn hai đối tác trung hoà. Với các ion chạm nhau ở 0,5 nm, @law:cro-charge-factor cho hệ số 1,9 khi mỗi bên có một điện tích và 3,0 khi hai điện tích gặp một điện tích. Khi đó giới hạn là $1{,}4 \times 10^{10}$ hoặc $2{,}2 \times 10^{10}$, và phần các cuộc gặp có kết quả giảm xuống 0,37 hoặc 0,23. Acid còn chứa cả những ion khác, và chúng làm lực hút yếu đi. Vậy câu trả lời trung thực là một khoảng. *Từ một phần tư đến bảy phần mười số cuộc gặp có kết quả, và đối tác này gần với mức tốt nhất mà một chất lỏng cho phép.*

## Chuyến đi của một đối tác {#sec:qch-the-walk}

Làm sao một ion tìm được một phân tử trong 19 ns? Nghe như thể chẳng có chút thời gian nào. Ta hãy xem nó đi được bao xa.

::: example ex:qch-how-far-in-19-ns (Bao xa trong 19 nanô giây?)
*Câu hỏi.* Một ion nhỏ trong nước có hệ số khuếch tán khoảng $D = 2 \times 10^{-9}\ \mathrm{m^2/s}$. (Chúng tôi chọn một số tròn gần với số của oxygen.) Trong một thời gian sống của quinine, nó đi được bao xa? Và ở 10 mmol/L thì các ion cách nhau bao xa?

*Tính.* Một chuyến đi ngẫu nhiên thường kết thúc cách chỗ xuất phát $\sqrt{6Dt}$:

$$ \sqrt{6 \times (2 \times 10^{-9}\ \mathrm{m^2/s})(\qty{19.3}{} \times 10^{-9}\ \mathrm{s})} = \qty{1.5}{} \times 10^{-8}\ \mathrm{m} = 15\ \mathrm{nm} . $$

Ở 10 mmol/L, một mét khối có 10 mol, tức là $6{,}0 \times 10^{24}$ ion. Mỗi ion có riêng một khối lập phương $1{,}66 \times 10^{-25}\ \mathrm{m^3}$, với cạnh 5,5 nm.

*Nhìn lại.* Trong một thời gian sống, một ion đi xa gấp khoảng ba lần khoảng cách đến ion kế bên. Vậy một cuộc gặp không phải là may mắn. Đó là điều ta nên dự đoán, khoảng một lần trong một thời gian sống.
:::

::: figure fig:qch-walk {fig=p9-06-partner-on-its-way width=1}
Một chuyến đi ngẫu nhiên mô phỏng của một đối tác trong 19,3 ns, với $D = 2 \times 10^{-9}\ \mathrm{m^2/s}$. Vòng tròn nét đứt có bán kính 15 nm. Các ô vuông trung bình cách nhau 5,5 nm, như ở 10 mmol/L. Đây là hình phẳng của một chuyến đi trong không gian.
:::

Một đối tác phải đến kịp lúc. Vì thế một đời sống ngắn là một sự che chở. Lấy một chất màu nhỏ sống 2,6 ns, lâu bằng protein màu lục của @ex:jab-two-proteins. Một đối tác ở giới hạn của nước, với 10 mmol/L, sẽ có $K_\mathrm{SV} = 7{,}4 \times 10^{9} \times 2{,}6 \times 10^{-9} = 19$ L/mol, và nó sẽ chỉ lấy đi 16 phần trăm ánh sáng. Một phân tử phát sáng trong một micrô giây sẽ mất 99 phần trăm cho chính đối tác ấy. *Ánh sáng sống lâu thì dễ bị lấy trộm.*

Đây không chỉ là một phép tính trên giấy. Pyrene trong toluene phát sáng trong 332 ns khi trong chất lỏng không có không khí. Khi cho không khí vào, hiệu suất của nó giảm còn một phần mười bảy [@li2025pyrene]. Những họ hàng của pyrene sống 20 đến 40 ns thì chỉ mất một nửa hoặc hai phần ba trong cùng không khí ấy. Bạn không nhìn thấy oxygen trong một chất lỏng. Nhưng sự phát sáng thì thấy.

## Giới hạn làm cảnh sát {#sec:qch-the-limit}

Bây giờ hãy đặt vài tốc độ lên một trục.

::: figure fig:qch-limit {fig=p9-06-under-the-speed-limit width=1}
Các hằng số tốc độ của sự dập tắt, trong đó mỗi bước là một hệ số mười. Thanh ngang là khoảng thường gặp theo một hãng làm máy đo [@tonet2024]. Các chấm là chloride với quinine trong nước [@gutow2005] và oxygen với pyrene trong toluene [@li2025pyrene]. Các đường nét đứt là giới hạn của @eq:cro-limit cho nước và hexane ở 25 °C, do tính ra.
:::

Phần lớn các đối tác giỏi đứng giữa $10^{9}$ và $10^{10}$ L/(mol s). Oxygen với pyrene đứng ở $3 \times 10^{10}$. Mức này cao hơn đường của hexane, chất lỏng loãng nhất trong hình. Có phải là một sai sót không? Không. Công thức ngắn dành cho những quả cầu có kích thước bằng nhau, mà bên cạnh pyrene thì oxygen là một phân tử nhỏ và nhanh (@sec:cro-real).

Nhưng cao hơn giới hạn mười lần lại là chuyện khác. Không kẻ bơi nào đến nhanh như thế. Nếu độ dốc và thời gian sống của bạn cho $10^{12}$ L/(mol s), thì một trong ba điều đã xảy ra. Một con số hoặc một đơn vị bị sai. Hoặc đối tác không cần bơi đến phân tử, vì nó làm việc từ xa. (Chương sau có những đối tác như vậy.) Hoặc đối tác *đã ở sẵn đó khi ánh sáng đến*.

Trường hợp cuối là thường gặp nhất, và nó có một mục riêng.

::: check chk:qch-faster-than-allowed
@fig:qch-check-faster cho thấy các đường thẳng của hai chất màu tự nghĩ ra trong nước ở 25 °C. Chất màu A có thời gian sống 20 ns, chất màu B có 2 ns.

1. Tính $k_\mathrm{q}$ cho cả hai.
2. Con số nào trong hai con số không thể đến từ các va chạm? Vì sao?
3. Hai cốc có cùng một đối tác. Vậy có phải đối tác là kẻ trộm giỏi hơn với chất màu có đường thẳng dốc hơn không?
:::

::: figure fig:qch-check-faster {fig=p9-06-check-faster-than-allowed width=0.9}
Cho @chk:qch-faster-than-allowed. Các điểm là tự nghĩ ra.
:::
