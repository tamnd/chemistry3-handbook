---
title: Độ dốc từ các điểm nhiễu
source: content/P4-chemical-kinetics/01-what-is-a-rate/03-a-slope-from-noisy-points.md
source_hash: ed41fb8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở giây 30, cốc mất khối lượng nhanh đến mức nào? Đoạn phim có một con số cho mỗi giây. Đây là các con số quanh giây ấy.

| Giây | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cân, g | 148,78 | 148,77 | 148,78 | 148,76 | 148,77 | 148,75 | 148,75 | 148,76 | 148,74 | 148,74 | 148,73 |

Độ dốc là một hiệu chia cho một thời gian. "Ở giây 30" nghĩa là sát giây 30, nên bạn lấy hai điểm gần nhất, 29 và 31. Số trên cân giảm 0,02 g trong 2 s: 10 mg/s. Để chắc chắn, một người khác lấy hai điểm 28 và 32. Cả hai đều là 148,76. Vậy cốc *không* mất gì cả.

Hai phép tính đều đúng. Vậy sai ở đâu?

## Gần thì nhiễu, xa thì sai {#sec:rat-near-and-far}

Mỗi con số của cân nhảy lên xuống một chút, khoảng 0,0085 g trong bản ghi của chúng tôi, và nó được làm tròn đến 0,01 g. Giữa giây 29 và giây 31, khối lượng thật thay đổi 0,0095 g. Bước nhảy lớn bằng chính thứ mà bạn muốn thấy.

Vậy hãy đi ra xa hơn. Lấy điểm ở 10 s trước và 10 s sau thì khối lượng đã thay đổi gấp mười lần, còn các bước nhảy vẫn như trước.

| Hai điểm cách giây 30 | Độ dốc từ đoạn phim, mg/s | Độ không đảm bảo đo do các bước nhảy, mg/s |
| --- | --- | --- |
| 1 s | 10,0 | 6,0 |
| 2 s | 0,0 | 3,0 |
| 5 s | 5,0 | 1,2 |
| 10 s | 5,0 | 0,6 |
| 20 s | 4,5 | 0,3 |
| 30 s | 4,5 | 0,2 |

Chương trình tạo ra đoạn phim biết độ dốc thật: 4,76 mg/s. Hai dòng đầu vô dụng. Hai dòng tiếp theo thì tốt. Còn hai dòng cuối? Độ không đảm bảo đo của chúng nhỏ nhất, vậy mà chúng không gần sự thật hơn. Đường cong uốn đi, và một đường thẳng bắc ngang chỗ uốn có độ dốc khác với độ dốc của đường cong ở giữa.

::: figure fig:rat-near-and-far-points {fig=p4-01-near-and-far-points width=1}
Độ dốc ở giây 30 từ hai điểm của cùng một đoạn phim, với bốn khoảng cách. Hai điểm gần cho độ dốc nào cũng được. Hai điểm xa cho một độ dốc yên ổn mà hơi sai. Bản ghi tự đặt ra.
:::

Vậy có hai sai số, và chúng kéo về hai phía ngược nhau. Cái thứ nhất là ngẫu nhiên và nhỏ dần theo khoảng cách. Cái thứ hai là hệ thống và lớn dần. Mỗi cái lớn bao nhiêu?

::: derivation der:rat-two-errors (Hai sai số của một độ dốc) {lean="none: một chuỗi Taylor, cắt sau số hạng thứ ba"}
Lấy hai điểm ở $t - h$ và $t + h$. Độ dốc của đường thẳng qua chúng là $\big(S(t+h) - S(t-h)\big)/2h$.

*Các bước nhảy.* Mỗi số đọc có độ không đảm bảo đo $u$, và hai số đọc không biết gì về nhau. Hiệu của chúng có $\sqrt{2}\,u$ (F3, Chương 4). Chia cho $2h$ (chữ nhỏ *jumps* nghĩa là "các bước nhảy"):
$$ u_\mathrm{jumps} = \frac{u}{\sqrt{2}\,h}. $$ {#eq:rat-noise-of-slope}

*Chỗ uốn.* Viết đường cong ở gần $t$ thành một chuỗi, với độ dốc $S'$, độ uốn $S''$ và đạo hàm bậc ba $S'''$:
$$ S(t \pm h) = S \pm h\,S' + \tfrac{1}{2}h^2 S'' \pm \tfrac{1}{6}h^3 S''' + \dots $$
Lấy hiệu của hai biểu thức. Các số hạng chứa $S$ và $S''$ mất đi, vì chúng giống nhau ở hai phía. Phần còn lại, chia cho $2h$, là $S' + \tfrac{1}{6}h^2 S'''$. Vậy độ dốc bị sai $\tfrac{1}{6}h^2 S'''$.
:::

May mắn là độ uốn đơn giản $S''$ mất đi. Điều đó chỉ xảy ra vì $t$ nằm ở *chính giữa*. Nếu lấy một điểm và điểm cạnh nó chỉ ở một phía, sai số do uốn là $\tfrac{1}{2}h\,S''$, lớn hơn nhiều. Vì vậy một độ dốc thuộc về chỗ chính giữa hai điểm của nó, chứ không thuộc về một trong hai điểm. Ở mục sau, điều này sẽ giúp ta.

## Chọn khoảng cách {#sec:rat-choose-the-distance}

Bây giờ là một trường hợp bạn sẽ gặp thường xuyên: một tín hiệu mỗi giây mất đi cùng một phần, $S = S_0 e^{-kt}$. Đạo hàm bậc ba của nó là $-k^3 S$ và độ dốc của nó là $-kS$. Vậy chỗ uốn làm độ dốc dốc hơn thật một phần bằng $(kh)^2/6$. Chỉ có tích $kh$ là đáng kể: đó là khoảng cách đo bằng thời gian riêng của phản ứng.

::: example ex:rat-distance-of-points (Năm khoảng cách)
Các số đọc của một sự giảm có độ không đảm bảo đo 0,5 phần trăm giá trị ở thời điểm ấy. Độ dốc không chắc chắn đến mức nào với $kh$ = 0,02; 0,05; 0,1; 0,2 và 0,5?

Do các bước nhảy, phần sai là $\frac{0{,}005}{\sqrt{2}\,kh}$, và do chỗ uốn là $\frac{(kh)^2}{6}$.

| $kh$ | do các bước nhảy | do chỗ uốn |
| --- | --- | --- |
| 0,02 | 18 % | 0,007 % |
| 0,05 | 7,1 % | 0,04 % |
| 0,1 | 3,5 % | 0,17 % |
| 0,2 | 1,8 % | 0,67 % |
| 0,5 | 0,71 % | 4,2 % |

Số đọc phân tán nửa phần trăm là số đọc tốt. Thế mà hai điểm sát nhau vẫn cho một độ dốc sai 18 phần trăm. Chỗ tốt nhất là chỗ không cái nào trong hai cái lớn, giữa 0,2 và 0,5.
:::

Chính xác là ở đâu? Gọi $a$ là độ không đảm bảo đo tương đối của một số đọc. Cộng bình phương của hai sai số, tìm tổng nhỏ nhất, và bạn được một quy tắc ngắn (@exr:rat-best-distance có các bước; chữ nhỏ *best* nghĩa là "tốt nhất"):
$$ (kh)_\mathrm{best} = \sqrt[3]{3a}. $$ {#eq:rat-best-distance}

Với $a = 0{,}005$, kết quả là 0,25 (@fig:rat-two-errors-cross), và độ dốc khi đó đúng đến 1,8 phần trăm. Nếu chu kì bán huỷ là 10 phút thì $h$ là 3,6 phút. Vậy hai điểm cách nhau hơn bảy phút. Phần lớn mọi người không dám đi xa đến thế.

::: figure fig:rat-two-errors-cross {fig=p4-01-two-errors-cross width=0.8}
Hai sai số theo khoảng cách, với số đọc có độ không đảm bảo đo 0,5 phần trăm, trên các trục logarit. Một cái giảm, một cái tăng, và chỗ tốt nhất nằm gần nơi chúng gặp nhau.
:::

::: figure fig:rat-choose-the-distance {fig=p4-01-choose-the-distance width=1 interactive=choose-the-distance}
Hãy trượt khoảng cách. Hai điểm rời xa nhau trên đường cong, và hai thanh cho thấy các bước nhảy và chỗ uốn làm gì với độ dốc.
:::

Căn bậc ba là tin vui. Nếu bạn đoán sai độ phân tán hai lần thì khoảng cách chỉ đổi một phần tư. Thung lũng trong @fig:rat-two-errors-cross rộng.

## Một đường thẳng qua nhiều điểm {#sec:rat-many-points}

Hai điểm chỉ dùng hai số đọc. Đoạn phim có một số đọc cho mỗi giây. Các số đọc khác có giúp được không?

Có, bằng một đường thẳng bình phương tối thiểu qua tất cả chúng (F3, Chương 9). Với năm điểm cách đều nhau một bước $h$ và cùng độ không đảm bảo đo $u$, độ dốc (*slope*) có
$$ u_\mathrm{slope} = \frac{u}{\sqrt{10}\,h} = \qty{0.316}{}\,\frac{u}{h}. $$ {#eq:rat-line-through-five}

Còn nếu bạn chỉ lấy điểm đầu và điểm cuối trong năm điểm? Khoảng cách của chúng là $4h$, nên độ dốc có $\sqrt{2}\,u/4h = 0{,}354\,u/h$. Ba điểm ở giữa chỉ làm nó tốt hơn một phần mười. Không nhiều. Thứ làm nên một độ dốc tốt là *độ trải*, và các điểm gần hai đầu làm gần như hết công việc.

::: figure fig:rat-line-through-five {fig=p4-01-line-through-five width=0.8}
Năm điểm của đoạn phim từ giây 10 đến giây 50, và đường thẳng qua chúng: 4,6 mg/s, với độ không đảm bảo đo 0,3. Dải nhạt là những đường thẳng khớp tốt không kém. Bản ghi tự đặt ra.
:::

Nhiều điểm thì có ích khi chúng đủ nhiều. Cả 41 số đọc từ giây 10 đến giây 50 cho 4,5 mg/s, với độ không đảm bảo đo 0,1. Độ trải vẫn thế, mà độ không đảm bảo đo chưa đến một nửa so với năm điểm. Vì vậy bạn quay phim cái cân chứ không ghi bằng tay.

Có hai lời cảnh báo đi với một đường thẳng như thế. Các điểm phải độc lập. Một cái cân lấy trung bình trong một giây sẽ cho cùng một bước nhảy hai lần, và khi đó 41 con số chỉ đáng giá ít hơn. Và đường thẳng phải được phép: trong 40 giây đường cong có uốn, và đường thẳng che mất chỗ uốn. Nếu bạn thấy các điểm nằm trên đường thẳng ở hai đầu và nằm dưới nó ở giữa, hãy khớp một đường cong và lấy độ dốc của đường cong ấy.

::: check chk:a-slope-from-noisy-points
1. Bạn tăng khoảng cách $h$ lên gấp đôi. Điều gì xảy ra với sai số do các bước nhảy, và với sai số do chỗ uốn?
2. Một người có số đọc cho mỗi giây và lấy hai điểm cạnh nhau cho mọi độ dốc. Đồ thị các độ dốc trông như một đám mây. Bạn sẽ đổi điều gì mà không cần làm thí nghiệm mới?
3. Một sự giảm có $k = 0{,}010$ mỗi giây và số đọc có độ không đảm bảo đo 1 phần trăm. Bạn chọn khoảng cách nào?
4. @fig:rat-check-distance vẽ cùng một bảng số với ba cách chọn điểm. Bạn sẽ chọn cách nào, và hai cách kia sai ở đâu?
:::

::: figure fig:rat-check-distance {fig=p4-01-check-distance width=1}
Cho câu hỏi 4 của phần kiểm tra. Cùng các điểm ấy ba lần, với ba cặp điểm cho độ dốc ở mũi tên.
:::

Bây giờ bạn lấy được độ dốc ở bất cứ đâu trên một đường cong. Có một chỗ mà các nhà hoá học thích hơn mọi chỗ khác.
