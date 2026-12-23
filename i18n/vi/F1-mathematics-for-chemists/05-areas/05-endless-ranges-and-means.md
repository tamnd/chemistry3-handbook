---
title: Khoảng không có điểm cuối, và số trung bình
source: content/F1-mathematics-for-chemists/05-areas/05-endless-ranges-and-means.md
source_hash: 10e74d2f
translator: agent:vi-2026-12
reviewed_by: ""
---

Dòng điện đưa đồng lên lưới giảm mãi, và theo công thức thì nó không bao giờ bằng không. Nó sẽ chạy một ngày, một năm, chạy mãi mãi. Thế mà điện tích không bao giờ vượt quá 300 C. Làm sao một thứ không bao giờ dừng lại có thể cộng lại thành một lượng hữu hạn?

Hãy cắt thời gian ra theo từng lần còn một nửa. Trong lần thứ nhất, độ cao giảm từ 1 xuống 1/2. Trong lần thứ hai, nó giảm từ 1/2 xuống 1/4. Đó vẫn là mảnh đường cong ấy, thấp đi một nửa. Vậy diện tích của nó cũng nhỏ đi một nửa. Mảnh thứ ba bằng một nửa mảnh thứ hai, rồi cứ thế tiếp tục, như trong @fig:are-endless-tail.

::: figure fig:are-endless-tail {fig=f1-05-endless-tail width=0.85}
Diện tích dưới một đường phân rã, cắt ở mỗi lần còn một nửa. Mảnh nào cũng có diện tích bằng một nửa mảnh đứng trước. Các con số là phần của toàn bộ diện tích.
:::

Bây giờ hãy rót đầy một cái cốc theo cách ấy. Rót vào một nửa sức chứa, rồi một nửa chỗ còn trống, rồi lại một nửa chỗ còn trống. Bạn không bao giờ ngừng rót, và cốc không bao giờ tràn.

## Một điểm cuối cứ lùi xa {#sec:are-endless}

Để viết điều này ra, trước hết hãy dừng ở một điểm cuối $b$ nào đó. Theo @eq:are-exp

$$ \int_0^{b} \mathrm{e}^{-kt}\,\mathrm{d}t = \frac{1 - \mathrm{e}^{-kb}}{k}. $$ {#eq:are-up-to-b}

Rồi đẩy điểm cuối ra xa dần. Số hạng $\mathrm{e}^{-kb}$ tiến về không, và còn lại một con số. Con số ấy là điều ta muốn nói khi nói đến diện tích trên một khoảng không có điểm cuối:

$$ \int_0^{\infty} \mathrm{e}^{-kt}\,\mathrm{d}t = \frac{1}{k}. $$ {#eq:are-endless}

Dấu $\infty$ không phải là một thời điểm mà bạn xem được trên đồng hồ. Nó nói: "hãy đẩy điểm cuối ra xa bao nhiêu tuỳ ý, rồi xem diện tích đi về đâu". Với dòng điện, $k$ là $1/\tau$, nên diện tích là $\tau$ = 600 s. Nhân với 0,50 A thì được đúng 300 C.

Có phải đường cong nào đi về không cũng có diện tích hữu hạn? Hãy nhìn $1/x$. Từ 1 đến $b$, diện tích của nó là $\ln b$. Từ 1 đến 10 000 thì là 9,2, và nó cứ leo tiếp, chậm nhưng không bao giờ dừng. Với $1/x^2$, diện tích là $1 - 1/b$. Nó đến gần 1 bao nhiêu tuỳ ý mà không bao giờ vượt qua. @fig:are-finite-or-not có cả hai.

::: figure fig:are-finite-or-not {fig=f1-05-finite-or-not width=1}
Trái: hai đường cong $1/x$ và $1/x^2$. Cả hai đều đi về không. Phải: diện tích của chúng từ 1 đến $b$, với $b$ trên trục logarit. Một diện tích leo mãi, còn diện tích kia dừng ở 1.
:::

Vậy đường cong đi về không thì chưa đủ. Nó phải đi về không đủ nhanh.

Thiên nhiên dùng đến cả hai. Lực hút giữa một ion dương và một ion âm giảm như $1/r^2$ theo khoảng cách giữa chúng. Vì thế công để tách chúng ra là hữu hạn, dù bạn đi xa đến đâu, và một bảng tra có thể ghi một con số cho nó. Nếu lực hút chỉ giảm như $1/r$ thì không công nào trên đời tách được chúng. Chất khí ở @sec:a-small-table là một trường hợp như thế. Áp suất của nó giảm như $1/V$, và trên giấy, với một xi lanh dài vô tận và một bể nước vô tận, nó sẽ cho công không có giới hạn.

## Số trung bình là một độ cao {#sec:are-mean}

Ở đầu chương này, có người muốn làm phép nhân. Nhiệt dung nhân với độ biến thiên nhiệt độ là xong việc. Ta đã nói không được, vì nhiệt dung không đứng yên. Nhưng có *một* con số nào để phép nhân ấy cho kết quả đúng không?

Có. Hãy hình dung diện tích dưới đường cong là nước trong một cái bể hẹp. Để cho nước lặng xuống. Chỗ cao hạ thấp, chỗ trũng đầy lên, và mặt nước nằm yên ở một độ cao. Bề rộng vẫn thế và diện tích vẫn thế. Độ cao ấy là số trung bình.

::: definition def:are-mean (Trung bình của một đường cong) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trung bình của một đại lượng $f$ từ $a$ đến $b$ là độ cao của hình chữ nhật rộng bằng chặng từ $a$ đến $b$ và có cùng diện tích với đường cong:
$$ \bar f = \frac{1}{b - a}\int_a^b f\,\mathrm{d}x. $$ {#eq:are-mean}
:::

Đọc là "f gạch". Đây chính là số trung bình mà bạn đã biết, tổng chia cho số số hạng. Lấy một số đo trên mỗi dải trong $n$ dải. Khi đó tổng các số đo nhân với $\Delta x$ là diện tích, $n\,\Delta x$ là bề rộng, và $\Delta x$ giản ước.

::: example ex:are-mean-ice (Một con số cho nước đá)
Từ 20 K đến nhiệt độ nóng chảy, nước đá nhận 5369 J, và chặng đường dài 253,15 K:
$$ \bar C_p = \frac{\qty{5369}{J}}{\qty{253.15}{K}} = \qty{21.2}{J/K}. $$
Với con số này, người bạn ở phần mở đầu có thể nhân. Trung bình của hai *đầu mút* là 19,9 J/K, và đó là một thứ khác. Nó chỉ đúng cho một đường thẳng. Đường cong của nước đá phồng lên trên đường thẳng ấy. @fig:are-mean-as-height vẽ bể nước cho nước đá.
:::

::: figure fig:are-mean-as-height {fig=f1-05-mean-as-height width=0.85}
Nhiệt dung của nước đá, và hình chữ nhật có cùng diện tích. Phần nằm trên đường 21,2 J/K lấp vừa đủ phần còn thiếu ở dưới đường ấy.
:::

Con số 21,2 chỉ dùng cho chặng đường này chứ không cho chặng nào khác. Từ 200 K đến 273 K, trung bình là 33,0 J/K. Một bảng in nhiệt dung "của" một chất thật ra in một số trung bình, hoặc giá trị ở một nhiệt độ, và một bảng tốt thì nói rõ là cái nào.

## Một hạt nhân sống bao lâu? {#sec:are-mean-life}

Ở @sec:the-rules có một bệnh viện dùng technetium-99m. Sau 6,0067 giờ, một nửa số hạt nhân đã rơi xuống trạng thái thấp hơn [@lnhb]. Có hạt làm việc ấy ngay trong giây đầu tiên, và có hạt đến hôm sau vẫn còn. Trung bình một hạt nhân như thế tồn tại bao lâu?

Bây giờ bạn có thể đoán "sáu giờ", hay "mười hai giờ, vì nửa kia cần thêm chừng ấy nữa". Cả hai đều sai, và rất đáng bỏ ra một phút để xem vì sao.

Lấy hai mươi hạt nhân. Với mỗi hạt, vẽ một thanh dài bằng thời gian sống của nó, rồi xếp chồng các thanh lên nhau, thanh dài nhất ở dưới cùng, như trong @fig:are-stack-of-lives. Thời gian sống trung bình là tổng độ dài của mọi thanh chia cho hai mươi. Bây giờ hãy nhìn các đầu thanh. Ở thời điểm $t$ bất kì, độ cao của chồng thanh là số hạt nhân vẫn còn. Các đầu thanh *chính là* đường cong phân rã.

::: figure fig:are-stack-of-lives {fig=f1-05-stack-of-lives width=0.85}
Hai mươi thời gian sống vẽ thành thanh, dài nhất ở dưới cùng. Các thanh được vẽ đúng như định luật phân rã dự đoán, chứ không phải từ một phép đo. Đường cong là số hạt nhân còn lại, và diện tích dưới nó là tổng của mọi thời gian sống.
:::

Vậy tổng của mọi thời gian sống là diện tích dưới đường $N = N_0\,\mathrm{e}^{-kt}$. Theo @eq:are-endless, nó là $N_0/k$, và chia cho mỗi hạt nhân thì được $1/k$.

::: definition def:are-mean-life (Thời gian sống trung bình) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thời gian sống trung bình** $\tau$ của một tập hợp phân rã với hằng số tốc độ $k$ là trung bình của những khoảng thời gian mà các thành viên của nó tồn tại:
$$ \tau = \frac{1}{k}. $$ {#eq:are-mean-life}
:::

Bạn đã gặp nó rồi. Số $\tau$ của dòng điện chính là $1/k$ này. Sau một thời gian sống trung bình, còn lại $\mathrm{e}^{-1}$, tức là 37 phần trăm. Còn với chu kì bán rã, khi $\mathrm{e}^{-k t_{1/2}} = 1/2$, thì thế này:
$$ t_{1/2} = \frac{\ln 2}{k} = \qty{0.693}{}\,\tau. $$ {#eq:are-half-and-mean}

::: example ex:are-life (Technetium-99m)
Chu kì bán rã là 6,0067 h, nên
$$ \tau = \frac{t_{1/2}}{\ln 2} = \frac{\qty{6.0067}{h}}{\qty{0.6931}{}} = \qty{8.67}{h}. $$
Thời gian sống trung bình dài hơn chu kì bán rã 44 phần trăm. Hình chữ nhật trong @fig:are-mean-life rộng bằng thời gian sống trung bình. Một số ít hạt nhân tồn tại lâu hơn hẳn các hạt khác, và chúng kéo số trung bình lên. Chúng không kéo được chu kì bán rã lên, vì chu kì bán rã chỉ đếm xem bao nhiêu hạt đã mất.
:::

::: figure fig:are-mean-life {fig=f1-05-mean-life width=0.85}
Số hạt nhân technetium-99m còn lại, và một hình chữ nhật có cùng diện tích. Nếu hạt nào cũng tồn tại đúng 8,67 giờ rồi rơi xuống thì tổng thời gian sống của tất cả cũng vẫn như thế.
:::

Bạn có tin các thanh ấy không? Đây là cùng kết quả đó, viết theo cách của sách giáo trình. Nó còn cho thấy một mẹo để tìm diện tích dưới một tích.

::: derivation der:are-mean-life (Thời gian sống trung bình là một tổng)
1. Từ $t$ đến $t + \mathrm{d}t$, số hạt nhân mất đi là $k N\,\mathrm{d}t = k N_0\,\mathrm{e}^{-kt}\,\mathrm{d}t$. Đó là định luật tốc độ.
2. Mỗi hạt trong số ấy đã sống được một thời gian $t$. Hãy cộng mọi thời gian sống lại rồi chia cho số hạt nhân, $N_0$:
$$ \tau = \int_0^\infty t\,k\,\mathrm{e}^{-kt}\,\mathrm{d}t. $$
3. Không hàng nào của bảng khớp với nó. Nhưng quy tắc của tích (@sec:slo-product) cho độ dốc của $-t\,\mathrm{e}^{-kt}$:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\bigl(-t\,\mathrm{e}^{-kt}\bigr) = -\mathrm{e}^{-kt} + t\,k\,\mathrm{e}^{-kt}. $$
4. Số hạng cuối là thứ ta cần. Hãy rút nó ra. Nó bằng $\mathrm{e}^{-kt}$ cộng với độ dốc của $-t\,\mathrm{e}^{-kt}$.
5. Lấy diện tích của cả hai phần từ 0 đến $\infty$. Diện tích dưới một độ dốc là hiệu của hai đầu mút, theo @eq:are-ends. Lúc bắt đầu, $t\,\mathrm{e}^{-kt}$ bằng không vì $t$ bằng không. Ở rất xa, nó cũng đi về không, vì hàm mũ giảm nhanh hơn $t$ tăng. Vậy phần này không cho gì.
6. Phần kia là @eq:are-endless, và $\tau = 1/k$.
:::

::: lean der:are-mean-life
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng tích phân ở bước 2 đúng bằng $1/k$, với mọi $k$ lớn hơn không. Còn điều này được đưa vào nguyên như thế, không qua kiểm tra: trong mỗi bước, một phần $k\,\mathrm{e}^{-kt}\,\mathrm{d}t$ các thành viên mất đi. Với hạt nhân, đó là định luật tốc độ, và số đếm từ các mẫu thật phải chống đỡ cho nó.
:::

Bước 5 là cái mẹo. @fig:are-there-and-back cho thấy nó với $t\,\mathrm{e}^{-kt}$: đường cong leo lên bao nhiêu thì lại hạ xuống bấy nhiêu, nên độ dốc của nó có diện tích trên trục bằng diện tích dưới trục.

::: figure fig:are-there-and-back {fig=f1-05-there-and-back width=0.85}
Một đường cong bắt đầu ở không rồi trở về không, cùng độ dốc của nó. Diện tích màu xanh lá và diện tích màu đỏ bằng nhau về độ lớn, và tổng của chúng bằng không.
:::

Mẹo này gọi là [tích phân từng phần]{.idx}. Nó là quy tắc của tích, đọc ngược lại.

## Tất cả, cho đến cùng {#sec:are-exposure}

Còn một chỗ nữa dùng đến diện tích không có điểm cuối, đó là khoa học về thuốc. Giả sử một thứ thuốc tan đều trong nước của cơ thể, và mỗi giờ cơ thể làm sạch một thể tích cố định của nước ấy. Tất cả, cơ thể loại đi bao nhiêu thuốc? Trong một thời gian ngắn, nó loại đi nồng độ nhân với thể tích được làm sạch. Thể tích ấy giờ nào cũng như nhau, nên toàn bộ lượng thuốc là thể tích ấy nhân với diện tích dưới đường nồng độ. Diện tích cho biết cơ thể đã tiếp xúc với bao nhiêu thuốc.

::: example ex:are-drug (Cùng một diện tích theo hai đường)
Các con số này là tự đặt ra cho một phép tính trên giấy. Chúng không phải là liều dùng. Một mũi tiêm cho ngay nồng độ 12,5 mg/L, rồi nồng độ giảm với chu kì bán thải 4,0 h. Khi đó $k = \ln 2/\qty{4.0}{h}$, tức là 0,173/h, và
$$ \int_0^\infty c\,\mathrm{d}t = \frac{c_0}{k} = \qty{12.5}{mg/L} \times \frac{\qty{4.0}{h}}{\qty{0.693}{}} = \qty{72}{mg.h/L}. $$
Bây giờ cũng lượng thuốc ấy được đưa vào bằng một viên nén tan chậm. Nồng độ lúc đầu leo lên, về sau đến một đỉnh thấp hơn, rồi giảm. Đường cong trông khác hẳn, và @fig:are-same-amount vẽ nó. Nhưng nếu toàn bộ thuốc vào được máu thì diện tích vẫn thế, 72 mg h/L.
:::

::: figure fig:are-same-amount {fig=f1-05-same-amount width=0.85}
Cùng một lượng thuốc, đưa vào bằng hai cách, với các con số tự đặt ra. Hầu như giờ nào hai độ cao cũng khác nhau, mà hai diện tích thì bằng nhau.
:::

Còn nếu diện tích của viên nén nhỏ hơn thì có một phần thuốc đã không vào được máu. Bạn đọc được điều đó từ hai diện tích mà không phải nhìn vào bên trong cơ thể. Đó lại là lập luận của các đỉnh. Độ cao là một khoảnh khắc, còn diện tích là toàn bộ.

::: check chk:endless-ranges-and-means
1. Dòng điện của @ex:are-charge bị ngắt sau 1800 s. Trong 300 C còn thiếu bao nhiêu?
2. Trung bình của $x^2$ từ 0 đến 3 là bao nhiêu? Trung bình của hai giá trị ở hai đầu mút là bao nhiêu?
3. Một chất phản ứng với hằng số tốc độ $k$ = 0,0900/min. Tìm thời gian sống trung bình và chu kì bán huỷ của nó.
4. $\int_1^\infty x^{-3}\,\mathrm{d}x$ bằng bao nhiêu?
5. Có người nói: "Thời gian sống trung bình của các hạt nhân này là 8,67 giờ, vậy sau 8,67 giờ chúng mất hết." Sai ở đâu, và còn lại bao nhiêu?
:::

Bạn có hai công cụ để đi từ một tốc độ đến một cái toàn bộ: công thức ở nơi nào có công thức, và các dải ở nơi nào không có. Chương 7 lật ngược câu hỏi. Ở đó, *chính tốc độ* phụ thuộc vào số đang có, và bạn chưa biết đường cong khi chưa giải ra nó. Trước đó, Chương 6 xét độ dốc của những đại lượng phụ thuộc vào hai thứ cùng một lúc.
