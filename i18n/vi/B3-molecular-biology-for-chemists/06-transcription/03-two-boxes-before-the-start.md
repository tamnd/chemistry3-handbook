---
title: Hai cái hộp trước chỗ bắt đầu
source: content/B3-molecular-biology-for-chemists/06-transcription/03-two-boxes-before-the-start.md
source_hash: efb608c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại thư viện. Cỗ máy có thể ngồi xuống DNA ở bất cứ đâu. DNA có điện tích âm, cỗ máy có một cái rãnh với điện tích dương, vì vậy nó hơi dính vào mọi chỗ. Nó trượt đi, rơi ra rồi lại đáp xuống. Phần lớn thời gian nó ngồi giữa một quyển sách, nơi nó chẳng có việc gì.

Điều gì làm cho một chỗ khác đi?

## Những chỗ mở đầu xếp dưới nhau {#sec:trx-beginnings}

Bạn tìm ra được mà không cần phòng thí nghiệm. Hãy lấy đoạn văn bản đứng trước nhiều gen, viết các đoạn dưới nhau sao cho các chỗ bắt đầu nằm trong một cột, rồi nhìn *dọc xuống* theo các cột.

::: figure fig:trx-beginnings {fig=b3-06-beginnings-under-one-another width=1}
Mười đoạn mở đầu, tự đặt ra cho trang này, với năm chữ đầu của lời nhắn ở bên phải. Ở hai chỗ, các cột không ngẫu nhiên. Các chữ khớp với hai từ được tô màu.
:::

Trước hết là một lời về các con số. Chữ đầu tiên của lời nhắn có tên là +1. Chữ trước nó là −1, và không có số không. Vậy "−10" là mười chữ trước chỗ bắt đầu.

Trong hình, phần lớn các cột là một mớ lẫn lộn của cả bốn chữ. Nhưng gần −10, các chữ T, A, T, A, A, T gặp nhiều hơn mức ngẫu nhiên, và gần −35 thì đó là T, T, G, A, C, A. *Không hàng nào trong mười hàng có cả hai từ mà không có lỗi.* Vậy mà khi nhìn dọc xuống, bạn vẫn thấy hai từ.

Với những chỗ mở đầu thật thì cũng thế. Năm 1987, Harley và Reynolds thu thập 263 chỗ như vậy từ *E. coli* [@harley1987]. Các chữ hay gặp nhất là TTGACA gần −35 và TATAAT gần −10. Trong 92 trên 100 trường hợp, giữa hai từ có 16, 17 hoặc 18 chữ. Và ba trong bốn chỗ bắt đầu nằm sau từ thứ hai 6, 7 hoặc 8 chữ.

::: definition def:trx-promoter (Vùng khởi động) {lean="none: một định nghĩa của một từ, không có gì để chứng minh"}
Một **vùng khởi động** (tiếng Anh là *promoter*) là một đoạn DNA trước một gen, nơi một RNA polymerase gắn vào và khởi đầu. Vị trí và chiều của nó quyết định lời nhắn bắt đầu ở đâu và mạch nào được đọc.
:::

Hai từ ấy có tên là hộp −35 và hộp −10. Hộp thứ hai mang tên người đã mô tả nó năm 1975, David Pribnow. Hai từ được viết trên mạch được in, và chúng được đọc như một đôi với một khoảng cách cố định. Vì vậy chúng cũng cho cỗ máy một chiều đi. Nếu bạn quay ngược một vùng khởi động, cỗ máy đi theo chiều kia và đọc mạch kia.

## Một chỗ tốt đến đâu? {#sec:trx-letter-heights}

"Có hộp" hay "không có hộp" thì quá thô. Hãy nhìn các tỉ lệ. Với hộp −10, người ta thấy các chữ với những tỉ lệ này [@wikipediapribnow2026]:

::: figure fig:trx-letter-heights {fig=b3-06-picture-of-letters width=1}
Mỗi chữ của từ TATAAT đứng đúng chỗ của nó ở phía trước các gen của *E. coli* thường đến mức nào. Vạch đứt nét là mức do ngẫu nhiên.
:::

Hai chữ đầu và chữ cuối là những chữ chung thuỷ. Ba chữ ở giữa chỉ có mặt trong khoảng một nửa số chỗ mở đầu. Bao nhiêu chỗ mở đầu có đủ cả sáu? Nếu các chữ không phụ thuộc vào nhau thì sẽ là

$$ \qty{0.82}{} \times \qty{0.89}{} \times \qty{0.52}{} \times \qty{0.59}{} \times \qty{0.49}{} \times \qty{0.89}{} = \qty{0.098}{} , $$

tức là một trong mười. Trung bình một chỗ mở đầu có 4,2 chữ đúng trong sáu chữ. *Một cái hộp hoàn hảo là ngoại lệ.* Vì sao một tế bào lại sống với những cái tên viết sai chính tả? Vì chính tả là một cái núm chỉnh âm lượng. Một chỗ khớp tốt thì hay được tìm ra, và gen của nó hay được đọc. Một chỗ khớp kém thì thỉnh thoảng mới được tìm ra. Tế bào không cần cùng một số mảnh giấy cho mọi công thức.

Để dùng riêng, ta làm một cái thước nhỏ. Mỗi chữ khớp mang lại điểm, cứ mười phần trăm trong tỉ lệ của nó thì được một điểm, làm tròn: 8 cho chữ T đầu tiên, 9 cho chữ A, rồi 5, 6, 5 và 9 cho chữ T cuối. Một cái hộp hoàn hảo có 42 điểm.

::: check chk:trx-score-a-place
::: figure fig:trx-check-score {fig=b3-06-check-score-a-place width=1}
Điểm cho các chữ của hộp −10, và ba chỗ từ một gen tự đặt ra.
:::

1. Các chỗ a, b và c có bao nhiêu điểm?
2. Chỗ nào có nhiều chữ khớp hơn, b hay c? Chỗ nào có nhiều điểm hơn?
3. Ba chỗ tranh nhau cùng một cỗ máy. Bạn sẽ đặt cược vào chúng theo thứ tự nào?
:::

## Không hiếm chút nào {#sec:trx-by-chance}

Đã đến lúc xem dự đoán của bạn. TATAAT đứng trong văn bản bao nhiêu lần do *ngẫu nhiên*?

Ở mỗi chỗ có bốn chữ để chọn. Vậy chữ đầu khớp trong một trên bốn trường hợp, hai chữ đầu trong một trên 16, và cả sáu chữ trong một trên $4^6 = 4096$. Tín hiệu có thể đứng trên mạch nào cũng được. Vì vậy bạn đếm các chữ của cả hai mạch, rồi chia:

$$ \text{số chỗ ngẫu nhiên} = \frac{\text{số chữ trên cả hai mạch}}{4^n} . $$ {#eq:trx-chance-matches}

::: example ex:trx-chance-boxes (Một túi tên giả)
*Một hộp.* Hai mạch của *E. coli* có $2 \times 4{,}64 = 9{,}28$ triệu chữ. Vậy ta chờ đợi

$$ \frac{\qty{9.28}{} \times 10^6}{4096} = 2266 $$

chỗ đọc là TATAAT mà không có nghĩa gì. Câu trả lời đúng của phần dự đoán là *khoảng 2000*.

*Hai hộp.* Bây giờ hãy đòi đủ mười hai chữ, với đúng 17 chữ giữa hai từ. Đó là $9{,}28 \times 10^6 / 4^{12} = 0{,}55$ chỗ. Nếu khoảng cách 16 hoặc 18 cũng được thì nhiều gấp ba, 1,7.

*Kiểm tra.* Từ sáu lên mười hai chữ, con số giảm 4096 lần, và $2266/4096 = 0{,}55$.

*Nhìn lại.* Một hộp thì còn xa mới đủ cho 4288 gen. Hai hộp hoàn hảo thì đủ chắc chắn. Nhưng các hộp thật không hoàn hảo. Nếu bạn cho phép hai hoặc ba lỗi, những chỗ ngẫu nhiên lại kéo về từng đám. Bài thực hành của chương này cho thấy điều đó chỉ trên một trang.
:::

Phép tính coi văn bản là ngẫu nhiên, với bốn chữ thường gặp như nhau. Ở *E. coli* thì gần đúng như vậy. Trong một văn bản có nhiều A và T sẽ có nhiều chỗ giống TATAAT hơn mức công thức nói.

::: figure fig:trx-chance-need {fig=b3-06-chance-against-need interactive=chance-against-need width=1}
Số chỗ ngẫu nhiên khi tín hiệu dài ra. Mỗi chữ thêm vào lấy đi ba phần tư. Vạch ngang là một chỗ trong toàn bộ văn bản.
:::

Hãy đi dọc theo đường cong. Với *E. coli*, vạch "chưa đến một chỗ ngẫu nhiên" bị vượt qua giữa 11 và 12 chữ. Bộ gen người có 6,11 tỉ chữ trên hai mạch. Ở đó bạn cần 17 chữ. Hãy nhớ con số này, vì với sáu chữ, bạn tìm thấy trong nó 1,5 triệu chỗ ngẫu nhiên. Đó là lí do có mục thứ năm.

## Một bộ phận tìm ra rồi rời đi {#sec:trx-sigma}

Ai đọc các hộp? Không phải chính cỗ máy. Nó có năm bộ phận lo việc viết, và chúng không phân biệt được chỗ bắt đầu với bất cứ chỗ nào khác. Bộ phận thứ sáu đến rồi đi. Nó có tên là *sigma*, σ, và chính nó gắn vào các chữ ở −35 và −10 [@wikipediasigma2026].

::: figure fig:trx-sigma {fig=b3-06-a-part-that-finds-and-leaves width=1}
Bộ phận sigma đang làm việc. Nó tìm ra hai hộp, nó giúp mở chuỗi xoắn, và sau những chữ đầu tiên nó rời ra. Cỗ máy đi tiếp mà không có nó.
:::

Đó là một cách làm việc gọn gàng. Một bộ phận bám vào chỗ bắt đầu thì không được bám mãi, nếu không cỗ máy sẽ không bao giờ đi được. Vì vậy kẻ giữ chỗ buông ra, hay ít nhất là nới lỏng, khi lời nhắn dài khoảng mười chữ. Trước đó có một thời gian của những lần xuất phát hụt: cỗ máy làm một mẩu ngắn vài chữ, đánh rơi nó, rồi bắt đầu lại [@wikipediabacterialtranscription2026]. Một cỗ máy mãi không rời được vạch xuất phát là một hình ảnh an ủi cho tất cả chúng ta.

*E. coli* có bảy loại sigma. Loại mang số 70 lo việc nhà, và nó đọc hai từ của mục này. Các loại khác đọc những từ khác, chẳng hạn khi tế bào bị nóng quá. Nếu bạn đổi người đọc, cả một bộ sách khác được mở ra. Một bộ phận nhỏ lái hàng trăm gen.

## Gắn trước, rồi mới mở {#sec:trx-open}

Tìm ra chỗ mới là một nửa công việc. Hai mạch còn phải tách nhau ra, và ta đã nói rằng lần mở đầu tiên phải được trả giá. Ai trả?

*Cái hộp trả một phần.* Hãy nhìn lại từ TATAAT. Nó chỉ có A và T. Ta lấy các bậc từ một cặp đến cặp tiếp theo ở @law:dna-neighbours, ở nhiệt độ cơ thể và với nhiều muối. Năm bậc của TATAAT đáng giá 16,6 kJ/mol. Với một hộp như GCCGGC, chúng sẽ đáng giá 43,1 kJ/mol. Tín hiệu được viết bằng những chữ dễ mở nhất, và nó đứng đúng nơi bong bóng bắt đầu.

*Việc gắn trả phần còn lại.* Sigma và cỗ máy giữ các mạch đã mở tốt hơn là giữ chuỗi xoắn khép kín. Vì vậy năng lượng mà việc gắn giải phóng đi vào việc mở. Ở đây không cần ATP.

::: figure fig:trx-closed-open {fig=b3-06-closed-then-open width=1}
Con đường đến chỗ bắt đầu, vẽ phác. Các độ cao không phải là giá trị đo. Cỗ máy gắn vào chuỗi xoắn khép kín, mở nó ra, và bắt đầu viết.
:::

Vậy một vùng khởi động mạnh có thể mạnh vì hai lí do. Cỗ máy gắn vào đó thường hơn, hoặc nó mở chuỗi xoắn ở đó dễ hơn. Phần thời gian mà chỗ ấy có khách theo quy tắc của cái túi và vị khách (@eq:hbn-one-seat), và phần còn lại là một cuộc đua: mở ra và khởi đầu, hoặc lại rơi ra.

Bây giờ ta có gì? Một cỗ máy mù chạm vào mọi chỗ, bám lâu hơn một chút ở nơi có vài chữ khớp, và mở ra ở nơi nó đã bám đủ lâu. *Không ai đọc một cái tên nào. Chỗ bắt đầu là chỗ mà cỗ máy ở lại.*
