---
title: Từ phân tử đến vùng năng lượng
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/index.md
source_hash: 9675689c
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguyên tử hydrogen (hiđro) đến với nhau, và bạn vẽ hai mức. Đám mây của benzene có sáu nguyên tử, và bạn vẽ sáu mức. Đến đây chưa ai phàn nàn.

Bây giờ hãy lấy một hạt đồng, to bằng một hạt đường. Nó nặng 11 mg và có 10²⁰ nguyên tử. Mỗi nguyên tử mang đến một orbital, và bao nhiêu orbital đi vào thì phải có bấy nhiêu mức đi ra. Vậy hãy lấy một cây bút chì thật nhọn và vẽ một chiếc thang có 10²⁰ bậc. *Còn vẽ nổi một mức nào không?*

::: figure fig:rtb-opening {fig=m2-07-opening-grain-of-copper width=1}
Một hạt đồng, một hàng nguyên tử của nó, và chỗ bắt đầu của chiếc thang có một bậc cho mỗi nguyên tử. Khoảng cách 256 pm lấy từ ô mạng đo được của đồng [@swanson1953a].
:::

Bạn có thể tìm cách thoát ra và nói rằng kim loại là một thứ khác hẳn, một biển electron không có mức nào. Như thế thì tiếc quá. Quy tắc đã cho bạn benzene trong Q1 chỉ có hai con số, $\alpha$ và $\beta$, và không có gì trong đó dừng lại ở số sáu. Hãy lấy các vòng có 4, 6, 10 và 20 nguyên tử rồi để quy tắc làm việc. Có hai điều xảy ra, và bạn thấy được cả hai với một cây bút chì. Mức thấp nhất và mức cao nhất không bao giờ ra khỏi hai vạch cố định. Còn ở giữa hai vạch ấy thì ngày càng chật, cho đến khi không cây bút chì nào đủ mảnh nữa.

Khi ấy cái bạn có là một *vùng*. Đó là hình vẽ hữu ích nhất trong hoá học chất rắn, và nó là một chiếc thang.

::: figure fig:rtb-three-views {fig=m2-07-three-views-a-band width=1}
Một vùng nhìn từ ba phía. Với mắt là một sợi dây. Với các nguyên tử, mỗi nguyên tử có một orbital chạm vào các hàng xóm. Trên giấy là một đường cong với một công thức.
:::

Đây là chỗ nhiều người đi lạc, nên nó đứng ngay ở trang đầu: *vùng không phải là một mức dày trong đó các electron bị nhoè đi.* Chuỗi có bao nhiêu nguyên tử thì vùng có bấy nhiêu mức, mức nào cũng sắc nét, mức nào cũng có chỗ cho hai electron. Chúng ta sẽ đếm cho đến khi bạn tin điều ấy.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ các mức của bất kì vòng hay chuỗi nào gồm những nguyên tử như nhau, chỉ với một hình tròn và một cái thước;
- nói $k$ đếm cái gì, và vẽ orbital ở đáy, ở giữa và ở đỉnh của một vùng;
- tìm bề rộng của một vùng từ mối nối giữa hai hàng xóm;
- lật nghiêng một vùng và nói các mức dày ở chỗ nào;
- cho thấy vì sao một chuỗi đầy một nửa số chỗ thì có lợi khi ghép thành cặp, và tính vùng cấm mở ra;
- tìm vùng cấm trong hình vẽ các vùng của một chất rắn thật.

## Bạn đã sẵn sàng chưa?

1. Hai nguyên tử như nhau có mỗi nguyên tử một orbital, với năng lượng $\alpha$ và sự ghép $\beta$. Có hai mức nào đi ra, và mức nào thấp hơn?
2. Orbital phản liên kết có nút ở đâu?
3. Đám mây của benzene có những mức nào, và mỗi mức có mấy electron?
4. Cái gì giữ các nguyên tử của một mẩu đồng lại với nhau?

Đây là các câu trả lời. Câu 1: hai mức là $\alpha + \beta$ và $\alpha - \beta$ (@der:mag-two-levels). Vì $\beta$ âm nên $\alpha + \beta$ là mức thấp hơn. Câu 2: nút nằm chính giữa hai nguyên tử (@fig:mag-clouds-of-h2). Câu 3: $\alpha + 2\beta$ một lần, $\alpha + \beta$ hai lần, $\alpha - \beta$ hai lần và $\alpha - 2\beta$ một lần. Sáu electron lấy ba mức thấp nhất (@ex:huc-benzene). Câu 4: đó là lực hút giữa các lõi và phần electron ngoài dùng chung (@sec:met-clouds-run-together). Hình ảnh ấy không có mức nào. Chương này trả các mức lại cho nó.

::: informal (Bạn cần gì từ Q1)
Electron ở một nguyên tử có năng lượng $\alpha$. Mối nối giữa hai hàng xóm là $\beta$, một số âm, và những nguyên tử không phải hàng xóm thì không có mối nối. Một vòng $N$ nguyên tử có các mức $\alpha + 2\beta\cos(2\pi j/N)$ với $j = 0, 1, 2, \ldots, N - 1$. Trong mọi hình của chúng tôi, năng lượng đi lên trên, nên $\alpha + 2\beta$ nằm ở đáy.
:::

## Dự đoán

Bạn có một chuỗi nguyên tử như nhau, và bạn làm nó dài ra gấp mười lần. Khoảng cách giữa mức thấp nhất và mức cao nhất của nó thay đổi thế nào? Nó lớn gấp mười lần, lớn hơn một chút, hay giữ nguyên?

Hãy chọn một câu và viết ra, kèm lí do của bạn. Câu trả lời đến ở @sec:rtb-fixed-lines.
