---
title: Một nhân chứng làm bằng những con số
source: content/A2-structure-determination-by-spectroscopy/13-wrong-verdicts/02-a-witness-made-of-numbers.md
source_hash: 16f2b30f
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, mọi nhân chứng đều là máy đo. Nhân chứng đã xoay chuyển vụ hexacyclinol lại là một phép tính. Ta hỏi cung một nhân chứng như thế bằng cách nào, và khi nào thì nó nói sai?

## Đòi một lời báo trước {#sec:wrg-forecast}

Đưa cho máy tính một cấu trúc, nó tính ra được các nguyên tử đứng ở đâu và các electron trải ra quanh chúng thế nào. Từ các electron, nó suy ra từ trường nhỏ ở mỗi hạt nhân carbon, và từ từ trường ấy suy ra độ chuyển dịch theo ppm. Nó làm việc đó như thế nào là chuyện của Tập Q2. Ở đây bạn chỉ cần hai điều. Máy tính cho một con số cho *từng* nguyên tử carbon, và con số nào cũng có sai số.

Sai số ấy lớn bao nhiêu? Bạn không thể biết điều đó từ chất chưa biết. Trước hết, Rychnovsky thử phương pháp của mình trên ba chất tự nhiên đã biết cấu trúc. Độ lệch trung bình của mỗi chất dưới 2 ppm, và không vạch nào lệch quá 5 ppm [@bachrachhexacyclinol2007]. Giờ thì ông đã có cây thước cho nhân chứng của mình, và chỉ đến lúc ấy ông mới đặt câu hỏi.

- Với cấu trúc cũ của hexacyclinol, độ lệch trung bình là 6,8 ppm, và năm vạch lệch hơn 10 ppm.
- Với cấu trúc mới, nó là 1,8 ppm, và độ lệch lớn nhất là 5,8 ppm [@bachrachhexacyclinol2007].

Nghi phạm thứ hai cư xử như ba chất đã biết. Nghi phạm thứ nhất thì không. Toàn bộ lập luận chỉ có vậy, và nó dựa vào phép thử đã làm *trước đó*.

::: figure fig:wrg-band {fig=a2-13-measured-against-computed width=1}
Mỗi nguyên tử carbon là một điểm: ngang là độ chuyển dịch đo được, dọc là độ chuyển dịch tính được. Một nhân chứng hoàn hảo đặt mọi điểm lên đường thẳng. Dải xám là sai số lớn nhất trong một phép thử với các chất đã biết. Hai điểm nào của nghi phạm B nằm ngoài dải? Mọi con số là tự đặt cho trang này.
:::

## Một con số cho cả danh sách {#sec:wrg-mean}

Khó mà so sánh hai danh sách 23 con số bằng mắt. Vì vậy ta gộp chúng thành một con số. Với mỗi nguyên tử carbon, lấy độ chuyển dịch tính được trừ đi độ chuyển dịch đo được, và gọi đó là độ lệch $d$. Rồi lấy trung bình của các *độ lớn*, bỏ dấu đi. Nếu không, một độ lệch $+8$ và một độ lệch $-8$ sẽ triệt tiêu nhau, và danh sách tệ nhất trông lại hoàn hảo. Với $N$ nguyên tử carbon, độ lệch trung bình là
$$ \bar d = \frac{|d_1| + |d_2| + \dots + |d_N|}{N} . $$ {#eq:wrg-mean}

::: example ex:wrg-two-lists (Hai nghi phạm, tám vạch carbon)
Các độ lệch theo ppm, tự đặt cho trang này:

| Nguyên tử carbon | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nghi phạm A | 1,2 | −0,8 | 2,1 | −1,5 | 0,4 | −2,3 | 1,0 | −0,6 |
| Nghi phạm B | 0,9 | −1,1 | 7,4 | −1,8 | 0,7 | −8,2 | 1,3 | −0,4 |

Các độ lớn cộng lại thành 9,9 với A và 21,8 với B. Chia cho tám, các độ lệch trung bình là 1,24 và 2,73 ppm.

Vậy A tốt hơn, nhưng 2,73 có phải là tệ không? Hãy nhìn từng vạch trước khi trả lời (@fig:wrg-sticks). Sáu vạch của B tốt ngang với các vạch của A. Hai vạch, 3 và 6, lệch hơn 7 ppm. Bỏ hai vạch này ra thì độ lệch trung bình của B là 1,03 ppm, *tốt hơn* con số 1,24 của A.
:::

::: figure fig:wrg-sticks {fig=a2-13-sticks-of-two-suspects width=1}
Tám độ lệch của mỗi nghi phạm, hướng lên là "quá cao" và hướng xuống là "quá thấp". Các nét đứt nằm ở 2 ppm, sai số từ các phép thử. Lấy một ngón tay che các cột của nguyên tử carbon 3 và 6, rồi nói xem nghi phạm nào trông tốt hơn. Tự đặt cho trang này.
:::

Đây là bài học của trang này. *Số trung bình che đi vạch tệ nhất của nó.* Sáu vạch tốt trả nợ thay cho hai vạch xấu, mà hai vạch xấu ấy mới là tin cần đọc: quanh các nguyên tử carbon 3 và 6, hình vẽ sai. Một cấu trúc sai hiếm khi sai ở mọi chỗ. Vì vậy hãy luôn in độ lệch lớn nhất bên cạnh số trung bình, như các bài viết về hexacyclinol đã làm.

::: figure fig:wrg-three-views {fig=a2-13-three-views-verdict width=1}
Ba cách nhìn một kết luận. Máy đo cho thấy gì: một danh sách vạch. Ta nghĩ có gì ở đó: hai nghi phạm có cùng các nguyên tử. Ta viết gì: một con số cho khoảng cách từ mỗi nghi phạm đến danh sách.
:::

Ở đây cần một lời cảnh báo. Danh sách không nói vạch nào thuộc về nguyên tử nào. Nếu không biết điều đó, bạn xếp cả hai danh sách theo độ lớn rồi ghép cặp theo thứ tự ấy. Cách này làm nghi phạm nào cũng trông tốt hơn một chút so với thực tế, kể cả những nghi phạm sai.

## Từ khoảng cách đến tỉ số khả năng {#sec:wrg-odds}

Có thể đổi các độ lệch thành một xác suất không? Có, nhưng phải kèm ba giả thiết. Hãy đọc chúng thật chậm, vì mục sau sẽ tấn công chúng.

::: theorem thm:wrg-odds (Tỉ số khả năng của hai nghi phạm) {lean="none: một mệnh đề về một mô hình của sai số, được suy ra trong chứng minh bên dưới"}
Một trong hai nghi phạm, A và B, là cấu trúc đúng, và trước khi đo thì cả hai có khả năng như nhau. Các độ lệch của nghi phạm đúng phân bố theo một đường cong hình chuông quanh số 0 với độ phân tán $\sigma$. Sai số của một vạch không nói gì về sai số của vạch khác. Khi ấy tỉ số khả năng của A so với B là
$$ \frac{P_\mathrm{A}}{P_\mathrm{B}} = \exp\left(\frac{S_\mathrm{B} - S_\mathrm{A}}{2\sigma^2}\right), $$ {#eq:wrg-odds}
trong đó $S$ là tổng các bình phương độ lệch của một nghi phạm.
:::

::: proof {of=thm:wrg-odds}
Trên đường cong hình chuông, một độ lệch $d$ có xác suất tỉ lệ với $\exp(-d^2/2\sigma^2)$. Các sai số không biết gì về nhau, nên các xác suất nhân với nhau, còn các số mũ thì cộng lại. Với cả danh sách, xác suất tỉ lệ với $\exp(-S/2\sigma^2)$. Chia xác suất của A cho xác suất của B, và mọi thứ giống nhau triệt tiêu. Phần còn lại là @eq:wrg-odds.
:::

::: example ex:wrg-odds (Một triệu chọi một)
Các bình phương độ lệch trong @ex:wrg-two-lists cộng lại thành $S_\mathrm{A} = 15{,}55$ và $S_\mathrm{B} = 129{,}60$. Lấy $\sigma = 2$ ppm. Khi ấy
$$ \frac{\qty{129.60}{} - \qty{15.55}{}}{2 \times 2^2} = \qty{14.26}{}, \qquad \mathrm{e}^{\qty{14.26}{}} \approx \qty{1.6}{} \text{ triệu}. $$
Tỉ số khả năng là 1,6 triệu chọi một, nghiêng về A. Tính theo phần trăm, A có 99,99994. Gần như tất cả đến từ hai vạch xấu, có bình phương là 54,8 và 67,2.
:::

Đây là ý đứng sau một công cụ mà các nhà hoá học dùng với cái tên DP4 [@smithgoodman2010]. Công cụ thật trước hết hiệu chỉnh danh sách tính được bằng một đường thẳng. Thay cho đường cong hình chuông, nó dùng một đường cong có hai đầu rộng hơn, để một vạch lệch xa có ít sức nặng hơn [@dealbuquerque2024]. Trong một phép thử với 69 chất, DP4 chọn đúng nghi phạm trong 75 % số trường hợp, và một phiên bản về sau có dùng cả các hằng số tương tác thì đúng 96 % [@dealbuquerque2024]. Hãy nhớ con số 75 % khi một màn hình cho bạn thấy 99,99994.

## Sai số rộng đến đâu? {#sec:wrg-wider}

$\sigma = 2$ ppm từ đâu mà có? Từ các phép thử với những phân tử *khác*. Nếu phân tử của bạn có một vòng bị căng, hoặc có một nguyên tử mà các phân tử thử không có, sai số có thể lớn hơn. Không ai nói được cho bạn là lớn hơn bao nhiêu. Vậy hãy thử xem.

::: example ex:wrg-wider-error (Vẫn các danh sách ấy, một người cẩn thận hơn)
Lấy $\sigma = 4$ ppm và không thay đổi gì khác:
$$ \frac{\qty{129.60}{} - \qty{15.55}{}}{2 \times 4^2} = \qty{3.56}{}, \qquad \mathrm{e}^{\qty{3.56}{}} \approx 35 . $$
Từ 1,6 triệu xuống 35! Nghi phạm A vẫn dẫn đầu, với 97 %. Nhưng ba phần trăm là một khả năng mà bạn gặp trong đời thường.
:::

Sai số đứng trong số mũ dưới dạng *bình phương*. Sai số gấp đôi làm số mũ nhỏ đi bốn lần, và tỉ số khả năng sụp xuống. Trong @fig:wrg-slider bạn có thể nhìn thấy điều đó.

::: figure fig:wrg-slider {fig=a2-13-error-slider width=1 interactive=odds-and-error}
Tỉ số khả năng của A so với B tụt xuống thế nào khi sai số tăng. Mỗi nấc lên trên thang là một lần nhân mười. Trang giấy cho thấy ba sai số. Trên màn hình, bạn tự kéo sai số. Tính bằng @eq:wrg-odds từ các danh sách tự đặt của @ex:wrg-two-lists.
:::

Vậy con số của một chương trình nói gì với bạn? *Thứ tự* của các nghi phạm ở đây là bền, vì A dẫn đầu ở mọi sai số. Khoảng dẫn trước thì không bền. Khi bạn in tỉ số khả năng, hãy in cả sai số bên cạnh.

::: figure fig:wrg-stand-out {fig=a2-13-check-stand-out width=1}
Ba nghi phạm P, Q và R, và độ lệch của chúng ở mười nguyên tử carbon. Bên cạnh mỗi nghi phạm là độ lệch trung bình. Tự đặt cho trang này.
:::

::: check chk:wrg-stand-out
Hãy nhìn @fig:wrg-stand-out. Phép thử với các chất đã biết cho trung bình 1,5 ppm, và 4 ppm cho vạch tệ nhất.

1. P và Q có cùng một độ lệch trung bình. Nghi phạm nào ở lại danh sách, và vì sao?
2. R quá cao ở cả mười nguyên tử, gần như cùng một lượng. Bạn sẽ kiểm tra điều gì trước khi gạch bỏ nó?
3. Với nghi phạm xấu, bạn sẽ nhìn nguyên tử carbon nào trước?
:::
