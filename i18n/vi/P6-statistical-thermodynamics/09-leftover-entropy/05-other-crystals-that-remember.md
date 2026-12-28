---
title: Những tinh thể khác cũng biết nhớ
source: content/P6-statistical-thermodynamics/09-leftover-entropy/05-other-crystals-that-remember.md
source_hash: e885380e
translator: agent:vi-2026-12
reviewed_by: ""
---

Có những chất rắn khác cũng làm như nước đá. Một tinh thể giữ lại entropy khi nó từng có nhiều cách, rồi không còn thời gian để chọn một.

## Một phân tử có hai đầu {#sec:lef-two-ends}

Carbon monoxide (cacbon monoxit) là một chất khí độc, và ở đây ta chỉ cần tinh thể của nó ở nhiệt độ thấp hơn 0 °C rất nhiều. Phân tử này là một cái que ngắn có hai đầu gần giống nhau (@sec:low-co). Trong tinh thể, mỗi phân tử nằm thành CO hoặc thành OC.

::: figure fig:lef-co {fig=p6-09-co-lies-either-way width=1}
Một lớp của carbon monoxide rắn, vẽ phẳng. Chừng một phần tư số phân tử, chọn bằng số ngẫu nhiên, nằm ngược lại.
:::

::: law law:lef-two-ends (Hai cách nằm) {lean="none: số cách của một đám đông chia hai phần, từ Chương 1"}
Trong một tinh thể có $N$ chỗ phân biệt được, gọi $x$ là tỉ lệ các phân tử nằm theo cách này, phần còn lại nằm theo cách kia, không có hoạ tiết nào. Entropy dư là
$$ S_0 = -Nk\left[x\ln x + (1-x)\ln(1-x)\right]. $$ {#eq:lef-two-ends}
Nó lớn nhất khi $x = \tfrac12$, và lúc đó nó là $R\ln2 = \qty{5.76}{J/(K mol)}$ cho một mol.
:::

Đây lại là @eq:thr-shares. Nó có hai điều kiện. Các phân tử phải nằm ngẫu nhiên, và các chỗ phải phân biệt được với nhau. Một chỗ trong tinh thể không cần dán nhãn, vì nó không di chuyển.

::: example ex:lef-carbon-monoxide (Con số 4,6 cho biết gì)
Với carbon monoxide, nhiệt cho ít hơn phổ 4,6 J/(K mol) [@kozliak2008].

*Bao nhiêu cách?* $\mathrm{e}^{4{,}6/8{,}3145} = 1{,}74$ cho mỗi phân tử, chứ không phải 2.

*Tỉ lệ nào?* @eq:lef-two-ends cho 4,68 với $x = 0{,}25$ và 4,58 với $x = 0{,}24$. Vậy chừng một phần tư nằm sai cách.

*Nằm sai cách thì tốn bao nhiêu?* Giả sử các phân tử theo thừa số Boltzmann đến một nhiệt độ nào đó rồi dừng lại. Vào lúc ấy, cứ một phân tử nằm sai thì có ba phân tử nằm đúng, nên $\mathrm{e}^{-\varepsilon/(kT)} = \tfrac13$ và $\varepsilon = kT\ln3$. Tinh thể nóng chảy ở 68 K [@linstrom2026], vậy chúng dừng lại ở dưới nhiệt độ này. Với một mol, cái giá nhiều nhất là
$$ RT\ln3 = \qty{8.3145}{J/(K mol)}\times\qty{68}{K}\times\qty{1.0986}{} = \qty{621}{J/mol}. $$

*Nhìn lại.* Đó là một cái giá nhỏ. Vào một ngày ấm, $RT$ lớn gấp bốn lần. Ở 10 K, cũng cái giá ấy sẽ để lại chưa đến một phân tử nằm sai trong một nghìn, *nếu* các phân tử vẫn còn quay được.
:::

::: figure fig:lef-small-price {fig=p6-09-small-price-long-wait width=1}
Hai cách nằm, năng lượng chênh nhau một chút, và một ngọn đồi cao ở giữa. Trái: khi ấm, các phân tử đi qua đi lại. Phải: khi lạnh. Cách thấp hơn đáng lẽ thắng, nhưng không phân tử nào qua được đồi.
:::

Vậy một tinh thể biết nhớ cần hai điều: một *cái giá nhỏ* và một *ngọn đồi cao* (@fig:lef-small-price). Nếu cái giá lớn, tinh thể tìm được trật tự khi nó còn ấm. Hydrogen chloride (hiđro clorua) làm thế ở 98 K [@rao1972]. Nếu ngọn đồi thấp, tinh thể tìm được trật tự khi đã lạnh.

## Tinh thể hỗn hợp và thuỷ tinh {#sec:lef-mixed}

Hãy lấy một muối trong đó một phần các ion chloride được thay bằng ion bromide. Mạng vẫn như cũ, và ở mỗi chỗ dành cho ion halide là loại này hoặc loại kia. Nếu chúng nằm ngẫu nhiên thì @eq:lef-two-ends đúng, và bây giờ $x$ là tỉ lệ của bromide. Với một ion bromide cho ba ion chloride, công thức cho 4,68 J/(K mol), như với carbon monoxide.

::: figure fig:lef-mixed {fig=p6-09-mixed-crystal width=1}
Một lớp của một tinh thể hỗn hợp, vẽ phẳng. Các vòng tròn lớn là ion chloride và ion bromide, nằm trên những chỗ cùng một loại. Các ion bromide được đặt bằng số ngẫu nhiên. Mạng thì hoàn hảo, còn cách lấp đầy là một trong vô số cách.
:::

Với các đồng vị cũng vậy. Chlorine (clo) thường có hai loại hạt nhân, và trong mọi tinh thể chloride chúng nằm ngẫu nhiên. Sự trộn lẫn này cũng cho entropy. Nhưng không phản ứng nào tách các đồng vị ra, nên phần entropy ấy có mặt ở cả hai vế của mọi phép tính và triệt tiêu. Các bảng bỏ nó đi. *Một bảng entropy cho biết nó đếm những cách nào, và bỏ những cách nào.*

Thuỷ tinh còn đi xa hơn một bước. Nó hoàn toàn không có mạng (@fig:lef-glass). Nó là một chất lỏng không kịp thời gian, và nó giữ lại một phần các cách mà chất lỏng đã có (@sec:low-glass). Ta không đếm được các cách này trên giấy, vì không có mạng nào để mà đếm.

::: figure fig:lef-glass {fig=p6-09-glass-and-crystal width=1}
Cùng những hạt ấy ở dạng tinh thể và ở dạng thuỷ tinh, vẽ phẳng. Trong tinh thể, chỗ nào cũng biết trước. Trong thuỷ tinh, chính các chỗ là một cách trong nhiều cách.
:::

## Đóng băng thì được bao lâu? {#sec:lef-frozen}

"Đóng băng" nghe như "mãi mãi". Thật ra đó là một câu nói về chiếc đồng hồ. Năm 2017, một nhóm ở Montana công bố các phân tử của nước đá tinh khiết cần bao lâu để quay [@buckingham2017]. Ở 145 K, chúng cần chưa đến một giây. Ở 120 K là 42 giây, và ở 102 K là 4000 giây. Riêng một phép đo ở 102 K đã mất của họ 20 giờ.

::: figure fig:lef-frozen-or-rest {fig=p6-09-frozen-or-at-rest width=1}
Thời gian các phân tử nước đá cần để quay, theo nhiệt độ. Các chấm: đo được, tám điểm trong số các điểm của [@buckingham2017] cho một hướng trong tinh thể. Đường: cũng quy tắc ấy kéo dài sang vùng lạnh, nơi chưa có ai đo.
:::

::: example ex:lef-how-long (Hai mươi năm ở 72 K)
Các điểm của @fig:lef-frozen-or-rest theo một thừa số Boltzmann, với ngọn đồi cao 0,256 eV, tức là 24,7 kJ/mol [@buckingham2017]. Từ 102 K xuống 72 K, thời gian tăng gấp
$$ \exp\left[\frac{\qty{24700}{J/mol}}{\qty{8.3145}{J/(K mol)}}\left(\frac{1}{\qty{72}{K}} - \frac{1}{\qty{102}{K}}\right)\right] = \mathrm{e}^{\qty{12.1}{}} = \qty{1.9}{}\times10^5. $$
Vậy 4000 s thành $7\times10^8$ s, tức là chừng hai mươi năm. Ở 50 K thì sẽ là hai tỉ năm.

*Nhìn lại.* Đây là quy tắc của nước đá ấm kéo dài rất xa vào vùng lạnh, và ở đó nó có thể sai. Nhưng độ lớn thì đã nói rõ. Một phòng thí nghiệm làm lạnh nước đá trong vài ngày. Ở đâu đó gần 100 K, các phân tử thua cuộc đua, và tinh thể giữ lấy cách mà nó đang có.
:::

## Một tinh thể có người giúp {#sec:lef-help}

Nước đá trong ngăn đá có bị kẹt không? Không. Ở 255 K, quy tắc của @ex:lef-how-long cho
$$ \qty{4000}{s}\times\exp\left[\qty{2970}{K}\left(\frac{1}{\qty{255}{K}} - \frac{1}{\qty{102}{K}}\right)\right] \approx \qty{0.0001}{s} $$
cho một lần quay, với $\varepsilon/k = 2970$ K ứng với ngọn đồi 0,256 eV. Mỗi phân tử quay hàng nghìn lần trong một giây, và tinh thể đi qua hết cách này đến cách khác. Sự mất trật tự này không phải là một lỗi của nước đá. Ở trên 72 K, nó *chính là* trạng thái cân bằng.

Ở dưới 72 K, trạng thái cân bằng sẽ là một thứ nước đá có trật tự, nhưng ở đó nước đá tinh khiết không có thời gian để tìm ra nó. Tinh thể có thể nhận sự giúp đỡ. Nếu trong nước có một vết potassium hydroxide (kali hiđroxit), các nguyên tử hydrogen di chuyển dễ hơn nhiều. Một tinh thể như thế tìm được trật tự khi người ta giữ nó trong lạnh. Khi nó ấm lên lại, nhiệt dung có một đỉnh nhọn ở 72 K, nơi trật tự tan vỡ [@kozliak2008]. Dạng có trật tự ấy tên là nước đá XI.

::: figure fig:lef-trace {fig=p6-09-helped-by-a-trace width=1}
Nước đá tinh khiết và nước đá có một vết potassium hydroxide, cả hai giữ ở gần 60 K. Vết ấy tạo ra một lỗi trong mạng. Lỗi đi được, và đường nối nào nó đi qua cũng đổi chiều mũi tên. Vẽ phẳng, không theo tỉ lệ.
:::

Nó làm việc thế nào? Ion hydroxide là một phân tử thiếu mất một nguyên tử hydrogen. Nó tạo ra một lỗi trong mạng, và lỗi là một cánh cửa (@sec:lef-faults). Một láng giềng quay mũi tên của mình, và bây giờ lỗi đã dời đi một chỗ. Từng bước một, nó đi xuyên qua tinh thể, và phía sau nó các mũi tên đã đổi. Hydroxide không bị tiêu hao. *Nó là một chất xúc tác cho trật tự của tinh thể.*

## Định luật thứ ba hứa điều gì? {#sec:lef-third-law}

::: law law:lef-third-law (Định luật thứ ba, nói bằng số cách) {lean="none: một mệnh đề về thiên nhiên, với số cách của Chương 1"}
Ở gần 0 K, entropy của một mẫu tiến đến
$$ S_0 = k\ln W_0, $$ {#eq:lef-third-law}
trong đó $W_0$ là số cách mà mẫu không còn đổi qua lại được nữa. Entropy bằng không chỉ khi còn đúng một cách. Một tinh thể luôn tìm được cách có năng lượng thấp nhất, và chỉ có một cách như thế, thì kết thúc ở số không.
:::

::: figure fig:lef-third-law {fig=p6-09-what-the-third-law-says width=1}
Hai tinh thể trên đường xuống 0 K. Tinh thể trên theo kịp và kết thúc với một cách. Tinh thể dưới dừng lại, và giữ lấy logarit của số cách.
:::

Điều này không vi phạm định luật thứ ba của P3 (@law:low-third-law). Định luật ấy nói về một tinh thể hoàn hảo, và ở đây bạn thấy "hoàn hảo" đòi hỏi gì: không phải một tinh thể trong suốt và đẹp đẽ, mà là *một cách*. Một viên nước đá là một tinh thể đẹp đẽ có $1{,}5^N$ cách.

Bạn có thể cãi lại. Một tinh thể nước đá ở 10 K nằm theo *một* cách của nó chứ không phải theo tất cả. Vậy sao entropy của nó lại không bằng không?

Hãy bắt đầu từ ngăn đá tủ lạnh. Ở 255 K, tinh thể đi qua hết cách này đến cách khác, và không ai nghi ngờ rằng cách nào cũng phải tính. Bây giờ làm lạnh nó. Ở gần 100 K, việc quay dừng lại. Nhưng ở chỗ dừng ấy không có nhiệt nào đi ra, và một cuốn sổ ghi theo nhiệt thì không thấy mất đi cách nào. Vậy ở 0 K, chúng vẫn còn trong entropy.

Bạn cũng nói được điều ấy mà không cần đến nhiệt. Entropy đếm những gì bạn không biết. Công thức "hãy làm lạnh nước đá" không nói nó dừng lại ở cách nào. Mười nghìn viên đá làm lạnh như nhau đã dừng lại ở mười nghìn cách. Hơi nước mà bạn làm ra từ chúng thì không còn dấu vết nào của chuyện ấy. Vậy một cuốn sổ muốn kết thúc ở hơi nước phải tính hết các cách.

::: figure fig:lef-which-remember {fig=p6-09-which-crystals-remember width=1}
Tám chất rắn và phần chúng giữ lại ở gần 0 K. Các giá trị đo được lấy từ [@kozliak2008; @feistel2006]. Khí cười có 6, mà hai cách thì không thể cho quá 5,76. Chỗ chênh là độ không chắc chắn của phép đo. Với ba chất có số không, phần chữ của chương này hoặc P3 cho biết lí do.
:::
