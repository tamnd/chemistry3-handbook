---
title: Lời giải
source: content/A3-instrumental-analysis/02-noise/solutions.md
source_hash: 8f4cd2bb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:noi-how-much-light

1. C. Nó run ít nhất.
2. Khoảng 100, vì $1/\sqrt{100} = 0{,}10$.
3. Khoảng một trăm lần. Muốn độ run còn một phần mười thì số đếm phải gấp 100, vậy là 10 000 photon.

:::

::: answer chk:noi-which-noise

1. A là sợi cáp: một sóng đều đặn. B là căn phòng nguội đi: một đường đi về một phía. C là trường hợp ít photon: lông tơ không có trí nhớ. D là cái đèn chậm: những chỗ lên và chỗ xuống kéo dài qua nhiều số đọc.
2. Đóng cửa thì đỡ cho B, vì căn phòng giữ được nhiệt độ. Đèn sáng hơn thì đỡ cho C. Nó không đỡ cho D, vì đèn sáng hơn cũng có thể nhấp nháy.
3. A. Trung bình trên trọn các sóng không còn chút nhiễu nào của nó.

:::

::: answer chk:noi-days

1. Kế hoạch 2. Ngày này khác ngày kia, và kế hoạch này có nhiều ngày hơn.
2. Kế hoạch 1: $\sqrt{4/4 + 25/100} = 1{,}12$. Kế hoạch 2: $\sqrt{4/25 + 25/100} = 0{,}64$. Số lần đọc thì như nhau.
3. Bốn ngày thì vẫn chỉ là bốn. Phần của chúng, $2/\sqrt{4} = 1$, vẫn ở lại, dù mỗi ngày bạn đọc bao nhiêu lần đi nữa.

:::

::: answer chk:noi-chart

1. Máy 1. Các số đọc của nó nhảy khoảng 3 đơn vị từ số này sang số tiếp theo, còn của máy 2 thì chưa đến 1.
2. Máy 2. Trong hai giờ nó leo lên khoảng 20 đơn vị.
3. Với một số đọc ngay sau mẫu trắng, hãy chọn máy 2: nó chưa kịp trôi đi. Với ba mươi mẫu sau một mẫu trắng, hãy chọn máy 1. Sau ba mươi lần đọc, máy kia đã trôi 10 đơn vị, và chừng ấy lớn hơn nhiễu của máy 1. Hoặc hãy chọn máy 2 và cứ vài mẫu lại đọc một mẫu trắng mới. Đây là kế hoạch tốt nhất.

:::

## Những bước đầu tiên

::: answer exr:noi-four-hundred

1. 20 photon, tức 5 phần trăm. 2. 10 000. 3. 50 s. 4. Sáng gấp năm lần.

:::

::: solution exr:noi-four-hundred

1. $\sqrt{400} = 20$, và $20/400 = 5$ phần trăm.
2. $1/\sqrt{N} = 0{,}01$ cho $N = 10\,000$.
3. Mỗi giây có 200 photon, vậy $10\,000/200 = 50$ s.
4. Trong 10 s, đèn phải gửi 10 000 photon, tức 1000 photon mỗi giây. Con số ấy gấp 5 lần bây giờ.

:::

::: answer exr:noi-scans-for-ten

1. 4 và 12. 2. 25. 3. 1000 s, gần 17 phút. 4. 100 lượt quét.

:::

::: solution exr:noi-scans-for-ten

1. $2\sqrt{4} = 4$ và $2\sqrt{36} = 12$.
2. $(10/2)^2 = 25$.
3. $25 \times 40 = 1000$ s.
4. Sinh viên ấy đã cộng theo đường thẳng. Muốn có hai mươi, tỉ số phải lớn gấp mười, và việc này cần $10^2 = 100$ lượt quét. Sau 50 lượt, tỉ số là $2\sqrt{50} = 14$.

:::

::: answer exr:noi-which-record

1. Lông tơ, sóng, một đường đi về một phía. 2. Chỉ trong bản ghi trên cùng. 3. Trong bản ghi dưới cùng. 4. Chẳng hạn có người đã xê dịch cái cốc hoặc một sợi cáp.

:::

::: solution exr:noi-which-record

1. Trên: nó nhảy lên nhảy xuống và quên ngay chỗ vừa ở. Giữa: nó lên rồi xuống chậm rãi. Dưới: nó đi về một phía, và vừa đi vừa run một chút.
2. Trong bản ghi trên cùng, vì ở đó các số đọc không biết gì về nhau. Trong bản ghi giữa, mười sáu số cạnh nhau cùng cao hoặc cùng thấp, còn trong bản ghi dưới cùng, trung bình đi theo cả đường.
3. Trong bản ghi dưới cùng. Nó trôi đều, nên đường nối hai mẫu trắng bắt được nó. Trong bản ghi giữa, mẫu trắng ở cuối nói được rất ít về khoảng thời gian ở giữa.
4. Hai đường nằm ngang, đường này cao hơn đường kia, cả hai có lông tơ mịn. Có người xê dịch cái cốc, một bọt khí lọt vào chùm sáng, có người chạm vào một sợi cáp, hoặc có người mở cửa. Độ lệch chuẩn của cả bản ghi như thế không nói lên điều gì. Hãy tính nó cho từng nửa.

:::

::: answer exr:noi-read-ratio

1. 12,3 và 1,49. 2. P: 3,5 và 2,3. Q: 15,0 và 10. 3. 0,47. 4. Mẫu trắng.

:::

::: solution exr:noi-read-ratio

1. Tổng là 123, nên trung bình là 12,3. Bình phương của các khoảng cách cộng lại bằng 20,1, và $\sqrt{20{,}1/9} = 1{,}49$.
2. P: $15{,}8 - 12{,}3 = 3{,}5$ và $3{,}5/1{,}49 = 2{,}3$. Q: $27{,}3 - 12{,}3 = 15{,}0$ và $15{,}0/1{,}49 = 10$.
3. $1{,}49/\sqrt{10} = 0{,}47$. Mọi tín hiệu mà bạn tính với mẫu trắng này đều có chung phần ấy.
4. Tín hiệu là số đọc trừ mẫu trắng. Với phép tính sai kia, một cốc *trống* sẽ có tỉ số $12{,}3/1{,}49 = 8$, tức là một tín hiệu rõ ràng của không có gì cả.

:::

## Hai ý cùng lúc

::: answer exr:noi-two-detectors

1. A: 267. B: 100. 2. A: 7,7. B: 9,5. 3. A cho cái đèn sáng, B cho ánh phát quang mờ. 4. Gần 1700 photon mỗi giây.

:::

::: solution exr:noi-two-detectors

Tín hiệu là hiệu suất nhân với số photon. Nhiễu là căn bậc hai của *tất cả* các electron, cả từ ánh sáng lẫn từ bóng tối.

1. A: $80\,000/\sqrt{80\,000 + 10\,000} = 267$. B: $10\,000/\sqrt{10\,000 + 10} = 100$.
2. A: $800/\sqrt{800 + 10\,000} = 7{,}7$. B: $100/\sqrt{100 + 10} = 9{,}5$.
3. Trước một cái đèn sáng, mức tối chẳng đáng kể, và hiệu suất mới quan trọng. Trong hộp tối, đầu dò yên tĩnh thắng, dù cứ mười photon nó bỏ sót chín.
4. Hai đường cong cắt nhau ở gần 1700 photon mỗi giây. Ở đó cả hai có khoảng 12,5. "Đầu dò nào tốt hơn" là một câu hỏi có hai câu trả lời.

:::

::: answer exr:noi-drift-hour

1. 12,5; 13,6; 14,4; 15,6; 16,5; 17,4. Trung bình là 15,0. 2. Trung bình là 12,0 và độ lệch chuẩn là 0,08. 3. 1,0. 4. Không.

:::

::: solution exr:noi-drift-hour

@fig:noi-drift-hour-answer có cả hai dãy tín hiệu.

::: figure fig:noi-drift-hour-answer {fig=a3-02-answer-drift-hour width=1}

Dùng cho @exr:noi-drift-hour. Sáu tín hiệu, khi chỉ dùng mẫu trắng đầu tiên và khi dùng mẫu trắng ở cả hai bên.

:::

1. Lấy mỗi số đọc của mẫu nước trừ đi 20,0. Trung bình là $90{,}0/6 = 15{,}0$.
2. Các giá trị ở giữa hai mẫu trắng là 20,55; 21,5; 22,5; 23,55; 24,45 và 25,45. Các tín hiệu là 11,95; 12,1; 11,9; 12,05; 12,05 và 11,95. Trung bình của chúng là 12,0.
3. Từ 20,0 đến 26,0 trong 60 phút, vậy là 1,0 trong mười phút.
4. Không. Bạn sẽ ghi 17,4 mà không chút nghi ngờ, cao quá mức 45 phần trăm. Một số đọc không cho thấy được sự trôi. Cả dãy xếp theo thứ tự thời gian thì cho thấy được.

:::

::: answer exr:noi-lost-third

1. 37. 2. 18,5, và 5,0 mg/L. Kết quả này đúng. 3. 13,5 mg/L thay vì 5,0. 4. Cái hộp cuối cùng, con số.

:::

::: solution exr:noi-lost-third

1. Chiều cao còn lại 37 phần trăm, vậy là 37.
2. $0{,}37 \times 50 = 18{,}5$. Theo chất chuẩn đã làm trơn, nồng độ là $10 \times 18{,}5/37 = 5{,}0$ mg/L. Cả hai mất cùng một phần, nên tỉ số đúng.
3. Bây giờ mẫu giữ nguyên chiều cao 50. $10 \times 50/37 = 13{,}5$ mg/L, gần gấp ba lần giá trị đúng.
4. Lỗi sinh ra trong cái hộp biến tín hiệu thành con số. Nguồn, mẫu, bộ chọn và đầu dò không có gì sai, nên có thay đèn mới hay cốc mới cũng không tìm ra lỗi. Bên cạnh mỗi kết quả, hãy ghi tên bộ lọc, bề rộng cửa sổ của nó và phiên bản của chương trình. Và sau mỗi lần thay đổi, hãy đo lại các chất chuẩn.

:::

::: answer exr:noi-morning-chart

1. 93,45 và 99,67 phần trăm. 2. 106,7 phần trăm, nhiều hơn toàn bộ ánh sáng. 3. 0,4 phần trăm. 4. Đọc nhiều lần thì không, chùm sáng thứ hai thì có.

:::

::: solution exr:noi-morning-chart

1. $100\,(1 - 0{,}08\,\mathrm{e}^{-0{,}2}) = 93{,}45$ và $100\,(1 - 0{,}08\,\mathrm{e}^{-3{,}2}) = 99{,}67$.
2. $99{,}67/93{,}45 = 1{,}067$. Không loại nước nào cho đi qua nhiều ánh sáng hơn phần đã đi vào. Một con số như thế là một món quà, vì không ai tin nổi nó. Nếu mẫu lấy đi 10 phần trăm ánh sáng thì kết quả đã là 96 phần trăm. Nó sai y như vậy, mà chẳng ai nhận ra.
3. Sau nửa giờ, đèn cho 99,6 phần trăm, và nó không bao giờ cho quá 100. Vậy là 0,4 phần trăm.
4. Hai mươi số đọc liền nhau lúc 8 giờ 32 đều thấy cùng cái đèn đã nóng ấy. Trung bình của chúng vững và sai. Lỗi nằm ở mẫu trắng. Một chùm sáng thứ hai thấy cùng cái đèn vào cùng một lúc, và tỉ số đúng ngay cả lúc 8 giờ 02.

:::

::: answer exr:noi-light-or-time

1. 10, 14 và 19. 2. 32, 45 và 45. 3. Chỉ với đầu dò có dòng tối. 4. Xem lời giải.

:::

::: solution exr:noi-light-or-time

1. 10 s: $1000/\sqrt{10\,000} = 10$. 20 s: $2000/\sqrt{20\,000} = 14$. Ánh sáng gấp đôi: $2000/\sqrt{11\,000} = 19$.
2. 10 s: $1000/\sqrt{1000} = 32$. 20 s: $2000/\sqrt{2000} = 45$. Ánh sáng gấp đôi: cũng $2000/\sqrt{2000} = 45$.
3. Với đầu dò có dòng tối. Thời gian gấp đôi cũng đem về số electron tối gấp đôi. Ánh sáng gấp đôi thì không.
4. Chẳng hạn: "Nếu đầu dò chủ yếu đang đếm bóng tối của chính nó, hãy thêm ánh sáng hoặc làm lạnh nó. Nếu nó chủ yếu đang đếm ánh sáng thì thêm ánh sáng hay thêm thời gian cũng như nhau."

:::

::: answer exr:noi-mains-record

2. 106 (10 ms), 100 (20 ms), 102 (30 ms), 100 (100 ms). 3. 20 và 100 ms. 4. Các bội của 16,7 ms. 100 ms tốt cho cả hai nơi. 5. Không.

:::

::: solution exr:noi-mains-record

1. Sóng lên đến 110 và xuống đến 90, rồi trở lại 100 sau 20 ms. Trong 40 ms có hai sóng.
2. Bốn số đọc đầu đều nằm ở nửa trên: $424/4 = 106$. Tám số là trọn một sóng: $800/8 = 100$. Mười hai số là một sóng rưỡi: $1224/12 = 102$. Bốn mươi số là năm sóng: 100.
3. 20 và 100 ms, vì chúng chứa trọn các sóng. 30 ms *dài hơn* 20 ms mà lại tệ hơn.
4. 16,7; 33,3; 50; 66,7; 83,3 và 100 ms. Khoảng ngắn nhất chứa trọn các sóng của cả hai loại là 100 ms: năm sóng 50 Hz và sáu sóng 60 Hz.
5. Không. Sau khi lấy trung bình trên trọn các sóng thì không còn gì của điện lưới. Hãy tìm một thứ chậm: cái đèn, căn phòng, phần điện tử.

:::

## Cho một buổi tối

::: hint exr:noi-where-do-the-blanks-go

Trung bình của $n$ số đọc phân tán $s/\sqrt{n}$. Ở câu 3, hãy quy đồng mẫu số hai phân số.

:::

::: answer exr:noi-where-do-the-blanks-go

2. $1{,}03\,s$, $0{,}52\,s$ và $0{,}45\,s$. 3. 10 và 10. 4. Ở mẫu trắng.

:::

::: solution exr:noi-where-do-the-blanks-go

1. Hai trung bình phân tán $s/\sqrt{n}$ và $s/\sqrt{m}$. Trong một hiệu, các bình phương cộng lại: $s^2/n + s^2/m$. Căn bậc hai là $s\sqrt{1/n + 1/m}$.
2. $m = 1$, $n = 19$: 1,03. $m = 5$, $n = 15$: 0,52. $m = n = 10$: 0,45, tất cả nhân với $s$. Khi chỉ có một mẫu trắng, mười chín số đọc của mẫu gần như phí công.
3. $\frac{1}{10+x} + \frac{1}{10-x} = \frac{20}{100 - x^2}$. Mẫu số lớn nhất khi $x = 0$, và khi đó tổng nhỏ nhất. Vậy hai số phải bằng nhau.
4. Mẫu trắng thứ hai đưa *cả* mười chín tín hiệu từ $s\sqrt{1 + 1} = 1{,}41\,s$ xuống $s\sqrt{1 + 1/2} = 1{,}22\,s$. Đọc một mẫu thêm lần thứ hai chỉ làm được điều này cho một tín hiệu. Mẫu trắng là số đọc mà mọi mẫu dùng chung.

:::

::: hint exr:noi-best-number

Căn bậc hai thấp nhất ở chỗ biểu thức dưới dấu căn thấp nhất. Hãy lấy đạo hàm của $E$ theo $n$, coi $n$ như một số bất kì, rồi cho nó bằng 0.

:::

::: answer exr:noi-best-number

4. Ở bên trái, với hệ số 0,79. 5. Sau 12 số đọc.

:::

::: solution exr:noi-best-number

1. $E(n) = s^2/n + n^2d^2/4$. Căn bậc hai tăng khi biểu thức dưới dấu căn tăng, nên cả hai thấp nhất ở cùng một chỗ.
2. $E' = -s^2/n^2 + n\,d^2/2 = 0$. Vậy $n^3 = 2s^2/d^2$, và đó là @eq:noi-best-n.
3. Phần trôi là $n^2d^2/4 = n^3d^2/(4n)$. Thay $n^3 = 2s^2/d^2$ vào, ta được $s^2/(2n)$. Đó là một nửa của phần nhiễu $s^2/n$.
4. Hai phần bằng nhau khi $s^2/n = n^2d^2/4$, tức là $n^3 = 4s^2/d^2$. Số lần đọc tốt nhất nhỏ hơn số này, với hệ số $(1/2)^{1/3} = 0{,}79$. Trong @fig:noi-stop, hai đường cắt nhau ở 13,6, còn số tốt nhất là 10,8.
5. $n = (2 \times 9/0{,}01)^{1/3} = 1800^{1/3} = 12{,}2$, vậy là sau khoảng 12 số đọc.

:::

::: hint exr:noi-candle

Năng lượng của một photon là $hc/\lambda$. Một đồng tử có diện tích $A$ ở khoảng cách $r$ che $A/r^2$ đơn vị góc khối.

:::

::: answer exr:noi-candle

1. $3{,}6\times 10^{-19}$ J. 2. $3{,}8\times 10^{-11}$. 3. Khoảng 160 000, và 16 000 trong một phần mười giây. 4. 0,8 phần trăm, và không ai thấy được. 5. Khoảng 160 trong một phần mười giây, run 8 phần trăm.

:::

::: solution exr:noi-candle

1. $6{,}63\times 10^{-34} \times 3{,}00\times 10^{8}/(555\times 10^{-9}) = 3{,}58\times 10^{-19}$ J.
2. Đồng tử có diện tích $\pi \times (3{,}5\ \mathrm{mm})^2 = 38{,}5\ \mathrm{mm^2}$. Chia cho $(10^{6}\ \mathrm{mm})^2$ thì được $3{,}8\times 10^{-11}$.
3. Năng lượng trong một giây là $3{,}85\times 10^{-11}/683 = 5{,}6\times 10^{-14}$ J. Đó là 157 000 photon, và 15 700 photon trong một phần mười giây.
4. $1/\sqrt{15\,700} = 0{,}8$ phần trăm. Xét riêng các photon thì ánh sáng của ngọn nến trông vững vàng. Nếu nó nhảy múa thì đó là do không khí.
5. Xa gấp mười thì ánh sáng ít đi một trăm lần: 157 photon trong một phần mười giây, và chúng run 8 phần trăm. Con số này gần với chớp sáng nhỏ nhất mà người ta thấy được (@exr:noi-star). Ta đã bỏ qua phần ánh sáng bị không khí nuốt mất, bỏ qua các ánh sáng khác của ban đêm, và bỏ qua việc ngọn nến có màu vàng.

:::

::: hint exr:noi-dim-band

Trong một thương, bình phương của các độ không đảm bảo *tương đối* cộng lại. Độ không đảm bảo tương đối của một số đếm là $1/\sqrt{N}$.

:::

::: answer exr:noi-dim-band

2. 5,8 và 0,58 phần trăm. 3. 33 và 3,4 phần trăm. 4. Đèn sáng hơn thì có ích, còn một đầu dò hoàn hảo vẫn run đúng chừng ấy.

:::

::: solution exr:noi-dim-band

1. Các độ không đảm bảo tương đối là $1/\sqrt{N}$ và $1/\sqrt{N_0}$. Bình phương của chúng là $1/N$ và $1/N_0$, và chúng cộng lại.
2. $N = 450$: $\sqrt{1/450 + 1/900} = 5{,}8$ phần trăm. $N = 45\,000$: 0,58 phần trăm. Ánh sáng nhiều gấp một trăm thì độ không đảm bảo còn một phần mười.
3. $N = 9$: $\sqrt{1/9 + 1/900} = 33$ phần trăm. $N = 900$: 3,4 phần trăm.
4. Với 9 photon, một đầu dò không bỏ sót hạt nào vẫn cho độ không đảm bảo bằng một phần ba. Mẫu tối cần thêm ánh sáng: một cái đèn mạnh hơn, đo lâu hơn, hoặc một lớp mỏng hơn hay một mẫu loãng hơn để nhiều ánh sáng đi qua hơn. Đầu dò tốt hơn chỉ có ích nếu đầu dò cũ bỏ sót nhiều photon hoặc có dòng tối lớn.

:::

::: hint exr:noi-star

Sáu cấp ứng với hệ số $100^{6/5} = 251$. Ánh sáng mà một cái gương gom được tăng theo diện tích của nó.

:::

::: answer exr:noi-star

1. 340 000 và 1350. 2. 135, run 9 phần trăm. 3. Hai bên cùng độ lớn. 4. Một hoặc hai. Qua kính thiên văn thì 1100.

:::

::: solution exr:noi-star

1. Đồng tử có diện tích $3{,}85\times 10^{-5}\ \mathrm{m^2}$. Với sao cấp 0, ta được $8{,}8\times 10^{9} \times 3{,}85\times 10^{-5} = 340\,000$ photon. Với sao cấp 6 thì ít hơn 251 lần, 1350 photon.
2. 135 photon. Căn bậc hai là 11,6, vậy là 9 phần trăm.
3. 135 nằm giữa 54 và 148. Vậy những ngôi sao mờ nhất mà người ta thấy được gửi đến đúng chừng ấy ánh sáng như những chớp sáng mờ nhất đã thấy trong thí nghiệm. Hai bên khớp nhau đẹp hơn mức mà phép ước lượng của ta đáng được hưởng. Không khí lấy đi một phần ánh sáng, mắt không gom ánh sáng trong đúng một phần mười giây, và các chớp sáng có màu khác.
4. Thêm năm cấp thì ánh sáng ít đi 100 lần: 1,3 photon trong một phần mười giây. Gương rộng gấp $20/0{,}7 = 29$ lần đồng tử, nên diện tích gấp 816 lần, và nó đưa 1100 photon vào mắt. Kính thiên văn trước hết là một cái mái rộng hơn để hứng mưa.
5. Phần lớn các photon ở mặt trước của mắt không bao giờ được tính đến. Trong số 54 đến 148 photon, nhiều nhất 5 đến 14 photon bị các tế bào nhìn bắt lấy [@hecht1942]. Bảy photon bắt được run $\sqrt{7} = 2{,}6$, gần 40 phần trăm. Vì thế có thể nói: "Cùng một chớp sáng mà không lần nào giống lần nào. Nếu trung bình bắt được bảy photon thì lần này là bốn, lần sau là mười, giống như trên hai cái mái nhỏ. Vậy một người nói không thấy ở chớp này và nói có thấy ở chớp sau thì không hề đổi ý. Ánh sáng đã đổi."

:::
