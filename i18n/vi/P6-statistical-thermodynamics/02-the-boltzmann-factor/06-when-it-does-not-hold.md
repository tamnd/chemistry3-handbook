---
title: Khi nào thừa số không đúng
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/06-when-it-does-not-hold.md
source_hash: c560bb9d
translator: agent:vi-2026-12
reviewed_by: ""
---

Thừa số này ngắn đến nỗi người ta viết nó ra mà không nghĩ ngợi. Có bốn điều làm hỏng được nó. Nhìn lại những gì đã đi vào phép đếm, bạn sẽ tìm ra từng điều.

## Kho quá nhỏ {#sec:bol-small-store}

Ta đã nói rằng trước và sau khi trả, kho có cùng một nhiệt độ. Một cái kho gồm hai hay năm phân tử không làm được thế. @fig:bol-small-store so sánh phép đếm đầy đủ với thừa số.

::: figure fig:bol-small-store {fig=p6-02-small-store-fails width=1}
Tỉ lệ của một phân tử có 0 đến 4 gói, với các kho 2, 5 và 20 chỗ. Cột: phép đếm đầy đủ, một gói cho mỗi chỗ. Đường: thừa số Boltzmann, ở đây là một phần hai cho mỗi bậc.
:::

Với một kho hai chỗ, phân tử không có gói nào trong 40 % số cách, còn thừa số nói là 50 %. Nó không bao giờ có được bốn gói, vì chỉ có ba gói. Với hai mươi chỗ thì là 48,8 % thay cho 50 %. Kho nhỏ không chỉ có trong trò chơi. Một phân tử vừa nhận năng lượng từ một cú va chạm là cái kho cho chính các liên kết của mình, mà số liên kết thì không nhiều. Ở P4, bạn đã đếm trường hợp này, với mười phần năng lượng trên năm cái lò xo (@der:alo-springs). Ở đó, xác suất đi theo một luỹ thừa của $1 - E_0/E$ chứ không theo hàm mũ.

Phải làm gì: trở lại @law:bol-store và đếm cái kho. Định luật ấy đúng với kho cỡ nào cũng được.

## Mẫu chưa yên {#sec:bol-not-at-rest}

Phép đếm nói về một mẫu đã được để yên. Một ngọn đèn chiếu vào mẫu thì lúc nào cũng nâng các phân tử từ mức này lên mức khác.

::: figure fig:bol-not-at-rest {fig=p6-02-not-at-rest width=1}
Trái: một đám đông đã yên, các cột giảm theo cùng một thừa số. Phải: ánh sáng nâng các phân tử lên mức thứ ba, và chúng xuống chậm. Không nhiệt độ nào cho các cột này. Các con số là do chúng tôi đặt ra.
:::

Làm sao bạn nhận ra? Hãy lấy *hai* cặp mức và đọc nhiệt độ từ mỗi cặp. Ở nửa phải của @fig:bol-not-at-rest, hai cột đầu, 100 và 20, cho một mẫu lạnh. Hai cột tiếp theo, 20 và 30, có nhiều phân tử ở trên hơn ở dưới, và không nhiệt độ nào làm được thế. Một cặp số thì luôn cho ra một nhiệt độ nào đó. Chỉ có cặp thứ hai mới kiểm tra được nó.

Vậy một nhiệt độ lấy từ hai vạch của một phổ là một lời khẳng định, còn lấy từ mười vạch trên một đường thẳng thì là một kết quả. Khi ai đó cho bạn xem nhiệt độ của một ngọn lửa, hãy hỏi đã đếm bao nhiêu mức.

## Các phân tử xô đẩy nhau {#sec:bol-push}

Năng lượng của phân tử nằm trên cái thang của riêng nó, còn phần còn lại của thế giới chỉ cho và nhận các gói. Trong chất khí, điều này gần đúng. Trong chất lỏng, năng lượng của một phân tử phụ thuộc vào chỗ các phân tử bên cạnh đang đứng ở lúc ấy (@fig:bol-crowded).

::: figure fig:bol-crowded {fig=p6-02-crowded-molecules width=1}
Trái: một phân tử ở xa các phân tử khác có cái thang của riêng mình. Phải: trong đám đông, cũng phân tử ấy cảm thấy các phân tử bên cạnh. Chúng di chuyển thì cái thang thay đổi, nên "năng lượng của một phân tử" không có nghĩa cố định.
:::

Lối ra là coi một vật lớn hơn là "phân tử" của ta. Với một cặp phân tử cạnh nhau, hoặc với cả một giọt, @law:bol-share-per-step lại đúng, với năng lượng của *cả* vật ấy. Kho không hỏi khách hàng to hay nhỏ. Chương 3 làm bước này cho cả một mẫu, và các Chương 10, 11 và 13 sống nhờ nó.

## Giống hệt nhau, nhẹ và chật chội {#sec:bol-alike}

Các phân tử của ta có đánh dấu. Các phân tử thật của một chất khí thì giống hệt nhau, và hai electron không bao giờ ở cùng một trạng thái (@law:orb-spin-pair). Chừng nào số trạng thái còn nhiều hơn hẳn số phân tử, hai phân tử hầu như không bao giờ đòi cùng một trạng thái, và chẳng có hại gì. Với các electron của một kim loại, hoặc với helium ở gần 1 K, phép đếm phải khác đi. Chương 4 nói ranh giới nằm ở đâu.

## Bốn câu hỏi trước đã {#sec:bol-four-questions}

::: figure fig:bol-when-may-i {fig=p6-02-when-may-i-use-it width=1}
Bốn câu hỏi trước khi bạn viết thừa số ra, và phải làm gì khi câu trả lời là không.
:::

::: check chk:bol-which-fails
Đây là ba trường hợp. *(a)* Một chất khí ở 300 K, và bạn hỏi tỉ lệ phân tử ở mức dao động thứ nhất. *(b)* Một laser đang bật. *(c)* Các phân tử nước trong nước lỏng, mỗi phân tử có năng lượng "của mình". Ở đâu bạn được dùng thừa số cho một phân tử, và câu hỏi nào của @fig:bol-when-may-i chặn bạn lại?
:::
