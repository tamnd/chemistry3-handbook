---
title: Một cái bảng nhỏ
source: content/F1-mathematics-for-chemists/05-areas/03-a-small-table.md
source_hash: 4e1249cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chất khí bị nhốt trong một xi lanh dưới pit-tông, và trên pit-tông có đặt các quả cân. Khí ở 25 °C và chiếm 10 L. Bây giờ người ta bớt quả cân đi cho đến khi khí chiếm 20 L. Khí đẩy pit-tông lên, vậy là nó sinh công. Bao nhiêu công?

Điều đó tuỳ vào *cách* bớt quả cân. Câu trả lời nghe lạ, và @fig:are-piston-steps cho thấy vì sao nó đúng. Nếu bỏ hết các quả cân thừa cùng một lúc, khí chỉ nâng được chút ít còn lại. Nếu bỏ làm hai lần, thì trên nửa đầu của chặng đường khí nâng được nhiều hơn.

::: figure fig:are-piston-steps {fig=f1-05-piston-steps width=1}
Cùng một điểm đầu và cùng một điểm cuối. Trái: bỏ hết quả cân thừa cùng một lúc, và khí chỉ nâng phần còn lại. Phải: bỏ làm hai lần. Đây là một hình vẽ trên giấy, với pit-tông không có trọng lượng, không ma sát, và bên trên không có không khí.
:::

Trong mỗi bước, khí đẩy với áp suất đang đè lên nó từ bên ngoài. Tập P2 có công của một bước như thế: áp suất nhân với phần thể tích tăng thêm (@sec:hea-constant-pressure). Vậy mỗi bước là một dải dưới đường cong của khí, với độ cao ở đầu bên *phải*, vì khí đi cho đến khi áp suất của chính nó hạ xuống bằng áp suất của các quả cân. @fig:are-steps-of-work vẽ các dải ấy.

::: figure fig:are-steps-of-work {fig=f1-05-steps-of-work width=1}
Áp suất của một mol khí ở 25 °C theo thể tích của nó, và công mà nó sinh ra khi đi một bước, hai bước và mười bước.
:::

Một bước cho 1239 J, hai bước cho 1446 J, và mười bước cho 1658 J. Bạn đã biết bức tranh này. Càng dừng nhiều lần, bạn càng đến gần diện tích dưới đường cong, từ phía dưới. Diện tích ấy là bao nhiêu? Với một bảng số, bạn sẽ cộng các dải. Nhưng ở đây ta có một công thức, $p = nRT/V$. @sec:slope-and-area nói phải làm gì: tìm một công thức có độ dốc là công thức này.

## Đọc ngược {#sec:are-backwards}

Hãy lấy tấm thẻ độ dốc ở @sec:slo-card và lật nó lại. Độ dốc của $x^2$ là $2x$, nên độ dốc của $x^2/2$ là $x$. Độ dốc của $x^3$ là $3x^2$, nên độ dốc của $x^3/3$ là $x^2$. Bạn thấy quy tắc rồi: tăng số mũ lên một, rồi chia cho số mũ mới.

$$ \int_a^b x^n\,\mathrm{d}x = \frac{b^{n+1} - a^{n+1}}{n+1} $$ {#eq:are-power}

Đừng bao giờ tin một quy tắc như thế trước khi bạn lấy độ dốc của kết quả. Độ dốc của $x^{n+1}$ là $(n+1)\,x^n$, và thừa số giản ước. Phép thử này mất mười giây, và dùng được cho mọi tích phân mà bạn sẽ gặp trong sách.

Quy tắc đúng cả với số mũ âm, và ở đó nó có ích. Với $1/x^2$, tức là $x^{-2}$, nó cho $-1/x$. Nhưng hãy đặt $n = -1$ vào @eq:are-power. Bạn chia cho không. Với $1/x$, quy tắc có một lỗ hổng, mà $1/x$ lại chính là áp suất của chất khí của ta. @fig:are-inverse-table có cả danh sách, với lỗ hổng đã được lấp.

::: figure fig:are-inverse-table {fig=f1-05-inverse-table width=1}
Tấm thẻ của Chương 4, đọc ngược lại. Hãy thử từng hàng: độ dốc của cột giữa là cột bên trái.
:::

## Lỗ hổng có tên {#sec:are-log}

Hãy nhìn lại tấm thẻ lần nữa. Công thức nào có độ dốc $1/x$? Đó là logarit tự nhiên.

::: derivation der:are-log (Diện tích dưới $1/x$) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Độ dốc của $\ln x$ là $1/x$ với mỗi $x$ dương. Vậy theo @eq:are-ends, với $a$ và $b$ cùng dương,
$$ \int_a^b \frac{\mathrm{d}x}{x} = \ln b - \ln a. $$
Hiệu của hai logarit là logarit của thương:
$$ \int_a^b \frac{\mathrm{d}x}{x} = \ln\frac{b}{a}. $$ {#eq:are-log}
:::

Có điều gì đó lạ ở đây. Diện tích không phụ thuộc vào chỗ bạn đang đứng, mà chỉ phụ thuộc vào *tỉ số* của hai đầu mút. Từ 1 đến 2, nó là $\ln 2$. Từ 2 đến 4 lại là $\ln 2$, và từ 100 đến 200 cũng thế. @fig:are-log-as-area cho thấy vì sao lại được như vậy. Mảnh thứ hai rộng gấp đôi mảnh thứ nhất, và ở mỗi chỗ thì cao bằng một nửa.

::: figure fig:are-log-as-area {fig=f1-05-log-as-area width=0.85}
Hai diện tích dưới $1/x$, từ 1 đến 2 và từ 2 đến 4. Cả hai đều là 0,693. Đường cong của mảnh thứ hai là đường cong của mảnh thứ nhất, kéo rộng ra gấp đôi và ép thấp xuống một nửa.
:::

Vậy mỗi lần gấp đôi đều cho cùng một diện tích. Vì thế mà logarit có mặt khắp nơi trong hoá học. Hễ một thay đổi nhỏ được tính theo tỉ lệ với số đang có, như $\mathrm{d}c/c$ hay $\mathrm{d}V/V$ hay $\mathrm{d}p/p$, thì cả chặng đường cho logarit của một tỉ số.

Con số có đúng không? Hãy kiểm tra bằng các dải. Từ 1 đến 2, mười dải cho 0,669 với đầu thấp và 0,719 với đầu cao. $\ln 2 = 0{,}693$ nằm ở giữa.

## Công của chất khí {#sec:are-work}

Bây giờ đến pit-tông. Phần suy ra này cần ba giả thiết, nên hãy để ý xem mỗi giả thiết bước vào ở đâu.

::: derivation der:are-work (Công của một chất khí ở một nhiệt độ)
Ta tính công $w$ là dương khi nó đi *vào* chất khí, như trong Tập P2. Ở đây khí cho công đi, nên $w$ sẽ âm.

1. Trong một bước nhỏ, thể tích của khí tăng thêm $\mathrm{d}V$, chống lại áp suất bên ngoài, $p_\text{out}$. Công của bước ấy là $-p_\text{out}\,\mathrm{d}V$.
2. Hãy bớt các quả cân đi từng chút một, như bớt từng hạt cát. Khi đó áp suất bên ngoài luôn bằng áp suất $p$ của chính chất khí, chỉ lệch nhau một hạt cát. Vậy bước ấy là $-p\,\mathrm{d}V$, và tất cả các bước gộp lại là
$$ w = -\int_{V_1}^{V_2} p\,\mathrm{d}V. $$ {#eq:are-pv}
3. Khí là khí lí tưởng, nên $p = nRT/V$:
$$ w = -\int_{V_1}^{V_2} \frac{nRT}{V}\,\mathrm{d}V. $$
4. Nhiệt độ không đổi, vì xi lanh đứng trong một bể nước lớn. Khi đó $nRT$ là một con số cố định. Dải nào cũng có nó, và ta đưa nó ra ngoài tổng:
$$ w = -nRT \int_{V_1}^{V_2} \frac{\mathrm{d}V}{V}. $$
5. Phần còn lại là @eq:are-log:
$$ w = -nRT \ln\frac{V_2}{V_1}. $$ {#eq:are-work}
:::

::: lean der:are-work
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra các bước 3 đến 5. Nếu $pV = nRT$ ở mỗi thể tích trên chặng đường, thì tích phân có giá trị như @eq:are-work, kể cả khi khí bị nén lại. Bước 1 và bước 2 được đưa vào nguyên như thế, không qua kiểm tra. Nếu bạn bỏ hết các quả cân cùng một lúc, áp suất bên ngoài không phải là áp suất của khí, và phát biểu này không nói gì về công.
:::

::: example ex:are-work (Từ 10 L đến 20 L)
Một mol khí, $n = \qty{1}{mol}$, tăng thể tích lên gấp đôi ở $T = \qty{298.15}{K}$. Theo @eq:are-work,
$$ w = -n\,\const[4]{R}\,T\,\ln 2 = \qty{-1718}{J}. $$
Khí cho đi 1,72 kJ. Đó là diện tích trong @fig:are-isotherm-work. Hãy so nó với hai hình chữ nhật. Áp suất là 2,48 bar lúc đầu và 1,24 bar lúc cuối, và một bar nhân một lít là 100 J. Vậy diện tích phải nằm giữa 1239 J và 2479 J. Đúng là như thế.

Ở 25 °C, điều này đúng cho mọi lần gấp đôi: từ 10 đến 20 L, hay từ 1 đến 2 L, hay từ 1 đến 2 $\mathrm{m^3}$. Chỉ có tỉ số là đáng kể.
:::

::: figure fig:are-isotherm-work {fig=f1-05-isotherm-work width=0.85}
Công trong @ex:are-work vẽ thành một diện tích. Hai đường ở 1,24 và 2,48 bar là hai hình chữ nhật giữ nó ở giữa.
:::

1718 J ấy là công lớn nhất mà chất khí có thể cho trên chặng đường này. Pit-tông thật nào cũng cho ít hơn, vì các quả cân được bớt đi theo từng bước, và pit-tông cọ vào thành. Và chỉ cần một trong ba giả thiết không đúng là @eq:are-work cũng không đúng nữa. Một chất khí phụt nhanh ra ngoài trời chỉ đẩy không khí đi, và công là $-p_\text{out}\,(V_2 - V_1)$. Một chất khí không có bể nước thì lạnh đi trong lúc sinh công, nên áp suất của nó giảm nhanh hơn $1/V$. Còn ở áp suất cao thì không chất khí nào là lí tưởng.

Năng lượng ấy từ đâu ra? Không phải từ khí lí tưởng, vì năng lượng của nó chỉ phụ thuộc vào nhiệt độ. Nó đến dưới dạng nhiệt từ bể nước, đúng 1,72 kJ.

## Cùng một diện tích trên một trục khác {#sec:are-substitution}

Còn lại một hàng của @fig:are-inverse-table, hàm mũ. Độ dốc của $\mathrm{e}^{kx}$ là $k\,\mathrm{e}^{kx}$, nên
$$ \int_a^b \mathrm{e}^{kx}\,\mathrm{d}x = \frac{\mathrm{e}^{kb} - \mathrm{e}^{ka}}{k}. $$ {#eq:are-exp}

Chữ $k$ ở dưới vạch phân số từ đâu ra? Bạn đã dùng nó trong @ex:are-charge rồi, với $k = -1/\tau$. Nhưng có một cách để *nhìn thấy* nó, và cách ấy sẽ giúp bạn với nhiều tích phân khác.

Đồng ở @sec:slope-and-area lớn lên nhờ một dòng điện giảm theo $\mathrm{e}^{-t/\tau}$, với $\tau = \qty{600}{s}$. Vì sao phải đếm thời gian của nó bằng giây? Hãy lấy chính $\tau$ làm đơn vị, và gọi thời gian tính bằng đơn vị ấy là $x = t/\tau$. Sau 600 s, $x$ là 1. Sau 1200 s, nó là 2. @fig:are-substitution có một đường cong nằm trên cả hai thang. Các độ cao như nhau. Chỉ có con số cho bề rộng của dải là thay đổi: một bước $\mathrm{d}x$ ứng với $\tau\,\mathrm{d}x$ giây.

::: figure fig:are-substitution {fig=f1-05-substitution width=0.85}
Dòng điện của @ex:are-charge trên hai thang. Dải được tô rộng 120 s trên thang phía trên và rộng 0,2 trên thang phía dưới.
:::

Vậy hãy viết $\tau\,\mathrm{d}x$ thay cho $\mathrm{d}t$, và $x$ thay cho $t/\tau$:
$$ \int_0^{t} I_0\,\mathrm{e}^{-t'/\tau}\,\mathrm{d}t' = I_0\,\tau \int_0^{t/\tau} \mathrm{e}^{-x}\,\mathrm{d}x. $$ {#eq:are-substitution}
Bây giờ mọi con số của thí nghiệm này đứng ở phía trước, và tích của chúng là một điện tích, 0,50 A nhân với 600 s. Phía sau chúng là một diện tích không có đơn vị và không thuộc về riêng ai. Nó như nhau cho một dòng điện, cho một thứ thuốc trong máu và cho một hạt nhân phân rã. Tính nó một lần, và bạn có nó cho tất cả.

Cách làm này gọi là [phép đổi biến]{.idx}. Nó có ba phần, và người ta hay quên phần thứ hai và phần thứ ba:

1. Đặt cho phần bên trong một chữ mới, ở đây là $x = t/\tau$.
2. Đổi cả bề rộng của các dải, ở đây là $\mathrm{d}t = \tau\,\mathrm{d}x$.
3. Đổi cả hai đầu mút, ở đây từ 0 và $t$ thành 0 và $t/\tau$.

Khi trục mới bằng trục cũ nhân với một con số cố định thì chỉ có thế. Nếu mỗi chỗ các dải bị kéo giãn một khác, vẫn ba bước ấy dùng được với $\mathrm{d}t = (\mathrm{d}t/\mathrm{d}x)\,\mathrm{d}x$, tức là quy tắc dây chuyền đọc ngược.

::: remark rem:are-no-formula (Khi không có công thức)
Công thức nào cũng tìm được độ dốc, với các quy tắc của tấm thẻ. Diện tích thì không. Với $\mathrm{e}^{-x^2}$, sẽ không bao giờ có ai viết ra được một công thức dựng từ luỹ thừa, hàm mũ và logarit, vì không có công thức nào như thế. Diện tích dưới nó vẫn là một con số, và bạn có thể giữ nó giữa hai tổng như ở @sec:strips. Vậy thiếu công thức không phải là lỗi của bạn. Đa số diện tích trong phòng thí nghiệm không có công thức, và mục tiếp theo nói về chúng.
:::

::: check chk:a-small-table
1. Tìm $\int_1^3 x^2\,\mathrm{d}x$. Rồi giữ đáp án của bạn ở giữa hai hình chữ nhật.
2. Một chất khí bị nén chậm từ 20 L trở về 10 L ở 25 °C. Bây giờ $w$ cho một mol là bao nhiêu? Dấu của nó nói gì?
3. Khí của @ex:are-work giãn từ 10 L đến 40 L. Nó cho bao nhiêu công? Bạn không cần máy tính bỏ túi nếu dùng con số của một lần gấp đôi.
4. Có người viết $\int_1^2 \mathrm{d}x/x = \left[x^0/0\right]_1^2$. Sai ở đâu?
5. Diện tích dưới $\mathrm{e}^{-t/\tau}$ từ 0 đến $\tau$ là 0,632 $\tau$. Với một dòng điện bắt đầu ở 2,0 A và có $\tau$ = 30 s, sau 30 s điện tích là bao nhiêu?
:::
