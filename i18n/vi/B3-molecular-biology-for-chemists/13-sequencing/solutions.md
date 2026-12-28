---
title: Lời giải
source: content/B3-molecular-biology-for-chemists/13-sequencing/solutions.md
source_hash: 5fa39644
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các câu tự kiểm tra

::: answer chk:sqc-read-the-ladder
1. 5′-TCAGGATNCTAA-3′. Chữ N thay cho chữ mà bạn không đọc được.
2. Các chữ bạn theo hướng ngược lại: 5′-TTAGNATCCTGA-3′.
3. Chữ nào cũng có chữ chặn của nó, nên phải có những chuỗi kết thúc ở đó. Dễ xảy ra nhất là chúng gấp lại trên chính mình, chạy nhanh hơn mức mà độ dài của chúng cho phép, và nấp dưới vạch kế bên phía dưới. Người ta đọc cả mạch kia nữa và thấy chữ ấy ở đó.
4. Chuỗi nào cũng kết thúc ở chữ G đầu tiên của nó, vì không có chữ G nào khác để nhận. Làn này có một vạch đậm ở chữ thứ 4 và không có gì phía trên.
:::

::: answer chk:sqc-dots
1. Chấm 1 đọc là GATTC, và chấm 2 đọc là CCGAT.
2. Hai văn bản khác nhau có thể nằm gần nhau đến mức máy ảnh coi chúng là một chấm. Nếu chúng bắt đầu bằng cùng một chữ thì lượt đầu tiên trông sạch. Hoặc một phần của đám đông đã lạc nhịp. Ở đây màu thứ hai mạnh ngay lập tức, nên lí do thứ nhất dễ xảy ra hơn.
3. Từ lượt này trở đi, mỗi chấm bị đọc ở chỗ của láng giềng nó. Mọi đoạn đọc có những chữ sai, hoặc không có chữ nào. Vì vậy phải đặt các bức ảnh chồng lên nhau thật cẩn thận trước khi đọc chúng.
4. Một chữ không có nắp sẽ được gắn vào ở chỗ nó khớp, và chữ kế tiếp cũng gắn vào sau nó trong cùng một lượt. Các chuỗi này sẽ chạy trước. Và những chữ không khớp vẫn tranh chỗ ấy, điều này giữ các chữ sai ở ngoài.
:::

::: answer chk:sqc-pore
1. Ít nhất bảy. Nếu cùng một từ năm chữ đến hai lần liền thì bạn sẽ không thấy lần dời ấy.
2. Trong năm bước, từ nằm trong chỗ hẹp vẫn thế. Vậy có chín chữ giống nhau đứng liền, AAAAAAAAA hoặc TTTTTTTTT. Nhưng một lần nghỉ bất thường của protein động cơ với tám chữ giống nhau cũng cho cùng một hình.
3. Nó rộng khoảng 2 nm còn cái lỗ rộng 0,9 nm. Nó không lọt.
4. Trở về phía mà nó đã đến. Các nhóm phosphate mang điện tích âm, và giờ điện áp kéo chúng theo hướng ngược lại.
:::

::: answer chk:sqc-two-orders
1. Không. Chỉ có một đoạn đứng được giữa hai R, và đó là B. A là chỗ bắt đầu và C là chỗ kết thúc.
2. Hai: A R B R C R D và A R C R B R D.
3. Trong văn bản 1, nó không cho biết gì mới về thứ tự. Trong văn bản 2, nó quyết định nếu nó thấy cả hai bên của một R, chẳng hạn đoạn cuối của B, trọn một R và đoạn đầu của C.
4. Chúng cho biết các chữ của R và, từ độ phủ, có khoảng bao nhiêu R: số đoạn đọc rơi lên chúng nhiều gấp mười lần so với một đoạn chỉ xuất hiện một lần. Chúng không cho biết con số chính xác, cũng không cho biết một khác biệt nhỏ nằm trong bản nào của mười bản.
:::

## Những bước đầu tiên

::: answer exr:sqc-read-a-ladder
5′-GCTTAGACCA-3′; khuôn là 5′-TGGTCTAAGC-3′; trong làn A; ở đó có H chứ không có OH.
:::

::: solution exr:sqc-read-a-ladder
1. Chuỗi ngắn nhất kết thúc bằng G, chuỗi kế tiếp bằng C, và cứ thế: 5′-GCTTAGACCA-3′. Phía dưới là đầu 5′.
2. Hãy viết các chữ bạn, CGAATCTGGT, rồi xoay ngược chúng lại: 5′-TGGTCTAAGC-3′.
3. Nấc thứ mười nằm trong làn A. Vậy chữ cuối cùng là A.
4. Ở carbon 3′ có H chứ không có OH. Chuỗi không gắn thêm chữ nào được nữa và đã xong.
:::

::: answer exr:sqc-three-times-over
$6{,}1 \times 10^7$ đoạn đọc; 5,0 phần trăm, 152 triệu chữ; 7,6 triệu; 20.
:::

::: solution exr:sqc-three-times-over
1. $N = cL/l = 3 \times 3{,}055 \times 10^9/150 = 6{,}1 \times 10^7$.
2. $\mathrm{e}^{-3} = 0{,}050$, và $0{,}0498 \times 3{,}055 \times 10^9 = 1{,}52 \times 10^8$ chữ.
3. Giờ thì $c = 6$. $\mathrm{e}^{-6} = 0{,}0025$, và điều này cho $7{,}6 \times 10^6$ chữ.
4. $\mathrm{e}^{3} = 20$ lần. Các đoạn đọc mới rơi như nhau lên các chữ đã đọc và chưa đọc, nên chúng luôn để lại cùng một tỉ lệ của các chữ chưa đọc trong bóng tối.
:::

::: answer exr:sqc-hundred-letters
Một; 37 phần trăm; 0,1 và 90 phần trăm; khoảng Q22.
:::

::: solution exr:sqc-hundred-letters
1. $100 \times 0{,}01 = 1$.
2. $0{,}99^{100} = 0{,}37$.
3. $100 \times 0{,}001 = 0{,}1$ lỗi, và $0{,}999^{100} = 0{,}90$.
4. $(1 - P)^{100} = 0{,}5$ cho $P = 1 - 0{,}5^{0{,}01} = 0{,}0069$, và $Q = -10 \log_{10} 0{,}0069 = 21{,}6$. Vậy hơn Q20 1,6 bậc là đủ để có một nửa số đoạn không lỗi. Muốn chín trong mười đoạn đọc không có lỗi thì cần Q30.
:::

::: answer exr:sqc-read-from-above
Các chữ và thứ tự của chúng đúng, còn hai đầu thì sai; 3′-ACCAGATTCG-5′; không; nó nằm ở phía dưới.
:::

::: solution exr:sqc-read-from-above
1. Sinh viên ấy đã đọc đúng mười chữ của cái thang từ trên xuống dưới. Nhưng phía trên là đầu 3′ của mạch mới. Vậy chỉ có hai đầu là sai.
2. Đổi chỗ số 5 và số 3: 3′-ACCAGATTCG-5′. Đó là cùng một mạch với mạch trong @exr:sqc-read-a-ladder.
3. Mạch kia là 5′-TGGTCTAAGC-3′. Nó bắt đầu bằng TGG chứ không phải ACC. Đọc ngược thì không làm ra các chữ bạn.
4. Ở nơi các chuỗi ngắn nằm. Mọi chuỗi bắt đầu ở đoạn mồi, bằng đầu 5′ của chúng, và chuỗi ngắn nhất đã dừng gần đó nhất.
:::

## Hai ý cùng một lúc

::: answer exr:sqc-e-coli
10,7; 332 000; 211 và 77; 15,4.
:::

::: solution exr:sqc-e-coli
1. $4\,639\,221\, \mathrm{e}^{-c} < 100$ cho $c > \ln 46\,392 = 10{,}74$.
2. $10{,}74 \times 4\,639\,221/150 = 3{,}3 \times 10^5$ đoạn đọc.
3. $4\,639\,221\, \mathrm{e}^{-10} = 211$ và $4\,639\,221\, \mathrm{e}^{-11} = 77$.
4. $c > \ln 4\,639\,221 = 15{,}4$. Đó là trung bình một chữ chưa đọc: có những lần đọc như thế không để lại chữ nào, những lần khác để lại hai hoặc ba chữ. Và phép tính coi mọi chỗ đều dễ đọc như nhau, mà thật ra không phải thế.
:::

::: answer exr:sqc-vote-of-seven
$1{,}9 \times 10^{-4}$; $3{,}4 \times 10^{-7}$ và $2{,}7 \times 10^{-3}$; 0,28, 0,0005 và 3,9; các lỗi không độc lập với nhau.
:::

::: solution exr:sqc-vote-of-seven
1. Ít nhất bốn trong bảy đoạn sai:
$$ \binom{7}{4} \qty{0.05}{}^4 \times \qty{0.95}{}^3 + \binom{7}{5} \qty{0.05}{}^5 \times \qty{0.95}{}^2 + \binom{7}{6} \qty{0.05}{}^6 \times \qty{0.95}{} + \qty{0.05}{}^7 = \qty{1.9}{} \times 10^{-4} . $$
2. Cùng phép tính ấy với 0,01 cho $3{,}4 \times 10^{-7}$, và với 0,1 thì cho $2{,}7 \times 10^{-3}$. Số hạng đầu tiên nặng nhất: lỗi trong một đoạn đọc ít đi mười lần thì lỗi trong cuộc bỏ phiếu ít đi gần mười nghìn lần.
3. Nhân với 1431: 0,28, 0,0005 và 3,9 chữ.
4. Các luỹ thừa $0{,}05^4$ đúng khi một đoạn đọc không biết gì về đoạn kế tiếp. Với một điểm yếu chung, cả bảy cùng sai một lúc, và cuộc bỏ phiếu sai nhiều như một đoạn đọc.
:::

::: answer exr:sqc-two-peaks
Ở chỗ 8, cộng lại là 101; một bản có A ở đó và bản kia có G; 15, và khoảng 2 trên $10^9$; từ đó trở đi, hầu như chỗ nào cũng có hai đỉnh.
:::

::: solution exr:sqc-two-peaks
1. Ở chỗ 8 có A với 52 và G với 49. Cộng lại, chúng cao bằng một đỉnh bình thường.
2. Cả hai bản đều là khuôn trong cùng một ống, mỗi bản cho một nửa số chuỗi. Ở các chỗ khác, hai bản giống nhau. Ở chỗ 8, một bản có A và bản kia có G. Vậy đây không phải là lỗi của cái máy, và câu trả lời đúng có *hai* chữ. Một khác biệt như thế có ý nghĩa gì, hay có ý nghĩa gì không, thì đường ghi không nói.
3. Khoảng 15. Cả 30 đoạn từ cùng một bản: $2 \times 0{,}5^{30} = 1{,}9 \times 10^{-9}$. Với năm đoạn đọc thì là $2 \times 0{,}5^5 = 0{,}06$. Vì thế người ta nhìn một chỗ của một người bằng nhiều đoạn đọc.
4. Các đỉnh của hai bản sẽ lệch nhau một chữ. Ở mỗi chỗ tiếp theo sẽ có hai đỉnh, trừ những chỗ mà hai chữ láng giềng tình cờ giống nhau.
:::

::: answer exr:sqc-ten-in-a-pore
22 ms và 89 số đọc; 11 và 9; năm chữ; không.
:::

::: solution exr:sqc-ten-in-a-pore
1. $10/450 = 0{,}0222$ s, và $0{,}0222 \times 4000 = 89$ số đọc.
2. Mạch chậm cần $22{,}2/0{,}9 = 24{,}7$ ms, và chương trình đếm được $24{,}7 \times 0{,}45 = 11{,}1$ chữ. Mạch nhanh cần 20,2 ms và cho 9,1 chữ.
3. $0{,}1\, n < 0{,}5$ cho $n < 5$. Đến bốn chữ thì việc đếm còn chắc, còn ở năm chữ thì nó đứng sát mép.
4. Không. Thời gian đã được biết đủ tốt rồi, đến khoảng một phần 90. Cái không ai biết là *tốc độ*.
:::

::: answer exr:sqc-two-thousand-pores
0,94 giờ; 28 giờ; $3{,}3 \times 10^6$, tấm có các chấm; các đoạn đọc dài.
:::

::: solution exr:sqc-two-thousand-pores
1. $2000 \times 450 = 9{,}0 \times 10^5$ chữ mỗi giây. $3{,}055 \times 10^9/9{,}0 \times 10^5 = 3400$ s, tức 0,94 h.
2. $30 \times 0{,}94 = 28$ h. Các tấm thật cần lâu hơn, vì có những lỗ im bặt, và các lỗ đứng trống giữa hai mạch.
3. $1{,}5 \times 10^{11}$ chữ trong $150 \times 300 = 45\,000$ s là $3{,}3 \times 10^6$ chữ mỗi giây. Các chấm nhanh gấp gần bốn lần.
4. Nó đọc được hàng nghìn chữ của một mạch trong một lần, nên nó vượt qua được một đoạn lặp. Nó cũng cho những chữ đầu tiên sau vài giây, còn các chấm chỉ cho những đoạn đọc trọn vẹn vào cuối 12,5 giờ.
:::

::: answer exr:sqc-close-the-gap
Các đoạn đọc 700 và 2000 chữ quyết định; 211 đoạn đọc không dạy gì về thứ tự; 502 chữ.
:::

::: solution exr:sqc-close-the-gap
1. Đoạn 150 chữ nằm bên trong R, và nó có thể đến từ bất kì đoạn nào trong ba đoạn R. Đoạn 400 chữ đi từ B vào R và nói rằng R đứng sau B, điều đã biết. Đoạn 700 chữ bắt đầu trong B, đi ngang trọn một R và kết thúc trong C. Đoạn 2000 chữ bắt đầu trong A và đi ngang R, B, R và một phần của C.
2. Hai đoạn cuối. Mỗi đoạn thấy được cái gì đứng *phía sau* đoạn R theo sau B: đó là C chứ không phải D. Vậy thứ tự thứ nhất là đúng.
3. Một đoạn đọc 150 chữ có $500 - 150 + 1 = 351$ chỗ bên trong một R. Với độ phủ 30, cứ năm chữ thì có một đoạn đọc bắt đầu, vì $150/30 = 5$. Điều này cho 70 đoạn đọc cho mỗi R và 211 cho cả ba. Bạn biết các chữ của R rất chắc, và không biết gì về thứ tự.
4. Nó phải có một chữ ở mỗi bên của R: $500 + 2 = 502$. Chữ đứng trước R cho biết đó là đoạn R sau A, B hay C, nếu các đoạn này kết thúc bằng những chữ khác nhau. Chữ đứng sau cho biết cái gì theo sau. Nhưng một chữ duy nhất có thể là chữ sai, nên người ta muốn có nhiều hơn ở cả hai bên.
:::

::: answer exr:sqc-rare-or-always
Một nấc; không có gì đọc được; loại trên tấm kính; các chấm nhìn khi nào, còn cái thang nhìn ở đâu.
:::

::: solution exr:sqc-rare-or-always
1. Mọi chuỗi sẽ kết thúc ở chữ đầu tiên: một nấc trong một làn.
2. Trong mỗi lượt, gần như mọi chuỗi của chấm sẽ chạy tiếp không dừng, xa đến đâu thì đến. Chỉ một trong 500 chuỗi dừng lại và mang màu, mỗi chuỗi ở một chỗ khác. Chấm sẽ sáng bằng mọi màu.
3. Loại trên tấm kính, vì *cùng* chuỗi ấy phải đi tiếp trong lượt sau. Trong cái thang, mỗi chuỗi chỉ cần cho một nấc duy nhất và có thể kết thúc vĩnh viễn.
4. Các chấm nhìn cùng những chuỗi ấy hết lượt này đến lượt khác, nên thời gian cho biết chỗ của chữ. Cái thang trộn mọi chuỗi đã dừng và xếp chúng theo độ dài, nên chỗ trong khối gel cho biết điều đó.
:::

## Cho một buổi tối dài

::: hint exr:sqc-derive-unread
Hãy đếm những chỗ mà một đoạn đọc phải bắt đầu ở đó để phủ chữ ấy. Với phần 3, hãy viết luỹ thừa dưới dạng $\mathrm{e}^{N \ln(1 - x)}$ với $x = l/L$, và dùng $Nx = c$.
:::

::: answer exr:sqc-derive-unread
$\mathrm{e}^{-c}$; với bước kế tiếp là $\mathrm{e}^{-c}\, \mathrm{e}^{-c\,l/(2L)}$; hệ số là 0,90; có.
:::

::: solution exr:sqc-derive-unread
1. Đoạn đọc phủ chữ ấy nếu nó bắt đầu ở đó hoặc ở một trong $l - 1$ chữ đứng trước. Đó là $l$ trong $L$ chỗ, tất cả có cùng xác suất. Vậy nó bỏ lỡ chữ ấy với xác suất $1 - l/L$.
2. Với các đoạn đọc độc lập, các xác suất nhân với nhau: $(1 - l/L)^N = \mathrm{e}^{N \ln(1 - l/L)} \approx \mathrm{e}^{-Nl/L} = \mathrm{e}^{-c}$. Tỉ lệ trung bình của các chữ chưa đọc cũng là con số này, vì nó đúng cho mỗi chữ.
3. Với $x = l/L$, số mũ là $-Nx - Nx^2/2 = -c - cx/2$. Hệ số thêm vào là $\mathrm{e}^{-cx/2} = \mathrm{e}^{-0{,}1} = 0{,}90$. Tỉ lệ chưa đọc là 33 phần trăm chứ không phải 37. Luỹ thừa chính xác $0{,}8^5$ là 0,328, vậy ở đây hai bước là đủ.
4. Có. Tỉ lệ thật ở độ phủ 1 là 0,32, và các đoạn đọc dài kéo con số xuống. Nhưng phage lambda là một đường thẳng có hai đầu chứ không phải một vòng, và các đoạn đọc của nó có nhiều độ dài khác nhau. Vậy hệ số này giải thích hướng, không giải thích con số chính xác.
:::

::: hint exr:sqc-best-stopper
Chuỗi phải đi qua $n - 1$ chữ và dừng ở chữ kế tiếp. Với phần 2, hãy cho đạo hàm của $\ln[p(1 - p)^{n-1}]$ bằng không.
:::

::: answer exr:sqc-best-stopper
$p = 1/n$; $3{,}9 \times 10^{-4}$, $7{,}4 \times 10^{-4}$ và $4{,}1 \times 10^{-4}$; 2,7 lần.
:::

::: solution exr:sqc-best-stopper
1. Nó đi qua một chữ với xác suất $1 - p$, nên đi qua $n - 1$ chữ với $(1 - p)^{n-1}$. Rồi nó dừng với $p$. Tích của chúng là tỉ lệ ấy.
2. Logarit là $\ln p + (n - 1) \ln(1 - p)$. Đạo hàm $1/p - (n - 1)/(1 - p)$ của nó bằng không khi $1 - p = (n - 1)p$, và điều này là $p = 1/n$. Trung bình, một chuỗi nên dừng một lần trên lối đi đến chữ thứ $n$.
3. $0{,}0005 \times 0{,}9995^{499} = 3{,}9 \times 10^{-4}$, $0{,}002 \times 0{,}998^{499} = 7{,}4 \times 10^{-4}$ và $0{,}005 \times 0{,}995^{499} = 4{,}1 \times 10^{-4}$. Giá trị ở giữa là lựa chọn $1/500$.
4. Tỉ số là $(1 - p)^{-490} = 0{,}998^{-490} = 2{,}7$, gần bằng số $\mathrm{e}$. Điều này tốt: một máy ảnh thấy rõ cả hai nấc trong một bức ảnh. Với $p = 0{,}005$ thì sẽ là 12.
:::

::: hint exr:sqc-number-of-gaps
Trước hết là số đoạn đọc, $N = cL/l$. Mỗi đoạn đọc là đoạn cuối cùng của hàng mình với xác suất $\mathrm{e}^{-c}$.
:::

::: answer exr:sqc-number-of-gaps
Khoảng 9000 và 140; mỗi hàng kết thúc ở một đoạn đọc, và có ít đoạn đọc dài hơn; các đoạn ngắn hơn một chút; các đoạn lặp.
:::

::: solution exr:sqc-number-of-gaps
1. Các đoạn đọc ngắn: $N = 10 \times 3{,}055 \times 10^9/150 = 2{,}0 \times 10^8$, và $N\,\mathrm{e}^{-10} = 9200$ hàng. Các đoạn đọc dài: $N = 3{,}1 \times 10^6$, và 139 hàng.
2. Tỉ lệ chưa đọc là $\mathrm{e}^{-c}$, không có độ dài trong đó. Nhưng hàng nào cũng có *một* đoạn đọc cuối cùng, và với các đoạn đọc dài thì số đoạn đọc có thể là đoạn cuối ít đi 67 lần. Các khoảng trống ít hơn và dài hơn.
3. Các đoạn đọc dài với $c = 5$: $1{,}5 \times 10^6 \times \mathrm{e}^{-5} = 10\,300$ hàng. Các đoạn đọc ngắn với $c = 10$: 9200. Vậy các đoạn đọc ngắn thắng một chút, với công việc gấp đôi.
4. Phép tính đếm mọi chỗ chồng nhau, kể cả chỗ chỉ có một chữ, và nó không biết gì về các đoạn lặp. Một hàng thật gồm các đoạn đọc ngắn kết thúc ở mỗi đoạn lặp dài hơn đoạn đọc, dù độ phủ là bao nhiêu.
:::

::: hint exr:sqc-which-method
Hãy hỏi ba câu cho mỗi trường hợp. Đoạn mà một đoạn đọc phải đi ngang dài bao nhiêu? Một chữ duy nhất phải chắc đến mức nào? Có tất cả bao nhiêu chữ?
:::

::: answer exr:sqc-which-method
Cái thang; các chấm; cái lỗ cùng với các chấm; xem lời giải.
:::

::: solution exr:sqc-which-method
1. *Cái thang.* Độ dài 600 chữ nằm gọn trong một đoạn đọc, lỗi thì ít, và số lượng đoạn cần đọc là một.
2. *Các chấm.* Một tỉ chữ với độ phủ 30 là $3 \times 10^{10}$ chữ, một phần năm của những gì tấm kính có các chấm của chúng ta cho. Mỗi đoạn đọc ngắn tìm được chỗ của mình trong văn bản đã biết, và ba mươi lá phiếu quyết định từng chữ.
3. *Cái lỗ* cho độ dài: các đoạn đọc hơn 15 000 chữ vươn qua các đoạn lặp và cho thứ tự. *Một phương pháp khác*, chẳng hạn các chấm, cho các chữ, ở nơi mà các đoạn đọc của cái lỗ có chung một điểm yếu.
4. Cái thang: các chữ kém ở hai đầu, nên hãy đọc đoạn ấy từ cả hai phía. Các chấm: các đoạn đọc từ những đoạn lặp tìm được nhiều chỗ, hoặc không chỗ nào, nên hãy nói phần nào của văn bản mà bạn không phán xét được. Cái lỗ: các chữ bị mất trong các dãy, nên đừng tin độ dài của một dãy nếu không có phương pháp thứ hai.
:::
