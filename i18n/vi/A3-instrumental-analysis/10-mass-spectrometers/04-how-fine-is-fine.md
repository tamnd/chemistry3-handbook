---
title: Sắc nét đến đâu là đủ?
source: content/A3-instrumental-analysis/10-mass-spectrometers/04-how-fine-is-fine.md
source_hash: 7a331944
translator: agent:vi-2026-12
reviewed_by: ""
---

## Khi nào hai ion là hai ngọn đồi {#sec:msp-two-hills}

Ngọn đồi nào cũng có bề rộng. Các ion cùng loại không đến hết trong cùng một nanô giây, và các thanh cho cả một khoảng nhỏ đi qua. Bạn đã biết con số dành cho điều này (@def:mas-resolving-power). Đó là khối lượng chia cho bề rộng của ngọn đồi ở nửa chiều cao:

$$ R = \frac{m/z}{\Delta(m/z)} . $$ {#eq:msp-resolution}

Lấy hai ion có cùng số nguyên 195. Một ion là caffeine mang proton, $\ce{C8H11N4O2+}$, với 195,0877. Ion kia có công thức $\ce{C9H15N4O+}$, với 195,1240. Nó ít hơn một O và nhiều hơn một $\ce{CH4}$. Nếu chỉ tính bằng số nguyên thì hai phần này nặng bằng nhau, 16 và 16. Thật ra chúng khác nhau 0,036.

::: figure fig:msp-one-hill-or-two {fig=a3-10-one-hill-or-two width=1}
Hai ion có lượng bằng nhau, cách nhau 0,036, tính cho ba giá trị của độ phân giải. Hai đường mảnh là từng ngọn đồi riêng, và đường đậm là cái mà thiết bị vẽ ra.
:::

Với $R = 1000$, một ngọn đồi ở 195 rộng 0,2. Bạn thấy một ngọn đồi ở chính giữa, và không có gì cho biết rằng ở đó có hai ion. Với 5000, nó rộng 0,039, và một chỗ lõm nhỏ bắt đầu hiện ra. Với 20 000, có hai ngọn đồi với một thung lũng sạch.

::: example ex:msp-seven-tenths (Đồng hồ phải tốt đến đâu?)
Caffeine bay mất 7,110 µs (@ex:msp-flight-of-caffeine). Nếu muốn độ phân giải là 5000, ngọn đồi của nó được phép rộng bao nhiêu tính theo *thời gian*?

Khối lượng tỉ lệ với bình phương của thời gian. Vì thế một thay đổi tương đối nhỏ của thời gian làm khối lượng thay đổi gấp đôi mức ấy:
$$ \frac{\Delta m}{m} = 2\,\frac{\Delta t}{t} , \qquad R = \frac{t}{2\,\Delta t} . $$
Từ đó $\Delta t = 7110/(2 \times 5000) = 0{,}71$ ns.

Mọi thứ làm các ion tản ra đều tính vào đây: cái cổng, cú đẩy, đầu dò và đồng hồ. Tấm gương ở @sec:msp-mirror đã bỏ đi 35 ns, và không có nó thì không thể nào đạt tới 0,7 ns.
:::

## Vị trí và bề rộng {#sec:msp-place-and-width}

*Độ phân giải* và *khối lượng chính xác* là hai điều khác nhau, và người ta hay lẫn lộn chúng. Bề rộng cho biết hai ion có hiện ra thành hai hay không. Vị trí cho biết chỗ giữa của một ngọn đồi nằm ở đâu, và ta tìm được nó chính xác hơn bề rộng rất nhiều. Trong bản ghi của caffeine ở năng lượng trung bình, độ phân giải được đặt là 7500. Khi ấy, ở 195 một ngọn đồi rộng khoảng 0,03 hoặc hẹp hơn. Thế nhưng vị trí được ghi là 195,0877, và đó đúng là giá trị tính toán đến từng chữ số [@eawagcaffeine].

Có một điều kiện. Ngọn đồi phải là của *một* ion. Nếu có ion thứ hai nấp trong đó, chỗ giữa nằm đâu đó ở khoảng giữa hai ion. Bạn nhận được bốn chữ số thập phân, và chúng sai. Màn hình không cảnh báo gì, trừ việc ngọn đồi có thể hơi rộng quá.

::: example ex:msp-a-place-between-two (Một con số đẹp mà vô ích)
Một ngọn đồi gồm 70 phần trăm caffeine (195,0877) và 30 phần trăm ion kia (195,1240), và thiết bị có $R = 1000$. Chỗ giữa của nó ở đâu?

Ở $0{,}7 \times 195{,}0877 + 0{,}3 \times 195{,}1240 = 195{,}0986$. Con số này lớn hơn mức đúng 0,011, tức là 56 phần triệu. Một thiết bị tìm được vị trí chính xác đến 3 phần triệu in ra 195,0986 mà không chút áy náy. Không công thức nào gần với caffeine khớp với số ấy, và cuộc tìm kiếm bắt đầu sai chỗ.
:::

## Điều mà không khối lượng nào cho biết được {#sec:msp-same-mass}

Bây giờ hãy cho thiết bị là hoàn hảo. Các ngọn đồi không có bề rộng, và mọi chữ số thập phân đều đúng. Khi ấy bạn biết công thức, nếu bạn biết phải tính đến những nguyên tố nào (@sec:mas-exact-mass). Thế bạn có biết đó là chất gì không?

::: figure fig:msp-same-mass-many-names {fig=a3-10-same-mass-many-names width=1}
Các chất trong bếp có chung một công thức. Khối lượng của chúng giống nhau đến mọi chữ số thập phân.
:::

Glucose và fructose có trong mật ong, còn galactose là một phần của đường sữa. Chúng có những nguyên tử giống nhau, 6 C, 12 H và 6 O, xếp theo thứ tự khác nhau. Chất tạo mùi chuối và một chất tạo mùi kẹo lê có chung công thức $\ce{C7H14O2}$ [@wikipediaester2026]. Khối lượng bằng nhau vì các nguyên tử giống nhau. Có thêm chữ số thập phân cũng không giúp gì. Đó là cùng một con số.

Vậy cái gì giúp được? Đường đi qua một cái cột (Chương 9), vì hai chất ra khỏi cột vào hai thời điểm khác nhau. Hoặc một cái búa: đập vỡ ion rồi xem các mảnh. Phần tiếp theo làm việc này.

::: check chk:msp-tells
Điền vào @fig:msp-check-what-mass-tells. Với mỗi hàng, hãy nói cuối cùng bạn biết được gì: một cái tên, một công thức, hay không biết cả hai.

1. Một vạch ở 195 từ bốn thanh.
2. Một ngọn đồi ở 195,0877 ± 0,0004, và không có gì khác.
3. Vẫn ngọn đồi ấy, và caffeine tinh khiết ra khỏi cột vào cùng thời điểm.
4. Một ngọn đồi ở 195,0877 rộng gấp đôi mọi ngọn đồi khác.
:::

::: figure fig:msp-check-what-mass-tells {fig=a3-10-check-what-mass-tells width=1}
Dùng cho @chk:msp-tells. Chép lại bảng và điền vào cột cuối.
:::

## Thanh, ống hay bẫy {#sec:msp-analysers}

Có một loại bộ phân tích thứ ba mà bạn sẽ hay gặp. Đó là một cái bẫy. Các ion bay vòng quanh một cái trục và dao động dọc theo trục, hàng nghìn lần. Điện tích của chúng tạo ra một dòng điện rất nhỏ trong thành bẫy, và từ dòng điện ấy thiết bị đọc ra *tần số* của dao động. Tần số thì đếm được rất chính xác, nếu bạn chờ đủ lâu. Các bản ghi về caffeine của ta đến từ một cái bẫy như thế.

::: figure fig:msp-analysers-side-by-side {fig=a3-10-analysers-side-by-side width=1}
Ba bộ phân tích đặt cạnh nhau. Các con số là những giá trị thường gặp, lấy từ các trang tổng quan [@wikipediamassspectrometry2026; @wikipediaorbitrap2026] và từ chương này. Một cái máy cụ thể có thể khác xa chúng.
:::

Loại nào tốt nhất? Chưa có nhiệm vụ thì câu hỏi này không có câu trả lời. Với một chất đã biết trong mười nghìn mẫu, bạn muốn một thứ rẻ và bền, chuyên theo dõi một ion: bốn thanh. Với một chất chưa biết, bạn cần mọi ion và khối lượng chính xác: một cái ống hoặc một cái bẫy. Với bẫy, bạn trả giá bằng thời gian. Muốn độ phân giải gấp đôi thì phải chờ lâu gấp đôi, mà ở cuối một cái cột thì sau vài giây chất đã đi mất.

Loại nào cũng cho bạn $m/z$, và loại nào cũng có những giới hạn nói trong phần này. Dù trả bao nhiêu tiền cũng không mua được một cái tên từ một khối lượng.
