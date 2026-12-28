---
title: Cái gì làm thức ăn hỏng
source: content/E3-food-chemistry/11-preserving/01-what-spoils-a-food.md
source_hash: 73eba20c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quả táo có vết cắt màu nâu, ổ bánh mì có đốm xanh, chiếc bánh quy mềm và chai dầu có mùi sơn cũ: cả bốn đều "hỏng rồi". Nhưng đã có bốn chuyện khác nhau xảy ra. Muốn giữ được thức ăn, trước hết bạn phải biết mình đang chống lại chuyện nào.

## Bốn nguyên nhân, bốn dấu hiệu {#sec:hur-four-causes}

*Vi sinh vật* sống trên thức ăn. Vi khuẩn, nấm men và nấm mốc ăn nó và để lại trong đó những sản phẩm của mình: acid, khí, chất nhầy, màu, và đôi khi cả chất độc. Chúng bắt đầu từ vài tế bào rồi thành rất nhiều. Chúng cần nước, thức ăn và độ ấm thích hợp.

*Enzyme* là dụng cụ của cây hay con vật, và chúng vẫn làm việc khi cây đã bị cắt hay con vật đã chết (@def:enz-enzyme). Một enzyme của quả táo gắn oxygen vào vài loại phân tử của quả, và chất màu nâu sinh ra. Enzyme không sinh sôi. Mặt cắt hoá nâu trong vài phút, và nhiệt chặn được việc ấy, vì enzyme là protein và sẽ mở ra (@def:fld-denaturation).

*Không khí* mang oxygen đến. Oxygen gắn vào chất béo ở những chỗ yếu, lúc đầu chậm rồi nhanh dần. Chương 7 nói về chuyện này (@sec:oil-not-a-microbe). Chẳng có ai sống ở đó, nên khô ráo cũng không giúp được gì.

*Nước* đến hoặc đi. Bánh quy để trong không khí ẩm thì mềm, còn ổ bánh mì thì cứng. Trong bốn nguyên nhân, thường nó ít hại nhất. Nhưng nó có thể mở cửa cho nguyên nhân thứ nhất.

::: figure fig:hur-four-causes {fig=e3-11-four-causes width=1}
Bốn nguyên nhân, kèm dấu hiệu bạn nhìn thấy, tốc độ và cái chặn chúng. Các thời gian chỉ là con số thô.
:::

Hàng cuối của @fig:hur-four-causes là kế hoạch cho phần còn lại của chương. Hãy xem bốn cột khác nhau đến đâu. Nhiệt giúp chống vi sinh vật và enzyme, nhưng làm không khí tác động nhanh hơn. Gói kín không có oxygen giúp chống không khí và nấm mốc. Nó không chặn những vi sinh vật sống không cần oxygen, và một trong số đó là loài nguy hiểm nhất.

## Từ một đến một triệu {#sec:hur-doubling}

Vì sao vi sinh vật đáng kể hơn ba nguyên nhân kia nhiều đến thế? Vì chúng nhiều lên. Một tế bào chia đôi, và thành hai. Rồi thành bốn, rồi thành tám. Trong thức ăn ấm và ướt, một vi khuẩn nhanh có thể làm việc ấy trong khoảng 20 phút. Chúng ta lấy con số này làm mô hình, và gọi thời gian cho một lần nhân đôi là $t_2$.

Sau $n$ lần nhân đôi, một tế bào đã thành $2^n$ tế bào. Mười lần nhân đôi là 1024, tức gần một nghìn lần. Hai mươi lần nhân đôi là một triệu.

$$ N = N_0 \cdot 2^{t/t_2} $$ {#eq:hur-doubling}

::: figure fig:hur-doubling {fig=e3-11-doubling width=1}
Sự tăng trong mô hình cứ 20 phút nhân đôi một lần, bắt đầu từ 10 tế bào. Bên trái, trên thang thường, suốt nhiều giờ dường như chẳng có gì xảy ra. Bên phải, trên thang luỹ thừa của mười, đó là một đường thẳng ngay từ phút đầu.
:::

Hai phía của @fig:hur-doubling cho thấy cùng những con số ấy. Bên trái, thức ăn dường như vẫn tốt cho đến giờ thứ năm, rồi đường cong dựng lên như bức tường. Bên phải, bạn thấy ở giờ thứ năm chẳng có gì đặc biệt cả. Đường ấy vẫn đi lên từ đầu. Đó là cái thang ta cần trong chương này, và nó là thang của logarit (@sec:the-logarithm-of-a-quantity).

::: example ex:hur-doubling (Chậm hai giờ)
**Chậm một chút thì có sao không?** *Một thức ăn có 100 tế bào của một loài vi khuẩn trong mỗi gam. Trong mô hình, chúng nhân đôi cứ sau 20 phút. Sau 2 giờ có bao nhiêu, và sau 6 giờ? Và kết quả sẽ ra sao nếu lúc đầu mỗi gam thức ăn chỉ có 10 tế bào?*

*Lời giải.* Hai giờ là 6 lần nhân đôi, $2^6 = 64$, nên có 6400 tế bào trong một gam. Sáu giờ là 18 lần nhân đôi, $2^{18} = 262\,000$, nên có $2{,}6 \times 10^7$. Nếu lúc đầu có 10 tế bào thì lần nào cũng ít hơn mười lần: 640 và $2{,}6 \times 10^6$.

*Kiểm tra.* Lúc đầu ít hơn mười lần thì được thêm khoảng thời gian để 10 thành 100. Đó là $\log_2 10 = 3{,}3$ lần nhân đôi, tức 66 phút, và không hơn. Khởi đầu sạch thì có ích, nhưng không có ích được lâu. Tế bào thật còn cần một thời gian để làm quen rồi mới chia đôi, và chúng ngừng lại khi thức ăn cạn hoặc chua. Mô hình bỏ qua cả hai điều ấy.
:::

## Những kẻ không để lộ dấu hiệu {#sec:hur-no-sign}

Bây giờ là điểm quan trọng nhất của mục này. Có thể bạn nghĩ rằng thức ăn hỏng thì tự nó cho bạn biết. Mũi bạn giỏi tìm ra một số vi sinh vật, và đó phần lớn là những loài làm hỏng thức ăn mà không gây hại cho người. Chúng phân nhỏ protein và chất béo, và những phân tử nhỏ có mùi mạnh bay ra. Chúng ồn ào.

Những loài làm người ta đổ bệnh thì thường im lặng. Vài trăm tế bào *Salmonella* trong thức ăn là quá ít để làm nó đổi khác. *Listeria monocytogenes*, từ đây gọi là *Listeria*, sinh sôi được trong cái lạnh của tủ lạnh [@wikipedialisteria2026], nơi phần lớn những loài làm hỏng thức ăn đều chậm chạp. Còn *Clostridium botulinum* tạo ra một chất độc mà bạn không thể nhìn, ngửi hay nếm ra [@cdcbotulism2026]. Vậy "nó thơm mà" là bản báo cáo về những loài làm hỏng thức ăn. Nó không nói gì về các loài kia.

::: figure fig:hur-check-who {fig=e3-11-check-who-did-it width=1}
Dùng cho câu tự kiểm tra 1. Bốn thức ăn và điều người ta đã nhìn thấy.
:::

Vì thế các cơ quan quản lí thực phẩm không hỏi cái mũi. Họ hỏi ba điều khác: lúc đầu trong thức ăn có thể có bao nhiêu, người ta đã làm gì với nó, và nó đã để bao lâu ở nhiệt độ nào. Ở mục sau, ta đưa câu hỏi thứ hai trong ba câu ấy thành một con số.

::: check chk:what-spoils-a-food
1. Hãy nhìn @fig:hur-check-who. Nguyên nhân nào hợp với mỗi thức ăn trong bốn thứ, và dấu hiệu nào cho bạn biết?
2. Trong mô hình của @eq:hur-doubling, một thức ăn có 1000 tế bào trong một gam sau 3 giờ. Lúc đầu có bao nhiêu?
3. Một gói phô mai cắt lát được nạp khí không có oxygen. Điều đó làm chậm nguyên nhân nào trong bốn nguyên nhân, và nguyên nhân nào thì không?
4. "Tôi đã ngửi miếng giăm bông, và nó còn tốt." Bây giờ người này biết điều gì, và không biết điều gì?
:::
