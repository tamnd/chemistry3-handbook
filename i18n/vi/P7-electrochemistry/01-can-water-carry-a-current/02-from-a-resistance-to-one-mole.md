---
title: Từ một điện trở đến một mol
source: content/P7-electrochemistry/01-can-water-carry-a-current/02-from-a-resistance-to-one-mole.md
source_hash: 7712eb3a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người bạn nhắn cho bạn: "Nước muối của mình có 500 ôm. Thế có nhiều không?" Bạn không trả lời được. Bạn ấy không nói các bản cực lớn bao nhiêu, cũng không nói chúng cách nhau bao xa. Bạn ấy đã đo cái hộp của mình cũng nhiều như đo nước. Làm sao lấy cái hộp ra khỏi con số?

## Dài hơn và rộng hơn {#sec:mob-length-and-area}

Hãy lấy một bình đo như trong @fig:mob-conductance-cell, có hai bản cực phẳng đặt đối diện nhau. Dòng điện đi thẳng từ bản này sang bản kia.

::: figure fig:mob-conductance-cell {fig=p7-01-conductance-cell width=1}
Bình để đo điện trở của chất lỏng. Hai bản platinum có diện tích $A$ đặt cách nhau một khoảng $l$. Nguồn cho một điện áp đổi dấu vài nghìn lần mỗi giây. Hình không theo tỉ lệ.
:::

Hãy cho quãng đường dài gấp đôi. Bây giờ mỗi ion gặp một quãng chất lỏng dài gấp đôi với cùng điện áp ấy, nên điện trở tăng gấp đôi. Hãy cho các bản cực lớn gấp đôi. Bây giờ có hai dòng chạy song song, và điện trở còn một nửa. @fig:mob-length-and-area vẽ cả hai bước. Vậy $R$ tỉ lệ với $l/A$, và hệ số đứng trước thuộc về chất lỏng. Người ta thích chất dẫn điện tốt thì có số lớn, nên họ dùng nghịch đảo của hệ số ấy.

::: figure fig:mob-length-and-area {fig=p7-01-length-and-area width=1}
Cùng một chất lỏng trong ba cái hộp. Quãng đường gấp đôi thì điện trở gấp đôi. Diện tích gấp đôi thì điện trở còn một nửa. Độ dẫn điện của cả ba như nhau.
:::

::: definition def:mob-conductivity (Độ dẫn điện) {lean="none: một định nghĩa"}
Một chất lỏng có điện trở $R$ giữa hai bản phẳng diện tích $A$, cách nhau một khoảng $l$, thì có *độ dẫn điện*
$$ \kappa = \frac{1}{R}\cdot\frac{l}{A}. $$ {#eq:mob-kappa}
Đơn vị của nó là $\mathrm{ohm^{-1}\,m^{-1}}$. Một chia cho một ôm gọi là một siemens, S, nên đơn vị là S/m.
:::

Có một cách nói thứ hai cho cùng điều ấy. Điện áp chia cho khoảng cách là điện trường, $E = U/l$, và cường độ dòng điện chia cho diện tích là mật độ dòng, $j = I/A$. Với $R = U/I$, định nghĩa trở thành
$$ j = \kappa E. $$ {#eq:mob-field}
Dạng này không biết gì về cái hộp. Nó đúng ở từng điểm của chất lỏng, cả khi dòng điện không đi thẳng. (Trong mục này và ở @sec:mob-speed, chữ $E$ là điện trường, tính bằng V/m. Từ Chương 2 trở đi nó là thế điện cực, tính bằng V.)

Ai đo được $l/A$ của một bình thật? Các bản không bao giờ phẳng tuyệt đối, và một phần dòng điện đi vòng qua mép của chúng. Ở đây cây thước là dụng cụ kém. Có một dụng cụ tốt hơn: một chất lỏng mà người ta đã biết độ dẫn điện.

## Một chất lỏng đã biết {#sec:mob-known-liquid}

Muốn vậy, phải có ai đó làm việc này một lần bằng thước, và làm hết sức cẩn thận. Viện tiêu chuẩn của Hoa Kỳ đã làm một bình có ống thuỷ tinh biết rõ chiều dài và bề rộng, rồi đo ba dung dịch potassium chloride trong đó [@shreiner2004, page 9]. @fig:mob-known-liquid có các giá trị của họ từ 0 đến 50 °C. Ở 25 °C, chúng là 0,140823; 1,28246 và 10,862 S/m, cho 0,01; 0,1 và 1 mol trong một kilôgam nước.

::: figure fig:mob-known-liquid {fig=p7-01-known-liquid width=1}
Độ dẫn điện của ba dung dịch potassium chloride, đo tại viện tiêu chuẩn của Hoa Kỳ. Mỗi nấc trên thang bên trái là gấp mười lần. Số liệu từ Bảng 4 của [@shreiner2004], một công trình của chính phủ Hoa Kỳ, hình do chúng tôi vẽ.
:::

Từ đó, mọi người khác không cần thước nữa. Bạn đổ một trong ba dung dịch ấy vào bình của mình, đo $R$, rồi tính ngược ra $l/A$. Số này là *hằng số bình đo*. Nó giữ nguyên cho mọi chất lỏng về sau, miễn là không ai làm cong các bản cực.

::: example ex:mob-known-liquid (Một bình, hai chất lỏng)
Hệ là một bình đo ở 25 °C, với các số chỉ tự nghĩ ra. Nó chỉ 713 ôm với dung dịch 0,01 mol/kg, và 2150 ôm với một chất lỏng thứ hai. Độ dẫn điện của chất lỏng thứ hai là bao nhiêu?

*Cái bình.* Từ @eq:mob-kappa, $l/A = \kappa R = 0{,}140823 \times 713 = \qty{100.4}{m^{-1}}$. Đó là một bình có các bản 1 cm² đặt cách nhau 1 cm.

*Chất lỏng.* $\kappa = 100{,}4/2150 = \qty{0.0467}{S/m}$.

*Kiểm tra.* Điện trở gấp ba thì độ dẫn điện còn một phần ba, và $0{,}1408/3 = 0{,}047$.
:::

Hãy nhìn cả nhiệt độ trong @fig:mob-known-liquid nữa. Từ 0 đến 50 °C, độ dẫn điện của hai dung dịch loãng tăng 2,7 lần, của dung dịch đặc tăng 2,5 lần. Ở gần 25 °C, thế là khoảng 2 phần trăm cho mỗi độ. Vậy một con số về chất lỏng mà không kèm nhiệt độ thì chỉ là nửa con số.

## Vì sao điện áp phải dao động {#sec:mob-why-a-wave}

Sao không lấy một cục pin rồi đọc một dòng điện đứng yên? Hãy thử trong đầu. Lúc đầu, toàn bộ điện áp nằm trên chất lỏng, và dòng điện là $U/R$. Nhưng ở các bản cực, ion dồn đống lại, vì platinum chẳng có gì cho chúng, và ở điện áp thấp thì không phản ứng nào chạy. Các đống ấy đẩy ngược lại. Chẳng bao lâu dòng điện gần như hết, như ở phần trên của @fig:mob-why-a-wave, và đồng hồ sẽ nói rằng chất lỏng dẫn điện kém. Thật ra nó đã đo chỗ giáp ranh.

::: figure fig:mob-why-a-wave {fig=p7-01-why-a-wave width=1}
Tính cho một chất lỏng 500 ôm giữa hai bản, mỗi vôn chúng tích được 0,1 mA s. Ở trên, điện áp không đổi: dòng điện tàn dần trong khi các bản tích điện. Ở dưới, điện áp có một nghìn sóng mỗi giây: dòng điện giữ độ cao mà chất lỏng quyết định.
:::

Lối thoát là đảo điện áp trước khi các đống ấy kịp lớn. Với một nghìn sóng mỗi giây, các ion chỉ lắc qua lắc lại chưa đến một phần trăm micrômét và không bao giờ chất thành đống. Các bản cực biến khỏi phép tính, còn chất lỏng ở lại. Chính những đống ion ấy là đề tài của Chương 4, và điện áp dao động sẽ thành một dụng cụ riêng ở Chương 11.

Có một lối thứ hai, và bài thực hành tại nhà của chúng ta dùng nó. Một cặp kim loại cho dòng điện đi, còn một cặp *khác*, không có dòng nào đi qua, thì đọc điện áp ở bên trong chất lỏng.

## Chia cho lượng chất {#sec:mob-per-mole}

Cái hộp đã ra khỏi con số. Còn muối thì sao? Hãy lấy hydrochloric acid. Walter Hamer và Harold DeWane đã gom số đo của nhiều phòng thí nghiệm và vẽ một đường cong qua chúng [@hamer1970, page 24]. Với 0,1 mol/L, độ dẫn điện là 3,91 S/m, và với 1 mol/L là 33,2 S/m. Nhiều acid hơn, nhiều hạt mang điện hơn, dòng điện lớn hơn. Phần bên trái của @fig:mob-per-mole trông đúng như ta nghĩ, cho đến chừng 5 mol/L. Rồi có chuyện lạ. Đường cong uốn lại và đi xuống. Nhiều acid nhất không phải là dẫn điện tốt nhất.

::: figure fig:mob-per-mole {fig=p7-01-per-mole width=1}
Hydrochloric acid ở 25 °C. Bên trái: độ dẫn điện tăng, uốn lại ở gần 5,5 mol/L rồi giảm. Bên phải: phần của một mol giảm ngay từ đầu. Các điểm được tính từ Bảng 11 của [@hamer1970], một công trình của chính phủ Hoa Kỳ.
:::

Muốn thấy mỗi mol làm được gì, hãy chia cho nồng độ.

::: definition def:mob-molar-conductivity (Độ dẫn điện mol) {lean="none: một định nghĩa"}
**Độ dẫn điện mol** của một chất tan là độ dẫn điện của dung dịch, đã bớt phần của nước, chia cho nồng độ:
$$ \Lambda = \frac{\kappa}{c}. $$ {#eq:mob-molar}
Với $\kappa$ tính bằng S/m và $c$ tính bằng mol/m³, đơn vị của nó là S m²/mol. Các con số vào khoảng 0,01, nên các bảng ghi chúng theo $10^{-4}$ S m²/mol. Đơn vị này cũng chính là S cm²/mol.
:::

Hãy để ý đơn vị của $c$. Một mol/L là 1000 mol/m³, và quên con số 1000 là lỗi hay gặp nhất của chương này. Với acid 0,1 mol/L, $\Lambda = 3{,}911/100 = 391{,}1\times10^{-4}$ S m²/mol.

Có thể hình dung $\Lambda$ thế này: đặt một mol muối giữa hai bản cực cách nhau 1 m, và cho các bản lớn đúng bằng mức dung dịch cần. Điện dẫn của cái hộp khổng lồ ấy, tính bằng siemens, chính là $\Lambda$ tính bằng S m²/mol. Nếu bạn thêm nước, các bản phải lớn ra, nhưng giữa chúng vẫn là một mol. Nếu mỗi ion cứ đi đường của mình như thể trong nước chẳng có ai khác, thì không có gì thay đổi. Phần bên phải của @fig:mob-per-mole nói rằng có thay đổi. Ở 6 mol/L, mỗi mol chỉ chở được một phần ba so với khi acid loãng.

::: example ex:mob-potassium-chloride (Hai phòng thí nghiệm, cách nhau một trăm năm)
Dung dịch chuẩn 0,01 mol/kg KCl có 0,140823 S/m ở 25 °C. Độ dẫn điện mol của nó là bao nhiêu? Hãy so với các số đo năm 1908, mà một bảng năm 1920 ghi là 141,5 cho 0,01 mol/L [@fowle1920, page 349].

*Nồng độ.* Một kilôgam nước muối loãng chiếm khoảng 1,003 L ở 25 °C. Vậy 0,01 mol/kg là 0,00997 mol/L, tức 9,97 mol/m³.

*Phần của một mol.* $\Lambda = 0{,}140823/9{,}97 = 141{,}2\times10^{-4}$ S m²/mol.

*So sánh.* Hai con số khác nhau 0,3 trên 141, tức 0,2 phần trăm. Năm 1908 chẳng ai có đồng hồ hiện số.
:::

@fig:mob-where-the-question-stands cho thấy bạn đã đi đến đâu. Cái hộp đã ra ngoài, lượng chất cũng đã ra ngoài. Trong phần còn lại, hai loại ion vẫn trộn lẫn.

::: figure fig:mob-where-the-question-stands {fig=p7-01-where-the-question-stands width=1}
Con đường của chương này. Mỗi mũi tên lấy một thứ ra khỏi con số mà đồng hồ chỉ.
:::

::: check chk:from-a-resistance
1. Một bình đo có các bản 2,0 cm² đặt cách nhau 1,0 cm, đựng đầy potassium chloride 0,1 mol/kg ở 25 °C. Bạn nghĩ điện trở sẽ là bao nhiêu?
2. Có người chỉ đổ vào bình ấy đến nửa chiều cao các bản. Điện trở thay đổi thế nào? Độ dẫn điện mà người ấy tính với hằng số bình đo cũ thay đổi thế nào?
3. Một dung dịch muối ăn 0,010 mol/L có độ dẫn điện 0,102 S/m ở 18 °C. Hãy tính $\Lambda$.
4. Bạn thêm nước vào một cái hộp có một mol muối cho đến khi thể tích tăng gấp đôi. $\Lambda$ tăng một chút. Chất lỏng dẫn điện tốt hơn hay kém hơn trước?
:::
