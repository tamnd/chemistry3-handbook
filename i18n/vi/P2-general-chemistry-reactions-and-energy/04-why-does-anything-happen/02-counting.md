---
title: Đếm
source: content/P2-general-chemistry-reactions-and-energy/04-why-does-anything-happen/02-counting.md
source_hash: fa90a4dd
translator: agent:vi-2026-12
reviewed_by: ""
---

Dãy mười đồng xu nào khó gặp hơn, NNNNNNNNNN hay NSSNSNNSSN? Chẳng dãy nào cả. Đồng thứ nhất hiện đúng mặt của nó với xác suất một phần hai, đồng thứ hai cũng vậy, và cứ thế cho đủ mười đồng. Mỗi dãy có xác suất $1/2^{10}$, tức là 1 trên 1024.

Nếu bạn đã chọn dãy thứ nhất, thì sau câu trả lời sai có một ý đúng. Bạn đã thấy dãy thứ hai là một trong cả một đám đông. Nó có năm mặt ngửa, và 252 trong 1024 dãy có năm mặt ngửa. Chỉ một dãy có mười. *Dãy* này cũng hiếm như dãy kia. *Loại dãy* thì không. Ta cần hai từ để khỏi lẫn hai điều ấy.

::: definition def:why-ways (Cách sắp xếp, cách chia và số cách) {lean="none: các từ cho một phép đếm; bản thân phép đếm đến cùng với quy tắc về số cách"}
Một [cách sắp xếp]{.idx} nói mỗi đồng xu hiện mặt nào, hoặc mỗi hạt ở đâu. Một cách chia chỉ nói mỗi loại có bao nhiêu. Số cách $W$ của một cách chia là số cách sắp xếp của nó.
:::

## Bốn hạt trong hai nửa {#sec:why-four-particles}

Bây giờ thay các đồng xu bằng các hạt. Bốn hạt chuyển động trong một chiếc hộp, và ta chỉ hỏi mỗi hạt ở nửa trái hay nửa phải. @fig:why-four-particles cho thấy mọi trường hợp. Có $2 \times 2 \times 2 \times 2 = 16$ cách sắp xếp và năm cách chia.

::: figure fig:why-four-particles {fig=p2-04-four-particles-two-halves width=1}
Cả 16 cách sắp xếp của bốn hạt có đánh số trong hai nửa của một chiếc hộp. Mỗi cột là một cách chia. Sáu cách sắp xếp có hai hạt ở mỗi bên, và một cách có cả bốn hạt ở bên trái.
:::

Không có gì kéo các hạt về cột giữa. Chúng không biết gì về nhau. Nếu nhìn vào hộp ở nhiều thời điểm, bạn thấy cách chia đều ở 6 trong 16 trường hợp, vì trong cột của nó có sáu chiếc hộp. Cả bốn hạt ở bên trái thì 1 trong 16 trường hợp. Phép đếm này dựa trên một giả thiết.

::: model mod:why-equal-arrangements (Mỗi cách sắp xếp được tính như nhau) {lean="none: một giả thiết về thiên nhiên, không phải một định lí"}
Không có gì đi vào hay đi ra khỏi một hệ, còn bên trong thì các hạt và năng lượng của nó di chuyển được. Sau một thời gian, mọi cách sắp xếp có cùng tổng năng lượng đều có khả năng xảy ra như nhau.
:::

Giả thiết này là một phỏng đoán về thiên nhiên. Nó không đúng ngay lập tức: một khối khí chưa kịp đi ngang chiếc hộp thì vẫn còn ở một bên. Và không ai nhìn được từng cách sắp xếp của một chất khí thật để kiểm tra nó. Ta kiểm tra những gì suy ra từ nó, và ở đó nó đã đứng vững hơn một thế kỉ.

## Đỉnh hẹp lại {#sec:why-narrow-peak}

Với bốn hạt, không sớm thì muộn bạn cũng thấy mọi cách chia. Với nhiều hạt hơn thì khác, như @fig:why-ways-against-split cho thấy.

::: figure fig:why-ways-against-split {fig=p2-04-ways-against-split width=1 interactive=ways-against-split}
Số cách của mỗi cách chia, với 4, 20 và 100 hạt. Mỗi đồ thị được vẽ cao bằng số lớn nhất của nó, ghi ở phía trên. Đỉnh trở nên hẹp.
:::

::: example ex:why-coins (Một trăm đồng xu)
Một trăm đồng xu có $2^{100} = 1{,}268\times10^{30}$ cách sắp xếp. Toàn mặt ngửa là một trong số đó. Cách chia có 50 mặt ngửa có thể xảy ra theo
$$ W = \frac{100!}{50!\;50!} = \qty{1.009e29}{} $$
cách, tức là 8 trong mỗi 100 lần tung. Nếu cộng các cách chia từ 40 đến 60 mặt ngửa, bạn được 96 trong mỗi 100 lần tung.

Phải đợi bao lâu để có 100 mặt ngửa? Mỗi lần tung mất mười giây. Bạn cần khoảng $1{,}268\times10^{30}$ lần tung, tức là $1{,}268\times10^{31}$ giây. Một năm có $3{,}156\times10^{7}$ giây, nên đó là khoảng $4\times10^{23}$ năm. Hãy nhờ một tỉ người giúp, mỗi người tung một lần mỗi giây. Vẫn phải mất $4\times10^{13}$ năm, tức là 40 nghìn tỉ năm.
:::

Hãy so với điều bạn đoán ở đầu chương. Có thể bạn đã viết vài năm. Không định luật nào cấm 100 mặt ngửa. Nó chỉ là một dãy giữa nhiều dãy đến mức sẽ không ai nhìn thấy nó.

Độ rộng của đỉnh có một quy tắc. Môn thống kê cho ta quy tắc ấy, còn ở đây ta chỉ dùng nó. Với $N$ hạt, số hạt ở bên trái lệch khỏi một nửa của $N$ chừng $\tfrac{1}{2}\sqrt{N}$. Với 100 hạt thì đó là 5. Với $10^{22}$ hạt, tức là không khí trong một cái chai nhỏ, thì đó là $5\times10^{10}$. Con số ấy lớn, nhưng so với toàn bộ thì chỉ là 5 phần trong một nghìn tỉ phần. Không dụng cụ nào đo được một chênh lệch nhỏ như thế. Vì vậy với một chất khí thật bạn không thấy đỉnh nào cả. Bạn thấy một kết quả, lần nào cũng thế.

## Vì sao khí tràn ra cả hai bình {#sec:why-gas-expands}

@fig:why-gas-expands lấy 40 hạt ở nửa trái của một chiếc hộp rồi bỏ vách ngăn đi. Mỗi hạt bay thẳng cho đến khi chạm thành hộp. Ở hình cuối chúng đã trải khắp chiếc hộp.

::: figure fig:why-gas-expands {fig=p2-04-gas-expands width=1}
Bốn mươi hạt sau khi vách ngăn bị bỏ đi. Con số dưới mỗi nửa cho biết ở đó có bao nhiêu hạt. Tính bằng máy: mỗi hạt giữ nguyên tốc độ và không gặp các hạt khác.
:::

Không có lực nào kéo chúng sang phải. Chỗ của chúng lúc đầu là một cách sắp xếp vào hai nửa, còn bây giờ có $2^{40}$ cách mở ra cho chúng, khoảng một nghìn tỉ. Trong khi bay, chúng đi từ cách sắp xếp này sang cách sắp xếp khác, và gần như mọi cách đều có chừng 20 hạt ở mỗi bên.

Còn đoạn phim chạy ngược thì sao? Nó không phá quy tắc chuyển động nào. Hãy quay ngược vận tốc của từng hạt ở hình cuối, và cả 40 hạt bay về bên trái. Nhưng bạn phải quay tất cả, và quay thật chính xác. Nếu không ai giúp, khí có xác suất 1 trên $2^{40}$ để ở bên trái tại một thời điểm đã cho. Với bốn hạt thì xác suất là 1 trên 16, và bạn sớm được thấy đoạn phim giả. Với 40 hạt, bạn có thể nhìn một triệu lần mỗi giây và đợi chừng 13 ngày. Với $10^{22}$ hạt thì đợi cũng vô ích.

Phẩm màu trong cốc nước của phim A cũng là câu chuyện ấy, chỉ khác là thứ được đếm là các chỗ trong nước. @fig:why-mixing-dye cho thấy một chiếc cốc và một đám mười phân tử ở ba thời điểm.

::: figure fig:why-mixing-dye {fig=p2-04-mixing-dye width=1}
Một giọt phẩm màu trong nước, và mười phân tử phẩm màu giữa 200 chỗ. Ở mỗi bước, một phân tử phẩm màu đổi chỗ với một phân tử bên cạnh, theo một hướng do ngẫu nhiên chọn. Tính bằng máy; các chiếc cốc là hình vẽ.
:::

Lúc đầu, mười phân tử phẩm màu của giọt nằm sát nhau trong mười chỗ, và chỉ có một cách như thế. Nếu chúng được nằm ở bất cứ đâu trong 200 chỗ, thì có $2{,}2\times10^{16}$ cách. Các bước sang trái cũng nhiều như các bước sang phải. Phẩm màu loang ra vì bên ngoài giọt có nhiều chỗ để đến hơn bên trong rất nhiều.

## Năng lượng cũng có cách sắp xếp {#sec:why-packets}

Cà phê nóng nguội đi, và từ tách sang bàn không có gì di chuyển ngoài năng lượng. Ta có đếm được thứ đó không? Có, vì một nguyên tử trong chất rắn không thể giữ một lượng năng lượng tuỳ ý. Nó nhận năng lượng thành từng gói cùng một cỡ. Ở đây ta dùng điều này như một sự thật có sẵn, còn Tập P3 cho thấy nó từ đâu ra.

Hãy hình dung một chất rắn như một dãy chỗ, mỗi chỗ giữ được 0, 1, 2 hoặc nhiều gói hơn. Hai gói trên ba chỗ có thể nằm theo sáu cách: 200, 020, 002, 110, 101 và 011.

::: example ex:why-packets (Bốn gói trong hai vật rắn nhỏ)
Vật rắn A có ba chỗ và vật rắn B có ba chỗ. Cả hai cùng nhau giữ bốn gói. Ba chỗ giữ 0, 1, 2, 3 hoặc 4 gói theo 1, 3, 6, 10 hoặc 15 cách. Mỗi cách của A đi với mỗi cách của B, nên số cách được nhân với nhau:

| số gói trong A | số gói trong B | số cách của A | số cách của B | $W$ |
| --- | --- | --- | --- | --- |
| 4 | 0 | 15 | 1 | 15 |
| 3 | 1 | 10 | 3 | 30 |
| 2 | 2 | 6 | 6 | 36 |
| 1 | 3 | 3 | 10 | 30 |
| 0 | 4 | 1 | 15 | 15 |

Tổng là 126. Hãy bắt đầu với cả bốn gói ở A, tức là vật nóng. Cho B chạm vào nó và đợi. Bây giờ, trong 36 trên 126 trường hợp bạn thấy mỗi bên có hai gói.
:::

Lại một lần nữa cách chia đều có nhiều cách nhất, và lại một lần nữa nó chỉ hơn chút ít trong một hệ nhỏ. Vậy hãy để các vật rắn lớn lên.

::: simulation sim:why-two-blocks (Hai vật rắn chạm nhau) {sim=two-blocks}
Vật rắn A có 25 chỗ và 40 gói. Vật rắn B có 25 chỗ và 10 gói. Ở mỗi bước, chương trình lấy ngẫu nhiên hai trong 50 chỗ và chuyển một gói từ chỗ thứ nhất sang chỗ thứ hai, nếu chỗ thứ nhất có gói. Nó không xem một chỗ thuộc về vật nào, cũng không xem vật nào có nhiều hơn.
:::

Các gói đi về phía nào? @fig:why-quanta có câu trả lời của chương trình.

::: figure fig:why-quanta {fig=p2-04-quanta-in-two-solids width=1 interactive=quanta-in-two-solids}
Hai vật rắn chia nhau 50 gói năng lượng. Bên trái: lúc đầu, và chính những chỗ ấy sau 1000 bước. Bên phải: số gói trong vật rắn A ở ba lần chạy chương trình. Tính bằng `two-blocks`.
:::

Các gói đi từ A sang B, dù không bước nào thiên vị bên nào. Lúc đầu 21 chỗ của A có gói để cho, còn ở B chỉ có 9 chỗ. Vì thế nhiều bước hơn xuất phát từ A. Khi hai vật có số gói trên mỗi chỗ gần như nhau, thì số gói đi chiều này bằng số gói đi chiều kia. Các con số vẫn nhảy lên nhảy xuống, nhưng chúng ở quanh 25.

## Nhiệt độ bằng nhau là gì {#sec:why-equal-temperature}

Hãy để chương trình chạy thật lâu và ghi lại mỗi cách chia xuất hiện bao nhiêu lần. @fig:why-ways-of-sharing so điều đó với phép đếm số cách. Hai bên khớp nhau, và đây là một phép kiểm tra chương trình, vì chương trình đi từ các bước còn phép đếm đi từ các cách sắp xếp.

::: figure fig:why-ways-of-sharing {fig=p2-04-ways-of-sharing width=1}
Xác suất để vật rắn A giữ một số gói cho trước trong 50 gói. Các thanh: 100 lần chạy của `two-blocks`, mỗi lần 20 000 bước. Các chấm: số cách của cách chia ấy, chia cho tổng số cách. Bên trái: 25 và 25 chỗ. Bên phải: 10 và 40 chỗ.
:::

Ở bên phải, vật rắn A có 10 chỗ và B có 40. Bây giờ đỉnh không nằm ở một nửa năng lượng. Nó nằm gần 10 gói cho A và 40 gói cho B, tức là ở cả hai vật mỗi chỗ một gói. Vật nhỏ có ít năng lượng hơn vật lớn, vậy mà không còn nhiệt chảy giữa chúng nữa.

Bạn biết trạng thái này từ đời thường. Một chiếc thìa để trong nồi canh có nhiệt độ của canh, dù nó có ít năng lượng hơn nhiều. Khi hai vật chạm nhau, năng lượng đi từ vật này sang vật kia cho đến khi đạt tới cách chia có nhiều cách nhất. Khi ấy ta nói chúng có cùng [nhiệt độ]{.idx}. Với hai vật rắn cùng loại, điều đó nghĩa là số gói trên mỗi chỗ bằng nhau. Với hai chất khác nhau thì các gói có cỡ khác nhau, và ta cần một thước đo tốt hơn. @sec:why-cold-counts-more dựng nên thước đo ấy.

@sec:why-shared nói rằng "chưa từng" có tách cà phê nào tự trở nên nóng hơn căn phòng. Phép đếm cho câu này nghĩa chính xác của nó. Các vật rắn nhỏ của chúng ta có lúc quay trở lại thật. Cứ khoảng 860 lần nhìn thì có 1 lần vật rắn A lại có từ 40 gói trở lên, như lúc đầu. Với 250 và 250 chỗ cùng 500 gói, khoảng lệch thường gặp so với điểm giữa là 3 phần trăm năng lượng. Với một chiếc thìa có $10^{22}$ chỗ, nó chưa đến 1 phần trong một trăm tỉ phần. Một chiếc tách tự nóng hơn căn phòng thì không bị cấm. Nó là một lần tung $10^{22}$ đồng xu mà tất cả đều ngửa.

::: check chk:counting
1. Hãy vẽ hoặc kể ra các cách sắp xếp của ba hạt trong hai nửa. Có bao nhiêu cách chia, và mỗi cách chia có bao nhiêu cách?
2. Bạn tung 20 đồng xu và được 10 mặt ngửa. Một bạn khác được 20 mặt ngửa. Cách chia của bạn dễ gặp hơn bao nhiêu lần? @fig:why-ways-against-split có con số này.
3. Một vách ngăn chia chiếc hộp thành hai nửa bằng nhau, và 40 hạt ở nửa trái. Bạn bỏ vách ngăn đi. Trước đó mỗi hạt chỉ có một nửa để ở. Số cách sắp xếp tăng lên bao nhiêu lần?
4. Trong @fig:why-ways-of-sharing, ở bên phải, vật rắn A bắt đầu với 40 gói trên 10 chỗ. Nó mất khoảng bao nhiêu gói, và vật nào ấm lên?
:::
