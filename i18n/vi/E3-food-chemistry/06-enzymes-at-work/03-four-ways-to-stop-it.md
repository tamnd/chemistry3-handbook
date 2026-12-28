---
title: Bốn cách chặn nó
source: content/E3-food-chemistry/06-enzymes-at-work/03-four-ways-to-stop-it.md
source_hash: ec2d5ad6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đầu bếp vắt chanh lên đĩa trái cây trộn. Một cửa hàng bán táo cắt sẵn trong túi kín. Một nhà máy cho đậu đi qua hơi nước trước khi làm đông lạnh. Ở nhà, bạn cất nửa quả bơ còn lại vào tủ lạnh. Cả bốn đều muốn cùng một điều. *Mỗi người lấy đi của enzyme cái gì?*

::: figure fig:cut-four-ways {fig=e3-06-four-ways width=1}
Bốn cách, và điều mỗi cách lấy đi. Cách thứ nhất bỏ một bên ra ngoài. Cách thứ hai lấy đi tốc độ. Cách thứ ba và thứ tư chạm đến chính enzyme.
:::

## Không có oxygen {#sec:cut-no-oxygen}

Cách đơn giản nhất là không cho bên thứ ba vào. Lát táo nằm dưới nước thì hoá nâu chậm hơn, vì oxygen đi qua nước chậm hơn đi qua không khí rất nhiều, và vì nước chứa ít oxygen. Một tấm màng áp sát mặt cắt cũng làm như vậy, và một cái túi có nitrogen thay cho không khí cũng thế.

Điểm yếu của cách này thì rõ. Enzyme và phenol vẫn còn đó, và chúng chờ được. Không khí trở lại thì màu nâu cũng đến. Hơn nữa, tế bào của quả vẫn sống sau khi bị cắt. Hoàn toàn không có oxygen, nó chuyển sang một lối sống khác, và điều này có thể làm hỏng vị.

## Lạnh hơn {#sec:cut-cold}

Trong tủ lạnh mọi chuyện vẫn tiếp diễn, chỉ là chậm hơn. Chậm bao nhiêu? Điều này tuỳ vào năng lượng hoạt hoá, và bạn đã có công cụ để tính (@law:mad-ten-degrees).

::: example ex:cut-fridge (Tủ lạnh cho ta thêm bao nhiêu thời gian)
*Câu hỏi.* Sự hoá nâu của một lát táo có năng lượng hoạt hoá 50 kJ/mol. Ở 20 °C nó nhanh hơn ở 4 °C bao nhiêu lần? Lát trong phòng có một độ nâu nào đó sau 20 phút. Khi nào lát trong tủ lạnh có độ nâu ấy?

*Kế hoạch.* Hai nhiệt độ cách nhau 16 °C, vậy hãy lấy dạng tổng quát cho hai nhiệt độ (@der:fas-arrhenius-two-point): $\ln(k_2/k_1) = \frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$.

*Tính.* $\frac{1}{277{,}15}-\frac{1}{293{,}15} = 1{,}969\times10^{-4}$ mỗi kelvin. Nhân với $50\,000/8{,}314 = 6014$ K thì được 1,184, và $\mathrm{e}^{1{,}184} = 3{,}3$. Lát trong tủ lạnh cần $20 \times 3{,}3 = 65$ phút.

*Kiểm tra.* Với mười độ ở gần nhiệt độ phòng, năng lượng ấy cho hệ số 2,0. Với mười sáu độ, ta nghĩ sẽ được $2{,}0^{1{,}6} = 3{,}0$ hoặc hơn một chút. Khớp.

*Điều đó nghĩa là gì.* Tủ lạnh cho ta thêm một giờ, không phải một ngày. 50 kJ/mol là con số tròn do chúng tôi chọn. Chúng tôi không tìm thấy giá trị đo nào cho lát táo mà mình mở ra đọc được. Vậy hệ số cho quả táo của chính bạn là câu hỏi cho một bài thực hành, và @lab:cut-three-places là bài ấy.
:::

Ở 30 °C, cũng năng lượng ấy cho hệ số 2,0 so với trong phòng, vậy độ nâu ấy đến sau khoảng 10 phút. Đó là hai câu trả lời đầu tiên cho phần dự đoán.

## Nhiều acid hơn {#sec:cut-acid}

PPO làm việc tốt nhất ở giữa pH 5 và 7, còn dưới pH 3 thì nó hầu như không làm gì [@moon2020browning]. Nước chanh có pH hơn 2 một chút. Vậy một giọt nước chanh đi đến đâu thì chặn enzyme ở đó.

Acid làm gì? Nó đặt proton lên những nhóm cần phải không có proton, trước hết là các histidine đang giữ đồng. Và nó có thể làm lỏng cuộn gấp. Acid của chanh, citric acid (axit xitric), còn giữ được đồng, nên có thể nó đến được enzyme bằng hai con đường.

Nước chanh có con đường thứ ba, và con đường này thuộc về một phân tử khác. Hãy nhìn kĩ nó, vì nó làm việc theo một lối khác hẳn mọi thứ còn lại.

## Trả lại electron {#sec:cut-vitamin-c}

Vitamin C là chất dễ cho electron (@sec:rdx-ring). Khi gặp một o-quinone, nó cho quinone hai electron và hai ion hydrogen. Quinone lại là diphenol, không màu như trước. Vitamin C bị dùng hết trong việc này.

::: figure fig:cut-pays-back {fig=e3-06-vitamin-c-pays-back width=1}
Một bánh xe quay vòng. Enzyme làm quinone từ diphenol. Vitamin C làm diphenol từ quinone. Chừng nào còn vitamin C thì chưa có màu. Oxygen và vitamin C đi vào, nước và vitamin C đã dùng đi ra.
:::

Vậy vitamin C *không* chặn enzyme. Enzyme vẫn làm hết tốc độ, và có người đi theo sau lau dọn. Khi phần vitamin C cuối cùng đã hết, quinone ở lại, và màu nâu bắt đầu như thể chưa từng có gì ở đó. Người ta đã đo điều này với enzyme của khoai tây. Không có vitamin C thì màu tăng ngay từ đầu. Có vitamin C thì màu đợi, và có càng nhiều vitamin C thì đợi càng lâu [@jiang2021ascorbic].

::: example ex:cut-ascorbic (Nó còn trắng được bao lâu?)
*Câu hỏi.* Trong lớp ướt trên một mặt cắt, mỗi phút enzyme làm ra 0,020 mmol quinone cho mỗi lít. Lớp này có 0,10 mmol/L vitamin C. Khi nào màu bắt đầu? Nếu có nhiều gấp đôi thì sao?

*Kế hoạch.* Một phân tử vitamin C đưa một quinone trở lại. Vậy nó bị dùng đi với đúng tốc độ quinone được làm ra. Hãy chia.

*Tính.*
$$ t = \frac{\qty{0.10}{}\ \mathrm{mmol/L}}{\qty{0.020}{}\ \mathrm{mmol/(L\,min)}} = \qty{5.0}{}\ \mathrm{min}. $$
Với 0,20 mmol/L thì là 10 min.

*Kiểm tra.* Đơn vị là phút. Kho gấp đôi mà dùng vẫn thế thì thời gian gấp đôi.

*Điều đó nghĩa là gì.* Thời gian lát táo còn trắng tỉ lệ với lượng vitamin C, chừng nào tốc độ của enzyme không đổi. Sau thời gian ấy, màu nâu tăng nhanh đúng như lẽ ra nó đã tăng trước đó. Vitamin C cho thêm thời gian, và không thay đổi gì khác. Tốc độ và lượng ở đây là những con số tròn do chúng tôi chọn.
:::

::: figure fig:cut-white-time {fig=e3-06-white-time width=0.95}
Màu theo thời gian với bốn lượng vitamin C, tính bằng các con số của ví dụ. Các đường cong có cùng hình dạng, và đường sau bắt đầu muộn hơn đường trước. Mô hình bỏ qua chuyện chính enzyme cũng có thể hỏng dần.
:::

::: check chk:cut-lemon
::: figure fig:cut-check-lemon {fig=e3-06-check-lemon width=1}
Ba lát sau một giờ. A không được cho gì. B được cho nước chanh ngay. C để yên nửa giờ rồi mới được cho nước chanh.
:::

1. Trong @fig:cut-check-lemon, vì sao C vẫn nâu hơn B dù cả hai có cùng thứ nước ấy ở trên?
2. Có người rắc bột vitamin C tinh khiết lên một lát, và người khác cho giấm lên một lát khác. Lát nào dễ hoá nâu *đột ngột* sau một lúc lâu chờ đợi?
3. Lượng enzyme trong lớp ướt nhiều gấp đôi so với @ex:cut-ascorbic. Bây giờ 0,10 mmol/L vitamin C dùng được bao lâu?
:::

## Một hợp chất của lưu huỳnh và cái giá của nó {#sec:cut-sulfite}

*Sulfite* chặn sự hoá nâu tốt hơn phần lớn các chất khác. Nó lấy quinone đi, và nó chạm đến cả enzyme. Suốt một thời gian dài, người ta dùng nó cho rau trộn và trái cây cắt sẵn.

Với một số người, nó là mối nguy. *Một số người bị hen phản ứng với sulfite trong thức ăn, và họ có thể bị thiếu không khí.* Trong một nghiên cứu, các nhà nghiên cứu thử với tám người bị hen mà người ta đã biết là phản ứng với nó. Bốn người trong số đó thở yếu đi sau khi ăn rau diếp có sulfite. Những người kia không phản ứng với món nào cả, vậy món ăn và con người đều có vai trò [@taylor1988sulfite]. Năm 1986, Hoa Kì chấm dứt việc dùng sulfite cho trái cây và rau sống [@moon2020browning]. Ở những chỗ còn được phép, chẳng hạn trong rượu vang, nhãn phải ghi tên nó kể từ một lượng nhỏ. Ở Hoa Kì, đó là 10 phần trong một triệu [@ttbsulfites2025]. Không bài thực hành nào của cuốn sách này dùng sulfite, và nó không phải là thứ để thử trong bếp.

## Phá hình dạng {#sec:cut-heat}

Cách cuối cùng chấm dứt enzyme mãi mãi. Cái túi của nó chỉ có chừng nào chuỗi còn cuộn gấp. Nhiệt mở cuộn gấp ra (@def:fld-denaturation), và sáu histidine rời xa nhau. Khi lát táo nguội lại, enzyme không trở lại.

::: definition def:cut-blanching (Sự chần) {lean="none: một định nghĩa"}
**Sự chần** là việc đun nóng rau hoặc trái cây trong thời gian ngắn bằng nước nóng hoặc hơi nước, rồi làm nguội nhanh. Mục đích đầu tiên của nó là lấy đi hình dạng của các enzyme trước khi thức ăn được làm đông lạnh, sấy khô hoặc đóng hộp.
:::

Các nhà máy làm ở 70 đến 100 °C, và thời gian thì tuỳ loại và kích thước của các miếng [@wikipediablanching2026]. Cái giá là vitamin và các phân tử nhỏ khác đi vào nước. Chần không phải là một cách bảo quản thức ăn. Nó không giết hết vi sinh vật, và nó không thay được cái lạnh, cũng không thay được đồ hộp (@sec:hur-ten-times). Ở đây bạn tìm thấy lí do của nó, không phải lời hướng dẫn.

*Sao không chỉ làm âm ấm thôi?* Bây giờ mới thú vị. Một nhóm làm ấm nước táo đục. Ở 45 đến 55 °C, hoạt tính của PPO *tăng lên*, có khi đến 65 phần trăm [@buckow2009]. Một nhóm khác tìm thấy điều gần như thế ở 60 đến 70 °C: sau mười phút, hoạt tính bằng 1,8 lần hoạt tính của nước táo tươi. Chỉ khi thời gian dài hơn hoặc nước táo nóng hơn thì nó mới giảm, và ở 80 °C, sau một lúc hầu như chẳng còn gì [@murtaza2018]. Đun nửa vời có thể đánh thức enzyme thay vì chặn nó. Một phần enzyme nằm trong quả ở dạng ngủ, và một ít hơi ấm hay một ít áp suất mở nó ra.

Vậy cùng một hơi ấm vừa giúp vừa phá. Làm sao tính được chỗ hai điều ấy bằng nhau? Đó là câu hỏi của @sec:cut-hill. Trước đó là một enzyme mà ai cũng bắt gặp được lúc nó đang làm việc.

| Cách | Nó lấy đi cái gì | Enzyme có mất không? | Về sau thì sao |
| --- | --- | --- | --- |
| không có oxygen | một bên | không | nâu khi không khí trở lại |
| lạnh | tốc độ | không | nâu, chỉ là muộn hơn |
| acid | điện tích đúng trong túi | một phần | vẫn nhạt chừng nào còn đủ chua |
| vitamin C | sản phẩm, không phải enzyme | không | nâu khi nó đã dùng hết |
| nhiệt | hình dạng | có | không còn nâu do enzyme nữa |
