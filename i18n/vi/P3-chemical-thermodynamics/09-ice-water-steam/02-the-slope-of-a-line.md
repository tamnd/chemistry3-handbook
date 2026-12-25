---
title: Độ dốc của một đường
source: content/P3-chemical-thermodynamics/09-ice-water-steam/02-the-slope-of-a-line.md
source_hash: 05ad9963
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1849, James Thomson nói ra một điều chưa ai từng thấy. Nước đá bị ép phải tan ở dưới 0 °C, ông nói thế, và ông rút điều đó ra từ lí thuyết động cơ của Carnot [@clausius1867, page 79]. Em trai ông là William, sau này là huân tước Kelvin, đem ra thử. Ở 8,1 atm, nước đá tan tại −0,059 °C, và ở 16,8 atm tại −0,129 °C [@findlay1904, pages 25 and 26].

Ngay bây giờ, bạn sẽ đoán trước được cả hai con số, chỉ bằng hai tính chất của nước đá: một nhiệt và một thể tích.

## Đi dọc theo đường biên {#sec:ice-clapeyron}

Hãy đứng trên đường giữa hai pha. Ở đó $\mu_\alpha = \mu_\beta$. Bước một bước nhỏ $\mathrm{d}T$ sang phải. Phải đi lên bao nhiêu thì bạn lại ở trên đường?

::: derivation der:ice-clapeyron (Phương trình Clapeyron)
*Bước 1. Cả hai đầu của bước đi đều ở trên đường.* Ở đầu này $\mu_\alpha = \mu_\beta$. Ở đầu kia $\mu_\alpha + \mathrm{d}\mu_\alpha = \mu_\beta + \mathrm{d}\mu_\beta$. Lấy phương trình sau trừ phương trình trước:
$$ \mathrm{d}\mu_\alpha = \mathrm{d}\mu_\beta. $$

*Bước 2. Mỗi vế có hai độ dốc của nó.* Với một mol chất tinh khiết, $\mathrm{d}\mu = -S_\mathrm{m}\,\mathrm{d}T + V_\mathrm{m}\,\mathrm{d}p$. Đây là phương trình của $G$ ở Chương 6, viết cho một mol. Vậy
$$ -S_\alpha\,\mathrm{d}T + V_\alpha\,\mathrm{d}p = -S_\beta\,\mathrm{d}T + V_\beta\,\mathrm{d}p. $$

*Bước 3. Sắp xếp lại.* Mọi số hạng có $\mathrm{d}p$ sang trái, mọi số hạng có $\mathrm{d}T$ sang phải:
$$ (V_\beta - V_\alpha)\,\mathrm{d}p = (S_\beta - S_\alpha)\,\mathrm{d}T. $$
Với $\Delta S = S_\beta - S_\alpha$ và $\Delta V = V_\beta - V_\alpha$ cho một mol, độ dốc của đường là
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\Delta S}{\Delta V}. $$ {#eq:ice-clapeyron-s}

*Bước 4. Entropy khó đo, nhiệt thì dễ.* Trên đường, hai pha có cùng $G_\mathrm{m} = H_\mathrm{m} - TS_\mathrm{m}$. Vậy $\Delta H - T\,\Delta S = 0$, và $\Delta S = \Delta H/T$. Từ đó
$$ \boxed{\frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\Delta H}{T\,\Delta V}} $$ {#eq:ice-clapeyron}

*Nhưng khoan.* Ở bước 3, ta chỉ được chia cho $\Delta V$ nếu nó khác không. Nếu hai pha có cùng thể tích thì áp suất không hề làm chỗ cắt nhau của chúng dời đi, và đường sẽ đứng thẳng.

*Ba phép thử.* Đơn vị: J/mol chia cho K và cho m³/mol là J/m³ cho mỗi kelvin, mà J/m³ là Pa. Tên gọi: nếu đổi chỗ $\alpha$ và $\beta$ thì cả $\Delta H$ lẫn $\Delta V$ đều đổi dấu, và độ dốc giữ nguyên. Nước đá của Thomson: bạn sẽ thấy ngay sau đây.
:::

::: lean der:ice-clapeyron
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:ice-clapeyron-s và @eq:ice-clapeyron cho hai pha bất kì có thể tích khác nhau. Có ba điều được đưa vào. Hai thế hoá học là $H_\mathrm{m} - TS_\mathrm{m}$ và có các độ dốc $-S_\mathrm{m}$ và $V_\mathrm{m}$, chúng bằng nhau trên cả đoạn đường ranh giới ở gần điểm đang xét, và đường ranh giới có một độ dốc tại đó. Với nước đá và nước, độ dốc là bao nhiêu thì phải dựa vào các con số đo được.
:::

Đây là **phương trình Clapeyron**. Hãy để ý những gì không có trong đó. Không có định luật chất khí, không có phân tử, và không nói gì về loại pha. Nó đúng cho nước đá và nước lỏng, cho nước lỏng và hơi nước, cho than chì và kim cương. Nó đúng một cách chính xác.

Bây giờ đến nước đá. Sự tan cần $\Delta H = 6010$ J/mol. Thể tích của một mol đi từ 19,65 xuống 18,02 cm³, nên $\Delta V = -1{,}634$ cm³/mol. Độ dốc là
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\qty{6010}{J/mol}}{\qty{273.15}{K} \times (\qty{-1.634e-6}{m^3/mol})} = \qty{-13.5}{MPa/K}. $$ {#eq:ice-minus-13}

Phải có 13,5 MPa, hay 133 atm, mới hạ được nhiệt độ nóng chảy có một kelvin. Nói ngược lại, 1 atm hạ nó 0,0075 K. Với 8,1 atm thì được 0,061 K, với 16,8 atm thì được 0,126 K. William Thomson đọc được 0,059 và 0,129. Công thức quốc tế ngày nay cho đường nóng chảy bắt đầu bằng độ dốc −13,46 MPa/K [@iapwsmelting2011]. @fig:ice-slope-moves đặt đường biên này cạnh ba đường khác.

::: figure fig:ice-slope-moves {fig=p3-09-line-slope width=1 interactive=p3-line-slope}
Bốn đường biên và độ dốc của chúng. Dấu của $\Delta V$ quyết định đường nghiêng sang phải hay sang trái. $\Delta V$ nhỏ làm đường dốc đứng. Trong hình động, bạn chọn $\Delta S$ và $\Delta V$ rồi xem đường xoay đi.
:::

## Nghiêng về phía nào? {#sec:ice-which-way}

$\Delta H$ của sự nóng chảy là dương. Vậy dấu của độ dốc là dấu của $\Delta V$. Phần lớn các chất chiếm nhiều chỗ hơn khi nóng chảy. Đường của chúng nghiêng sang phải, và áp suất làm *tăng* nhiệt độ nóng chảy. Đó là đáp án cho câu hỏi ở đầu chương. Áp suất giúp nước đá tan, còn với sáp thì nó giữ cho sáp rắn.

Nước đá là kẻ khác thường, và bạn thấy được vì sao. Trong nước đá, mỗi phân tử nước giữ bốn phân tử khác ở những góc cố định, và tấm lưới do chúng tạo ra có những lỗ rộng (@fig:ice-roomy). Khi nước đá tan, tấm lưới mất trật tự, và một số phân tử nằm vào chỗ trước kia là lỗ. Vì thế nước lỏng có thể tích nhỏ hơn.

::: figure fig:ice-roomy {fig=p3-09-ice-is-roomy width=0.9}
Tấm lưới của nước đá, nhìn dọc theo các ống rỗng. Mỗi nguyên tử oxygen có bốn láng giềng. Bạn thấy ba. Nguyên tử thứ tư đứng ngay trước hoặc ngay sau nó. Các lỗ chạy suốt cả tinh thể. Ở dạng lỏng, chừng ấy phân tử chiếm ít hơn 8 phần trăm chỗ.
:::

@fig:ice-lean có chín sự biến đổi lấy từ sách của Findlay, và bảy trong số đó nghiêng sang phải. Một atmôtphe làm nhiệt độ nóng chảy của một chất rắn hữu cơ dời khoảng 0,03 K tính trung bình, còn của long não thì 0,13 K. Ở đây, nước đá là đường nóng chảy duy nhất nghiêng sang trái. Nhưng hãy nhìn ammonium nitrate. Ở gần 86 °C, nó chuyển từ một dạng *rắn* sang một dạng rắn khác, và đường này cũng nghiêng sang trái [@findlay1904, pages 26 to 68].

::: figure fig:ice-lean {fig=p3-09-most-lines-lean-right width=1}
1 atm làm nhiệt độ của một sự biến đổi dời đi bao xa, trong chín trường hợp. Sang phải: áp suất giữ pha đầu lại. Sang trái: áp suất giúp cho sự biến đổi. Dữ liệu: [@findlay1904].
:::

## Một chiếc giày trượt và một dòng sông băng {#sec:ice-skate}

Một câu chuyện cũ kể rằng giày trượt lướt được vì sức nặng của nó làm tan lớp băng ở dưới. Có đúng không?

::: example ex:ice-skate (Sức nặng của người trượt có làm tan băng không?)
*Bên trong ranh giới:* phần băng ở dưới lưỡi giày. *Đi qua ranh giới:* sức đẩy của lưỡi giày, và nhiệt từ xung quanh.

Một người trượt nặng 75 kg đứng trên một lưỡi giày. Khoảng 8,0 cm² của lưỡi chạm vào băng.

- *Áp suất.* Trọng lượng là $75 \times 9{,}81 = 736$ N, nên $p = 736/(8{,}0 \times 10^{-4}) = 9{,}2 \times 10^5$ Pa, hay 0,92 MPa.
- *Độ dời.* Với độ dốc của @eq:ice-minus-13, nhiệt độ nóng chảy giảm $0{,}92/13{,}5 = 0{,}068$ K.
- *Băng thì cần bao nhiêu?* Giả sử băng của sân trượt ở −5 °C. Đường nóng chảy đến −5 °C tại 60 MPa [@iapwsmelting2011]. Đó là sức nặng của 65 người như thế trên một lưỡi giày.

Vậy sức nặng không phải là lí do (@fig:ice-skate-account). Nó chỉ đủ cho băng ở −0,05 °C, mà không sân trượt nào để ấm đến thế.
:::

::: figure fig:ice-skate-account {fig=p3-09-skate-account width=1}
Áp suất có được và áp suất cần có, với băng ở −5 °C. Hai thanh vẽ cùng một tỉ lệ.
:::

Vậy còn có thể là gì? Một lưỡi giày đang chuyển động thì cọ xát, và cọ xát sinh ra nhiệt. Phần đó là công thuộc loại bạn đã gặp ở Chương 2. Nhiệt động lực học của mục này không cho biết nó làm ra bao nhiêu nước. Nó chỉ loại bỏ được câu chuyện sai, và nó làm điều đó bằng một phép chia.

Bây giờ thêm sức nặng. Dưới một dòng sông băng, lớp băng phía dưới phải đỡ tất cả lớp băng phía trên. Một chiều cao $h$ ép xuống với $\rho g h$. Với 2000 m băng, 917 kg/m³, đó là 18,0 MPa, nên băng ở đáy tan tại −1,3 °C. Lớp đá núi bên dưới lúc nào cũng cho thêm một ít nhiệt. Vì vậy dưới lớp băng dày có thể có nước lỏng, ở một nhiệt độ mà vũng nước trong làng đã đông cứng (@fig:ice-glacier).

::: figure fig:ice-glacier {fig=p3-09-glacier-foot width=1}
Hai kilômét băng, không theo tỉ lệ. Ở chân, áp suất là 18 MPa và nhiệt độ nóng chảy là −1,3 °C.
:::

Bạn có thể hỏi: tin một đường thẳng được đến đâu? Chính độ dốc cũng thay đổi, vì nước đá và nước lỏng bị nén lại một chút và $\Delta H$ không phải hằng số. Đường thẳng nói 135 MPa cho −10 °C. Giá trị đo được là 110 MPa [@iapwsmelting2011]. Với một hai độ thì dùng độ dốc, với mười độ thì lấy đường cong.

::: check chk:ice-slope
@fig:ice-check-slope có đường nóng chảy của ba chất tưởng tượng.

1. Chất nào chiếm nhiều chỗ khi rắn hơn là khi lỏng?
2. Cả ba cần cùng một nhiệt để nóng chảy. Chất nào thay đổi thể tích nhiều nhất?
3. Một khối chất R ở chỗ có dấu chữ thập. Nó rắn hay lỏng?
4. Một chất thứ tư có thể tích khi rắn đúng bằng khi lỏng. Đường của nó chạy thế nào?
:::

::: figure fig:ice-check-slope {fig=p3-09-check-slope width=0.85}
Dùng cho @chk:ice-slope. Ở bên trái mỗi đường, chất ở dạng rắn.
:::

Giữa chất rắn và chất lỏng, thể tích hầu như không đổi, nên các đường đều dốc đứng. Hơi nước lại là chuyện khác. Ở 100 °C, một mol nước lỏng chiếm 18,8 cm³ và một mol hơi nước chiếm 30 lít. Một $\Delta V$ lớn như vậy làm gì với độ dốc?
