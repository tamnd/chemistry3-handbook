---
title: Số oát cho mỗi mét vuông
source: content/E2-environmental-chemistry/06-greenhouse-gases/04-watts-for-each-square-metre.md
source_hash: 4ff77a6b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cú đẩy, tính bằng oát {#sec:ghg-forcing}

Bạn thêm CO₂ vào không khí. Trước khi mọi thứ khác kịp thay đổi, ánh sáng rời hành tinh đã ít đi, vì các lớp cuối cùng đã dời lên cao. Bây giờ 240 W/m² đi vào và ít hơn một chút đi ra. Chút ít ấy là điều ta muốn biết. Nó là cú đẩy mà một chất khí gây ra, trước khi mặt đất kịp đáp lại.

::: definition def:ghg-forcing (Cưỡng bức bức xạ) {lean="none: tên của một hiệu số"}
**Cưỡng bức bức xạ** $\Delta F$ của một thay đổi là sự chênh lệch mà nó tạo ra giữa ánh sáng đi vào và ánh sáng đi ra, tính bằng W/m², trung bình trên cả Trái Đất và *trước khi nhiệt độ ở mặt đất thay đổi*. Khi $\Delta F$ lớn hơn 0, Trái Đất nhận vào nhiều hơn gửi ra, và nó ấm lên. Trong chương này, năm 1750 là điểm xuất phát.
:::

Các bài báo dùng nhiều loại cưỡng bức. Chúng khác nhau ở chỗ cái gì đã được phép đáp lại: tầng bình lưu, hay cả mây nữa. Các con số trong bảng của @sec:ghg-others để cho tất cả những thứ ấy đáp lại, trừ mặt đất. Với CO₂, các loại chỉ khác nhau vài phần trăm, và ta không đi sâu hơn.

Làm sao có được con số? Không ai bật tắt được CO₂ của Trái Đất. Người ta lấy các vạch của phân tử, đã đo trong phòng thí nghiệm, và không khí đã đo, từng lớp một. Rồi một chương trình làm cho vài trăm nghìn nhịp điều mà mô hình nhỏ của ta đã làm cho vài nhịp. Vậy một cưỡng bức là con số *tính ra*, từ những thứ đo được. Kết quả của các chương trình ấy viết được trong một dòng [@myhre1998; @noaaaggi2026].

::: law law:ghg-log (Logarit của cưỡng bức) {evidence=lab:ghg-ice-and-forcing lean="none: một công thức khớp với những phép tính dài, không phải một định luật chính xác"}
Khi CO₂ của không khí đi từ $C_0$ đến $C$, cưỡng bức vào khoảng
$$ \Delta F = \qty{5.35}{}\ \mathrm{W/m^2} \times \ln\frac{C}{C_0} . $$ {#eq:ghg-log}
Công thức đúng cho những lượng không xa lượng của ta, từ một nửa đến vài lần gấp đôi của 280 ppm.
:::

Bạn đã biết vì sao trong đó có một logarit. Mỗi *số lần* bằng nhau làm dải rộng thêm một dải hẹp bằng nhau (@der:ghg-doubling-strip).

::: figure fig:ghg-three-views {fig=e2-06-three-views-warm-air width=1}
Một sự việc trong ba cách nhìn. Máy đo nhìn thấy gì: vết cắn trong ánh sáng của Trái Đất, đo từ vũ trụ [@hanel1971]. Các phân tử làm gì: một CO₂ hấp thụ một photon của mặt đất và uốn. Ta viết gì: dòng công thức của cưỡng bức.
:::

@fig:ghg-three-views đặt ba mục cạnh nhau: điều nhìn thấy từ vũ trụ, điều phân tử làm, và điều ta viết ra.

::: example ex:ghg-forcing (Cú đẩy của lượng CO₂ mới)
Khoảng năm 1750, không khí có 278 ppm, và năm 2025 có 425,6 ppm [@noaaaggi2026]. Cưỡng bức lớn bao nhiêu?

Trước hết hãy đoán: không khí có thêm 53 phần trăm của một chất khí quan trọng. Trong 240 W/m², có lẽ là một phần mười?

Phép tính.
$$ \Delta F = \qty{5.35}{} \times \ln\frac{\qty{425.6}{}}{278} = \qty{5.35}{} \times \qty{0.426}{} = \qty{2.28}{}\ \mathrm{W/m^2}. $$
Chỉ số của NOAA dùng một công thức mới hơn và dài hơn, và được 2,37 cho cùng năm ấy [@noaaaggi2026].

*Điều này có nghĩa là:* đó là một phần trăm lượng ánh sáng đi qua sổ thu chi của Trái Đất. Nghe có vẻ ít. Nhưng nó làm việc ngày đêm trên mỗi mét vuông. Trên một căn phòng 20 m², đó là một bóng đèn 46 W mà ai đó quên tắt, ở khắp Trái Đất, chừng nào chất khí còn ở lại.
:::

## Số lần bằng nhau, bước bằng nhau {#sec:ghg-equal-factors}

Trong phần dự đoán, bạn đã phải nói 140 ppm tiếp theo sẽ làm gì.

::: example ex:ghg-doubling (140 ppm đầu tiên và 140 ppm tiếp theo)
Cưỡng bức lớn bao nhiêu khi đi từ 280 đến 420 ppm, từ 420 đến 560, và khi gấp đôi?

Trước hết hãy đoán: bạn đã đoán ở đầu chương rồi.

Phép tính. Từ 280 đến 420 là 1,5 lần, và từ 420 đến 560 là 1,333 lần. Vậy
$$ \qty{5.35}{} \ln \qty{1.5}{} = \qty{2.17}{} \qquad\text{và}\qquad \qty{5.35}{} \ln \qty{1.333}{} = \qty{1.54}{}\ \mathrm{W/m^2}. $$
Cả hai cộng lại là $5{,}35 \ln 2 = 3{,}71$ W/m², một lần gấp đôi.

*Điều này có nghĩa là:* 140 ppm tiếp theo đẩy yếu hơn 140 ppm đầu tiên, nhưng vẫn bằng 71 phần trăm. "Ít hơn" không có nghĩa là "không có gì". Muốn có thêm một cú đẩy 2,17 nữa, CO₂ lại phải tăng thêm một nửa, từ 420 lên 630 ppm.
:::

::: figure fig:ghg-log-curve {fig=e2-06-log-curve width=1}
Cưỡng bức của CO₂ so với năm 1750, theo @eq:ghg-log với 280 ppm lúc đầu. Mỗi bậc ở phía bên phải cao bằng bậc trước nó, còn mỗi bước ở bên dưới rộng gấp đôi. Chấm tròn là không khí năm 2025. Tính ra.
:::

Có hai cách đọc @fig:ghg-log-curve, và trong các cuộc cãi nhau, người ta chỉ đọc theo một cách. Đồ thị thoải dần: mỗi ppm thêm vào làm được ít hơn ppm trước một chút. Điều đó đúng. Nhưng ta không thêm khí theo những *bước* bằng nhau. Suốt sáu mươi năm, chính bước của mỗi năm cũng lớn dần (@sec:ghg-mountain). Và đồ thị không bao giờ nằm ngang. Không lượng CO₂ nào là "đầy" cả.

Công thức có số 5,35 tốt đến đâu? Các chương trình dài cho một công thức trong đó chính con số ấy cũng thay đổi một chút theo lượng CO₂ và lượng nitrous oxide [@etminan2016]:

| Từ 280 ppm đến | @eq:ghg-log, W/m² | Công thức dài hơn, W/m² |
| ---: | ---: | ---: |
| 420 | 2,17 | 2,19 |
| 560 | 3,71 | 3,80 |
| 1120 | 7,42 | 7,96 |

Với không khí mà ta đang có, công thức ngắn đúng đến vài phần trăm. Với lượng khí gấp bốn lần, nó thấp hơn 7 phần trăm. Vậy đồ thị thật cong *ít hơn* một logarit một chút.

## Các chất khí khác, và màn mù {#sec:ghg-others}

CO₂ không phải là chất duy nhất. Bảng này cho các cưỡng bức của năm 2025, tất cả so với 1750 [@forster2026]. Khoảng tin cậy được lập sao cho trong mười lần thì chín lần giá trị thật nằm trong đó. Hàng áp chót là tổng mà chúng tôi cộng từ bốn số nhỏ.

| Con người đã thay đổi điều gì | Cưỡng bức năm 2025, W/m² | Khoảng tin cậy |
| --- | ---: | --- |
| carbon dioxide | 2,37 | 2,09 đến 2,65 |
| methane | 0,57 | 0,46 đến 0,68 |
| nitrous oxide | 0,23 | 0,20 đến 0,26 |
| CFC, HFC và những chất khác có fluorine, chlorine hoặc bromine | 0,41 | 0,34 đến 0,49 |
| ozone của lớp không khí thấp, và ozone đã mất ở trên cao | 0,48 | 0,24 đến 0,72 |
| màn mù, do ánh sáng nó hắt trở lại | −0,20 | −0,40 đến 0,00 |
| màn mù, do những đám mây nó làm sáng hơn | −0,76 | −1,37 đến −0,23 |
| đất sáng hơn, bụi sẫm trên tuyết, vệt khói máy bay, nước ở trên cao | 0,00 | nhỏ |
| tất cả cộng lại | 3,10 | 2,35 đến 3,83 |

::: figure fig:ghg-forcings {fig=e2-06-forcings-by-gas width=1}
Cũng những con số ấy, vẽ thành hình. Thanh sang phải làm ấm, thanh sang trái làm lạnh. Nét mảnh trên mỗi thanh là khoảng tin cậy. Hãy nhìn độ dài của các nét mảnh: ta biết rõ các chất khí, còn màn mù thì không. Tính từ những lượng đo được [@forster2026].
:::

Hai điều đáng nhìn lại lần nữa.

*Ít phân tử mà làm được nhiều.* Từ 1750, methane tăng 1,2 ppm còn CO₂ tăng 147 ppm. Methane đẩy 0,57 W/m² còn CO₂ đẩy 2,37. Vậy mỗi phân tử methane mới làm được bằng khoảng 30 phân tử CO₂ mới. Không phải nó bắt ánh sáng giỏi hơn. Nhưng methane ít đến mức dải của nó còn mở, trong khi phần giữa dải của CO₂ đã đóng. Còn tất cả các CFC cộng lại chưa đến một phân tử trong một tỉ ($10^{9}$) phân tử không khí, mà chúng đẩy 0,30 W/m² [@noaaaggi2026], vì chúng đứng trong cửa sổ.

*Màn mù làm lạnh, và ta không biết rõ là bao nhiêu.* Những giọt và hạt nhỏ từ ống khói hắt ánh sáng Mặt Trời trở lại, và chúng làm mây trắng hơn. Như thế chúng che đi một phần của sự ấm lên. Cú đẩy của chúng là −0,4 hay −1,6 thì khác nhau rất nhiều, và người ta vẫn còn tranh luận về điều này (@sec:ghg-ledger).

Còn Mặt Trời? Ánh sáng của nó cũng đã thay đổi, 0,01 W/m² so với 1750, với khoảng tin cậy từ −0,06 đến 0,08 [@forster2026]. Từ khi có vệ tinh, người ta đo được điều này.

## Nhìn thấy từ mặt đất {#sec:ghg-ground}

Cưỡng bức là con số tính ra. Có *nhìn thấy* nó được không?

Có. Nếu trên đầu bạn có nhiều CO₂ hơn, thì phải có nhiều ánh sáng hồng ngoại hơn từ trời đi xuống, trong dải của CO₂ và không ở chỗ nào khác. Daniel Feldman và các đồng nghiệp đã tìm nó. Từ 2000 đến 2010, hai máy đo đứng đó những ngày đêm trời quang và đo ánh sáng hồng ngoại của bầu trời, từng nhịp một. Một máy đặt trên đồng bằng Oklahoma, máy kia trên bờ biển Alaska. Trong mười một năm ấy, CO₂ tăng 22 ppm. Ở cả hai nơi, ánh sáng mà nó gửi xuống tăng 0,2 W/m² trong mười năm [@feldman2015] (@fig:ghg-at-the-ground).

::: figure fig:ghg-at-the-ground {fig=e2-06-forcing-seen-at-the-ground width=1}
Năm này qua năm khác, CO₂ gửi xuống thêm bao nhiêu ánh sáng hồng ngoại, ở hai trạm đo. Nét đậm có độ dốc đo được, vùng nhạt là độ không đảm bảo của nó, và dải xám là độ lớn của dao động trong một năm. Điểm đầu được đặt bằng 0. Vẽ từ các độ dốc trong bài báo, không phải từ từng phép đo [@feldman2015].
:::

Họ còn nhìn thấy cả các mùa. Mỗi năm, ánh sáng của CO₂ lên xuống 0,1 đến 0,2 W/m², cùng nhịp với chính CO₂. Vậy là trong hơi ấm của bầu trời, ta thấy được những chiếc lá xanh của phương bắc.

Hãy cẩn thận với con số này. Đó là ánh sáng ở *mặt đất* vào những ngày *trời quang*, còn @eq:ghg-log là cho ranh giới với vũ trụ. Hai con số không nhất thiết bằng nhau. Với 22 ppm thêm vào, công thức cho 0,3. Điều phép đo nói lên là cú đẩy có thật, nó lớn lên cùng chất khí, và nó có độ lớn đã tính ra cho hai nơi này.

::: check chk:ghg-log
@fig:ghg-check-log vẽ đồ thị cưỡng bức của CO₂ và ba mũi tên. Mỗi mũi tên là một bước 140 ppm.

1. Mũi tên nào cho cú đẩy lớn nhất?
2. Mỗi mũi tên đẩy bao nhiêu? Hãy dùng @eq:ghg-log.
3. Có người nói: "Thêm một tấn CO₂ nữa thì tác động ít hơn tấn trước, vậy ta không cần lo nữa." Nửa nào của câu này đúng?
:::

::: figure fig:ghg-check-log {fig=e2-06-check-log width=1}
Dùng cho @chk:ghg-log. Đồ thị tính bằng @eq:ghg-log, bắt đầu từ 280 ppm. Ba bước rộng bằng nhau.
:::
