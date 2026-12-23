---
title: Trạng thái trong vài con số
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/03-a-state-in-few-numbers.md
source_hash: 7302930d
translator: agent:vi-2026-12
reviewed_by: ""
---

"Nước nóng." Nước nào? Nước trong cốc, hay cả nước trong ống dẫn nữa? Và chiếc cốc có tính vào không? Nếu bạn đếm năng lượng mà không nói đếm đến đâu thì dừng, bạn có thể ra bất cứ kết quả nào. Vì vậy ta bắt đầu bằng một đường vẽ.

## Trước hết hãy vẽ ranh giới {#sec:zer-a-state-in-few-numbers}

[Hệ]{.idx} là phần thế giới mà ta nghiên cứu. Mọi thứ còn lại là môi trường, và ở giữa là ranh giới. Tập P2 đã làm điều này ở @sec:hea-border, và bạn biết nó từ đó. Ranh giới là một quyết định chứ không phải một đồ vật. Trong @fig:zer-border-of-a-cup, bạn thấy một chén trà với ba ranh giới, và cả ba đều được phép.

Ranh giới nào tốt nhất? Ranh giới làm cho câu hỏi của bạn dễ đi. Nếu bạn muốn biết trà nguội nhanh đến đâu, hãy lấy phần trà. Nếu bạn muốn biết căn phòng ấm lên bao nhiêu, hãy lấy cả chén lẫn trà. Nếu bạn lấy cả căn phòng với bốn bức tường kín, thì không có gì đi qua, và năng lượng bên trong không thay đổi chút nào.

Có ba thứ đi qua được ranh giới: chất, nhiệt và công. Ta phân loại các hệ theo những gì ranh giới cho qua.

| Loại hệ | Chất | Năng lượng | Ví dụ |
| --- | --- | --- | --- |
| [hệ mở]{.idx} | có | có | trà trong chén không đậy: nước bay đi thành hơi |
| [hệ kín]{.idx} | không | có | nước trong chai vặn chặt nắp |
| [hệ cô lập]{.idx} | không | không | súp trong một chiếc phích tốt, trong thời gian ngắn |

Không ranh giới thật nào hoàn hảo. Phích nước vẫn để lọt một ít nhiệt, và sau một ngày thì súp nguội. Trong một giờ, bạn có thể gọi nó là cô lập. Ta dùng ba từ ấy như vậy: chúng nói ta được phép bỏ qua điều gì trong khoảng thời gian mà ta quan tâm.

::: figure fig:zer-border-of-a-cup {fig=p3-01-border-of-a-cup width=1}
Một chén trà nóng và ba ranh giới. Mỗi lần, năng lượng rời khỏi hệ một khác. Mũi tên đi từ trà vào chén cắt ranh giới thứ nhất nhưng không cắt ranh giới thứ hai.
:::

Hãy chú ý rằng chữ "kín" nói về chất. Một chai đậy kín để dưới nắng vẫn ấm lên.

::: figure fig:zer-open-closed-isolated {fig=p3-01-open-closed-isolated width=1}
Một chiếc cốc, một chiếc chai và một chiếc phích, và những gì đi qua ranh giới của mỗi thứ.
:::

## Hai con số định hết phần còn lại {#sec:zer-two-numbers}

Bây giờ hãy lấy một hệ kín đơn giản hết mức: 1 mol helium trong một xi lanh có pit-tông. Bạn có thể nói gì về nó? Nó có thể tích, áp suất, nhiệt độ, khối lượng riêng, năng lượng. Có màu nữa, hoặc không màu. Danh sách thì dài. Bạn có phải đo tất cả không?

Hãy thử xem. Có người cho bạn biết thể tích là 20 L và nhiệt độ là 300 K. Khi ấy áp suất không còn tự do nữa. Định luật chất khí cho 1,25 bar, và nếu đo, bạn sẽ thấy đúng như thế. Khối lượng riêng cũng đã được định, vì có 4,00 g trong 20 L. Năng lượng của các nguyên tử cũng vậy. Hai con số, và mọi thứ còn lại đi theo.

Vậy các trạng thái của 1 mol khí làm thành một tấm bản đồ có hai chiều (@fig:zer-two-numbers-enough). Mỗi điểm trên bản đồ là một [trạng thái]{.idx}. Bạn có thể gọi tên một điểm bằng $V$ và $p$, hoặc bằng $V$ và $T$, hoặc bằng $T$ và $p$, cũng như bạn có thể chỉ một chỗ trên ngọn đồi bằng hai con số thuộc những loại khác nhau. Một phương trình buộc $p$, $V$ và $T$ lại với nhau được gọi là [phương trình trạng thái]{.idx}. Với khí loãng, đó là $pV = nRT$. Với nước, đó là một công thức dài trong một chương trình máy tính. Ở cả hai trường hợp, phương trình ấy tồn tại, và đó là điều ta biết từ kinh nghiệm chứ không phải một định lí.

::: figure fig:zer-two-numbers-enough {fig=p3-01-two-numbers-enough width=0.82}
Bản đồ các trạng thái của 1 mol khí lí tưởng. Mỗi điểm là một trạng thái. Hãy chọn $V$ và $p$, và đường cong mà bạn đang đứng lên cho bạn $T$.
:::

Nếu lượng chất có thể thay đổi, bạn cần thêm một con số. Nếu hệ là một hỗn hợp, bạn cần cả thành phần của nó. Chương 9 đếm số lượng các con số còn tự do cho mỗi loại hệ. Với một chất tinh khiết trong bình kín, và toàn bộ ở thể khí hoặc toàn bộ ở thể lỏng, thì đếm được hai.

Hai con số là đủ, nhưng không phải cứ hai con số nào cũng được. Hãy lấy 1 g nước ở áp suất bình thường của không khí. Có người cho bạn biết áp suất và thể tích, 1,0001 cm³. Nhiệt độ đã được định chưa? Hãy nhìn khối lượng riêng: nước có 999,90 kg/m³ ở 1 °C, và lại có đúng số ấy ở 7 °C [@nistfluid2026]. Vậy có hai trạng thái cùng áp suất ấy và cùng thể tích ấy. Với áp suất và nhiệt độ, bạn không bao giờ gặp rắc rối này, chừng nào nước còn ở thể lỏng.

## Cắt đôi nó ra {#sec:zer-cut-in-half}

Hãy tưởng tượng một vách mỏng ở chính giữa xi lanh. Bây giờ mỗi nửa có 0,5 mol, 10 L, và một nửa năng lượng. Nhưng mỗi nửa vẫn ở 300 K và 1,25 bar. Vậy có hai loại đại lượng (@fig:zer-cut-in-half).

- Một đại lượng [quảng tính]{.idx} tăng gấp đôi khi bạn đặt hai hệ giống nhau cạnh nhau: khối lượng, thể tích, lượng chất, năng lượng, nhiệt dung.
- Một đại lượng [cường tính]{.idx} giữ nguyên: nhiệt độ, áp suất, khối lượng riêng, nồng độ.

::: figure fig:zer-cut-in-half {fig=p3-01-cut-in-half width=1}
Một hệ được cắt thành hai phần bằng nhau. Có những con số giảm một nửa, có những con số giữ nguyên.
:::

Hãy chia một đại lượng quảng tính cho một đại lượng quảng tính khác, và bạn được một đại lượng cường tính. Khối lượng chia cho thể tích là khối lượng riêng. Thể tích chia cho lượng chất là thể tích mol, $V_\mathrm{m} = V/n$. Chữ m nhỏ luôn có nghĩa là "cho một mol". Nó biến một phát biểu về chiếc xi lanh này thành một phát biểu về chất, và các bảng số liệu đầy những đại lượng như thế.

::: figure fig:zer-sort {fig=p3-01-sort-the-quantities width=0.96}
Mười hai đại lượng xếp thành hai cột. Phía dưới là phép thử: đặt hai hệ giống nhau cạnh nhau rồi nhìn lại con số.
:::

::: pitfall pit:zer-neither (Không phải cái gì cũng thuộc một trong hai loại)
Hãy đặt hai khối nước đá lập phương bằng nhau sát vào nhau. Diện tích bề mặt không tăng gấp đôi, vì hai mặt đã biến vào bên trong. Căn bậc hai của thể tích cũng không tăng gấp đôi. Phần lớn đại lượng trong sách này là quảng tính hoặc cường tính, nhưng phải thử trước rồi mới gọi tên.
:::

Nhiệt độ là cường tính, còn năng lượng là quảng tính. Điều này giải thích một chuyện làm nhiều người thắc mắc. Một cốc 250 g nước ở 90 °C thì quá nóng cho bàn tay, còn một bồn tắm 150 kg nước ở 40 °C thì dễ chịu. Hãy để cả hai nguội xuống 20 °C. Chiếc cốc toả ra 73 kJ, còn bồn tắm toả ra 12 500 kJ. "Nóng" và "có nhiều năng lượng để cho" là hai phát biểu khác nhau.

## Khi không có một con số duy nhất {#sec:zer-not-in-balance}

Tất cả những điều trên cần một điều kiện rất dễ quên. Một thanh đồng có một đầu trong nước sôi, đầu kia trong nước đá. Nhiệt độ của thanh là bao nhiêu? Câu hỏi ấy không có câu trả lời. Thanh đồng có nhiệt độ này ở chỗ này và nhiệt độ khác ở chỗ khác (@fig:zer-not-in-balance).

::: figure fig:zer-not-in-balance {fig=p3-01-not-in-balance width=1}
Một thanh đồng giữa một bể nóng và một bể lạnh. Cả thanh thì không có nhiệt độ. Một lát mỏng của nó thì có.
:::

Nhiệt chảy mãi qua thanh đồng, nên nó không ở trạng thái cân bằng, dù con số ở mỗi chỗ trên thanh đứng yên hàng giờ liền. "Không có gì thay đổi" thì chưa đủ. Bạn còn phải hỏi xem có gì đang chảy không. Hãy tách thanh đồng khỏi cả hai bể rồi chờ: chỉ khi ấy nó mới đi đến một nhiệt độ duy nhất.

Ta nói một hệ ở trạng thái cân bằng khi nó có một nhiệt độ và một áp suất, trong nó không có gì chảy, và không có gì thay đổi nếu ta để yên nó. Bản đồ các trạng thái chỉ có chỗ cho những trạng thái như thế. Khi khí phụt ra khỏi một chiếc chai, hoặc khi một phản ứng chạy trong một góc nóng, hệ rời khỏi bản đồ một lúc. Nó trở lại bản đồ ở một điểm khác. Ta sẽ dùng điều này nhiều lần: ta không cần biết chuyện gì xảy ra giữa hai điểm, nếu ta biết hai điểm ấy.

::: figure fig:zer-check-which-border {fig=p3-01-check-which-border width=0.81}
Dùng cho câu 1. Hai ranh giới cho một chiếc nồi.
:::

Đồ vật thật có thể đánh lừa ta ở chỗ này. Một mảnh kính cửa sổ có vẻ đứng yên, nhưng nó là một chất lỏng đã cứng lại, vẫn còn đang trên đường đi, và chậm đến mức ta không thể thấy. Hai mảnh kính cùng nhiệt độ, cùng áp suất có thể có khối lượng riêng khác nhau, tuỳ chúng đã được làm nguội nhanh hay chậm. Chúng nhớ quá khứ của mình. Một hệ ở trạng thái cân bằng thì không có trí nhớ.

::: check chk:a-state-in-few-numbers
1. @fig:zer-check-which-border cho thấy một nồi súp trên bếp với hai ranh giới. Khi nắp còn đậy kín, ranh giới nào làm cho câu "Không có chất nào đi qua ranh giới" đúng?
2. Lúc bạn đang thổi, quả bóng bay là hệ mở hay hệ kín? Còn sau khi bạn đã buộc miệng bóng?
3. Những đại lượng nào sau đây là cường tính: điểm sôi của nước, khối lượng của một đồng xu, khối lượng riêng của vàng, nhiệt dung của một chiếc nồi, khối lượng mol của nước?
4. Bạn biết $V$ và $n$ của một khí lí tưởng. Bạn có biết trạng thái của nó không?
5. Một chén trà đặt trong phòng, và nhiệt độ của nó giảm dần. Trà có cân bằng nhiệt với căn phòng không? Ở một thời điểm nhất định, trà có (gần như) ở một trạng thái cân bằng không?
:::

Một hệ ở trạng thái cân bằng thì không có trí nhớ. Câu ấy nghe vô hại, nhưng đó là câu mạnh nhất của chương này. Bạn có thể làm gì với nó?
