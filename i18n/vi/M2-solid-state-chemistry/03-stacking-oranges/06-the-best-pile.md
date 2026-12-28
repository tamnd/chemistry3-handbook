---
title: Đống tốt nhất
source: content/M2-solid-state-chemistry/03-stacking-oranges/06-the-best-pile.md
source_hash: 7e1813b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bảy mươi bốn phần trăm, trong vô số phiên bản. Có đống nào làm tốt hơn không? Và vì sao một lọ đậu không bao giờ đến gần con số ấy?

## Một lời khẳng định phải chờ {#sec:ccp-proved}

::: proposition prop:ccp-kepler (Đống tốt nhất) {lean="none: chứng minh dài cả một bài báo cùng hàng gigabyte dữ liệu máy tính, ở đây chỉ dẫn nguồn chứ không trình bày"}
Không đống nào gồm những quả bóng bằng nhau lấp được quá $\pi/\sqrt{18} = 0{,}7405$ không gian, dù có trật tự hay không. [@hales2017]
:::

Hãy đọc lại mấy chữ cuối. Với những đống *có* trật tự, tức là có một ô mạng lặp lại với một quả bóng ở trong, Carl Friedrich Gauss đã có chứng minh năm 1831. Phần khó là "hay không". Một đống không có trật tự thì không có ô mạng, nên chẳng có gì để tính. Biết đâu có một mớ lộn xộn khôn ngoan nào đó chứa được nhiều hơn một chút. Làm sao loại trừ mọi mớ lộn xộn cùng một lúc?

Năm 1953, László Fejes Tóth chỉ ra rằng chỉ cần một số hữu hạn phép tính. Hữu hạn, nhưng quá nhiều cho một con người. Thomas Hales đi theo đường này và công bố một chứng minh vào tháng 8 năm 1998. Nó gồm 250 trang ghi chép và 3 gigabyte chương trình và dữ liệu (@fig:ccp-kepler-to-computer).

::: figure fig:ccp-kepler-to-computer {fig=m2-03-kepler-to-computer width=1}
Bốn trăm năm từ một lời khẳng định đến chứng minh của nó [@wikipediakeplerconjecture2026; @hales2017].
:::

Mười hai người phản biện đọc nó trong nhiều năm. Năm 2003 họ báo rằng họ chắc chắn 99 phần trăm, và rằng họ không kiểm tra được hết mọi phép tính. Với một chứng minh thì đó là một lời phán xét lạ. Vậy Hales bắt đầu một công việc thứ hai: viết chứng minh bằng một ngôn ngữ mà bước nào cũng nhỏ đến mức một chương trình kiểm tra được. Phần lõi của chương trình như thế thì ngắn, nên người ta đọc được nó. Bước cuối cùng xong ngày 10 tháng 8 năm 2014, và bài báo ra năm 2017.

## Vì sao khó đến thế {#sec:ccp-why-hard}

Có một lí do đơn giản khiến lời khẳng định này không hiển nhiên. *Ở từng chỗ nhỏ thì có cách tốt hơn.*

Đặt ba quả bóng lên bàn và quả thứ tư vào chỗ trũng. Đây là nhóm bốn quả khít nhất. Nối các tâm lại, bạn được một hình tứ diện. Các quả bóng lấp 78 phần trăm của nó, hơn 74. Vậy ta muốn lấp cả không gian bằng những hình tứ diện như thế, và Kepler sẽ sai.

Không làm được. Hãy đặt các hình tứ diện quanh một cạnh chung. Mỗi hình chiếm một góc 70,5°. Năm hình được 352,6°, mà trọn vòng là 360°. Còn lại một khe 7,4°, quá nhỏ cho hình thứ sáu. Ai xếp khít ở chỗ này thì gặp khe hở ở chỗ kia. Đống tốt nhất không có những nhóm bốn quả tốt nhất ở mọi nơi. Nó trộn các hình tứ diện với những hốc rộng hơn, và Chương 4 nhìn vào cả hai loại.

Vậy một quả bóng lăn vào chỗ tốt gần nhất thì không giúp dựng nên đống tốt nhất. Đó cũng là lí do cho mục tiếp theo.

## Những đống không có trật tự {#sec:ccp-no-order}

Hãy đổ các quả bóng vào một cái lọ. Không ai xếp chúng cả. Cái lọ đầy đến đâu?

::: figure fig:ccp-pour-and-shake {fig=m2-03-pour-and-shake width=1}
Phần được lấp của những quả bóng không ai xếp, ghi thành khoảng [@wikipediarandomclosepack2026; @song2008]. Bên phải là đống tốt nhất, để so sánh.
:::

Điều đó tuỳ vào cách bạn đổ (@fig:ccp-pour-and-shake). Những quả bóng chìm từ từ trong một chất lỏng có thể dừng lại ở 0,56. Bóng đổ vào thì đến 0,61 hay 0,62. Rồi bạn lắc, và cái đống lún xuống, rồi lún chậm dần, và ở gần 0,64 thì nó dừng.

Vì sao dừng ở đó mà không đến 0,74? Mỗi quả bóng đã tìm được một chỗ mà hàng xóm giữ lấy nó. Muốn đi tiếp thì nhiều quả bóng phải nhích cùng một lúc, mà lắc thì đẩy chúng về mọi hướng. Đống chặt hơn có tồn tại, và trong lọ không có gì chỉ đường đến đó.

Một lí thuyết năm 2008 tính được hai đầu cho những quả bóng không có trật tự: 53,6 phần trăm cho đống xốp nhất mà còn đứng vững, và 63,4 phần trăm cho đống chặt nhất [@song2008]. Các phép đo cho chừng 55, và từ 63 đến 64.

## Một con số nổi tiếng không có nghĩa rõ ràng {#sec:ccp-no-sharp}

Con số 0,64 có một cái tên, *xếp chặt ngẫu nhiên*. Hãy nhìn kĩ cái tên ấy. "Ngẫu nhiên" nghĩa là càng ít trật tự càng tốt. "Chặt" nghĩa là càng đầy càng tốt. Điều nào được ưu tiên?

Hãy lấy một đống 0,64 và lắc nó thật kiên nhẫn. Những nhóm bóng nhỏ xếp thành lớp. Phần được lấp tăng lên 0,65, rồi 0,66. Nó còn ngẫu nhiên không? Kém đi một chút. Không có tiếng chuông nào reo ở điểm nào cả. Năm 2000, Salvatore Torquato và các đồng nghiệp nói rằng không thể định nghĩa rõ ràng trạng thái này, vì bước nào làm đống đầy hơn cũng có thể trả bằng một chút trật tự [@torquato2000].

::: figure fig:ccp-order-against-fill {fig=m2-03-order-against-fill width=1 interactive=order-against-fill}
Một bản đồ các đống, do chúng tôi vẽ theo ý của Torquato và các đồng nghiệp. Hình dạng của vùng chỉ là hình phác, và chỉ những phần được đánh dấu mới là con số. Dọc theo mép trên, một đống vừa đầy hơn vừa đều đặn hơn cùng một lúc.
:::

Họ đề nghị một câu hỏi khác. Hãy chỉ nhìn những đống *bị kẹt*, tức là không quả bóng nào nhích được. Trong số ấy, đống nào có ít trật tự nhất? Câu hỏi này có câu trả lời (@fig:ccp-order-against-fill). Muốn trả lời, trước hết bạn phải nói mình đo trật tự bằng cách nào. Rồi bạn tính được.

Trong khoa học, chuyện này xảy ra nhiều hơn bạn tưởng. Một con số đã được đo nhiều lần và lần nào cũng ra gần như nhau. Như thế vẫn chưa cho biết nó là con số *của cái gì*.

## Kẹo làm tốt hơn bóng {#sec:ccp-sweets}

Còn một điều bất ngờ nữa. Hãy ép dẹt các quả bóng thành hình những viên kẹo sô-cô-la có vỏ đường. Đổ chúng ra rồi lắc. Có thể bạn nghĩ sẽ có nhiều không khí hơn, vì hình dạng lạ thì khó nằm gọn.

Sự thật thì ngược lại. Những viên kẹo ấy lấp 68 đến 71 phần trăm, không có chút trật tự nào, và những vật khác có dạng quả trứng đến gần 74 [@donev2004]. Vì sao? Một quả bóng xoay thì vẫn ở nguyên chỗ, và chẳng được lợi gì. Một vật dẹt có thể xoay rồi lách vào khe hở. Vậy nó cần nhiều hàng xóm hơn mới bị kẹt: khoảng 10 thay vì 6 (@fig:ccp-sweets-fill-better).

::: figure fig:ccp-sweets-fill-better {fig=m2-03-sweets-fill-better width=1}
Mặt cắt qua hai đống do chúng tôi mô phỏng, một đống bóng và một đống bóng ép dẹt. Phần được lấp và số hàng xóm chạm vào nhau lấy từ phần tóm tắt của một bài báo năm 2004 [@donev2004].
:::

Bây giờ hãy xếp những gì mục này cho bạn vào ba cái hộp. *Đã chứng minh*: không đống nào gồm những quả bóng bằng nhau đầy hơn 0,7405. *Đo được*: bóng đổ và lắc thì dừng ở 0,6 đến 0,64. *Không định nghĩa rõ được*: "xếp chặt ngẫu nhiên". Trong sách, cả ba loại câu có thể nghe y như nhau.

::: check chk:the-best-pile
1. Gauss có một chứng minh năm 1831, và Hales đưa ra một chứng minh năm 1998. Chứng minh sau thêm được điều gì?
2. Năm hình tứ diện để lại một khe 7,4° quanh một cạnh. Vì sao điều này giúp cho sự lộn xộn và cản trở trật tự?
3. Một bài báo viết "độ chặt của xếp chặt ngẫu nhiên: 0,6366". Bạn sẽ hỏi tác giả điều gì?
:::
