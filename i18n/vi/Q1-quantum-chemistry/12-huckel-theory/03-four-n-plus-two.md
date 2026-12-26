---
title: Bốn n cộng hai
source: content/Q1-quantum-chemistry/12-huckel-theory/03-four-n-plus-two.md
source_hash: e997859d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có các mức. Bây giờ hãy xếp electron vào, và chỗ khác nhau giữa hình vuông và hình lục giác hiện ra ngay.

## Đầy và đầy một nửa {#sec:huc-full-and-half-full}

Vòng nào cũng bắt đầu bằng một mức thấp, và phía trên là các cặp mức bằng nhau. Mức đầu nhận hai electron, và mỗi cặp nhận bốn. Vậy các mức được lấp đến hết một cặp khi có 2, 6, 10, 14 electron và cứ thế. Viết thành một công thức thì đó là $4n + 2$, trong đó $n$ là số cặp mức đã đầy. Benzene có sáu electron. Nó dừng đúng ở chỗ một cặp vừa đầy (@fig:huc-full-and-half-full).

Cyclobutadiene có bốn. Hai electron xuống đáy, và còn lại hai electron cho một cặp mức có chỗ cho bốn. Chúng không lấp đầy được cặp này, mà cũng không tránh được nó.

::: figure fig:huc-full-and-half-full {fig=q1-12-full-and-half-full width=1}
Sáu electron trong vòng sáu, bốn electron trong vòng bốn. Bên trái, cặp phía trên đã đầy. Bên phải, nó đầy một nửa, và nó nằm ở $\alpha$, nơi một electron không được lợi gì.
:::

::: law law:huc-four-n-plus-two (Quy tắc Hückel) {evidence=lab:huc-ring-in-a-circle lean="none: một quy tắc cho phân tử; phép đếm ở bên dưới suy ra từ law:huc-ring"}
Một vòng phẳng duy nhất, trong đó mỗi nguyên tử có một hàm p góp vào đám mây, được lấp đến hết một cặp mức nếu đám mây có $4n + 2$ electron, $n = 0, 1, 2, \ldots$ Một vòng như thế được gọi là *thơm*. Với $4n$ electron, cặp cuối cùng đầy một nửa.
:::

Hãy đọc quy tắc thật chậm. Nó nói về *một* vòng, về một vòng *phẳng*, và nó đếm *electron trong đám mây* chứ không đếm nguyên tử. Mỗi điều trong ba điều ấy rồi sẽ có lúc cần đến.

## Đếm phần lợi {#sec:huc-count-the-gain}

::: example ex:huc-cyclobutadiene (Bốn nguyên tử thành hình vuông)
*Vòng bốn được lợi gì?*

*Các mức.* Hình vuông đứng trên một đỉnh. Các độ cao là 2, 0, 0 và −2.

*Xếp electron.* Hai electron ở 2 và hai ở 0. Tổng là $4\alpha + 4\beta$.

*So sánh.* Hai liên kết đôi riêng rẽ cũng có $4\alpha + 4\beta$. Phần lợi bằng không. Toàn bộ sự ghép của bốn nguyên tử kề nhau không mang lại gì hơn hai liên kết chưa từng nghe nói đến nhau.
:::

Với benzene, phần lợi là $2\beta$. Và đây là đáp án cho câu hỏi ở trang mở đầu. Nếu bạn lấy một electron ra khỏi benzene, nó đến từ một mức ở $\alpha + \beta$, và đám mây còn $5\alpha + 7\beta$. Nếu bạn cho một electron vào, nó phải vào một mức ở $\alpha - \beta$, và đám mây có $7\alpha + 7\beta$. Cả hai lần đều mất một $\beta$. Đáp án C đúng. A nghĩ đến một liên kết bị thiếu và B nghĩ đến một chỗ xấu, và hai điều ấy xấu như nhau, vì các mức nằm cách đều $\alpha$.

So sánh một vòng với những liên kết đôi *riêng rẽ* thì có công bằng không? Phép so sánh này đánh lừa ta. Một vòng tám phẳng có $8\alpha + 9{,}657\beta$, tức là được lợi $1{,}657\beta$, gần bằng benzene. Nhưng mạch hở có tám nguyên tử đã được lợi $1{,}518\beta$ rồi, mà không ai gọi một cái mạch là thơm. Gần như toàn bộ phần lợi ấy đến từ việc có nhiều nguyên tử kề nhau, và hầu như không có gì đến từ cái vòng. Vậy hãy hỏi một câu khó hơn: khép mạch thành vòng thì được gì? Với bốn nguyên tử, mạch có 4,472 và vòng có 4. Khép vòng làm *mất* $0{,}472\beta$. Với sáu nguyên tử, mạch có 6,988 và vòng có 8. Khép vòng được $1{,}012\beta$. Với tám nguyên tử chỉ được $0{,}139\beta$. @fig:huc-gain-of-rings có các vòng cho đến 14 nguyên tử.

::: figure fig:huc-gain-of-rings {fig=q1-12-gain-of-rings width=1}
Khép một mạch hở thành vòng thì được gì, khi mỗi nguyên tử góp một electron. Các vòng có $4n + 2$ electron được lợi nhiều, còn các vòng khác được lợi ít hoặc bị thiệt. Với những vòng lớn, tất cả đều tiến đến 0,727. Tính từ @eq:huc-chain và @eq:huc-ring.
:::

Bạn thấy một lưỡi cưa. Các răng phía trên là những vòng có 6, 10 và 14 nguyên tử, các răng phía dưới là 4, 8 và 12. Và bạn thấy răng ngày càng ngắn. Trong một vòng lớn, electron hầu như không nhận ra con số có đúng hay không. Benzene là trường hợp tốt nhất, và cũng là trường hợp mà ai cũng biết. Vì thế quy tắc trông có vẻ sắc hơn so với thực tế.

## Hình vuông chịu thua {#sec:huc-square-gives-way}

Vậy làm hình vuông có tệ đến thế không? Không được lợi thì chưa phải là bị thiệt, và cyclobutadiene có thể sống như hai liên kết đôi riêng rẽ. Đúng là nó làm như vậy, và hình vẽ cho thấy vì sao nó buộc phải thế.

Hãy để hai cạnh đối diện ngắn lại và hai cạnh kia dài ra. Cạnh ngắn có sự ghép mạnh hơn, $\beta(1 + d)$, và cạnh dài có sự ghép yếu hơn, $\beta(1 - d)$. Các mức của hình chữ nhật này là
$$ x = 2, \quad 2d, \quad -2d, \quad -2. $$ {#eq:huc-rectangle}
Hai mức bằng nhau đã tách ra (@fig:huc-square-becomes-a-rectangle). Cả hai electron vào mức thấp hơn, và tổng là $4\beta(1 + d)$. Phần lợi này *tỉ lệ thuận* với $d$. Cái khung thì không thích như vậy, nhưng cái giá mà nó phải trả tăng theo *bình phương* của $d$. Khi $d$ nhỏ, bình phương của $d$ luôn nhỏ hơn. Vì vậy, mới chạm nhẹ một cái, hình vuông đã đổ khỏi hình dạng của chính nó.

::: figure fig:huc-square-becomes-a-rectangle {fig=q1-12-square-becomes-a-rectangle width=1}
Bên trái là các mức của vòng bốn khi hai cạnh ngắn lại và hai cạnh dài ra. Bên phải là phần lợi, theo đơn vị $\beta$, cho bốn electron trong vòng bốn và sáu electron trong vòng sáu. Đường của hình vuông rời số không theo một đường dốc. Đường cong của hình lục giác lúc đầu nằm ngang.
:::

Còn benzene thì sao? Hãy làm như thế với hình lục giác, các cạnh ngắn và dài thay phiên nhau. Tổng là $4 + 4\sqrt{1 + 3d^2}$, tức khoảng $8 + 6d^2$. Phần lợi này cũng tăng theo bình phương của $d$, giống như cái giá. Vậy ở đây là cuộc đua giữa hai con số, và cái khung thắng: sáu cạnh của benzene dài bằng nhau (@sec:rng-one-length-six-times). Với vòng bốn thì không có cuộc đua nào. Người ta cho rằng cyclobutadiene là một hình chữ nhật, có hai cạnh ngắn và hai cạnh dài [@wikipediacyclobutadiene2026].

Như thế, câu hỏi mở đầu đã có đáp án. Sáu electron làm đầy trọn một tầng, và vòng được lợi khi cứ ở yên như nó vốn thế. Bốn electron để lại một tầng đầy một nửa, và phân tử dịch chuyển các nguyên tử của mình cho đến khi tầng ấy tách đôi. Khi đó nó là một phân tử bình thường có hai liên kết đôi, bị ép vào những góc 90 độ, và có đường biên nằm sát nhau. Phân tử nào đi ngang qua sau đó sẽ thấy cửa đang mở.

## Các vòng mang điện tích {#sec:huc-ions-of-rings}

Quy tắc đếm electron chứ không đếm nguyên tử. Vậy một vòng năm hẳn sẽ tốt nếu nó có *sáu* electron, nhiều hơn số nó góp vào một electron: một ion mang điện tích âm. Một vòng bảy hẳn sẽ tốt khi bớt đi một electron, thành một ion mang điện tích dương. Còn một vòng ba cần hai electron, ít hơn số nó có một electron (@fig:huc-ions-of-rings).

::: figure fig:huc-ions-of-rings {fig=q1-12-ions-of-rings width=1}
Ba vòng nhận một điện tích để có đúng số electron: ba nguyên tử với hai electron, năm với sáu và bảy với sáu. Dưới mỗi vòng là các mức của nó.
:::

Cả ba đều đã được biết. Cyclopentadiene là một hợp chất chỉ gồm carbon và hydrogen, thế mà nó nhường proton gần dễ như nước. $\mathrm{p}K_\mathrm{a}$ của nó là 16 [@wikipediacyclopentadiene2026]. Phần còn lại là vòng năm với sáu electron. Với vòng bảy, câu chuyện diễn ra theo chiều ngược lại. Năm 1891 người ta điều chế được một hợp chất có bromine (brom). Nó tan trong nước, và không tan trong nhiều chất lỏng vốn hoà tan được những hợp chất loại ấy. Năm 1954, William von Eggers Doering và Lawrence Knox tìm ra lí do. Đó là một muối: một vòng bảy mang điện tích dương, và một ion bromide ở bên cạnh [@wikipediatropylium2026].

::: remark rem:huc-one-ring (Chỗ mà quy tắc im lặng)
Phép đếm được làm cho một vòng. Pyrene có bốn vòng chung cạnh với nhau và 16 electron, còn coronene có 24. Cả hai số đều có dạng $4n$, vậy mà cả hai phân tử đều thơm [@wikipediahueckelrule2026]. Với những phân tử như thế, hãy viết ma trận. Ma trận không biết gì về quy tắc nào cả, và nó cho tổng đúng. Quy tắc cũng không kiểm tra xem một vòng có phẳng *được* không. Một vòng mười phẳng có các góc bằng nhau sẽ có những góc 144 độ, mà khung của carbon thì được dựng cho 120 độ.
:::

Hãy tự xếp electron vào các vòng trong @fig:huc-fill-the-ring, từng electron một. Ở các vòng có 3, 5, 6 và 7 nguyên tử, có một số electron là tốt nhất. Ở các vòng có 4 và 8 nguyên tử, bạn thấy một đoạn nằm ngang, nơi bốn electron đi vào mà không electron nào được lợi gì.

::: figure fig:huc-fill-the-ring {fig=q1-12-fill-the-ring width=1 interactive=fill-the-ring}
Tổng của $x$ trên mọi electron, cho các vòng có từ 3 đến 8 nguyên tử, vẽ theo số electron. Tổng càng lớn thì đám mây càng thấp. Trên màn hình, bạn chọn vòng và số electron rồi xem các mức được lấp đầy.
:::

::: check chk:huc-four-n-plus-two
1. Trong sáu vòng ở @fig:huc-check-four-n-plus-two, những vòng nào có một cặp mức đầy ở trên cùng, hoặc chỉ có mức thấp nhất là đầy?
2. Vòng tám nguyên tử carbon nhận thêm hai electron. Quy tắc nói gì về ion này?
3. Một người bạn nói: "Cyclobutadiene không bền vì các mức ở $\alpha$ là xấu." Câu ấy còn thiếu điều gì?
4. Hãy đặt $d = 1$ trong @eq:huc-rectangle. Bây giờ bạn có phân tử nào?
:::

::: figure fig:huc-check-four-n-plus-two {fig=q1-12-check-four-n-plus-two width=1}
Cho @chk:huc-four-n-plus-two. Sáu vòng với điện tích của chúng. Mỗi góc là một nguyên tử carbon có một nguyên tử hydrogen.
:::
