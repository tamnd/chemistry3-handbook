---
title: Bảy điện trở
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/06-seven-resistors.md
source_hash: 9dff35e4
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập bài thực hành này trên giấy và bằng một chương trình. Chưa có ai làm nó, và mọi số chỉ in ở đây đều là mô phỏng.

## Câu hỏi

Một lá kẽm và một lá đồng đứng trong giấm. Bạn cho dòng điện tăng qua bảy nấc, từ khoảng 0,1 đến khoảng 1,5 mA. Điện áp giảm như thế nào? Theo một đường thẳng, như sau một điện trở? Theo logarit, như ở một điện cực xa lúc nghỉ? Hay pha cả hai, và khi đó mỗi thứ bao nhiêu?

Hãy viết dự đoán trước khi bắt đầu: từ nấc đầu đến nấc cuối, dòng điện tăng ______ lần. Điện áp giảm ______ lần, vì ______.

::: lab lab:btv-seven-resistors (Bảy điện trở) {kind=home kit=kitchen,measuring,electric,pharmacy adult=true materials="vinegar 200 mL 5 %, zinc-strip 1 piece, copper-strip 1 piece, resistor 5 pieces, measuring-jug 1 piece, gloves 4 pieces, safety-glasses 2 pieces, multimeter 1 piece"}

Bạn đọc một điện áp mười bốn lần. Cả bài mất khoảng một giờ, và hai lá kim loại ở trong giấm khoảng nửa thời gian đó. Hãy đọc hết khung an toàn trước khi chạm vào chúng.

::: safety {ghs=none}

Một người lớn ở lại bên bàn từ bước đầu tiên đến bước cuối cùng. Giấm ăn không cần hình đồ cảnh báo nào.

- **Không có pin mua sẵn, bộ sạc hay ổ điện nào ở gần cốc.** Nguồn điện duy nhất là hai lá kim loại. Một dòng điện bị đẩy qua nước muối sẽ sinh ra chlorine, một khí độc.
- **Kẽm trong giấm sinh ra một chút hydrogen.** Hydrogen cháy được. Vì vậy cốc để hở, cửa sổ mở, và không ai đậy cốc, gom khí hay châm lửa vào khí. Trong phòng không có lửa.
- **Giấm không bao giờ gặp chất tẩy rửa.** Bồn rửa và cốc không được dính thuốc tẩy.
- **Mép của các lá kim loại sắc.** Người lớn cắt chúng và dán băng dính lên mép ở đầu trên.
- **Mặc và đeo:** mọi người ngồi ở bàn, kể cả người lớn, đeo kính bảo hộ suốt buổi, và đeo găng tay khi làm việc với các lá kim loại và giấm.
- **Chỉ dùng giấm ăn 5 phần trăm hoặc loãng hơn.** Không cho acid mạnh hơn và không cho muối vào cốc.
- **Đồng hồ luôn để ở vôn của dòng một chiều.** Trong bài này, không bao giờ vặn sang ampe hay ôm. Nắp ngăn pin của đồng hồ luôn đóng.
- **Sau buổi làm, trong giấm có kim loại.** Không ai nếm nó. Cốc không được đem dùng lại trong bếp.
- **Trong phòng không có trẻ dưới sáu tuổi và không có con vật nào.** Điện trở và các kẹp nhỏ đến mức nuốt được. Hãy đếm chúng trước và sau buổi làm. Nếu có người nuốt phải một cái, gọi bác sĩ ngay, và đừng làm người đó nôn.
- **Khi đổ ra ngoài:** lau bằng khăn ướt.
- **Bị đứt tay:** rửa bằng nước sạch và băng lại.
- **Vào mắt:** rửa ngay dưới vòi nước chảy, ít nhất 15 đến 20 phút, và tháo kính áp tròng. Trong lúc đó, một người khác gọi trung tâm chống độc [@poisoncontrol2026].
- **Nuốt phải:** súc miệng và gọi trung tâm chống độc ngay.
- **Đổ bỏ:** đổ giấm vào bồn rửa với nhiều nước ngay trong ngày. Không bao giờ tưới nó vào cây hay đổ xuống ao. Rửa và lau khô các lá kim loại rồi cất đi cho bài thực hành sau. Rửa tay.
- **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

**Trên bàn.** @fig:btv-lab-seven-resistors cho thấy tất cả.

- Một cái cốc rộng mà bạn sẽ không dùng cho đồ ăn nữa, và 200 mL giấm ăn.
- Một lá kẽm và một lá đồng, rộng khoảng 1 cm và dài 8 cm.
- Năm điện trở 1000 ôm, một đồng hồ vạn năng với hai dây của nó, và bốn sợi dây có kẹp.
- Hai cái kẹp gỗ, một đồng hồ có kim giây, bút và giấy.
- Kính bảo hộ và găng tay cho mỗi người, và một miếng bọt biển ướt có mặt nhám.

::: figure fig:btv-lab-seven-resistors {fig=p7-07-lab-seven-resistors width=1}
Hai lá kim loại đứng cách nhau 3 cm và không chạm nhau. Nhóm điện trở nối chúng lại. Đồng hồ nằm song song với nhóm và cho biết điện áp của nó. Hai cái kẹp gỗ không được vẽ.
:::

**Trước khi có dòng điện.**

1. Đeo kính và găng tay. Mở cửa sổ. Chà hai lá kim loại bằng mặt nhám ướt của miếng bọt biển rồi rửa sạch.
2. Rót giấm vào cốc. Treo hai lá vào giấm ở hai phía đối diện, cách nhau 3 cm, ngập khoảng 5 cm, và giữ mỗi lá bằng một kẹp gỗ.
3. Đặt đồng hồ ở vôn của dòng một chiều, thang 2 V. Nối hai dây của nó vào hai lá. Sau hai phút, đọc điện áp khi chưa có điện trở và ghi lại, đó là $U_0$.

**Bảy nhóm, đi xuống rồi đi lên.**

4. Nối cả năm điện trở thành một hàng, như ở hàng đầu của @fig:btv-how-to-join-five. Đó là 5000 ôm. Kẹp hàng này vào giữa hai lá. Chờ *một phút* rồi đọc $U$.
5. Tháo hàng ra. Dựng nhóm tiếp theo: 3000, 2000, 1000, 500, 333 và 200 ôm. Kẹp vào, chờ một phút, và lần nào cũng đọc $U$. Cố dùng cùng một khoảng thời gian cho mỗi lần đổi.
6. Bây giờ đi ngược lại: 333, 500, 1000, 2000, 3000 và 5000 ôm, vẫn chờ mỗi nhóm một phút. Nhóm 200 ôm chỉ có một số đọc.
7. Tháo các điện trở và lấy cả hai lá ra khỏi giấm. Đếm các điện trở.

::: figure fig:btv-how-to-join-five {fig=p7-07-how-to-join-five width=1}
Bảy điện trở khác nhau từ năm chiếc 1000 ôm. Nối thành hàng thì chúng cộng lại. Nối cạnh nhau thì dòng điện có thêm lối: hai chiếc cạnh nhau có điện trở một nửa, ba chiếc một phần ba, năm chiếc một phần năm.
:::

| nhóm, ôm | 5000 | 3000 | 2000 | 1000 | 500 | 333 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $U$ khi đi xuống, mV | | | | | | | |
| $U$ khi đi lên, mV | | | | | | | |
| $U$ trung bình, mV | | | | | | | |
| $I = U/R$, mA | | | | | | | |

:::

## Bạn thấy gì, các hạt làm gì, kí hiệu nói gì

**Bạn thấy:** một con số giảm khi bạn thêm lối cho dòng điện, và những bọt khí nhỏ trên kẽm, có thể cả trên đồng. Một giờ với 0,5 mA làm tan 0,6 mg kẽm. Chừng ấy còn ít hơn phần mà giấm lấy đi khi không có dòng điện nào, nên đừng tìm một cái lỗ.

**Các hạt:** ở kẽm, các nguyên tử rời đi dưới dạng $\ce{Zn^2+}$, còn electron của chúng đi lối qua các điện trở. Ở đồng, chúng gặp $\ce{H+}$ và oxygen tan trong giấm. Trong giấm, các ion đi bộ.

**Kí hiệu:** đồng hồ đọc phần còn lại của điện áp lúc nghỉ,
$$ U = U_0 - |\eta_\text{kẽm}| - |\eta_\text{đồng}| - R_\ell I. $$ {#eq:btv-lab-cell}
$R_\ell$ là điện trở của phần giấm giữa hai lá. Chúng tôi nghĩ đồng sẽ là phía chậm, vì cái thang đặt hydrogen trên những kim loại thường gặp ở thấp (@sec:btv-ladder). $|\eta|$ của nó phải đi theo logarit của dòng điện. Phần của giấm thì đi theo chính dòng điện.

**$R_\ell$ lớn bao nhiêu?** Các ion cho bạn biết. Giấm 5 phần trăm có 0,83 mol/L acetic acid, nhưng trong khoảng 220 phân tử mới có một phân tử đã cho $\ce{H+}$ đi. Vậy có 3,8 mmol/L $\ce{H+}$ và bấy nhiêu ion acetate. Những viên gạch của Chương 1 (@law:mob-independent-ions) cho 0,15 S/m, bằng một phần ba mươi của nước biển. Hai mặt 5 cm² cách nhau 3 cm khi đó sẽ có 400 ôm ở giữa. Các ion còn đi cả lối vòng, qua các mép và từ mặt sau của hai lá. Trong một cái cốc không có thành, điều đó sẽ đưa điện trở xuống khoảng 105 ôm. Cốc của bạn nằm giữa hai số ấy, và chúng tôi lấy 150 ôm.

Vì thế năm điện trở có 1000 ôm chứ không phải 100. Với 100 ôm mỗi chiếc, các dòng điện sẽ lớn gấp hai đến bảy lần. Trong cả mức giảm 365 mV, giấm sẽ lấy khoảng 300 mV. Logarit sẽ bị che mất.

## Phân tích

1. Tính các dòng điện. Vẽ $U$ theo $I$, như bên trái @fig:btv-lab-two-axes. Đó có phải là một đường thẳng không? Khi dòng điện bằng 0, nó chỉ về đâu, và $U_0$ là bao nhiêu?
2. Vẽ $U$ theo $\lg I$, như bên phải. Đường này có thẳng không?
3. Nếu cả hai đều không thẳng, dùng mẹo của @sec:btv-what-spoils. Tạm bỏ nhóm 333 ôm ra, vì nó nằm sát các nhóm bên cạnh. Với mỗi bước trong năm bước còn lại, tính độ dốc $s = -\Delta U/\Delta\lg I$ và trung bình của hai dòng điện. Vẽ $s$ theo dòng điện trung bình này (@fig:btv-lab-read-the-slope).
4. Đặt một cây thước qua năm điểm. Ở dòng điện 0, nó cho thấy $b$. Mức tăng của nó cho mỗi ampe, chia cho 2,303, là $R_\ell$ @eq:btv-local-slope.
5. Bây giờ dùng nhóm 333 ôm làm phép thử. Bắt đầu từ số đọc ở 500 ôm và dùng hai con số của bạn để tính xem $U$ ở 333 ôm phải là bao nhiêu. So sánh.

::: figure fig:btv-lab-two-axes {fig=p7-07-lab-two-axes width=1}
Dự báo cho bảy nhóm. Nó được tính từ những số tự nghĩ ra: 0,90 V ở 1 µA, 120 mV cho một hệ số mười, và 150 ôm trong giấm. Bên trái: một trục thường. Bên phải: một trục có các luỹ thừa của mười, với đường mà các điện cực sẽ cho nếu không có phần của giấm.
:::

Nếu các bề mặt giống những bề mặt tự nghĩ ra, chúng tôi chờ các dòng điện từ 0,13 đến 1,5 mA. Hai lá của bạn sẽ có những con số khác. Cái phải giống là *hình dạng*: bên trái là một đường cong lúc đầu dốc rồi thoải dần, bên phải là một đường cong lúc đầu thoải rồi dốc dần. Mỗi hình chỉ cho bạn biết một nửa.

Bạn đã đến đích khi bằng chính các con số của mình, bạn nói được phần nào của mức giảm từ 5000 đến 200 ôm thuộc về các bề mặt và phần nào thuộc về giấm.

## Không có lá kim loại? Đây là số đọc cho bạn

Một chương trình đã làm ra các con số này. Chúng là mô phỏng, với các số của dự báo và một độ phân tán 1,5 mV, và chưa ai đọc chúng trên một đồng hồ thật.

| nhóm, ôm | 5000 | 3000 | 2000 | 1000 | 500 | 333 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $U$ khi đi xuống, mV | 629 | 595 | 563 | 500 | 421 | 368 | 298 |
| $U$ khi đi lên, mV | 627 | 593 | 561 | 498 | 419 | 363 | |
| $U$ trung bình, mV | 628 | 594 | 562 | 499 | 420 | 365,5 | 298 |
| $I$, mA | 0,126 | 0,198 | 0,281 | 0,499 | 0,840 | 1,10 | 1,49 |

::: figure fig:btv-lab-read-the-slope {fig=p7-07-lab-read-the-slope width=1}
Độ dốc của mỗi bước theo dòng điện trung bình, cho các số đọc mô phỏng. Đường thẳng gặp trục ở 131 mV và cứ mỗi miliampe lại tăng 313 mV, từ đó có 136 ôm. Chương trình làm ra các số đọc đã dùng 120 mV và 150 ôm.
:::

Đường thẳng cho $b = 131$ mV và $R_\ell = 136$ ôm. Các số thật đưa vào là 120 và 150. Vậy một độ phân tán một hay hai milivôn đã dời kết quả đi gần một phần mười. Hai sai số đi với nhau: một đường bắt đầu quá cao thì tăng quá chậm.

*Phép thử.* Từ 420 mV ở 500 ôm, ta đi đến 1,10 mA. Các bề mặt lấy thêm $131 \times \lg(1{,}10/0{,}840) = 15$ mV, và giấm lấy thêm $136 \times 0{,}26 = 35$ mV. Ta chờ 370 mV và đọc được 365,5.

*Ai lấy số vôn?* Từ 5000 đến 200 ôm, điện áp giảm 330 mV. Với các số thật đưa vào, giấm lấy $150 \times 1{,}36 = 204$ mV trong đó, và các bề mặt lấy $120 \times \lg 11{,}8 = 129$ mV. Trong khoảng này, phần của giấm lớn hơn. Nhưng ở nhóm đầu tiên thì các bề mặt đã lấy phần của chúng rồi: $120 \times \lg 126 = 252$ mV kể từ 1 µA. Một logarit lấy gần hết giá của nó ngay lúc đầu.

## Không thành công?

Đây là những nguyên nhân mà chúng tôi đoán trước, vì chưa có bạn đọc nào gửi kết quả về.

- **$U$ gần 0.** Hai lá chạm nhau, hoặc một cái kẹp chìm trong giấm.
- **$U$ cứ giảm mãi, không chịu đứng yên.** Đồng dùng hết oxygen tan ở gần bề mặt của nó, và hydrogen phải làm thay. Hãy giữ đúng một phút cho mỗi số đọc, đừng chờ đến cùng.
- **Giữa hai nhóm đầu, $U$ giảm nhiều hơn hẳn so với dự báo.** Đây cũng có thể là oxygen. Nó nhận electron dễ hơn $\ce{H+}$, nên nó đi trước. Nhưng giấm chứa ít oxygen. Chúng tôi ước lượng nó nuôi được vài phần mười miliampe (xem phần ghi chú). Trên mức đó, hydrogen phải gánh phần còn lại. Dự báo của chúng tôi chỉ có một phản ứng chậm, nên nó không biết bậc này. Nếu bạn thấy một bậc như thế, chỉ dùng các nhóm ở dưới nó để kẻ đường thẳng, và ghi lại bậc ấy ở đâu.
- **Chiều đi lên thấp hơn chiều đi xuống hơn 20 mV.** Các bề mặt đã thay đổi. Hãy đưa ra cả hai bảng, đừng lấy trung bình.
- **333 ôm cho điện áp thấp hơn 200 ôm.** Có một cái kẹp không giữ chắc. Hãy lấy ngón tay đếm các lối của dòng điện.
- **Các độ dốc nhảy lên nhảy xuống.** Một số đọc của chiều đi xuống được lấy sau mười giây, còn số bên cạnh nó sau hai phút. Hãy làm lại cả hai chiều với một cái đồng hồ.

## Thay đổi một điều

- Dời hai lá từ cách nhau 3 cm ra 6 cm. Con số nào trong hai con số phải đổi, con số nào không?
- Nhấc hai lá lên đến khi chúng chỉ còn ngập một nửa. Bạn dự đoán gì về $b$, và gì về $R_\ell$?
- Đổi lá đồng lấy một lá thứ hai chưa được chà. So $U$ ở 5000 ôm. Bạn đang so hai dòng trao đổi, dù bạn không gọi ra được con số của chúng.
