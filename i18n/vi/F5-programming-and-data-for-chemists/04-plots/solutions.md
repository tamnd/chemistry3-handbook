---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/04-plots/solutions.md
source_hash: 89a98324
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:from-a-number-to-a-place
1. Theo x, điểm đã đi $(310 - 60)/400 = 0{,}625$ quãng đường, tức là 50 phút. Theo y, nó đã đi lên $(320 - 120)/300 = 0{,}667$ quãng đường, tức là 2,0 mmol/L.
2. Đồ thị lộn ngược. Số đo đầu tiên ở dưới cùng, và các điểm leo lên. Các con số ở vạch chia tăng dần khi đi xuống, và chỉ chúng nói sự thật.
3. Một điểm ảnh là 0,15 s và 0,00083. Hai độ hấp thụ cách nhau 0,0003, tức là một phần ba điểm ảnh. Bức hình không thể cho thấy điều đó. Muốn biết, bạn cần cái bảng.
4. Hãy nhìn các vạch chia của cả hai đồ thị. Nếu cửa sổ hoặc khung khác nhau thì hai độ dốc trên giấy không nói gì về hai phản ứng.
:::

::: answer chk:ticks-that-a-person-likes
1. Bộ B, với bước 2 và bốn vạch chia. Bước 1 của bộ C cần chín vạch, nhiều hơn sáu. Bộ A bắt đầu ở đầu trục và có bước 1,86, nên không đọc được giá trị nào giữa các vạch.
2. 0,05; 0,1; 0,2; 0,5; 1 và 2.
3. Không. Các vạch chia nằm ở những bội số của bước. Trục có thể bắt đầu ở bất cứ chỗ nào nó cần.
4. Nếu các con số đã được nhân với $10^{-3}$ thì khối lượng là 5000 g. Nếu còn phải nhân thì nó là 0,005 g. Hãy viết "$m$ theo kg" hoặc "$m$ theo mg".
:::

::: answer chk:length-place-and-colour
1. Đồ thị 2. Nó cho thấy bốn số đo của Q nằm gần 3 và một số nằm ở 6,4. Trong đồ thị 1, điều này nấp trong một vạch dài hơn, còn trong đồ thị 3 thì nó biến mất, cùng với cái trục.
2. Ta đọc một điểm ở vị trí của nó, và điểm không cần số không. Hơn nữa pH 0 không có nghĩa là "không có acid". Đó là một dung dịch acid mạnh, nên số không ở đây cũng chẳng phải chỗ bắt đầu tự nhiên.
3. Hai cột dài 20 và 10, gấp 2 lần. Hai con số thì gấp 1,25 lần.
4. Ba lần, vì diện tích phải lớn gấp chín.
:::

::: answer chk:bars-that-mean-three-things
1. Độ không đảm bảo của trung bình. $2{,}0/\sqrt{16} = 0{,}50$ mg. Độ lệch chuẩn sẽ đi từ 8 đến 12. Khoảng tin cậy 95 phần trăm sẽ dài gấp chừng 2,1 lần thanh này.
2. $0{,}40/\sqrt{25} = 0{,}08$ mg.
3. Độ lệch chuẩn gần như giữ nguyên, vì phương pháp vẫn phân tán như trước. Ta chỉ biết nó rõ hơn. Độ không đảm bảo của trung bình giảm còn một phần năm.
4. Có. Nếu hai khoảng như thế còn không chạm nhau thì hai trung bình cách nhau xa hơn mức cần thiết (@der:rep-overlap). Chỉ có chiều ngược lại là sai: khi chúng chồng lên nhau, bạn phải tính.
:::

::: answer chk:colours-for-all-eyes
1. Cặp B, xanh lam với 39 và đỏ sẫm với 40. Ở các cặp khác, hai con số cách xa nhau: vàng 97 và xanh lục sẫm 46 ở A, gần như đen và cam nhạt ở C, xanh lục sẫm và xanh lam nhạt ở D.
2. Một đường màu vàng to hơn vẫn có độ sáng 97 trên nền 100. Màu sẫm mới có ích, hoặc một cái nền sẫm.
3. Hãy hỏi các con số ở hai bên cái vòng, và hỏi chú giải. Vàng là màu sáng nhất của cầu vồng, nên ngọn đồi thoai thoải nào cũng có một cái vòng sáng.
4. Bằng một chữ cái ở cuối mỗi đường cong, và bằng nét liền, nét đứt, nét chấm.
:::

## Những bước đầu tiên

::: answer exr:plt-three-points
(a) (140; 95), (260; 170) và (420; 282,5). (b) 0,125 phút và 0,00133 mol/L. (c) 30 phút và 0,10 mol/L.
:::

::: solution exr:plt-three-points
(a) Theo x, một phút có $400/50 = 8$ điểm ảnh. Vậy phút 10 nằm ở $60 + 80 = 140$, phút 25 ở 260 và phút 45 ở 420. Theo y, khung có 300 điểm ảnh cho 0,40 mol/L. 0,30 mol/L là 0,75 quãng đường đi lên: $320 - 0{,}75 \times 300 = 95$. 0,20 mol/L là một nửa đường: 170. 0,05 mol/L là một phần tám: $320 - 37{,}5 = 282{,}5$.

(b) $50/400 = 0{,}125$ phút, tức là 7,5 s. $0{,}40/300 = 0{,}00133$ mol/L.

(c) $(300 - 60)/8 = 30$ phút. $(320 - 245)/300 = 0{,}25$ quãng đường đi lên, và $0{,}25 \times 0{,}40 = 0{,}10$ mol/L.
:::

::: answer exr:plt-two-ranges
(a) 10, 20, 30, 40. (b) Từ 0,002 đến 0,006 với bước 0,001; theo mmol/L đó là 2, 3, 4, 5, 6. (c) Từ 1013,2 đến 1013,9 với bước 0,1.
:::

::: solution exr:plt-two-ranges
(a) $43{,}8/8 = 5{,}5$, nên ta bắt đầu ở 1. Bước 1 cần 44 vạch, bước 2 cần 22 vạch, và bước 5 cần chín vạch: 5, 10 và cứ thế đến 45. Thừa mất một. Bước 10 cần bốn vạch. Một người có lẽ sẽ cho phép chín vạch ở đây. Quy tắc thì làm đúng như được bảo.

(b) $0{,}0056/8 = 0{,}0007$, nên ta bắt đầu ở 0,0001. Các bước 0,0001; 0,0002 và 0,0005 cần 57, 29 và 11 vạch. Bước 0,001 cần năm vạch. Với mmol/L ở trục, các vạch chia là 2, 3, 4, 5 và 6, và không ai phải đếm số không.

(c) $0{,}7/8 = 0{,}09$, nên ta bắt đầu ở 0,01. Các bước 0,01; 0,02 và 0,05 cần 71, 36 và 15 vạch. Bước 0,1 cần tám vạch, và như thế là được phép.

(d) Với bước 3, bạn gặp 30, nhưng không bao giờ gặp 10, 20 hay 40. Ở giữa 12 và 15 là 13,5. Mỗi giá trị cần một phép tính nhỏ, mà phép tính nhỏ thì hay sai.
:::

::: answer exr:plt-name-the-bar
(a) 0,0029 và ±0,0064. (e) Độ không đảm bảo của trung bình, và cùng với nó là khoảng tin cậy 95 phần trăm. Độ lệch chuẩn giữ nguyên.
:::

::: solution exr:plt-name-the-bar
(a) $0{,}010/\sqrt{12} = 0{,}0029$, và $2{,}20 \times 0{,}0029 = 0{,}0064$.

(b) Hai cốc có màu xanh gần như nhau. Cốc thứ nhất cho 72 phần trăm ánh sáng đi qua, cốc thứ hai cho 69 phần trăm. Nếu hai cốc chạm nhau và đứng trên giấy trắng, có thể bạn thấy được. Nếu không thì khó.

(c) Độ hấp thụ tăng theo số phân tử, và $14 \times 0{,}160/0{,}140 = 16$. Vậy một hộp có 14 chấm và hộp kia có 16 chấm, không theo trật tự nào.

(d) Một điểm ở 0,150, với một thanh từ 0,140 đến 0,160. Chú thích có thể là: "Trung bình của 12 cốc từ cùng một chai. Thanh là ± một độ lệch chuẩn của các cốc." Mười hai vòng tròn sẽ nói được nhiều hơn.

(e) Số cốc gấp bốn thì độ không đảm bảo của trung bình còn một nửa: $0{,}010/\sqrt{48} = 0{,}0014$. Khoảng tin cậy 95 phần trăm đi theo nó. Nhưng các cốc vẫn khác nhau như trước.
:::

::: answer exr:plt-axis-label
Chẳng hạn: "nhiệt độ theo °C"; "$c$ theo mol/L" hoặc "$c$ theo mmol/L" với các con số đúng; "độ hấp thụ"; "$c$ theo mol/L" với các vạch chia 0,001; 0,01 và 0,1.
:::

::: solution exr:plt-axis-label
(a) Đó là °C, K hay °F? Và đó là nhiệt độ của bể nước hay của dung dịch? "Nhiệt độ của dung dịch theo °C".

(b) Số 2 có thể là 2000 mol/L, nếu các con số đã được nhân với $10^{-3}$, hoặc là 0,002 mol/L. Chỉ một trong hai có thể có thật trong bình, và điều đó giúp ta. Với khối lượng thì không có gì giúp. "$c$ theo mmol/L" là rõ ràng.

(c) "Tín hiệu" có thể là bất cứ thứ gì một thiết bị đưa ra, chẳng hạn điện áp. Độ hấp thụ có tên mà không có đơn vị, nên "độ hấp thụ" là đủ.

(d) Logarit nào, và của cái gì? Đó là logarit cơ số mười của con số tính theo mol/L, nhưng người ta phải đoán. Hãy viết chính các nồng độ ở vạch chia, như trong @fig:plt-log. Khi ấy ai cũng đọc được, mà trục vẫn như cũ.
:::

## Thêm một ý nữa

::: answer exr:plt-inverse
(a) $v = \text{lo} + (p - a)/(b - a) \times (\text{hi} - \text{lo})$, một thang đo từ $[a, b]$ đến $[\text{lo}, \text{hi}]$. (b) 41 s và 0,138. (c) Hai chữ số cho thời gian và ba cho độ hấp thụ, chữ số cuối không chắc. (e) Nó chỉ đúng ở $v = \text{hi}$.
:::

::: solution exr:plt-inverse
(a) Trừ $a$: $p - a = \dfrac{v - \text{lo}}{\text{hi} - \text{lo}}(b - a)$. Chia cho $b - a$: $\dfrac{p - a}{b - a} = \dfrac{v - \text{lo}}{\text{hi} - \text{lo}}$. Dòng này nói rằng hai phần đường bằng nhau. Nhân với $\text{hi} - \text{lo}$ rồi cộng $\text{lo}$. Kết quả có dạng của @eq:plt-scale, với $a$ và $b$ ở chỗ của $\text{lo}$ và $\text{hi}$, và ngược lại.

(b) $0 + (333 - 60)/400 \times 60 = 40{,}95$ s. $(155 - 320)/(20 - 320) = 0{,}55$, và $0{,}55 \times 0{,}25 = 0{,}1375$.

(c) Một điểm ảnh là 0,15 s và 0,0008. Vậy thời gian là 41,0 s, xê dịch 0,2 s, và độ hấp thụ là 0,138, xê dịch 0,001. Chữ số thứ tư của 0,1375 không đáng nói đến.

(d) Điểm giữa trục là $10^{-1{,}5} = 0{,}032$ mol/L. Công thức nói 0,5 mol/L, lớn gấp 16 lần. Nó chỉ đúng cho thang đo thẳng. Hãy dùng nó để tính logarit, rồi mới tính con số.

(e) Phần đường sai là một chia cho phần đường đúng. Ở $v = \text{hi}$ cả hai đều bằng 1, nên một bài kiểm thử ở đầu trên vẫn xanh. Ở giữa, quy tắc sai cho 2 thay vì 0,5, nằm xa ngoài khung. Ở $v = \text{lo}$ nó chia cho số không. Hãy kiểm thử ở cả hai đầu và ở một chỗ nằm giữa.
:::

::: answer exr:plt-log-scale
(a) $p = 60 + 400\,(\log c + 3)/3$, với $c$ theo mol/L. (b) 233,5 và 273,6. (c) 40,1 điểm ảnh. (d) 0,35 mol/L. (e) Hệ số 1,017.
:::

::: solution exr:plt-log-scale
(a) Logarit của hai đầu là −3 và 0. Phần đường là $(\log c - (-3))/(0 - (-3)) = (\log c + 3)/3$, và khung có 400 điểm ảnh, bắt đầu ở 60.

(b) $\log 0{,}02 = -1{,}699$, phần đường là 0,434, và $60 + 173{,}5 = 233{,}5$. $\log 0{,}04 = -1{,}398$, phần đường là 0,534, và điểm ảnh là 273,6.

(c) $\log 2c = \log 2 + \log c$. Vậy $p(2c) - p(c) = 400 \times \log 2/3 = 40{,}1$ điểm ảnh, và $c$ đã rút khỏi biểu thức. Câu (b) cũng khớp: $273{,}6 - 233{,}5 = 40{,}1$.

(d) Phần đường là $340/400 = 0{,}85$. Khi ấy $\log c = 0{,}85 \times 3 - 3 = -0{,}45$ và $c = 0{,}35$ mol/L.

(e) $10^{3/400} = 1{,}017$, vậy một điểm ảnh là 1,7 phần trăm, ở mọi chỗ. Trên trục kia, một điểm ảnh là 0,0025 mol/L. Ở 0,002 mol/L, như thế còn lớn hơn cả con số, và không phân biệt được 0,002 với 0. Trục logarit tốt như nhau ở mọi chỗ, còn trục thường thì tốt ở gần đầu trên.
:::

::: answer exr:plt-newspaper
(a) Gấp 9 lần. (b) 3,3 phần trăm. (e) 98 cho 102 và 100.
:::

::: solution exr:plt-newspaper
(a) Trục bắt đầu ở 24,0. Hai cột dài 0,1 và 0,9, và $0{,}9/0{,}1 = 9$.

(b) $24{,}9/24{,}1 = 1{,}033$, vậy là 3,3 phần trăm trong 28 năm.

(c) Trục không có tên và không có đơn vị. Các năm 1995, 2005, 2015, 2020, 2022 và 2023 nằm cách đều nhau, dù thật ra chúng cách nhau 10, 10, 5, 2 và 1 năm. Dòng tít bảo bạn phải thấy gì trước khi bạn kịp nhìn. Không ai nói một giá trị đơn lẻ được biết rõ đến đâu, hay đã lấy bao nhiêu mẫu.

(d) @fig:plt-newspaper-good là một cách. Các điểm nằm ở đúng năm của chúng, và trục có tên cùng đơn vị. Chúng tôi cho nó bắt đầu ở 0, vì người nào có nước máy làm từ con sông ấy thì muốn biết trong đó có bao nhiêu. Nếu câu hỏi là nitrate có tăng không thì một cửa sổ từ 23 đến 26 mg/L với các điểm cũng công bằng, cùng với độ không đảm bảo của một giá trị.

(e) Với $f = 2l - h$, hai chiều dài là $h - f = 2h - 2l$ và $l - f = h - l$. Chiều dài thứ nhất gấp đôi chiều dài thứ hai, dù $h$ và $l$ là gì. Với 102 và 100, ta được $f = 200 - 102 = 98$. Đó chính là cái sàn của công ty ở trang đầu.

::: figure fig:plt-newspaper-good {fig=f5-04-answer-newspaper width=1}
Sáu giá trị của con sông vẽ thành điểm, ở đúng năm của chúng.
:::
:::

::: answer exr:plt-points-or-bars
(a) Cột từ số không, hoặc điểm xếp theo thứ tự lớn nhỏ. (b) Điểm. (c) Điểm hoặc một nét mảnh. (d) Từng cặp điểm, mỗi cặp nối bằng một nét. (e) Không cần đồ thị. (f) Cột đếm số viên thuốc.
:::

::: solution exr:plt-points-or-bars
(a) Với những lượng như thế, số 0 là chỗ bắt đầu tự nhiên, và câu hỏi là gấp mấy lần. Cột bắt đầu từ số không cho thấy điều đó (@law:plt-bar-from-zero).

(b) Có tám số đo, vậy hãy vẽ tám điểm trong hai cột dọc, với trung bình là những vạch ngắn.

(c) 3600 số đo nằm sát nhau đến mức trông như một đường. Ở đây một nét mảnh là công bằng, vì máy đã đọc từng giây và không có gì nấp giữa các điểm.

(d) Câu hỏi là có phải mẫu *nào* cũng tốt lên không. Hãy nối hai điểm của từng mẫu. Hai cột với hai trung bình sẽ giấu đi một mẫu đã xấu đi.

(e) Một con số là một câu, không phải một đồ thị.

(f) Không ai nhìn được 2000 điểm riêng rẽ trong một cột dọc. Hãy chia khối lượng thành những bước nhỏ, và vẽ một cột cho số viên thuốc trong mỗi bước. Các cột này bắt đầu ở số không. Ở đây bạn thấy ngay có một đám hay hai đám.
:::

::: answer exr:plt-text-plot
(b) Một dấu sao ở cột 60, và một dấu sao ở cột 0. Không có lời cảnh báo nào. (c) Các dấu sao nằm ở các cột 30, 25, 21, 18, 15, 13, 11, 10, 9 và 8. (d) 1 °C.
:::

::: solution exr:plt-text-plot
(a) Quy tắc cho một con số như 32,6, mà không có cột 32,6. `math.Round` lấy cột gần nhất. Không có nó thì `int` cắt bỏ phần thập phân, và 32,6 thành 32.

(b) 0,30 nằm ngoài đầu thang đo, và quy tắc cho cột 60. Chương trình in dấu sao ở đó, bên ngoài khung đã định, và không nói gì. Số đo 0 cho một dấu sao ngay sau vạch dọc. Số đo −0,01 cũng vậy, vì một vòng lặp phải chạy −2 lần thì không chạy lần nào. Phương thức `fault` của chương trình kia sẽ từ chối cả 0,30 lẫn −0,01.

(c) Hai độ là một cột. 80 °C là cột $(80 - 20)/2 = 30$, 70 °C là 25, và cứ thế đến 36 °C là 8. Các dấu sao đi sang trái, lúc đầu nhanh rồi sau chậm dần.

(d) Nhiều nhất nửa cột, tức là 1 °C.

(e) Trong phòng khoảng 20 °C, và trà không thể nguội hơn thế. Vậy khoảng cách tính từ cột đầu tiên cho biết trà còn ấm hơn căn phòng bao nhiêu. Làm vậy là được, vì ta đọc một dấu sao ở vị trí của nó. Chỉ cần nói điều ấy trong chú thích.
:::

::: answer exr:plt-rainbow-map
(b) Con số giảm dần, không nhảy. (c) Từ các màu: màu vàng sáng hơn những màu bên cạnh. (d) Chẳng hạn 30, 42, 60, 78 và 90, và hộp không có phẩm màu là hộp sáng nhất.
:::

::: solution exr:plt-rainbow-map
(a) Một vết tròn màu xanh, đậm ở giữa, nhạt dần ra ngoài. Không có đường nào chạy quanh nó.

(b) 10, 8, 5, 2, 0. Con số nhỏ dần từ hộp này sang hộp kia. Ở lưng chừng đồi, các bước lớn hơn ở đỉnh hay ở chân đồi, và không có đường biên nào.

(c) Từ các màu của bản đồ. Trong @fig:plt-rainbow, chỗ sáng nhất nằm ở khoảng lưng chừng đồi, nơi màu đi từ xanh lơ qua xanh lục đến vàng. Mắt coi chỗ sáng cạnh chỗ tối là một đường biên. Hãy in bản đồ ra màu xám, và cái vòng còn rõ hơn nữa.

(d) Từ 0 đến 10 chấm có 60 bước độ sáng, vậy mỗi chấm là 6. Với quy ước "nhiều phẩm màu hơn thì tối hơn", độ sáng là $90 - 6 \times 10 = 30$, rồi 42, 60, 78 và 90. Trông nó giống chính cái khay. Chiều ngược lại cũng được, nếu chú giải nói rõ.
:::

## Xa hơn một bước

::: hint exr:plt-make-two-groups
Với (a), hãy viết ra bốn khoảng cách đến trung bình, bình phương chúng rồi cộng lại. Với (b), hãy nhìn $y_i - 10$ trước. Cộng tất cả các số ấy lại thì bạn được gì?
:::

::: answer exr:plt-make-two-groups
(a) $d = \sqrt{3} = 1{,}73$. (c) 8,53; 9,02; 9,51 và 12,94.
:::

::: solution exr:plt-make-two-groups
(a) Bốn khoảng cách là $-d, -d, d, d$, và bình phương của chúng cộng lại được $4d^2$. Độ lệch chuẩn là $\sqrt{4d^2/3}$, và nó phải bằng 2. Vậy $d^2 = 3$, và các số đo là 8,27; 8,27; 11,73 và 11,73.

(b) $y_i - 10 = 2(x_i - \bar{x})/s$. Các khoảng cách $x_i - \bar{x}$ cộng lại bằng 0, và các số $y_i - 10$ cũng vậy. Do đó trung bình của các $y_i$ là 10. Mỗi khoảng cách đã được nhân với $2/s$. Vậy độ lệch chuẩn cũng được nhân với $2/s$, và nó thành $s \times 2/s = 2$.

(c) Trung bình của 1, 2, 3, 10 là 4. Các khoảng cách −3, −2, −1 và 6 có bình phương là 9, 4, 1 và 36, và $s = \sqrt{50/3} = 4{,}08$. Mỗi khoảng cách được nhân với $2/4{,}08 = 0{,}490$ rồi cộng vào 10: 8,53; 9,02; 9,51 và 12,94.

(d) Ở một nhóm có hai chỗ có vòng tròn, chỗ nào cũng là hai vòng trùng nhau, ở 8,27 và 11,73. Ở nhóm kia, ba vòng nằm sát nhau dưới 10, và một vòng nằm cao hẳn lên trên. Cái cột bên cạnh cả hai nhóm dừng ở 10 và có một vạch từ 8 đến 12.

(e) Bạn không biết có bao nhiêu đám, không biết có số đo nào nằm xa các số khác không, cũng không biết có bao nhiêu số đo. Theo (b), danh sách *nào* cũng đưa về được hai con số này. Vậy hai con số ấy không loại trừ được hình dạng nào cả.
:::

::: hint exr:plt-how-many-points
Một chấm 1 mm phủ chừng ba phần tư milimét vuông. Với (d), hãy hỏi giữa hai chấm của người bạn có bao nhiêu thời gian.
:::

::: answer exr:plt-how-many-points
(a) 12 000. (b) Khoảng 7000 đến 9000, và một phần mười là khoảng 700 đến 900. (c) 120. (d) Năm lần thì được một lần. (e) 0,17 mm.
:::

::: solution exr:plt-how-many-points
(a) $20 \times 60 \times 10 = 12\,000$.

(b) Khung có $100 \times 70 = 7000\ \mathrm{mm^2}$. Chia thành những ô 1 mm thì có chỗ cho 7000 chấm. Một phần mười của khung là $700\ \mathrm{mm^2}$. Một chấm phủ $0{,}79\ \mathrm{mm^2}$, nên đó là 890 chấm nếu không chấm nào đè lên chấm nào. Từ 700 đến 900 là câu trả lời tốt.

(c) $12\,000/100 = 120$. Chúng nằm đè lên nhau, và không ai thấy được có bao nhiêu.

(d) Các chấm của bạn ấy cách nhau 10 s, vì 100 số đo mất 10 s. Một đỉnh dài 2 s lọt vào giữa chúng trong bốn trên năm trường hợp. Đã mất cái gì? Mất cái đỉnh, và mất luôn cái tin rằng có thứ đã bị bỏ ra.

(e) $2/1200 \times 100 = 0{,}17$ mm, mảnh hơn nét của nhiều cây bút. Với mỗi cột điểm ảnh của bức hình, hãy vẽ một nét đứng mảnh từ số đo nhỏ nhất đến số đo lớn nhất rơi vào cột ấy. Như vậy dù chỉ một số đo cao cũng để lại dấu. Riêng cho cái đỉnh, hãy vẽ một đồ thị thứ hai với cửa sổ dài một phút.
:::

::: hint exr:plt-oxygen-two-ways
Per meg nghĩa là "trong một triệu". Với (b) và (c), bạn chỉ cần chiều dài của trục theo per meg và theo điểm ảnh.
:::

::: answer exr:plt-oxygen-two-ways
(a) 737,2 per meg, 0,074 phần trăm. (b) 246 điểm ảnh. (c) 0,22 điểm ảnh. (e) 16,0 per meg mỗi năm trước năm 2000 và 23,7 sau đó.
:::

::: solution exr:plt-oxygen-two-ways
(a) $845{,}7 - 108{,}5 = 737{,}2$ per meg. Đó là 737 phân tử trong mỗi triệu phân tử, tức là 0,074 phần trăm.

(b) $737{,}2/900 \times 300 = 246$ điểm ảnh. Đường ấy đi gần từ trên cùng xuống dưới cùng.

(c) $737{,}2/1\,000\,000 \times 300 = 0{,}22$ điểm ảnh. Đường ấy nằm ngang, và không mắt nào thấy được nó đang xuống.

(d) Với người thứ nhất, hãy đưa đồ thị có toàn bộ oxygen. Sự mất đi trong 34 năm chưa đến một điểm ảnh, và sẽ không ai hết không khí để thở vì chuyện này. Với người thứ hai, hãy đưa cửa sổ từ −900 đến 0. Không đồ thị nào là lời nói dối, vì mỗi cái trả lời câu hỏi của riêng nó. Sẽ là nói dối nếu đưa đồ thị nằm ngang cho người thứ hai và nói: "Nhìn này, chẳng có gì xảy ra." Lượng oxygen bị thiếu đã đi vào carbon dioxide và nước. Trong không khí có rất ít carbon dioxide, nên với nó đây là một phần tăng lớn.

(e) Trước: $(252{,}7 - 108{,}5)/9 = 16{,}0$ per meg mỗi năm. Sau: $(845{,}7 - 252{,}7)/25 = 23{,}7$ per meg mỗi năm. Bây giờ oxygen mất đi nhanh gấp khoảng một lần rưỡi lúc trước.
:::

::: hint exr:plt-lightness
Trước hết chia cho 255, rồi cộng 0,055, chia cho 1,055 và lấy luỹ thừa 2,4. Với (e), ba số bằng nhau có cùng một phần ánh sáng, và ba hệ số nhân cộng lại bằng 1.
:::

::: answer exr:plt-lightness
(a) 0,791 và 0,347; độ sáng 71. (b) 46. (c) Có; màu xanh lam. (d) 85 cho cả ba. (e) 94.
:::

::: solution exr:plt-lightness
(a) $230/255 = 0{,}902$, và $((0{,}902 + 0{,}055)/1{,}055)^{2{,}4} = 0{,}791$. $159/255 = 0{,}624$ cho 0,347. Tổng là $0{,}2126 \times 0{,}791 + 0{,}7152 \times 0{,}347 = 0{,}416$. Căn bậc ba là 0,747, và $116 \times 0{,}747 - 16 = 71$.

(b) $0{,}7152 \times 0{,}168 + 0{,}0722 \times 0{,}445 = 0{,}152$. Căn bậc ba là 0,534, và độ sáng là 46.

(c) Hai màu cách nhau 25, nên trong màu xám vẫn phân biệt được. Giấy có 100. Màu xanh lam cách nó 54 còn màu cam chỉ cách 29, vậy màu xanh lam dễ thấy hơn. Hãy cho màu cam nét to hơn.

(d) $(255 + 0 + 0)/3 = 85$, và với xanh lục hay xanh lam cũng thế. Máy in của bạn ấy sẽ biến cả ba thành cùng một màu xám. Mắt thì thấy xanh lục đầy đủ sáng hơn xanh lam đầy đủ rất nhiều. Quy tắc của bạn ấy đếm con số chứ không đếm ánh sáng.

(e) Các hệ số nhân cộng lại bằng 1, nên tổng chính là phần ánh sáng. Để có độ sáng 40, nó phải là $((40 + 16)/116)^3 = 0{,}1125$. Số 94 có phần ánh sáng 0,112, và đó là độ sáng 40. Các số 80, 110 và 128 cho 34, 46 và 54. Số ở giữa thang, 128, đối với mắt không phải màu xám chính giữa, nhưng cũng gần.
:::

::: hint exr:plt-polite-letter
Trong cả hình có bao nhiêu số đo? Với lá thư, hãy bắt đầu bằng một điều hay trong bài báo, và nói thật lòng.
:::

::: answer exr:plt-polite-letter
Điều có thể làm đổi kết luận: trục bắt đầu từ 80, những vạch không có tên và ba số đo phía sau mỗi cột. Một hình tốt có sáu điểm.
:::

::: solution exr:plt-polite-letter
(a) *Có thể làm đổi kết luận:* Trục bắt đầu ở 80, nên hai cột dài 4 và 12. Phương pháp mới trông tốt gấp ba, trong khi các con số là 84 và 92, gấp 1,10 lần. Không ai biết các vạch là gì. Nếu chúng là độ không đảm bảo của trung bình thì các số đo phân tán gấp 1,7 lần như thế. Ba số đo cho mỗi phương pháp là ít, và hình không cho thấy chúng. Chú thích cho một số $p$, nhưng không cho hiệu số, cũng không cho khoảng tin cậy của nó.

*Chỉ là chuyện dễ đọc hay khó đọc:* ở trục không có chữ nào, màu đỏ và màu xanh lục mà không có dấu hiệu thứ hai, chú giải nằm ở bên cạnh thay vì tên nằm ở dưới.

(b) Hai cột dọc, mỗi cột ba điểm, vậy là sáu dấu, với những vạch ngắn cho trung bình. Trục ghi chẳng hạn "hiệu suất theo phần trăm". Khi đã vẽ điểm thì trục không cần bắt đầu ở số không. Tên nằm ở dưới các cột. Chú thích nói có bao nhiêu số đo, và cho hiệu số cùng khoảng tin cậy 95 phần trăm của nó.

(c) Một lá thư có thể như sau:

"Kính gửi các tác giả, phương pháp mới bớt được hai bước, và chúng tôi mong thấy nó được in. Chúng tôi có một đề nghị, và nó liên quan đến hình. Xin hãy vẽ ba số đo của mỗi phương pháp thành điểm thay cho cột, và ghi tên đại lượng cùng đơn vị của nó ở trục. Trục bắt đầu ở 80, nên một cột trông cao gấp ba cột kia, trong khi các con số khác nhau một phần mười. Xin hãy nói trong chú thích các vạch nhỏ là gì. Xin cho hiệu số của hai phương pháp cùng khoảng tin cậy 95 phần trăm của nó, vì người đọc cần biết nó lớn bao nhiêu chứ không chỉ một số $p$. Với một số người đọc, màu đỏ và màu xanh lục trông giống nhau, nhưng nếu tên nằm ở dưới các cột thì quý vị không cần màu nào cả. Nếu khi ấy sự khác nhau vẫn rõ, hình này sẽ thuyết phục được nhiều người hơn bây giờ."

(d) Không có câu trả lời duy nhất. Một câu có "quý vị đã quên" có thể thành một câu có "người đọc không thấy được". Nó nói cùng một điều, nhưng nói về cái hình.
:::
