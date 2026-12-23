---
title: Bài tập
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/exercises.md
source_hash: 04dee775
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Bạn cần bút chì, giấy kẻ ô và một máy tính bỏ túi có phím căn. Ở bài nào thì bước cuối cũng như nhau: cho mũi tên của bạn đi qua ma trận một lần nữa, và xem nó có giữ nguyên hướng không.

## Những bước đầu

::: exercise exr:eig-image-square {level=1 kind=computation views=true}
@fig:eig-prob-squares cho thấy ba ma trận biến hình vuông đơn vị thành gì. Cạnh màu lam là nơi (1; 0) đi đến, và cạnh màu nâu đỏ là nơi (0; 1) đi đến.

1. Viết ra ba ma trận và tính định thức của chúng. So mỗi định thức với diện tích mà bạn đếm được.
2. Nói bằng lời, không dùng con số nào, mỗi ma trận làm gì với tờ giấy.
3. Với mỗi hình, hãy tìm một mũi tên vẫn nằm trên đường thẳng của nó. Hãy nhìn trước, rồi thử lại bằng bảng.
:::

::: figure fig:eig-prob-squares {fig=f1-09-prob-squares width=1}
Cho @exr:eig-image-square. Hình vuông đơn vị vẽ bằng nét đứt, còn hình mà nó biến thành có hai cạnh tô màu.
:::

::: exercise exr:eig-three-tables {level=1 kind=computation}
Với mỗi bảng, hãy tìm cả hai giá trị riêng và một mũi tên cho mỗi giá trị. Thử các con số bằng tổng và tích.

1. các hàng (3; 1) và (1; 3);
2. các hàng (5; 2) và (2; 2);
3. các hàng (1; 2) và (0; 3).

Ở bảng nào trong ba bảng thì hai mũi tên vuông góc với nhau? Bạn có thể nói trước điều đó không?
:::

::: exercise exr:eig-which-arrow {level=1 kind=estimation}
Cùng một ma trận đã làm việc với năm mũi tên của @fig:eig-prob-arrows. Mũi tên mảnh đi vào, và mũi tên đậm đi ra. Không ai cho bạn biết ma trận. Hai mũi tên nào trong năm là vectơ riêng? Hãy ước lượng giá trị riêng của chúng từ các độ dài.
:::

::: figure fig:eig-prob-arrows {fig=f1-09-prob-arrows width=1}
Cho @exr:eig-which-arrow. Năm mũi tên, và những gì một ma trận biến chúng thành.
:::

::: exercise exr:eig-two-orders {level=1 kind=context}
Một nhà hoá học cần B. Trong bình có A, và trong một giờ, một nửa lượng A biến thành B. Khi lắc với một dung môi khác, chị lấy ra được chín phần mười lượng A, còn B ở lại trong bình. Chị có thời gian cho một giờ phản ứng và một lần lắc.

Hãy viết cả hai bước thành ma trận cho (A; B). Nhân chúng theo cả hai thứ tự, và bắt đầu với 100 mmol A. Cuối cùng chị có bao nhiêu B, và trong bình còn bao nhiêu A? Chị chọn thứ tự nào? Với mục đích nào khác thì thứ tự kia tốt hơn?
:::

::: exercise exr:eig-slowest {level=1 kind=estimation}
Trong chuỗi A → B → C → D, các hằng số tốc độ là 2,0; 0,030 và 0,50 mỗi phút. Sau bao lâu thì 99 phần trăm số phân tử là D? Hãy ước lượng trong một dòng, và nói bạn đã bỏ qua phần nào của chuỗi.
:::

::: exercise exr:eig-four-pictures {level=1 kind=data}
Một học sinh đã vẽ bốn "dao động" của $\ce{CO2}$ (@fig:eig-prob-modes). Hai trong số đó là mode chuẩn mà bảng số liệu có ghi số sóng. Một là chuyển động mà không phổ nào cho thấy như một dao động, và một thì không giữ nguyên dạng. Hình nào là loại nào? Hai mode kia có số sóng nào?
:::

::: figure fig:eig-prob-modes {fig=f1-09-prob-modes width=1}
Cho @exr:eig-four-pictures. Các mũi tên cho thấy lúc đầu mỗi nguyên tử được dời đi bao xa.
:::

## Hai ý cùng lúc

::: exercise exr:eig-there-and-back {level=2 kind=derivation}
Phản ứng A ⇌ B có hằng số tốc độ $k_\mathrm{f}$ cho chiều đi và $k_\mathrm{r}$ cho chiều về.

1. Viết ma trận của các độ dốc cho ([A]; [B]). Tìm hai giá trị riêng của nó bằng tổng và tích.
2. Tìm cả hai mũi tên. Trong bình, mỗi mũi tên có nghĩa gì?
3. Hãy chỉ ra rằng dù bắt đầu ở đâu, bình cũng tiến về trạng thái đứng yên với chu kì bán huỷ $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$, chứ không phải với chu kì bán huỷ của $k_\mathrm{f}$. Vì sao chiều *về* lại làm cho hỗn hợp đứng yên *sớm hơn*?
4. Dùng 0,020 và 0,030 mỗi phút, và bắt đầu với A tinh khiết. Cuối cùng có bao nhiêu B, và khi nào thì đạt được một nửa lượng ấy?
:::

::: exercise exr:eig-three-places {level=2 kind=derivation}
Trong @der:eig-co2 ta đã nhìn hai liên kết. Bây giờ hãy lấy các vị trí $x_1, x_2, x_3$ của ba nguyên tử O, C và O.

1. Viết ba gia tốc và ma trận có ba hàng, với một dấu trừ đứng trước như lần trước.
2. Hãy chỉ ra rằng (1; 1; 1) là một vectơ riêng. Giá trị riêng của nó là gì, và phân tử làm gì?
3. Thử (1; 0; −1), và tìm $q$ để $(1; -q; 1)$ là một vectơ riêng. Lấy khối lượng là 12 và 16.
4. Chỉ oxygen bên trái bị đẩy: (1; 0; 0). Viết điểm xuất phát này thành tổng của ba mũi tên. Nó là hình nào trong bốn hình của @fig:eig-prob-modes?
:::

::: exercise exr:eig-cs2 {level=2 kind=data}
Carbon disulfide có cùng hình dạng với $\ce{CO2}$. Một bảng số liệu ghi 658 cm⁻¹ cho dao động kéo dãn đối xứng của nó và 1535 cm⁻¹ cho dao động kéo dãn phản đối xứng [@nistcs2vib2022]. Nguyên tử ³²S có khối lượng 31,97 u.

1. Một liên kết của $\ce{CS2}$ cứng đến mức nào? So nó với 1675 N/m của $\ce{CO2}$.
2. Từ con số 658, hãy dự đoán dao động kéo dãn phản đối xứng. Mô hình lệch bao nhiêu? Như thế là tốt hơn hay kém hơn so với $\ce{CO2}$?
3. Ở cả hai phân tử, độ lệch có cùng một dấu. Điều này cho bạn biết gì về các liên kết?
:::

::: exercise exr:eig-far-levels {level=2 kind=derivation}
Hai mức cách nhau một khoảng $\Delta$ lớn hơn sự ghép $\beta$ rất nhiều. Từ @eq:eig-levels, hãy chỉ ra rằng mức thấp đi xuống khoảng $\beta^2/\Delta$. (Với một số $u$ nhỏ, căn $\sqrt{1 + u}$ gần bằng $1 + u/2$.) So công thức ngắn với công thức đúng cho các khoảng cách 5, 10 và 20, tính theo đơn vị là sự ghép. Đánh dấu các con số của bạn trong @fig:eig-prob-far-levels. Khi khoảng cách là 10 thì phần của orbital ở xa lớn bao nhiêu?
:::

::: figure fig:eig-prob-far-levels {fig=f1-09-prob-far-levels width=0.85}
Cho @exr:eig-far-levels. Mức thấp đi xuống bao nhiêu, với các khoảng cách từ 0 đến 20. Đường nét đứt là công thức ngắn.
:::

::: exercise exr:eig-not-put-back {level=2 kind=computation}
Hãy tìm chỗ sai. Một người bạn có ma trận với các hàng (1; 4) và (2; 3), và viết:

> Tổng là 4 và định thức là 3 − 8 = −5, nên λ = 5 và λ = −1. Với 5: x + 4y = 5x cho y = x, nên mũi tên là (1; 1). Với −1: x + 4y = −x cho 4y = −2x, nên mũi tên là (1; −2).

Dòng nào sai? Hãy chỉ ra điều đó bằng một phép nhân không cần đến phần nào trong bài của người bạn. Mũi tên đúng là gì? Người bạn đã làm gì với hai con số 4 và 2, và bạn tránh lỗi này bằng cách nào?
:::

::: exercise exr:eig-unequal-shares {level=2 kind=computation views=true}
Hai nguyên tử có orbital ở −12 eV và −4 eV, và sự ghép là −3 eV. Các con số là tự đặt ra, nhưng chúng cùng cỡ với những con số bạn gặp trong các phân tử. Mỗi nguyên tử mang đến một electron.

1. *Bằng con số.* Tìm hai mức mới và cả hai mũi tên, cùng với phần của hai nguyên tử.
2. *Bằng hình vẽ.* Vẽ bốn mức theo đúng tỉ lệ, với các đường nối từ mức cũ đến mức mới và với các electron. Ghi các phần bên cạnh các đường.
3. *Bằng lời.* Hãy kể cho một người chưa từng thấy ma trận nào: cặp electron ở đâu, năng lượng giảm bao nhiêu, và điều gì thay đổi nếu mỗi nguyên tử mang đến hai electron.
:::

::: exercise exr:eig-beat-reading {level=2 kind=data}
@fig:eig-prob-beat chỉ cho thấy con *thứ nhất* trong hai con lắc bằng nhau trên một sợi dây. Lúc đầu con thứ hai treo yên. Con lắc này dao động 0,80 lần mỗi giây.

1. Lần đầu nó đứng yên là khi nào, và lần sau là khi nào?
2. Hai mode dao động bao nhiêu lần mỗi giây? Tìm cả hai chu kì.
3. $\omega_0^2$ và $\kappa$ lớn bao nhiêu?
:::

::: figure fig:eig-prob-beat {fig=f1-09-prob-beat width=1}
Cho @exr:eig-beat-reading. Vị trí của một con lắc trong 80 giây.
:::

::: exercise exr:eig-heavy-carbon {level=2 kind=data}
Các bác sĩ dùng một phép thử hơi thở để tìm một loại vi khuẩn trong dạ dày. Người bệnh uống một ít urea có chứa carbon-13. Vi khuẩn tạo ra carbon dioxide từ urea, và vài phút sau hơi thở chứa nhiều ¹³CO₂ hơn trước. Một máy đo đếm riêng được hai loại carbon dioxide trong cùng một hơi thở, vì ¹²CO₂ hấp thụ ánh sáng ở khoảng 2349 cm⁻¹ còn ¹³CO₂ ở khoảng 2280 [@floresrangel2025].

1. Hãy dự đoán con số 2280 từ con số 2349 và các khối lượng. Các lò xo không thay đổi. Nguyên tử ¹³C có khối lượng 13,003 u.
2. Trong @pit:eig-two-for-two ta muốn có một con số thứ ba để làm phép thử. Đây có phải là con số ấy không? Hãy chỉ ra rằng sự ghép giữa hai liên kết không làm thay đổi dự đoán của bạn.
3. Bạn dự đoán gì cho $\ce{CO2}$ có hai nguyên tử ¹⁸O, 17,999 u? Và vì sao con số 1333 không phân biệt được ¹³C với ¹²C?
:::

## Những bài dài hơn

::: exercise exr:eig-ring {level=3 kind=derivation}
Hãy nối hai đầu của một chuỗi ba orbital bằng nhau, như trong @fig:eig-prob-ring. Bây giờ mỗi orbital ghép với cả hai orbital kia.

1. Viết cái bảng, và tìm một vectơ riêng chỉ bằng cách nhìn vào nó.
2. Lấy một mũi tên bất kì mà ba con số có tổng bằng không. Cái bảng biến nó thành gì? Có bao nhiêu mũi tên độc lập thuộc loại này? Hãy chọn hai mũi tên vuông góc với nhau.
3. Vẽ các mức. So năng lượng của hai electron trong vòng và trong chuỗi hở. Rồi làm như thế với bốn electron.
4. Trong hai vòng C₃H₃⁺ và C₃H₃⁻, bạn muốn thử điều chế vòng nào hơn? Mỗi carbon có một orbital loại này, và vòng trung hoà có ba electron như thế.
:::

::: figure fig:eig-prob-ring {fig=f1-09-prob-ring width=0.9}
Cho @exr:eig-ring. Một chuỗi hở và một vòng, mỗi bên gồm ba orbital bằng nhau. Mỗi đường nối là một sự ghép.
:::

::: exercise exr:eig-equal-constants {level=3 kind=derivation}
Trong @der:eig-chain, hai hằng số khác nhau. Bây giờ cho $k_1 = k_2 = k$.

1. Viết ma trận, và tìm các mũi tên của nó. Với giá trị riêng $-k$, bạn tìm được bao nhiêu mũi tên độc lập? Cách làm của mục ấy hỏng ở chỗ nào?
2. Thiên nhiên không dừng lại ở chỗ này. Trong @eq:eig-chain-b, hãy đặt $k_1 = k + h$ và $k_2 = k$, rồi cho $h$ tiến về không. [B] là gì?
3. Đưa kết quả trở lại quy tắc của B để thử. B cao nhất khi nào, và đỉnh ấy cao bao nhiêu?
:::

::: exercise exr:eig-radon-chain {level=3 kind=context}
Người ta hút không khí từ một tầng hầm qua một tấm lọc, và tấm lọc giữ lại bụi có chứa các nguyên tử sinh ra khi radon phân rã. Ta hãy bắt đầu với 1000 nguyên tử polonium-218 và không có gì khác. Polonium-218 trở thành chì-214, chì-214 trở thành bismuth-214, và bismuth-214 trở thành chì-210. (Giữa hai nguyên tử cuối còn một nguyên tử sống chưa đến một phần nghìn giây. Ta bỏ qua nó.) Các chu kì bán rã là 3,10; 27,06 và 19,71 phút. Chì-210 có chu kì bán rã 22 năm, nên trong một buổi tối nó là chỗ kết thúc [@iaearadonchain2026].

1. Viết cái bảng có bốn hàng. Đọc các giá trị riêng từ bảng mà không cần tính. Vì sao ở đây bạn được làm thế?
2. Đường cong nào của @fig:eig-prob-four-boxes thuộc về nguyên tử nào? Hãy cho một lí do với mỗi đường.
3. Sau một thời gian dài, trong các mũi tên tắt dần chỉ còn lại một. Hãy tìm nó. Trong mũi tên ấy, tỉ số giữa bismuth-214 và chì-214 là bao nhiêu?
4. Trong hai nguyên tử ấy, chì có chu kì bán rã dài hơn, thế mà cuối cùng bismuth lại nhiều hơn. Sao lại có thể như vậy?
:::

::: figure fig:eig-prob-four-boxes {fig=f1-09-prob-four-boxes width=0.95}
Cho @exr:eig-radon-chain. Bốn loại nguyên tử trên một tấm lọc trong ba giờ, tính từ các chu kì bán rã.
:::

::: exercise exr:eig-unequal-pendulums {level=3 kind=computation}
Hai con lắc trên một sợi dây không bao giờ bằng nhau hoàn toàn. Khi ấy hai con số trên đường chéo của @eq:eig-pendulum-matrix khác nhau: $\omega_1^2 + \kappa$ và $\omega_2^2 + \kappa$. Gọi một nửa hiệu của chúng là $d$.

1. Dùng lại tam giác của @fig:eig-level-triangle. Bây giờ các cạnh của nó là gì?
2. Con lắc thứ nhất bắt đầu. Hãy chỉ ra rằng vào lúc tốt nhất, dao động của nó vẫn còn $d/\sqrt{d^2 + \kappa^2}$ phần của độ lớn ban đầu. (Tách điểm xuất phát thành hai mode, và cho một mode đi trước nửa lần dao động.)
3. Tính phần này khi dây treo thứ nhất dài 50 cm, còn dây treo thứ hai dài 49,8 cm, 49,0 cm và 48,0 cm. Dùng sợi dây chùng của @sec:eig-beats với $\kappa = 0{,}43$ trên giây bình phương, và $\omega^2 = g/L$ với $g = \qty{9.81}{m/s^2}$.
4. @fig:eig-prob-unequal cho thấy hai trong số các trường hợp này. Đó là những trường hợp nào? Bạn khuyên gì một người muốn thấy một con lắc đứng yên?
:::

::: figure fig:eig-prob-unequal {fig=f1-09-prob-unequal width=1}
Cho @exr:eig-unequal-pendulums. Con lắc thứ nhất trên sợi dây chùng, với hai con lắc khác nhau ở bên cạnh.
:::
