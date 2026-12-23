---
title: Sôi mà không mất gì
source: content/F2-laboratory-practice-and-safety/06-heat-cold-and-stirring/03-boil-and-lose-nothing.md
source_hash: f9ea706d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nồi nước sôi một giờ không đậy vung thì cuối cùng chỉ còn một nửa. Đậy vung lại, và những giọt nước đọng dưới vung rồi rơi trở xuống. Có vung, bạn giữ được phần lớn nước, và người nấu ăn không cần hơn thế.

Nhà hoá học thì phải giữ lại tất cả. Chất lỏng có thể là ethanol hoặc ethyl acetate, và phần bay ra thì cháy được, hoặc làm nhức đầu, hoặc làm dung dịch đặc lên. Nó phải sôi sáu giờ. Mà bình thì không được đóng kín, như bạn sẽ thấy. Cái vung nào để hở mà vẫn không cho gì thoát ra?

## Một cái ống lạnh {#sec:bat-cold-tube}

Đó là một cái ống đứng trên bình và có thành lạnh. Hơi từ chất lỏng bay lên, chạm vào thành ống, trao nhiệt đi rồi lại thành chất lỏng. Các giọt chảy xuống, trở về bình. Đầu trên của ống để hở, mà không có gì thoát ra, vì hơi không lên được đến đó.

::: definition def:bat-reflux (Hồi lưu) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chất lỏng được **đun hồi lưu** khi nó sôi và hơi của nó ngưng tụ trong một ống lạnh ở phía trên bình rồi chảy trở về bình. Ống lạnh ấy gọi là *ống sinh hàn*.
:::

Ống sinh hàn thường dùng là một ống thuỷ tinh nằm trong một ống khác rộng hơn. Hơi ở ống trong, còn nước chảy qua khoảng giữa hai ống. Hơi và nước không bao giờ gặp nhau, chỉ có nhiệt đi qua vách ngăn. Trong @fig:bat-reflux-parts bạn thấy cả bộ dụng cụ.

::: figure fig:bat-reflux-parts {fig=f2-06-reflux-parts width=1}
Một chất lỏng đang đun hồi lưu. Bình và ống sinh hàn mỗi thứ có một cái kẹp riêng, và đầu trên để hở.
:::

Chừng ấy là bao nhiêu nhiệt? Phép tính này cho thấy nước lạnh phải làm việc gì.

::: example ex:bat-condenser (Công việc của một ống sinh hàn)
Trong một chiếc bình, 25 mL nước sôi thành hơi trong mười phút, và toàn bộ hơi ngưng tụ rồi chảy về. Ống sinh hàn lấy đi bao nhiêu nhiệt, và nó cần bao nhiêu nước làm lạnh, nếu nước này được phép ấm lên 5 K?

Làm bay hơi một gam nước ở 100 °C cần 2257 J [@pubchem2026, compound 962]. Khi hơi ngưng tụ, đúng chừng ấy nhiệt lại thoát ra. Với 25 g:
$$ q = \qty{25}{g} \times \qty{2257}{J/g} = \qty{56400}{J} = \qty{56.4}{kJ}. $$
Mười phút là 600 s, nên công suất là $56400/600 = \qty{94}{W}$.

Một lít nước làm lạnh ấm lên 5 K thì mang theo $1000 \times 4{,}18 \times 5 = \qty{20900}{J}$. Trong một phút, ống sinh hàn phải tống đi $94 \times 60 = \qty{5640}{J}$, tức là cần 0,27 L nước. Đó là một dòng nước mảnh, mỗi phút một cốc.
:::

Việc của thành ống được vẽ trong @fig:bat-vapour-up-drops-down.

::: figure fig:bat-vapour-up-drops-down {fig=f2-06-vapour-up-drops-down width=1}
Thành của ống sinh hàn, phóng to rất nhiều. Bên trái, hơi bay lên. Ở thành ống, hơi thành chất lỏng và chảy xuống, còn nhiệt của nó đi qua thuỷ tinh vào nước làm lạnh. Các hạt không vẽ theo tỉ lệ.
:::

Một dòng mảnh là đủ, chảy mạnh hơn cũng không ích gì. Dù vậy, một vòi nước chảy suốt ngày thì cộng lại cũng nhiều. Chỉ một ống sinh hàn có thể dùng hơn 13 000 gallon trong một năm, khoảng 50 000 L [@i2sl2026]. Vì vậy nhiều phòng thí nghiệm bây giờ dùng ống sinh hàn làm lạnh bằng không khí trong phòng, hoặc cho cùng một lượng nước chạy vòng mãi.

## Nước vào ở dưới, ra ở trên {#sec:bat-water-in-below}

Ống sinh hàn có hai nhánh ngắn để lắp ống mềm. Nước lạnh vào ở nhánh *dưới* và ra ở nhánh trên. Người mới học hay làm ngược lại, và họ có lí do: nước tự rơi xuống, nên cho vào ở trên thì dễ hơn.

Hãy nghĩ cho đến cùng. Nước vào ở trên sẽ chảy dọc theo một bên rồi ra ở dưới, nhanh đúng bằng lúc nó vào. Thế là khoảng trống quanh ống trong không bao giờ đầy. Một phần của thành ống có không khí ở phía sau, mà không khí thì hầu như không lấy nhiệt. Nếu nước vào ở dưới, nó chỉ ra được sau khi đã làm đầy cả khoảng trống. Khi ấy phần nào của thành ống cũng có nước ở phía sau. @fig:bat-water-in-below vẽ hai trường hợp.

::: figure fig:bat-water-in-below {fig=f2-06-water-in-below width=1}
Cùng một lượng hơi, hai lần. Ở (b), phần lớn vỏ ngoài chứa không khí, nên hơi phải lên cao hơn thì mới thành chất lỏng hết. Độ cao của hai vòng ngưng là vẽ ra, không phải đo được.
:::

Còn một điều thứ hai phải để ý, và nó chẳng liên quan gì đến hoá học. Ống mềm được đẩy vào thuỷ tinh và chỉ bám nhờ ma sát. Áp suất trong đường ống của toà nhà thay đổi trong ngày, và khi nó thay đổi, một ống mềm có thể tuột ra. Trong một phòng thí nghiệm ở Washington, D.C., một trận ngập như thế đã tốn 27 000 đô la. Ở Đại học Pennsylvania, chuyện tương tự với ống sinh hàn từng xảy ra khoảng bốn tháng một lần [@i2sl2026]. Vì vậy ống mềm được giữ bằng cái kẹp nhỏ hoặc dây thép, và thỉnh thoảng có người nhìn vào chỗ nước thoát.

## Vòng ngưng {#sec:bat-ring}

Làm sao biết nhiệt như thế là vừa? Bạn có thể đếm giọt. Nhìn vào ống sinh hàn thì dễ hơn.

Ở phần dưới, thành trong ướt và các giọt chảy xuống. Lên cao hơn thì thành khô. Giữa hai phần có một ranh giới, khi thì rõ, khi thì khó thấy, và nó gọi là *vòng ngưng*. Từ vòng ngưng trở xuống, thành ống đang bận: mỗi xentimét lấy một phần hơi, và đến vòng ngưng thì phần hơi cuối cùng đã hết.

Vòng ngưng ra sao nếu bể nóng hơn? Mỗi giây có nhiều hơi bay lên hơn. Mỗi xentimét thành ống vẫn chỉ lấy chừng ấy hơi, nên hơi cần nhiều xentimét hơn. Vòng ngưng leo lên. Nếu nó đến đầu trên thì ống sinh hàn đã hết sức, và phần hơi thừa ra đi vào phòng.

Vậy độ cao của vòng ngưng cho biết bao nhiêu phần của ống sinh hàn đang làm việc. Nó nên đứng ở một phần ba dưới cùng. Nếu nó lên quá nửa ống thì phải giảm nhiệt [@nichols2026reflux]. Trong @fig:bat-reflux-ring bạn so sánh được ba công suất, còn @fig:bat-three-views-reflux nhìn vào bên trong vòng ngưng.

::: figure fig:bat-reflux-ring {fig=f2-06-reflux-ring width=1 interactive=reflux-ring}
Nhiệt yếu, nhiệt vừa và nhiệt quá mạnh. Trong hình vẽ này, mỗi xentimét của ống sinh hàn lấy 10 W, và ống dài 30 cm. Cả hai con số là do chúng tôi chọn.
:::

::: figure fig:bat-three-views-reflux {fig=f2-06-three-views-reflux width=1}
Vòng ngưng nhìn theo ba cách. Dưới đường đứt nét ở (b) là hơi nước, và nó thành chất lỏng ở thành ống. Phía trên là không khí. Các hạt không vẽ theo tỉ lệ.
:::

Nếu chẳng có vòng ngưng nào thì hoặc chất lỏng chưa sôi hẳn, hoặc hơi thoát ra ở đâu đó bên dưới, có lẽ qua chỗ nối giữa bình và ống sinh hàn. Với một chất lỏng cháy được, đó là chỗ tệ nhất, vì bếp điện nằm ngay bên dưới. Thêm một lí do để kẹp *cả* bình lẫn ống sinh hàn, và để nhìn lại chỗ nối trước khi bật nhiệt.

## Chất lỏng tự giữ nhiệt độ {#sec:bat-holds}

Bây giờ đến phần hay nhất. Hãy nhìn nhiệt kế trong bình khi bể ấm dần. Nó leo lên, và khi chất lỏng sôi thì nó dừng lại. Bạn cho bể nóng thêm 10 độ hay 30 độ, nhiệt kế vẫn đứng yên. Chỉ có vòng ngưng trong ống sinh hàn di chuyển.

Phần nhiệt thêm vào đi đâu? Vào hơi. Trong ví dụ vừa rồi, 94 W biến 25 mL chất lỏng thành hơi trong mười phút. Công suất gấp đôi cho lượng hơi gấp đôi, và không thêm một độ nào. Nồi khoai của bạn cũng thế: nước sôi sùng sục thì khoai cũng không chín sớm hơn. @fig:bat-boiling-holds-the-temperature vẽ điều đó cho một cái bể tăng nhiệt hai bậc.

::: figure fig:bat-boiling-holds-the-temperature {fig=f2-06-boiling-holds-the-temperature width=1}
Một ví dụ tính ra, không phải phép đo: 250 g nước trong bình, đặt trong một bể dầu lên đến 120 °C rồi sau đó 140 °C. Cứ chênh nhau một kelvin thì có 5 W đi qua thuỷ tinh. Một ống sinh hàn đưa hơi trở về. Bình giữ nguyên 100 °C, và chênh lệch gấp đôi thì cho lượng hơi gấp đôi.
:::

Với nhà hoá học, đây là một món quà. Muốn giữ một cái bể ở 78 °C suốt sáu giờ thì cần một cảm biến và một bộ điều khiển, và từ @sec:bat-sensor bạn đã biết chúng hỏng ra sao. Ethanol đang sôi thì tự nó ở 78 °C, chừng nào trong bình còn ethanol, mà việc ấy đã có ống sinh hàn lo. Vì thế người ta thường chọn nhiệt độ bằng cách chọn dung môi.

| Dung môi | Sôi ở | Điểm chớp cháy |
| --- | --- | --- |
| acetone | 56 °C | −18 °C |
| hexane | 69 °C | −22 °C |
| ethyl acetate | 77 °C | −4 °C |
| ethanol | 78 °C | 12 °C |
| nước | 100 °C | không có |
| acetic acid | 118 °C | 39 °C |

Đây là các giá trị ở áp suất thường [@pubchem2026, compounds 180, 8058, 8857, 702, 962 and 176]. Một hỗn hợp hay một dung dịch thì sôi ở chỗ khác, và trên núi cao thì chất nào cũng sôi ở nhiệt độ thấp hơn.

Hãy so sánh hai cột số. Trong các chất lỏng này, chất nào cháy được cũng sôi ở rất xa phía trên điểm chớp cháy của nó. Vậy khi đun hồi lưu, lúc nào cũng có đủ hơi cho một đám cháy, và giữa hơi ấy với căn phòng chỉ có một bức thành lạnh mang một vòng ngưng. Vì thế bể không được nóng đến mức làm hơi bốc cháy, vì thế người ta làm việc này trong tủ hút, và vì thế phải có người ở đó khi nó sôi. Trong @fig:bat-solvent-sets-the-heat, điều ấy là chiều dài của các đường đứt nét.

::: figure fig:bat-solvent-sets-the-heat {fig=f2-06-solvent-sets-the-heat width=1}
Điểm sôi (chấm đặc) và điểm chớp cháy (vòng rỗng) của sáu dung môi, lấy từ bảng. Nước không có điểm chớp cháy. Với bốn chất, vòng rỗng nằm bên trái một căn phòng ấm.
:::

## Để hở ở trên {#sec:bat-open}

Người mới học thấy đầu hở của ống sinh hàn và muốn đậy một cái nút lên đó, để hoàn toàn không mất gì. Trong chương này, đây là sai lầm duy nhất có thể làm mảnh thuỷ tinh văng khắp phòng.

Khí ấm lên thì chiếm nhiều chỗ hơn, và chất lỏng đang sôi thì tạo ra ngày càng nhiều khí. Trong một bộ dụng cụ có chỗ hở, lúc đầu một ít không khí đi ra, và áp suất vẫn bằng áp suất trong phòng. Trong một bộ đóng kín, áp suất tăng mà không dừng, và thuỷ tinh vỡ ở chỗ yếu nhất. Điểm sôi cũng tăng theo áp suất, nên không còn gì giữ nhiệt độ nữa, và phần hay nhất cũng mất luôn. @fig:bat-open-to-the-air có áp suất tính cho nước.

::: figure fig:bat-open-to-the-air {fig=f2-06-open-to-the-air width=1}
Cùng một bộ dụng cụ, để hở và đóng kín. Đường cong ở (c) tính cho nước cùng với không khí ở phía trên, bị đóng kín ở 20 °C và ấm lên theo chất lỏng. Ở 100 °C, áp suất là 2,3 bar và còn tăng tiếp.
:::

Quy tắc thì ngắn. Cái gì đang đun thì phải hở ra không khí ở một chỗ nào đó. Nếu không được để không khí ẩm vào, nhà hoá học lắp lên ống sinh hàn một ống đựng chất làm khô, hoặc cho một dòng khí khô chảy chậm qua và có lối ra. Chương 11 có những thứ này. Lối ra thì luôn còn đó.

Lúc kết thúc, bể hạ xuống trước. Nước trong ống sinh hàn chảy tiếp cho đến khi bình chỉ còn âm ấm, vì chất lỏng còn sôi thêm một lúc. Nếu bình bỗng sôi quá mạnh, nhà hoá học cũng làm theo thứ tự ấy. @fig:bat-stop-list cho thấy cái gì dừng và cái gì chạy tiếp.

::: figure fig:bat-stop-list {fig=f2-06-stop-list width=1}
Dành cho một chiếc bình đang đun mà sôi quá mạnh. Nếu một phản ứng đã mất kiểm soát thì không ai đứng trước tủ hút để làm những việc này: mọi người rời khỏi phòng, báo cho những người khác và gọi người đến giúp.
:::

::: check chk:boil-and-lose-nothing
1. Vòng ngưng đứng ở nửa chiều cao của ống sinh hàn và đang leo lên chậm. Điều đó nói gì với bạn, và nhà hoá học làm gì?
2. Ethyl acetate đang đun hồi lưu. Bể đi từ 95 °C lên 105 °C. Nhiệt độ trong bình, số giọt trong một phút và vòng ngưng thay đổi thế nào?
3. Nước vào ở nhánh trên. Ống sinh hàn vẫn lạnh, ít nhất là ở một bên. Vì sao như thế chưa đủ?
4. Một thí nghiệm được ghi là "một giờ ở 80 °C". Dung môi nào trong bảng gần với nhiệt độ đó, và bạn sẽ hỏi điều gì trước khi dùng nó?
:::

Sôi là một cách để giữ nhiệt độ. Dưới nhiệt độ phòng thì trên bàn không có gì sôi. Nhưng có thứ tan chảy.
