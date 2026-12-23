---
title: Một tấm lưới các giá trị
source: content/P3-chemical-thermodynamics/03-the-heat-tables/03-a-net-of-values.md
source_hash: f4655b0b
translator: agent:vi-2026-12
reviewed_by: ""
---

Benzoic acid có bảy nguyên tử carbon, sáu nguyên tử hydrogen và hai nguyên tử oxygen. Bảng nói rằng nó tạo thành từ graphite, hydrogen và oxygen với $\Delta_\mathrm{f}H^\circ = -385$ kJ/mol. Chưa ai từng làm ra nó theo cách ấy. Để graphite trong hydrogen và oxygen thì được đủ thứ, trừ benzoic acid. Vậy làm sao cái bảng biết được?

## Đi đường vòng {#sec:tab-round}

Bạn biết câu trả lời từ P2. Định luật Hess cho phép đi vòng đường nào cũng được (@law:hea-hess). @fig:tab-hard vẽ con đường cho benzoic acid. Acid cháy, và ở một ngọn lửa thứ hai, các đơn chất có trong nó cháy. Hai ngọn lửa kết thúc ở cùng một chỗ, 7 mol carbon dioxide và 3 mol nước. Hiệu của hai độ cao chính là phản ứng mà không ai thực hiện được.

::: figure fig:tab-hard {fig=p3-03-hard-to-run width=0.9}
Hai ngọn lửa, một điểm cuối. Mũi tên ngắn ở trên cùng là sự tạo thành benzoic acid. Không bình nào làm được việc ấy, nhưng hai lượng nhiệt đo được cho ta giá trị của nó. Tính bằng kJ/mol, đúng tỉ lệ.
:::

Vậy con số nhỏ ở trên cùng treo vào hai con số lớn. Mà nhiệt cháy của graphite không chỉ phục vụ benzoic acid. Chất nào có carbon cũng cần đến nó. Cái bảng không phải là một danh sách, nó là một tấm lưới.

## Tấm lưới {#sec:tab-net}

@fig:tab-net có một mảnh nhỏ của tấm lưới ấy. Mỗi sợi là một phép đo mà ai đó đã làm với nhiệt lượng kế. Mỗi nút là một giá trị trong bảng. Nút không có con số của riêng mình. Chúng treo vào "các đơn chất" bằng những sợi ấy.

::: figure fig:tab-net {fig=p3-03-net-of-values width=1}
Một mảnh của tấm lưới. Mỗi sợi là một lượng nhiệt đo được, tính bằng kJ/mol. Ô có viền nét đứt là giá trị tìm ra nhờ đi vòng. Các giá trị lấy từ [@cox1989; @wagman1968; @jessup1942].
:::

Hãy lấy ngón tay lần theo một con đường. Ammonia cháy với oxygen thành nitrogen và nước lỏng. Nước lại treo vào hydrogen. Đi dọc hai sợi ấy là bạn có ammonia, chẳng cần nhà máy ammonia nào.

::: example ex:tab-ammonia-by-burning (Ammonia, tìm ra bằng cách đốt nó)
*Bên trong ranh giới:* ammonia và oxygen trong một bình kín, về sau là nitrogen và nước. *Đi qua ranh giới:* nhiệt.

Giả sử sau đủ năm bước, một nhiệt lượng kế cho
$$ \ce{NH3(g) + 3/4 O2(g) -> 1/2 N2(g) + 3/2 H2O(l)} \qquad \Delta H^\circ = \qty{-382.8}{kJ/mol}. $$
$\Delta_\mathrm{f}H^\circ$ của ammonia là bao nhiêu? Gọi nó là $x$. Các sản phẩm đáng giá $1{,}5 \times (-285{,}83) = -428{,}7$, vì nitrogen có số không. Vậy
$$ -\qty{382.8}{} = -\qty{428.7}{} - x, \qquad x = \qty{-45.9}{kJ/mol}. $$

*Chắc chắn đến đâu?* Cứ cho là nhiệt cháy đúng đến 0,1 phần trăm. Như thế là 0,38 kJ/mol. Nước thêm vào $1{,}5 \times 0{,}04 = 0{,}06$. Gộp lại, sai số là 0,39 kJ/mol. Trong kết quả, đó là 0,8 phần trăm, không phải 0,1. Bảng ghi $-45{,}94 \pm 0{,}35$ [@cox1989].
:::

Cho ví dụ này, chúng tôi đã tính ngược con số 382,8 từ bảng. Nhưng mức độ rắc rối thì có thật. Một số nhỏ được tìm ra từ hiệu của hai số lớn, như với kim cương ở P2 (@pit:hea-small-difference), và @fig:tab-small vẽ điều đó thành các thanh. 0,35 kJ này ta sẽ phải trả giá. Ở Chương 13, nó quyết định ta dự đoán hiệu suất của nhà máy ammonia tốt đến đâu.

::: figure fig:tab-small {fig=p3-03-small-difference-of-large width=0.95}
Hai lượng nhiệt lớn và lượng nhỏ nằm giữa chúng. Hàng dưới là đầu mút của thanh ở giữa, phóng to bốn mươi lần. Dải sẫm là sai số 0,1 % của thanh dài này. Thanh ngắn cũng mang đúng sai số ấy, và ở đó thì nó đáng kể.
:::

Ở @fig:tab-loop, bạn có thể tự tay kéo tấm lưới.

::: figure fig:tab-loop {fig=p3-03-table-loop width=1 interactive=p3-table-loop}
Một vòng khép kín có ba trạm. Đi hết một vòng, tổng phải bằng không. Trong hình động, bạn kéo nhiệt cháy đo được và xem enthalpy tạo thành dịch đi bao xa.
:::

## Sai số cũng đi theo {#sec:tab-error}

Một nút bị sai thì các nút khác ra sao? Hãy nhìn carbon dioxide. Giá trị của nó biết được đến 0,13 kJ/mol, tức một phần ba nghìn. Benzoic acid cần đến nó *bảy lần*. Nếu nó sai 0,13 thì cả bảy lần đều sai 0,13 về cùng một phía, vì đó là cùng một con số. Vậy sai số là $7 \times 0{,}13 = 0{,}91$ kJ/mol.

Hãy so số này với bước 4 ở mục trước, và với 0,32, sai số của chính Jessup. Việc ông làm chính xác gấp ba lần giá trị của carbon dioxide mà bạn phải dùng kèm. @fig:tab-walk cho thấy sai số lớn dần từ chất này sang chất khác.

::: figure fig:tab-walk {fig=p3-03-error-walks-along width=1}
Các giá trị chắc chắn đến đâu. Mỗi nguyên tử carbon mang theo sai số của carbon dioxide, nên sai số tăng theo một đường thẳng. Các chấm là ammonia, carbon monoxide và benzoic acid. Sai số lấy từ [@cox1989; @jessup1942].
:::

Đừng lẫn chuyện này với bảy phép đo *riêng rẽ*. Nếu bảy người, mỗi người đo một thứ khác nhau, thì có số cao quá, có số thấp quá, và một phần sai số tự triệt tiêu. Khi ấy ta cộng các bình phương. Còn ở đây chỉ có một phép đo, dùng bảy lần. @exr:tab-sum-error chứng minh cả hai trường hợp.

Vậy một phép đo cẩn thận nhiệt cháy của graphite đáng giá bằng cả đời đo những thứ khác. Con số ở đó tốt lên thì mọi dòng có carbon cùng tốt lên một lúc.

## Số không ở đâu? {#sec:tab-zero}

Trong tấm lưới có một thứ do người ta chọn, không phải đo. Các đơn chất có giá trị bằng không. Vậy graphite không có năng lượng ư? Nó có rất nhiều. Nhưng nhiệt của một phản ứng luôn là một hiệu, và trong một hiệu thì mốc không tự biến mất. Giống như độ cao của một ngọn núi. Bạn tính từ mặt biển, người khác có thể tính từ đáy thung lũng, và quãng leo giữa hai trạm nghỉ thì ai cũng thấy như nhau.

::: figure fig:tab-sea {fig=p3-03-element-zero width=0.95}
Độ cao tính từ mặt biển và độ cao tính từ thung lũng. Con số nào cũng khác, nhưng quãng leo từ trạm này đến trạm kia ở cả hai cột đều là 700 m.
:::

Cách này dùng được vì phản ứng không biến nguyên tố này thành nguyên tố khác. Hai bên mũi tên có cùng những nguyên tử. Nếu bạn cho carbon một mốc không mới, cả hai bên cùng dịch đi như nhau.

Có một quy tắc, và người ta vẫn hay phạm. *Đừng bao giờ trộn hai mốc không trong một tổng.* Có những bảng tính từ các nguyên tử rời chứ không từ các đơn chất. @fig:tab-zeros làm một phản ứng với cả hai. Bảng nào cũng cho −91,88 kJ/mol. Trộn hai bảng thì được +2161 kJ/mol, mà không phản ứng nào thuộc loại này có con số như vậy.

::: figure fig:tab-zeros {fig=p3-03-two-tables-two-zeros width=1}
Ammonia từ hai bảng. Một bảng tính từ các đơn chất, bảng kia từ các nguyên tử tự do. Cả hai đều đúng, còn trộn hai bảng thì vô nghĩa. Tính từ [@cox1989].
:::

Sai 2000 kJ thì dễ thấy. Sai 0,2 kJ thì không. Với ammonia, CODATA ghi −45,94, các bảng JANAF ghi −45,90 [@janaf1998], và một bảng cũ hơn của Mỹ ghi −46,11 [@wagman1968]. Các bảng ấy tính từ cùng một mốc không, nhưng dựa trên những phép đo khác nhau. Vậy nếu được, hãy lấy mọi con số của một tổng từ cùng một bảng.

::: check chk:tab-loop
1. @fig:tab-check-loop có một vòng khép kín với một chỗ trống. Hãy điền vào.
2. Naphthalene có mười nguyên tử carbon. Sai số của giá trị ấy ít nhất là bao nhiêu, nếu carbon dioxide biết được đến 0,13 kJ/mol?
3. Có người tìm ra giá trị tốt hơn cho nhiệt cháy của hydrogen. Những nút nào trong @fig:tab-net dịch chuyển?
4. Một bảng cho graphite giá trị +5,0 kJ/mol. Bảng ấy phải cho kim cương bao nhiêu, nếu nhiệt của sự biến đổi từ kim cương thành graphite là −1,9 kJ/mol?
:::

::: figure fig:tab-check-loop {fig=p3-03-check-build-a-loop width=0.85}
Cho @chk:tab-loop. Methanol từ carbon monoxide và hydrogen, cùng hai ngọn lửa. Tính bằng kJ/mol.
:::

Tất cả các giá trị này dành cho 25 °C. Nhà máy ammonia thì chạy ở 450 °C. Chẳng lẽ mỗi nhiệt độ lại có một tấm lưới riêng?
