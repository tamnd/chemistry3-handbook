---
title: Bài tập
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/exercises.md
source_hash: 8ec8a332
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu không nói gì thêm, hãy dùng nước ở 25 °C: $\gamma = \qty{72.0}{mN/m}$, khối lượng riêng 997 kg/m³, độ dài mao dẫn 2,71 mm, nhiệt dung 4181 J/(kg K). Độ dốc của sức căng là −0,154 mN/(m K), nên $S_A = \qty{0.154}{mJ/(m^2 K)}$. Lấy $g = \qty{9.81}{m/s^2}$. Mọi giọt, mọi màng và mọi cái máy ở đây đều là giọt, màng và máy trên giấy.

## Những bước đầu {#sec:dro-first-steps}

::: exercise exr:dro-order-five {level=1 kind=estimation}
Hãy xếp năm chất này theo sức căng, từ thấp đến cao, mà không nhìn @fig:dro-ladder-of-tensions: dầu ô liu, thuỷ ngân, nitơ lỏng, nước, hexane. Bên cạnh mỗi chất, hãy viết một từ về lực hút của nó. Sau đó hãy nhìn hình, và nói bạn đã sai ở đâu.
:::

::: exercise exr:dro-ring-lift {level=1 kind=computation}
Một cái vòng bằng dây mảnh có bán kính 1,00 cm. Nó nằm phẳng trên mặt nước sạch, và một cái cân kéo nó lên thật chậm. Ngay trước khi màng nước đứt, nước cộng thêm bao nhiêu vào trọng lượng của vòng? Hãy cho lực, rồi cho số gam hiện trên màn hình.
:::

::: exercise exr:dro-fog-in-the-room {level=1 kind=computation}
Một đám sương nhẹ có 0,10 g nước trong mỗi mét khối không khí. Các giọt của nó rộng 10 µm. Trong một mét khối có bao nhiêu bề mặt, và nó đã tốn bao nhiêu? Khi 0,10 g nước ấy ngưng tụ, nó giải phóng 2,44 kJ cho mỗi gam. Hãy so sánh hai năng lượng. Khi hỏi đám sương ấm bao nhiêu, bạn có phải nghĩ đến bề mặt không?
:::

::: exercise exr:dro-units-two-ways {level=1 kind=derivation}
**Đơn vị theo hai cách.** Hãy viết N/m và J/m² chỉ bằng kilôgam, mét và giây, và chứng tỏ rằng chúng là một. Rồi chứng tỏ rằng $\sqrt{\gamma/(\rho g)}$ là một độ dài. Cuối cùng, hãy đổi 35 dyn/cm ra mN/m và ra mJ/cm² (1 dyn là $10^{-5}$ N).
:::

## Hai ý cùng lúc {#sec:dro-two-ideas}

::: exercise exr:dro-tent {level=2 kind=context}
**Một mái che đầy lỗ.** Vải của một cái lều là một tấm lưới. Nước không làm ướt các sợi của nó. @fig:dro-problem-tent vẽ một cái lỗ có nước mưa ở trên. Nước có thể trễ xuống qua lỗ, nhiều nhất là thành nửa quả cầu. Hãy chứng tỏ rằng bề mặt đỡ được một lớp nước cao đến $h = 2\gamma/(\rho g r)$. Với một cái lỗ bán kính 0,10 mm thì cao bao nhiêu, và với 1,0 mm thì bao nhiêu? Người ta bảo khi trời mưa thì đừng chạm vào vải lều từ bên trong. Một ngón tay ướt có thể làm thay đổi điều gì?
:::

::: figure fig:dro-problem-tent {fig=p8-01-problem-tent width=0.85}
Một cái lỗ trong vải lều, cắt qua chính giữa. Dùng cho bài tập ở trên.
:::

::: exercise exr:dro-round-on-a-leaf {level=2 kind=estimation}
Ba giọt mưa nằm trên một chiếc lá mà nước không làm ướt. Chúng rộng 0,4 mm, 3 mm và 12 mm. Hãy tính con số $\rho g r^2/\gamma$ cho từng giọt. Vẽ phác từng giọt nhìn từ bên cạnh. Giọt nào bạn coi được là quả cầu, giọt nào coi được là một tấm phẳng, và giọt nào không phải cái này cũng không phải cái kia?
:::

::: exercise exr:dro-tension-from-weights {level=2 kind=data views=true}
**Một chất lỏng không có nhãn.** Từ cùng một cái ống, người ta cho rơi chậm 100 giọt nước, ba lần, và 100 giọt của một chất lỏng lạ, ba lần. Cái cân chỉ, tính bằng gam, 5,92; 5,88 và 5,95 cho nước, và 2,41; 2,46 và 2,39 cho chất kia. Các con số do chúng tôi đặt ra. Chất lỏng ấy có khối lượng riêng của nước.

1. Từ @eq:dro-tate-ratio, bạn được sức căng bao nhiêu, và với độ không đảm bảo bao nhiêu?
2. Ống có bán kính 2,0 mm. Hãy tra phần $f$ cho cả hai chất lỏng trong bảng ở @sec:dro-half-stays-behind, rồi chỉnh lại kết quả. Tỉ số đơn giản có đủ tốt không?
3. Hãy vẽ cả hai giọt ở khoảnh khắc trước khi rơi, từ cùng một ống và theo cùng một tỉ lệ. Bên cạnh chúng, hãy vẽ vài phân tử ở bề mặt của mỗi giọt, và viết định luật bên dưới hình. Phần nào trong hình của bạn cho thấy $\gamma$, và phần nào cho thấy $f$?
:::

::: exercise exr:dro-eight-drops-join {level=2 kind=computation}
Tám giọt 1,0 mm chạy dồn vào nhau trên một chiếc lá mà chúng không làm ướt, và nhập thành một. Giọt mới rộng bao nhiêu? Bao nhiêu bề mặt mất đi, và bao nhiêu năng lượng được giải phóng? Nếu tất cả năng lượng ấy nâng giọt nước lên, nó sẽ nhảy cao bao nhiêu? Hãy so chiều cao ấy với kích thước của giọt.
:::

::: exercise exr:dro-growing-film {level=2 kind=derivation views=true}
**Hai hoá đơn cho một cái màng.** Một màng nước dày 10 µm được kéo ra từ 10 cm² đến 20 cm² của khung. Hãy coi nó là nước tinh khiết, dù nước tinh khiết không tạo được màng nào bền lâu. (a) Có bao nhiêu bề mặt mới? (b) Bạn sinh bao nhiêu công, và màng lấy vào bao nhiêu nhiệt, nếu nó giữ ở 25 °C? (c) Hãy vẽ một thanh cho $\gamma\,\Delta A$, một thanh cho $T S_A\,\Delta A$ và một thanh cho tổng, và bên cạnh là một cái màng với các mũi tên chỉ công và nhiệt. (d) Bây giờ bạn kéo nhanh đến mức nhiệt không kịp vào. Màng lạnh đi bao nhiêu?
:::

::: exercise exr:dro-needle {level=2 kind=estimation}
Một cây kim thép nằm trên mặt nước, dù thép chìm trong nước. Kim dài 35 mm và dày 0,80 mm, và thép có 7,8 g/cm³. Hãy so trọng lượng của nó với lực kéo lớn nhất của bề mặt dọc theo hai bên. Một cây kim thép dày nhất là bao nhiêu thì còn nằm được? Vì sao chiều dài không quan trọng? Bạn có thể bỏ qua phần nước mà cây kim đẩy sang bên.
:::

::: exercise exr:dro-sixty-degrees {level=2 kind=data}
Bảng của IAPWS ghi 69,60 mN/m ở 40 °C, 67,94 ở 50 °C và 64,48 ở 70 °C. Hãy dự đoán giá trị ở 60 °C theo hai cách, từ hai số đầu và từ hai số cuối. Bảng ghi 66,24. Cách nào tốt hơn, và vì sao? Rồi hãy kẻ một đường thẳng qua 75,65 (0 °C) và 58,91 (100 °C). Theo đường ấy, bề mặt sẽ biến mất ở nhiệt độ nào? Thật ra nó biến mất ở 374 °C. Điều này cho bạn biết gì về những đường thẳng kéo dài?
:::

## Nghĩ lâu hơn {#sec:dro-think-longer}

::: exercise exr:dro-puddle-angle {level=3 kind=derivation}
**Chiều cao của một vũng nước bất kì.** Một vũng rộng nằm trên bàn và gặp mặt bàn với góc $\theta_\mathrm{c}$, đo ở phía trong nước. Với một cái bàn mà nước không chạm tới, $\theta_\mathrm{c}$ là 180°. Hãy cắt ra một lát của phần viền, dài 1 m. Có ba thứ đẩy hoặc kéo nó sang ngang: áp suất của nước ở phía sau, bề mặt ở trên, và bề mặt ở chân, kéo với $\gamma\cos\theta_\mathrm{c}$. Hãy chứng tỏ rằng chiều cao là
$$ h = 2\,l_\mathrm{c}\,\sin\frac{\theta_\mathrm{c}}2. $$
Hãy kiểm tra với @sec:dro-height-of-a-puddle. Một vũng nước trên bàn bếp cao 2,0 mm. Góc của nó là bao nhiêu?
:::

::: exercise exr:dro-why-mercury {level=3 kind=estimation}
**Vì sao thuỷ ngân mạnh đến thế?** Lấy một mol nguyên tử thuỷ ngân ra khỏi chất lỏng ở 25 °C tốn 61,4 kJ [@cox1989]. Khối lượng riêng là 13,53 g/cm³, và một mol nặng 200,6 g. Hãy làm ước lượng của @ex:dro-price cho thuỷ ngân, với một phần sáu. Hãy so nó với số đo 485,5 mN/m, và so hai con số tương ứng của nước. Thuỷ ngân có sức căng gấp gần bảy lần của nước. Bao nhiêu trong đó đến từ năng lượng giữ một nguyên tử, và còn lại bao nhiêu? Hãy đề nghị một lí do cho phần còn lại.
:::

::: exercise exr:dro-cheap-fog {level=3 kind=context}
**Một lời quảng cáo.** "Vòi phun mới của chúng tôi biến một lít nước 25 °C thành sương gồm những giọt 2 µm. Mỗi lít chỉ cần 100 J!" Hãy kiểm tra lời ấy. Với 100 J, sương mịn nhất có thể là bao nhiêu? Công ty trả lời: "Chúng tôi dùng nước nóng, và khi ấy bề mặt rẻ hơn." Câu này có cứu được lời quảng cáo không? Nếu được hỏi công ty một câu, bạn sẽ hỏi gì?
:::

::: exercise exr:dro-missing-bonds {level=3 kind=derivation}
Trong một khối lập phương gồm $n\times n\times n$ quả cầu, mỗi quả bên trong có sáu liên kết. Mỗi liên kết có năng lượng $\varepsilon$, và hai quả cầu chia chung nó. (a) Hãy chứng tỏ rằng có $6n^2$ đầu liên kết để trống. Kiểm tra với $n = 3$ bằng cách đếm các góc, các cạnh và các mặt. (b) Hãy chứng tỏ rằng một mặt phẳng tốn $\varepsilon/(2a^2)$, trong đó $a$ là khoảng cách giữa hai quả cầu. (c) Bây giờ hãy cắt tinh thể theo đường chéo của một mặt, sao cho mặt mới trông như một cái cầu thang. Mỗi quả cầu trên đó thiếu bao nhiêu liên kết? Mặt này tốn bao nhiêu, so với mặt phẳng?
:::

::: exercise exr:dro-crystal-with-corners {level=3 kind=context}
**Vì sao muối có góc cạnh?** Quả cầu có bề mặt nhỏ nhất, thế mà một tinh thể muối lại là khối lập phương. Trong mô hình của @exr:dro-missing-bonds, một nhát cắt theo hướng khác thì tốn hơn mặt phẳng, vì nó có các bậc. Trung bình theo mọi hướng bằng 1,5 lần mặt phẳng. Hãy tính trong mô hình này giá của một quả cầu và của một khối lập phương có cùng thể tích. Bên nào thắng? Vì sao cũng phép tính ấy lại không cho giọt nước có góc cạnh?
:::

::: exercise exr:dro-drop-on-the-moon {level=3 kind=estimation}
Trong một căn nhà có sưởi trên Mặt Trăng, có người để nước nhỏ chậm từ một cái ống bán kính 2,0 mm. Mặt Trăng kéo với 1,62 m/s² [@nssdcmoon2026]. Một giọt có khoảng bao nhiêu gam nước? Nó rộng bao nhiêu? Trước hết hãy tính $(l_\mathrm{c}/r)^2$ và xem bảng của Rayleigh có đi đến đó không. Rồi đến một điều bất ngờ: một cái cân bỏ túi mang từ Trái Đất lên đo lực, và in nó ra thành gam. Với giọt này nó chỉ bao nhiêu?
:::
