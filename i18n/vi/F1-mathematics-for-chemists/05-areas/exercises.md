---
title: Bài tập
source: content/F1-mathematics-for-chemists/05-areas/exercises.md
source_hash: c3f43a6e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc cần một đồ thị. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Bạn cần một cây bút chì, một cái thước và một máy tính có $\mathrm{e}^x$ và $\ln$. Trước mỗi phép tính, hãy nói bằng lời diện tích ấy là gì, và đoán xem nó phải nằm giữa hai con số nào.

## Những bước đầu

::: exercise exr:are-count-squares {level=1 kind=estimation}
@fig:are-prob-count-squares vẽ tốc độ của một phản ứng trong mười phút. Một ô vuông nhỏ ứng với bao nhiêu? Hãy đếm các ô vuông dưới đường cong, còn những ô bị cắt thì ước lượng bằng mắt. Bao nhiêu chất đã phản ứng?
:::

::: figure fig:are-prob-count-squares {fig=f1-05-prob-count-squares width=0.85}
Cho @exr:are-count-squares. Một tốc độ trên giấy kẻ ô vuông. Đường cong là tự đặt ra.
:::

::: exercise exr:are-three-powers {level=1 kind=computation}
Hãy tìm ba diện tích này bằng @eq:are-power. Với mỗi công thức trong ba công thức mà bạn dùng, hãy lấy độ dốc của nó để kiểm tra.

1. $3x^2$ từ 0 đến 2;
2. $1/\sqrt{x}$ từ 1 đến 4;
3. $1/x^3$ từ 1 đến 2.
:::

::: exercise exr:are-which-area {level=1 kind=data}
Một khối kim loại được làm ấm từ 100 K đến 200 K bằng một dây đốt lúc nào cũng cho 5,0 W. @fig:are-prob-which-area có ba đồ thị của cùng một lần chạy này, mỗi đồ thị kèm diện tích của nó. Diện tích nào là nhiệt đã đi vào khối kim loại? Hãy cho biết đơn vị và độ lớn của cả ba, đọc được đến đâu thì ghi đến đấy.
:::

::: figure fig:are-prob-which-area {fig=f1-05-prob-which-area width=1}
Cho @exr:are-which-area. (a) Nhiệt dung theo nhiệt độ. (b) Công suất của dây đốt. (c) Nhiệt độ. Cả ba thuộc cùng một lần chạy, với các con số tự đặt ra.
:::

::: exercise exr:are-steps-current {level=1 kind=computation views=true}
@fig:are-prob-steps-current vẽ dòng điện của một pin sạc trong 50 phút. Phần nằm dưới trục là lúc pin được sạc. Tính bù trừ thì bao nhiêu điện tích đã đi qua? Tất cả, theo chiều này hay chiều kia, bao nhiêu điện tích đã chuyển động?

Đồ thị ghi ampe. Hãy kể lại 50 phút ấy một lần nữa cho các electron trong dây dẫn. Ở mỗi bậc trong bốn bậc, mỗi giây có bao nhiêu electron đi qua một điểm của dây, và chúng đi theo chiều nào? Một electron có điện tích $1{,}602 \times 10^{-19}$ C.
:::

::: figure fig:are-prob-steps-current {fig=f1-05-prob-steps-current width=0.85}
Cho @exr:are-steps-current. Một dòng điện có bốn bậc.
:::

::: exercise exr:are-sketch-area {level=1 kind=data}
Đồ thị bên trái của @fig:are-prob-sketch-area vẽ một độ cao $f$. Vào đồ thị trống bên cạnh, hãy vẽ diện tích từ 0 đến $x$, với mọi $x$ từ 0 đến 6. Diện tích này lớn nhất ở đâu? Bạn nhận ra chỗ ấy trên đồ thị bên trái bằng cách nào?
:::

::: figure fig:are-prob-sketch-area {fig=f1-05-prob-sketch-area width=1}
Cho @exr:are-sketch-area. Trái: một độ cao lúc đầu nằm ngang, rồi giảm qua số không. Phải: chỗ cho hình vẽ của bạn.
:::

::: exercise exr:are-five-points {level=1 kind=data views=true}
Một viên sủi sủi bọt trong cốc, và có người đo xem khí thoát ra nhanh đến đâu, mỗi phút một lần.

| Thời gian, phút | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Khí, mL/phút | 12,0 | 7,3 | 4,4 | 2,7 | 1,6 |

Trong bốn phút, bao nhiêu khí đã thoát ra? Con số của bạn hơi lớn quá hay hơi nhỏ quá? Các số đo là tự đặt ra.

Bây giờ hãy đi từ cái bảng đến cái cốc. Hãy vẽ cốc vào lúc đầu và sau 4 phút, với số bọt khí theo tỉ lệ gần đúng. Mọi bọt khí to bằng nhau. Trong hai hình vẽ của bạn, thể tích mà bạn đã tính nằm ở đâu?
:::

::: exercise exr:are-unit-rate {level=1 kind=context}
Với mỗi đồ thị, hãy cho biết diện tích có đơn vị gì và nói lên điều gì, nếu nó có nói lên điều gì.

1. tốc độ phản ứng tính bằng mol/L mỗi giây, theo thời gian tính bằng giây;
2. công suất của một dây đốt tính bằng oát, theo thời gian tính bằng giây;
3. áp suất của một chất khí tính bằng kPa, theo thể tích tính bằng lít;
4. một lực tính bằng niutơn, theo quãng đường tính bằng mét;
5. một nồng độ tính bằng mol/L, theo thời gian tính bằng giây.
:::

## Hai ý cùng lúc

::: exercise exr:are-work-5-25 {level=2 kind=computation}
Một mol khí lí tưởng được giữ ở 25 °C và giãn từ 5,0 L đến 25 L. Lần đầu, nó giãn chậm, với một tải lúc nào cũng chỉ nhỏ hơn sức đẩy của khí một chút. Hãy tính $w$. Lần thứ hai, tải giảm ngay một lúc xuống giá trị ứng với 25 L rồi giữ nguyên. Bây giờ $w$ bằng bao nhiêu? Phần công nào bị mất, và bạn thấy phần ấy ở đâu trên đồ thị áp suất theo thể tích?
:::

::: exercise exr:are-low-baseline {level=2 kind=data}
Hai đỉnh có diện tích thật là 400 mV s và 40 mV s. Đỉnh nào cũng rộng 20 s ở chân. Có người vẽ đường nền thấp quá 2,0 mV, như trong @fig:are-prob-low-baseline. Người ấy tìm được những diện tích nào? Thật ra chất thứ nhất nhiều gấp mười lần chất thứ hai. Người ấy báo cáo bao nhiêu? Kết quả nào trong hai kết quả bị sai nặng hơn, và vì sao?
:::

::: figure fig:are-prob-low-baseline {fig=f1-05-prob-low-baseline width=1}
Cho @exr:are-low-baseline. Một đỉnh lớn và một đỉnh nhỏ trên cùng một thang đo, với đường nền nằm thấp quá 2 mV.
:::

::: exercise exr:are-peak-two-numbers {level=2 kind=computation}
Một đỉnh có hình quả chuông. Nó cao 62 mV, và ở nửa độ cao thì rộng 4,2 s. Hãy tìm diện tích và $\sigma$ của nó. Với chất này, máy dò cho diện tích 5,0 mV s ứng với mỗi micrôgam. Bao nhiêu chất đã đi qua?
:::

::: exercise exr:are-charge-and-back {level=2 kind=derivation}
Điện tích đã rời khỏi một tụ điện nhỏ là $Q = \qty{40}{C} \times (1 - \mathrm{e}^{-t/\tau})$ với $\tau$ = 50 s. Hãy tìm dòng điện theo thời gian. Vẽ hai đường cong, đường này ở dưới đường kia. Rồi đi ngược lại: tính diện tích dưới dòng điện của bạn từ 0 đến 100 s, và so sánh với $Q$ ở 100 s.
:::

::: exercise exr:are-overlap {level=2 kind=data}
Trong @fig:are-prob-overlap, hai đỉnh chồng một phần lên nhau, và một chương trình cắt chúng ở chỗ thấp nhất của thung lũng. Nó báo 639 mV s và 263 mV s. Bây giờ hãy tự ước lượng cả hai diện tích từ độ cao và bề rộng, bằng @eq:are-half-width. Để tìm bề rộng, hãy dùng sườn còn để trống của mỗi đỉnh. Chương trình đã lấy mất của đỉnh nào, và mất bao nhiêu?
:::

::: figure fig:are-prob-overlap {fig=f1-05-prob-overlap width=1}
Cho @exr:are-overlap. Hai quả chuông chồng một phần lên nhau, và nhát cắt ở thung lũng. Đường cong là tổng của hai quả chuông.
:::

::: exercise exr:are-mean-range {level=2 kind=computation}
Hãy dùng bảng ở @lab:are-ice. Tìm nhiệt dung trung bình của nước đá từ 100 K đến 200 K, và từ 20 K đến 70 K. So sánh mỗi giá trị với trung bình của hai đầu mút. Với khoảng nào trong hai khoảng thì cách ngắn này đủ tốt, và nét gì trong hình dạng đường cong cho bạn biết điều đó?
:::

::: exercise exr:are-dose-half-lives {level=2 kind=context}
Nồng độ một thứ thuốc trong máu giảm với chu kì bán thải 4,0 h. Diện tích dưới đường nồng độ, từ lúc đầu đến mãi về sau, là toàn bộ mức tiếp xúc với thuốc. Phần nào của diện tích này nằm trong ba chu kì bán thải đầu tiên? Sau bao nhiêu chu kì bán thải thì bạn có 99 phần trăm của nó, và đó là bao nhiêu giờ? Một người bạn nói: "Sau hai chu kì bán thải là xong, vì hai nửa thành một cái trọn." Bạn trả lời thế nào? Các con số là tự đặt ra và không phải là liều dùng.
:::

## Những bài dài hơn

::: exercise exr:are-endless-powers {level=3 kind=derivation}
Hai ion, một dương và một âm, mỗi ion mang một điện tích, hút nhau bằng một lực giảm như $1/r^2$.

1. Với những số mũ $n$ nào thì diện tích dưới $1/x^n$ từ 1 đến $\infty$ hữu hạn? Khi đó nó bằng bao nhiêu?
2. Với một mol những cặp như thế, lực là $B/r^2$ với $B = 1{,}3894 \times 10^5$ kJ pm/mol. Cần bao nhiêu công để đưa hai ion của mỗi cặp từ 282 pm ra xa vô tận? Đây là khoảng cách giữa hai ion cạnh nhau trong tinh thể muối ăn, nhưng phép tính này dành cho những cặp ở rất xa mọi cặp khác.
3. Khi khoảng cách đã tăng lên gấp mười lần giá trị đầu, phần nào của công đã làm xong?
4. Điều gì sẽ khác đi trong một thế giới mà lực giảm như $1/r$?
:::

::: exercise exr:are-trap-bend {level=3 kind=derivation}
Có một quy tắc khác cho một dải: một nóc bằng có độ cao mà đường cong đạt được ở *điểm giữa* dải. Hãy lấy parabol $f = a + bx + cx^2$ và dải từ $-\Delta x/2$ đến $\Delta x/2$.

1. Tìm diện tích thật của dải.
2. Tìm sai số của nóc bằng ở điểm giữa, và sai số của nóc nghiêng. Bạn nhận thấy gì về dấu và độ lớn của chúng?
3. Hãy trộn hai quy tắc sao cho hai sai số triệt tiêu nhau. Bạn được quy tắc nào của chương này?
4. Thử với $1/x$ từ 1 đến 3, coi là một dải.
:::

::: exercise exr:are-tail {level=3 kind=data}
Các đỉnh thật hay kéo theo một cái đuôi. Đây là các số đo của một đỉnh, cứ 2 giây một lần từ 0 đến 28 s, tính bằng mV:

0; 0,9; 10,8; 48,5; 80,0; 53,6; 35,9; 24,1; 16,2; 10,8; 7,3; 4,9; 3,3; 2,2; 1,5.

1. Tìm diện tích bằng các dải.
2. Hãy nhìn các số đo sau chỗ cao nhất. Mỗi số bằng số đứng trước nhân với bao nhiêu? Đó là đường cong nào, và $\tau$ của nó bằng bao nhiêu?
3. Bao nhiêu diện tích nằm phía sau số đo cuối cùng?
4. Có người dùng độ cao và bề rộng ở nửa độ cao, 5,8 s, với @eq:are-half-width. Người ấy sai bao nhiêu?
5. Một người khác dừng tổng ở 20 s, "vì đỉnh đã hết". Người ấy mất phần nào?

@fig:are-prob-tail vẽ đỉnh này.
:::

::: figure fig:are-prob-tail {fig=f1-05-prob-tail width=0.85}
Cho @exr:are-tail. Một đỉnh có đuôi. Các con số là tự đặt ra.
:::

::: exercise exr:are-how-many-strips {level=3 kind=estimation}
Bạn muốn biết nhiệt của nước đá từ 20 K đến 270 K chính xác đến một phần nghìn, tức là đến 5,25 J. Nếu nóc của các dải là nóc bằng, cao bằng mép trái, thì các dải phải mỏng đến đâu? Nếu là nóc nghiêng thì chúng được phép rộng đến đâu? Với câu hỏi thứ hai, hãy dùng @eq:are-rule-error và các hàng 20, 30, 260 và 270 K của bảng ở @lab:are-ice. Hãy thử quy tắc ấy với năm dải của bài thực hành, vốn lệch 19 J. Nóc nghiêng giúp bạn đỡ được những gì?
:::
