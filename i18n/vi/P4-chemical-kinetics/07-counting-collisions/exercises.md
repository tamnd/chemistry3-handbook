---
title: Bài tập
source: content/P4-chemical-kinetics/07-counting-collisions/exercises.md
source_hash: 86c923a2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra. Chỗ nào không nói gì thêm thì lấy 25 °C và $\const[4]{p_std}$.

## Những bước đầu tiên

::: exercise exr:hit-one-pascal {level=1 kind=computation}
Một cái bơm để lại nitơ ở 1 Pa trong một cái ống rộng 3 cm. Quãng đường tự do dài bao nhiêu? Một phân tử gặp phân tử khác hay gặp thành ống thường xuyên hơn? Ở áp suất nào thì hai việc ấy thường xuyên như nhau?
:::

::: exercise exr:hit-sixty {level=1 kind=computation}
Hãy tính phần các cuộc gặp tốt với ngưỡng 60 kJ/mol. Một phân tử có $7{,}1 \times 10^9$ cuộc gặp trong một giây. Nó đợi một cuộc gặp tốt bao lâu? Ở 35 °C thì thời gian đợi thành bao nhiêu, nếu bạn chỉ tính đến sự thay đổi của phần ấy?
:::

::: exercise exr:hit-four-and-three {level=1 kind=computation views=true}
Một cái hộp chứa bốn phân tử của khí 1 và ba phân tử của khí 2. Hãy đếm các cặp gồm một phân tử của khí này và một phân tử của khí kia. Bây giờ hãy tăng gấp đôi khí 1, rồi tăng gấp đôi cả hai. Sau đó hãy đếm các cặp *bên trong* khí 1, trước và sau khi tăng gấp đôi. *Đổi cách nhìn:* vẽ bảng các cặp cho mỗi trường hợp. Mỗi bảng cho thấy công thức nào của @law:hit-all, và bạn thấy thừa số $\tfrac12$ ở đâu?
:::

::: exercise exr:hit-perfume {level=1 kind=estimation}
Có người mở một cái lọ, và 0,05 g một chất thơm có 200 g/mol toả ra khắp một căn phòng 50 m³. Hãy ước lượng xem một phân tử chất thơm gặp một phân tử cùng loại thường xuyên đến mức nào, và gặp một phân tử không khí thường xuyên đến mức nào. Lấy 1 nm² cho trường hợp đầu và 0,8 nm² cho trường hợp sau. Hai phân tử chất thơm có thể phản ứng với nhau. Điều đó có đe doạ mùi thơm không?
:::

## Hai ý cùng một lúc

::: exercise exr:hit-life-of-oh {level=2 kind=computation}
Hạt HO là người dọn dẹp của không khí. Giả sử trong không khí có 0,5 ppm hydrogen, tức là cứ hai triệu phân tử thì có một. Một HO sống được bao lâu cho đến khi nó gặp một phân tử hydrogen *và* phản ứng với nó? Hằng số là $6{,}7 \times 10^{-15}\ \mathrm{cm^3}$ trên phân tử và giây [@atkinson2004, trang 1512]. Nó sẽ sống được bao lâu nếu mọi cuộc gặp đều có tác dụng? Rồi hãy lấy 40 ppb ozone, với $7{,}3 \times 10^{-14}$ (trang 1521). Chất nào trong hai chất là mối nguy lớn hơn cho nó?
:::

::: exercise exr:hit-two-numbers {level=2 kind=data}
Với $\ce{HS + O3}$, bạn tìm được hai hằng số, $3{,}7 \times 10^{-12}$ ở 300 K và $5{,}0 \times 10^{-12}\ \mathrm{cm^3}$ trên phân tử và giây ở 440 K. Chúng được tính từ định luật được khuyên dùng [@atkinson2004, trang 1670]. Tốc độ tương đối trung bình ở 298 K là 568 m/s, và $\sigma = 0{,}35\ \mathrm{nm}^2$. Hãy tìm độ dốc, thừa số $A$ và $P$. So với cái bảng của @lab:hit-factors-from-the-air. Cặp này có thừa số lớn nhất: đó có phải là một điều bất ngờ không?
:::

::: exercise exr:hit-slope {level=2 kind=derivation}
Nhiều bảng khớp các hằng số bằng $k = C\,T^n\,\mathrm{e}^{-B/T}$. Hãy cho thấy độ dốc là $E_\mathrm{a} = RB + nRT$. Đường nối hai tâm có $n$ bằng bao nhiêu? Một bảng có $n = 2$ và $RB = 10$ kJ/mol. Hãy tính độ dốc ở 300 và ở 1500 K. Điều này làm gì với một dự báo từ 300 K với độ dốc không đổi: hằng số thật ở 1500 K lớn hơn hay nhỏ hơn?
:::

::: exercise exr:hit-vacuum {level=2 kind=context}
Những người nghiên cứu một miếng kim loại sạch giữ nó trong chân không tốt. Số phân tử đập vào một mét vuông trong một giây là $\frac14\bar v\,N/V$ (@eq:gas-hits có cũng phép đếm ấy cho áp suất). Một lớp nitơ có khoảng $10^{19}$ phân tử trên một mét vuông. Mất bao lâu thì miếng kim loại nhận đủ số cú đập cho một lớp, ở 1 Pa và ở $10^{-7}$ Pa? Có người nói rằng người ta cần chân không tốt "để các phân tử không va chạm với nhau". Đó có phải là lí do không?
:::

::: exercise exr:hit-above-one {level=2 kind=data views=true}
Ion $\ce{H3O+}$ và acetone có $k = 3{,}5 \times 10^{-9}\ \mathrm{cm^3}$ trên phân tử và giây ở 353 K, theo một phép tính [@salthammer2023]. Tốc độ tương đối của chúng là 722 m/s. Một cái đĩa phải có diện tích bao nhiêu để cho hằng số này? Hãy tính bán kính của nó và so với $d = 0{,}44$ nm của hai vật. *Đổi cách nhìn:* vẽ ba đường đi của một phân tử đến từ bên trái, cho các quả cầu và cho một ion biết kéo. Trong hình của bạn, nhìn vào đâu thì thấy rằng $P > 1$ là có thể?
:::

::: exercise exr:hit-high-air {level=2 kind=estimation}
@fig:hit-high-air cho thấy quãng đường tự do trong không khí lên đến 30 km. Hãy đọc nó ở 30 km. Tốc độ trung bình ở đó là 407 m/s. Hãy ước lượng số cuộc gặp của một phân tử trong mỗi giây, và số phân tử trong mỗi mililít. *Mọi* cuộc gặp trong một mililít ít hơn ở mặt đất bao nhiêu lần? Ở đó còn lạnh nữa, $-47$ °C. Điều này làm gì với phần có đủ năng lượng của $\ce{NO + O3}$, với 9,7 kJ/mol? Hiệu ứng nào trong hai hiệu ứng lớn hơn?
:::

::: figure fig:hit-high-air {fig=p4-07-problem-high-in-the-air width=0.85}
Cho @exr:hit-high-air. Quãng đường tự do của một phân tử không khí ở bốn độ cao, theo mô hình của một ngày trung bình [@noaa1976, các bảng I và II].
:::

::: exercise exr:hit-two-masses {level=2 kind=derivation}
Một nguyên tử hydrogen, hoặc một nguyên tử deuterium, người chị em nặng của nó, gặp $\ce{Br2}$. Các đám mây electron giống nhau, vậy hãy lấy cùng $\sigma$, $E_0$ và $P$. Tìm tỉ số của hai hằng số. Rồi hãy cho thấy một cách tổng quát: với một hạt nhẹ và một hạt nặng, tỉ số ấy là $\sqrt{m_2/m_1}$ của hai khối lượng nhẹ. Với hai hạt như thế nào thì việc một trong hai nhận một đồng vị nặng hơn chẳng quan trọng gì?
:::

## Cho một buổi tối dài

::: exercise exr:hit-line-of-centres {level=3 kind=derivation}
Hãy đi qua @der:hit-line-of-centres theo một thứ tự khác.

1. Cho thấy rằng phần các cuộc gặp có năng lượng *toàn phần* trên $E_0$ là $(1 + y_0)\,\mathrm{e}^{-y_0}$, với $y_0 = E_0/RT$.
2. Tính khả năng trung bình để một cuộc gặp như thế là tốt.
3. Cho thấy rằng năng lượng dọc theo đường nối tâm, xét trên mọi cuộc gặp, có mật độ $\mathrm{e}^{-y}$. (Hãy dùng điều này: $b^2/d^2$ nhận mọi giá trị từ 0 đến 1 thường xuyên như nhau. Vì sao?)
4. Năng lượng trung bình dọc theo đường nối tâm là bao nhiêu, và nó là phần nào của năng lượng toàn phần trung bình?
:::

::: exercise exr:hit-jump {level=3 kind=derivation}
Giả sử việc ngắm không quan trọng: mọi cuộc gặp có năng lượng toàn phần trên $E_0$ đều phản ứng, nên ở ngưỡng tiết diện nhảy từ 0 lên $\pi d^2$. Hãy tìm $k$ và độ dốc $E_\mathrm{a}$ của mô hình này. Độ dốc lớn hơn hay nhỏ hơn $E_0$, với 50 kJ/mol ở 25 °C? Bạn đã đo $E_\mathrm{a}$ đúng đến 1 kJ/mol. Từ đó bạn có nói được mô hình nào đúng không? Còn điều gì khác nói được cho bạn?
:::

::: exercise exr:hit-wall {level=3 kind=derivation}
Một chất khí chỉ phân huỷ trên thành bình. Một cú đập có tác dụng nếu năng lượng của chuyển động *thẳng về phía thành bình* ít nhất bằng $E_0$, và khi ấy cũng chỉ với khả năng $P$.

1. Phần $v_x$ của vận tốc hướng về thành bình có mật độ $\mathrm{e}^{-mv_x^2/(2k_\mathrm{B}T)}$, sai khác một hằng số, và các phân tử nhanh đập thường xuyên hơn. Hãy cho thấy rằng phần các cú đập tốt là $\mathrm{e}^{-E_0/RT}$.
2. Cho thấy rằng chất khí biến mất theo bậc một với $k = \frac14\,\bar v\,\frac{S}{V}\,P\,\mathrm{e}^{-E_0/RT}$, trong đó $S$ là diện tích thành bình và $V$ là thể tích của bình.
3. Ozone có $\bar v = 363$ m/s. Trong một bình cầu một lít, cứ $10^5$ cú đập thì một cú có tác dụng. Thời gian sống trung bình của một phân tử là bao lâu?
4. Với một bình thứ hai, bạn sẽ làm thế nào để biết một sự phân huỷ có xảy ra trên thành bình hay không?
:::

::: exercise exr:hit-one-is-wrong {level=3 kind=data}
Đây là năm cặp khí trung hoà, với các hằng số tự đặt ra cho $k = A\,\mathrm{e}^{-B/T}$ ở gần 298 K. Có một dòng không thể đúng.

| Cặp | Khối lượng, g/mol | $A$, $\mathrm{cm^3/s}$ | $B$, K |
| --- | --- | --- | --- |
| a | 16 và 30 | $3{,}0 \times 10^{-12}$ | 1500 |
| b | 17 và 44 | $6{,}0 \times 10^{-12}$ | 2100 |
| c | 35,5 và 30 | $5{,}7 \times 10^{-9}$ | 2600 |
| d | 14 và 32 | $2{,}4 \times 10^{-10}$ | 3300 |
| e | 1 và 71 | $1{,}4 \times 10^{-10}$ | 600 |

Hãy tìm nó với $\sigma = 0{,}35\ \mathrm{nm}^2$. Hằng số ở 298 K thuộc về dòng này đã được đo cẩn thận, và nó đúng. Trong hai con số in ở dòng ấy, bạn sẽ nghi ngờ con số nào, theo chiều nào, và ít nhất là bao nhiêu? Vì sao nhìn vào $k$ ở 298 K thì chẳng ích gì?
:::
