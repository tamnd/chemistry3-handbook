---
title: Đếm các kiểu rung
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/index.md
source_hash: 7e761f84
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:wig-opening {fig=f7-08-opening-three-bands-of-water width=1}
Ánh sáng hồng ngoại đã đi qua hơi nước. Ở ba chỗ trên cái thước này, hơi nước lấy bớt ánh sáng, vì các phân tử của nó bắt đầu rung. Vì sao là ba?
:::

Không khí trên mặt biển đầy nước, mà bạn không nhìn thấy. Một máy đo dùng ánh sáng hồng ngoại thì thấy. Máy gửi ánh sáng gồm nhiều màu qua không khí ẩm, và ở vài chỗ ánh sáng đi ra yếu hơn. Các chỗ ấy có số: 1595; 3657 và 3756 cm⁻¹ [@cccbdbfundamentals2022]. Tập F1 đã kể ở đó có chuyện gì. Ở mỗi chỗ như thế, ánh sáng lay các phân tử theo đúng một nhịp riêng của chúng (@sec:eig-infrared).

Vì sao là ba chỗ mà không phải hai hay mười? Nghe thì dễ. Nước có hai liên kết và một góc nằm giữa. Hai liên kết dãn ra được, một góc uốn được, và hai với một là ba. Ta hãy thử quy tắc đẹp đẽ này với phân tử tiếp theo. Ammonia có ba liên kết và ba góc. Vậy bạn nghĩ sẽ có sáu chỗ. Máy đo cho thấy bốn.

Có hai chỗ bị giấu đi chăng? Hay máy đo bỏ sót điều gì? Không. Ammonia rung theo sáu kiểu, và bốn chỗ là câu trả lời đúng. Bạn sẽ tìm ra điều đó mà không cần máy đo, không cần máy tính, cũng không cần biết một liên kết khoẻ đến đâu. Bạn cần một mô hình hay một hình vẽ tốt, một bảng đặc biểu, và đủ kiên nhẫn để đếm đến mười hai.

::: figure fig:wig-three-views {fig=f7-08-three-views-water-shakes width=1}
Không khí ẩm và trong dưới một đám mây, một phân tử lấy từ đó với ba kiểu rung của nó, và phép đếm nói rằng có ba kiểu.
:::

Dụng cụ đã sẵn. Ở Chương 5, bạn đặt ba mũi tên lên mỗi nguyên tử của nước và tìm được bốn số: 9; −1; 1 và 3. Bảng đặc biểu cho biết các số ấy gồm những hàng nào. Cái còn thiếu là một cái sàng. Chín mũi tên không chỉ biết rung. Cả phân tử có thể bay đi, và nó có thể lộn vòng. Các chuyển động đó cũng nằm trong số chín, mà lại không có lò xo nào kéo chúng về. Bạn phải lấy chúng ra trước khi đếm.

Cái đu ngoài sân chơi giúp ta giữ hình ảnh này cho rõ. Hai cái đu treo trên cùng một sợi dây căng giữa hai cái cây. Một đứa trẻ đu thì sợi dây giật cái đu kia, và một lúc sau mọi thứ trông rất lộn xộn. Nhưng ở đây mọi lộn xộn đều ghép từ hai kiểu gọn gàng: hai cái đu cùng đi một phía, hoặc chúng đi ngược nhau (@fig:wig-two-swings). Hai thứ chuyển động được thì cho hai kiểu. Bọn trẻ bắt đầu thế nào cũng không quan trọng.

::: figure fig:wig-two-swings {fig=f7-08-two-swings-one-rope width=1}
Hai cái đu trên một sợi dây có hai kiểu chuyển động giữ được hình dạng của mình. Ở kiểu thứ nhất, sợi dây đi theo hai cái đu. Ở kiểu thứ hai, điểm giữa của dây nằm yên.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một phân tử có bao nhiêu dao động, kể cả khi các nguyên tử của nó nằm trên một đường thẳng;
- tìm đặc biểu của mọi chuyển động của một phân tử, chỉ bằng cách nhìn xem nguyên tử nào ở lại;
- lấy đi những cách dời chỗ và quay, rồi cho mỗi dao động cái hàng của nó;
- nói các dao động chia nhau bao nhiêu chỗ khác nhau;
- phân biệt dao động kéo dãn với dao động uốn, và tìm ra một góc bị đếm thừa;
- nói phép đếm không cho bạn biết điều gì, và ai có thể cho bạn biết.

## Bạn đã sẵn sàng chưa?

1. Tổng đường chéo của ba mũi tên với $C_3$ là bao nhiêu, và với một phép gương là bao nhiêu?
2. Một gương của ammonia chứa nguyên tử nitơ và một nguyên tử hydrogen. Đặc biểu của nó là bao nhiêu, cho ba mũi tên trên cả bốn nguyên tử?
3. Một bộ có các đặc biểu 3; 0; 1 trong nhóm $\mathrm{C_{3v}}$. Hàng đầu của bảng là 1; 1; 1. Hàng này có trong bộ mấy lần?
4. Hai quả cầu bằng nhau được giữ giữa các lò xo và kéo lẫn nhau. Có bao nhiêu chuyển động giữ được hình dạng của mình, và chúng trông thế nào?
5. Trong một mode chuẩn, mọi nguyên tử có đi qua vị trí cân bằng của mình vào cùng một lúc không?

Trả lời: Ở câu 1, đó là 0 và 1 (@prop:mtx-trace-of-moves). Ở câu 2, hai nguyên tử ở lại, và $2 \times 1 = 2$ (@prop:mtx-stay-or-go). Câu 3 là một tổng trên sáu phép: $\tfrac16(1\cdot 3 + 2\cdot 0 + 3\cdot 1) = 1$. Một lần. Ở câu 4 có hai chuyển động: cùng chiều và ngược chiều nhau (@sec:eig-sum). Ở câu 5, câu trả lời là có, và mọi nguyên tử có cùng một tần số (@def:eig-mode).

## Dự đoán

Methane có năm nguyên tử. Bạn cần bao nhiêu con số để nói hết chỗ của chúng? Và trong các số ấy còn lại bao nhiêu cho việc rung, khi cả phân tử không được dời chỗ cũng không được quay? Hãy viết cả hai số ra. Sau đó đếm các liên kết và các góc của methane, rồi cộng lại. Bạn có được cùng một số không? Câu trả lời ở @sec:wig-too-many, và ở đó có một điều bất ngờ.
