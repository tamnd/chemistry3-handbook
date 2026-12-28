---
title: Nếu chất ấy không có mặt
source: content/A3-instrumental-analysis/01-inside-the-box/05-if-it-were-not-there.md
source_hash: 2fd25489
translator: agent:vi-2026-12
reviewed_by: ""
---

Đã đến lúc trở lại với hai phòng thí nghiệm. Giờ mỗi bên đổ đầy nước tinh khiết, không có chất màu, vào một cái chai giống hệt, rồi đọc nó. Máy thứ nhất nói 0,1747. Máy thứ hai nói 0,2.

Trước khi đọc tiếp, hãy nghĩ một lát xem điều này có nghĩa gì.

## Câu hỏi của tập sách này {#sec:ins-the-question}

Máy thứ nhất nói 0,2134 cho cái chai có chất màu. Khi không có chất màu, nó nói 0,1747. Vậy chỉ có hiệu số, 0,0387, là liên quan đến chất màu. Phần còn lại, hơn bốn phần năm của con số, là của cái chai: thành chai hắt lại một ít ánh sáng, và nước cũng vậy. Con số đắt tiền với bốn chữ số ấy chủ yếu là một lời nói về *cái chai*.

Và 0,0387 chắc đến đâu? Từ @sec:ins-too-coarse ta biết một lần đọc run 0,006. Cả hai lần đọc đều run như thế, nên hiệu số run $\sqrt{2} \times 0{,}006 = 0{,}008$. Phòng thí nghiệm thứ nhất có thể viết $0{,}039 \pm 0{,}008$. Như thế không nhiều, nhưng trung thực.

Máy thứ hai nói 0,2 khi có chất màu và 0,2 khi không có. Nó nói rằng chất màu tạo ra một chênh lệch nhỏ hơn khoảng một bậc, 0,1. Điều này cũng trung thực. Nó không nói rằng không có chất màu.

*Con số nào biết nhiều hơn về chất màu?* Con số của máy thứ nhất, nhưng chỉ sau khi chủ của máy đã hỏi câu thứ hai. Trước đó, cả hai con số đều chưa nói điều gì về chất màu.

::: figure fig:ins-one-question {fig=a3-01-summary-one-question width=1}

Câu hỏi của tập sách này, trên một tấm thẻ. Hãy hỏi nó trước khi bạn tin một con số.

:::

**Máy sẽ chỉ gì nếu chất ấy không có mặt?** Đây là câu hỏi của cả tập sách. Bạn sẽ hỏi nó với ngọn lửa, với cột sắc kí, với nam châm và với điện cực. Nghe gần như quá đơn giản. Vậy mà khi một kết quả hoá ra sai, thường là chưa ai hỏi câu này, hoặc đã có người hỏi mà câu trả lời không được ghi lại.

## Mỗi máy nói gì khi không có gì {#sec:ins-empty-readings}

Không máy nào chỉ số 0 khi không có gì. Nó chỉ gì là tuỳ ở các hộp của nó, nên bạn đoán được trước khi đo (@fig:ins-six-empty).

::: figure fig:ins-six-empty {fig=a3-01-six-empty-readings width=1}

Sáu cái máy, và điều mỗi máy chỉ ra khi chất cần đo không có mặt.

:::

Vài máy trong số này cần thêm một lời.

- Một *máy quang phổ* đóng cửa chắn sáng thì chỉ dòng tối của nó. Khi trong cốc có nước, nó chỉ gần như toàn bộ ánh sáng, nhưng không phải tất cả, vì cái cốc hắt lại một ít.
- Một *ngọn lửa* tự nó đã sáng, và nó sáng hơn khi nước muối bay vào.
- Một *điện cực* hoàn toàn không có số 0. Trong nước tinh khiết, điện áp của nó đi lang thang, vì ở đó hầu như không có ion nào giữ nó lại.
- Một *máy đo phổ khối lượng* đếm cả ion của không khí và của dầu mỡ trong các ống của nó.

Với ánh sáng thì có hai số đọc trống khác nhau, và người ta hay lẫn lộn chúng. Một là *mức tối*, $y_0$: không có chút ánh sáng nào. Hai là *mẫu trắng*, $y_\mathrm{B}$: toàn bộ ánh sáng, và trên đường đi của nó có đủ mọi thứ, trừ chất cần đo. Độ truyền qua cần cả hai,

$$ T = \frac{y - y_0}{y_\mathrm{B} - y_0} , \qquad A = -\log_{10} T . $$ {#eq:ins-dark-and-blank}

::: example ex:ins-dark-and-blank (Mức tối đáng giá bao nhiêu)

Một đầu dò chỉ \qty{0.018}{V} trong bóng tối và \qty{0.806}{V} với mẫu trắng. Một mẫu cho \qty{0.412}{V}, và mẫu thứ hai, sẫm màu, cho \qty{0.026}{V}. Hãy tìm cả hai độ hấp thụ. Điều gì xảy ra nếu có người quên mức tối?

*Lời giải.* Khi tính mức tối: $T_1 = (0{,}412 - 0{,}018)/(0{,}806 - 0{,}018) = 0{,}500$, nên $A_1 = 0{,}301$. Với mẫu thứ hai, $T_2 = 0{,}008/0{,}788 = 0{,}0102$, nên $A_2 = 1{,}99$.

Khi quên mức tối: $0{,}412/0{,}806 = 0{,}511$ cho 0,291, và $0{,}026/0{,}806 = 0{,}032$ cho 1,49.

*Kiểm tra.* Mẫu nhạt màu sai 3 phần trăm, còn mẫu sẫm màu sai một phần tư. Phải như thế thôi. Khi ánh sáng còn lại rất ít thì phần nhỏ thuộc về cái hộp có tác dụng lớn nhất. Quên mức tối làm đường chuẩn cong ở đầu trên, và trông như thể phần hoá học đã trục trặc.

:::

## Trong mẫu trắng có những gì {#sec:ins-into-a-blank}

Một cốc nước là mẫu trắng cho chất màu trong nước. Vậy mẫu trắng cho một kim loại trong *nước biển* là gì?

Muối thay đổi cách ánh sáng đi qua cốc. Nó làm ngọn lửa khác đi, và làm giọt nước khô theo cách khác. Nếu mẫu trắng là nước tinh khiết thì chênh lệch giữa mẫu và mẫu trắng có hai nguyên nhân, kim loại và muối. Bạn hỏi một câu và nhận về tổng của hai câu trả lời. Vì vậy trong mẫu trắng phải có muối.

Quy tắc như sau. **Mẫu trắng có mọi thứ mà mẫu có, với cùng lượng, và đã đi qua cùng những bước ấy, chỉ trừ một điều.** Điều ấy là cái bạn muốn biết (@fig:ins-into-blank). Quy tắc này nghe giống quy tắc của một phép thử công bằng, và đúng là cùng một quy tắc.

::: figure fig:ins-into-blank {fig=a3-01-what-goes-into-a-blank width=1}

Cách làm một mẫu trắng tốt. Nó có cùng loại cốc, cùng thứ nước, cùng thứ muối, và cũng do người ấy lắc. Chỉ thiếu chất cần đo.

:::

*Cùng những bước ấy* là điều dễ quên. Giả sử mẫu đã để trong chai nhựa một tuần, rồi có người lọc nó. Nếu giấy lọc nhả ra một vết kim loại thì một mẫu trắng chưa bao giờ gặp giấy lọc sẽ không cho bạn biết. Mẫu trắng phải trải qua đúng một tuần như thế, trong loại chai như thế, qua loại giấy lọc như thế.

Nhiều khi không thể có mẫu trắng như vậy. Không có biển nào thiếu các kim loại của nó, và không có máu nào không có glucose. Khi ấy người ta lấy thứ tốt gần bằng: nước có pha cùng những muối ấy. Hoặc người ta bỏ mẫu trắng và thêm một lượng đã biết của chất vào chính mẫu (@sec:cal-order). Báo cáo phải nói mẫu trắng là gì. Một báo cáo chỉ viết "đã trừ mẫu trắng" là đã giấu đi câu quan trọng nhất.

::: check chk:if-it-were-not-there

1. @fig:ins-check-blank có ba cái cốc, cốc nào cũng tự nhận là mẫu trắng cho một phép thử màu với nước cam. Trong phép thử, người ta nhỏ một giọt thuốc thử vào nước cam đã lọc trong. Cốc nào tốt nhất, và mỗi cốc còn lại sai ở đâu?
2. Một máy đo chỉ \qty{0.012}{V} trong bóng tối, \qty{0.612}{V} với mẫu trắng và \qty{0.312}{V} với mẫu. Độ truyền qua là bao nhiêu?
3. Một cái cân chỉ 0,000 khi không có gì trên cân. Đó có phải là số đọc trống khi cân \qty{20}{g} đường trong một cái bát không?
4. Một trang trên mạng viết: "Máy đã tìm thấy 12 đơn vị chất độc trong nước máy." Bạn hỏi câu duy nhất nào?

:::

::: figure fig:ins-check-blank {fig=a3-01-check-the-best-blank width=1}

Ba cái cốc tự nhận là mẫu trắng. Dùng cho phần tự kiểm tra.

:::
