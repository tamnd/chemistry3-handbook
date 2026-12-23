---
title: Bài tập
source: content/F1-mathematics-for-chemists/11-counting-and-chance/exercises.md
source_hash: a9e2bbd6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Bạn cần một máy tính bỏ túi có luỹ thừa, $\mathrm{e}^x$ và $\ln$. Trước khi tính, hãy nói xem câu trả lời là một số đếm, một tỉ lệ hay một xác suất, và đoán nó lớn chừng nào.

## Những bước đầu

::: exercise exr:cha-ten-bases {level=1 kind=computation}
Một đoạn DNA là một dãy base, và có bốn loại: A, C, G và T.

1. Có bao nhiêu dãy mười base khác nhau?
2. Trong bao nhiêu dãy đó có đúng bốn trong mười base là G?
3. Mọi dãy đều có xác suất như nhau. Xác suất để có đúng bốn G là bao nhiêu?
:::

::: exercise exr:cha-propane {level=1 kind=computation}
Propane, $\ce{C3H8}$, có tám nguyên tử hydrogen. Một số nguyên tử ấy được thay bằng đồng vị nặng deuterium, D.

1. Có bao nhiêu cách đặt ba D vào tám chỗ? Còn năm D? Hãy so sánh.
2. Bao nhiêu D thì cho số cách lớn nhất?
3. Một D có tám cách. Nhưng chỉ có hai chất $\ce{C3H7D}$ khác nhau. Sao lại thế, và mỗi chất ứng với bao nhiêu trong tám cách ấy? Hãy vẽ phân tử.
:::

::: exercise exr:cha-bromoform {level=1 kind=computation views=true}
Bromoform là $\ce{CHBr3}$. Phân tử của nó có một ¹²C, một ¹H và ba nguyên tử bromine, và tỉ lệ của ⁸¹Br là 0,4935.

1. Phổ khối lượng có bao nhiêu vạch, ở những số khối nào, và chúng cao bao nhiêu, tính bằng phần trăm của tất cả các phân tử?
2. Hãy đi từ các vạch đến các phân tử. Vẽ tất cả các cách ứng với vạch ở 252. Khi xoay các phân tử ấy, bạn có phân biệt được chúng không?
:::

::: exercise exr:cha-draw-four {level=1 kind=data}
Bạn tung bốn đồng xu 80 lần. Hãy vẽ các cột mà bạn dự tính cho 0, 1, 2, 3 và 4 mặt ngửa. Đánh dấu trung bình, và một $\sigma$ về mỗi bên. Rồi tung bốn đồng xu 80 lần, hoặc nhờ một người bạn làm một nửa, và đặt các số đếm của bạn thành các chấm lên các cột. Một chấm được phép lệch khỏi cột của nó bao nhiêu?
:::

::: exercise exr:cha-which-made-up {level=1 kind=data}
Ba người phải tung 20 đồng xu 50 lần và vẽ số mặt ngửa. @fig:cha-prob-bars có các biểu đồ của họ. Một người đã không tung, mà ghi ra những gì "trông có vẻ đúng". Ai? Đừng chỉ đoán bằng mắt. Hãy nêu một con số mà bạn tính được cho mỗi biểu đồ, và nói nó phải bằng bao nhiêu.
:::

::: figure fig:cha-prob-bars {fig=f1-11-prob-bars width=1}
Cho @exr:cha-which-made-up. Số mặt ngửa của 20 đồng xu trong 50 lần tung, ba lần. Hai biểu đồ được mô phỏng, với số khởi đầu 4 và 9, và một biểu đồ là bịa.
:::

::: exercise exr:cha-decays {level=1 kind=computation}
Một mẫu có hai triệu nguyên tử của một loại phóng xạ. Trong mỗi giây, mỗi nguyên tử phân rã với xác suất $5{,}0\times10^{-5}$.

1. Theo dự tính có bao nhiêu lần phân rã trong một giây, và con số ấy lệch bao xa?
2. Trong một giây, máy đếm chỉ 131. Có gì hỏng không?
3. Bạn phải đếm bao lâu để biết tốc độ chính xác đến 1 phần trăm? Trong thời gian ấy số nguyên tử giảm đi. Điều đó có quan trọng không?
:::

::: exercise exr:cha-exact-pressure {level=1 kind=context}
"Áp suất của một chất khí là một đại lượng chính xác." Hãy nói trong vài câu xem điều này đúng với ai. Dùng hai trường hợp: một cái chai có một mol không khí, và một lỗ xốp hình lập phương cạnh 4 nm. Ở 25 °C và 1 bar, một mét khối không khí có $2{,}43\times10^{25}$ phân tử. Lỗ xốp ấy trống bao nhiêu phần thời gian?
:::

## Hai ý cùng lúc

::: exercise exr:cha-two-halogens {level=2 kind=data views=true}
Ba chất có một vòng $\ce{C6H4}$ mang hai nguyên tử halogen. Mỗi nguyên tử trong hai nguyên tử ấy là chlorine hoặc bromine. @fig:cha-prob-pattern cho thấy các vạch của phân tử. Các vạch nhỏ do ¹³C đã bỏ đi. Trong tất cả các nguyên tử chlorine, 24,2 phần trăm là ³⁷Cl, và trong tất cả các nguyên tử bromine, 49,35 phần trăm là ⁸¹Br.

1. Chất nào là chất nào? Hãy quyết định mà không dùng máy tính, rồi kiểm tra một chất bằng con số.
2. Ba vạch M có những số khối nào?
3. Vẽ mười phân tử của chất (c), mỗi phân tử là hai nguyên tử halogen trên một vòng, sao cho hỗn hợp khớp với các vạch tốt nhất mà mười phân tử có thể. Loại phân tử nào chỉ góp một phần nhỏ vào vạch giữa?
:::

::: figure fig:cha-prob-pattern {fig=f1-11-prob-pattern width=1}
Cho @exr:cha-two-halogens. Các chiều cao tính bằng phần trăm của vạch cao nhất, và được tính từ tỉ lệ của các đồng vị.
:::

::: exercise exr:cha-all-left {level=2 kind=estimation}
Ba mươi phân tử khí ở chung trong một cái hộp. Giả sử mỗi giây chúng được trộn lại một tỉ lần ($10^9$). Bao lâu một lần thì tất cả đều ở nửa bên trái? Hộp phải có bao nhiêu phân tử để chuyện này xảy ra khoảng một lần trong một năm? Còn một lần trong tuổi của vũ trụ, khoảng $4\times10^{17}$ s? Điều gì trong những con số này làm bạn ngạc nhiên?
:::

::: exercise exr:cha-two-counts {level=2 kind=context}
Một máy đếm chạy mười phút không có mẫu và chỉ 400. Có mẫu thì trong cùng thời gian ấy nó chỉ 420. "Nhiều hơn năm phần trăm, vậy mẫu có tính phóng xạ," một sinh viên viết.

1. Hai số đếm lệch bao xa, và *hiệu* của chúng lệch bao xa? Với các độ phân tán độc lập thì các bình phương cộng lại với nhau.
2. Bạn nói gì với sinh viên ấy?
3. Giả sử mẫu thật sự làm số đếm tăng 5 phần trăm. Mỗi lần đo phải dài bao lâu để hiệu bằng ba lần độ phân tán của nó?
:::

::: exercise exr:cha-two-boxes {level=2 kind=computation}
Hai cái hộp nối với nhau bằng một ống ngắn, và hộp bên trái lớn gấp đôi hộp bên phải. Mười hai phân tử chuyển động trong đó (@fig:cha-prob-boxes).

1. Trung bình và độ phân tán của số phân tử trong hộp nhỏ là bao nhiêu?
2. Tính xác suất của ba hình (a), (b) và (c). Bạn có thể bỏ qua cái ống.
3. Ở hình nào thì hai áp suất bằng nhau? Đó có phải là hình hay gặp nhất không? Có phải phần lớn thời gian ta thấy hình ấy không?
:::

::: figure fig:cha-prob-boxes {fig=f1-11-prob-boxes width=1}
Cho @exr:cha-two-boxes. Mười hai phân tử trong hai cái hộp nối với nhau.
:::

::: exercise exr:cha-pays-back {level=2 kind=context}
Suốt nhiều ngày, một máy đếm cho trung bình 10 tiếng tách mỗi phút. Bây giờ ba phút liên tiếp chỉ 14, 15 và 13. Một sinh viên viết: "Trung bình là 10. Vậy những phút sau phải thấp hơn 10, cho đến khi phần dôi 12 được trả lại." Hãy tìm chỗ sai. Bạn dự tính bao nhiêu cho phút kế tiếp, và cho trung bình của cả 13 phút sau mười phút nữa? 42 tiếng hay nhiều hơn trong ba phút thì hiếm đến đâu? Có cách giải thích thứ hai nào mà sinh viên ấy nên kiểm tra không?
:::

::: exercise exr:cha-two-levels {level=2 kind=computation}
Một phân tử có hai hình dạng, và hình dạng thứ hai cần thêm 10 kJ/mol. Mỗi hình dạng là một cách sắp xếp duy nhất.

1. Bạn dự tính tỉ số của hai số phân tử là bao nhiêu ở 300 K, và bao nhiêu ở 600 K?
2. So sánh hai tỉ số ấy. Phép tính nào biến tỉ số này thành tỉ số kia, và vì sao?
3. Ở nhiệt độ nào thì tỉ số là một phần hai? Có lúc nào nó lớn hơn một được không?
4. Một người bạn nói rằng ở nhiệt độ gấp đôi thì số phân tử ở hình dạng trên phải gấp đôi. Bạn ấy sai ở đâu?
:::

::: exercise exr:cha-class-titres {level=2 kind=data}
Một trăm sinh viên chuẩn độ cùng một dung dịch. Mỗi người ghi thể tích làm tròn đến 0,05 mL. @fig:cha-prob-titres có kết quả của họ. Không tính giá trị màu đỏ thì trung bình là 24,30 mL, và độ phân tán là 0,10 mL.

1. Nhiều nguyên nhân nhỏ làm các kết quả phân tán. Theo dự tính có bao nhiêu sinh viên ghi đúng 24,30? Cột của hình chuông bằng chiều cao của nó nhân với 0,05 mL. Hãy so với hình vẽ.
2. Từ lớp này sang lớp khác, con số ấy có thể lệch bao xa?
3. Theo dự tính có bao nhiêu sinh viên ở 24,55 hay cao hơn?
4. Một sinh viên ghi 24,90. Đó có phải là ngẫu nhiên không? Bạn làm gì với giá trị ấy?
:::

::: figure fig:cha-prob-titres {fig=f1-11-prob-titres width=0.8}
Cho @exr:cha-class-titres. Thể tích chuẩn độ của 100 sinh viên. Các giá trị màu lam được mô phỏng với số khởi đầu 4, còn giá trị màu đỏ do chúng tôi thêm vào.
:::

## Những bài dài hơn

::: exercise exr:cha-three-on-four {level=3 kind=derivation}
Bốn chỗ như nhau chia nhau ba gói năng lượng.

1. Đếm số cách bằng một hàng chấm và vạch đứng. Rồi xếp chúng theo loại, và kiểm tra rằng các loại cộng lại vừa đủ.
2. Xác suất để một chỗ cho trước có 0, 1, 2 và 3 gói là bao nhiêu?
3. Với một đám đông lớn, các xác suất là $(1-x)\,x^j$, trong đó $x$ bằng trung bình chia cho một cộng trung bình. Các chỗ của bạn có trung bình là ¾. Hãy tính các xác suất. Bốn chỗ của bạn khác nhiều nhất ở đâu, và vì sao?
4. Bây giờ hãy chia bốn chỗ thành hai nửa, mỗi nửa hai chỗ. Có bao nhiêu cách để một nửa có 0, 1, 2 hay 3 gói? Điều này cho bạn biết gì về nhiệt giữa hai vật như nhau?
:::

::: exercise exr:cha-binomial-to-poisson {level=3 kind=derivation}
Định luật cho những sự kiện hiếm tốt đến đâu khi số chỗ không phải là vô tận?

1. Xác suất để *không* có trường hợp nào đúng bằng $(1-p)^N$, và theo @eq:cha-poisson là $\mathrm{e}^{-\bar k}$. Hãy tính cả hai cho $\bar k = 4$ với 50 chỗ và với 500 chỗ.
2. Với $x$ nhỏ, $\ln(1-x)$ gần bằng $-x - x^2/2$. Hãy chứng tỏ rằng số hạng thứ hai làm giá trị chính xác nhỏ đi một tỉ lệ $\bar k^{\,2}/(2N)$.
3. Cần bao nhiêu chỗ để sai số là 1 phần trăm? Hãy kiểm tra bằng máy tính bỏ túi.
4. Rutherford và Geiger có trung bình 3,87 chớp sáng. Vì sao họ hoàn toàn không phải nghĩ đến điều này?
:::

::: exercise exr:cha-m-plus-one {level=3 kind=estimation}
Trong một phân tử nhỏ, vạch M, không có ¹³C nào, là vạch cao nhất. Trong một phân tử lớn thì không phải.

1. Từ bao nhiêu nguyên tử carbon trở lên thì M+1 cao hơn M? Từ bao nhiêu trở lên thì M+2 cao hơn M+1?
2. Hãy mô tả bằng một câu xem các cột ở @fig:cha-prob-carbon di chuyển và đổi hình dạng thế nào. Bạn thấy hai định luật nào của chương này?
3. Một protein có 500 nguyên tử carbon. Một chương trình máy tính nói rằng khối lượng phân tử của nó là tổng của các đồng vị nhẹ nhất. Nếu chỉ tính carbon thì bao nhiêu phần các phân tử có khối lượng ấy? Chương trình nên báo thêm con số nào?
:::

::: figure fig:cha-prob-carbon {fig=f1-11-prob-carbon width=1}
Cho @exr:cha-m-plus-one. Tỉ lệ các phân tử có 0, 1, 2 và nhiều hơn nguyên tử ¹³C, cho bốn cỡ phân tử.
:::

::: exercise exr:cha-one-ion {level=3 kind=context}
Nước có pH 7 chứa $10^{-7}$ mol/L ion $\ce{H+}$ tự do.

1. Thể tích nào có trung bình một ion tự do? Hình lập phương có thể tích ấy thì cạnh dài bao nhiêu? Bao nhiêu hình lập phương như thế lấp đầy tế bào của @fig:cha-bacterium?
2. Hình lập phương ấy trống bao nhiêu phần thời gian, có một ion bao nhiêu phần, và có hai ion hay nhiều hơn bao nhiêu phần?
3. @fig:cha-prob-one-ion có 24 lần nhìn vào một hình lập phương như thế. Hãy so chúng với các xác suất của bạn. Có khớp không?
4. "Trong một hình lập phương trống, pH là vô tận, vì $\log 0$ không có giá trị." Bạn trả lời thế nào? "pH 7" nói gì về hình lập phương này?
5. Ở pH 7,5, thể tích ứng với một ion lớn bao nhiêu?
:::

::: figure fig:cha-prob-one-ion {fig=f1-11-prob-one-ion width=1}
Cho @exr:cha-one-ion. Hai mươi bốn lần nhìn vào cùng một hình lập phương, mô phỏng với số khởi đầu 1. Chỉ vẽ các ion tự do.
:::
