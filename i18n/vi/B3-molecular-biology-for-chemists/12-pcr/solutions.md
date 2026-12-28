---
title: Lời giải
source: content/B3-molecular-biology-for-chemists/12-pcr/solutions.md
source_hash: a9de6b93
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các câu tự kiểm tra

::: answer chk:pcr-what-is-missing
1. Các mạch cũ và mọi đoạn mồi, không thay đổi. Các mạch tách ra rồi lại nhập vào nhau ba mươi lần.
2. Chúng bám vào trong mỗi chu kì rồi lại rơi ra. Không ai viết, nên không gì giữ chúng lại.
3. Trong mỗi chu kì, một mạch mới được viết trên cùng mạch cũ ấy. Sau ba mươi chu kì, từ mỗi khuôn có 30 bản chép của một mạch. Trong một ống đủ thứ thì sẽ có một tỉ.
4. Không gì cả: không ánh sáng và không bản chép nào. Nếu ống này phát sáng thì đã có một dấu vết của văn bản trong nước, trong một cái ống hay trên một chiếc găng, hoặc các đoạn mồi đã chép lẫn nhau. Khi đó không thể tin ống nào khác của ngày hôm ấy.
:::

::: answer chk:pcr-count-four
1. Ngắn. Khuôn kết thúc ở chỗ của một đoạn mồi, nên bản chép cũng kết thúc ở đó.
2. Cũng ngắn.
3. Hai mạch cũ, $2 \times 4 = 8$ mạch dài, và $32 - 2 - 8 = 22$ mạch ngắn.
4. Mỗi đoạn mồi viết ra xa đoạn kia. Không bản chép nào có chỗ của đoạn mồi kia trong nó. Vậy chỉ các mạch cũ làm khuôn, và sau bốn chu kì có bốn bản chép của mỗi loại. Không gì nhân đôi.
:::

::: answer chk:pcr-which-arrow
1. Trong hàng 1 và hàng 4. Ở đó các mũi tên nằm trên hai mạch đối nhau và chỉ vào nhau. Ở hàng 4 bản chép chỉ dài hơn.
2. Ở hàng 2 các mũi tên chỉ ra xa nhau. Ở hàng 3 cả hai nằm trên cùng một mạch và chỉ cùng một phía. Vậy không mạch mới nào có chỗ cho đoạn mồi kia, và chỉ các mạch cũ làm khuôn, mỗi chu kì một lần.
3. Từ này có các chữ của mạch *trên*, giống như đoạn mồi chỉ sang phải. Cả hai sẽ bám vào mạch dưới và chỉ cùng một phía. Các bản chép cộng thêm chứ không nhân đôi.
:::

::: answer chk:pcr-three-cycles
1. Ống vượt vạch đầu tiên, ở bên trái.
2. Nó vượt vạch sớm hơn ống ở giữa ba chu kì: $1{,}9^3 = 6{,}9$ lần.
3. Cả ba dời sang những chu kì muộn hơn với cùng một số. Các hiệu số giữ nguyên, chừng nào cái vạch còn nằm ở nơi cả ba tăng với cùng hiệu suất.
4. Đoạn cuối phẳng đến khi các thành phần cạn. Mọi hỗn hợp đều như nhau, nên mọi đoạn cuối đều giống nhau. Lúc đầu chỉ lộ ra trong phần tăng.
:::

## Những bước đầu tiên

::: answer exr:pcr-twenty-cycles
$5{,}2 \times 10^7$; $1{,}9 \times 10^7$ và $6{,}4 \times 10^6$; 36 phần trăm; thêm hai chu kì, nếu người ta muốn có đủ.
:::

::: solution exr:pcr-twenty-cycles
1. $50 \times 2^{20} = 50 \times 1\,048\,576 = 5{,}2 \times 10^7$.
2. $1{,}9^{20} = 3{,}76 \times 10^5$, nên là $1{,}9 \times 10^7$. Với 0,8 là $1{,}8^{20} = 1{,}27 \times 10^5$ và $6{,}4 \times 10^6$.
3. $1{,}9^{20}/2^{20} = 0{,}95^{20} = 0{,}36$.
4. Thừa số còn thiếu là $1/0{,}36 = 2{,}8$, và $\ln 2{,}8/\ln 1{,}9 = 1{,}6$. Vậy sau hai chu kì nữa nó vượt quá chỗ ống kia đã đứng.
:::

::: answer exr:pcr-eight-cycles
256 và 240; 16; ở chu kì thứ tám; không.
:::

::: solution exr:pcr-eight-cycles
1. $2^8 = 256$, và $256 - 16 = 240$ mạch trong đó có hai đầu định sẵn.
2. $2n = 16$.
3. Tỉ lệ là $1 - 2n/2^n$. Sau sáu chu kì nó là 0,81, sau bảy là 0,89, và sau tám là 0,94. Vậy là ở chu kì thứ tám.
4. Không. Mỗi mạch kép trong 1000 mạch có gia đình bản chép riêng, và gia đình nào cũng có cùng các tỉ lệ.
:::

::: answer exr:pcr-which-end
Nó bám vào mạch dưới và chỉ sang phải; chữ mới đầu tiên là T; sinh viên ấy đã viết đoạn mồi từ đầu 3′ của nó.
:::

::: solution exr:pcr-which-end
1. Hai dòng là 5′-AGCCGCAGCCTTTGTGAACCAACACCTGTG-3′ và 3′-TCGGCGTCGGAAACACTTGGTTGTGGACAC-5′.
2. Đoạn mồi có các chữ của mạch trên, nên nó ghép đôi với mạch dưới, bên dưới các chữ AGCCTTTGTGAACCAACACC. Đầu 3′ của nó ở bên phải, và mũi tên chỉ sang phải.
3. Phía sau mũi tên, khuôn đi tiếp với A, nên chữ đầu tiên là T. Mạch mới đi tiếp là TGTG, giống mạch trên.
4. Đó là cùng một hàng chữ đọc từ đầu 3′. Theo thói quen, một từ được viết từ đầu 5′, nên phòng thí nghiệm nhận một phân tử khác: 5′-CCACAACCAAGTGTTTCCGA-3′. Nó không có chỗ nào trong đoạn này, trên mạch nào cũng không. Mạch dưới được đọc từ phía bên kia, điều đó đúng. Nhưng còn phải đổi mỗi chữ thành chữ bạn của nó, và khi đó ta được đoạn mồi cho hướng *kia*.
:::

::: answer exr:pcr-five-cycles
Ống thứ nhất; 32, 25 và 19 lần; "khoảng 20 đến 30 lần".
:::

::: solution exr:pcr-five-cycles
1. Ống vượt vạch ở 19,3.
2. $2^5 = 32$; $1{,}9^5 = 24{,}8$; $1{,}8^5 = 18{,}9$.
3. Ống thứ nhất đã có nhiều gấp khoảng 20 đến 30 lần, nếu hiệu suất nằm giữa 0,8 và 1. Muốn nói thêm thì phải biết hiệu suất.
:::

## Hai ý cùng một lúc

::: answer exr:pcr-word-in-e-coli
0,00014 lần; 12 chữ; logarit; các đoạn lặp.
:::

::: solution exr:pcr-word-in-e-coli
1. Có $2 \times 4{,}64 \times 10^6 = 9{,}28 \times 10^6$ chỗ, và $4^{18} = 6{,}9 \times 10^{10}$ từ. Tỉ số là $1{,}4 \times 10^{-4}$, hay một lần trong 7400 bộ gen cỡ này.
2. $4^{11} = 4{,}2 \times 10^6$ cho 2,2 lần khớp, và $4^{12} = 1{,}7 \times 10^7$ cho 0,55. Vậy là 12 chữ.
3. Mỗi chữ thêm vào là một thừa số bốn. Thừa số 660 là $\log_4 660 = 4{,}7$ chữ, nên thêm năm chữ: 17.
4. Một bộ gen có những đoạn đứng trong đó nhiều lần. Các chữ của nó cũng không hay gặp như nhau, và các chữ láng giềng không độc lập với nhau.
:::

::: answer exr:pcr-two-bands
Lời nhắn trong ống 1 và gen trong ống 2; cả hai trong ống 3; bản ngắn, với tỉ số 4,3 trên 1.
:::

::: solution exr:pcr-two-bands
1. Ống 1 có các bản chép ngắn, 237 cặp, tức là DNA viết từ lời nhắn. Ống 2 có 1024 cặp, tức là gen.
2. Mẫu có cả hai, lời nhắn và gen, chẳng hạn vì DNA của tế bào đã không được lấy ra. Hoặc một số lời nhắn vẫn còn intron 2 trong đó, vì tế bào chưa cắt nó.
3. Ánh sáng như nhau nghĩa là số cặp như nhau. Một bản ngắn có 237 cặp và một bản dài có 1024. Vậy số bản ngắn nhiều gấp $1024/237 = 4{,}3$ lần.
4. Viết một bản dài mất nhiều thời gian hơn. Khi đợt nhiệt tiếp theo đến, một số bản dài chưa viết xong. Vậy hiệu suất nhỏ hơn một chút, và qua ba mươi chu kì thì một chút là nhiều. Đó cũng là lí do vì sao hình của ống 3 nói ít về những gì đã có lúc đầu.
:::

::: answer exr:pcr-yield-from-a-ladder
$-3{,}6$ và 0,90; khoảng 32 000 bản.
:::

::: solution exr:pcr-yield-from-a-ladder
1. Mỗi nấc là 3,6 chu kì. $1 + y = 10^{1/3{,}6} = 1{,}90$.
2. Nó nằm $20{,}0 - 14{,}6 = 5{,}4$ chu kì sau ống có một triệu, tức là $5{,}4/3{,}6 = 1{,}5$ nấc mười lần. Vậy có $10^{6 - 1{,}5} = 10^{4{,}5} = 3{,}2 \times 10^4$ bản.
3. Đường thẳng cho $10^{6 - 16{,}4/3{,}6} = 28$ bản. Con số này ở xa bên ngoài cái thang, nơi không ai đã thử đường thẳng. Với ít bản như thế, sự ngẫu nhiên cũng quyết định bao nhiêu bản đi vào ống.
4. Câu thứ ba. Một sai số nhỏ của độ dốc lớn lên theo khoảng cách đến giữa cái thang.
:::

::: answer exr:pcr-wrong-primer
Bảy cặp và một vòng ba chữ; khoảng một nửa; một trong 140.
:::

::: solution exr:pcr-wrong-primer
1. GCATTGT, chữ 1 đến 7, ghép đôi với ACAATGC, chữ 11 đến 17. Các chữ TCC làm thành vòng, và CAC ở đầu 3′ thì tự do.
2. $K = \mathrm{e}^{-0{,}2/2{,}74} = 0{,}93$, trong đó 2,74 kJ/mol là $RT$ ở 57 °C. Tỉ lệ là $0{,}93/1{,}93 = 0{,}48$, khoảng một nửa.
3. $K = \mathrm{e}^{12{,}7/2{,}58} = 137$. Vậy cứ khoảng 140 mạch thì có một mạch đang mở.
4. Ba chữ thì quá ít để bám vào một khuôn. Mười bảy chữ kia bận với nhau hoặc nằm trong vòng. Đoạn mồi phải mở ra rồi mới bám vào được.
5. Thân của nó chỉ có ba cặp. Trong muối loãng, ở 57 °C cứ ba mươi mạch có một mạch gấp, và nó mở rồi khép suốt. 29 mạch kia tự do, và số đoạn mồi nhiều hơn số chỗ rất nhiều.
:::

::: answer exr:pcr-long-copies-with-faults
0,892; 0,19; 1,7; 0,86; một trong 600.
:::

::: solution exr:pcr-long-copies-with-faults
1. $q = (1 - 1/9000)^{1024} = 0{,}892$.
2. $\left(\frac{1 + 0{,}892}{2}\right)^{30} = 0{,}946^{30} = 0{,}19$. Cứ năm bản chép thì bốn bản có lỗi.
3. Một mạch trung bình đã qua 15 lần chép, mỗi lần $1024/9000 = 0{,}114$ lỗi. Thành ra 1,7.
4. $q = 0{,}990$, và $0{,}995^{30} = 0{,}86$.
5. $15/9000 = 0{,}0017$, hay một bản trong 600. Lỗi của các bản khác nhau nằm ở những chỗ khác nhau, nên ở gần như mọi bản, mỗi chữ đều đúng.
:::

::: answer exr:pcr-mean-of-one
37 phần trăm; 3,0; 7100; một số giọt có nhiều hơn một phân tử.
:::

::: solution exr:pcr-mean-of-one
1. $\mathrm{e}^{-1} = 0{,}37$.
2. $\mathrm{e}^{-m} < 0{,}05$ đòi hỏi $m > \ln 20 = 3{,}0$.
3. Tỉ lệ rỗng là $14\,000/20\,000 = 0{,}70$. Vậy $m = -\ln 0{,}70 = 0{,}357$ cho mỗi giọt, và $0{,}357 \times 20\,000 = 7100$ phân tử.
4. Một số giọt nhận được hai hoặc ba phân tử, và chúng sáng như những giọt chỉ có một. Công thức có đếm cả chúng.
:::

::: answer exr:pcr-odd-curve
1,9 và 1,5; không; khoảng 370 lần.
:::

::: solution exr:pcr-odd-curve
1. Trên thang logarit, hãy đếm số chu kì cho một thừa số mười. Đường dốc cần 3,6 chu kì, nên $10^{1/3{,}6} = 1{,}9$. Đường thoải cần 5,7, nên $10^{1/5{,}7} = 1{,}5$.
2. Không. Hãy đi ngược theo cả hai đường về chu kì không. Đường chậm kết thúc cao hơn nhiều.
3. $(1{,}9/1{,}5)^{25} = 1{,}267^{25} = 370$.
4. Chính các đường cong, chứ không chỉ cái bảng các điểm vượt vạch. Một nhóm người làm về phương pháp này đã đề nghị các tạp chí đúng điều ấy [@untergasser2023].
:::

::: answer exr:pcr-tell-a-friend
Có nhiều câu trả lời tốt. Lời giải có một câu.
:::

::: solution exr:pcr-tell-a-friend
1. "Trong ống này đã có DNA với một văn bản mà cả hai đoạn mồi đều khớp."
2. Cá hồi có thể sống trong một con suối chảy vào hồ. Một con chim hay một chiếc thuyền có thể đã mang dấu vết đến. Một con cá hồi có thể đã chết ở đó cách đây ít lâu. Hoặc dấu vết đến từ một ống khác trong phòng thí nghiệm.
3. Giọt nước không có phân tử nào trong nó dù hồ có một ít. Có gì đó trong nước đã cản enzyme. Văn bản của những con cá hồi này khác đi ở chỗ của một đoạn mồi.
4. "Họ tìm thấy một dấu vết DNA cá hồi trong nước. Điều này hợp với việc có cá hồi trong hồ, và muốn chắc thì người ta sẽ lấy thêm nước vào một ngày khác, hoặc đi tìm con cá."
:::

## Cho một buổi tối dài

::: hint exr:pcr-derive-the-count
Với mỗi mạch, hãy hỏi nó đã được viết trên loại khuôn nào. Chỉ có hai khuôn trong ống không được làm ra ở đó.
:::

::: answer exr:pcr-derive-the-count
Trong $2 \times 2^n$ mạch đơn có hai mạch cũ và $2n$ mạch dài. Phần còn lại là mạch ngắn, và trừ $2n - 2$ mạch, tất cả đều nằm bên một mạch bạn ngắn.
:::

::: solution exr:pcr-derive-the-count
1. Một mạch kép có hai mạch, và số lượng nhân đôi: $2 \times 2^n$.
2. Một mạch dài được viết trên một mạch cũ, và chỉ ở đó. Vì khuôn phải đi tiếp quá chỗ của đoạn mồi kia, và chỉ các mạch cũ như thế. Chu kì nào cũng có hai mạch cũ, nên mỗi lần thêm hai mạch dài: $2n$.
3. $2 \times 2^n - 2 - 2n$.
4. Ngay sau một chu kì, hãy nhìn từng mạch kép và hỏi khuôn của nó. Hai mạch kép có khuôn là một mạch cũ. Ở chu kì $n$, các khuôn dài là những mạch dài từ các chu kì trước, $2(n - 1)$. Mọi khuôn khác đều ngắn, và một khuôn ngắn cho một bản chép ngắn. Vậy số cặp ngắn là $2^n - 2 - 2(n - 1) = 2^n - 2n$.
5. Với $n = 2$ công thức cho không, và với $n = 3$ nó cho hai. Nói bằng lời: một mạch ngắn trước hết phải tồn tại, ở cuối chu kì hai, rồi mới làm khuôn một lần.
:::

::: hint exr:pcr-derive-the-ladder
Lấy logarit cơ số 10 của cả hai vế của @eq:pcr-at-the-line. Với phần 4, hãy hỏi một nấc thật mất bao nhiêu chu kì, và có người hiểu con số ấy thành gì.
:::

::: answer exr:pcr-derive-the-ladder
$a = \log_{10} N_\mathrm{q}/\log_{10}(1 + y)$; độ dốc không có $N_\mathrm{q}$ trong nó; hiệu suất không cố định; 0,96.
:::

::: solution exr:pcr-derive-the-ladder
1. $\log N_\mathrm{q} = \log N_0 + C_\mathrm{q}\log(1 + y)$. Giải theo $C_\mathrm{q}$:
$$ C_\mathrm{q} = \frac{\log N_\mathrm{q}}{\log(1 + y)} - \frac{\log N_0}{\log(1 + y)} , $$
và số hạng thứ nhất là $a$. Đó là điểm vượt vạch của một ống chỉ có một bản duy nhất.
2. Độ cao của cái vạch chỉ nằm trong $N_\mathrm{q}$, nên chỉ nằm trong $a$. Độ dốc là $-1/\log(1 + y)$.
3. Hiệu suất cố định. Khi cái vạch ở cao hơn, các chu kì cuối trước nó là những chu kì có hiệu suất nhỏ hơn. Các ống bắt đầu với ít bản chịu thiệt nhiều hơn vì điều này.
4. Một nấc thật mất $\ln s/\ln(1 + y)$ chu kì. Người tin vào thừa số mười sẽ tính $10^{1/\text{nấc}} - 1 = \mathrm{e}^{\ln 10\,\ln(1 + y)/\ln s} - 1 = (1 + y)^{\ln 10/\ln s} - 1$. Với $y = 0{,}9$ và $s = 9$, số mũ là 1,048, và $1{,}9^{1{,}048} - 1 = 0{,}96$. Phương pháp trông tốt hơn thực tế.
:::

::: hint exr:pcr-until-they-run-out
Mỗi bản chép hoàn hảo của một mạch kép lấy một đoạn mồi của mỗi loại. Vậy các đoạn mồi hết khi số mạch kép bằng số đoạn mồi đã có.
:::

::: answer exr:pcr-until-they-run-out
33; 36; 43; khoảng 27.
:::

::: solution exr:pcr-until-they-run-out
1. $1000 \times 2^n = 10^{13}$ cho $n = \log_2 10^{10} = 33{,}2$.
2. $n = 10\,\ln 10/\ln 1{,}9 = 35{,}9$.
3. $\log_2 10^{13} = 43{,}2$.
4. Một phần trăm là $10^{11}$ bản. $\log_2(10^{11}/1000) = 26{,}6$, nên là ở chu kì 27.
5. Chắc trước điều gì? Ngay cả một phân tử duy nhất cũng đã dùng hết đoạn mồi sau 43 chu kì. Sau đó không có gì hữu ích tăng thêm. Nhưng những sự cố hiếm đã có thời gian để lớn: hai đoạn mồi đã gặp nhau, hay một dấu vết từ căn phòng. Câu hỏi cho nơi bên cạnh là ống không có khuôn nào của họ cho thấy gì sau 60 chu kì.
:::

::: hint exr:pcr-hard-idea-lucky-find
Hãy viết một danh sách có hai cột, "đã biết" và "mới". Đặt từng thành phần vào một trong hai cột, rồi đến *thứ tự* của các thành phần.
:::

::: answer exr:pcr-hard-idea-lucky-find
Mọi thành phần đều đã được biết. Cái mới là dùng lại các bản chép làm khuôn. Enzyme của suối nước nóng là phát hiện may mắn.
:::

::: solution exr:pcr-hard-idea-lucky-find
1. Nhiệt tách hai mạch. Một mạch ngắn tìm ra chỗ của nó. Một polymerase viết tiếp từ đó. Có thể làm ra những mạch ngắn với bất cứ văn bản nào. Ngay cả việc dùng hai đoạn mồi trên một đoạn cũng đã được mô tả trong một bài báo năm 1971.
2. Thấy rằng một bản chép là một cái khuôn, rằng các đầu tự định sẵn, và rằng sự lặp lại là một luỹ thừa của hai. Đó là một ý tưởng về *con số* nhiều hơn là về chất.
3. Enzyme chịu được nhiệt. Nó nằm trong ngăn kéo của khoa học từ năm 1976, do những người có một câu hỏi khác tách ra. Phải có ai đó hỏi có gì sống trong một suối nước nóng, không vì lợi ích nào.
4. Hi vọng là thỉnh thoảng các mạch tự mở ra rồi khép lại, để các đoạn mồi tìm được chỗ mà không cần nhiệt. Một mạch kép dài ở nhiệt độ ôn hoà thì cứ khép. Trong mười hai giờ không có gì xảy ra.
5. Ủng hộ: các thành phần nằm trên bàn suốt nhiều năm, và không ai ghép chúng lại. Nó đã đổi những gì mọi phòng thí nghiệm có thể làm. Một ý tưởng về sau trông đơn giản thì trước đó không đơn giản. Phản đối: ý tưởng ấy mà không có enzyme chịu nhiệt thì là việc làm chậm chạp, và nhiều người đã làm cho nó hữu ích. Giải thưởng đến với ít cái tên, mà ở đây nhiều người có phần. Lặp lại những bước đã biết là kĩ thuật tốt chứ không phải một định luật mới của tự nhiên.
:::
