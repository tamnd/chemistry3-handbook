---
title: Bài tập
source: content/P3-chemical-thermodynamics/04-the-one-way-street/exercises.md
source_hash: 8396b2e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc cần những con số lấy từ một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài có một gợi ý trong phần lời giải. Hãy lấy 4,18 J cho mỗi gam nước và mỗi kelvin, và $R = 8{,}314$ J/(mol K). Mọi phép tính đều làm trên giấy: không phải đun nóng, làm tan hay lắp ráp thứ gì.

## Những bước đầu tiên

::: exercise exr:one-five-signs {level=1 kind=context}
Với mỗi sự việc, hãy nói entropy của hệ và của căn phòng tăng, giảm hay giữ nguyên. Hệ được ghi trong ngoặc.

1. Bát súp nguội đi trên bàn (súp).
2. Một vũng nước đông lại trong đêm ở −5 °C (nước).
3. Quần áo khô trong gió (phần nước trong đó).
4. Một chất khí tràn vào bình rỗng, và không có nhiệt đi qua thành bình (chất khí).
5. Một viên nước đá tan trong phòng ấm (nước đá).
:::

::: exercise exr:one-warm-sea {level=1 kind=computation}
Ở các vùng biển ấm, nước có 25 °C trên mặt và 5 °C ở dưới sâu. Một động cơ có thể chạy giữa hai nơi ấy. Nó biến được nhiều nhất bao nhiêu phần nhiệt thành công? Để có một jun công, nó phải nhận bao nhiêu nhiệt? Con tàu của @sec:one-films chỉ cần nước ấm. Vì sao động cơ này được phép còn con tàu thì không?
:::

::: exercise exr:one-steps {level=1 kind=computation}
Một mol khí ở 25 °C đi từ 2 bar xuống 1 bar rồi trở về, mỗi chiều gồm $N$ bước bằng nhau. Công bị mất sau cả chuyến là $1240/N$ jun. Với 4 bước thì mất bao nhiêu? Cần bao nhiêu bước để mất chưa đến 1 J? Và có số bước nào làm phần mất bằng không được không?
:::

::: exercise exr:one-water-on-a-graph {level=1 kind=data views=true}
Một mol nước được làm nóng chậm ở 1 bar. Bảng tính entropy của nó kể từ hàng đầu tiên.

| Trạng thái | $T$, K | $S$, J/K |
| -------------------- | ------: | ------: |
| nước đá | 253,15 | 0 |
| nước đá | 273,15 | 2,8 |
| nước lỏng | 273,15 | 24,8 |
| nước lỏng | 323,15 | 37,5 |
| nước lỏng | 373,15 | 48,3 |
| hơi nước | 373,15 | 157,3 |

Hãy vẽ $T$ hướng lên và $S$ hướng sang phải, với $T$ bắt đầu từ không. Đường vẽ nằm ngang ở đâu, và ở đó có chuyện gì? Đọc nhiệt nóng chảy và nhiệt hoá hơi trên hình của bạn dưới dạng diện tích. Sau đó kể lại cũng câu chuyện ấy cho các phân tử, trong một câu.
:::

::: exercise exr:one-heater-or-pump {level=1 kind=context}
Một ngôi nhà cần 7000 J nhiệt mỗi giây. Ngoài trời là 0 °C. Một người hàng xóm mua lò sưởi điện, người kia mua một bơm nhiệt làm ấm không khí 20 °C và đưa vào 3,5 J nhiệt cho mỗi jun công. Mỗi người cần bao nhiêu công suất điện? Một bơm nhiệt hoàn hảo cần bao nhiêu? Vì sao với bơm nhiệt, làm ấm sàn nhà lên 30 °C lại tốt hơn làm nóng một lò sưởi nhỏ lên 60 °C?
:::

## Hai ý cùng một lúc

::: exercise exr:one-steel-in-oil {level=2 kind=computation}
Một khối thép có nhiệt dung 600 J/K ra khỏi lò ở 800 °C và được nhúng vào một thùng dầu lớn ở 40 °C, như ở @fig:one-problem-cooling-steel. Hãy tính độ biến thiên entropy của thép, của dầu và của cả hai. Sau đó đọc hình: diện tích nào là nhiệt, và đoạn nào trên trục $S$ cho thấy tổng lớn hơn không?
:::

::: figure fig:one-problem-cooling-steel {fig=p3-04-problem-cooling-steel width=1}
Cho @exr:one-steel-in-oil. Thép đi xuống theo đường cong của nó từ 1073 K đến 313 K, còn dầu nhận cũng lượng nhiệt ấy ở 313 K. Để dễ so sánh, cả hai đều bắt đầu từ số không.
:::

::: exercise exr:one-three-engines {level=2 kind=computation}
Ba nhà phát minh chào bán động cơ cho hai nguồn 500 K và 300 K. @fig:one-problem-three-engines ghi điều họ hứa cho một vòng. Một động cơ vi phạm định luật thứ nhất, một động cơ vi phạm định luật thứ hai, và một cái thì ổn. Hãy xét từng lời chào hàng, và nói xem bạn sẽ hỏi gì người có động cơ ổn.
:::

::: exercise exr:one-warm-river {level=2 kind=estimation}
Một nhà máy điện cho công suất điện 1000 MW, với hiệu suất 36 %. Toàn bộ nhiệt thải của nó đi vào một con sông có 100 m³ nước chảy qua mỗi giây. Con sông ấm lên bao nhiêu? Định luật cho phép nhà máy này đạt đến 50 %. Khi ấy con sông ấm lên bao nhiêu?
:::

::: figure fig:one-problem-three-engines {fig=p3-04-problem-three-engines width=1}
Ba lời chào hàng cho @exr:one-three-engines, tính bằng jun cho một vòng.
:::

::: exercise exr:one-steam-other-end {level=2 kind=data}
Lấy các con số của @lab:one-two-ways-round. Một mol hơi nước bắt đầu ở 200 °C và 1 bar, kết thúc ở 140 °C và 2 bar. Hãy tính nhiệt và độ biến thiên entropy trên hai đường: nguội trước rồi mới nén, hoặc nén trước rồi mới nguội. Dùng các lượng nhiệt của @ex:one-steam-two-paths, vì chúng đến từ mười dải hẹp. So sánh với các entropy của bảng, 141,16 và 130,27 J/(mol K).
:::

::: exercise exr:one-into-nothing {level=2 kind=computation}
Một mol khí có $C_{V,\mathrm{m}} = \frac52R$ tràn vào một bình rỗng và có thể tích tăng gấp đôi. Nhiệt độ của nó trước và sau đều là 300 K. Trong bài, đường chậm là một đường đẳng nhiệt. Hãy lấy một đường khác: làm nóng khí ở áp suất không đổi cho đến khi thể tích gấp đôi, rồi làm lạnh nó ở thể tích không đổi về 300 K. Tính nhiệt và entropy của cả hai chặng. Trong các con số của bạn, số nào vẫn như thế trên đường đẳng nhiệt?
:::

::: exercise exr:one-mix-m-and-m {level=2 kind=derivation}
Trộn một khối lượng $m$ nước ở nhiệt độ $T_1$ với cũng khối lượng ấy ở $T_2$, và không có nhiệt nào thoát ra. Hãy chứng tỏ rằng
$$ \Delta S = m c \ln\frac{(T_1+T_2)^2}{4T_1T_2}, $$
trong đó $c$ là nhiệt dung của một gam. Hãy chứng tỏ rằng giá trị này lớn hơn không với mọi cặp nhiệt độ khác nhau. Thử công thức với các con số của @lab:one-ice-and-water.
:::

::: exercise exr:one-other-cups {level=2 kind=computation}
Lấy nước của @lab:one-ice-and-water, và coi như không mất chút nhiệt nào.

1. Bạn trộn 150 g nước 50 °C với 50 g nước 0 °C. Tính nhiệt độ cuối và tổng của hai entropy. Nó lớn hơn hay nhỏ hơn +2,95 J/K của hai cốc bằng nhau?
2. Hai cốc, mỗi cốc 100 g và đều ở 25 °C, gặp nhau. Tổng là bao nhiêu?
3. Cho nước đá 0 °C vào 100 g nước 50 °C. Bao nhiêu đá tan ra cho đến khi nước còn 0 °C, và khi ấy tổng là bao nhiêu? Một gam nước đá cần 334 J để tan.
:::

::: exercise exr:one-hand-and-cup {level=2 kind=estimation}
Bạn cầm một cốc có 200 g trà lạnh. Da tay bạn ở 33 °C, và trà ấm lên từ 10 °C đến 12 °C. Bao nhiêu entropy đã sinh ra? Trước hết hãy ước lượng xem nó gần 0,004, 0,4 hay 40 J/K hơn.
:::

::: exercise exr:one-real-stations {level=2 kind=data}
Với Heysham, @fig:one-real-power-stations cho 727 K, 288 K và hiệu suất 40 %, còn với Sizewell B là 581 K, 288 K và 36 %. West Thurrock có 838 K, 298 K và 36 %, còn Calder Hall có 583 K, 298 K và 19 %. Với 1000 J nhiệt từ phía nóng, hãy tính xem mỗi nhà máy sinh ra bao nhiêu entropy trong một vòng. Nhà máy nào sinh ít nhất? Có phải nhà máy có hiệu suất cao nhất luôn sinh ít entropy nhất không?
:::

## Cho một buổi tối dài

::: exercise exr:one-coffee-work {level=3 kind=computation}
Động cơ tốt nhất lấy được bao nhiêu công từ 250 g cà phê nguội đi từ 80 °C xuống 20 °C, với căn phòng 20 °C làm nguồn lạnh? Đừng dùng @eq:one-lost-work. Vì sao hiệu suất lại nhỏ hơn $1 - 293{,}15/353{,}15 = 17{,}0$ % nhiều đến thế? Công ấy có thể nâng tách cà phê lên cao bao nhiêu?
:::

::: exercise exr:one-plant {level=3 kind=estimation}
Mỗi giây có 500 J ánh sáng rơi xuống một mét vuông lá. Trong một giờ, lá làm ra vài gam đường từ carbon dioxide và nước, và gần như toàn bộ năng lượng rốt cuộc thành nhiệt trong không khí 300 K.

1. Làm ra một mol glucose từ khí ấy và nước, cùng với sản phẩm kia là oxygen, thì entropy thay đổi một lượng $209{,}2 + 6\times205{,}2 - 6\times213{,}8 - 6\times70{,}0$ J/K [@nistglucose2026]. Với 3 g glucose thì là bao nhiêu? Khối lượng mol là 180 g/mol.
2. Trong giờ ấy, bề mặt mặt trời ở 5800 K mất bao nhiêu entropy? Không khí được thêm bao nhiêu?
3. Bạn đã vẽ ranh giới ở đâu, và nếu chỉ vẽ ranh giới quanh cái cây thì sai ở chỗ nào?
:::

::: exercise exr:one-clausius-gives-kelvin {level=3 kind=derivation}
@der:one-kelvin-from-clausius đã đi một chiều: một chiếc máy vi phạm câu của Clausius cho ta một chiếc máy vi phạm câu của Kelvin. Hãy đi chiều kia. Giả sử một chiếc máy lấy 30 J từ một nguồn ấm và biến tất cả thành công. Dùng công ấy để chạy một tủ lạnh giữa một nguồn lạnh và *chính* nguồn ấm đó. Vẽ ranh giới quanh cả hai, rồi viết sổ cho từng nguồn.
:::

::: exercise exr:one-ts-to-pv {level=3 kind=computation views=true}
@fig:one-problem-ts-loop vẽ một chu trình của một mol khí có $C_{V,\mathrm{m}} = \frac52R$ trên mặt phẳng $T$ và $S$. Hai kì vẽ bằng đường cong chạy ở thể tích không đổi.

1. Gọi tên bốn kì, và vẽ chu trình trên mặt phẳng $p$ và $V$, với $V = 10$ L ở A.
2. Tính công của một vòng.
3. Tính hiệu suất, nếu toàn bộ nhiệt của hai kì từ A đến B và từ B đến C đến từ nhiên liệu. So sánh với hiệu suất lớn nhất giữa 300 K và 450 K.
4. Nhiệt đi ra từ C đến D lớn đúng bằng nhiệt đi vào từ A đến B. Giả sử một chồng lưới kim loại mảnh giữ nhiệt ấy lại rồi trả về. Khi ấy hiệu suất là bao nhiêu?
:::

::: figure fig:one-problem-ts-loop {fig=p3-04-problem-ts-loop width=0.85}
Chu trình của @exr:one-ts-to-pv. Entropy được tính từ A. Trục $T$ bắt đầu ở 240 K, nên các diện tích tính đến mép dưới của hình không phải là nhiệt.
:::
