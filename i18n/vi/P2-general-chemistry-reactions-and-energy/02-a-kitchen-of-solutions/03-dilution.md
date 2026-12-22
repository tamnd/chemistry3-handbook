---
title: Pha loãng
source: content/P2-general-chemistry-reactions-and-energy/02-a-kitchen-of-solutions/03-dilution.md
source_hash: 0d02fc46
translator: agent:vi-2026-12
reviewed_by: ""
---

Vitamin C đã nằm trong chai, một viên trong 100 mL, \qty{0.0568}{mol/L}. Chiếc đồng hồ của Chương 6 cần một chất lỏng loãng hơn mười lần, mà chỉ cần nửa cốc. Bạn có phải làm lại từ đầu với một phần mười viên thuốc không?

Việc này không cần đến cân. Hãy lấy một ít thứ bạn đang có và cho nó thêm chỗ.

## Số hạt vẫn thế {#sec:sol-the-count-stays}

@fig:sol-dilution-boxes vẽ một chiếc hộp có tám phân tử. Rót nước vào, và các vách hộp giãn ra. Không ai thêm vitamin C, và cũng không ai lấy bớt.

::: figure fig:sol-dilution-boxes {fig=p2-02-dilution-boxes width=1}
Nước làm chiếc hộp lớn thêm. Tám phân tử vẫn là tám phân tử ấy, và mỗi phân tử có nhiều chỗ hơn. Nồng độ giảm vì $V$ tăng, không phải vì $n$ giảm.
:::

::: derivation der:sol-dilution (Quy tắc pha loãng) {lean="none: một bước, hai tích cùng bằng một lượng chất"}
Lấy thể tích $V_1$ của một dung dịch có nồng độ $c_1$. Theo @eq:sol-concentration, lượng chất tan trong đó là $n = c_1V_1$. Thêm nước đến khi thể tích là $V_2$ rồi khuấy. Lượng chất vẫn là $n$, và bây giờ $n = c_2V_2$. Vậy
$$ c_1V_1 = c_2V_2. $$ {#eq:sol-dilution}
:::

::: example ex:sol-stock (Từ dung dịch gốc đến chiếc đồng hồ)
Bạn hút $V_1 = \qty{5.00}{mL}$ dung dịch gốc có $c_1 = \qty{0.0568}{mol/L}$, rồi thêm nước đến $V_2 = \qty{50.0}{mL}$. Khi đó
$$ c_2 = c_1\,\frac{V_1}{V_2} = \qty{0.0568}{mol/L} \times \frac{\qty{5.00}{mL}}{\qty{50.0}{mL}} = \qty{0.00568}{mol/L}. $$
Hai thể tích nằm trong một phân số, nên bạn cứ để chúng bằng mililít.
:::

Các phòng thí nghiệm làm việc đúng như thế. Một dung dịch đặc được cân pha cẩn thận và đứng sẵn trên giá, gọi là [dung dịch gốc]{.idx}. Các dung dịch loãng được pha từ nó bằng pipette khi cần đến. Đong chuẩn 5 mL dễ hơn cân chuẩn 100 mg.

::: pitfall pit:sol-ten-parts (Mười phần nước là thừa một phần)
"Pha loãng mười lần." Bạn lấy một thìa nước ép và mười thìa nước, và thế là sai. Rốt cuộc có mười một thìa, nên nước ép loãng đi mười một lần. Muốn mười lần thì cần một thìa nước ép và chín thìa nước. Trong quy tắc là thể tích cuối cùng, không phải thể tích nước đã thêm vào.
:::

@eq:sol-dilution đếm một loại hạt và đòi hỏi không hạt nào được sinh ra hay mất đi. Acetic acid lặng lẽ vi phạm điều này. Pha loãng nó thì một tỉ lệ lớn hơn các phân tử của nó phân li thành ion. Quy tắc vẫn đúng cho tổng số phân tử nguyên và phân tử đã phân li. Với riêng ion thì nó sai, và Chương 8 cho biết sai bao nhiêu.

## Một phần mười, rồi lại một phần mười {#sec:sol-again-and-again}

Hãy trở lại với hàng cốc. Mỗi bước cho dung dịch một khoảng không gấp mười, nên mỗi bước chia nồng độ cho mười.

::: derivation der:sol-serial (Một dãy pha loãng) {lean="none: tích của n thừa số bằng nhau"}
Ở mỗi bước, thể tích tăng cùng một số lần $f$. Theo @eq:sol-dilution, bước đầu cho $c_1 = c_0/f$, bước thứ hai cho $c_2 = c_1/f = c_0/f^2$, và sau $s$ bước
$$ c_s = \frac{c_0}{f^s}. $$ {#eq:sol-serial}
Với các phần mười, $f = 10$ và $c_s = c_0/10^s$.
:::

Vì sao lại bảy bước nhỏ, mà không phải một bước lớn? Bảy bước mười lần làm phẩm màu loãng đi mười triệu lần. Muốn làm ngay một lần với cả cốc 200 mL, bạn cần hai triệu lít nước. Đó là một bể bơi dài 50 m, rộng 25 m và sâu 1,6 m. Hàng cốc làm được việc ấy với chưa đến hai lít.

Bây giờ ta đếm được rồi. Một phân tử phẩm màu là Brilliant Blue FCF, với \qty{792.8}{g/mol} [@pubchem2026]. Chúng tôi không biết trong một giọt từ lọ của bạn có bao nhiêu, vì nhãn không ghi. Hãy lấy 1 mg, một con số phỏng đoán đủ làm cho cốc đầu tiên đậm màu. Khi đó cốc đầu tiên có
$$ N = \frac{\qty{0.001}{g}}{\qty{792.8}{g/mol}} \times \const{N_A} = \qty{7.6}{} \times 10^{17} $$
phân tử. Mỗi bước sang phải trong @fig:sol-serial-dilution chia con số ấy cho mười. Cốc thứ tám cách đó bảy bước, và nó chứa $7{,}6 \times 10^{10}$ phân tử.

::: figure fig:sol-serial-dilution {fig=p2-02-serial-dilution width=1 interactive=serial-dilution}
Số phân tử phẩm màu trong mỗi cốc, nếu cốc đầu tiên có một miligam. Năm cốc cuối trông giống hệt nhau. Trên trang web, bạn chọn được độ pha loãng và số cốc.
:::

Đó là 76 tỉ, mà Trái Đất có khoảng 8,2 tỉ người [@un2024]. Vậy câu trả lời thứ ba cho câu hỏi ở đầu chương là đúng, và còn thừa khá nhiều. Nếu bạn đã chọn "không có phân tử nào", thì mắt đã đánh lừa bạn, và rất nhiều người cũng bị lừa như thế.

## Hai điểm cuối {#sec:sol-two-ends}

Màu trong hàng cốc kết thúc hai lần. Điểm cuối thứ nhất nằm trong mắt bạn. Trong @fig:sol-dye-limit, nó đến giữa cốc ba và cốc bốn, với một con mắt nhận ra được khi 2 phần trăm ánh sáng đỏ bị thiếu. Cốc bốn vẫn còn $7{,}6 \times 10^{14}$ phân tử. @sec:sol-half-of-a-half có quy tắc cho ra đường ranh giới này.

::: figure fig:sol-dye-limit {fig=p2-02-dye-limit width=1}
Tính cho một miligam phẩm màu và các cốc 200 mL. Đường phía trên là nơi mắt chịu thua, nếu mắt nhận ra được khi thiếu 2 phần trăm ánh sáng đỏ. Đường phía dưới là một phân tử.
:::

Điểm cuối thứ hai nằm ngay trong phẩm màu. Hãy kéo dài hàng cốc. Cốc 18 có 7,6 phân tử, và cốc 19 có 0,76. Ba phần tư của một phân tử là cái gì?

Đó là một giá trị trung bình. Nếu một nghìn người cùng làm hàng cốc này, thì khoảng một nửa số họ có ít nhất một phân tử trong cốc 19, còn những người khác không có phân tử nào. Không cốc nào chứa một mẩu phân tử. Ở đây, công thức trơn tru thôi không còn nói về cái cốc của bạn nữa. Với một thứ sơn không có mảnh nhỏ nhất, @eq:sol-serial sẽ đúng mãi mãi. Phân tử đặt dấu chấm hết cho nó, và bạn nói được là ở cốc nào.

## Giọt không phải là một đơn vị {#sec:sol-a-drop}

"Một giọt" đã mở đầu chương này, và nó là một thước đo tồi. Giọt nước rơi khi trọng lượng của nó lớn hơn sức giữ của bề mặt chất lỏng. Bề mặt giữ giọt theo một đường tròn là mép của đầu ống, và lực giữ bằng độ dài đường tròn ấy nhân với sức căng bề mặt. Ở 25 °C, sức căng bề mặt của nước là \qty{72.0}{mN/m}, của ethanol là \qty{22.0}{mN/m} [@pubchem2026].

Vì vậy cùng một ống nhỏ giọt cho những giọt cồn nhỏ và những giọt nước lớn, và đầu ống rộng cho giọt lớn hơn đầu ống hẹp, như trong @fig:sol-drop-sizes. Chỉ đếm giọt khi đầu ống và chất lỏng không đổi. Nếu không, hãy dùng ống tiêm có vạch chia.

::: figure fig:sol-drop-sizes {fig=p2-02-drop-sizes width=1}
Ba giọt vào lúc chúng rơi, vẽ đúng tỉ lệ, tính từ trọng lượng và sức căng bề mặt. Một phần của mỗi giọt ở lại trên đầu ống, nên giọt thật nhỏ hơn thế này. Chúng tôi chưa cân chúng.
:::

Làm sao tìm được cỡ giọt của riêng bạn? Hãy để 50 giọt rơi vào một cái chén đặt trên cân nhà bếp, rồi chia cho 50. Nếu cân chỉ hiện gam nguyên thì lấy 200 giọt.

::: check chk:dilution
1. Bạn có hydrogen peroxide \qty{0.88}{mol/L} và cần 50 mL loại \qty{0.10}{mol/L}. Bạn lấy bao nhiêu dung dịch đầu?
2. Muốn pha loãng si rô bốn lần thì mỗi chén si rô đi với mấy chén nước?
3. Bạn rót một phần mười cốc 1 sang cốc 2 rồi thêm nước đến cùng mực. $c_2/c_1$ là bao nhiêu, và $n_2/n_1$ là bao nhiêu?
4. Trong một dãy với $f = 2$, cần bao nhiêu bước để chất lỏng loãng đi khoảng một nghìn lần?
5. Một người bạn quên khuấy cốc thứ ba và lấy một phần mười ở phía trên, nơi nước trong hơn. Những cốc nào bây giờ có số phân tử sai?
:::
