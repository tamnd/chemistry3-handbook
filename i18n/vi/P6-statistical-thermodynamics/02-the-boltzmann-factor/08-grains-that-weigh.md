---
title: Những hạt có trọng lượng
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/08-grains-that-weigh.md
source_hash: f617cb4a
translator: agent:vi-2026-12
reviewed_by: ""
---

Thừa số có đúng cho một vật mà bạn nhìn thấy được không? Ít lâu trước năm 1910, Jean Perrin đã đếm các hạt của một thứ nhựa cây màu vàng ở trong nước. Các hạt không chìm hết xuống đáy, mà cũng không trải đều. P1 đã dùng các con số của ông để đếm số phân tử trong một mol (@sec:perrin-counts). Bây giờ bạn dùng chúng vào việc khác. Bạn hỏi *thừa số* có đúng không.

Một hạt ở độ cao $y$ có năng lượng $mgy$, trong đó $m$ là khối lượng của hạt trừ đi khối lượng nước mà hạt chiếm chỗ. Kho ở đây là nước. Vậy theo @eq:bol-ratio, cứ lên cao thêm một bậc thì số hạt phải giảm đi cùng một tỉ lệ:
$$ \frac{n(y)}{n(0)} = \mathrm{e}^{-mgy/(kT)}. $$

Đây là @eq:ato-perrin-column, chỉ đổi một chữ cái. Ở P1, đó là một định luật vật lí mà ta nhận lấy để dùng. Ở đây, đó là một phép đếm số cách.

::: lab lab:bol-grains-that-weigh (Hai cỡ hạt) {kind=data data=P1/perrin-1909}

Tất cả công việc là làm với các con số. Perrin đã đếm hai lần như thế, với các hạt của cùng một thứ nhựa. Loạt thứ nhất có các hạt lớn hơn, bán kính 0,212 µm [@perrin1913, p. 147]. Loạt thứ hai có các hạt nhỏ hơn, bán kính 0,14 µm [@perrin1910]. Các con số là số tương đối. Con số lớn nhất hoặc nhỏ nhất của mỗi loạt được đặt là 100.

| Hạt lớn hơn, độ cao tính bằng µm | 5 | 35 | 65 | 95 | |
| ------------------------------ | -----: | -----: | -----: | -----: | -----: |
| Số hạt | 100 | 47 | 22,6 | 12 | |

| Hạt nhỏ hơn, độ cao tính bằng µm | 5 | 30 | 55 | 80 | 105 |
| ------------------------------ | -----: | -----: | -----: | -----: | -----: |
| Số hạt | 200 | 170 | 146 | 116 | 100 |

Một xentimét khối nhựa này nặng hơn một xentimét khối nước 0,2067 g. Con số ấy được đo cho các hạt lớn hơn. Hãy dùng nó cho cả hai, vì chúng cùng là một thứ nhựa. Bài báo ghi 20 °C cho các hạt lớn hơn [@perrin1910], và không in nhiệt độ nào cho các hạt nhỏ hơn. Hãy lấy 20 °C cho cả hai, như ở P1.

1. *Các bậc bằng nhau, một tỉ lệ.* Với mỗi loạt, hãy chia mỗi con số cho con số đứng trước nó. Lần nào bạn cũng được cùng một tỉ lệ chứ?
2. *Tỉ lệ cho mỗi micrômét.* Từ con số đầu và con số cuối, hãy tìm $a$ trong $n = n_0\,\mathrm{e}^{-ay}$ cho cả hai loạt.
3. *Cái giá đi theo khối lượng.* Mỗi hạt là một quả cầu, nên khối lượng của nó tỉ lệ với lập phương của bán kính. Bạn dự đoán thương của hai $a$ là bao nhiêu? Bạn tìm được bao nhiêu?
4. *Bây giờ với $k$ của ngày nay.* Hãy tính $mg/(kT)$ cho cả hai cỡ hạt. So sánh với hai $a$ của bạn.
5. *Tìm thủ phạm.* Ở bước 4 có điều gì đó sai, trong cả hai loạt. Hãy nghĩ đến bốn thứ đã đưa vào: bán kính, hiệu của các khối lượng riêng, nhiệt độ, việc đếm. Thứ nào trong số đó làm hỏng được cả hai loạt theo gần cùng một thừa số, mà vẫn để bước 3 tốt như thế?

:::

Hãy làm xong phần của mình trước đã. @fig:bol-perrin-ratio có các điểm.

::: figure fig:bol-perrin-ratio {fig=p6-02-perrin-ratio width=1}
Logarit của số hạt theo độ cao, cho hai cỡ hạt. Điểm: các con số Perrin đếm được [@perrin1910; @perrin1913]. Đường liền: nối điểm đầu với điểm cuối. Đường đứt: thừa số Boltzmann với hằng số của ngày nay, ở 20 °C. Phép tính của chúng tôi.
:::

::: example ex:bol-grains (Các hạt lớn hơn)
Ba tỉ lệ là 0,47; 0,48 và 0,53. Tỉ lệ thứ ba dựa trên ít hạt nhất. Ông đếm tất cả 13 000 hạt, nên sai số ngẫu nhiên của tỉ lệ này chừng 0,02. Nó hơi cao nhưng không vô lí. Từ 100 xuống 12 qua 90 µm, độ giảm là
$$ \frac{\ln(100/12)}{90} = \qty{0.0236}{} $$
cho mỗi micrômét. Bây giờ tính từ chính hạt nhựa. Thể tích của nó là $3{,}99\times10^{-20}$ m³. Với hiệu của các khối lượng riêng là 206,7 kg/m³, khối lượng cần tính là $m = \qty{8.25e-18}{kg}$. Một bậc 30 µm lấy của kho
$$ m \times \qty{9.81}{m/s^2} \times \qty{3.0e-5}{m} = \qty{2.43e-21}{J}. $$
Đó là 0,60 $kT$, và
$$ \mathrm{e}^{-\qty{0.60}{}} = \qty{0.549}{}. $$
Thừa số nói 0,55 cho mỗi bậc, còn ông tìm được chừng 0,49.
:::

**Một tỉ lệ.** Các hạt nhỏ hơn cho 0,85; 0,86; 0,79 và 0,86. Trong giới hạn mà những phép đếm như thế làm được, cả hai loạt đều có một tỉ lệ cho các bậc bằng nhau. Đó là hình dạng của định luật, và nó đúng.

**Khối lượng.** Với các hạt nhỏ hơn, độ giảm là 0,00693 cho mỗi micrômét. Thương là $0{,}00693/0{,}0236 = 0{,}294$. Lập phương của các bán kính cho $(0{,}14/0{,}212)^3 = 0{,}288$. Hai con số khớp nhau đến 2 %. Bán kính "0,14" cũng có thể là 0,139 hay 0,141, nên ta không đòi hơn được. Hạt có một phần ba khối lượng thì có một phần ba cái giá.

**Hằng số.** Với $k$ của ngày nay, ta được 0,0200 cho các hạt lớn hơn và 0,0058 cho các hạt nhỏ hơn. Cả hai độ giảm đo được đều dốc hơn, 18 % và 20 %. Trong một bảng thời Perrin, điều này làm số phân tử lớn lên 18 % so với giá trị đúng.

**Thủ phạm.** Sai số khi đếm sẽ đẩy hai loạt về hai phía khác nhau. Nhiệt độ thì phải thấp hơn 45 hoặc 50 độ, mà khi ấy nước đã thành đá. Một hiệu khối lượng riêng lớn hơn thì giải thích được, cho cả hai loạt cùng lúc: 0,244 g cho mỗi xentimét khối, chứ không phải 0,207. Với bản thân nhựa cây, đó chỉ là một sai số 3 %. Bán kính nhỏ đi chừng 6 % ở cả hai loạt cũng giải thích được. Các số liệu không nói được là cái nào trong hai cái. Nhưng chúng nói rằng *định luật* thì đúng, còn một *số liệu đưa vào* thì sai. Điều đó đáng giá hơn một con số đẹp duy nhất.

## Dùng nó như một nhiệt kế {#sec:bol-lab-thermometer}

Một người tin vào mọi số liệu đưa vào, và dùng các hạt làm nhiệt kế, thì sẽ nói gì? Theo @eq:bol-read-t, các hạt lớn hơn cho 249 K và các hạt nhỏ hơn cho 244 K. Nước lỏng ở $-24$ °C, hai lần liền, và khớp nhau rất đẹp. Hai nhiệt kế có cùng một lỗi thì khớp nhau. Hãy nhớ điều này khi hai phương pháp trong một bài báo ủng hộ nhau, và hãy tìm xem chúng có chung điều gì.
