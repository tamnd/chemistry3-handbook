---
title: Lời giải
source: content/Q2-computational-chemistry/07-too-many-shapes/solutions.md
source_hash: "a2579490"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnf-count
1. Propane không có liên kết nào được tính, nên có một lựa chọn. Ethanol có một, là liên kết giữa carbon và oxygen, vì nguyên tử hydrogen của nhóm $\ce{OH}$ có thể đứng ở ba chỗ. Hexane có ba, nên có 27 lựa chọn.
2. Không. Trong $a{+}a$, chỗ gập ở giữa, và đọc từ hai đầu đều như nhau. Trong $+aa$, chỗ gập ở một đầu, và từ phía bên kia thì từ ấy là $aa+$. Vậy đây là hai hình dạng, còn $+aa$ và $aa+$ là một.
3. Butane có một liên kết được tính, nên nhiều nhất là ba thung lũng. Chín nghĩa là cùng những thung lũng ấy đã được đếm nhiều lần. Có lẽ các nhóm $\ce{CH3}$ đã quay bị coi là hình dạng mới, hoặc giới hạn cho chữ "bằng nhau" quá chặt.
:::

::: answer chk:cnf-curves
1. A là trường lực không có số hạng cho góc xoay. Nó chỉ có lực đẩy và lực hút giữa các nguyên tử, và ngọn đồi của nó ở 120° thấp quá nhiều. B là đường cong được khớp với các phép đo. C là số hạng đơn: mọi ngọn đồi của nó bằng nhau, và mọi thung lũng đều ở số không.
2. Hai thung lũng, ở 180° và gần 65°. Ngọn đồi giữa chúng, ở 120°, cho biết tốc độ.
3. Thung lũng không ở 60°. Theo hai phương pháp rẻ của chúng tôi, nó nằm ở 65° và 66°. Vậy sai số là khoảng 5 độ. Năng lượng ở 60° chỉ cao hơn 0,3 kJ/mol, nhưng ở đó phân tử bị giữ bằng tay, và vẫn còn lực.
:::

::: answer chk:cnf-stop
1. Với A. Hình dạng mới cuối cùng của nó đến ở lần thử 22, và 78 lần thử sau đó không cho gì mới. B vẫn tìm ra hình dạng mới cho đến cuối, nên danh sách của nó chưa đủ.
2. Đi tiếp. Quy tắc về những cái chỉ thấy một lần cho $8/80 = 10$ phần trăm, là tỉ lệ các lần thử sẽ gặp một thứ mới (@sec:cnf-missed). Một số trong 12 cái có lẽ cũng bằng nhau, nên hãy so lại chúng.
3. "Đây là điểm thấp nhất của thung lũng này. Lần chạy không nói gì về thung lũng bên cạnh."
:::

::: answer chk:cnf-shares
1. Các trọng số là 1 cho P, $2 \times 0{,}668 = 1{,}34$ cho Q và $4 \times 0{,}199 = 0{,}80$ cho R, cộng lại là 3,13. Vậy P có 32 phần trăm, Q có 43 và R có 25. Hình dạng thấp nhất không phải là hình dạng có phần lớn nhất, vì nó chỉ có một lần.
2. Không gì cả. Một phần chỉ phụ thuộc vào các hiệu số.
3. Phần của hình dạng này, các hình dạng khác cùng moment lưỡng cực của chúng, và nhiệt độ. Chất khí có một trung bình.
:::

::: answer chk:cnf-alanine
1. Ứng viên B, hình dạng IIa. Sai số lớn nhất của nó là 1,1 phần trăm. Với ứng viên A thì là 4,9 phần trăm. Hãy nhìn cả ba con số: nếu chỉ có con số thứ ba thì khó phân biệt hai ứng viên.
2. Nhiều hình dạng hơn, nếu khí nguội nhanh đến mức các góc xoay chậm không kịp có thời gian. Ít hơn, nếu các nguyên tử nặng hơn đẩy mạnh hơn và đưa được nhiều phân tử hơn qua các con đèo. Trong các chùm khí thật, cả hai đều xảy ra, và chỉ thí nghiệm mới quyết định.
3. Trong protein, alanine là một phần của một mạch, và hai đầu của nó gắn với các hàng xóm. Ở đó nó không có nhóm $\ce{COOH}$ và không có nhóm $\ce{NH2}$. Hình dạng của phân tử tự do trong pha khí không nói gì về nó.
:::

## Bài tập

::: solution exr:cnf-count-chains
(a) Một lựa chọn và một hình dạng. Không liên kết nào của propane được tính, vì liên kết nào cũng kết thúc ở một nhóm $\ce{CH3}$. (b) Ba lựa chọn, hai hình dạng: anti và gauche. (c) $3^3 = 27$ lựa chọn và 10 hình dạng. Các từ là $aaa$, $+aa$, $a{+}a$, $++a$, $+{-}a$, $+a+$, $+a-$, $+++$, $++-$ và $+-+$. Mỗi từ khác là một trong số này đọc từ đầu bên kia, hoặc là ảnh gương của nó. (d) $+{-}a$, $++-$ và $+-+$ bị bỏ ra. Còn lại bảy.
:::

::: solution exr:cnf-five-kilojoule
(a) Thừa số là $\mathrm e^{-5/2{,}479} = 0{,}133$, và phần là $0{,}133/1{,}133 = 12$ phần trăm. (b) $0{,}266/1{,}266 = 21$ phần trăm. (c) Ở 200 K, thừa số là 0,049, và phần là $0{,}099/1{,}099 = 9$ phần trăm. (d) Điều này đúng khi tính chất của hình dạng thứ hai khác hình dạng thứ nhất ít, hoặc khi một sai số bằng 12 hay 21 phần trăm của chỗ khác nhau ấy không quan trọng. Nó sai khi có nhiều hình dạng như vậy, và ở nhiệt độ cao hơn.
:::

::: solution exr:cnf-far-pull-missing
(a) A không có lực hút tầm xa. (b) Mạch càng gập nhiều thì càng nhiều cặp phần của nó nằm gần nhau. Mỗi cặp không hút nhau lại góp thêm vào sai số. (c) A. Nó làm mỗi chỗ gập quá đắt, nên các phân tử duỗi thẳng có phần lớn hơn.
:::

::: solution exr:cnf-same-or-new
(a) Ba năng lượng và ba bộ hằng số khác nhau: 1, cặp 2 và 3, và 4. Nếu tính cả ảnh gương thì trong danh sách có bốn thung lũng, và còn một cái nữa, vì kết quả 4 cũng có một ảnh gương mà cuộc tìm kiếm không tìm ra. (b) Kết quả 2 và 3. Năng lượng và ba hằng số bằng nhau, và các góc xoay có dấu ngược nhau. (c) Các hằng số của chúng khác nhau đến 14 phần trăm, và các góc xoay khác nhau 7°. Hai thung lũng khác nhau có thể tình cờ có năng lượng gần như nhau. (d) Hình dạng 1 có $g = 1$, nếu ảnh gương của nó cũng chính là hình dạng ấy. Cặp 2 và 3 có $g = 2$, và kết quả 4 có $g = 2$.
:::

::: solution exr:cnf-most-stable
(a) "Vì vậy đây là cấu dạng bền nhất" là sai. Các tần số thực chứng minh rằng hình dạng ấy là một thung lũng. (b) $3^6 = 729$. (c) Không. Con số đo được là trung bình trên mọi hình dạng. Một hình dạng có thể tình cờ có giá trị gần như thế, và nhiều hình dạng khác nhau có thể có nó. (d) Ví dụ: "Chúng tôi lấy 500 chỗ xuất phát ngẫu nhiên, và tìm được 140 hình dạng khác nhau với GFN2-xTB. Moment lưỡng cực là trung bình trên các hình dạng, với các phần cho 298 K từ B3LYP-D4/def2-TZVP."
:::

::: solution exr:cnf-half-anti
(b) Chia đôi nghĩa là tổng của các hình dạng cao hơn bằng 1: $g\,\mathrm e^{-E/RT} = 1$. Lấy logarit: $\ln g = E/RT$, vậy $T = E/(R\ln g)$. (c) $T = 2760/(8{,}314 \times 0{,}693) = 479$ K. (d) $\ln 1 = 0$, và $T$ không có giá trị hữu hạn. Với một hình dạng cao hơn, hình dạng thấp luôn có hơn một nửa. Chỉ ở nhiệt độ vô hạn thì hai cái mới bằng nhau. Các hình dạng cao thắng nhờ số lượng, không phải nhờ nhiệt.
:::

::: solution exr:cnf-mean-dipole
(b) Các trọng số là 1, $2 \times 0{,}446 = 0{,}893$ và $0{,}089$, và tổng của chúng là 1,981. Các phần là 50,5; 45,0 và 4,5 phần trăm. Trung bình là $0{,}505 \times 1{,}2 + 0{,}450 \times 3{,}0 + 0{,}045 \times 5{,}0 = 2{,}18$ D. Nó nằm gần 3,0 hơn một chút. (c) Trung bình của $\mu^2$ là 5,90 D², và căn bậc hai của nó là 2,43 D. Trong đó, các giá trị lớn được tính nhiều hơn. (d) Không hình dạng nào. Không có hình dạng 3 thì các phần là 52,8 và 47,2 phần trăm, và trung bình là 2,05 D. Như vậy thiếu 0,13 D, quá nhiều so với 0,1 D. Một hình dạng hiếm có giá trị lớn vẫn đáng kể.
:::

::: solution exr:cnf-how-many-tries
(a) $0{,}94^{36} = 0{,}108$, tức là 11 phần trăm. (b) $\ln 0{,}01/\ln 0{,}94 = 74{,}4$, vậy 75 chỗ xuất phát. (c) $0{,}99^{100} = 37$ phần trăm. (d) Định luật cần xác suất $p$ của một hình dạng trong một lần thử. Với năm thung lũng này, $p$ bằng không hoặc gần bằng không, vì chương trình tạo các chỗ xuất phát không bao giờ đặt nguyên tử hydrogen này ở phía ấy. Thêm những lần thử cùng loại cũng không giúp được. Một cách tạo chỗ xuất phát khác thì giúp được.
:::

::: solution exr:cnf-two-methods-two-crowds
(b) Với giá trị quy chiếu: $1/(1 + 4 \times 0{,}355 + 2 \times 0{,}198 + 4 \times 0{,}0087) = 35{,}1$ phần trăm. Với MMFF94 là 42,4 phần trăm, và với GFN2-xTB là 35,0 phần trăm. Vậy MMFF94 sai 7 trên 100. (c) Với hai chỗ gập như nhau. Giá trị quy chiếu cho $0{,}395/2{,}848 = 13{,}9$ phần trăm, còn GFN2-xTB cho 9,0. Việc trúng số 35,0 một phần là may mắn: một chỗ gập thì quá rẻ, hai chỗ gập thì quá đắt. (d) GFN2-xTB có 2,3 phần trăm, MMFF94 có 1,8, và giá trị quy chiếu là 5,1. Cả hai đều sai xa, và GFN2-xTB gần hơn một chút.
:::

::: solution exr:cnf-energy-or-gibbs
(a) $1/(1 + \mathrm e^{-1{,}5/2{,}479}) = 65$ phần trăm. (b) $1/(1 + \mathrm e^{+1{,}0/2{,}479}) = 40$ phần trăm. (c) Cái tính bằng năng lượng Gibbs. (d) *Chuyển động.* Trong vòng, các phần bị giữ và chỉ đung đưa được một chút. Ở hình dạng mở, chúng đung đưa xa, nên có nhiều chỗ hơn cho cùng một năng lượng. *Sóng.* Bị giữ thì một liên kết quay được trở nên cứng hơn. Số sóng của nó tăng lên, các bậc của nó cao lên, và ở 298 K ít bậc hơn được chiếm. (e) Ở 20 K, entropy đóng góp ít, và năng lượng quyết định, có tính cả chuyển động nhỏ nhất của các phần. Vòng cứng hơn có nhiều chuyển động này hơn. Nếu nó không dùng hết 1,5 kJ/mol, thì khi cân bằng gần như mọi phân tử có hình dạng A.
:::

::: solution exr:cnf-crystal-shape
(a) Chương trình không có gì sai. Chương trình tối ưu hoá đi xuống dốc, và với phân tử tự do, cặp điện tích không phải là một thung lũng, hoặc chỉ là một thung lũng nông. (b) Trong tinh thể, điện tích của các hàng xóm đứng gần nhóm $\ce{NH3+}$ và nhóm $\ce{COO-}$ và giữ lấy chúng. (c) Trong tinh thể, thung lũng sâu ở phía nitơ. Trong phân tử tự do, nó ở phía oxygen, còn chỗ ở nitơ nằm cao hơn, với một ngọn đồi nhỏ hoặc không có đồi nào. (d) Tính phân tử cùng các hàng xóm của nó: cả một tinh thể trong một cái hộp lặp lại (Q4), hoặc một cụm phân tử. Cách kia là giữ nguyên tử hydrogen ở nitơ và nói rõ điều đó.
:::

::: solution exr:cnf-the-crowd-wins
(a) Hình dạng thấp có trọng số 1, và các hình dạng khác có $n$ lần $\mathrm e^{-E/RT}$. Chia cho tổng. (b) $n = \mathrm e^{E/RT}$. Với 5 kJ/mol, đó là $1/0{,}133 = 7{,}5$, vậy tám hình dạng. Với $n = 1000$, năng lượng là $2{,}479 \times \ln 1000 = 17{,}1$ kJ/mol. (c) $-2{,}479 \times \ln(1 + 2{,}66) = -3{,}2$ kJ/mol. (d) Với một mạch dài, tổng của các hình dạng cao gần bằng $3^{n_\mathrm b}\,\mathrm e^{-2n_\mathrm b/2{,}479} = (3 \times 0{,}446)^{n_\mathrm b} = 1{,}34^{n_\mathrm b}$. Nó lớn lên mãi, nên phần của hình dạng duỗi thẳng tiến về không. Điều này thay đổi khi $3\,\mathrm e^{-\varepsilon/RT} = 1$, tức là ở $\varepsilon = RT\ln 3 = 2{,}72$ kJ/mol cho mỗi liên kết. Trong một mạch thật, một liên kết thẳng không tốn gì, nên ngay cả khi ấy phần lớn phân tử vẫn có vài chỗ gập.
:::

::: hint exr:cnf-the-crowd-wins
Ở câu (d), hãy viết $3^{n_\mathrm b}$ và $\mathrm e^{-n_\mathrm b\varepsilon/RT}$ thành một luỹ thừa với số mũ $n_\mathrm b$. Rồi hỏi xem cơ số có lớn hơn 1 không.
:::

::: solution exr:cnf-full-search
(a) $3^{12} = 531\,441$. (b) Với trường lực 7,4 giờ, với GFN2-xTB một năm, với phiếm hàm 182 năm. (c) Một tuần có 168 giờ. Ví dụ: cả 531 441 hình dạng với trường lực, 7 giờ. 5000 cái tốt nhất với GFN2-xTB, 83 giờ. 20 cái tốt nhất với phiếm hàm, 60 giờ. Cộng lại là 150 giờ. (d) Ít nhất 10 đến 15 kJ/mol, tức là hai hoặc ba lần sai số. Nếu cửa sổ quá hẹp, một hình dạng thật ra là tốt bị vứt đi, và không bước nào sau đó đưa nó trở lại. (e) Mọi từ trong đó + và − đứng cạnh nhau. Cũng bỏ một cái trong mỗi cặp bằng nhau khi đọc từ đầu bên kia, và một cái trong mỗi cặp ảnh gương.
:::

::: hint exr:cnf-full-search
Trước hết hãy đổi mọi thứ ra giờ. Rồi đi ngược từ bước chậm nhất: bạn dành cho nó bao nhiêu giờ?
:::

::: solution exr:cnf-share-to-energy
(a) $\Delta G = RT\ln 4{,}0 = 3{,}44$ kJ/mol. (b) Sai số tương đối 10 phần trăm của tỉ số là một sai số $0{,}10 \times 2{,}479 = 0{,}25$ kJ/mol. Logarit làm cho sai số của tỉ số thành nhỏ. Còn phép tính thì phải tìm ra 3 kJ/mol như hiệu của hai con số cỡ hàng trăm nghìn kJ/mol. (c) Khoảng của phép tính đi từ 0,5 đến 2,5, còn phép đo có từ 3,2 đến 3,7. Chúng không khớp nhau. Khoảng hở không lớn, nhưng có lẽ một trong hai sai số được cho quá nhỏ. (d) Mỗi ảnh gương trong hai ảnh có một nửa số phân tử. Tỉ số cho một ảnh là 8, và $\Delta G = RT\ln 8 = 5{,}15$ kJ/mol. (e) Không phải 10 K. Theo công thức Eyring, một con đèo 45 kJ/mol được vượt qua khoảng 80 lần trong một mili giây ở 298 K, 2 lần ở 250 K, và dưới đó thì gần như không bao giờ. Vậy các phần ứng với một nhiệt độ nằm giữa 298 và khoảng 250 K. Năng lượng ở câu (a) thay đổi nhiều nhất là 16 phần trăm.
:::

::: hint exr:cnf-share-to-energy
Với câu (e), hãy dùng @law:pas-eyring để tính xem con đèo được vượt qua bao nhiêu lần trong một mili giây ở 298 K, ở 250 K và ở 200 K.
:::

::: solution exr:cnf-one-group-on-a-ring
(a) Các thừa số là $\mathrm e^{-7{,}3/2{,}479} = 0{,}053$, $\mathrm e^{-5{,}8/2{,}479} = 0{,}096$ và $\mathrm e^{-6{,}3/2{,}479} = 0{,}079$. Các phần là 5,0 phần trăm theo phép đo, 8,8 theo MMFF94 và 7,3 theo GFN2-xTB. (b) Muốn có một trong mười thì cần $RT\ln 9 = 5{,}4$ kJ/mol. Sai số khi ấy là 1,9 kJ/mol so với giá trị đo được. (c) Vòng phải khép lại. Nếu đã cho năm góc xoay thì góc cuối cùng cố định, và phần lớn các lựa chọn hoàn toàn không khép được. Một dạng ghế có các góc xoay +, −, +, −, +, −, và chỉ có hai dạng như vậy. (d) Không. Số chỗ xuất phát kết thúc ở một thung lũng phụ thuộc vào cuộc bốc thăm và vào độ rộng của thung lũng. Ba hình dạng xoắn được 69 trong 200 chỗ xuất phát, mà thừa số của chúng ở 298 K chỉ là $3 \times 10^{-5}$ hoặc nhỏ hơn. Với dạng ghế có nhóm đứng thẳng, $p = 33/200 = 0{,}165$, và $\ln 0{,}01/\ln 0{,}835 = 25{,}5$, nên 26 chỗ xuất phát là đủ.
:::

::: hint exr:cnf-one-group-on-a-ring
Với câu (c), hãy làm một vòng sáu bằng đất nặn hoặc giấy, hoặc nhìn vào dấu của các góc xoay trong một dạng ghế.
:::
