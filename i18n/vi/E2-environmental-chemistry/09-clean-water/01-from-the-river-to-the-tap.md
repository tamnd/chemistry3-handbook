---
title: Từ con sông đến cái vòi
source: content/E2-environmental-chemistry/09-clean-water/01-from-the-river-to-the-tap.md
source_hash: 5f9e5c9c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Con đường của nước {#sec:tap-way}

Hãy đi theo một lít nước. Nó ra khỏi con sông cùng với lá cây, đất sét, mầm bệnh, chất nâu từ cây cỏ cũ, muối và không khí. Ở đầu kia, nó chảy vào cốc của bạn. Ở giữa là một nhà máy nước, và phần lớn nhà máy lấy nước sông đều làm cùng vài việc theo cùng một thứ tự [@wikipediawaterpurification2026].

::: figure fig:tap-flow-sheet {fig=e2-09-flow-sheet width=1}
Con đường qua một nhà máy lấy nước từ sông. Bên trên mỗi hộp là việc được làm, bên dưới là thứ ở lại. Hình vẽ theo thứ tự thường gặp. Nhà máy thật có thể bỏ bớt hoặc thêm bước, và chúng tôi không ghi lượng nào.
:::

1. *Lưới chắn.* Một tấm lưới giữ lại cành cây, lá và cá.
2. *Muối.* Người ta khuấy vào nước một muối của nhôm hoặc của sắt. Trong những phút sau đó, các hạt nhỏ vốn không bao giờ chìm sẽ dính vào nhau và lớn dần thành những bông xốp. Các bông ấy có tên là *bông cặn*.
3. *Lắng.* Trong một bể rộng và lặng, bông cặn chìm xuống. Nước trong chảy đi ở phía trên.
4. *Cát.* Nước thấm qua một lớp cát. Thứ gì quá nhỏ để lắng thì bị giữ lại ở đó. Trên lớp cát thường có thêm một lớp carbon, và nó giữ lại những chất có mùi.
5. *Chlorine.* Nó giết những mầm bệnh đã lọt qua, hoặc làm chúng không sinh sôi được nữa. Một ít chlorine ở lại trong nước và cùng đi qua các đường ống.

Sau đó nước chờ trong một bể có nắp, để chlorine có đủ thời gian, và máy bơm đẩy nước vào thành phố.

Nước ngầm có một câu chuyện khác. Nó đã đi qua cát suốt nhiều năm, và thiên nhiên đã làm các bước 1 đến 4. Một nhà máy như thế có thể chỉ là một ngôi nhà nhỏ với một máy bơm và một ngọn đèn. Chúng ta chọn con sông, vì ở đó bạn thấy đủ mọi thứ.

Các bể là những cái hộp theo nghĩa của @def:wdg-box. Nước trong bể luôn được thay mới, còn mực nước không đổi. Đây là một trạng thái dừng: vào bao nhiêu thì ra bấy nhiêu, và không có gì đứng yên.

::: example ex:tap-residence (Nước ở trong bể bao lâu?)
Một thành phố do chúng tôi tự nghĩ ra có 50 000 người, và mỗi người dùng 200 lít một ngày. Bể lắng của nhà máy chứa 1500 m³. Một lít nước ở trong đó bao lâu?

Trước hết hãy đoán: một cái bể bằng nửa bể bơi, cho cả một thành phố. Nghe như chỉ vài phút.

Phép tính. Dòng nước là $50\,000 \times 0{,}200 = 10\,000$ m³ một ngày, tức là 417 m³ một giờ. Vậy $\tau = 1500/417 = 3{,}6$ giờ.

*Điều này có nghĩa là:* nước có chưa đến một buổi chiều để bùn của nó chìm xuống. Hãy giữ con số này cho Mục 2, vì đất sét không nhanh như thế.
:::

## Đếm theo luỹ thừa của mười {#sec:tap-powers}

Không bước nào lấy đi *tất cả* mầm bệnh. Nó lấy đi một phần, và phần ấy gần một đến mức phần trăm trở nên bất tiện. 99 phần trăm, 99,9 phần trăm và 99,99 phần trăm trông giống nhau. Nhưng trong một nghìn mầm bệnh, sau chúng còn lại 10, 1 và 0,1. Vậy hãy nhìn vào phần *còn lại*, và đếm theo luỹ thừa của mười.

::: example ex:tap-powers (Một nghìn còn lại bao nhiêu?)
Trong một lít nước sông có 1000 mầm bệnh cùng một loại. Các con số là tự nghĩ ra. Bước thứ nhất lấy đi 99 phần trăm, còn bước thứ hai lấy đi 99,99 phần trăm của những gì đến với nó. Còn lại bao nhiêu?

Trước hết hãy đoán: gần như không còn gì.

Phép tính. Sau bước thứ nhất còn $1000 \times 0{,}01 = 10$. Sau bước thứ hai còn $10 \times 0{,}0001 = 0{,}001$.

*Điều này có nghĩa là:* một mầm bệnh trong một nghìn lít. Các phần *còn lại* thì nhân với nhau, $10^{-2} \times 10^{-4} = 10^{-6}$, nên các số mũ cộng với nhau. Vì vậy người ở nhà máy nước nói "hai bậc" và "bốn bậc", rồi cộng thành sáu.
:::

Các cơ quan quản lí cũng đếm như vậy. Ở Hoa Kỳ, một nhà máy dùng nước sông phải lấy đi hoặc làm mất hoạt tính 99,9 phần trăm kí sinh trùng *Giardia* và 99,99 phần trăm virus. Quy tắc này ở trên trang của EPA, đọc vào tháng 12 năm 2026 [@epadrinking2026]. Đó là ba bậc và bốn bậc, tính cho mọi bước cộng lại.

Phép tính còn cho một bài học thứ hai. Hai bước 99 phần trăm làm được nhiều hơn một bước 99,9 phần trăm. Và nếu một bước hỏng thì bước kia vẫn còn. Một nhà máy nước là một dãy cửa, chứ không phải một bức tường dày.

## Bước nào lấy thứ gì? {#sec:tap-which-step}

::: figure fig:tap-what-each-step-takes {fig=e2-09-what-each-step-takes width=1}
Bốn loại khách trong nước, và bốn bước. Dấu đầy: bước này sinh ra để dành cho vị khách ấy, và phần lớn bị giữ lại. Dấu nửa: một phần bị giữ lại. Dấu rỗng: khách đi qua. Đây là bản tóm tắt của chúng tôi từ bài đọc của chương này, không phải một phép đo.
:::

Trước hết hãy đọc @fig:tap-what-each-step-takes theo hàng. Không hàng nào chỉ có dấu đầy. Rồi hãy đọc theo cột. *Bùn* đi cùng muối, bể lắng và cát. *Mầm bệnh* đi một phần cùng với bùn, vì chúng bám vào các hạt và bị giữ trong bông cặn, và những mầm bệnh cuối cùng gục trước chlorine. *Chất nâu* của lá cũ đi cùng bông cặn và carbon. Còn cột cuối cùng thì rỗng: *muối tan và nitrate* đi qua nhà máy như thể nhà máy không có ở đó.

Bây giờ bạn trả lời được câu hỏi ở phần dự đoán. Bỏ *cát* thì nước đục. Ai cũng thấy, và đó là một mối nguy, vì mầm bệnh nấp giữa các hạt. Bỏ *carbon* thì người ta phàn nàn về mùi vị. Bỏ *chlorine* thì không con mắt nào và không cái lưỡi nào tìm ra lỗi. Nước trông vẫn thế, và uống còn ngon hơn. Chỉ máy đo mới thấy, và vì lí do này, nhà máy đo chlorine của mình suốt ngày. Nếu các cửa khác vẫn giữ được thì không có chuyện gì. Nếu không, người ta ngã bệnh, và phải nhiều ngày sau bác sĩ mới nhận ra một quy luật. Lỗi nguy hiểm nhất là lỗi mà không ai thấy được.

Vì vậy nhà máy đo suốt ngày và không chờ lời phàn nàn. Một trong những chuông báo tốt nhất của nó lại rất đơn giản. *Độ đục* của nước, tức là các hạt trong nước làm tán xạ bao nhiêu ánh sáng, được đo không ngừng. Ở Hoa Kỳ, độ đục của nước đã lọc chỉ được tới 0,3 đơn vị trong 95 của 100 mẫu [@epadrinking2026]. Một vẩn đục mà không mắt nào thấy được là dấu hiệu rằng cát đang để lọt hạt, và khi ấy mầm bệnh cũng lọt.

::: check chk:tap-step
@fig:tap-check-step vẽ một nhà máy thiếu một bước.

1. Bước nào thiếu? Người trong thành phố sẽ thấy hoặc nếm thấy gì?
2. Một bước lấy đi 90 phần trăm mầm bệnh, và có ba bước như thế nối nhau. Trong 1000 mầm bệnh còn lại bao nhiêu?
3. "Nhà máy lấy đi 99,9 phần trăm mầm bệnh, vậy nước gần như vô trùng." Bạn phải hỏi gì trước khi có thể đồng ý?
:::

::: figure fig:tap-check-step {fig=e2-09-check-step width=1}
Dùng cho @chk:tap-step. Một nhà máy có một chỗ trống. Hình vẽ.
:::
