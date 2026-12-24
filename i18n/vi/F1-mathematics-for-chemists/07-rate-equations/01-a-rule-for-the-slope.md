---
title: Một quy tắc cho độ dốc
source: content/F1-mathematics-for-chemists/07-rate-equations/01-a-rule-for-the-slope.md
source_hash: 1244e9fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với cái lọ, còn cái cột để sau. Lúc tám giờ, trong lọ có lượng technetium vừa được rửa ra. Hãy gọi lượng này là 100. Từ giờ trở đi không có gì vào thêm, và technetium chỉ có mất đi. Đến hai giờ chiều còn lại bao nhiêu?

Bạn biết công thức từ Chương 4 rồi. Hãy tạm quên nó đi. Giả sử bạn chỉ biết mỗi hạt nhân làm gì. Nó không nhìn đồng hồ, và nó không biết các hạt nhân khác. Trong mỗi giờ, khả năng nó rơi xuống luôn như nhau. Vậy trong mỗi giờ, một tỉ lệ cố định của số đang có mất đi, và @sec:slo-exp đã cho tỉ lệ ấy: $k = \ln 2/(\qty{6.0067}{h}) = 0{,}1154$ mỗi giờ. Với số hạt nhân $N$, điều này viết thành

$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -k\,N. $$ {#eq:req-first}

Dòng này là loại gì? Nó có một dấu bằng và một ẩn. Bạn có giải ra $N$ được không?

## Một phương trình có đáp án là một đường cong {#sec:req-answer-is-a-curve}

Hãy so nó với một phương trình ở trường, $3x = 12$. Đáp án của phương trình này là một con số. Thay 4 vào thì đúng, thay 5 vào thì sai.

Bây giờ hãy thay một con số vào @eq:req-first. Lấy $N = 50$. Vế phải là $-0{,}1154 \times 50 = -5{,}8$ mỗi giờ. Còn vế trái? Nó hỏi $N$ thay đổi nhanh đến đâu, mà một con số thì không nói được điều đó. Muốn thử phương trình, bạn cần $N$ ở mọi thời điểm: cả một đường cong. @fig:req-number-or-function đặt hai phương trình cạnh nhau.

::: figure fig:req-number-or-function {fig=f1-07-number-or-function width=1}
Hai phương trình và hai loại đáp án. Bên trái, một con số làm cho phương trình đúng. Bên phải thì cần cả một đường cong, và ở mỗi thời điểm, độ dốc của nó phải bằng $-k$ nhân với độ cao của nó.
:::

::: definition def:req-differential-equation (Phương trình vi phân) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phương trình vi phân** là phương trình gắn độ dốc của một hàm số chưa biết với chính hàm số ấy. *Nghiệm* là một hàm số làm cho phương trình đúng ở mọi thời điểm.
:::

Vậy dấu $=$ không bảo "hãy tính ngay". Nó nói rằng hai thứ bằng nhau, và lúc nào cũng bằng nhau: độ dốc của đường cong, và $-k$ nhân với độ cao của nó.

Trong hoá học, một phương trình như thế đến từ phương trình tốc độ phản ứng. Phương trình ấy cho biết tốc độ phụ thuộc thế nào vào những gì có trong bình (@sec:how-an-order-is-found). Hãy viết độ dốc của một nồng độ ở vế trái, tốc độ phản ứng ở vế phải với dấu cho đúng, và bạn có [phương trình tốc độ]{.idx} của chất ấy. Ở phần sau của chương, vế phải của một phương trình sẽ có hai số hạng, một cho phần đến và một cho phần đi.

## Hãy đọc trước khi giải {#sec:req-read}

Nhiều người vừa thấy phương trình vi phân là đi tìm phương pháp ngay. Bạn hãy đọc nó trước. Ba câu hỏi cho biết gần hết những gì sẽ xảy ra, và chẳng cần phương pháp nào.

- *Đi về phía nào?* $k$ và $N$ đều dương, nên độ dốc âm. Đường cong luôn đi xuống.
- *Mạnh đến đâu?* Độ dốc bằng $k$ nhân với độ cao. Ở chỗ cao đường cong dốc, ở chỗ thấp nó thoải. Vậy nó đi xuống ngày càng chậm.
- *Dừng lại ở đâu?* Độ dốc bằng không khi $N = 0$. Ở đó đường cong sẽ đứng yên mãi mãi.

Đọc phương trình là đọc cả đơn vị. Vế trái là một con số chia cho một thời gian. Ở vế phải, $N$ là một con số, nên $k$ phải có đơn vị 1/h. Nếu có người đưa cho bạn $k$ tính bằng L/(mol s) thì phương trình không thể là phương trình này.

## Đi theo các độ dốc {#sec:req-walk}

Bây giờ ta đi đến hai giờ chiều. Quy tắc cho bạn biết độ dốc ở chỗ bạn đang đứng. Vậy hãy làm như người đi bộ trong sương mù. Nhìn mặt đất dưới chân, đi một đoạn ngắn theo hướng ấy, rồi nhìn lại. @fig:req-follow-the-field vẽ những bước đầu tiên.

::: figure fig:req-follow-the-field {fig=f1-07-follow-the-field width=1}
Chặng đường từ tám giờ đến hai giờ. Một bước 6 giờ, hai bước 3 giờ, và sáu bước 1 giờ. Độ dốc được đọc ở đầu mỗi bước và giữ nguyên đến bước sau. Đường cong màu xám là đích.
:::

::: example ex:req-walk (Từ tám giờ đến hai giờ, bằng một cây thước)
Lúc tám giờ $N = 100$, và độ dốc là $-0{,}1154 \times 100 = -11{,}54$ mỗi giờ.

*Một bước.* Giữ độ dốc này suốt 6 giờ. Bạn mất $6 \times 11{,}54 = 69{,}2$, và còn 30,8. Thế là quá ít. Trong thời gian ấy lọ mất ngày càng chậm, mà ta không nhìn lại.

*Hai bước.* Sau 3 giờ, bạn đã mất 34,6 và còn 65,4. Hãy nhìn lại: bây giờ độ dốc là $-0{,}1154 \times 65{,}4 = -7{,}55$ mỗi giờ. Trong 3 giờ tiếp theo bạn mất 22,6, và còn 42,7. (Với các số đã làm tròn thì bạn được 42,8. Bảng tiếp theo giữ mọi chữ số cho đến cuối.)

*Nhiều bước hơn.* Phần còn lại là việc của sự kiên nhẫn, hoặc của máy tính:

| Số bước | 1 | 2 | 6 | 12 | 60 | 360 |
| --- | --- | --- | --- | --- | --- | --- |
| Độ dài một bước | 6 h | 3 h | 1 h | 30 min | 6 min | 1 min |
| $N$ lúc hai giờ | 30,8 | 42,7 | 47,9 | 49,0 | 49,8 | 50,0 |
:::

Các con số nhích dần lên 50, và càng đi càng chậm. Chu kì bán rã 6,0 giờ cũng nói như thế. Ta chưa hề dùng đến nó, và cũng không dùng công thức nào cho đường cong. Ta chỉ có một điểm xuất phát và một quy tắc.

Cách đi này gọi là [phương pháp Euler]{.idx}, và nó dùng được cho gần như mọi phương trình vi phân, kể cả những phương trình không ai giải ra công thức được. Chương 13 làm cho nó nhanh hơn, và nói ta tin nó được đến đâu. Trong chương này, ta dùng nó như một ý tưởng: *một quy tắc cho độ dốc cùng một điểm xuất phát xác định cả đường cong.*

## Một cánh đồng những vạch ngắn {#sec:req-field}

Quy tắc không chỉ nói về đường cong bạn đang đi. Nó cho một độ dốc ở mỗi điểm trên tờ giấy. Ở độ cao 50, nó đòi $-5{,}8$ mỗi giờ, dù lúc ấy là mấy giờ, và ở độ cao 20 thì đòi $-2{,}3$ mỗi giờ. Hãy vẽ ở nhiều điểm một vạch ngắn có độ dốc ấy, và bạn được @fig:req-slope-field.

::: figure fig:req-slope-field {fig=f1-07-slope-field width=1}
Quy tắc $\mathrm{d}N/\mathrm{d}t = -kN$, vẽ thành hình. Mỗi vạch ngắn có độ dốc mà quy tắc đòi ở chỗ của nó. Ba lọ bắt đầu với 100, 70 và 30, và đường cong nào cũng đi theo các vạch.
:::

Hình này gọi là [trường độ dốc]{.idx}. Nó cho thấy mọi nghiệm cùng một lúc. Hãy đặt đầu bút chì ở mép trái rồi để các vạch dẫn đi. Bạn đi đâu là do bạn xuất phát ở đâu. Bản thân phương trình không biết điểm xuất phát. Với một lọ đầy và một lọ gần cạn, nó vẫn là một.

Hãy nhìn dọc theo một đường nằm ngang trong trường này. Mọi vạch ngắn trên đó đều song song, vì trong quy tắc có $N$ mà không có $t$. Một lọ có 50 thì lúc tám giờ hay lúc nửa đêm cũng xử sự như nhau. Vậy nếu bạn đẩy một đường cong sang phải, bạn lại được một nghiệm. Những lần giảm một nửa đều đặn ở @sec:the-shape-of-the-curve chính là chuyện này.

## Nơi mọi thứ dừng lại {#sec:req-rest}

Đây là một trường độ dốc bạn đã gặp trong bếp. Một tách trà 85 °C và một cốc nước 5 °C lấy từ tủ lạnh đứng trong một căn phòng 20 °C. Trà nguội đi và nước ấm lên. Với cả hai, một mô hình đơn giản nói rằng độ biến thiên tỉ lệ với khoảng cách đến nhiệt độ phòng,

$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -k\,(T - T_\mathrm{room}). $$ {#eq:req-cooling}

Trong đó $T_\mathrm{room}$ là nhiệt độ phòng. Một hiệu nhiệt độ tính bằng °C hay bằng kelvin đều như nhau, nên ta cứ dùng °C. Hãy lấy $k = 0{,}030$ mỗi phút cho cả hai, như thể chúng đựng trong hai cái cốc cùng loại và cùng cỡ. Một cái cốc thật có thể có giá trị khác.

Hãy đọc phương trình bằng ba câu hỏi. Trên 20 °C, dấu ngoặc dương, nên độ dốc âm. Dưới 20 °C thì ngược lại. Còn ở 20 °C, độ dốc bằng không. Lúc đầu trà mất $0{,}030 \times 65 = 1{,}95$ độ mỗi phút, và nước được thêm $0{,}030 \times 15 = 0{,}45$. Một phương trình có hai đường cong khác loại, và cả hai cùng đi đến một đường nằm ngang trong @fig:req-resting-line.

::: figure fig:req-resting-line {fig=f1-07-resting-line width=1}
Trà và nước lạnh trong căn phòng 20 °C, theo mô hình của @eq:req-cooling với 0,030 mỗi phút. Các vạch chúc xuống ở trên 20 °C và hướng lên ở dưới. Tại 20 °C chúng nằm ngang.
:::

Độ cao mà ở đó độ dốc bằng không gọi là [giá trị dừng]{.idx} của phương trình. Bạn tìm nó bằng cách cho vế phải bằng không, và đó là đại số ở trường. Bạn sẽ làm thế với mọi phương trình trong chương này, *trước khi* giải. Giá trị dừng cho bạn biết đoạn kết, và nó bắt được nhiều lỗi: nếu nghiệm của bạn đi đến một chỗ khác thì nghiệm sai.

## Hãy thay trở lại {#sec:req-put-back}

Công thức của đường cong từ đâu mà có? Mục tiếp theo tìm nó bằng một cách sạch sẽ. Nhưng cũng có một cách thô, và bạn nên biết là cách ấy được phép dùng. Hãy đoán một hàm số. Rồi thử nó.

::: example ex:req-put-back (Ba lời đoán cho cái lọ)
Ba người bạn đề nghị ba công thức cho $N$. Cả ba đều bắt đầu ở $N_0$, với đúng độ dốc $-k\,N_0$. Ta lấy độ dốc của từng công thức theo các quy tắc ở @sec:slo-card rồi hỏi: ở mọi thời điểm, nó có bằng $-k$ nhân với hàm số không?

*Lời đoán 1*, $N = N_0\,(1 - kt)$. Độ dốc là $-k\,N_0$, luôn như nhau. Quy tắc đòi $-k\,N_0\,(1 - kt)$. Hai bên bằng nhau ở $t = 0$, và không bao giờ nữa. Loại.

*Lời đoán 2*, $N = N_0/(1 + kt)$. Theo quy tắc dây chuyền, độ dốc là $-k\,N_0/(1 + kt)^2$. Quy tắc đòi $-k\,N_0/(1 + kt)$. Dưới mẫu thừa một dấu ngoặc. Loại.

*Lời đoán 3*, $N = N_0\,\mathrm{e}^{-kt}$. Độ dốc là $-k\,N_0\,\mathrm{e}^{-kt}$. Quy tắc đòi $-k$ nhân với $N_0\,\mathrm{e}^{-kt}$. Hai bên như nhau, với mọi $t$. Đây là một nghiệm.
:::

@fig:req-put-it-back vẽ lại phép thử ấy bằng thước. Mỗi người bạn đã vẽ một đường cong. Trên đường cong có những vạch ngắn mà quy tắc đòi ở các điểm ấy. Một nghiệm thì chạy dọc theo các vạch của nó. Hai đường cong đầu cắt ngang qua chúng.

::: figure fig:req-put-it-back {fig=f1-07-put-it-back width=1}
Ba lời đoán có cùng điểm xuất phát. Các vạch ngắn có độ dốc mà quy tắc $-kN$ đòi ở những điểm được đánh dấu. Chỉ đường cong thứ ba đi theo chúng.
:::

Nhân tiện, lời đoán 2 không phải là chuyện vớ vẩn. Nó là nghiệm của *một phương trình khác*, và ta sẽ gặp phương trình ấy ở Mục 7.3.

Phép thử này là điều hay nhất trong cả đề tài. Tìm ra một nghiệm có thể khó, và một máy tính hay một cuốn sách có thể tìm hộ bạn. Còn kiểm tra thì chỉ cần một độ dốc và một phép so sánh. Vậy bạn không bao giờ phải tin một nghiệm. Hãy thay nó trở lại, và thay cả $t = 0$ để xem điểm xuất phát có đúng không.

::: check chk:a-rule-for-the-slope
1. Một phương trình tốc độ viết là $\mathrm{d}c/\mathrm{d}t = -k$, và vế phải không có gì khác. Các đường cong của nó trông thế nào? $k$ có đơn vị gì khi $c$ tính bằng mol/L và $t$ tính bằng phút?
2. Hãy đi theo @eq:req-first từ $N = 100$ trong 6 giờ, với ba bước 2 giờ. Bạn được bao nhiêu? Thế là quá nhiều hay quá ít, và vì sao?
3. Trong một trường độ dốc, mọi vạch ngắn ở cùng một *thời điểm* đều song song, còn các vạch ở cùng một độ cao thì không. Vế phải của phương trình chứa gì?
4. Với $\mathrm{d}c/\mathrm{d}t = r_0 - k\,c$, trong đó $r_0 = 0{,}6$ mol/(L h) và $k = 0{,}2$ mỗi giờ, hãy tìm giá trị dừng. Một đường cong xuất phát từ không thì đi lên hay đi xuống?
5. Hãy thử $T = 20 + 65\,\mathrm{e}^{-kt}$, tính bằng °C, trong @eq:req-cooling với căn phòng 20 °C.
:::

Lời đoán 3 đúng. Nhưng một người bạn thứ tư có thể đến với một công thức lạ hơn, cũng bắt đầu ở điểm ấy và cũng qua được phép thử. Khi đó bệnh viện sẽ có hai đáp án cho lúc hai giờ. Chuyện ấy có xảy ra được không?
