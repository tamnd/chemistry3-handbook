---
title: Hai mươi chín mẫu của năm 1913
source: content/P2-general-chemistry-reactions-and-energy/07-the-way-over-the-hill/10-twenty-nine-samples.md
source_hash: 5222ceae
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng số dưới đây, một máy tính cầm tay và giấy kẻ ô, hoặc một bảng tính. Một chương trình đã đọc các con số từ bài báo, nên không ai gõ chúng bằng tay.

## Câu hỏi

Leonor Michaelis và Maud Menten theo dõi năm dung dịch đường mía có cùng lượng invertase ở 25 °C (@sec:cat-five-runs). Từ những dãy số như thế, người ta rút ra hai con số của một enzyme, $r_\mathrm{max}$ và $K_\mathrm{M}$. @sec:enzymes đã dùng các con số của hai tác giả. Bây giờ bạn tự tìm lấy chúng, theo hai cách. Hai cách khớp với nhau đến đâu, và bạn có thể chắc chắn đến đâu?

::: lab lab:cat-invertase (Invertase của năm 1913) {kind=data data=michaelis-menten-1913}

**Năm lần đo.** Mỗi mục có thời gian tính bằng phút, rồi đến phần đường đã tách [@johnson2011, Table 1].

| Đường lúc đầu $a$, mmol/L | Thời gian, phút: phần đã tách |
| ----------- | ------------------------------------------------------------ |
| 20,8 | 17: 0,331; 27: 0,452; 38: 0,611; 62: 0,736; 95: 0,860 |
| 41,6 | 10,25: 0,1147; 30,75: 0,3722; 61,75: 0,615; 90,75: 0,747; 112,7: 0,850; 132,7: 0,925; 154,7: 0,940 |
| 83 | 49,5: 0,352; 90: 0,575; 125: 0,690; 151: 0,766; 208: 0,900 |
| 166,7 | 8: 0,0350; 16: 0,0636; 28: 0,1080; 52: 0,1980; 82: 0,3000; 103: 0,3780 |
| 333 | 7: 0,0164; 14: 0,0316; 26: 0,0528; 49: 0,0923; 75: 0,1404; 117: 0,2137 |

**Việc của bạn, cách thứ nhất: các lúc đầu.**

1. **Lượng đường đã tách.** Nhân mỗi phần với $a$. Đó là $p$, tính bằng mmol/L. Rồi chia cho thời gian. $p/t$ là tốc độ trung bình từ lúc đầu đến mẫu ấy.
2. **Tốc độ lúc đầu.** Với mỗi lần đo, hãy vẽ $p/t$ theo $t$ và kẻ một đường thẳng. Bỏ các mẫu có hơn 80 phần trăm đã tách. Đọc đường thẳng ở $t = 0$: tốc độ trung bình trong một khoảng thời gian bằng không chính là tốc độ lúc đầu, $r_0$.
3. **Một đường thẳng cho định luật.** Vẽ $a/r_0$ theo $a$ cho năm lần đo. Theo @eq:cat-lab-line, độ dốc là $1/r_\mathrm{max}$, và đường thẳng cắt trục ở $K_\mathrm{M}/r_\mathrm{max}$. Cho biết cả hai con số cùng với sai số chuẩn của chúng.

**Việc của bạn, cách thứ hai: tất cả các mẫu.**

4. **Mỗi mẫu một hằng số.** Tính hằng số $C$ của @eq:cat-lab-constant cho từng mẫu trong 29 mẫu, với $K_\mathrm{M}$ = 16,7 mmol/L và $q$ = 0,0280 L/mmol. Cho biết giá trị trung bình và độ lệch chuẩn. Nếu định luật đúng thì $C = r_\mathrm{max}/K_\mathrm{M}$. $r_\mathrm{max}$ là bao nhiêu?
5. **Lối vào có thông không?** Làm lại bước 4 với $q = 0$, như thể các sản phẩm không bao giờ chui vào túi. Hãy nhìn mỗi lần đo từ mẫu đầu đến mẫu cuối. Bạn thấy gì?
6. **Một chỗ nhầm.** Bảng của bài báo còn một mẫu nữa cho dung dịch loãng nhất: 1372 phút, 0,990 đã tách, và hằng số 0,058 mỗi phút. Hãy tự tính nó. Đã nhầm ở đâu?

:::

## Hai công thức bạn cần

Nghịch đảo hai vế của @eq:cat-saturation rồi nhân với lượng đường lúc đầu, $a$:

$$ \frac{a}{r_0} = \frac{K_\mathrm{M}}{r_\mathrm{max}} + \frac{1}{r_\mathrm{max}}\,a. $$ {#eq:cat-lab-line}

Công thức thứ hai đúng cho cả một lần đo. Glucose và fructose cũng chui vào túi, và khi chúng còn ngồi đó thì đường mía không vào được. Hai tác giả đã đo xem điều này ảnh hưởng đến mức nào: $q$ = 1/(58,8 mmol/L) + 1/(91 mmol/L) = 0,0280 L/mmol. Với số này, mỗi bước nhỏ của lần đo đều theo định luật, và tổng của mọi bước cho

$$ C = \frac{1}{t}\left[\left(\frac{1}{K_\mathrm{M}} - q\right)p + (1 + q\,a)\,\ln\frac{a}{a-p}\right]. $$ {#eq:cat-lab-constant}

Hãy nhìn hai đầu của nó. Khi ít đường, $p$ và $q\,a$ đều nhỏ, chỉ còn lại logarit nhân với 1, và $C\,t = \ln\frac{a}{a-p}$ là định luật bậc một ở Chương 6. Khi nhiều đường và ít sản phẩm thì số hạng thứ nhất thắng, và $p$ tăng đều theo thời gian.

## So sánh

Hãy tự làm phần của bạn trước. Các con số dưới đây đến từ một chương trình của chúng tôi, làm đúng những bước ấy.

::: figure fig:cat-lab-starts {fig=p2-07-lab-starts width=1}
Cách thứ nhất. (a) Tốc độ trung bình cho đến mỗi mẫu. Các đường thẳng cắt trục ở tốc độ lúc đầu. Các con số là mmol/L đường. (b) Đường thẳng của định luật, và phía dưới là khoảng cách từ mỗi điểm đến đường thẳng.
:::

- **Các lúc đầu.** Các tốc độ là 0,45; 0,52; 0,68; 0,69 và 0,75 mmol/(L min), với sai số chuẩn từ 0,01 đến 0,04 (@fig:cat-lab-starts). Ở đây đường thẳng chỉ là một cách tạm: với 333 mmol/L, tốc độ giảm nhanh trong nửa giờ đầu rồi sau đó hầu như không giảm nữa.
- **Đường thẳng.** Nó cho $r_\mathrm{max}$ = 0,79 ± 0,01 mmol/(L min) và $K_\mathrm{M}$ = 18 ± 3 mmol/L. Hai tác giả có 0,76 và 16,7. Giá trị của $K_\mathrm{M}$ khớp tốt. Giá trị của $r_\mathrm{max}$ cao hơn hai lần sai số chuẩn của ta.
- **Tất cả các mẫu.** Giá trị trung bình của $C$ là 0,0455 mỗi phút, và một mẫu lệch khỏi đó chừng 0,0034. Vậy $r_\mathrm{max}$ = 16,7 × 0,0455 = 0,76 mmol/(L min).
- **Lối vào không thông.** Với $q = 0$, hằng số không còn là hằng số. Nó giảm từ 0,048 xuống 0,032 trong dung dịch loãng nhất, và từ 0,044 xuống 0,033 với 83 mmol/L (@fig:cat-lab-constant). Càng nhiều sản phẩm thì phản ứng càng tụt lại phía sau. Khi có tính các sản phẩm, lần đo với 83 mmol/L giữ được giữa 0,045 và 0,049.
- **Chỗ nhầm.** Giá trị của ta là 0,0058 mỗi phút. Số in trong bảng lớn gấp mười, tức là một số không đã rơi mất. Mà ngay cả giá trị đúng cũng còn thấp quá nhiều. Sau 23 giờ, đường gần như đã hết, và một sai số nhỏ ở phần trăm cuối cùng làm logarit lệch đi xa. Hai tác giả đã đặt mẫu này trong ngoặc.

::: figure fig:cat-lab-constant {fig=p2-07-lab-constant width=1}
Cách thứ hai. Hằng số từ mỗi mẫu, theo phần đường đã tách. (a) Như thể các sản phẩm không chắn lối: nó giảm khi càng nhiều đường đã tách. (b) Có tính các sản phẩm. Dải màu rộng một độ lệch chuẩn về mỗi phía của giá trị trung bình.
:::

**Độ không đảm bảo nào là trung thực?** Trong @fig:cat-invertase-rate, ta đọc cũng những lúc đầu ấy theo một cách khác, là độ dốc của một parabol đi qua $p$. Đem năm tốc độ đó vào bước 3, bạn được $K_\mathrm{M}$ = 7 ± 3 mmol/L. Chưa bằng một nửa của 18, mà vẫn từ những mẫu ấy và định luật ấy! Chúng tôi đã thử cả hai cách trên những mẫu tính ra từ định luật, không có phân tán, và ở đó cả hai đều cho kết quả đúng, giữa 17 và 18. Vậy không cách nào sai. Nhưng một mẫu thật thì lệch đi một chút, và hai cách dựa nhiều vào những mẫu khác nhau: $p/t$ dựa vào các mẫu lấy sớm, parabol dựa vào các mẫu lấy muộn. Dấu ± của một phép khớp không biết rằng bạn đã có thể làm cách khác. Một bản báo cáo công bằng sẽ viết: $K_\mathrm{M}$ nằm giữa 7 và 18 mmol/L nếu chỉ lấy các lúc đầu, còn toàn bộ các lần đo thì cho 16,7.

Điều này cũng trả lời một câu hỏi của @sec:enzymes, ít nhất là một phần. Các độ lệch trong @fig:cat-invertase-rate có một quy luật, và ở phía nhiều đường, phần lớn quy luật ấy đến từ cách ta đọc lúc đầu.

## Thay đổi một điều

- Bỏ lần đo với 333 mmol/L ra khỏi bước 3. $K_\mathrm{M}$ và sai số của nó thay đổi bao nhiêu?
- Trong bước 4, hãy lấy $K_\mathrm{M}$ = 10 mmol/L. Hằng số có còn khớp giữa các lần đo không?
- Lần đo nào cho bạn biết nhiều nhất về $r_\mathrm{max}$, và lần đo nào cho biết nhiều nhất về $K_\mathrm{M}$? Hãy đổi tốc độ của một lần đo đi 5 phần trăm rồi xem.
