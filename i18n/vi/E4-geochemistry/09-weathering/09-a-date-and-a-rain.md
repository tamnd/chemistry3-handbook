---
title: Một tuổi đá và một cơn mưa
source: content/E4-geochemistry/09-weathering/09-a-date-and-a-rain.md
source_hash: 394cc312
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử trang này.** Theo kế hoạch, mười bạn đọc sẽ làm nó với một chiếc đồng hồ trước khi tập này ra mắt. Đến lúc đó, các khoảng thời gian chúng tôi ghi chỉ là phỏng đoán.

Đây là một cột mốc. Nó hỏi xem bạn có dùng được những gì chín chương đầu của tập này có hay không. Nó gồm ba phần, và phần nào cũng đứng riêng được. Sau mỗi phần bạn có thể dừng. Bạn cần giấy, một cây thước, một máy tính cầm tay có phím logarit, và khoảng một giờ cho mỗi phần. Không ai phải chạm vào hòn đá nào.

> **Cái gì là thật, cái gì là của chúng tôi.** *Thật:* các tỉ số của những thiên thạch [@murthy1964]. Chu kì bán rã của rubidium-87 [@iaealivechart2026]. Các tốc độ hoà tan [@palandri2004]. Tuyết và các mạch nước [@feth1964]. Basalt từ đáy Đại Tây Dương [@hertogen1985]. Hàm lượng trong thứ vật liệu đá cổ nhất [@lodders2025]. Các nguyên tố ở lại trong olivine và pyroxene chắc đến đâu [@arth1976]. *Của chúng tôi:* những hạt tròn nhẵn cỡ 1 mm ở phần B, và lớp manti của phần C với thành phần của nó.

::: lab lab:wea-a-date-and-a-rain (Một tuổi đá và một cơn mưa) {kind=data data=E4/meteorites-rb-sr}

**Phần A. Các thiên thạch này bao nhiêu tuổi?** (Chương 7)

Mười bốn mẫu lấy từ năm thiên thạch đá. Với mỗi mẫu, bảng cho tỉ số $x = {}^{87}\mathrm{Rb}/{}^{86}\mathrm{Sr}$ và tỉ số $y = {}^{87}\mathrm{Sr}/{}^{86}\mathrm{Sr}$. Chỗ nào phòng thí nghiệm đo $y$ hai lần, chúng tôi in giá trị đầu. Trong bản báo cáo có hai giá trị nằm trong ngoặc, và chúng tôi giữ nguyên dấu ngoặc.

| Mẫu | $x$ | $y$ | Mẫu | $x$ | $y$ |
| :--- | ---: | ---: | :--- | ---: | ---: |
| Peace River 1 | 0,787 | 0,7478 | Orgueil IB | (0,608) | 0,7435 |
| Peace River 2 | 0,686 | 0,7400 | Orgueil IC | 0,633 | 0,7436 |
| Peace River 3 | 0,478 | 0,7267 | Orgueil II | 0,671 | 0,7435 |
| Peace River 4 | 0,656 | 0,7471 | Murray | 0,473 | 0,7300 |
| Peace River 5 | 0,720 | 0,7488 | Mokoia A | 0,2154 | (0,7129) |
| Peace River 6 | 0,709 | 0,7467 | Mokoia B | 0,2135 | 0,7146 |
| Orgueil IA | 0,650 | 0,7444 | Lancé | 0,274 | 0,7185 |

::: figure fig:wea-mile-points {fig=e4-09-milestone-fourteen-points width=1}
Mười bốn mẫu, do [@murthy1964] đo. Dấu rỗng: một giá trị nằm trong ngoặc ở bản báo cáo.
:::

1. Đặt thước qua các điểm của @fig:wea-mile-points, ước lượng bằng mắt. Đọc độ dốc $s$ và độ cao ở $x = 0$. Làm hai lần, với hai vị trí của thước mà bạn thấy đều hợp lí.
2. Tính tuổi từ $t = \ln(1+s)/\lambda$, với $\lambda = \ln 2/T$ và chu kì bán rã $T = 4{,}97\times10^{10}$ năm.
3. Bây giờ làm bằng số. Với $n = 14$, các tổng là $\sum x = 7{,}7739$, $\sum y = 10{,}3081$, $\sum x^2 = 4{,}80374$ và $\sum xy = 5{,}75595$. Độ dốc là $s = \left(\sum xy-\frac1n\sum x\sum y\right)/\left(\sum x^2-\frac1n\left(\sum x\right)^2\right)$. Hãy so với kết quả của cây thước.
4. Độ phân tán của các điểm quanh đường thẳng cho độ dốc một độ không đảm bảo là 0,0042. Độ không đảm bảo của tuổi là bao nhiêu?
5. Tuổi sẽ là bao nhiêu nếu chu kì bán rã ngắn hơn 2 phần trăm?

**Phần B. Ai ra đi trước trong mưa, và một mạch nước thật có đồng ý không?** (chương này)

| Khoáng vật | $\log k_\mathrm{r}$ ở pH 5,6, 25 °C | $V_\mathrm{m}$, cm³/mol |
| :--- | ---: | ---: |
| Calcite | −5,55 | 36,9 |
| Andesine | −11,34 | 100,4 |
| Biotite | −12,35 | 152 |
| Feldspar kali | −12,28 | 108,7 |
| Thạch anh | −13,34 đến −13,99 | 22,7 |

1. Tính đời của một hạt tròn 1 mm cho từng khoáng vật, và cho biết thứ tự.
2. So với tuyết, một lít nước của các mạch theo mùa đã nhận thêm 111,8 µmol natri, 67,6 calcium, 21,8 magnesium và 19,7 kali. Hãy tìm lượng plagioclase, biotite và feldspar kali đứng sau đó. Tất cả đều thành kaolinite. Một biotite có ba magnesium và một kali.
3. Theo phép tính thì phải có bao nhiêu silica? Mỗi natri của plagioclase, mỗi biotite và mỗi feldspar kali mang lại hai, còn calcium của plagioclase thì không. Cộng thêm 2,7 µmol của tuyết. Các mạch nước có 273. Bạn lệch bao nhiêu phần trăm?
4. Câu trả lời cho câu 1 hợp với câu trả lời cho câu 2 đến đâu? Hãy nêu một khoáng vật hợp và một khoáng vật không hợp.

**Phần C. Bao nhiêu phần lớp manti đã nóng chảy để có khối basalt này?** (Chương 4 và 5)

Một mẫu basalt từ đáy Đại Tây Dương, mẫu 558-29-1, có sáu nguyên tố đất hiếm. Khi tính, mọi hàm lượng đều được chia cho hàm lượng của chondrite. Lớp manti là của chúng tôi. Nó chứa gấp 2,7 lần chondrite, và khoáng vật của nó là 57 phần trăm olivine, 28 phần trăm orthopyroxene và 15 phần trăm diopside, một pyroxene có calcium.

| Nguyên tố | $K$ olivine | $K$ orthopyroxene | $K$ diopside | Chondrite, ppm | Basalt, ppm |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cerium | 0,0069 | 0,024 | 0,070 | 0,633 | 22,6 |
| Neodymium | 0,0066 | 0,033 | 0,12 | 0,482 | 13,4 |
| Samarium | 0,0066 | 0,054 | 0,18 | 0,156 | 3,37 |
| Europium | 0,0068 | 0,054 | 0,18 | 0,0601 | 1,19 |
| Ytterbium | 0,014 | 0,34 | 0,16 | 0,170 | 2,45 |
| Lutetium | 0,016 | 0,42 | 0,13 | 0,0255 | 0,42 |

1. Với mỗi nguyên tố, chia basalt cho chondrite.
2. Tính hệ số chung $D$ của mỗi nguyên tố: tổng của phần khoáng vật nhân với $K$ trên ba khoáng vật.
3. Tính khối nóng chảy từ $C = 2{,}7/(D+F(1-D))$, theo đơn vị của chondrite, với $F$ = 3, 7 và 10 phần trăm.
4. $F$ nào gần nhất? Hãy dùng quy tắc này: với mỗi nguyên tố lấy logarit tự nhiên của mô hình chia cho basalt, bình phương lên, lấy trung bình của sáu bình phương, rồi lấy căn.
5. Một mẫu basalt khác của cùng chuyến khảo sát có, so với chondrite, Ce 9,6; Nd 12,2; Sm 14,6; Eu 14,8; Yb 15,8 và Lu 17,6. Hãy thử khớp mẫu này. Nó nói gì về lớp manti *của nó*? Khoảng cách của câu 4 cũng là một trọng tài tốt ở đây.

**Câu hỏi cuối cùng. Mỗi câu trả lời không chứng minh điều gì?**

Hãy viết hai câu cho mỗi phần.

:::

## Đáp án và điểm

Hãy đếm cho thật thà. Có 30 điểm: tám cho mỗi phần và sáu cho câu hỏi cuối cùng. Đáp án của chúng tôi nằm bên dưới bảng điểm. Hãy lấy một tờ giấy che lại cho đến khi làm xong một phần.

| | Cách làm | Con số | Điều ngờ | Giới hạn |
| --- | --- | --- | --- | --- |
| Phần A | 2 cho đường thẳng và công thức | 2 cho một tuổi từ 4,0 đến 5,2 | 2 cho độ không đảm bảo | 2 cho thời điểm mà đường thẳng ghi lại |
| Phần B | 2 cho các đời hạt | 2 cho ba lượng | 2 cho silica và chỗ hụt của nó | 2 cho chiếc cốc và quả đồi |
| Phần C | 2 cho $D$ và $C$ | 2 cho $F$ tốt nhất | 2 cho khoảng cách | 2 cho mẫu basalt thứ hai |

Ở câu hỏi cuối cùng, mỗi câu tốt được một điểm.

Bạn bị mất điểm? Với phần A, hãy đọc lại cách một đường thẳng trở thành một tuổi, ở Chương 7. Với phần B, hãy đọc @sec:wea-life-of-a-grain và @sec:wea-balance. Với phần C, hãy đọc cách một khối nóng chảy gom những gì các khoáng vật không muốn giữ, ở Chương 5. Có từ 20 điểm trở lên, bạn đã sẵn sàng cho phần còn lại của tập này. Nếu ít hơn, bây giờ bạn biết nên đọc lại câu chuyện nào trong ba câu chuyện, và trang này có mặt là vì thế.

## Chúng tôi tìm thấy gì

**Phần A.** Theo các tổng, độ dốc là 0,0659 và độ cao ở $x = 0$ là 0,6997. Cây thước cho một giá trị nào đó từ 0,060 đến 0,073. Tuổi là $t = \ln(1{,}0659)\times4{,}97\times10^{10}/\ln 2 = 4{,}57\times10^{9}$ năm.

*Điều ngờ.* Độ không đảm bảo 0,0042 trên độ dốc 0,0659 là 6 phần trăm, và tuổi nhận lại chừng ấy: 4,57 ± 0,28 tỉ năm. Đây là một độ không đảm bảo đo chuẩn, tính từ độ phân tán của các điểm. Điều ngờ của chu kì bán rã chưa có trong đó. Chu kì bán rã ngắn hơn 2 phần trăm làm cho tuổi nhỏ hơn 2 phần trăm, 4,48.

*Giới hạn.* Đường thẳng ghi lại thời điểm rubidium và strontium được chia cho các mẫu này lần cuối. Các điểm phân tán nhiều hơn sai số của phép đo, vậy các mẫu không bắt đầu hoàn toàn từ cùng một trạng thái, hoặc không phải mẫu nào cũng giữ kín từ đó đến nay. Và ít điểm thì có thể đánh lừa ta. Riêng sáu mẫu của Peace River cho 5,1 ± 1,2 tỉ năm, vì lượng rubidium của chúng khác nhau quá ít.

**Phần B.** Một hạt 1 mm tồn tại 56 ngày nếu là calcite, 34 000 năm nếu là andesine, 230 000 nếu là biotite, 280 000 nếu là feldspar kali và 15 đến 68 triệu năm nếu là thạch anh. Đây cũng là thứ tự.

Một lít nước đòi hỏi 179,4 µmol plagioclase, An38, cùng 7,3 biotite và 12,4 feldspar kali. Silica từ chúng là $2\times(111{,}8+7{,}3+12{,}4) = 263$, và cùng với tuyết là 266. Số đo là 273, vậy ta lệch 3 phần trăm.

*Điều ngờ và giới hạn.* Trong cốc andesine nhanh, và trong mạch nước nó làm phần việc chính: điều này hợp. Trong cốc biotite chậm như feldspar kali, và trong phép cân đối có ít biotite hơn: điều này cũng hợp, nhưng bạn không biết trong đá có bao nhiêu của mỗi thứ. Điều không hợp là thời gian. Nước chỉ gặp các hạt này vài tháng chứ không phải hàng nghìn năm, và quả đồi chậm hơn chiếc cốc khoảng một trăm lần. Ba khoáng vật *có thể* cho ra thứ nước này. Chúng có thật sự làm thế không thì chỉ đá mới nói được.

**Phần C.** Tất cả theo đơn vị của chondrite, trừ $D$:

| | Ce | Nd | Sm | Eu | Yb | Lu | Khoảng cách |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Basalt | 35,7 | 27,8 | 21,6 | 19,8 | 14,4 | 16,5 | |
| $D$ | 0,021 | 0,031 | 0,046 | 0,046 | 0,127 | 0,146 | |
| Nóng chảy 3 phần trăm | 53,4 | 44,9 | 36,2 | 36,2 | 17,6 | 15,7 | 42 % |
| Nóng chảy 7 phần trăm | 30,1 | 27,3 | 24,0 | 23,9 | 14,3 | 13,1 | 15 % |
| Nóng chảy 10 phần trăm | 22,7 | 21,1 | 19,1 | 19,1 | 12,6 | 11,7 | 27 % |

Bảy phần trăm gần nhất. Sáu phần trăm cho 16 và tám cho 17, nên "từ 5 đến 9" là một câu trả lời đúng mực.

*Điều ngờ.* Trong mô hình, europium cao hơn 21 phần trăm và lutetium thấp hơn 20 phần trăm. Các $K$ là giá trị trung bình, và từng cặp tinh thể với khối nóng chảy riêng lẻ khác nhau tới 15 lần [@arth1976].

*Giới hạn.* Việc khớp không chứng minh lớp manti của chúng tôi. Một hỗn hợp khác với một phần nóng chảy khác cũng khớp được. Nó có thể nói rằng một hỗn hợp là không hợp: với 8 phần trăm garnet, thứ giữ chặt ytterbium, khối nóng chảy chỉ có 2,6 lần chondrite, còn basalt có 14.

*Mẫu basalt thứ hai* có ít cerium hơn ytterbium. Không phần nóng chảy nào từ lớp manti của chúng tôi làm được thế, vì cerium luôn vào khối nóng chảy dễ hơn. Vậy lớp manti của nó đã mất cerium từ trước, nhiều khả năng trong một khối nóng chảy đã rời đi trước đó.

**Mỗi câu trả lời không chứng minh điều gì?** Vài câu tốt. A: "Đường thẳng không nói rằng cả năm thiên thạch sinh ra trong cùng một năm." "Nó không nói Trái Đất bao nhiêu tuổi." B: "Phép cân đối không nói trong đá có bao nhiêu thạch anh." "Các đời hạt ấy không phải là đời hạt trên một quả đồi." C: "Bảy phần trăm chỉ đúng cho lớp manti của chúng tôi." "Một mẫu basalt không nói thay cho cả đáy Đại Tây Dương."
