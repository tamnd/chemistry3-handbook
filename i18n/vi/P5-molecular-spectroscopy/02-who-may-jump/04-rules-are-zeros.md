---
title: Quy tắc là những số 0
source: content/P5-molecular-spectroscopy/02-who-may-jump/04-rules-are-zeros.md
source_hash: 3c1eb890
translator: agent:vi-2026-12
reviewed_by: ""
---

Một moment lưỡng cực chuyển mức bằng 0 thì đóng một cánh cửa. Với hầu hết các cặp trạng thái, bạn thấy được số 0 ấy mà không cần tính. Bạn cần hình vẽ của hai hàm và một câu hỏi: mỗi mảnh nằm trên trục có một mảnh bằng nó nằm dưới trục không?

::: definition def:jmp-selection-rule (Quy tắc chọn lọc)
Một **quy tắc chọn lọc** cho biết với những cặp trạng thái nào thì moment lưỡng cực chuyển mức khác 0. Vạch theo đúng quy tắc gọi là *được phép*. Vạch phá quy tắc gọi là *bị cấm*, và từ này chỉ có nghĩa: moment lưỡng cực chuyển mức của nó bằng 0 *trong mô hình mà quy tắc được làm ra cho nó*.
:::

Những từ cuối rất quan trọng. Mục tiếp theo sống nhờ chúng.

## Trái và phải {#sec:jmp-odd-even}

Hãy đặt mốc 0 của vị trí ở chính giữa. Một hàm là *chẵn* khi bên trái và bên phải giống nhau. Nó là *lẻ* khi bên này giống bên kia nhưng trái dấu. Chính vị trí $x$ là lẻ: mang dấu trừ ở bên trái và dấu cộng ở bên phải.

Các tích theo quy tắc về dấu. Chẵn nhân chẵn là chẵn, lẻ nhân lẻ là chẵn, và chẵn nhân lẻ là lẻ. Một tích lẻ nằm dưới trục bao nhiêu thì nằm trên trục bấy nhiêu, và diện tích của nó bằng 0. Với ba thừa số, ta có:

| Trạng thái dưới | Vị trí | Trạng thái trên | Tích | Diện tích |
| --------------- | ---------- | --------------- | --------------- | --------------- |
| chẵn | lẻ | chẵn | lẻ | bằng 0 |
| lẻ | lẻ | lẻ | lẻ | bằng 0 |
| chẵn | lẻ | lẻ | chẵn | nói chung khác 0 |
| lẻ | lẻ | chẵn | chẵn | nói chung khác 0 |

::: proposition prop:jmp-parity (Chẵn đi sang lẻ) {lean="none: một quy tắc về tích phân; cái hộp được tính trong bài"}
Trong một hệ giống nhau ở bên trái và bên phải, ánh sáng chỉ nối một trạng thái chẵn với một trạng thái lẻ.
:::

Trong cái hộp, các trạng thái 1, 3 và 5 là chẵn, còn các trạng thái 2, 4 và 6 là lẻ. Vậy cửa mở từ 1 đến 2, 4 và 6, và đóng với 3 và 5. @fig:jmp-odd-even cho thấy sáu tích. Không cần con số nào cả.

::: figure fig:jmp-odd-even {fig=p5-02-odd-and-even width=1}
Sáu tích của trạng thái dưới, vị trí và trạng thái trên trong một cái hộp. Ở đâu hai phần tô màu triệt tiêu nhau, ở đó cửa đóng.
:::

Quy tắc này đúng cho mọi phân tử có điểm giữa, và cho các nguyên tử. Đám mây của 1s là chẵn. 2s cũng vậy, và 3d cũng vậy. Đám mây của 2p là lẻ. Một nguyên tử hydrogen đi từ 1s lên 2p bằng ánh sáng, nhưng không lên 2s và không lên 3d. Với các kiểu đối xứng phức tạp hơn một tấm gương, F7 có phương pháp đầy đủ, với một bảng cho mỗi hình dạng (@prop:see-zero-unless). Ý vẫn là một: một tích buộc phải đổi dấu thì có diện tích bằng 0.

"Nói chung khác 0" là một lời thận trọng. Đối xứng đóng được một cánh cửa. Nó không hứa được rằng một cánh cửa mở thì rộng. Từ 1 lên 4 cửa mở, mà ta đã thấy một vạch yếu hơn 156 lần.

## Một bậc của lò xo {#sec:jmp-one-step}

Xét chẵn lẻ thì lò xo được đi từ trạng thái 0 lên 1, 3, 5 và cứ thế. Nhưng lò xo nghiêm hơn. Hãy lấy hình chuông của trạng thái thấp nhất rồi nhân với vị trí. Bạn nhận được một ngọn đồi ở một bên và một thung lũng ở bên kia. Đó là trạng thái 1, chỉ khác một con số nhân. *Đúng* là trạng thái 1, không lẫn thứ gì khác. Vậy diện tích của nó với trạng thái 3 bằng 0, vì các trạng thái khác nhau thì vuông góc với nhau.

Với các trạng thái cao hơn, phép nhân với vị trí cho ra hai trạng thái. Trong Q1 bạn đã gặp hai phép toán đi lên một bậc và đi xuống một bậc trên cái thang của lò xo (@der:vib-ladder). Phép này là "nhân $q$, trừ độ dốc", phép kia là "nhân $q$, cộng độ dốc". Hãy cộng chúng lại. Độ dốc mất đi, và "nhân $q$" ở lại. Vậy nhân với vị trí là một bậc lên cộng một bậc xuống:
$$ q\,\psi_v = \sqrt{\tfrac{v+1}{2}}\;\psi_{v+1} + \sqrt{\tfrac v2}\;\psi_{v-1}. $$ {#eq:jmp-spring}

::: figure fig:jmp-spring-steps {fig=p5-02-spring-joins-neighbours width=1}
Bên trái: hình chuông của trạng thái thấp nhất nhân với vị trí là trạng thái 1. Bên phải: từ mỗi bậc của lò xo, vị trí dẫn đến bậc kế trên và bậc kế dưới.
:::

Ở đây có một điều kiện ẩn. Ánh sáng không kéo vào vị trí của liên kết, mà kéo vào lưỡng cực của nó. Nếu moment lưỡng cực tăng đều theo độ dãn, thành một đường thẳng, thì nó là một con số cộng với một bội của $q$. Con số ấy không đóng góp gì, vì các trạng thái vuông góc với nhau. Bội của $q$ cho một bậc.

::: proposition prop:jmp-spring (Một bậc của lò xo) {lean="none: từ cái thang của lò xo trong Q1 và một moment lưỡng cực thẳng"}
Một lò xo có moment lưỡng cực thay đổi theo đường thẳng cùng với chiều dài thì chỉ nhận và phát ánh sáng với $\Delta v = \pm1$. Chỗ bám lớn bằng *độ dốc* của moment lưỡng cực, chứ không bằng moment lưỡng cực.
:::

Đây lại là sự thay đổi của moment lưỡng cực, từ mục đầu tiên của chương, bây giờ thành một công thức. Và quy tắc này có hai chỗ yếu: một liên kết không phải là lò xo hoàn hảo, và moment lưỡng cực của nó không phải là đường thẳng hoàn hảo. Chương 4 đo cả hai.

## Một bậc của cây gậy {#sec:jmp-one-turn}

Với cây gậy quay, vị trí là một hướng. Ánh sáng có trường dọc theo $z$, và cái bóng của lưỡng cực trên trục ấy là $\mu\cos\theta$. Hãy lấy trạng thái thấp nhất, $J = 0$. Nó có cùng một giá trị theo mọi hướng. Nhân nó với $\cos\theta$. Kết quả mang dấu cộng ở trên và dấu trừ ở dưới: đó là một trạng thái có $J = 1$. Nhân trạng thái này với $\cos\theta$, và bạn có $\cos^2\theta$. Đó là một phần không đổi, $J = 0$, và một phần có $J = 2$, không còn gì khác. Cứ thế mà tiếp. Cosin làm ra một bậc lên cộng một bậc xuống (@fig:jmp-stick-steps).

::: figure fig:jmp-stick-steps {fig=p5-02-stick-joins-neighbours width=1}
Bên trái: trạng thái $J = 0$ nhân với cosin là một trạng thái $J = 1$. Bên phải: các cánh cửa của cây gậy quay. Mỗi con số là một giá trị của $J$.
:::

::: proposition prop:jmp-stick (Một bậc của cây gậy) {lean="none: từ hình dạng của các trạng thái quay"}
Nếu chỉ quay, một phân tử hai nguyên tử nhận và phát ánh sáng với $\Delta J = \pm1$, và chỉ khi nó có moment lưỡng cực lúc nghỉ.
:::

Còn một cách thứ hai để thấy điều này, và cách ấy sâu hơn. Một vật quay có moment động lượng, và đại lượng này không đổi nếu không có ai từ bên ngoài làm đổi nó. Khi đi qua cánh cửa của lưỡng cực, một photon mang theo đúng một đơn vị moment động lượng. Nếu một phân tử nuốt photon ấy, chuyển động quay của chính nó phải nhận lấy đơn vị này (@fig:jmp-one-turn). Vậy $J$ tăng một hoặc giảm một, tuỳ theo hướng của đơn vị ấy. Cũng có thể $J$ giữ nguyên còn mũi tên quay sang một bên. Nhưng với một cây gậy đơn giản, tính chẵn lẻ đóng cánh cửa này, còn từ $J = 0$ đến $J = 0$ thì cửa đóng trong mọi trường hợp.

::: figure fig:jmp-one-turn {fig=p5-02-photon-brings-one-turn width=1}
Ba cách cộng đơn vị của photon vào chuyển động quay của một phân tử. Các mũi tên là moment động lượng, và độ dài của chúng được vẽ theo lối đơn giản.
:::

Quy tắc này nói về photon, không nói về loại bước nhảy. Khi một phân tử dao động mạnh hơn, chuyển động quay của nó cũng phải đổi theo. Chương 5 dựng cả một bộ vạch từ câu này.

## Spin không lật {#sec:jmp-spin}

Điện trường kéo vào điện tích của electron. Spin không có điện tích, và trường không tìm thấy gì ở đó để kéo. Khi ấy, trong tích phân, spin của hai trạng thái đứng riêng thành một thừa số. Nếu chúng khác nhau, chúng vuông góc với nhau, và thừa số bằng 0.

::: proposition prop:jmp-spin (Spin giữ nguyên) {lean="none: từ toán tử lưỡng cực, trong đó không có spin"}
Ánh sáng làm đổi vị trí của các electron chứ không đổi spin của chúng. Một trạng thái có các spin ghép đôi (singlet) đi sang một singlet, và một trạng thái có hai spin song song (triplet) đi sang một triplet.
:::

::: figure fig:jmp-spins {fig=p5-02-spins-do-not-turn width=1}
Một trạng thái thấp nhất có spin ghép đôi, và hai trạng thái kích thích. Cánh cửa sang singlet mở. Cánh cửa sang triplet đóng, chừng nào spin và quỹ đạo chưa biết gì về nhau.
:::

Vậy một phân tử đã đi vào triplet thấp nhất của mình thì không rơi xuống bằng ánh sáng được, hoặc chỉ rơi rất chậm. Nó mắc trong một cái bẫy. Chương 12 nói về những phân tử còn sáng rất lâu sau khi đèn tắt, và cái bẫy này là lí do.

## Mọi quy tắc trên một trang {#sec:jmp-all-rules}

@fig:jmp-rules xếp các quy tắc lại với nhau. Hãy đọc từ trái sang phải: cái gì nhảy, quy tắc nói gì, và diện tích nào bằng 0. Các quy tắc không tranh nhau. Một bước nhảy làm đổi nhiều thứ thì phải đi qua mọi cánh cửa cùng một lúc.

::: figure fig:jmp-rules {fig=p5-02-table-of-rules width=1}
Các quy tắc của chương này, số 0 sinh ra mỗi quy tắc, và các chương dùng đến chúng.
:::

::: check chk:jmp-find-the-zero
@fig:jmp-check-zero cho thấy bốn cặp hàm. Không hàm nào có tên, và chúng không thuộc về một cái hộp. Vị trí tính từ điểm giữa.

1. Ánh sáng nối những cặp nào, và không nối những cặp nào?
2. Với một cặp, đối xứng không quyết định được. Đó là cặp nào, và bạn sẽ phải làm gì?
:::

::: figure fig:jmp-check-zero {fig=p5-02-check-find-the-zero width=1}
Dành cho câu hỏi. Bốn cặp gồm một hàm dưới và một hàm trên, vẽ từ những công thức tự nghĩ ra.
:::
