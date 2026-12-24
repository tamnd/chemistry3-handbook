---
title: Phân tử lạ kéo nó xuống
source: content/F2-laboratory-practice-and-safety/10-is-it-pure/02-a-stranger-lowers-it.md
source_hash: 20f0f7a8
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại mép tinh thể, nơi hai dòng gặp nhau: những phân tử rời đi, và những phân tử trở về. Bây giờ cứ năm phân tử của chất lỏng thì cho một phân tử là phân tử lạ, rồi nhìn lại. @fig:mel-stranger đặt hai trường hợp cạnh nhau. Điều gì đã thay đổi?

::: figure fig:mel-stranger {fig=f2-10-stranger-in-the-melt width=1}
Mép của tinh thể nằm dưới chất lỏng của nó. Mũi tên càng dày thì trong một giây càng có nhiều phân tử đi qua. (a) Mọi phân tử của chất lỏng đều thuộc loại dựng nên tinh thể. (b) Cứ năm phân tử thì có một phân tử lạ.
:::

Trong tinh thể thì không có gì. Nó vẫn làm từ những phân tử ấy, ở những chỗ ngồi ấy, và chúng rời đi thường xuyên như trước. Đó là mũi tên đỏ trong hình, và nó bằng nhau ở hai bên. Nhưng trong năm phân tử từ chất lỏng đi xuống thì một phân tử có hình dạng không đúng. Nó không tìm được chỗ nào vừa nên quay đi. Vậy dòng trở về tinh thể chỉ còn bốn phần năm so với trước.

Hai dòng không còn bằng nhau nữa. Số rời đi nhiều hơn số trở về, và tinh thể nhỏ lại, ở đúng nhiệt độ mà trước đó nó đứng yên. Muốn dừng việc này thì phải làm nguội ống. Khi lạnh hơn, ít phân tử rời đi hơn, và ở một nhiệt độ thấp hơn nào đó hai dòng lại bằng nhau. Đó là nhiệt độ nóng chảy mới. Các nhà hoá học gọi chuyện này là **sự hạ nhiệt độ nóng chảy** (sách cũ gọi là sự hạ điểm nóng chảy).

Phân tử lạ không tấn công tinh thể, và nó không cần phải nóng, có tính acid hay mạnh mẽ. Nó chỉ đứng vướng đường. Nó chiếm một phần chỗ trong chất lỏng, và nó chỉ làm có thế.

## Chất lỏng có nhiều cách sắp xếp hơn {#sec:mel-more-ways}

Cũng điều ấy, ta có thể nói bằng cách đếm. Một tinh thể của một loại phân tử chỉ xếp được theo một cách: chỗ ngồi nào cũng nhận cùng một loại phân tử. Với chất lỏng có vài phân tử lạ thì có nhiều cách, vì các phân tử lạ có thể đứng chỗ này hoặc chỗ kia. @fig:mel-more-ways đếm các cách ấy cho mười chỗ.

::: figure fig:mel-more-ways {fig=f2-10-more-ways-in-the-melt width=0.8}
Mười chỗ, và từ không đến bốn phân tử lạ đứng vào đó. Các cột cho thấy các phân tử lạ có bao nhiêu cách đứng. Dưới mỗi cột là một trong các cách ấy.
:::

Một phân tử lạ có mười cách, hai phân tử có 45 cách. Một giọt thật có nhiều chỗ hơn mười rất nhiều, và các con số của nó không cuốn sách nào in nổi, nhưng chiều thì vẫn thế. Cái gì có nhiều cách sắp xếp hơn thì ta gặp nó thường xuyên hơn. @sec:why-log-of-ways ở Tập P2 làm điều này thành một đại lượng, gọi là entropy, và chỉ ra cách cân nó với nhiệt nóng chảy. Ở đây chỉ cần nói rằng các phân tử lạ cho chất lỏng một lợi thế so với tinh thể, nên chất lỏng thắng ở một nhiệt độ mà trước đó nó không có cơ hội nào.

## Nhiệt độ hạ bao xa? {#sec:mel-how-far}

Khi có ít phân tử lạ, câu trả lời là một đường thẳng.

::: law law:mel-lowering (Phân tử lạ làm hạ nhiệt độ nóng chảy) {lean="none: một định luật cho chất lỏng lí tưởng, cách suy ra nó ở Tập P2, và một cách ngắn là một bài tập của chương này"}
Một chất rắn nóng chảy ở nhiệt độ $T_0$ khi nó tinh khiết, và để nóng chảy thì một mol cần nhiệt $\Delta H$. Khi phần lỏng của nó chứa một phần mol nhỏ $x$ là phân tử lạ thì tinh thể cuối cùng biến mất ở một nhiệt độ thấp hơn, và độ hạ là
$$ T_0 - T = \frac{R\,T_0^2}{\Delta H}\, x. $$ {#eq:mel-lowering}
Điều này đúng khi các phân tử lạ trộn lẫn với phần lỏng và không đi vào tinh thể.
:::

Ở đây $R$ là hằng số khí, và $T_0$ phải tính bằng kelvin. Hãy để ý xem trong công thức không có gì: tên của chất lạ. Nó nặng, mạnh hay lớn đến đâu cũng không quan trọng. Chỉ số phân tử của nó đáng kể. Phân số đứng trước $x$ là của chất rắn đang nóng chảy. Chất rắn cần ít nhiệt để nóng chảy thì hạ nhiều, và chất rắn cần nhiều nhiệt thì hạ ít.

::: example ex:mel-benzoic (Hai trên một trăm)
Benzoic acid có $T_0 = \qty{395.5}{K}$ và $\Delta H = \qty{18.0}{kJ/mol}$ [@linstrom2026]. Mỗi phần trăm phân tử lạ làm điểm cuối của khoảng nóng chảy hạ bao nhiêu?

Hệ số là
$$ \frac{R\,T_0^2}{\Delta H} = \frac{\const[4]{R} \times (\qty{395.5}{K})^2}{\qty{18000}{J/mol}} = \qty{72.3}{K}. $$
Một phần trăm là $x = 0{,}01$, và nó lấy đi 0,72 K. Hai phần trăm lấy đi 1,4 K, năm phần trăm 3,6 K, và mười phần trăm 7,2 K.

Đường thẳng chỉ tốt khi các con số nhỏ. Định luật đầy đủ, có một logarit ở chỗ của $x$, cho 0,7; 1,5; 3,7 và 7,5 K. Khi ấy tinh thể cuối cùng mất ở 121,6; 120,9; 118,7 và 114,9 °C. Cả hai đều có trong @fig:mel-fall. Cho đến khoảng năm phần trăm, chỗ lệch nhau nhỏ hơn mức bạn đọc được ở một cái ống.
:::

::: figure fig:mel-fall {fig=f2-10-fall-with-strangers width=0.8}
Điểm cuối của khoảng nóng chảy của benzoic acid. Đường liền là định luật có logarit, đường nét đứt là @eq:mel-lowering.
:::

Đó là câu trả lời cho câu hỏi ở đầu chương. Khi cứ một trăm phân tử có hai phân tử lạ thì tinh thể cuối cùng mất ở 121 °C. Phần lớn mọi người đoán nhiều hơn. Một độ rưỡi có vẻ chẳng là bao với một chất rắn mà cứ năm mươi phân tử lại có một phân tử sai, và nó cho bạn biết phải cẩn thận với nhiệt kế đến mức nào.

Bạn cũng có thể đọc định luật từ phải sang trái.

::: example ex:mel-how-pure (Tinh khiết đến mức nào?)
Một mẫu benzoic acid trong ở 120,9 °C chứ không phải ở 122,4 °C. Bao nhiêu trong đó không phải là benzoic acid?

Nhiệt độ đã hạ 1,5 K, và mỗi phần trăm tốn 0,72 K, vậy phần lỏng chứa 1,5/0,72 = 2,1 phần trăm phân tử lạ. Tức là cứ 100 phân tử thì có 2. Bạn không biết chúng là gì, và cũng không biết khối lượng của chúng. Nếu chúng nhẹ thì phần khối lượng của chúng nhỏ hơn 2 phần trăm, còn nếu chúng nặng thì lớn hơn.

*Chỗ nào còn nghi ngờ?* Định luật chỉ thấy những phân tử lạ trộn lẫn với phần lỏng và ở ngoài tinh thể. Trong mẫu có thể còn những thứ khác ẩn nấp. Vậy câu trả lời là "ít nhất hai phần trăm".
:::

## Cái gì không tính, và cái gì tính gấp đôi {#sec:mel-what-counts}

Có ba loại chất bẩn thoát khỏi định luật. Cát là một loại: nó không tan trong phần lỏng, các hạt của nó nằm ở đáy ống, và các tinh thể bên cạnh nóng chảy như thể không có ai ở đó. Chỉ có điều giọt lỏng không bao giờ trong. Loại thứ hai là chất lạ vừa với tinh thể. Một phân tử có hình dạng gần như thế có thể chiếm một chỗ ngồi, và khi ấy nó vắng mặt trong phần lỏng, thậm chí có thể làm nhiệt độ nóng chảy tăng lên. Dược điển Nhật Bản đo độ tinh khiết của thuốc qua sự nóng chảy, và nêu cả hai trường hợp này là giới hạn của phương pháp. Sách ấy cũng đòi hỏi mẫu có ít hơn khoảng 2 phần trăm chất lạ [@jp2016, pp. 70 and 71]. Loại thứ ba đã đi mất trước lúc cuối, vì nó sôi và bay đi trong khi ống ấm lên.

Có một loại khác thì đáng kể hơn bạn tưởng.

::: example ex:mel-water-counts (Chỉ hơi ướt một chút)
Có người vội và đem thử 2,00 g benzoic acid còn chứa 0,03 g nước, tức là 1,5 phần trăm khối lượng. Phần mol của nước là bao nhiêu?

Benzoic acid có 122,1 g/mol, nên ở đó có 2,00/122,1 = 0,0164 mol. Nước có 18,0 g/mol, và 0,03 g nước là 0,0017 mol. Trong tất cả các phân tử, phần
$$ x = \frac{\qty{0.0017}{}}{\qty{0.0164}{} + \qty{0.0017}{}} = \qty{0.09}{} $$
là nước. Tính theo khối lượng thì nước là 1,5 phần trăm, tính theo số phân tử thì là 9 phần trăm, vì phân tử nước nhẹ đến thế (@fig:mel-water-light). Nếu toàn bộ chỗ nước này ở lại trong phần lỏng thì điểm cuối của khoảng nóng chảy hạ hơn 6 độ. Trong một cái ống hở, một phần nước bay đi, và không ai biết là bao nhiêu, nên con số thu được không nói gì về chất rắn. Vì thế người ta sấy khô bột trước khi làm nó nóng chảy.
:::

::: figure fig:mel-water-light {fig=f2-10-water-is-light width=0.8}
Cùng một mẫu ướt, đếm theo hai cách. Định luật hỏi cột thứ hai, tức là số phân tử.
:::

Bản thân nước cũng là một chất rắn nóng chảy được, nên nó theo định luật này như mọi chất khác. Muối rải trên đường là trường hợp nhiều người biết nhất. @fig:mel-road cho thấy một con đường ở −3 °C.

::: figure fig:mel-road {fig=f2-10-salt-on-ice-cousin width=1}
Một con đường ở −3 °C. Muối cùng với băng tạo ra một ít nước muối, và khi chạm vào nước muối thì băng nóng chảy ở dưới 0 °C. Các lớp vẽ dày hơn thật rất nhiều.
:::

Băng cần 6,01 kJ/mol để nóng chảy ở 273,15 K [@feistel2006, table 19], nên hệ số của nó là 103 K. Muốn giữ cho mặt đường ướt ở −3 °C thì nước phải chứa 3 phần trăm hạt lạ. Muối có lợi thế ở đây: nó tách thành các ion, và ion nào cũng được tính. Một đơn vị sodium chloride mang đến hai hạt lạ. Đường ăn thì mỗi phân tử mang đến một, mà phân tử của nó nặng gấp sáu lần một đơn vị muối, nên một gam muối làm được việc của gần mười hai gam đường. Bạn có thể thử điều này trong bài thực hành của chương, với một cốc nước đá và một cái thìa.

## Giọt đầu tiên, và một hỗn hợp nóng chảy cùng một lúc {#sec:mel-first-drop}

Từ đầu đến giờ, chúng ta nhìn tinh thể cuối cùng. Còn lúc bắt đầu thì sao?

Khi giọt nhỏ xíu đầu tiên hiện ra, gần như toàn bộ benzoic acid vẫn còn rắn. Các phân tử lạ không ở trong tinh thể. Tất cả đều ở trong giọt ấy, chen chúc bên nhau. Trong giọt này chúng không phải là 2 phần trăm. Chúng có thể là 40 phần trăm, và vì thế giọt có thể lỏng ở 86 °C. Khi ống ấm lên, thêm benzoic acid nóng chảy và làm chúng loãng ra, từng bước một, cho đến lúc cuối thì tinh thể cuối cùng nổi trong phần lỏng có 2 phần trăm. @fig:mel-first-and-last theo dõi điều này cho mọi lượng phân tử lạ đến 10 phần trăm.

::: figure fig:mel-first-and-last {fig=f2-10-first-drop-and-last-crystal width=0.8}
Benzoic acid với một chất rắn thứ hai, cinnamic acid, làm chất lạ. Đường trên là điểm cuối của khoảng nóng chảy. Đường giữa cho thấy lúc một phần năm của mẫu đã lỏng. Đường đứt là giọt đầu tiên, mà không ai thấy khi có ít phân tử lạ. Tính bằng định luật đầy đủ.
:::

Dải nằm giữa hai đường phía trên là thứ bạn gọi là khoảng nóng chảy. Nó khép lại ở bên trái, nơi chất rắn tinh khiết, và mở ra rất nhanh. Vì thế bề rộng của khoảng là một dấu hiệu tinh hơn điểm cuối của nó. Với 2 phần trăm phân tử lạ, điểm cuối mới xê dịch 1,5 K mà khoảng đã rộng 6 K.

Trong hình còn có một đường nét đứt không quan tâm có bao nhiêu phân tử lạ. Giọt đầu tiên hiện ra ở 86 °C, dù có một phần trăm hay mười phần trăm. Đó là nhiệt độ thấp nhất mà ở đó hai chất rắn có thể cùng lỏng, và nó có tên: nhiệt độ eutectic. @fig:mel-sharp-mixed cho thấy nó từ đâu ra. Khi thêm cinnamic acid, benzoic acid hạ xuống từ bên trái. Khi thêm benzoic acid, cinnamic acid hạ xuống từ bên phải. Hai đường ấy thế nào cũng phải gặp nhau.

::: figure fig:mel-sharp-mixed {fig=f2-10-sharp-can-be-mixed width=0.8}
Benzoic acid và cinnamic acid theo mọi tỉ lệ, tính bằng định luật đơn giản nhất. Phía trên các đường liền thì tất cả đều lỏng. Phía dưới đường nét đứt thì tất cả đều rắn. Ở giữa là tinh thể trong chất lỏng.
:::

Và đây là một cái bẫy. Giả sử hỗn hợp có đúng thành phần của điểm gặp nhau, 42 phần trăm cinnamic acid. Giọt đầu tiên hiện ra ở 86 °C, và tinh thể cuối cùng cũng mất ở 86 °C. Hỗn hợp nóng chảy cùng một lúc, gọn như một chất rắn tinh khiết. Một hỗn hợp như thế gọi là hỗn hợp [eutectic]{.idx}. Vậy khoảng hẹp không chứng minh được chất rắn tinh khiết. Điều gì làm lộ hỗn hợp? Nhà hoá học nghiền một phần của nó với một ít benzoic acid tinh khiết. Thứ bột mới lệch khỏi điểm gặp nhau, và khoảng của nó mở lên phía trên. Một chất rắn tinh khiết thì làm ngược lại, vì chất lạ nào cũng kéo điểm cuối của nó xuống.

::: check chk:a-stranger-lowers-it
1. Benzoic acid chứa 3 phần trăm chất lạ. Tinh thể cuối cùng mất ở nhiệt độ nào?
2. Cũng benzoic acid ấy chứa 3 phần trăm bột thuỷ tinh mịn và không có gì khác. Bây giờ tinh thể cuối cùng mất ở nhiệt độ nào, và bạn thấy gì trong ống?
3. Hai chất rắn đều nóng chảy ở 400 K. Một chất cần 15 kJ/mol để nóng chảy, chất kia cần 30 kJ/mol. Với một phần trăm phân tử lạ, chất nào hạ nhiều hơn, và nhiều hơn bao nhiêu?
4. Một mẫu có 2 phần trăm phân tử lạ được làm nóng chảy, để nguội cho rắn lại, rồi làm nóng chảy lần nữa. Khoảng thứ hai có tốt hơn khoảng thứ nhất không?
:::

Mẹo cuối cùng, cố ý thêm một thứ vào, không chỉ là một cái mẹo. Từ đầu đến giờ, chất lạ là chất bẩn. Đến mục sau, nó trở thành dụng cụ, và hai cái lọ lấy lại được nhãn.
