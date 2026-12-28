---
title: Một chồng tấm phẳng
source: content/B3-molecular-biology-for-chemists/02-the-double-helix-as-a-material/01-a-stack-of-plates.md
source_hash: 84b8def4
translator: agent:vi-2026-12
reviewed_by: ""
---

Ai cũng từng thấy bức hình ấy: hai thanh dọc dài, và giữa chúng là các cặp với những đường chấm, hai đường cho A với T và ba đường cho G với C. Trông thì các đường chấm là thứ giữ cho cái thang khỏi rời ra. Nếu đúng thế, một chuỗi xoắn không có chúng sẽ tan rã, và chuỗi nào có nhiều hơn thì chắc hơn. Nghe có lí. Ta hãy hỏi chính chuỗi xoắn.

## Hai công việc {#sec:dhm-two-jobs}

::: figure fig:dhm-stack-of-plates {fig=b3-02-a-stack-of-plates interactive=turn-four-pairs width=1}
Bốn cặp nhìn từ bên cạnh và nhìn dọc theo trục. Mỗi cặp là một tấm phẳng, cao hơn tấm trước 0,33 nm và xoay đi 34 độ. Giữa chúng không có chỗ trống, kể cả cho một phân tử nước. Vẽ theo các số đo trung bình của chuỗi xoắn [@wikipediadnahelix2026]. Trên màn hình, bạn xoay được chồng tấm này.
:::

Một cặp thì phẳng và dài khoảng 1 nm. Cặp kế tiếp nằm trên nó, cách 0,33 nm (@fig:dhm-stack-of-plates). Hai vòng phẳng không thể lại gần nhau hơn thế, vì một nguyên tử carbon dày chừng ấy. Vậy bên trong chuỗi xoắn là một chồng kín đặc, không có gì trong các khe.

Trong đó có hai kiểu tiếp xúc. Các liên kết hydrogen nằm *trong* tấm và chỉ từ mạch này sang mạch kia. Các mặt phẳng chạm nhau *giữa* các tấm, dọc theo trục. Kiểu thứ nhất thì ai cũng vẽ. Kiểu thứ hai có một cái tên.

::: definition def:dhm-stacking (Sự xếp chồng base) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự xếp chồng base** là chỗ tiếp xúc giữa mặt phẳng của hai base, hoặc của hai cặp, nằm chồng lên nhau. *Năng lượng xếp chồng* của một bậc là phần năng lượng Gibbs mà chuỗi xoắn được lợi khi hai cặp kề nhau khép lại.
:::

Bây giờ hãy hỏi điều gì xảy ra với từng kiểu tiếp xúc khi chuỗi xoắn mở ra trong *nước*. Nó không mở ra giữa khoảng không. Các nhóm ở mép một base trước kia liên kết với base bạn, bây giờ chúng liên kết với nước. Một liên kết bị cắt và một liên kết khác được tạo ra (@fig:dhm-bonds-to-water). Các mặt phẳng thì không có lựa chọn thứ hai như thế. Nước chỉ có thể đậu trên chúng, và ở đó nó chẳng được thêm gì so với trước.

::: figure fig:dhm-bonds-to-water {fig=b3-02-bonds-to-water width=1}
Một cặp A với T, khép ở bên trái và mở ở bên phải. Trong cặp đã mở, mỗi nhóm có một phân tử nước thay cho base bạn. Số liên kết hydrogen hầu như không đổi.
:::

Vậy đây là một phỏng đoán. Các mặt phẳng giữ chuỗi xoắn, còn các đường chấm làm việc khác. Muốn thử nó, ta phải đo *từng thứ một*, và điều này trông như không thể, vì không cặp nào khép lại mà không kéo theo các cặp bên cạnh.

## Một nhát cắt là đủ {#sec:dhm-one-cut}

Nhóm của Maxim Frank-Kamenetskii tìm ra một cách [@yakovchuk2006]. Hãy lấy một mẩu DNA và cắt *một* trong hai mạch của nó ở một chỗ. Mọi cặp vẫn còn đó, và không thiếu chữ nào. Chỉ khung chuỗi có một vết cắt. Ở vết cắt, chuỗi xoắn làm gì? Nó có hai trạng thái. Trong trạng thái thứ nhất, hai tấm ở vết cắt vẫn nằm chồng lên nhau, và mẩu DNA thẳng. Trong trạng thái thứ hai, chúng đã buông nhau ra, và mẩu DNA gập mạnh, như một cây cọc lều tuột ra ở chỗ nối.

Một mẩu bị gập đi qua gel chậm hơn một mẩu thẳng. Trên đường đi, mỗi phân tử qua lại nhiều lần giữa hai trạng thái. Vậy tốc độ của nó cho biết nó thẳng trong bao nhiêu phần thời gian. Đây là một cân bằng, và một cân bằng cho ta một năng lượng Gibbs: $\Delta G^\circ = -RT\ln K$ với $K$ = thẳng/gập. *Trong thí nghiệm này không cặp nào mở ra.* Cái bạn đo được chính là sự xếp chồng.

Họ làm như thế cho mọi loại bậc. Họ cũng biết cả một bậc đáng giá bao nhiêu, nhờ sự nóng chảy. Phần còn lại là phần của cặp.

| Ở 37 °C và 0,015 mol/L $\ce{Na+}$ | xếp chồng, kJ/mol | ghép đôi, kJ/mol |
| --- | ---: | ---: |
| cho một cặp A với T | −3,8 | +2,6 |
| cho một cặp G với C | −6,0 | 0,0 |

Dấu trừ thì giữ chuỗi xoắn. Hãy đọc cột cuối hai lần. Các liên kết hydrogen của G với C trả đủ cho những gì đã mất về phía nước, và không còn dư gì. Của A với T thì trả còn không đủ. *Sự ghép đôi của A với T làm chuỗi xoắn yếu đi.* Trong Tập B1, cũng câu chuyện này có những con số khác, lấy từ một trang bách khoa toàn thư và một bài báo trước đó của nhóm: +0,3 và −2,2 (@sec:dna-who-holds). Hai bộ số không khớp nhau về độ lớn. Chúng khớp nhau ở điều chúng nói: sự xếp chồng giữ chuỗi xoắn.

::: figure fig:dhm-holds-and-chooses {fig=b3-02-what-holds-what-chooses width=1}
Hai kiểu tiếp xúc và hai công việc. Các mặt giữa các tấm thì giữ. Các mép trong tấm thì chọn base bạn.
:::

Vậy liên kết hydrogen để làm gì? Hãy nghĩ đến một base ghép sai. Mép của nó không vừa. Một nhóm trước kia có nước thì bây giờ nhìn vào một nhóm chẳng cho nó gì. Liên kết với nước đã mất mà không có liên kết nào thay vào. *Một cặp đúng tốn ít. Một cặp sai tốn nhiều.* Đó là cách một kiểu tiếp xúc có thể chọn mà không cần giữ. Cái giá của cặp sai là chuyện của @sec:dhm-wrong-pairs.

Còn vì sao các mặt phẳng lại giữ nhau? Câu hỏi này lâu đời hơn vẻ ngoài của nó, và nó chưa khép lại hẳn. Một phép tính năm 1995 giao phần chính cho những lực không cần điện tích: lực hút giữa các vòng phẳng lớn, và phần nước mất ít hơn khi hai mặt che cho nhau. Tính gộp lại, các điện tích làm việc chống lại chồng tấm [@friedman1995]. Đừng gọi đó là một lực có một cái tên. Đó là một tổng có kết cục tốt.

## Mười loại bậc {#sec:dhm-ten-steps}

Nếu chỗ tiếp xúc giữa hai cặp kề nhau mới là điều đáng kể, thì một chuỗi xoắn là một tổng của các *bậc* chứ không phải của các cặp. Đó là quy tắc của @law:dna-neighbours, và bây giờ bạn thấy vì sao nó dùng được. Bảng của @sec:dna-sum có một con số cho mỗi loại trong mười loại bậc. John SantaLucia đã khớp một bộ số như thế với 108 chuỗi xoắn ngắn, và nó cho nhiệt độ nóng chảy của chúng, chỉ lệch khoảng 2 độ [@santalucia1998].

::: figure fig:dhm-ten-steps {fig=b3-02-ten-steps width=1}
Mười loại bậc trong 1 mol/L muối ở 37 °C, từ yếu nhất đến mạnh nhất. Màu cho biết trong bậc có bao nhiêu cặp G với C: không, một hay hai. Các con số lấy từ bảng trong Tập B1, và tập ấy lấy chúng từ một trang bách khoa toàn thư.
:::

Hãy nhìn @fig:dhm-ten-steps. Các màu đi thành nhóm: hai cặp yếu, mỗi loại một cặp, hai cặp mạnh. Vậy quy tắc cũ "nhiều G và C hơn thì chuỗi xoắn chắc hơn" không sai. Nhưng hãy nhìn vào trong một nhóm. TA đáng giá 2,5 còn AA đáng giá 4,3 kJ/mol, tuy có cùng loại cặp. *Thứ tự* cũng đáng kể, vì thứ tự cho biết mặt nào nằm lên mặt nào.

::: example ex:dhm-same-letters (Cùng các cặp, thứ tự khác)
**Ở 37 °C, chuỗi xoắn nào chắc hơn, GCGCGC hay GGGGGG, mỗi mạch với mạch bạn đúng của nó?** *Cả hai đều có sáu cặp G với C và mười tám liên kết hydrogen. Nếu chỉ liên kết là đáng kể, chúng phải bằng nhau.*

*GCGCGC* có ba bậc GC và hai bậc CG: $3(-9{,}36) + 2(-9{,}07) = -46{,}22$ kJ/mol.

*GGGGGG* có năm bậc GG: $5(-7{,}66) = -38{,}30$ kJ/mol.

*Hai đầu.* Ở cả hai chuỗi xoắn, đầu nào cũng là một cặp G với C và tốn 4,05: tổng cộng 8,10 kJ/mol. Hai tổng là −38,1 và −30,2 kJ/mol.

*Một chuyện nhỏ.* GCGCGC ghép đôi với một bản sao của chính nó, và điều này tốn $RT\ln 2 = 1{,}8$ kJ/mol (@sec:dna-melt). Vậy hai con số là −36,3 và −30,2 kJ/mol.

*Điều đó có nghĩa gì.* Chênh nhau 6,1 kJ/mol là chênh nhau $\mathrm{e}^{6{,}1/2{,}58} = 11$ lần trong hằng số. Các liên kết thì như nhau, còn các chồng thì không.
:::

Hãy nhớ một lời cảnh báo. Các con số này dành cho 1 mol/L muối, còn các con số của bảng nhỏ ở trên dành cho 0,015. Đừng trộn hai bộ. Vì sao muối lại quan trọng đến thế với một kiểu tiếp xúc chẳng dính gì đến điện tích? Đó là mục kế tiếp.

::: check chk:dhm-add-the-steps
::: figure fig:dhm-check-add {fig=b3-02-check-add-the-steps width=1}
Hai chuỗi xoắn ngắn, P và Q. Cả hai văn bản đều là mẩu của gen insulin.
:::

1. Mỗi chuỗi xoắn trong @fig:dhm-check-add có bao nhiêu liên kết hydrogen?
2. Chuỗi nào chắc hơn? Hãy nói ra nhờ @fig:dhm-ten-steps, không cần tính tổng.
3. Bây giờ hãy cộng các bậc. Chênh nhau bao nhiêu?
4. Có người nói: "A với T làm chuỗi xoắn *yếu đi*. Vậy không thể có chuỗi xoắn nào chỉ gồm A và T." Câu này sai ở đâu?
:::
