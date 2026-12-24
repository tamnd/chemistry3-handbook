---
title: Những dạng không nên có ở đây
source: content/P3-chemical-thermodynamics/09-ice-water-steam/05-forms-that-should-not-be-here.md
source_hash: 2070f52b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên kim cương nằm trên chiếc nhẫn. Một chai nước sạch nằm trong tuyết ở −5 °C mà vẫn còn lỏng. Những tinh thể lưu huỳnh màu vàng, hình kim, lấy từ lưu huỳnh nóng chảy, nằm trên mặt kính đồng hồ ở nhiệt độ phòng. Theo bản đồ thì cả ba đều chẳng có việc gì ở chỗ đó.

Chúng không phá vỡ định luật nào. Quy tắc "dạng có $\mu$ thấp nhất thì ở lại" cho biết vật chất đi đâu, nếu nó đi. Quy tắc ấy chưa bao giờ nói là khi nào.

## Kim cương ở cách nhà bao xa? {#sec:ice-diamond}

Ở P2, bạn đã tính ra than chì thấp hơn kim cương 2,90 kJ/mol ở 25 °C và 1 bar (@ex:why-diamond). Khi ấy áp suất chưa có vai trong câu chuyện. Bây giờ thì có. Một mol than chì chiếm 5,298 cm³ và một mol kim cương chiếm 3,417 cm³ [@robie1995]. Kim cương đặc hơn, nên áp suất nâng than chì lên nhiều hơn. Đến một lúc nào đó, thứ tự phải đảo lại (@fig:ice-diamond).

::: example ex:ice-diamond (Áp suất làm cho kim cương thấp hơn)
*Bên trong ranh giới:* một mol carbon ở 298 K. *Đi qua ranh giới:* công của máy ép, và nhiệt.

- *Ở 1 bar.* $\mu(\text{kim cương}) - \mu(\text{than chì}) = +2900$ J/mol.
- *Thay đổi theo áp suất.* Độ dốc của hiệu này là $V_\text{kim cương} - V_\text{than chì} = 3{,}417 - 5{,}298 = -1{,}881$ cm³/mol.
- *Nó bằng không ở đâu?* Nếu các thể tích giữ nguyên thì
$$ p = \frac{\qty{2900}{J/mol}}{\qty{1.881e-6}{m^3/mol}} = \qty{1.54e9}{Pa}. $$

Đó là 1,5 GPa, gấp mười lăm nghìn lần áp suất không khí. Độ không đảm bảo của 2,9 kJ/mol là 0,1, và nó gây ra ±0,05 GPa. Dưới áp suất như thế, cả hai chất rắn đều nhỏ lại một chút, và ta chưa tính đến điều đó.
:::

::: figure fig:ice-diamond {fig=p3-09-diamond-and-graphite width=1}
Thế hoá học của kim cương trừ thế hoá học của than chì, theo áp suất, ở ba nhiệt độ. Dưới mức không, kim cương là dạng thấp hơn. Cả hai thể tích được coi là không đổi. Dữ liệu: [@robie1995].
:::

Ở 298 K và 2 GPa, kim cương là dạng thấp hơn, thế mà than chì vẫn là than chì. Không có gì nhúc nhích. Trong cả hai tinh thể, mỗi nguyên tử được các liên kết mạnh giữ với láng giềng, và muốn có tinh thể mới thì phần lớn các liên kết ấy phải đứt. Nhiệt sẽ giúp các nguyên tử dịch chuyển, nhưng hãy nhìn @fig:ice-diamond: ở 1500 K, chỗ cắt nhau nằm ở 4,4 GPa. Vậy muốn làm kim cương từ than chì thì phải có nhiệt *và* một áp suất còn cao hơn nữa. Bản đồ nói cần bao nhiêu, còn mất bao lâu thì nó không nói.

## Nước lạnh {#sec:ice-cold-water}

Ở −10 °C, nước lỏng nằm cao hơn nước đá 0,21 kJ/mol. Năm 1724, Fahrenheit có nước ở −9,4 °C mà không đông. Ông bỏ một mẩu nước đá nhỏ vào, và nó đông lại ngay [@findlay1904, page 30]. Nước như thế gọi là nước *chậm đông*. Một trạng thái kéo dài tuy có một trạng thái khác thấp hơn thì gọi là *giả bền*.

Áp suất hơi của nó kể cùng một câu chuyện. $\mu$ của chất lỏng cao hơn thì $\mu$ của hơi trên nó cũng cao hơn, và vì vậy áp suất cũng cao hơn.

| Nhiệt độ | Áp suất hơi của nước lạnh | Áp suất hơi của nước đá | Thương, đo được | Thương, tính ra |
| --- | --- | --- | --- | --- |
| −4 °C | 3,450 mmHg | 3,334 mmHg | 1,035 | 1,040 |
| −8 °C | 2,558 mmHg | 2,379 mmHg | 1,075 | 1,081 |
| −10 °C | 2,197 mmHg | 1,999 mmHg | 1,099 | 1,102 |
| −15 °C | 1,492 mmHg | 1,279 mmHg | 1,167 | 1,158 |
| −20 °C | 1,005 mmHg | 0,806 mmHg | 1,247 | 1,216 |

Các áp suất lấy từ bảng của Findlay [@findlay1904, page 31]. Cột cuối cùng không cần một áp suất nào. Nếu cả hai hơi đều là khí lí tưởng thì hiệu của hai thế hoá học là $RT\ln(p_\text{nước lỏng}/p_\text{nước đá})$. Vậy thương ấy là $e^{\Delta\mu/RT}$, và $\Delta\mu$ tính được từ nhiệt nóng chảy và các nhiệt dung. Ở −10 °C nó là 213 J/mol, và $e^{213/2188} = 1{,}102$. @fig:ice-cold-water có cả hai đường.

::: figure fig:ice-cold-water {fig=p3-09-cold-water-waits width=1}
Dưới 0 °C, đường của nước lạnh chạy tiếp ở phía trên đường của nước đá. Các đường là do tính ra, các chấm là các số đo cũ [@findlay1904]. Mũi tên cho thấy nước đi đâu nếu cả hai cùng ở trong một chiếc hộp kín.
:::

Đặt một đĩa nước chậm đông và một đĩa nước đá vào cùng một chiếc hộp kín. Hơi có áp suất cao hơn mức nước đá cho phép và thấp hơn mức nước lỏng cho phép. Vậy nước rời đĩa của nó, đi qua không khí và đọng lên nước đá. Cuối cùng chỉ còn nước đá, mà hai thứ chưa hề chạm vào nhau.

## Vì sao phải chờ? {#sec:ice-small-start}

Nước lạnh chờ gì? Nó chờ một tinh thể đầu tiên. Một tinh thể bắt đầu từ nhỏ, và trong một tinh thể nhỏ, phần lớn các phân tử nằm ở mặt ngoài. Ở đó, về một phía, chúng có những láng giềng không cùng loại. Điều ấy phải trả giá.

Có bao nhiêu phân tử ở mặt ngoài? Lấy một khối lập phương có $m$ phân tử dọc theo mỗi cạnh. Nó có $m^3$ phân tử, và $(m-2)^3$ trong số đó nằm ở bên trong.

| Số phân tử trên một cạnh | Tất cả | Ở mặt ngoài | Phần ở mặt ngoài |
| --- | --- | --- | --- |
| 3 | 27 | 26 | 96 phần trăm |
| 10 | 1000 | 488 | 49 phần trăm |
| 30 | 27 000 | 5048 | 19 phần trăm |
| 100 | 1 000 000 | 58 808 | 6 phần trăm |

Bây giờ hãy tính sổ với một cái giá tưởng tượng. Mỗi phân tử thành nước đá ở −10 °C mang lại 0,213 kJ/mol. Giả sử mỗi phân tử ở mặt ngoài tốn 1 kJ/mol. Với khối nhỏ có 10 phân tử trên cạnh, tiền thu là 213 và tiền chi là 488, tính cùng một đơn vị. Nó lỗ. Với 27 trên cạnh, tiền thu là 4193 và tiền chi là 4058, và lần đầu tiên cả cuốn sổ được trả đủ. Nhưng chỗ ngoặt đến sớm hơn. Tổng của chi và thu lớn nhất ở 18 trên cạnh. Dưới 18, mỗi lớp mới tốn nhiều hơn phần nó mang lại, còn trên 18 thì mang lại nhiều hơn phần nó tốn. Vì vậy các tinh thể nhỏ hơn cỡ ấy lại tan đi, và chỉ một tinh thể gặp may mới qua được ngọn đồi. Từ đó trở đi, nó lớn lên. Một hạt bụi hay một mẩu nước đá cho sẵn một bề mặt, và thế là hết phải chờ (@fig:ice-small-start).

::: figure fig:ice-small-start {fig=p3-09-small-start-costs width=1}
Ba khối lập phương với mặt ngoài được tô màu, và cuốn sổ cho từng kích thước ở −10 °C. Cái giá 1 kJ/mol cho một phân tử ở mặt ngoài là tưởng tượng. Tiền thu tăng theo thể tích còn tiền chi tăng theo bề mặt, nên tổng lúc đầu đi lên rồi sau mới đi xuống. Đỉnh nằm ở 18 trên cạnh.
:::

Điều này giải thích một quy tắc thoạt đầu có vẻ bất công. Nước lỏng có thể chờ ở dưới điểm nóng chảy, nhưng nước đá thì không chờ ở trên điểm ấy. Chưa ai từng thấy nước đá ở trên 0 °C tại 1 atm, Findlay viết như vậy [@findlay1904, page 30]. Nước đá trong không khí lúc nào cũng có một bề mặt, và sự tan có thể bắt đầu ở đó mà không cần một khởi đầu tốn kém.

## Hai loại lưu huỳnh {#sec:ice-sulfur}

::: example ex:ice-sulfur (Đường của lưu huỳnh nói gì về thể tích của nó?)
*Bên trong ranh giới:* một mol nguyên tử lưu huỳnh ở 95,5 °C, mỗi dạng tinh thể một nửa. *Đi qua ranh giới:* nhiệt, và sức đẩy của áp suất bên ngoài.

Ở 95,5 °C, lưu huỳnh tà phương chuyển thành lưu huỳnh đơn tà. Bảng năm 1995 đặt sự chuyển này ở 368,3 K, và tại đó ghi hai entropy 37,01 và 38,10 J/(mol K) cho một mol nguyên tử [@robie1995]. Một atmôtphe dời sự chuyển ấy đi 0,04 đến 0,05 K [@findlay1904, page 37].

- *Nhiệt.* $\Delta S = 1{,}09$ J/(mol K), nên $\Delta H = 368{,}3 \times 1{,}09 = 401$ J/mol.
- *Thể tích.* Giải @eq:ice-clapeyron để tìm $\Delta V$, với 0,045 K cho 101 325 Pa:
$$ \Delta V = \frac{\Delta H}{T}\,\frac{\mathrm{d}T}{\mathrm{d}p} = \qty{1.09}{J/(mol K)} \times \frac{\qty{0.045}{K}}{\qty{101325}{Pa}} = \qty{4.8e-7}{m^3/mol}. $$

Vậy một mol nở thêm khoảng 0,48 cm³. Lưu huỳnh tà phương chiếm 15,5 cm³, nên đó là 3 phần trăm. Không ai phải đo một thể tích nào ở gần 100 °C. Khoảng từ 0,04 đến 0,05 K cho từ 0,43 đến 0,54 cm³.
:::

Hai chất rắn chuyển thành nhau rất chậm. Các nguyên tử phải rời một trật tự này để tìm một trật tự khác, mà không có chất lỏng nào giúp chúng. Lưu huỳnh đông lại từ thể nóng chảy là loại đơn tà. Ở nhiệt độ phòng, dạng tà phương nằm thấp hơn khoảng 0,08 kJ/mol, thế mà những tinh thể hình kim vẫn còn đó một thời gian. Chiều ngược lại cũng vậy. Nếu bạn đun nhanh các tinh thể tà phương, chúng không kịp chuyển, và chúng nóng chảy ở 114,5 °C [@findlay1904, page 38]. Đó là vòng tròn rỗng trong @fig:ice-sulfur, một điểm nóng chảy nằm trên đất của một chất rắn khác.

## Thấp hơn không có nghĩa là nhanh hơn {#sec:ice-lower-faster}

@fig:ice-lower-faster đặt hiệu của $\mu$ bên cạnh thời gian. Kim cương có hiệu lớn nhất, hơn hẳn các chất khác, và nó chờ lâu nhất. Chỗ rơi sâu nhất không phải là chỗ rơi nhanh nhất. Bạn đã gặp điều này ở P2 với các phản ứng: nhiệt động lực học nhìn vào hai đầu, còn tốc độ thì nằm ở ngọn đồi giữa hai đầu ấy.

::: figure fig:ice-lower-faster {fig=p3-09-lower-and-faster width=1}
Bốn thứ đứng nhầm vùng. Cột thứ hai lấy từ bản đồ. Cột cuối cùng thì không: nó lấy từ kinh nghiệm.
:::

Với bản đồ, điều này chỉ thêm một ghi chú nhỏ. Mỗi vùng đều mang mấy chữ "rốt cuộc thì". Pha mà hôm nay bạn gặp ở đó có thể là một pha khác. Nhưng không pha nào đang chờ mà quên tấm bản đồ. Hãy cho nó một mầm tinh thể, hoặc nhiệt, hoặc thời gian, và nó đi theo con đường bản đồ chỉ, không bao giờ đi ngược lại.

::: check chk:ice-forms
@fig:ice-check-forms có một bảng còn những ô trống.

1. Điền "có" hoặc "không" vào các ô trống.
2. Hàng nào không thể đúng với bất cứ chất nào?
3. Một người bạn nói: "Kim cương bền. Một triệu năm nữa cũng chẳng có gì xảy ra với nó." Từ nào sai, và từ nào mới đúng?
4. Có người đặt một đĩa nước đá và một đĩa nước trong một chiếc hộp kín ở +5 °C. Vật chất đi qua không khí theo chiều nào?
:::

::: figure fig:ice-check-forms {fig=p3-09-check-forms width=0.9}
Dùng cho @chk:ice-forms.
:::
