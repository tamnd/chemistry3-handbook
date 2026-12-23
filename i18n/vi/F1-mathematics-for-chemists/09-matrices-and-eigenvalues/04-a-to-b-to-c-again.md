---
title: Trở lại với A → B → C
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/04-a-to-b-to-c-again.md
source_hash: fc81c845
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương 7 phải xoá phần mất đi của B bằng một thừa số lớn dần (@sec:req-undo). Mẹo ấy hay, nhưng nó có giới hạn. Nó cần một chất A không phụ thuộc vào B. Hãy cho B một đường trở lại A, và mẹo không dùng được nữa, vì khi ấy quy tắc của chất này chứa cả chất kia.

Bạn đã gặp cái khó này ở hai con lắc. Ở đó nó biến mất khi ta thôi theo dõi con lắc thứ nhất và con lắc thứ hai, mà theo dõi hai *chuyển động*. Vậy hãy thử làm như thế với một cái bình. Những hỗn hợp nào của A, B và C giữ nguyên dạng trong lúc phản ứng?

## Các quy tắc trong một cái bảng {#sec:eig-rate-table}

Hãy lấy chuỗi A → B → C với $k_1 = 0{,}20$ và $k_2 = 0{,}050$ mỗi phút. Cho mỗi chất một cột, và viết vào đó điều mà một đơn vị chất này gây ra cho cả ba chất trong một phút. A lấy 0,20 của chính nó và đưa cho B. B lấy 0,050 của chính nó và đưa cho C. Còn C không làm gì. @fig:eig-chain-as-matrix dựng cái bảng từ các ô của @fig:req-chain-boxes.

::: figure fig:eig-chain-as-matrix {fig=f1-09-chain-as-matrix width=1}
Từ các ô đến một cái bảng. Mỗi mũi tên của chuỗi cho hai con số trong cùng một cột: dấu trừ cho chất mất đi và dấu cộng cho chất sinh ra.
:::

Viết bằng chữ, bảng ấy là
$$ \frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \\ [\mathrm{C}] \end{pmatrix} = \begin{pmatrix} -k_1 & 0 & 0 \\ k_1 & -k_2 & 0 \\ 0 & k_2 & 0 \end{pmatrix}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \\ [\mathrm{C}] \end{pmatrix}. $$ {#eq:eig-rate-matrix}
Hãy đọc to hàng ở giữa, và bạn nghe thấy quy tắc của B. Trong bảng của glucose, mỗi cột có tổng bằng 1. Ở đây mỗi cột có tổng bằng 0. Cả hai đều nói rằng không phân tử nào mất đi, nhưng hai bảng trả lời hai câu hỏi khác nhau. Bảng cũ cho hỗn hợp sau mười lăm phút. Bảng này cho các *độ dốc*, ngay lúc này.

Ở đây, một mũi tên giữ nguyên hướng thì làm gì? Giả sử ma trận biến một hỗn hợp thành −0,050 lần chính hỗn hợp ấy. Khi đó độ dốc của mỗi phần trong hỗn hợp là −0,050 lần phần ấy. Đó là quy tắc bậc một (@der:req-first), ba lần với cùng một hằng số. Vậy cả hỗn hợp giảm như $\mathrm{e}^{-0{,}050t}$ và giữ nguyên dạng. Nếu con số ấy là 0 thì hỗn hợp đứng yên. Mỗi vectơ riêng là một hàm mũ, và không cần tích phân mới nào.

## Ba hướng {#sec:eig-chain}

::: derivation der:eig-chain (Chuỗi phản ứng mà không cần tích phân)
Ta tìm ba mũi tên giữ nguyên hướng. Ma trận có nhiều số không, nên ta có thể hỏi hoá học.

*Bước 1. Chỉ có C.* Cột thứ ba bằng không. Vậy (0; 0; 1) đứng yên, với giá trị riêng 0. Một bình toàn C không thay đổi gì.

*Bước 2. Không có A.* B mất bao nhiêu thì C được bấy nhiêu. Hãy thử một phần dư: thừa B và thiếu C, (0; 1; −1). Ma trận cho $(0; -k_2; k_2)$, và đó là $-k_2$ lần mũi tên ấy.

*Bước 3. Có A.* Hàng thứ nhất nói rằng A bao giờ cũng thay đổi $-k_1$ lần chính nó. Vậy một mũi tên có chứa A chỉ có thể có giá trị riêng $-k_1$. Hãy gọi nó là $(1; b; c)$. Hàng thứ hai nói
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
$$ k_1 - k_2\,b = -k_1\,b, \qquad\text{nên}\qquad b = -\frac{k_1}{k_1 - k_2}, $$
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
nếu hai hằng số khác nhau. Để tìm $c$, hãy dùng tổng. Không phân tử nào mất đi, nên tổng của ba số không thể thay đổi. Nhưng mũi tên ngắn lại, và tổng của nó cũng nhỏ đi theo. Hai điều ấy chỉ cùng xảy ra được khi tổng bằng không. Vậy $c = -1 - b = k_2/(k_1 - k_2)$.

*Bước 4. Điểm xuất phát.* Hãy dựng một bình A tinh khiết từ ba mũi tên:
$$ \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ b \\ c \end{pmatrix} - b\begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix} + \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}. $$ {#eq:eig-chain-start}
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
Hãy thử dòng cuối: $c + b + 1 = 0$, đúng như ta vừa thấy.

*Bước 5. Cho thời gian trôi.* Mũi tên thứ nhất nhận thừa số $\mathrm{e}^{-k_1t}$, mũi tên thứ hai nhận $\mathrm{e}^{-k_2t}$, còn mũi tên thứ ba giữ nguyên. Khi đó dòng ở giữa là
$$ [\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1}{k_1 - k_2}\left(\mathrm{e}^{-k_2t} - \mathrm{e}^{-k_1t}\right). $$ {#eq:eig-chain-b}
:::

Hãy so công thức này với @eq:req-chain. Ở đó cả dấu ngoặc lẫn phân số đều đổi chiều, nên đây vẫn là cùng một công thức. Thời điểm của đỉnh cũng như nhau. Còn C thì ta có luôn từ dòng cuối, không mất thêm công nào:
$$ [\mathrm{C}] = [\mathrm{A}]_0\left(1 - \frac{k_1}{k_1 - k_2}\,\mathrm{e}^{-k_2t} + \frac{k_2}{k_1 - k_2}\,\mathrm{e}^{-k_1t}\right). $$ {#eq:eig-chain-c}

::: lean der:eig-chain
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng ma trận này không có giá trị riêng nào ngoài 0, $-k_1$ và $-k_2$. Nó cũng đã kiểm tra rằng lượng A, B và C không thể đi theo đường cong nào khác những đường mà ba phần ấy cho, tức là @eq:eig-chain-b và @eq:eig-chain-c với B và C. Những điều sau được đưa vào như giả thiết: lúc đầu chỉ có A, cả hai bước đều là bậc một, không bước nào chạy ngược lại, và hai hằng số khác nhau.
:::

Các giá trị riêng là các hằng số tốc độ với dấu trừ, thêm một số không cho lúc kết thúc. Bạn nhìn thấy chúng trong bảng trước khi tính: đó là ba con số trên đường chéo. Được như vậy là vì trong chuỗi này không có gì quay trở lại, và mọi con số phía trên đường chéo đều bằng không.

::: example ex:eig-rates (Một trăm A)
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
*Các con số.* Các giá trị riêng là 0; −0,050 và −0,20 mỗi phút. Trong bước 3, $b = -0{,}20/0{,}15 = -4/3$ và $c = 0{,}050/0{,}15 = 1/3$. Ba mũi tên là (0; 0; 1), (0; 1; −1) và (3; −4; 1), nếu bạn nhân mũi tên cuối với 3.

*Điểm xuất phát.* Với 100 đơn vị A,
$$ \begin{pmatrix} 100 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 100 \\ -\qty{133.3}{} \\ \qty{33.3}{} \end{pmatrix} + \begin{pmatrix} 0 \\ \qty{133.3}{} \\ -\qty{133.3}{} \end{pmatrix} + \begin{pmatrix} 0 \\ 0 \\ 100 \end{pmatrix}. $$

*Sau 10 phút.* Các thừa số là $\mathrm{e}^{-2{,}0} = 0{,}135$, $\mathrm{e}^{-0{,}50} = 0{,}607$ và 1. Vậy A là 13,5. B là 80,87 − 18,04 = 62,83. C là 100 − 80,9 + 4,5 = 23,6. Tổng là 99,9, và 0,1 còn thiếu là do làm tròn.

*Đỉnh.* Theo @eq:req-tmax, B cao nhất sau $\ln 4/0{,}15 = 9{,}2$ phút, với 63,0 đơn vị.
:::

@fig:eig-three-directions vẽ phép tính này thành hình. Hãy nhìn hàng 10 phút. Phần nhanh đã gần hết, phần chậm đã mất hai phần năm, còn phần đứng yên thì vẫn như lúc đầu.

::: figure fig:eig-three-directions {fig=f1-09-three-directions width=1}
Một bình A tinh khiết là tổng của ba phần, lúc đầu và sau 10 phút. Các thanh chỉ xuống là những lượng âm. Không phần nào là một cái bình mà bạn pha được, nhưng tổng thì lúc nào cũng pha được.
:::

Tất cả những điều này trông ra sao trong một cái bình? Trong @fig:eig-chain-three-views, A không màu, B màu vàng, và C lại không màu.

::: figure fig:eig-chain-three-views {fig=f1-09-chain-three-views width=1}
Cùng một chuỗi, ba cách nhìn. Màu đến rồi đi cùng với B. Các chấm là số phân tử dự kiến khi có 100 phân tử, đã làm tròn. Chỉ cần cái bảng ở bên phải là bạn có được hai cách nhìn kia.
:::

## Phần nhanh tắt trước {#sec:eig-fast-dies}

Chương 7 có một nhận xét bất ngờ về technetium: sau vài ngày, nó giảm với chu kì bán rã của molybdenum (@sec:req-follows). Bây giờ bạn thấy được vì sao, và thấy rằng chuỗi nào cũng phải như thế. @fig:eig-modes-in-time vẽ C thành tổng của ba phần. Sau 15 phút, phần nhanh chỉ còn 5 phần trăm độ lớn của nó. Từ lúc ấy chỉ còn một hàm mũ, hàm chậm, cộng với phần đứng yên.

::: figure fig:eig-modes-in-time {fig=f1-09-modes-in-time width=1}
C và ba phần của nó. Một phần ở yên tại 100, phần chậm đi lên từ −133, và phần nhanh thì hết sau mười lăm phút. Lúc đầu cả ba triệt tiêu nhau, nên C bắt đầu từ không, và bắt đầu nằm ngang.
:::

Vậy dù bạn cho gì vào bình, đoạn cuối cũng giống nhau. @fig:eig-fast-dies-first cho thấy điều đó với bốn điểm xuất phát. Mỗi đường đi trước hết quay về phía hướng tắt sau cùng, rồi theo đường thẳng ấy mà đi hết quãng còn lại.

::: figure fig:eig-fast-dies-first {fig=f1-09-fast-dies-first width=0.85}
Lượng A và lượng B với bốn điểm xuất phát, cứ 5 phút một điểm. Mọi đường đều kết thúc dọc theo đường thẳng của hướng chậm, nơi chỉ có B. Quãng đường dẫn đến đó thì đi dọc theo hướng nhanh.
:::

Con số quyết định đoạn cuối là giá trị riêng gần không nhất, không kể chính số không. Trong một mạng lớn, với mười chất và hai mươi mũi tên, nhìn hình vẽ thì bạn đọc được rất ít. Nhưng một con số này cho bạn biết phải chờ bao lâu. Sau $5/0{,}050 = 100$ phút, số mũ của phần chậm là −5, và phần ấy còn 0,7 phần trăm.

::: pitfall pit:eig-which-constant (Hai hằng số, nhưng của bước nào?)
Bạn đo màu của B, tìm hai hàm mũ khớp với số đo, và được 0,20 và 0,050 mỗi phút. "Vậy bước thứ nhất có 0,20." Bạn có biết chắc điều đó không? Hãy cho hai hằng số trong @eq:eig-chain-b đổi chỗ cho nhau. Dấu ngoặc đổi dấu, phân số cũng đổi dấu, và đường cong có cùng dạng. Chỉ có chiều cao của nó khác: đứng trước là $1/3$ chứ không còn là $4/3$. Nếu bạn không biết màu của B đậm đến mức nào, bạn không thể nói hằng số nào là của bước nào. Đường cong cho bạn các giá trị riêng. Chúng đến từ mũi tên nào là một câu hỏi khác, và nó cần một thí nghiệm khác.
:::

## Hai bảng cho một cái bình {#sec:eig-two-tables}

Ở đầu chương này, một cái bảng nói rằng mười lăm phút làm gì với glucose. Ta có thể có một bảng như thế cho chuỗi này không? Có, và các cột đã sẵn sàng. Theo các công thức của ta, sau 5 phút, 100 A đã trở thành 36,8 A, 54,8 B và 8,4 C. Trong 100 B thì còn lại 77,9, và 22,1 đã là C. Vậy bảng của 5 phút là
$$ \begin{pmatrix} \qty{0.368}{} & 0 & 0 \\ \qty{0.548}{} & \qty{0.779}{} & 0 \\ \qty{0.084}{} & \qty{0.221}{} & 1 \end{pmatrix}. $$ {#eq:eig-five-minutes}
Hãy dùng nó hết lần này đến lần khác, và bạn đi dọc theo đường cong của Chương 7, mỗi bước 5 phút (@fig:eig-same-curve-twice).

::: figure fig:eig-same-curve-twice {fig=f1-09-same-curve-twice width=0.9}
B từ hai phép tính. Đường liền là công thức của Chương 7. Để có các điểm, một bình 100 A đã đi qua bảng của 5 phút, nhiều nhất là 12 lần.
:::

Hai bảng có cùng các vectơ riêng. Một phần giảm như $\mathrm{e}^{-0{,}050t}$ thì trong 5 phút có thừa số $\mathrm{e}^{-0{,}25} = 0{,}779$, và đó là giá trị riêng của nó trong bảng thứ hai. Hai giá trị kia là $\mathrm{e}^{-1{,}0} = 0{,}368$ và 1. Vậy số không trong bảng của độ dốc là số một trong bảng của các bước. Với glucose, ta cũng đi được theo chiều ngược lại: một phần dư có thừa số 0,69 trong 15 phút thì giảm với hằng số $-\ln 0{,}69/15 = 0{,}025$ mỗi phút.

## Bây giờ cho B quay lại {#sec:eig-way-back}

Ta đến với cái bình mà Chương 7 không giải được. Như trước, B biến thành C với 0,050 mỗi phút, nhưng nó còn biến trở lại thành A, với 0,10 mỗi phút. C vẫn không làm gì hai chất kia, nên hai hàng là đủ:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \end{pmatrix} = \begin{pmatrix} -\qty{0.20}{} & \qty{0.10}{} \\ \qty{0.20}{} & -\qty{0.15}{} \end{pmatrix}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \end{pmatrix}. $$ {#eq:eig-way-back}
Tổng của đường chéo là −0,35, và định thức là 0,030 − 0,020 = 0,010. Công thức trong @rem:eig-new cho
$$ -\qty{0.175}{} \pm \sqrt{\qty{0.175}{}^2 - \qty{0.010}{}} = -\qty{0.031}{} \quad\text{và}\quad -\qty{0.319}{} \quad\text{mỗi phút.} $$

Hãy tìm hai con số này trong @fig:eig-way-back. Không mũi tên nào có 0,031, và không mũi tên nào có 0,319. Hằng số của ba mũi tên là 0,20; 0,10 và 0,050. Trong carbon dioxide, không số sóng nào là của riêng một liên kết. Ở đây cũng thế, các giá trị riêng là của *cả mạng*. Giá trị chậm còn chậm hơn cả mũi tên chậm nhất. Thời gian giảm một nửa của nó là 22 phút chứ không phải 14, vì cứ ba phân tử B thì có hai phân tử quay lại A và phải đi lại từ đầu.

::: figure fig:eig-way-back {fig=f1-09-way-back width=1}
Chuỗi phản ứng có đường quay lại. Trái: ba mũi tên và hằng số của chúng. Phải: A và B theo thời gian, và phần chậm của B là đường nét đứt. Sau khoảng 10 phút, gần như chẳng còn gì khác.
:::

Vì lí do này mà các nhà hoá học làm việc với nhiều bước phản ứng thích ma trận. Cách làm không đổi khi bạn thêm một mũi tên. Bạn viết thêm một con số vào bảng, và một người hay một chương trình nào đó đi tìm các giá trị riêng.

::: check chk:eig-chain
1. Viết bảng của độ dốc cho A ⇌ B, với $k_\mathrm{f}$ và $k_\mathrm{r}$. Giá trị riêng nào bạn biết ngay mà không cần tính?
2. Với 64 phân tử của @ex:req-chain, các hằng số là 0,10 và 0,15 mỗi phút. Ba giá trị riêng là gì? Phần nào tắt sau cùng?
3. Một cái bình bắt đầu với 100 B và không có gì khác. Trong ba mũi tên của @ex:eig-rates, những mũi tên nào có trong đó?
4. Vì sao ba con số của mũi tên (3; −4; 1) phải có tổng bằng không, còn của (0; 0; 1) thì không?
5. Trong một bình kín, năm chất biến đổi lẫn nhau. Giá trị riêng gần không nhất, không kể chính số không, là −0,0020 mỗi giây. Sau bao lâu thì phần chậm nhất này còn chưa đến 1 phần trăm?
:::

Trong một chuỗi phản ứng, mỗi giá trị riêng là một nhịp độ, còn ở hai con lắc nó là bình phương của một tần số. Trong mục sau nó là một năng lượng, và hai thứ ghép với nhau là hai orbital.
