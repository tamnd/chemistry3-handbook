---
title: Nhanh và chậm
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/04-fast-and-slow.md
source_hash: e1d0056a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một chất phân huỷ nhanh, với hằng số tốc độ 100 mỗi giây. Sau một phần mười giây, nó gần như chẳng còn gì. Bạn muốn đi theo nó từng bước, như ở @sec:step-through-time, và bạn không cần nhiều chữ số. Vậy bạn chọn bước 0,030 s. Trông có vẻ đủ ngắn.

::: example ex:num-stiff (Một sự phân huỷ mà lại lớn lên)
Trong một bước, phần $100 \times 0{,}030 = 3$ của lượng đang có biến mất. Thế là gấp ba lần lượng đang có. Vậy mỗi bước nhân với $1 - 3 = -2$. Hãy bắt đầu từ 1 và đi bốn bước trước khi đọc tiếp.

$$ 1 \to -2 \to 4 \to -8 \to 16 $$

Đáng lẽ chất ấy phải hết. Trong bảng của bạn, nó nhiều gấp mười sáu lần lúc đầu, và trước đó một bước thì có âm tám.
:::

Bạn không tính sai chỗ nào, và quy tắc cũng đúng. @fig:num-blow-up đặt chặng đi ấy cạnh đường cong đúng.

::: figure fig:num-blow-up {fig=f1-13-blow-up width=1}
Một sự phân huỷ với $k = 100$ mỗi giây, đi những bước 0,030 s. Bước đầu tiên theo độ dốc lớn lúc bắt đầu mà xuống sâu dưới không. Ở đó độ dốc hướng lên, và bước tiếp theo ném bạn vọt qua phía trên.
:::

## Một bước được dài bao nhiêu? {#sec:num-how-long}

::: derivation der:num-stable (Thừa số của một bước) {lean="none: hai dòng đại số và một nhận xét về luỹ thừa của một số"}
Với quy tắc $\mathrm{d}y/\mathrm{d}t = -ky$, một bước theo phương pháp Euler cho
$$ y_\text{mới} = y - k\,\Delta t\,y = (1 - k\,\Delta t)\,y. $$ {#eq:num-forward-factor}
Vậy $n$ bước nhân giá trị lúc đầu với $(1 - k\,\Delta t)^n$. Tích này chỉ tắt dần nếu số trong ngoặc nằm giữa $-1$ và 1. Nó luôn nhỏ hơn 1. Nó lớn hơn $-1$ chừng nào
$$ k\,\Delta t < 2. $$ {#eq:num-stable}
Nếu bạn cũng không muốn nhảy qua số không, thì số trong ngoặc không được âm, và khi đó $k\,\Delta t$ nhiều nhất là 1.
:::

Với $k = 100$ mỗi giây, giới hạn là 0,020 s. Bước ngắn hơn thế thì có sai số, và sai số nhỏ đi khi bạn rút ngắn bước. Bước dài hơn thế thì không có sai số nào để nói là lớn bằng chừng nào, vì cứ mỗi bước nó lại lớn thêm. @fig:num-three-steps cho thấy một trường hợp nhỏ hơn 1, một trường hợp giữa 1 và 2, và một trường hợp lớn hơn 2.

::: figure fig:num-three-steps {fig=f1-13-three-steps width=1 interactive=step-too-long}
Cùng một sự phân huỷ với ba độ dài của bước. Với $k\,\Delta t = 0{,}5$, đường gấp khúc đi xuống hơi thấp quá. Với 1,5, nó lắc qua lắc lại rồi đứng yên. Với 3, nó ra khỏi hình.
:::

Trông đó không phải là chuyện lớn. Một quá trình xong trong một phần mười giây thì cần những bước một phần trăm giây, vậy mười hay hai mươi bước là đủ. Ai lại muốn đi theo nó lâu hơn?

## Kẻ nhanh đã đi rồi mà vẫn cai quản {#sec:num-still-rules}

Bạn sẽ muốn, nếu bên cạnh nó có một thứ chậm. Cho A biến chậm thành R, và R biến nhanh thành P. Hằng số tốc độ thứ nhất là 0,10 mỗi giây, hằng số thứ hai là 100 mỗi giây. Nhiều phản ứng trong ngọn lửa và trong không khí có một chất R như thế. Nó sinh ra chậm và bị dùng hết gần như tức thì, nên không bao giờ có nhiều.

Bạn nói được chuyện gì sẽ xảy ra. Trong vài phần trăm giây, R tích lại. Rồi mất đi bao nhiêu thì sinh ra bấy nhiêu: $100\,\mathrm{R} = 0{,}10\,\mathrm{A}$. Từ đó trở đi R bằng một phần nghìn của A, và nó theo A đi xuống trong phút tiếp theo. Bước chậm đầu tiên là cái cổng, như ở @sec:fas-gate, và mọi thứ còn lại chờ nó.

Vậy bạn muốn nhìn một phút, với những bước chừng một giây. Nhưng bước phải ngắn hơn 0,020 s, nếu không thì R nổ tung. Phần bên trái của @fig:num-stiff-pair cho thấy điều đó với bước 0,025 s.

::: figure fig:num-stiff-pair {fig=f1-13-stiff-pair width=1}
Lượng R, tính bằng phần nghìn của lượng A lúc đầu. Trái: 0,2 s đầu tiên, với những bước tiến 0,025 s. Phải: 20 s, với những bước lùi của mục sau, mỗi bước dài 1 s. Các đường cong màu đen là công thức.
:::

Sau một giây, tức là 40 bước như thế, A bằng 0,905, đúng đến ba chữ số. Còn với R, bảng nói $-11{,}068$.

Bạn có thể đi bước ngắn lúc đầu rồi đi bước dài hơn về sau, khi R đã yên, được không? Không. Đúng là R đã yên, nhưng bước của bạn không biết điều đó. Giả sử R lệch đi một phần triệu. Một bước 0,025 s nhân sai số nhỏ ấy với $1 - 2{,}5 = -1{,}5$. Sau mười bước nó lớn gấp 58 lần, và sau một trăm bước nó lớn gấp $4 \times 10^{17}$ lần. Quá trình nhanh đã xong từ lâu mà vẫn quyết định độ dài của bước. Cho một phút, bạn cần ít nhất $60/0{,}020 = 3000$ bước, để đi theo một đường cong mà bạn vẽ được bằng một nét tay.

Một bộ tốc độ như vậy gọi là **phương trình cứng** (*stiff equation*). Trong đó có cái nhanh, có cái chậm, và bạn muốn đi theo cái chậm. Cái tên ấy có trong một bài báo năm 1952 của Curtiss và Hirschfelder [@curtiss1952], làm việc ở khoa hoá học tại Madison, bang Wisconsin. Ví dụ của họ là một gốc tự do sinh ra và mất đi nhanh đến mức hai tốc độ gần như triệt tiêu nhau. Người gửi bài báo đến tạp chí là Farrington Daniels, cũng chính là Daniels đã đo nitrogen pentoxide ở @sec:step-through-time 31 năm trước đó.

Các khoảng thời gian có thể cách nhau xa đến đâu? @fig:num-hare-and-tortoise cho thấy thời gian sống trong một bộ phản ứng, bộ phản ứng lấy propene ra khỏi không khí.

::: figure fig:num-hare-and-tortoise {fig=f1-13-hare-and-tortoise width=1}
Các chất khác nhau tồn tại bao lâu trong hoá học của propene trong không khí. Thang đi theo những thừa số bằng nhau. Dữ liệu: [@rastigejev2007].
:::

Một gốc OH tồn tại vài giây, còn carbon monoxide tồn tại vài tuần. Một tuần có 604 800 giây. Với những bước đủ ngắn cho OH, bạn sẽ cần chừng vài trăm nghìn bước cho một tuần, và phải làm thế cho mọi nơi trên bản đồ. Một mô hình không khí có hàng trăm chất và hàng nghìn địa điểm. Vì vậy các nhà hoá học đã phải tìm một kiểu bước tốt hơn.

## Hỏi ở cuối bước {#sec:num-backward-step}

Bước tiến đọc độ dốc ở đầu bước và tin nó quá lâu. Độ dốc nói "xuống, và nhanh", thế là bước ấy đâm thủng sàn nhà. Nếu bạn lấy độ dốc ở *cuối* bước thì sao? Ở cuối bước, chất ấy còn ít hơn, nên độ dốc thoải hơn. Nó không bao giờ dẫn xuống dưới không, vì tại không thì chẳng còn độ dốc nào. @fig:num-backward so sánh hai cách.

::: figure fig:num-backward {fig=f1-13-backward width=1}
Một bước với $k\,\Delta t = 1{,}5$, đi theo hai cách. Bước lùi có độ dốc thuộc về chính chỗ nó đáp xuống.
:::

Chỗ khó thì rõ rồi. Bạn chưa biết điểm cuối, vậy làm sao biết độ dốc ở đó? Hãy gọi điểm cuối là $y_\text{mới}$ và viết ra điều bạn muốn ở nó:
$$ y_\text{mới} = y - k\,\Delta t\,y_\text{mới}. $$ {#eq:num-backward}
Ẩn đứng ở cả hai vế. Đó là một phương trình, và phương trình này thì bạn giải được. Chuyển cả hai sang vế trái, bạn có $(1 + k\,\Delta t)\,y_\text{mới} = y$, nên
$$ y_\text{mới} = \frac{y}{1 + k\,\Delta t}. $$ {#eq:num-backward-factor}
Đây là [bước lùi của Euler]{.idx}. Thừa số nằm giữa 0 và 1 với mọi độ dài của bước. Với $k\,\Delta t = 3$, nó là một phần tư, và chặng đi từng nổ tung giờ thành 1; 0,25; 0,0625; 0,0156. @fig:num-three-factors đặt hai thừa số cạnh thừa số đúng, $\mathrm{e}^{-k\Delta t}$.

::: figure fig:num-three-factors {fig=f1-13-three-factors width=1}
Một bước nhân với thừa số nào. Cho đến khoảng 0,3, cả ba gần nhau. Sau đó bước tiến lặn xuống dưới trục, và quá 2 thì nó hỏng hẳn.
:::

::: example ex:num-backward (Hai chất, mỗi lần một giây)
Hãy đi theo A và R bằng những bước lùi 1 s. A mất 0,10 mỗi giây, nên một bước chia nó cho 1,10. R nhận phần A đã mất, rồi bị chia cho $1 + 100 = 101$.

*Bước thứ nhất.* A thành $1/1{,}10 = 0{,}9091$. Phần đã mất là 0,0909. R thành $(0 + 0{,}0909)/101 = 0{,}000\,900$.

*Bước thứ hai.* A thành 0,8264, và mất 0,0826. R thành $(0{,}000\,900 + 0{,}0826)/101 = 0{,}000\,827$.

Hãy làm bước thứ ba. Bạn phải tìm được 0,7513 và 0,000 752. Công thức có 0,7408 và 0,000 742.
:::

Mỗi bước này dài gấp 50 lần bước dài nhất mà cách đi tiến chịu nổi. Một phút cần 60 bước chứ không phải 3000.

## Cái giá của sự êm ả {#sec:num-price}

Hãy nhìn lại @fig:num-three-factors lần nữa. Tại $k\,\Delta t = 3$, bước lùi giữ lại 0,25, còn sự thật là 0,05. Vậy bước lùi thì êm, nhưng không chính xác. Khi các bước ngắn, nó sai gần bằng một bước tiến, nhưng về phía ngược lại, và nửa bước lại cho nửa sai số. Với R trong hai chất của ta, điều đó không hại gì. R sai trong khoảnh khắc đầu tiên, rồi các bước đưa nó về đúng chỗ và giữ nó ở đó. Nhưng nếu cái bạn muốn thấy chính là một phần trăm giây đầu tiên, thì với phương pháp này bạn cũng cần những bước ngắn.

::: remark rem:num-calm-is-not-right (Êm không có nghĩa là đúng)
Nổ tung có một mặt tốt: chẳng ai tin nó. Đi lùi với những bước quá dài thì được một đường cong trơn tru, trông đẹp mà sai. Bạn phát hiện ra điều đó bằng cách cũ, tính lần thứ hai với nửa bước.
:::

Cái giá thứ hai là phương trình. Với một tốc độ tỉ lệ với $y$, chỉ cần một dòng. Bây giờ cho hai phân tử gặp nhau, để tốc độ là $k y^2$. Khi đó bước lùi đòi
$$ y_\text{mới} + k\,\Delta t\,y_\text{mới}^2 = y. $$ {#eq:num-backward-two}
Mỗi bước là một phương trình bậc hai. Có hai mươi chất thì là hai mươi phương trình cùng một lúc, và không công thức nào giúp được. Nhưng ta có dụng cụ cho việc này. Tiếp tuyến ở @sec:follow-the-tangent tìm ra nghiệm, và nó có sẵn một điểm xuất phát tốt, đó là $y$ của bước trước. Vì thế một chương trình giải phương trình cứng có Newton ở bên trong, và bước nào cũng gọi đến ông.

Vậy mỗi bước tốn công hơn, nhưng số bước ít hơn nhiều. Khi mọi tốc độ xấp xỉ nhau, các phương pháp tiến thắng. Khi không phải thế, các phương pháp kia thắng. Chương trình thường có cả hai loại, và người dùng phải chọn. Nếu một phép tính bằng phương pháp tiến cứ bò từng chút trong khi trên các đường cong dường như chẳng có gì xảy ra, thì có lẽ các phương trình là phương trình cứng.

::: check chk:fast-and-slow
1. Một chất phân huỷ với $k = 4$ mỗi giây. Một bước tiến nhiều nhất được dài bao nhiêu, nếu chặng đi không được nổ tung? Và bao nhiêu, nếu nó cũng không được lắc qua lắc lại?
2. Bắt đầu từ 100 với $k = 4$ mỗi giây. Hãy đi ba bước *lùi* 0,5 s. Công thức cho $100\,\mathrm{e}^{-6} = 0{,}25$. Điều này nói gì về êm và đúng?
3. A biến thành R với 0,10 mỗi phút, và R biến thành P với 50 mỗi phút. Bạn muốn đi theo một giờ bằng bước tiến. Bạn cần ít nhất bao nhiêu bước?
4. Có người nói: "Một sự phân huỷ với $k = 100$ mỗi giây là phương trình cứng, vì 100 là số lớn." Câu ấy thiếu điều gì?
5. Hai phân tử gặp nhau, và $k\,\Delta t = 1$ theo đơn vị của $y$. Bắt đầu từ $y = 1$ và đi một bước lùi. So với công thức ở @sec:fas-second-order, công thức ấy cho 0,5.
:::

Giờ bạn tìm được nghiệm, và đi theo được một phản ứng không có công thức. Trong cả hai trường hợp, bạn nhận được một con số có nhiều chữ số, và chương trình in ra nó chẳng đỏ mặt khi nó sai. Làm sao bạn biết được?
