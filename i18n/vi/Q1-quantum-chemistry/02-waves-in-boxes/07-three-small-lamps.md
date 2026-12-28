---
title: Ba ngọn đèn nhỏ
source: content/Q1-quantum-chemistry/02-waves-in-boxes/07-three-small-lamps.md
source_hash: 33a02d16
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập kế hoạch cho bài này trên giấy và bằng một chương trình. Chưa có ai làm nó cho cuốn sách, và mọi điện áp in ở đây đều là số tính ra.

## Câu hỏi

Thuốc nhuộm lấy đi một photon và nâng một electron lên. Một ngọn đèn nhỏ thuộc loại gọi là đèn LED thì làm ngược lại. Bên trong nó, một electron rơi xuống một bậc, và một photon bay ra. Trước đó pin phải nâng electron lên. Vậy điện áp của đèn hẳn phải cho biết photon của nó lớn cỡ nào. Bậc của đèn xanh lam có lớn hơn bậc của đèn đỏ không, và lớn hơn bao nhiêu?

Hãy viết dự đoán trước khi bắt đầu: đèn đỏ cần chừng ______ vôn, đèn xanh lam cần chừng ______ vôn, vì ______.

::: lab lab:box-three-leds (Một photon lớn cỡ nào) {kind=home kit=light,electric adult=true materials="led 3 piece, resistor 5 pieces, battery-1-5-v 2 pieces, multimeter 1 piece"}

Bạn thắp ba ngọn đèn nhỏ, lần lượt từng ngọn, và đọc một điện áp. Hãy dành một giờ cho việc này. Nếu bạn dưới 14 tuổi, phải có một người lớn ở bên cạnh suốt buổi.

::: safety {ghs=none}

Hãy đọc hết khung này trước bước thứ nhất. Bài này không dùng hoá chất nào, nên không có hình cảnh báo. Những mối nguy là ánh sáng ở gần mắt, viên pin nóng, và các thứ nhỏ. Bạn không cần kính bảo hộ, vì ở đây không có gì có thể bắn ra hay văng lên.

- **Chỉ dùng đèn LED nhỏ loại thường,** một đỏ, một lục, một xanh lam, như ở mặt trước của một cái radio. Phần cuối của bài có thêm cái thứ tư, một đèn LED trắng nhỏ cùng loại. Không bao giờ dùng đèn LED tử ngoại, không bao giờ dùng loại công suất lớn, không bao giờ dùng cái tháo từ bóng đèn hay đèn pin, và không bao giờ dùng laser.
- **Không nhìn gần thẳng vào đèn LED.** Mỗi ngọn đèn nằm trên bàn và chĩa vào một tờ giấy trắng. Bạn nhìn ánh sáng trên giấy. Điều này cần nhất với đèn xanh lam.
- **Điện trở có trước.** Trong mạch lúc nào cũng có ít nhất một điện trở 100 ôm. Đèn LED không bao giờ được nối với pin mà thiếu nó.
- **Hai viên pin 1,5 V đặt trong hộp pin, và không dùng nguồn nào khác.** Không dùng pin 9 V, không dùng pin cúc áo, không dùng bộ sạc, và không dùng ổ điện trên tường.
- **Không bao giờ nối cực này của pin thẳng sang cực kia** bằng một sợi dây. Dây và pin sẽ nóng lên. Nếu có thứ gì ấm lên hoặc có mùi, hãy lấy pin ra khỏi hộp.
- **Đồng hồ vạn năng luôn để ở thang vôn.** Hai đầu dây cắm vào hai lỗ đo vôn, và trong bài này bạn không bao giờ vặn sang ampe. Ở thang ampe, đồng hồ giống như một sợi dây trần.
- **Những thứ nhỏ.** Không để trẻ dưới sáu tuổi ở trong phòng. Hãy đếm các thứ trước và sau khi làm: ba đèn LED (bốn, nếu có cái trắng), năm điện trở, hai viên pin. Nếu có người nuốt phải một thứ trong số đó, hãy gọi số cấp cứu ngay.
- **Khi làm xong:** lấy pin ra khỏi hộp. Cất các thứ cho bài thực hành sau, ở nơi trẻ nhỏ không với tới. Không bỏ thứ gì của bài này vào thùng rác: pin cũ và đèn LED cũ phải đem đến nơi thu gom riêng.
- **Nếu có chuyện không ổn:** nếu sau vài phút mắt vẫn còn thấy các đốm, phải đi khám bác sĩ. **Khi khẩn cấp, hãy gọi số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

**Đồ trên bàn.**

- Một đèn LED đỏ, một đèn lục và một đèn xanh lam. Ghi lại bước sóng in trên gói hoặc trên trang của cửa hàng. Loại thường gặp ở gần 630, 525 và 465 nm.
- Cho phần cuối của bài, nếu bạn làm: một đèn LED trắng nhỏ cùng loại.
- Năm điện trở 100 ôm.
- Một hộp pin có hai viên pin 1,5 V, và các sợi dây có kẹp.
- Một đồng hồ vạn năng để ở thang đo điện áp một chiều đến 20 V.
- Giấy trắng, băng dính, bút chì và giấy kẻ ô.

**Mạch điện.** Xem @fig:box-lab-led-circuit.

1. Lúc này chưa lắp pin. Kẹp năm điện trở nối tiếp nhau thành một dãy.
2. Nối một đầu của dãy với dây dương của hộp pin. Nối đầu kia với chân dài của đèn LED đỏ. Nối chân ngắn với dây âm.
3. Dán đèn LED xuống bàn bằng băng dính, sao cho nó chĩa vào tờ giấy trắng.
4. Lắp pin vào hộp. Trên giấy có một đốm đỏ. Nếu vẫn tối, hãy lấy pin ra rồi quay ngược đèn LED lại.

::: figure fig:box-lab-led-circuit {fig=q1-02-lab-led-circuit width=0.97}
Hai viên pin, một đến năm điện trở nối thành dãy, và một đèn LED. Đồng hồ chạm vào hai chân của đèn LED và đo điện áp giữa hai chân ấy.
:::

**Các số đọc.**

5. Giữ hai đầu kim của đồng hồ trên hai chân đèn LED. Đọc điện áp $U_5$ đến 0,01 V.
6. Giữ hai đầu kim ở hai đầu của dãy điện trở. Đọc cả điện áp này.
7. Lấy pin ra. Bỏ bớt một điện trở khỏi dãy. Lắp pin lại và đọc cả hai điện áp.
8. Làm tiếp với ba, hai và một điện trở. Không bao giờ bỏ đến khi không còn cái nào.
9. Làm y như thế với đèn LED lục, rồi với đèn xanh lam.

| Số điện trở | Đỏ: đèn, V | Đỏ: dãy, V | Lục: đèn, V | Lục: dãy, V | Xanh lam: đèn, V | Xanh lam: dãy, V |
| ---: | --- | --- | --- | --- | --- | --- |
| 5 | | | | | | |
| 4 | | | | | | |
| 3 | | | | | | |
| 2 | | | | | | |
| 1 | | | | | | |

:::

## Từ vôn đến photon

**Dòng điện.** Bạn không cần đồng hồ để đo nó. Nó bằng điện áp trên dãy chia cho điện trở của dãy. Với năm điện trở và 1,14 V trên dãy, nó là $1{,}14/500 = 2{,}3$ mA.

**Các đường cong.** Hãy vẽ dòng điện theo điện áp của đèn LED, mỗi ngọn đèn một đường, như trong @fig:box-lab-led-curves. Đường nào cũng dốc. Dòng điện tăng lên mấy lần mà điện áp hầu như không nhúc nhích. Vậy mỗi ngọn đèn có một điện áp của riêng nó. Điện áp ấy là gì?

**Photon.** Electron đi qua điện áp $U$ thì nhận năng lượng $eU$. Tính bằng electronvolt, con số ấy bằng đúng số vôn. Một photon có năng lượng $hc/\lambda$. Với đèn đỏ,
$$ \frac{\const{h}\,\const{c}}{\qty{630}{nm}} = \qty{1.97}{eV}, $$
còn với 525 nm là 2,36 eV và với 465 nm là 2,67 eV.

::: figure fig:box-lab-led-curves {fig=q1-02-lab-led-curves width=0.9}
Điều chúng tôi dự đoán: dòng điện theo điện áp của ba ngọn đèn. Các dấu là năm mạch của bài thực hành, với nguồn 3,0 V. Các đường nét đứt là năng lượng của photon chia cho $e$. Tính từ một mô hình đơn giản, không phải số đo.
:::

Hãy đặt điện áp bạn đọc được ở dòng điện *nhỏ nhất* bên cạnh photon. Mô hình của chúng tôi cho những số này khi có năm điện trở:

| Đèn | Photon, eV | Điện áp, V | Chênh lệch |
| --- | ---: | ---: | ---: |
| đỏ, 630 nm | 1,97 | 1,86 | 0,11 |
| lục, 525 nm | 2,36 | 2,23 | 0,13 |
| xanh lam, 465 nm | 2,67 | 2,51 | 0,16 |

Điện áp hơi *nhỏ hơn* photon. Ngọn đèn có làm ra năng lượng từ hư không chăng? Không. Trong một tinh thể ấm, không phải electron nào cũng xuất phát từ cùng một độ cao. Có một ít electron tình cờ có nhiều năng lượng hơn, và chính chúng vượt được bậc khi điện áp còn thấp. Hơi ấm của căn phòng trả phần còn lại. Cũng vì thế mà ngọn đèn không có một điện áp rõ ràng nào để bắt đầu sáng.

**Một hằng số của thiên nhiên trên giấy kẻ ô.** Hãy vẽ ba điện áp theo tần số của ánh sáng, $c/\lambda$: 476, 571 và 645 THz. Kẻ một đường thẳng qua các điểm. Độ dốc của nó là $h/e$. Từ ba điện áp tính ra của chúng tôi, nó bằng $3{,}85 \times 10^{-15}$ V s, và với điện tích của electron thì $h = 6{,}17 \times 10^{-34}$ J s. Số này thấp hơn 7 %, dù không ai đọc sai. Ba ngọn đèn đã có ba dòng điện khác nhau. Số của bạn sẽ lệch 10 đến 20 %, về phía nào cũng có thể. Chỉ cần sai 0,05 V ở đèn đỏ hoặc đèn xanh lam là nó đã xê dịch 7 đến 8 %.

Vậy bài này không đo tốt hằng số Planck. Nó trả lời một câu hỏi về độ lớn. Photon của đèn xanh lam có gần 3 eV, còn photon của đèn đỏ có 2. Các bậc trong những thuốc nhuộm của ta cũng lớn cỡ ấy.

## Không thành công?

Đây là những nguyên nhân mà chúng tôi nghĩ tới, vì chưa có bạn đọc nào gửi kết quả.

- **Không đèn nào sáng.** Đèn LED bị lắp ngược, hoặc có cái kẹp chưa kẹp vào đâu. Hãy lấy pin ra trước khi sửa bất cứ thứ gì.
- **Đèn xanh lam vẫn tối khi có năm điện trở.** Hãy nhìn trong phòng ít sáng. Nếu hai viên pin cộng lại cho dưới 2,8 V thì chúng đã cũ.
- **Đèn lục cần gần bằng đèn xanh lam.** Chuyện ấy có thể xảy ra. Tinh thể của nhiều đèn lục được làm giống như của đèn xanh lam, và nó cần nhiều hơn photon của nó cho biết. Cứ ghi lại đúng như bạn đọc.
- **Điện áp của bạn cao hơn photon.** Một phần điện áp mất ở các chỗ tiếp xúc và trong tinh thể. Dòng điện càng lớn thì mất càng nhiều. Hãy dùng số đọc khi có năm điện trở.

## Đổi một thứ

- Từ các đường cong của bạn, hãy đọc cả ba ngọn đèn ở *cùng* một dòng điện 2 mA. Độ dốc có tốt hơn không?
- Để đèn LED đỏ cùng mạch của nó mười phút ở một chỗ lạnh và khô. Hãy ở bên cạnh nó, và sau đó lấy pin ra. Điện áp của nó tăng hay giảm? Trước hết hãy hỏi hơi ấm đã trả phần nào.
- Hãy dùng một đèn LED trắng nhỏ cùng loại, không bao giờ dùng cái tháo từ bóng đèn hay đèn pin. Nó cần có điện trở, và chiếu lên tờ giấy trắng, giống như đèn xanh lam. Điện áp của nó bằng điện áp của một đèn xanh lam. Điều này cho bạn biết gì về cách nó làm ra ánh sáng trắng?
