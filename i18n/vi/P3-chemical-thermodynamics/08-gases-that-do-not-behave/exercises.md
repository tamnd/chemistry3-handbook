---
title: Bài tập
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/exercises.md
source_hash: d4a23bac
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần đến hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Bút chì và máy tính bỏ túi là đủ cho tất cả. Không bài nào bảo bạn ép một chất khí. Các chiếc bình ở đây chỉ là phép tính trên giấy.

Các giá trị sau dùng cho cả trang. $R = 0{,}083145$ L bar/(mol K) = 8,3145 J/(mol K). $RT$ là 24,79 L bar/mol ở 298,15 K, 26,61 ở 320 K và 60,13 ở 723,15 K.

| Chất khí | $T_\mathrm{c}$, K | $p_\mathrm{c}$, bar | $\omega$ |
| --- | --- | --- | --- |
| Hydrogen | 33,1 | 13,0 | −0,219 |
| Nitơ | 126,2 | 34,0 | 0,037 |
| Methane | 190,6 | 46,0 | 0,011 |
| Carbon dioxide | 304,1 | 73,8 | 0,224 |
| Ammonia | 405,6 | 113,6 | 0,256 |
| Nước | 647,1 | 220,6 | 0,344 |

## Những bước đầu

::: exercise exr:fug-four-points {level=1 kind=context views=true}
Tìm từng trạng thái sau của carbon dioxide trên @fig:fug-map và nói xem trong ống có gì: khí, lỏng, cả hai, hay một chất lưu không có tên. Rồi vẽ bốn cái ống nhỏ, mỗi ống 12 chấm, để diễn tả điều đó.

1. 13,1 °C và 40 bar.
2. 13,1 °C và 48,6 bar, với 0,15 L cho một mol.
3. 21,5 °C và 100 bar.
4. 40 °C và 100 bar.
:::

::: exercise exr:fug-phi-from-b {level=1 kind=computation}
Ở 298 K, $B$ là −4,74 cm³/mol cho nitơ, +14,53 cho hydrogen và −258,5 cho ammonia. Tính $\phi$ và $f$ của:

1. nitơ ở 50 bar;
2. hydrogen ở 100 bar;
3. ammonia ở 5 bar.

Ở nhiệt độ này, ammonia sôi ở 10 bar. Vì sao bạn không nên dùng công thức ngắn ở áp suất cao hơn 5 bar nhiều?
:::

::: exercise exr:fug-reduced {level=1 kind=computation}
Một lò phản ứng ở 450 °C và 200 bar. Tìm $T/T_\mathrm{c}$ và $p/p_\mathrm{c}$ cho ammonia và cho nitơ. Đọc $\phi$ của ammonia trên @fig:fug-phi-map. Các thể tích đo được cho 0,944. Ở đây bản đồ có đủ tốt không, và vì sao nó lệch về phía này?
:::

## Hai ý

::: exercise exr:fug-three-eighths {level=2 kind=derivation}
Có người cho bạn $T_\mathrm{c}$ và $p_\mathrm{c}$ của một chất khí.

1. Hãy đảo ngược @eq:fug-critical và chứng tỏ rằng $b = RT_\mathrm{c}/(8p_\mathrm{c})$ và $a = 27R^2T_\mathrm{c}^2/(64p_\mathrm{c})$.
2. Đặt chúng vào @eq:gas-van-der-waals với $V_\mathrm{m} = 3bv$, và đi đến @eq:fug-reduced.
3. Tính $a$ và $b$ của methane.
:::

::: exercise exr:fug-steel-bottle {level=2 kind=computation}
Một phép tính trên giấy. Một chiếc bình 10,0 L chứa 1,000 kg methane ở 25 °C. Bạn được áp suất bao nhiêu theo khí lí tưởng, theo van der Waals ($a = 2{,}303$ L² bar/mol², $b = 0{,}04306$ L/mol) và theo Peng-Robinson ($a = 2{,}029$, $b = 0{,}02680$ ở nhiệt độ này)? Các bảng số ghi 128 bar. Các sai số tương đối lớn bao nhiêu?
:::

::: exercise exr:fug-b-from-slopes {level=2 kind=data}
@fig:fug-problem-z có $pV_\mathrm{m}/(RT)$ của nitơ đến 20 bar ở năm nhiệt độ.

1. Đọc mỗi đường tại 20 bar và tính $B$.
2. Vẽ $B$ theo nhiệt độ và tìm nhiệt độ Boyle.
3. Vì sao khi vẽ theo $1/T$ thì được một đường gần thẳng hơn? Hãy nhìn @eq:fug-b-waals.
:::

::: figure fig:fug-problem-z {fig=p3-08-problem-z-to-b width=0.9}
Cho @exr:fug-b-from-slopes. Nitơ ở áp suất thấp [@nistgas2026].
:::

::: exercise exr:fug-how-close {level=2 kind=estimation}
Ở 25 °C, các phân tử nitơ trung bình cách nhau bao xa, tại 1 bar và tại 100 bar? Thể tích mol ở 100 bar là 0,249 L/mol. Hãy cho mỗi phân tử một khối lập phương nhỏ của riêng nó và lấy cạnh của khối ấy. So với $\sigma = 0{,}37$ nm trong @fig:fug-pair. Ở 100 bar, @eq:fug-virial-p cho $pV_\mathrm{m}/(RT)$ bằng 0,981, còn các bảng số ghi 1,004. Công thức ngắn đã bỏ qua những cuộc gặp nào của các phân tử?
:::

::: exercise exr:fug-one-more-condition {level=2 kind=derivation}
Một phương trình trạng thái cho một áp suất ứng với mỗi thể tích. Chất lỏng và chất khí nằm cạnh nhau phải có cùng $T$ và cùng $p$.

1. Hãy đếm: ở một $T$ cho trước, có bao nhiêu ẩn số nếu bạn hỏi $V_\mathrm{l}$, $V_\mathrm{g}$ và $p_\mathrm{s}$? Phương trình trạng thái cho bạn bao nhiêu phương trình?
2. Còn thiếu phương trình nào, và nó đến từ đâu?
3. Ở mức 0,62 trong @fig:fug-equal-areas, cả hai đầu có cùng áp suất. Vì sao cái ống này không ở yên như thế?
:::

::: exercise exr:fug-two-paths {level=2 kind=computation}
*Hai con đường.* Tìm $\phi$ của carbon dioxide ở 320 K và 50 bar bằng hai cách rồi so sánh.

- *Đường A:* công thức ngắn với $B = -104{,}5$ cm³/mol.
- *Đường B:* diện tích. $pV_\mathrm{m}/(RT)$ là 0,9598 ở 10 bar; 0,9174 ở 20; 0,8723 ở 30; 0,8239 ở 40 và 0,7714 ở 50 bar. Hàm dưới dấu tích phân bắt đầu ở $B/(RT)$. Với mỗi dải, hãy lấy trung bình của hai đầu.

Bạn tin con đường nào, và con đường kia bỏ sót điều gì?
:::

::: exercise exr:fug-z-to-phi {level=2 kind=data views=true}
Một mol nitơ ở 723 K có các giá trị sau:

| $p$, bar | 50 | 100 | 150 | 200 | 250 | 300 | 350 | 400 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $pV_\mathrm{m}/(RT)$ | 1,0208 | 1,0423 | 1,0643 | 1,0868 | 1,1096 | 1,1328 | 1,1562 | 1,1799 |

1. Đổi bảng này thành đồ thị của hàm dưới dấu tích phân trong @eq:fug-phi, bắt đầu ở $B/(RT)$ với $B = 25{,}0$ cm³/mol.
2. Đổi đồ thị ấy thành một bảng các giá trị $\phi$ ở 100, 200, 300 và 400 bar.
3. Nói bằng một câu xem hình dạng của đồ thị cho biết gì về nitơ ở nhiệt độ này.
:::

## Ba sao

::: exercise exr:fug-five-percent {level=3 kind=computation}
Trong một lò phản ứng nghèo hơn, chất khí chỉ có 5,0 % ammonia ở 450 °C và 100 bar. Còn lại là một phần nitơ với ba phần hydrogen. Lấy các $B_{ij}$ của @ex:fug-mixture. Tính $\phi$ của ammonia. Rồi cho phần của ammonia tiến đến không. Những cặp nào còn lại, và ammonia có trở thành lí tưởng không?
:::

::: exercise exr:fug-name-the-gas {level=3 kind=data views=true}
@fig:fug-problem-gas có bản đồ của một chất khí không ghi tên.

1. Đọc $T_\mathrm{c}$ và $p_\mathrm{c}$. Đó là chất khí nào trong bảng ở đầu trang?
2. Đọc $V_\mathrm{c}$ và tính $pV_\mathrm{m}/(RT)$ tại điểm tới hạn. Bản đồ này được vẽ bằng một trong hai phương trình của chương. Phương trình nào?
3. Đổi đường 380 K thành lời, như câu chuyện về một cái ống bị ép, đi từ phải sang trái.
:::

::: figure fig:fug-problem-gas {fig=p3-08-problem-unknown-gas width=1}
Cho @exr:fug-name-the-gas. Các đường tính được của một chất khí, cùng với mái vòm.
:::

::: exercise exr:fug-judge-two-equations {level=3 kind=data}
*Phán xét.* Một người bạn có @fig:fug-problem-two. Bạn ấy nói: "Ở 0,10 L/mol, van der Waals cho 101,7 bar, còn đo được là 101,6. Peng-Robinson cho 103,7. Vậy phương trình cũ tốt hơn."

1. Các con số của bạn ấy có đúng không?
2. Đọc cả hai phương trình ở 0,08; 0,12; 0,15 và 0,20 L/mol và lập một bảng các sai số.
3. Viết cho bạn ấy một câu trả lời gồm ba câu. Khi nào thì một điểm đẹp chưa phải là bằng chứng?
:::

::: figure fig:fug-problem-two {fig=p3-08-problem-two-equations width=0.95}
Cho @exr:fug-judge-two-equations. Carbon dioxide ở 48,1 °C: các giá trị đo vẽ thành điểm [@nistgas2026] và hai phương trình.
:::

::: exercise exr:fug-lever-in-the-tube {level=3 kind=data}
Lấy bảng của Andrews trong @fig:fug-andrews-table.

1. Dùng các thể tích ở hai góc, 220,3 và 38,5, để tính xem ở mỗi số đọc nằm giữa chúng, bao nhiêu phần là chất lỏng.
2. *Ranh giới ở đâu?* Hãy vẽ nó quanh carbon dioxide. Trên cả đoạn nằm ngang, áp kế chỉ khoảng 48,6 bar, và thể tích mol giảm từ 0,293 xuống 0,0526 L. Bao nhiêu công đi qua ranh giới, và theo chiều nào?
3. Nhiệt cũng đi qua. Ở gần 13 °C, áp suất sôi tăng 1,18 bar cho mỗi kelvin. Tìm nhiệt bằng phương trình Clapeyron, mà Chương 9 sẽ dẫn ra, $\mathrm{d}p/\mathrm{d}T = \Delta H/(T\,\Delta V)$. Nó đi theo chiều nào, và trong bộ dụng cụ của ông, cái gì mang nó đi?
4. $U$ của một mol thay đổi bao nhiêu?
:::

::: exercise exr:fug-coffee {level=3 kind=context}
Một số nhà máy lấy caffeine ra khỏi cà phê bằng carbon dioxide ở trên điểm tới hạn của nó [@herzyk2024]. Trong cà phê không còn sót lại dung môi hữu cơ nào, và cà phê giữ được hương thơm, nhưng nhà máy thì tốn kém [@bawornruttanaboonya2025]. Ở 47 °C, carbon dioxide có các khối lượng riêng sau:

| $p$, bar | 10 | 50 | 60 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| khối lượng riêng, g/L | 17 | 107 | 139 | 232 | 314 | 448 |

1. Ở 100 bar, chất khí đặc gấp bao nhiêu lần ở 10 bar? Một khí lí tưởng thì thế nào?
2. Một chất lưu đặc hoà tan được nhiều, chất lưu loãng thì hoà tan được ít. Nhà máy có thể lấy lại caffeine bằng cách nào mà không phải đun cho thứ gì bay hơi? Hãy dùng bảng.
3. Carbon dioxide lỏng cũng đặc. Hãy nêu một điều dễ làm hơn ở trên nhiệt độ tới hạn. Hãy nghĩ đến một mặt phân cách.
4. Điều gì làm nhà máy tốn kém? Hãy nêu hai lí do mà bạn rút ra được từ chương này.
:::
