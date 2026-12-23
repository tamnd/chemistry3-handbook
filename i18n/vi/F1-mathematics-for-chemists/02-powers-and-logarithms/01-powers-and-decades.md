---
title: Luỹ thừa và bước mười
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/01-powers-and-decades.md
source_hash: 990c93c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cốc đựng nước đường \qty{1}{mol/L}. Tức là 342 g đường trong một lít, ngọt như si-rô. Hãy lấy một phần mười lượng nước đường ấy sang một cốc mới, rồi đổ thêm nước sạch cho đến thể tích cũ. Bây giờ làm y như vậy với cốc mới, rồi với cốc tiếp theo. Bạn làm được bao nhiêu lần thì hết đường?

Ta hãy xét một giọt từ mỗi cốc. Một giọt có thể tích khoảng 50 µL, tức là \qty{5.0e-5}{L}, hay 0,000050 L. Trong một giọt của cốc đầu tiên có

$$ \qty{1}{mol/L} \times \qty{5.0e-5}{L} = \qty{5.0e-5}{mol} $$

đường. Một mol có $\const[4]{N_A}$ nhân với một phân tử, nên giọt nước có

$$ \qty{5.0e-5}{mol} \times \const[4]{N_A} = \qty{3.0e19}{} $$

phân tử. Viết hẳn ra là 30 000 000 000 000 000 000.

Bạn không cần chia con số này cho mười hết lần này đến lần khác. Hãy nhìn các chữ số 0. Có 19 chữ số 0 sau số 3. Mỗi cốc mới có một phần mười lượng đường của cốc trước, và khi lấy một phần mười của một số có các chữ số 0 ở cuối thì bớt đi một chữ số 0. Vậy sau 19 bước không còn chữ số 0 nào, và một giọt có 3 phân tử đường. @fig:lgs-dilution-row cho thấy hai đầu của dãy cốc.

::: figure fig:lgs-dilution-row {fig=f1-02-dilution-row width=1}
Mỗi cốc loãng bằng một phần mười cốc trước. Các số ở dưới là số phân tử đường trong một giọt 50 µL. Sau 20 bước, phần lớn các giọt không còn phân tử nào.
:::

Còn đi thêm một bước nữa thì sao? Phép tính cho 0,3 phân tử. Không có cái gọi là một phần ba phân tử đường. Số 0,3 là giá trị trung bình: trong mười giọt thì khoảng ba giọt có một phân tử, các giọt còn lại là nước sạch.

Vậy là hai mươi bước, và một giọt đi từ si-rô đến không còn gì. Con số 30 000 000 000 000 000 000 nghe như không có điểm cuối, nhưng bạn đã đếm lùi từ nó trên các ngón tay và ngón chân. Làm được thế vì bạn không đếm phân tử. Bạn đếm *bước mười*.

## Đếm chữ số 0 {#sec:lgs-zeros}

Số 1000 là ba số mười nhân với nhau, $10 \times 10 \times 10$. Ta viết $10^3$ và đọc là "mười mũ ba". Số 3 nhỏ gọi là [số mũ]{.idx}. Nó cho biết có bao nhiêu số mười nhân với nhau. Với số mười, nó còn cho biết con số có bao nhiêu chữ số 0.

Hãy nhân 100 với 1000. Bạn được 100 000. Hai chữ số 0 và ba chữ số 0 thành năm chữ số 0. Theo cách viết mới, đó là

$$ 10^2 \times 10^3 = 10^{2+3} = 10^5. $$ {#eq:lgs-add}

Hãy đọc dòng này hai lần. Ở bên trái, hai số được *nhân* với nhau. Ở số mũ, hai số được *cộng* với nhau. Mọi thứ trong chương này đều đi ra từ một dòng ấy.

Phép chia thì bớt chữ số 0. $100\,000/100 = 1000$, hay $10^5/10^2 = 10^{5-2} = 10^3$. Khi không còn chữ số 0 nào thì sao? Một trăm chia cho một trăm là 1. Các số mũ cho $10^{2-2} = 10^0$. Vậy $10^0$ là 1. Nó phải như vậy, nếu không quy tắc sẽ dừng ở đây.

Cứ thế đi tiếp. Một trăm chia cho một nghìn là 0,1, và các số mũ cho $10^{2-3} = 10^{-1}$. Vậy $10^{-1}$ là 0,1. Dấu trừ không làm cho con số thành số âm. Nó nói rằng bạn *chia* cho mười chứ không nhân.

| Số bước từ 1 | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Viết thành luỹ thừa | $10^{-3}$ | $10^{-2}$ | $10^{-1}$ | $10^0$ | $10^1$ | $10^2$ | $10^3$ |
| Con số | 0,001 | 0,01 | 0,1 | 1 | 10 | 100 | 1000 |

Sang phải một ô luôn là "nhân mười", và sang trái một ô luôn là "chia mười". Ta gọi mỗi bước như thế là một [bước mười]{.idx}. Tiếng Anh gọi nó là *decade*, cũng là từ chỉ mười năm trong lịch. Trên lịch, một decade là thêm mười năm. Ở đây nó là gấp mười lần. @fig:lgs-decades vẽ ba bước như vậy.

::: figure fig:lgs-decades {fig=f1-02-decades width=1}
Ba bước, từ một chấm đến một nghìn chấm. Mỗi bước có số chấm gấp mười lần bước trước. Bước tiếp theo sẽ cần mười hình như hình cuối.
:::

Các chấm cho bạn thấy vì sao người ta hay ước lượng sai những con số như vậy. Bước từ 100 đến 1000 mang cùng một tên với bước từ 1 đến 10, mà số chấm thêm vào lại nhiều gấp một trăm lần.

## Cây thước thứ hai {#sec:lgs-second-ruler}

Bây giờ hãy cho mỗi bước mười một khoảng dài như nhau trên giấy. Ta được cây thước mà người làm hoá học dùng để đặt các nồng độ lên. @fig:lgs-concentration-scale đi từ nước tinh khiết đến một lít chỉ có một phân tử.

::: figure fig:lgs-concentration-scale {fig=f1-02-concentration-scale width=1}
Mọi nồng độ trong nước đều nằm giữa hai đầu. Đầu phải là chính nước. Ở đầu trái, cả một lít chỉ còn một phân tử. Từ vạch này sang vạch kia là gấp mười lần.
:::

Bạn có thể tính được cả hai đầu. Một lít nước ở 25 °C có khối lượng 997 g, và một mol nước nặng 18,0 g. Vậy nồng độ của nước trong nước là $997/18{,}0 = 55$ mol/L, và không chất tan nào trong nước có thể đậm đặc hơn thế nhiều. Ở bên trái, một phân tử là $1/(\const[4]{N_A}) = \qty{1.7e-24}{mol}$. Nếu nó ở một mình trong một giọt \qty{5.0e-5}{L} thì nồng độ là \qty{3.3e-20}{mol/L}. Bạn đã đi qua chỗ ấy rồi, trên đường từ cốc 19 sang cốc 20.

Giữa giọt nước ấy và nước tinh khiết có 21 bước mười. Một bước pH là một trong số đó. @fig:lgs-two-rulers đặt bảy dung dịch lên cả hai loại thước, để bạn thấy mỗi loại dùng được vào việc gì.

::: figure fig:lgs-two-rulers {fig=f1-02-two-rulers width=1 interactive=two-rulers}
Cùng bảy dung dịch trên hai cây thước. (a) Khoảng cách bằng nhau là *lượng* $\ce{H+}$ chênh nhau như nhau. Bốn trong bảy vạch nằm ngay ở số 0, theo như mắt nhìn được. (b) Khoảng cách bằng nhau là *số lần* như nhau, và vạch nào cũng có chỗ riêng.
:::

Cây thước thứ nhất trả lời câu hỏi "nhiều hơn bao nhiêu?". Nếu bạn hỏi cần bao nhiêu base để dùng hết acid thì đó là cây thước bạn cần. Cây thước thứ hai trả lời câu hỏi "gấp bao nhiêu lần?".

Trên cây thước thứ hai thiếu một thứ: số 0. Bạn cứ đi sang trái xa bao nhiêu cũng được. Mỗi bước là chia cho mười, và một phần mười của một cái gì đó vẫn là một cái gì đó. Trên giấy, bạn có thể pha loãng nước đường mãi mãi. Trong cốc, việc ấy kết thúc ở một phân tử. Cây thước không biết gì về phân tử.

::: example ex:lgs-ruler (Cây thước đến Mặt Trăng)
Vạch của pH 1 cách bao xa nếu pH 14 ở 1 mm? Cây thước đếm ion, nên các khoảng cách có cùng thương số với các nồng độ:
$$ \frac{10^{-1}\ \mathrm{mol/L}}{10^{-14}\ \mathrm{mol/L}} = 10^{-1-(-14)} = 10^{13}. $$
Trừ đi một số mũ âm là cộng nó vào. Vậy vạch nằm ở $10^{13}$ mm. Một mét là $10^3$ mm, một kilômét là $10^3$ m, nên một kilômét là $10^6$ mm. Còn lại
$$ \frac{10^{13}\ \mathrm{mm}}{10^{6}\ \mathrm{mm/km}} = 10^{7}\ \mathrm{km}. $$
So với quãng đường đến Mặt Trăng: $10^7/385\,000 = 26$.
:::

## Giữa các vạch {#sec:lgs-between}

Một dung dịch có \qty{3}{mol/L} muối. Trên cây thước thứ hai nó nằm ở đâu? Đâu đó giữa 1 và 10. Có thể bạn sẽ đặt số 5 vào giữa bước này, vì 5 là một nửa của 10. Hãy thử xem. Điểm giữa là chỗ bạn đến được khi đi *nửa* bước. Hai nửa bước thành một bước, nên hai thừa số bằng nhau phải cho 10. Có phải 5 không? Không, $5 \times 5 = 25$. Có phải 3 không? Gần đúng, $3 \times 3 = 9$. Thử 3,2 thì được 10,24. Con số cần tìm là 3,16, căn bậc hai của 10:

$$ \qty{3.16}{} \times \qty{3.16}{} = \qty{9.99}{}, \qquad\text{nên}\qquad 10^{\qty{0.5}{}} = \sqrt{10} = \qty{3.16}{}. $$

Số mũ không nhất thiết phải là số nguyên. Nó cho biết bạn đi bao xa, và bạn có thể đi nửa bước.

Số 2 nằm ở đâu? Hãy nhân đôi liên tiếp và đếm: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024. Sau mười lần nhân đôi bạn đến 1024, hơn 1000 một chút. Một nghìn cách 1 ba bước. Vậy mười lần nhân đôi là khoảng ba bước, và một lần nhân đôi là khoảng 0,30 bước.

Từ một con số này bạn suy ra phần lớn các số còn lại.

- Nhân đôi hai lần thành 4, nên 4 nằm ở 0,60. Ba lần thành 8, nên 8 nằm ở 0,90.
- Một nửa của 10 là 5. Đi lên trọn một bước rồi lùi lại một lần nhân đôi: $1 - 0{,}30 = 0{,}70$.
- Ba nhân ba là 9, kém 10 một chút. Vậy 3 nằm trước điểm giữa một chút, ở 0,48.
- Hai nhân ba là 6, nên 6 nằm ở $0{,}30 + 0{,}48 = 0{,}78$.

| Con số | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Vị trí trong bước | 0 | 0,30 | 0,48 | 0,60 | 0,70 | 0,78 | 0,85 | 0,90 | 0,95 | 1 |

Hãy thuộc lòng số 0,30 và quên các số kia đi, vì bạn tìm lại được chúng. @fig:lgs-between-the-marks vẽ cả bước này. Các vạch dồn sát nhau về phía đầu phải. Đi từ 1 đến 2 là tăng gấp đôi, còn đi từ 9 đến 10 chỉ là thêm một phần chín.

::: figure fig:lgs-between-the-marks {fig=f1-02-between-the-marks width=1}
Một bước của cây thước, phóng to. Các bước nhảy ở trên là những lần nhân đôi, và cả ba dài bằng nhau. Điểm chính giữa là chỗ của 3,16.
:::

Bước tiếp theo, từ 10 đến 100, có cùng kiểu vạch với 20, 30, 40, và mọi bước khác cũng vậy. Vì thế con số nào cũng có chỗ của nó. Hãy tách nó thành một luỹ thừa của mười và một số từ 1 đến 10. Luỹ thừa cho biết *bước nào*, còn con số cho biết *chỗ nào trong bước ấy*.

::: example ex:lgs-place (Chỗ của một nồng độ)
Một loại giấm có khoảng \qty{0.0038}{mol/L} $\ce{H+}$. Viết dưới dạng luỹ thừa là $3{,}8\times10^{-3}$. Luỹ thừa đưa bạn đến vạch $-3$. Từ đó, 3,8 nằm trước 4 một chút, tức là ở khoảng 0,58. Vị trí là $-3 + 0{,}58 = -2{,}42$.

Từ $-3$ hãy đi sang phải, kể cả khi con số nhỏ. Như thế bạn không bao giờ phải tự hỏi mình đang ở phía nào.
:::

## Mỗi thương số có một độ dài {#sec:lgs-quotient}

Lấy một dải giấy và đánh dấu lên đó đoạn từ 1 đến 2 trong @fig:lgs-between-the-marks. Đặt dải giấy từ 2 đến 4. Vừa khít. Từ 5 đến 10 cũng vừa, và ở bước tiếp theo từ 30 đến 60 cũng vừa. Trên cây thước này, độ dài là số lần gấp, và cùng một số lần thì có cùng một độ dài ở mọi chỗ.

Cũng chính ở đây mà cây thước mới đánh lừa mắt ta. Trong @fig:lgs-reading, hai mũi tên B và C cách nhau đúng bằng C và D. Điều đó nói gì về các con số?

::: figure fig:lgs-reading {fig=f1-02-reading width=1}
Cây thước như ta gặp trên trục của một đồ thị, chỉ ghi các luỹ thừa của mười. Các vạch ngắn ở giữa là 2, 3, 4 và cứ thế đến 9.
:::

Trước hết hãy đọc chúng. Mũi tên A chỉ vào vạch ngắn thứ ba sau số 1. Vạch thứ nhất là 2, vạch thứ hai là 3, nên A là 4. Mũi tên B ở vạch 10. Mũi tên C ở sau số 100 một vạch ngắn, tức là 200, và D ở 4000. Từ B đến C con số tăng thêm 190, còn từ C đến D tăng thêm 3800. Hai *hiệu số* chẳng có gì chung, nhưng hai *thương số* thì bằng nhau: $200/10 = 20$ và $4000/200 = 20$.

::: pitfall pit:lgs-middle (Ở giữa 1 và 100 là số nào?)
Trên cây thước thường là 50,5. Trên cây thước này là 10, vì 10 gấp mười lần 1, và 100 gấp mười lần 10. Khi đọc một đồ thị có trục như vậy, trước hết hãy nhìn các số ghi bên cạnh. Nếu chúng là 1, 10, 100 thì một điểm nằm chính giữa hai số trên giấy *không* nằm chính giữa trong cốc.
:::

::: check chk:powers-and-decades
1. Hãy viết thành một luỹ thừa của mười: $10^4 \times 10^{-6}$, và $10^{-3}/10^{-5}$.
2. Một dung dịch \qty{1}{mol/L} được pha loãng còn một phần mười, tám lần liên tiếp. Nồng độ của nó là bao nhiêu? Trong một giọt 50 µL có bao nhiêu phân tử?
3. Số 2,5 nằm ở đâu trong bước? Chỉ dùng việc 2 nằm ở 0,30.
4. Trên một cây thước chia theo luỹ thừa của mười, vạch 1 và vạch 10 cách nhau 6,0 cm. Số 20 cách số 1 bao xa?
5. Một bạn nhìn @fig:lgs-reading và nói mũi tên A chỉ vào khoảng 6, vì nó nằm quá điểm giữa của 1 và 10 một chút. Bạn trả lời sao?
:::

Bây giờ bạn đã tìm được chỗ của một con số trên cây thước: 2 nằm ở 0,30, và 0,0038 nằm ở −2,42. Vậy mỗi số có một số thứ hai đi cùng với nó. Số thứ hai ấy nói cho bạn điều gì, và có thể dùng nó để tính gì?
