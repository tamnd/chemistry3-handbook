---
title: Đếm trước khi vẽ
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/05-skeletons/05-count-before-you-draw.md
source_hash: 31f1dde4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người bạn đưa bạn xem một khung và nói đó là ibuprofen, $\ce{C13H18O2}$. Trước khi đếm bất cứ đỉnh nào, bạn đã có thể hỏi: trong hình phải có bao nhiêu vòng và vạch đôi? Công thức có câu trả lời, và chỉ mất một dòng tính. Làm sao công thức biết được điều đó, khi nó còn không nói nguyên tử nào là láng giềng của nguyên tử nào?

## Một vòng giá hai hydrogen {#sec:ske-costs-two}

Hexane có sáu carbon và mười bốn hydrogen. Nó không có vòng, không có vạch đôi, và không còn chỗ cho hydrogen nào nữa. @fig:ske-costs-two cho thấy hai cách làm điều đó thay đổi.

::: figure fig:ske-costs-two {fig=f4-05-ring-costs-two width=1}
Sáu carbon trong ba phân tử. Từ hexane, mỗi thay đổi, dù là vạch đôi hay vòng, đều lấy đi hai hydrogen.
:::

Hãy đặt một vạch đôi ở đầu mạch. Bây giờ hai carbon dùng chung thêm một cặp electron, nên mỗi carbon bớt một hydrogen. Hoặc nối hai đầu mút thành một vòng. Lại là hai carbon có thêm một liên kết, và lại mỗi carbon mất một hydrogen. Cả hai trường hợp đều cho công thức $\ce{C6H12}$. Công thức không nói được bạn có cái nào trong hai cái. Nhưng nó nói rằng bạn có một trong hai.

Vậy những hydrogen vắng mặt giống như một tờ hoá đơn. Thiếu một cặp hydrogen là đã trả tiền cho một vòng hoặc một liên kết thêm.

::: definition def:ske-unsaturation (Độ bất bão hoà) {lean="none: tên gọi cho một con số mà phần suy ra bên dưới cho cách tính"}
**Độ bất bão hoà** của một phân tử là số vòng cộng với số liên kết thêm của nó. Một liên kết đôi có một liên kết thêm, và một liên kết ba có hai.
:::

Từ này đến từ ý nghĩ rằng hexane đã chứa đầy hydrogen, đã *bão hoà*. Tiếng Việt còn có một chữ ngắn hơn cho cùng ý ấy: một hydrocarbon như hexane gọi là hydrocarbon *no*. Khi có cả nitơ và oxygen thì số hydrogen lớn nhất là bao nhiêu?

::: derivation der:ske-unsaturation (Từ công thức ra số vòng và số liên kết thêm)
Một phân tử có $C$ carbon, $N$ nitơ, $O$ oxygen, $X$ nguyên tử halogen và $H$ hydrogen. Carbon có bốn liên kết, nitơ ba, oxygen hai, còn hydrogen và các halogen có một.

1. *Chỉ có carbon, không có vòng, toàn liên kết đơn.* Giữ $C$ carbon lại với nhau là $C - 1$ liên kết, mỗi carbon sau carbon thứ nhất cần một. Tất cả các carbon có $4C$ liên kết để cho đi, và mỗi liên kết giữa chúng dùng mất hai. Vậy còn lại $4C - 2(C - 1) = 2C + 2$ cho hydrogen. Có nhánh cũng không thay đổi gì, vì số vạch vẫn thế.
2. *Một oxygen không thêm chỗ nào.* Hãy mở một liên kết bất kì và đặt oxygen vào giữa. Nó có hai liên kết, và cả hai đều đã dùng.
3. *Một nitơ thêm một chỗ.* Đặt nó vào một liên kết theo cách ấy. Nó có ba liên kết, đã dùng hai, còn một để trống cho một hydrogen.
4. *Một halogen chiếm chỗ của một hydrogen.* Nó có một liên kết, như hydrogen.
5. *Vậy số hydrogen lớn nhất là* $2C + 2 + N - X$.
6. *Mỗi vòng và mỗi liên kết thêm* nối hai nguyên tử vốn đã ở trong phân tử. Mỗi nguyên tử phải nhường đi một hydrogen. Thế là bớt hai.

Số hydrogen vắng mặt là $2C + 2 + N - X - H$, và một nửa của số ấy là
$$ \text{số vòng} + \text{số liên kết thêm} = \frac{2C + 2 + N - H - X}{2}. $$ {#eq:ske-unsaturation}
:::

::: lean der:ske-unsaturation
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:ske-unsaturation cho mọi phân tử mà mỗi nguyên tử có đúng số liên kết nêu ở đây. Số vòng được đếm là số liên kết phải cắt cho đến khi không còn vòng nào mà phân tử vẫn là một khối liền. Điện tích, và các nguyên tử có số liên kết khác, không nằm trong chứng minh.
:::

Oxygen không có mặt trong kết quả. Thoạt nhìn tưởng là sai, nhưng bước 2 là lí do vì sao không sai. Lưu huỳnh có hai liên kết cũng vậy.

Hãy thử với những gì bạn đếm được, tốt nhất là với các phân tử không có carbon nào. Nước không có carbon và không có nitơ, nên con số là $(2 - 2)/2 = 0$. Ammonia cho $(2 + 1 - 3)/2 = 0$. Với caffeine, $\ce{C8H10N4O2}$, bạn được $(16 + 2 + 4 - 10)/2 = 6$, và @fig:ske-six tìm ra đủ sáu cái trong hình vẽ.

::: figure fig:ske-six {fig=f4-05-six-of-caffeine width=0.9}
Caffeine có hai vòng và bốn liên kết đôi. Hai cộng bốn là sáu, đúng con số mà công thức đòi hỏi.
:::

Khi đếm vòng, hãy đếm mỗi cạnh một lần và lấy những vòng nhỏ nhất. Đường viền ngoài của caffeine là một vòng chín cạnh, nhưng nó ghép từ hai vòng kia nên không tính thêm. Có một cách kiểm tra chắc chắn: số vòng là số vạch bạn phải cắt cho đến khi không còn vòng nào.

## Bốn chất trên một trang {#sec:ske-ledger}

@fig:ske-ledger đặt số hydrogen đang có cạnh số hydrogen có thể chứa. Nếu hình chuyển động được trên màn hình của bạn, hãy chọn một công thức và theo dõi con số. Hãy thử làm cho nó bằng không với tám carbon và bốn nitơ của caffeine.

::: figure fig:ske-ledger {fig=f4-05-unsaturation-ledger width=1 interactive=formula-to-number}
Hydrogen trong bốn phân tử, và những chỗ trống. Hai chỗ trống ứng với một vòng hoặc một liên kết thêm.
:::

::: example ex:ske-ibuprofen (Hình vẽ có đủ không?)
*Hình của bạn mình.* Ibuprofen là $\ce{C13H18O2}$.

*Con số.* Không có N và không có halogen, nên là $(26 + 2 - 18)/2 = 5$.

*Hình vẽ.* Khung thứ nhất trong @fig:ske-layout có một vòng, ba vạch đôi trong vòng và một vạch đôi ở một O. Vậy là $1 + 3 + 1 = 5$. Hình vẽ qua được phép thử.

*Bạn đã thử được điều gì?* Chỉ là không mất vạch đôi nào và không mất vòng nào. Một nhóm $\ce{CH3}$ đặt sai chỗ vẫn cho đúng con số ấy. Muốn chắc về công thức, bạn vẫn phải đếm carbon. Hai phép đếm cộng lại thì bắt được hầu hết các lỗi của cây bút chì.
:::

::: example ex:ske-aspirin (Trong đó có thể có gì?)
*Đã cho.* Aspirin là $\ce{C9H8O4}$, và bạn không có hình vẽ nào.

*Con số.* Đó là $(18 + 2 - 8)/2 = 6$.

*Số 6 nói gì với bạn?* Phân tử có chín carbon mà ít hydrogen, nên hãy nghĩ đến vòng benzene trước. Vòng ấy lấy bốn trong số sáu: một vòng và ba liên kết thêm. Còn lại hai. Công thức có bốn oxygen, nên đoán hai nhóm C=O là hợp lí.

*Trả lời.* Aspirin có một vòng benzene mang hai nhóm. Một nhóm là $\ce{COOH}$, nhóm kia là $\ce{OCOCH3}$, và mỗi nhóm có một C=O. Tổng cộng có một vòng và năm liên kết đôi. Công thức không thể nói cho bạn điều đó. Nó chỉ nói bạn phải đi tìm bao nhiêu cái.
:::

Bốn là một con số đáng nhớ. Khi công thức cho 4 trở lên, và có từ sáu carbon trở lên, thì vòng benzene là thứ đầu tiên nên nghĩ đến. Nó không phải là khả năng duy nhất: một mạch có bốn liên kết đôi cũng cho 4. Trong @lab:ske-hidden, bạn tìm các vòng benzene giữa 36 chất theo cách này, còn @lab:ske-relay cho thấy điều mà một công thức không truyền đi được.

## Nửa con số {#sec:ske-half}

Giả sử bạn đếm một khung của paracetamol và ghi ra $\ce{C8H9O2}$. Con số là $(16 + 2 - 9)/2 = 4{,}5$. Làm gì có nửa cái vòng. Chuyện gì đã xảy ra? @fig:ske-half có hai cách sửa.

::: figure fig:ske-half {fig=f4-05-half-a-number width=1}
Một công thức cho ra nửa con số, và hai cách sửa. Phân tử có lớp ngoài cùng đủ electron thì cho số nguyên.
:::

Bạn đã quên nitơ, và con số nhận ra điều đó. Số lẻ một nửa có thể do một trong ba nguyên nhân: bạn đếm nhầm, hoặc công thức ấy là của một ion, hoặc phân tử có một electron độc thân. Nitrogen monoxide (nitơ monooxit) thuộc loại thứ ba. Với $N = 1$, không có carbon và không có hydrogen, nó cho $(2 + 1)/2 = 1{,}5$. Những phân tử như thế rất ít, nên hãy tìm chỗ nhầm trước.

Còn ion thì sao? Hãy bỏ điện tích đi trước khi đếm. Ion acetate là acetic acid thiếu $\ce{H+}$, vậy hãy trả hydrogen lại và đếm $\ce{C2H4O2}$: con số là 1, ứng với C=O. Ion ammonium thì thừa một $\ce{H+}$, vậy hãy bỏ nó ra và đếm ammonia.

Còn nếu con số nhỏ hơn không thì có nhiều hydrogen hơn số chỗ. $\ce{CH6}$ sẽ có $(2 + 2 - 6)/2 = -1$. Hãy kiểm tra lại công thức, hoặc hỏi xem có phải hai phân tử đã bị viết liền nhau không. Quy tắc này nói về một phân tử liền một khối, với các nguyên tử có số liên kết thông thường. Với một muối, hoặc với sulfuric acid, nơi lưu huỳnh có nhiều hơn hai liên kết, nó không cho bạn điều gì dùng được.

::: check chk:ske-unsaturation
1. Hãy tính con số của vanillin, $\ce{C8H8O3}$, rồi tìm nó trong @fig:ske-vanillin.
2. Một phân tử $\ce{C5H8}$ không có vòng. Hãy nêu hai cách tiêu con số của nó.
3. Diclofenac là $\ce{C14H11Cl2NO2}$. Công thức cho con số nào, và bạn đếm được bao nhiêu trong @fig:ske-letters?
4. Có người đọc từ một hình vẽ ra công thức $\ce{C7H8N}$. Bạn nói gì với họ?
5. Vì sao con số không đổi khi một nhóm OH thế chỗ một hydrogen?
:::
