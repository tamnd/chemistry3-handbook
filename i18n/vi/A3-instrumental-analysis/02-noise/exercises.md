---
title: Bài tập
source: content/A3-instrumental-analysis/02-noise/exercises.md
source_hash: 2d845354
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần một hình vẽ. Ba sao có thể mất cả một buổi tối, và bài nào có ba sao cũng có một gợi ý trong phần lời giải. Bạn cần bút chì, giấy kẻ ô và một máy tính bỏ túi. Tất cả đều là việc làm trên giấy. Các con số do chúng tôi đặt ra, trừ khi bài có ghi nguồn.

Hãy đoán độ lớn của mỗi câu trả lời trước khi tính.

## Những bước đầu tiên

::: exercise exr:noi-four-hundred {level=1 kind=computation}

Một đầu dò đếm được 400 photon trong 2 giây.

1. Số đếm này run bao nhiêu, tính bằng photon và bằng phần trăm?
2. Cần bao nhiêu photon để đạt 1 phần trăm?
3. Với cùng ánh sáng ấy, việc này mất bao nhiêu giây?
4. Bạn chỉ có 10 giây. Đèn phải sáng gấp mấy lần?

:::

::: exercise exr:noi-scans-for-ten {level=1 kind=computation}

Sau một lượt quét, một pic có $S/N = 2$.

1. Tỉ số là bao nhiêu sau 4 lượt quét, và sau 36 lượt?
2. Cần bao nhiêu lượt quét để có tỉ số 10?
3. Một lượt quét mất 40 giây. Các lượt quét của câu 2 mất bao lâu?
4. Một sinh viên nói: "Sau 25 lượt quét tôi có mười. Vậy sau 50 lượt tôi có hai mươi." Phải có bao nhiêu lượt quét mới được hai mươi?

:::

::: exercise exr:noi-which-record {level=1 kind=context views=true}

Hãy nhìn lại ba bản ghi của @fig:noi-three-records. Che dòng chữ dưới hình đi.

1. Với mỗi bản ghi, hãy nói trong một câu đường ghi ấy làm gì.
2. Trong bản ghi nào, trung bình của mười sáu số cạnh nhau phân tán bằng một phần tư độ phân tán của một số đọc?
3. Trong bản ghi nào, một mẫu trắng thứ hai ở cuối có ích nhất?
4. Vẽ một bản ghi thứ tư run như thế theo chiều từ trên xuống dưới: nó nhảy một lần, ở giữa, rồi ở lại đó. Điều gì có thể đã xảy ra với cái máy?

:::

::: exercise exr:noi-read-ratio {level=1 kind=data}

Mười số đọc của một mẫu trắng là 12, 14, 11, 13, 12, 15, 12, 10, 13 và 11.

1. Tính trung bình và độ lệch chuẩn của mẫu trắng.
2. Mẫu P cho số đọc 15,8 và mẫu Q cho số đọc 27,3. Tính tín hiệu và $S/N$ của cả hai.
3. *Trung bình* của mười lần đọc mẫu trắng có độ không đảm bảo bao nhiêu?
4. Có người tính $S/N$ của mẫu P là $15{,}8/1{,}49 = 10{,}6$. Người ấy quên điều gì?

:::

## Hai ý cùng lúc

::: exercise exr:noi-two-detectors {level=2 kind=computation}

Đầu dò A biến 80 phần trăm số photon thành electron, và trong bóng tối nó sinh ra 10 000 electron mỗi giây. Đầu dò B chỉ biến 10 phần trăm thành electron, và trong bóng tối nó sinh ra 10. Bạn đo trong một giây, và trung bình của mức tối đã biết và đã được trừ đi (@fig:noi-two-detectors).

1. Một cái đèn gửi 100 000 photon mỗi giây. Tính $S/N$ cho cả hai đầu dò.
2. Làm như thế với 1000 photon mỗi giây.
3. Bạn chọn đầu dò nào cho ánh sáng đi qua nước trong, trước một cái đèn sáng? Chọn đầu dò nào cho một ánh phát quang mờ trong một cái hộp tối?
4. Đọc trên hình xem ở đâu hai đầu dò tốt như nhau.

:::

::: figure fig:noi-two-detectors {fig=a3-02-problem-two-detectors width=1}

Dùng cho @exr:noi-two-detectors. Tỉ số tín hiệu trên nhiễu của hai đầu dò theo ánh sáng, trên các trục đi theo luỹ thừa của mười. Số liệu do tính toán.

:::

::: exercise exr:noi-drift-hour {level=2 kind=data}

Một phòng thí nghiệm đọc cùng một mẫu nước sáu lần trong một giờ, trước và sau mỗi lần đều đọc mẫu trắng (@fig:noi-drift-hour).

| Thời gian, min | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mẫu trắng | 20,0 | | 21,1 | | 21,9 | | 23,1 | | 24,0 | | 24,9 | | 26,0 |
| Mẫu nước | | 32,5 | | 33,6 | | 34,4 | | 35,6 | | 36,5 | | 37,4 | |

1. Tính sáu tín hiệu mà chỉ dùng mẫu trắng đầu tiên. Trung bình của chúng là bao nhiêu?
2. Tính lại, dùng trung bình của hai mẫu trắng ở hai bên mỗi số đọc. Bây giờ trung bình là bao nhiêu, và độ lệch chuẩn là bao nhiêu?
3. Trong mười phút, máy trôi bao nhiêu?
4. Sáu tín hiệu của câu 1 tăng theo thời gian. Nếu bạn chỉ đọc mẫu nước một lần, vào phút 55, bạn có nhận ra lỗi không?

:::

::: figure fig:noi-drift-hour {fig=a3-02-problem-drift-hour width=1}

Dùng cho @exr:noi-drift-hour. Vòng tròn là mẫu trắng, chấm đặc là mẫu nước.

:::

::: exercise exr:noi-lost-third {level=2 kind=context}

Một chương trình làm trơn mọi bản ghi bằng một cửa sổ 27 điểm, và không ai trong phòng thí nghiệm biết điều đó. Các pic trông giống pic trong @fig:noi-smooth. Hãy dùng bảng dưới hình ấy.

1. Một chất chuẩn 10 mg/L có chiều cao thật là 100. Phòng thí nghiệm đọc được chiều cao nào?
2. Một mẫu có chiều cao thật là 50. Phòng thí nghiệm đọc được chiều cao nào, và suy ra nồng độ nào, nếu chất chuẩn cũng đã bị làm trơn?
3. Một hôm chương trình được cập nhật. Bây giờ các mẫu không bị làm trơn nữa, nhưng người ta vẫn dùng chất chuẩn cũ. Với cùng mẫu ấy, nồng độ suy ra là bao nhiêu?
4. Cái hộp nào trong năm cái hộp đã gây ra lỗi? Bạn sẽ ghi gì vào sổ để chuyện này không lặp lại?

:::

::: exercise exr:noi-morning-chart {level=2 kind=context}

Cái đèn của @fig:noi-morning cho $100\,(1 - 0{,}08\,\mathrm{e}^{-t/10})$ phần trăm ánh sáng của nó, với $t$ tính bằng phút. Nó được bật lúc 8 giờ 00. Có người đọc mẫu trắng lúc 8 giờ 02 và đọc mẫu lúc 8 giờ 32. Mẫu cho *toàn bộ* ánh sáng đi qua, giống như mẫu trắng.

1. Tính ánh sáng ở cả hai thời điểm.
2. Phần ánh sáng đi qua mẫu có vẻ là bao nhiêu? Vì sao con số này đáng lẽ phải làm mọi người giật mình?
3. Người ấy đợi nửa giờ rồi mới bắt đầu với mẫu trắng. Khi đó sai số do cái đèn còn có thể lớn đến đâu?
4. Đọc mẫu hai mươi lần lúc 8 giờ 32 có giúp được gì không? Còn một chùm sáng thứ hai?

:::

::: exercise exr:noi-light-or-time {level=2 kind=computation}

Một đầu dò nhận được 100 electron mỗi giây từ ánh sáng và 900 từ bóng tối.

1. Tính $S/N$ cho 10 giây, cho 20 giây, và cho 10 giây với ánh sáng gấp đôi.
2. Làm như thế cho một đầu dò đã làm lạnh, không có dòng tối.
3. Với đầu dò nào trong hai đầu dò, việc bạn tăng gấp đôi thời gian hay tăng gấp đôi ánh sáng là hai chuyện khác nhau?
4. Hãy nói quy tắc ấy trong một câu mà đồng nghiệp dùng được, không cần công thức.

:::

::: exercise exr:noi-mains-record {level=2 kind=data views=true}

Một đầu dò cho một số đọc sau mỗi 2,5 mili giây. Tín hiệu thật là 100, và một sợi cáp thêm vào đó một sóng 50 Hz. Tám số đọc sau đây lặp lại mãi:

| Thời gian, ms | 0 | 2,5 | 5 | 7,5 | 10 | 12,5 | 15 | 17,5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số đọc | 100 | 107 | 110 | 107 | 100 | 93 | 90 | 93 |

1. Vẽ các số đọc từ 0 đến 40 ms. Đánh dấu thời gian của một sóng.
2. Tính trung bình của 4, 8, 12 và 40 số đọc đầu tiên. Mỗi lần như thế mất bao lâu?
3. Trong bốn khoảng thời gian ấy, khoảng nào là lựa chọn tốt, và vì sao?
4. Ở một quốc gia dùng 60 Hz, một sóng dài 16,7 ms. Ở đó những khoảng thời gian nào là tốt? Khoảng ngắn nhất tốt cho cả hai nơi là bao nhiêu?
5. Ở một quốc gia dùng 50 Hz, một cái máy lấy trung bình trên 20 ms, vậy mà bạn vẫn thấy một sóng chậm trên màn hình. Nó có thể đến từ ổ cắm điện không?

:::

## Cho một buổi tối

::: exercise exr:noi-where-do-the-blanks-go {level=3 kind=derivation}

Bạn có thời gian cho 20 số đọc. Bạn dùng một số lần đọc cho mẫu trắng và phần còn lại cho mẫu. Mỗi số đọc đơn lẻ phân tán $s$, và máy không trôi.

1. Bạn đọc mẫu trắng $m$ lần và đọc mẫu $n$ lần. Chứng minh rằng tín hiệu phân tán $s\sqrt{1/n + 1/m}$.
2. Tính biểu thức này cho $m = 1$, 5 và 10, với $n = 20 - m$.
3. Chứng minh rằng chia đều là tốt nhất. *Một cách làm:* đặt $m = 10 - x$ và $n = 10 + x$ vào $1/n + 1/m$.
4. Một mẫu trắng dùng cho 19 mẫu khác nhau, mỗi mẫu đọc một lần. Bây giờ bạn được đọc thêm một lần nữa. Đọc thêm ở đâu thì có ích nhất?

:::

::: exercise exr:noi-best-number {level=3 kind=derivation}

Sai số của trung bình của $n$ số đọc sau một mẫu trắng được cho bởi @eq:noi-error-of-mean.

1. Bình phương nó lên, và gọi bình phương ấy là $E(n)$. Vì sao $E$ và sai số có giá trị thấp nhất ở cùng một $n$?
2. Tìm $n$ làm cho $E$ thấp nhất. Bạn sẽ được @eq:noi-best-n.
3. Chứng minh rằng tại $n$ ấy, phần nhiễu của $E$ lớn đúng gấp đôi phần trôi.
4. Hai đường của @fig:noi-stop cắt nhau ở chỗ hai phần bằng nhau. Số lần đọc tốt nhất nằm bên trái hay bên phải chỗ cắt? Hai chỗ khác nhau hệ số nào?
5. Một cái máy có $s = 3$ và $d = 0{,}1$. Sau bao nhiêu số đọc thì bạn trở lại với mẫu trắng?

:::

::: exercise exr:noi-candle {level=3 kind=estimation}

Ban đêm, có bao nhiêu photon của một ngọn nến cách xa một kilômét đi vào mắt bạn?

Một ngọn nến cho khoảng 1 candela, và theo định nghĩa của đơn vị này, đó là $1/683$ oát vào mỗi đơn vị góc khối, với ánh sáng xanh lục 555 nm [@wikipediacandela2026]. (Nến thật có màu vàng và cho nhiều photon hơn thế. Ở đây ta chỉ cần độ lớn.) Trong bóng tối, đồng tử của mắt rộng khoảng 7 mm.

1. Một photon 555 nm có năng lượng bao nhiêu?
2. Ở khoảng cách 1 km, đồng tử che bao nhiêu phần của một đơn vị góc khối?
3. Có bao nhiêu photon đi vào mắt trong một giây, và trong một phần mười giây?
4. Ánh sáng trong một phần mười giây run bao nhiêu phần trăm? Bạn có thấy được độ run ấy không?
5. Làm lại câu 3 và câu 4 cho 10 km. Ta đã bỏ qua những gì?

:::

::: exercise exr:noi-dim-band {level=3 kind=derivation}

Một chùm sáng có $N_0$ photon đi qua mẫu trắng, và một chùm có $N$ photon đi qua mẫu. Máy chia hai số ấy: $T = N/N_0$.

1. Mỗi số đếm run bằng căn bậc hai của nó. Chứng minh rằng $T$ có độ không đảm bảo tương đối $\sqrt{1/N + 1/N_0}$.
2. Tính nó cho $T = 0{,}5$ với $N_0 = 900$ và với $N_0 = 90\,000$.
3. Tính nó cho $T = 0{,}01$ với cả hai $N_0$ ấy.
4. Nhiều nhà hoá học nói: "mẫu tối quá, nên tôi cần một đầu dò tốt hơn". Các con số của câu 3 trả lời thế nào?

:::

::: exercise exr:noi-star {level=3 kind=estimation}

Vào một đêm trong và tối, bạn thấy được những ngôi sao đến khoảng cấp 6. Mỗi giây, một ngôi sao cấp 0 gửi khoảng $8{,}8\times 10^{9}$ photon ánh sáng vàng lục qua mỗi mét vuông. Chúng tôi tính con số này từ một bảng [@wikipediamagnitude2026]. Thêm năm cấp thì ánh sáng ít đi 100 lần. Đồng tử rộng 7 mm.

1. Trong một giây có bao nhiêu photon của một ngôi sao cấp 0 đi vào mắt bạn? Còn của một ngôi sao cấp 6?
2. Giả sử mắt gom ánh sáng trong một phần mười giây. Đó là bao nhiêu photon của ngôi sao mờ, và chúng run bao nhiêu?
3. Năm 1942, ba nhà nghiên cứu cho người ta nhìn những chớp sáng mờ. Để thấy một chớp, người ta cần từ 54 đến 148 photon ở mặt trước của mắt [@hecht1942]. Hãy so sánh.
4. Một ngôi sao cấp 11: có bao nhiêu photon trong một phần mười giây? Điều gì xảy ra nếu bạn nhìn nó qua một kính thiên văn có gương rộng 20 cm?
5. Các nhà nghiên cứu nói rằng ở gần giới hạn này, ánh sáng run chứ không phải con người run. Hãy giải thích câu ấy cho một người chỉ mới đọc trang nói về hai cái mái.

:::
