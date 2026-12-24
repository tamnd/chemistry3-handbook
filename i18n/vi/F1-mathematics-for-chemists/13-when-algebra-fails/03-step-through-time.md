---
title: Từng bước qua thời gian
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/03-step-through-time.md
source_hash: 5f3231e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 55 °C, nitrogen pentoxide tự phân huỷ. Năm 1921, hai nhà hoá học đo áp suất của nó, vẽ một đường cong qua các số đọc, rồi từ đó tính ra còn lại bao nhiêu [@daniels1921]. Các con số của họ cho hằng số tốc độ 0,0900 mỗi phút. Vậy sau mười phút phải còn lại phần $\mathrm{e}^{-0{,}9} = 0{,}4066$. Đó là công thức của @sec:req-one-curve.

Bây giờ hãy tưởng tượng không ai cho bạn biết công thức. Bạn biết quy tắc: khi còn lại phần $y$, pentoxide biến mất với tốc độ $0{,}0900\,y$ mỗi phút. Bạn biết điểm bắt đầu, $y = 1$. Phần còn lại máy tính bỏ túi làm được. Cách này nên học trên một phản ứng đã biết đáp số, vì phản ứng sau có thể có hai mươi chất mà không có công thức nào.

## Một bước, và phần nó bỏ lỡ {#sec:num-one-step}

Độ dốc cho bạn biết $y$ thay đổi nhanh thế nào *ngay lúc này*. Hãy lấy một mẩu thời gian ngắn $\Delta t$, và làm như thể suốt lúc ấy độ dốc không đổi. Khi đó
$$ y(t + \Delta t) \approx y(t) + \Delta t \times \text{độ dốc tại } t. $$ {#eq:num-euler}
Bạn đã gặp cách đi này ở @sec:req-walk, với một cây thước. Đó là phương pháp Euler. @fig:num-one-step cho thấy một bước dài.

::: figure fig:num-one-step {fig=f1-13-one-step width=1}
Một bước 5 phút của pentoxide. Mũi tên giữ độ dốc lúc bắt đầu, $-0{,}0900$ mỗi phút, và đáp xuống $1 - 5 \times 0{,}0900 = 0{,}55$. Đường cong uốn ra xa mũi tên.
:::

Phần lệch có một nguyên nhân đơn giản. Độ dốc đã không giữ nguyên. Nó dốc ở lúc đầu và bớt dốc ở lúc cuối, mà mũi tên chẳng hay biết gì. Bạn nói được phần lệch lớn chừng nào trước khi biết đường cong.

::: derivation der:num-euler (Nửa bước, nửa sai số) {lean="none: một ước lượng chỉ giữ số hạng lớn nhất theo độ dài bước, phần còn lại nói bằng lời"}
Trong một bước, độ dốc thay đổi. Nó thay đổi với tốc độ $y''$, tức là độ dốc của độ dốc, đạo hàm bậc hai ở @sec:flat-points-and-bends. Sau thời gian $\Delta t$, nó đã thay đổi khoảng $y''\,\Delta t$. Tính trung bình trên cả bước, nó lệch một nửa số ấy. Vậy một bước lệch khoảng
$$ \tfrac{1}{2}\,y''\,\Delta t^2. $$ {#eq:num-step-miss}
Bước ngắn đi một nửa thì phần lệch này chỉ còn một phần tư. Nhưng giờ cũng thời gian ấy bạn cần gấp đôi số bước, tức là $T/\Delta t$ bước cho thời gian $T$. Tất cả cộng lại lệch khoảng
$$ \frac{T}{\Delta t} \times \tfrac{1}{2}\,y''\,\Delta t^2 = \tfrac{1}{2}\,T\,y''\,\Delta t, $$ {#eq:num-euler-error}
với một giá trị trung bình của $y''$. Một phần tư phần lệch, nhưng gấp đôi số lần, thành một nửa sai số.
:::

Với pentoxide, độ dốc là $-0{,}0900\,y$, nên $y'' = 0{,}0900^2\,y$. Bước đầu tiên dài 2 phút phải lệch $\frac{1}{2} \times 0{,}0081 \times 4 = 0{,}016$. Nó đáp xuống 0,820, còn công thức nói 0,835. Phần lệch là 0,015.

::: example ex:num-euler (Mười phút đi bộ)
Đi năm bước, mỗi bước 2 phút. Trong mỗi bước, phần $2 \times 0{,}0900 = 0{,}18$ của lượng đang có biến mất, nên lần nào máy tính cũng chỉ phải nhân với 0,82. Sau hai bước bạn có
$$ 1 \to \qty{0.820}{} \to \qty{0.672}{}. $$
Ba bước cuối, hãy tự làm. Bạn phải về đến 0,371.

Rồi làm lại tất cả với nửa bước. Trong 1 phút có 0,09 biến mất, và mười thừa số 0,91 cho 0,389. Bảng sau đi tiếp.

| Số bước | Độ dài | Phần còn lại | Thấp hơn 0,4066 |
| --- | --- | --- | --- |
| 1 | 10 min | 0,1000 | 0,3066 |
| 2 | 5 min | 0,3025 | 0,1041 |
| 5 | 2 min | 0,3707 | 0,0358 |
| 10 | 1 min | 0,3894 | 0,0172 |
| 20 | 30 s | 0,3982 | 0,0084 |
| 40 | 15 s | 0,4024 | 0,0042 |
| 100 | 6 s | 0,4049 | 0,0017 |
:::

Từ năm bước trở đi, cột cuối giữ đúng lời hứa: gấp đôi số bước, một nửa sai số. @fig:num-euler-steps vẽ hai trong các lần tính ấy.

::: figure fig:num-euler-steps {fig=f1-13-euler-steps width=1 interactive=shorter-steps}
Mười phút phân huỷ, đi năm bước và đi mười bước. Cả hai đường gấp khúc đều nằm dưới đường cong, vì mỗi đoạn cứ giữ một độ dốc đã cũ.
:::

## Sai số mà không cần đáp số {#sec:num-error-without}

Trong bảng có điều gì đó kì lạ. Muốn viết cột cuối, ta phải có công thức. Mà đã có công thức thì đâu cần các bước. Khi chẳng có gì để so sánh, làm sao biết sai số?

Hãy so các lần tính với nhau. Năm bước cho 0,3707 và mười bước cho 0,3894. Hiệu là 0,0187. Lần thứ hai có sai số bằng nửa lần thứ nhất, nên nửa đầu của sai số đã mất và nửa kia vẫn còn. Phần còn đó phải lớn gần bằng phần đã mất: 0,0187. Sai số thật của lần thứ hai là 0,0172. Thế là đủ gần, mà bạn chưa hề nhìn công thức.

::: remark rem:num-two-runs (Hai lần tính cho bạn biết sai số)
Hãy làm cùng một phép tính hai lần, lần thứ hai với nửa bước. Với phương pháp Euler, *hiệu* của hai đáp số vào khoảng sai số mà đáp số tốt hơn vẫn còn mang. Nếu chỉ tính một lần, bạn có một con số. Nếu tính hai lần, bạn còn biết con số ấy tốt đến đâu.
:::

Bạn có thể đi thêm một nước nữa và cộng phần còn thiếu vào. $0{,}3894 + 0{,}0187 = 0{,}4081$. Số này chỉ sai 0,0015, ít hơn mỗi lần tính kia hơn mười lần. Hai mươi bước cũng không được như thế, mà bốn mươi bước cũng không.

## Nhìn hai lần rồi hãy bước {#sec:num-heun}

Muốn tốt hơn một nghìn lần với phương pháp Euler, phải đi gấp một nghìn lần số bước. Có một cách khôn hơn. Phần lệch sinh ra vì ta chỉ đọc độ dốc ở lúc đầu. Vậy hãy đọc cả ở lúc cuối.

Nhưng bạn chưa biết lúc cuối. Vì thế, trước hết hãy đến đó bằng một bước đi thử. Nó không đáp đúng chỗ, nhưng đủ gần để đọc độ dốc ở đấy. Rồi quay về và bước thật, với trung bình của hai độ dốc. @fig:num-heun cho thấy ba động tác.

::: figure fig:num-heun {fig=f1-13-heun width=1}
Vẫn bước 5 phút ấy. Bước đi thử đáp xuống 0,55, nơi độ dốc là $-0{,}0495$ mỗi phút. Với trung bình của hai độ dốc, $-0{,}0698$, bạn đáp xuống 0,651. Đường cong ở 0,638.
:::

::: derivation der:num-midpoint (Trung bình của hai độ dốc) {lean="none: một phép tính cho một phương trình và một ước lượng"}
Với quy tắc $\mathrm{d}y/\mathrm{d}t = -ky$, độ dốc thứ nhất là $-ky$. Bước đi thử đáp xuống $y - k\Delta t\,y$, và độ dốc ở đó là $-k(1 - k\Delta t)\,y$. Trung bình của hai độ dốc là $-k\,(1 - \frac{1}{2}k\Delta t)\,y$. Bước theo độ dốc ấy thì đáp xuống
$$ y - \Delta t\,k\,(1 - \tfrac{1}{2}k\Delta t)\,y = \left(1 - k\Delta t + \tfrac{1}{2}(k\Delta t)^2\right)y. $$ {#eq:num-heun}
Với $k\Delta t = 0{,}18$, thừa số là 0,8362. Phương pháp Euler có 0,82, còn công thức có $\mathrm{e}^{-0{,}18} = 0{,}8353$.
:::

Đây là [phương pháp Heun]{.idx}. Năm bước cho 0,4088, thừa 0,0023. Bạn đã đọc mười độ dốc cho kết quả ấy. Mười bước của phương pháp Euler cũng cần mười độ dốc, và chúng lệch 0,0172. Cùng một công sức mà sai số nhỏ hơn gần tám lần.

Khi giảm bước đi một nửa thì còn hay hơn nữa. Lúc ấy sai số của Heun chỉ còn *một phần tư*, vì phần lớn nhất của chỗ lệch đã được lo xong. Ta có thể đi tiếp theo cách ấy. Một phương pháp có bốn độ dốc trong mỗi bước, [phương pháp Runge và Kutta]{.idx}, chia sai số của nó cho mười sáu. Đi năm bước, nó chỉ lệch công thức 0,000 004. @fig:num-error-and-step so sánh cả ba.

::: figure fig:num-error-and-step {fig=f1-13-error-and-step width=1}
Phần còn lại sau mười phút sai bao nhiêu, với bốn độ dài của bước. Cả hai thang đều đi theo những thừa số bằng nhau. Mỗi lần bước giảm một nửa, sai số nhỏ đi 2, 4 hoặc 16 lần.
:::

Phần lớn chương trình giải phương trình tốc độ dùng một phương pháp cùng họ với ba phương pháp này. Chúng còn tự chọn bước, dài khi chẳng có gì xảy ra và ngắn khi có nhiều chuyện. Làm sao chúng biết? Chúng tính mỗi bước theo hai cách rồi nhìn hiệu, như bạn vừa làm.

## Hai giai đoạn nối tiếp, tính từng bước {#sec:num-chain}

Giờ đến một chuỗi. Ở @sec:two-steps-in-a-row, A biến thành B, và B biến thành C, với 0,10 và 0,15 mỗi phút. Ở đó phải có mẹo mới tìm được công thức cho B. Đi từng bước thì chẳng cần mẹo. Bạn cần ba cái hộp, và một quy tắc cho biết cái gì đi từ hộp này sang hộp sau.

::: example ex:num-chain (Ba cái hộp)
Bắt đầu với tất cả ở A: 1; 0; 0. Đi những bước 2 phút. Trong mỗi bước, phần $2 \times 0{,}10 = 0{,}20$ của A sang B, và phần $2 \times 0{,}15 = 0{,}30$ của B sang C. Cả hai đều đọc ở đầu bước.

*Bước thứ nhất.* 0,200 đi từ A sang B. Trong B chưa có gì, nên chưa có gì đi tiếp. Bây giờ bạn có 0,800; 0,200; 0.

*Bước thứ hai.* 0,160 đi từ A sang B, và 0,060 đi từ B sang C. Bây giờ bạn có 0,640; 0,300; 0,060.

Hãy đi thêm hai bước nữa. Bạn phải tìm được 0,512; 0,338; 0,150 rồi 0,410; 0,339; 0,251.
:::

@fig:num-chain-in-steps so cách đi này với công thức.

::: figure fig:num-chain-in-steps {fig=f1-13-chain-in-steps width=1}
Chuỗi phản ứng tính theo những bước 2 phút, vẽ thành điểm, và công thức, vẽ thành đường cong. Ở mọi bước, tổng của ba phần đúng bằng 1.
:::

B lên cao nhất đúng lúc, gần 8 phút, nhưng đỉnh của nó là 0,34 chứ không phải 0,30. Đó là hậu quả của bước dài. Với bước 1 phút, đỉnh là 0,316.

Hãy nhìn các điểm màu xám. Thứ gì rời A thì đến B, và thứ gì rời B thì đến C. Vì thế ở mỗi bước tổng của ba phần vẫn là 1, đến tận chữ số cuối cùng. Đó là dấu hiệu tốt cho việc ghi sổ. Nó chẳng nói gì về độ dài của bước: tổng thì hoàn hảo mà B thì lớn hơn giá trị đúng một phần bảy.

Cách đi này không bận tâm có bao nhiêu hộp, hay các quy tắc kì lạ đến đâu. Hai phân tử phải gặp nhau, một tốc độ thay đổi theo nhiệt độ, một cái vòi mở ra sau năm phút: lần nào cũng vậy, bạn đọc quy tắc, nhân với $\Delta t$ rồi cộng vào.

## Đặt cạnh một lần đo thật {#sec:num-real-run}

Một con số tính ra phải tốt đến đâu? Tốt hơn con số đo được, và không cần hơn nữa. @fig:num-n2o5-steps đặt các bước của ta bên cạnh lần đo năm 1921.

::: figure fig:num-n2o5-steps {fig=f1-13-n2o5-steps width=1}
Nitrogen pentoxide ở 55 °C. Điểm lớn: lấy từ đường cong đo được, là áp suất tính bằng mmHg (milimét thuỷ ngân, một đơn vị áp suất cũ). Màu đen: công thức. Điểm nhỏ: các bước 2 phút, xuất phát từ điểm lớn ở 4 phút. Dữ liệu: [@daniels1921], lần đo 26.
:::

Ở phút 14 còn 94,9 mmHg pentoxide. Công thức nói 96,1 và các bước nói 87,6. Hai nhà hoá học đọc áp suất chính xác đến khoảng 1 mmHg. Vậy công thức khớp với thí nghiệm gần như tốt hết mức có thể đòi hỏi, còn các bước 2 phút của ta thì không. Nếu không biết, bạn có thể đổ lỗi cho thí nghiệm, hay cho định luật tốc độ. Thủ phạm lại là độ dài của bước.

::: check chk:step-through-time
1. $y$ bắt đầu từ 100, và quy tắc là $\mathrm{d}y/\mathrm{d}t = -0{,}2\,y$ mỗi giây. Hãy đi ba bước 1 s theo phương pháp Euler. So với $100\,\mathrm{e}^{-0{,}6} = 54{,}9$.
2. Với cùng quy tắc ấy, hãy đi một bước 1 s theo phương pháp Heun, rồi so với $100\,\mathrm{e}^{-0{,}2} = 81{,}9$.
3. Một lần tính cho 0,482 và lần thứ hai, với nửa bước, cho 0,490. Cả hai dùng phương pháp Euler. Sai số của lần thứ hai vào khoảng bao nhiêu, và đáp số nào tốt hơn cả hai?
4. Với một thứ lớn lên theo $\mathrm{d}y/\mathrm{d}t = +ky$, đường gấp khúc của Euler nằm trên hay dưới đường cong? Vì sao?
5. Trong @ex:num-chain, có người tìm được 0,640; 0,360; 0,060 sau bước thứ hai. Phép thử nào cho thấy là sai, và người ấy đã quên điều gì?
:::

Bước ngắn hơn thì tốn thời gian và cho thêm chữ số. Nghe như một cuộc đổi chác công bằng, và với pentoxide thì đúng là thế. Nhưng có những phản ứng mà bước không được phép dài, ngay cả khi bạn chỉ cần ít chữ số. Nếu bạn để bước dài quá một chút, đáp số không phải kém đi một chút. Nó nổ tung.
