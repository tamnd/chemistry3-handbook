---
title: Bài tập
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/exercises.md
source_hash: 226439f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao đòi một ý của chương. Hai sao đòi bạn nối hai ý với nhau, hoặc đọc kĩ một đồ thị. Bốn bài ba sao đi xa hơn phần chữ của chương, và mỗi bài có một gợi ý trong phần lời giải. Trước khi tính, hãy viết ra câu trả lời sẽ nghiêng về phía nào: ấm hơn hay lạnh hơn, nhiều hơn hay ít hơn. Đoán sai thì bạn biết phải nhìn vào đâu.

Lấy 4,18 J/(g K) cho nước và $R = \qty{8.314}{J/(mol.K)}$.

## Những bước đầu tiên

::: exercise exr:zer-three-waters {level=1 kind=computation}
Ba phần nước ở trong một hộp xốp, có vách kim loại mỏng ở giữa: 100 g ở 10 °C, 150 g ở 40 °C và 250 g ở 60 °C.

1. Chúng dừng ở đâu?
2. Có người cho hai phần đầu tiếp xúc với nhau trước, chờ, rồi mới thêm phần thứ ba. Trước khi phần thứ ba đến, hai phần đầu ở đâu, và cả ba dừng ở đâu?
3. Hãy nói trong một câu vì sao thứ tự không quan trọng. Bạn cần từ nào của chương này?
:::

::: exercise exr:zer-six-in-a-kitchen {level=1 kind=context}
Với mỗi đại lượng, hãy nói nó là quảng tính, cường tính hay không thuộc loại nào. Hãy nói bạn đã dùng phép thử nào.

1. nhiệt độ của nồi súp
2. năng lượng mà nồi súp cho đi khi nguội xuống 20 °C
3. giá của một kilôgam gạo
4. diện tích bề mặt của một cục bột nhào
5. lượng muối trong một cốc nước
6. nồng độ muối trong cốc
:::

::: exercise exr:zer-bulb-in-three-views {level=1 kind=computation views=true}
Một bình kín 5,0 L chứa 0,20 mol nitơ. Một học sinh ghi lại áp suất trong bốn bể:

| $T$, K | 250 | 300 | 350 | 400 |
| --- | --- | --- | --- | --- |
| $p$, bar | 0,83 | 1,00 | 1,16 | 1,33 |

1. Vẽ $p$ theo $T$, cả hai trục đều bắt đầu từ số không. Đường của bạn gặp các trục ở đâu?
2. Vẽ hai chiếc hộp, mỗi hộp mười phân tử, một hộp cho 250 K và một hộp cho 400 K. Trong hai hộp của bạn, cái gì khác nhau, và cái gì phải giống nhau?
3. Học sinh ấy đã đo ra công thức nào? Độ dốc là đại lượng nào?
:::

::: exercise exr:zer-two-atoms {level=1 kind=computation}
Chất khí trong @ex:zer-two-ways-one-state gồm các nguyên tử riêng lẻ. Hãy lấy 1 mol một chất khí có phân tử gồm hai nguyên tử, với $U = \frac{5}{2}nRT$, và cùng hai trạng thái ấy: 10 L và 300 K, 20 L và 360 K.

1. Tìm $\Delta U$, $w$ và $q$ cho đường "nóng lên trước".
2. Làm như thế cho đường "nở ra trước".
3. Những con số nào của bạn giống như trong ví dụ, và vì sao?
:::

::: exercise exr:zer-two-small-steps {level=1 kind=derivation}
Hãy thử cả hai bước nhỏ bằng quy tắc ở @sec:zer-three-tests. Hai chiều là $p$ và $V$.

1. $V\,\mathrm{d}p$
2. $p\,\mathrm{d}V + V\,\mathrm{d}p$

Một trong hai có một hàm đứng sau. Đó là hàm nào, và nó thay đổi bao nhiêu trên hai đường của @ex:zer-two-ways-one-state?
:::

::: exercise exr:zer-body-in-a-room {level=1 kind=data}
Một nồi súp đặt trong phòng. Sau 0, 10 và 20 phút, nó ở 80; 56 và 41,6 °C (@fig:zer-problem-body-in-a-room). Trong những khoảng thời gian bằng nhau, chênh lệch với căn phòng giảm đi theo cùng một thừa số.

1. Tìm nhiệt độ của căn phòng từ ba số chỉ ấy. Gọi nó là $t$ và viết hai tỉ số.
2. Sau 30 phút, nồi súp sẽ ở bao nhiêu độ?
3. Sau bao lâu thì nó cách nhiệt độ phòng không quá 0,1 °C? Theo bạn, chiếc thìa phải nằm trên bàn bao lâu thì ta mới được dùng định luật thứ không?
:::

::: figure fig:zer-problem-body-in-a-room {fig=p3-01-problem-body-in-a-room width=0.78}
Dùng cho @exr:zer-body-in-a-room. Có ba số chỉ mà không có nhiệt độ phòng. Các con số là tự đặt ra.
:::

## Hai ý cùng một lúc

::: exercise exr:zer-thermometer-disturbs {level=2 kind=estimation}
Một nhiệt kế nhà bếp có que đo bằng thép nặng 30 g nhúng vào trà. Que ở 20 °C, trà ở 80 °C. Thép cần 0,45 J/(g K).

1. Cuối cùng nó chỉ nhiệt độ bao nhiêu trong 5 g, trong 50 g và trong 500 g trà (@fig:zer-problem-three-baths)? Bỏ qua chiếc chén và căn phòng.
2. Trong ba số chỉ ấy, bạn sẽ gọi số nào là "nhiệt độ của trà"?
3. Làm sao dùng chính nhiệt kế ấy trong 50 g trà mà sai số nhỏ hơn nhiều? Hãy tìm một cách không cần dụng cụ mới.
:::

::: figure fig:zer-problem-three-baths {fig=p3-01-problem-three-baths width=0.96}
Dùng cho @exr:zer-thermometer-disturbs. Một nhiệt kế và ba phần trà.
:::

::: exercise exr:zer-one-nitrogen-bulb {level=2 kind=data}
Hãy dùng hàng của nitơ trong bảng ở @sec:zer-bulb.

1. Tỉ số thay đổi bao nhiêu cho mỗi 0,01 mol/L? Cả ba lần có như nhau không?
2. Viết tỉ số dưới dạng $a + b\rho$, với các con số.
3. Bình của bạn có 0,025 mol/L, và trong một bể, tỉ số là 1,36652. Đó có phải là bể của bảng không? Nếu không, nó ấm hơn hay lạnh hơn?
:::

::: exercise exr:zer-map-of-a-gas {level=2 kind=computation views=true}
@fig:zer-problem-map-of-a-gas cho thấy một chuyến đi vòng của 1 mol khí lí tưởng, với $p$ theo $V$. Nó có ba bước: từ A đến B, từ B đến C và từ C trở về A.

1. Tìm $T$ ở A, B và C.
2. Vẽ lại chuyến đi ấy với $T$ theo $V$. Ở đó, những bước nào là đoạn thẳng?
3. Phác chiếc xi lanh có pít tông ở A, B và C, mỗi hình có sáu phân tử. Vẽ cho mỗi phân tử một mũi tên chỉ tốc độ của nó.
4. Ở bước nào không có công? Ở bước nào $\Delta U = 0$?
:::

::: figure fig:zer-problem-map-of-a-gas {fig=p3-01-problem-map-of-a-gas width=0.78}
Dùng cho @exr:zer-map-of-a-gas. Bước từ C đến A diễn ra chậm, trong một bể giữ nhiệt độ.
:::

::: exercise exr:zer-sauna-and-pot {level=2 kind=context}
Người lớn khoẻ mạnh ngồi mười phút trong phòng xông hơi khô có không khí ở 90 °C, và không khí ấy không làm bỏng da họ. Nước ở 90 °C làm bỏng da ngay lập tức. Cả hai có cùng nhiệt độ. (Không ai thử chuyện này. Mọi việc chỉ làm trên giấy.)

1. Hệ số chạm của nước ở 90 °C là 1650, còn của không khí lặng ở 90 °C là 5,5, cả hai theo đơn vị của @eq:zer-touch. (Chúng tôi tính ra chúng từ độ dẫn nhiệt, khối lượng riêng và nhiệt dung của nước và của nitơ [@nistfluid2026].) Trong mỗi trường hợp, ở khoảnh khắc đầu tiên, da ở 32 °C đi đến nhiệt độ nào?
2. Nhiệt chảy vào da từ nước nhiều gấp bao nhiêu lần? Dòng nhiệt tỉ lệ với $\beta_1\beta_2/(\beta_1 + \beta_2)$.
3. Một chiếc ghế gỗ thông có đóng đinh thép ở 80 °C. Da đi đến nhiệt độ nào trên gỗ và trên chiếc đinh?
4. Vì sao điều này không phá vỡ định luật thứ không?
:::

::: exercise exr:zer-drifted-thermometer {level=2 kind=data}
Một nhiệt kế cũ chỉ 1,2 trong nước đá ở 0 °C và chỉ 98,4 trong một bể ở 100,0 °C. Giữa hai điểm ấy, số chỉ thay đổi đều.

1. Tìm quy tắc biến số chỉ $r$ của nó thành nhiệt độ $t$.
2. Trong một bể, nó chỉ 37,0. Nhiệt độ là bao nhiêu?
3. Có một số chỉ mà ở đó nhiệt kế đúng. Đó là số nào?
4. Vì sao một bể là không đủ để hiệu chỉnh nhiệt kế này?
:::

::: exercise exr:zer-fridge-in-a-kitchen {level=2 kind=context}
Một ngày nóng, có người mở cửa tủ lạnh để làm mát căn bếp. Mọi cửa sổ và cửa ra vào của bếp đều đóng.

1. Vẽ ba ranh giới: quanh thức ăn trong tủ, quanh chiếc tủ, quanh căn bếp. Với mỗi ranh giới, hãy ghi những gì đi qua nó trong một giờ. Tủ lạnh có một tấm lưới ấm ở mặt sau và một dây điện.
2. Ranh giới nào trả lời được câu hỏi "Căn bếp có mát đi không"? Hãy trả lời câu hỏi ấy.
3. Trong ba hệ, những hệ nào là hệ kín? Phải làm gì để một trong số đó trở nên gần như cô lập?
:::

## Cho một buổi tối dài

::: exercise exr:zer-why-a-third-body {level=3 kind=derivation}
Trong một thế giới không có định luật thứ không, có người muốn biết trong 20 vật thì vật nào cân bằng nhiệt với vật nào.

1. Phải cho bao nhiêu cặp gặp nhau? Còn trong thế giới của chúng ta, với một nhiệt kế, cần đọc bao nhiêu lần?
2. Hai vật A và B đều cho số chỉ 20,0 °C, nhưng trên hai nhiệt kế *khác nhau*, C và D. Khi nằm trong cùng một bể, C và D chỉ cùng một số, ở nhiệt độ nào cũng vậy. Hãy chỉ ra từng bước rằng A và B cân bằng nhiệt với nhau. Bạn cần định luật mấy lần?
3. "Là bạn của" và "có cùng ngày sinh với" là hai quan hệ giữa người với người. Quan hệ nào dùng được để làm ra những cái nhãn như nhiệt độ? Điều gì phải đúng?
:::

::: exercise exr:zer-how-thin {level=3 kind=computation}
Một phòng thí nghiệm muốn dùng một bình nitơ mà không cần kẻ đường thẳng đến mật độ bằng không. Ở gần 373 K, chất khí không được làm kết quả lệch quá 0,01 K.

1. Khí phải loãng đến đâu? Hãy lấy độ dốc từ @exr:zer-one-nitrogen-bulb.
2. Trong bình điểm ba, bình khí này có áp suất bao nhiêu?
3. Áp kế phải đọc áp suất này chính xác đến đâu để sai số của nó cũng ở dưới 0,01 K?
4. Hãy nhìn hai câu trả lời. Bạn sẽ làm gì?
:::

::: exercise exr:zer-count-the-molecules {level=3 kind=estimation}
Một nhiệt kế khí có bình 1,0 L chứa helium ở 0,010 mol/L.

1. Trong bình có bao nhiêu nguyên tử?
2. Mỗi giây bạn đếm một nguyên tử. Bạn cần bao lâu, tính bằng năm? Hãy so với tuổi của vũ trụ, khoảng $1{,}4 \times 10^{10}$ năm.
3. Áp suất là giá trị trung bình của các cú va của tất cả những nguyên tử ấy. Trung bình của $N$ thứ ngẫu nhiên dao động một phần khoảng $1/\sqrt{N}$. Bạn có thấy được điều này trên một áp kế bảy chữ số không? Còn lại bao nhiêu nguyên tử thì bạn mới thấy?
:::

::: exercise exr:zer-another-zero {level=3 kind=derivation}
Thang nhiệt độ là một cách chọn nhãn, và có thể chọn cách khác. Hãy lấy $\theta = \qty{1000}{K}/T$ làm nhãn mới.

1. Tìm $\theta$ cho helium sôi (4,22 K), cho nước đá, cho nước sôi và cho một vật ở 1000 K. Trên thang này, "ấm hơn" đi về phía nào?
2. Số không của $\theta$ ở đâu, và điểm mà $T$ gọi là số không thì ở đâu? Nếu bạn muốn nói rằng không thể đạt đến độ không tuyệt đối, thì trong hai thang, thang nào có điểm cuối nằm ở chỗ hợp lí hơn?
3. Hai vật có cùng $\theta$. Chúng có cân bằng nhiệt với nhau không? Với định luật thứ không, có thang nào tốt hơn thang kia không?
4. Viết định luật chất khí theo $\theta$. Vì sao ta không dùng thang này?
:::
