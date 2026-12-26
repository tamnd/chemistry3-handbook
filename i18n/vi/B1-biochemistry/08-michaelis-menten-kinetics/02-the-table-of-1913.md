---
title: Bảng số của năm 1913
source: content/B1-biochemistry/08-michaelis-menten-kinetics/02-the-table-of-1913.md
source_hash: ff8a698a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy lấy bảng số và rút hai con số ra khỏi nó. Ta làm việc này hai lần. Cách thứ nhất nhanh và hơi thô, cách thứ hai dùng đến từng mẫu một. Dọc đường, bạn sẽ thấy dữ liệu bảo cho ta biết rằng định luật còn thiếu một điều gì đó.

*Bạn muốn tự mình tìm hai con số?* Vậy hãy dừng ở đây và sang @lab:mmk-invertase-1913 trước. Mục này nói luôn đáp án.

## Độ dốc lúc đầu {#sec:mmk-slope-start}

Định luật nói về tốc độ ở một lượng cơ chất đã biết. Trong một lần đo, cơ chất cứ ít dần đi. Chỉ lúc đầu bạn mới biết trong ống có gì, đó là thứ bạn đã cho vào. Vì vậy bạn cần độ dốc của mỗi lần đo *ở thời điểm không* (@fig:mmk-start).

::: figure fig:mmk-start {fig=b1-08-start-of-a-run width=0.97}
Lần đo với 41,6 mmol/L. Đường thẳng qua điểm không và mẫu thứ nhất dốc hơn nét đứt đi đến mẫu ở phút 91. Mẫu thứ hai nằm hơi cao hơn đường thứ nhất, vì mẫu nào cũng lệch đi một chút. Độ dốc ở điểm không phải lớn hơn cả hai đường ấy.
:::

Có một chỗ khó. Không ai lấy được mẫu ở thời điểm không. Mẫu đầu tiên của lần đo này đến sau mười phút, và ở lần đo với 83 mmol/L thì đến sau gần năm mươi phút. Bạn phải lần ngược về không bằng một cái thước kẻ, hoặc bằng một quy tắc tính, và mỗi người làm việc này một cách.

Trong @lab:cat-invertase, bạn đã làm thế này: với mỗi mẫu, chia lượng sản phẩm cho thời gian, vẽ tốc độ trung bình ấy theo thời gian, rồi lần ngược về không. Cách ấy cho năm tốc độ lúc đầu:

| Sucrose lúc đầu, mmol/L | 20,8 | 41,6 | 83 | 166,7 | 333 |
| ------------------------- | --- | --- | --- | --- | --- |
| Tốc độ lúc đầu, mmol/(L min) | 0,45 | 0,52 | 0,68 | 0,69 | 0,75 |

Trước khi tính bất cứ điều gì, hãy đoán. Vẽ tay một đường cong qua năm điểm (@fig:mmk-first-guess). Nó sẽ nằm ngang ở đâu? Khoảng 0,8. Một nửa của số ấy là 0,4, và ở đó đường cong nằm bên trái điểm đầu tiên, vào quãng 15 đến 20 mmol/L. Vậy là sau nửa phút bạn đã có cả hai con số, và từ giờ không máy nào nói nhảm với bạn được nữa.

::: figure fig:mmk-first-guess {fig=b1-08-first-guess width=0.97}
Năm tốc độ lúc đầu và một đường cong vẽ tay. Hãy đoán đoạn nằm ngang trước, xuống một nửa chiều cao ấy, rồi đọc lượng cơ chất ở đó.
:::

Một phép khớp theo bình phương tối thiểu cho năm điểm ấy $K_\mathrm{M}$ = 16,7 mmol/L và $r_\mathrm{max}$ = 0,78 mmol/(L min). Nghe rất ổn, và đó còn đúng là $K_\mathrm{M}$ của hai tác giả. Nhưng hãy dời điểm đầu tiên lên hoặc xuống chỉ 0,04 thôi, một thay đổi mà mắt không ai nhận ra. $K_\mathrm{M}$ khi ấy đi đến 13,9 hoặc 19,6. Cả năm điểm đều nằm *trên* $K_\mathrm{M}$, nên gần như mọi điều về phần dưới của đường cong đều phải do điểm đầu tiên nói.

## Một đường thẳng trông đẹp hơn sự thật {#sec:mmk-straight-line}

Suốt nhiều năm, người ta biến đường cong thành một đường thẳng trước đã. Hãy nghịch đảo hai vế của @eq:mmk-law:
$$ \frac{1}{r} = \frac{1}{r_\mathrm{max}} + \frac{K_\mathrm{M}}{r_\mathrm{max}}\cdot\frac{1}{[\mathrm{S}]}. $$ {#eq:mmk-reciprocal}
Vẽ $1/r$ theo $1/[\mathrm{S}]$ thì định luật là một đường thẳng. Đó là một hình vẽ tốt, vì mắt thấy ngay các điểm có thẳng hàng hay không. Còn làm dụng cụ đo thì nó tệ (@fig:mmk-line-plot).

::: figure fig:mmk-line-plot {fig=b1-08-straight-line-plot width=0.97}
Cùng năm điểm ấy, mỗi điểm có thể sai 0,04 về phía trên và phía dưới. *Bên trái:* đường cong. *Bên phải:* nghịch đảo của tốc độ theo nghịch đảo của cơ chất. Cùng một mức sai đã thành năm vạch dài ngắn khác nhau, và vạch dài nhất nằm tít ngoài xa, chỗ nó xoay được cả đường thẳng.
:::

Ở đó xảy ra chuyện gì? Nghịch đảo của một số nhỏ là một số lớn. Tốc độ nhỏ nhất, thứ mà bạn biết kém nhất tính theo phần trăm, lại thành điểm nằm ngoài cùng. Với tốc độ đầu tiên là 0,49, phép khớp đường cong cho $K_\mathrm{M}$ là 13,9, còn đường thẳng cho 12,0. *Một đường thẳng không làm cho dữ liệu tốt hơn.* Thích thì bạn cứ nhìn nó, nhưng hãy khớp đường cong (@sec:hel-three-ways-to-read có một phép thử lớn hơn về chuyện này).

## Dùng đến từng mẫu {#sec:mmk-every-sample}

Ta đã dùng năm độ dốc. Trong bảng có 31 mẫu, và mẫu nào cũng biết ít nhiều về hai con số. Làm sao dùng một mẫu lấy muộn, khi một phần lớn đường đã hết?

Định luật đúng ở mọi thời điểm, với lượng cơ chất của *chính thời điểm ấy*. Gọi $P$ là lượng sản phẩm đã sinh ra. Khi đó cơ chất còn lại là $[\mathrm{S}]_0 - P$, và tốc độ là độ tăng của $P$. Cộng mọi bước nhỏ từ không đến $t$, bạn được một công thức cho cả lần đo. Nếu quên đi những gì các sản phẩm có thể gây ra, công thức ấy là
$$ r_\mathrm{max}\,t = P + K_\mathrm{M}\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]_0 - P}. $$ {#eq:mmk-integrated-simple}

Cả hai nửa bạn đều quen. Nếu lúc nào mọi túi cũng đầy, $P$ sẽ là $r_\mathrm{max}t$, một đường thẳng. Nếu gần như túi nào cũng trống, bạn sẽ có logarit của một phản ứng bậc một. Một lần đo có cả hai thứ, lúc đầu nhiều thứ này, về sau nhiều thứ kia.

::: example ex:mmk-no-products (Định luật đơn giản, và những gì còn lại)
Hãy để máy tính chọn $K_\mathrm{M}$ và $r_\mathrm{max}$ sao cho @eq:mmk-integrated-simple lệch khỏi các mẫu ít nhất. Ta dùng 29 mẫu. Còn hai mẫu nữa được lấy sau 23 giờ, khi đường gần như đã hết, và chúng cho biết rất ít về tốc độ.

*Kết quả.* $K_\mathrm{M}$ = 19,6 ± 2,4 mmol/L và $r_\mathrm{max}$ = 0,684 ± 0,036 mmol/(L min). Một mẫu bình thường lệch 0,034, tính theo phần của toàn bộ đường trong lần đo ấy.

*Kiểm tra.* Hai con số có cỡ của phỏng đoán lúc nãy. Nhưng trước khi tin, hãy nhìn vào chính các độ lệch.
:::

::: figure fig:mmk-bend-early {fig=b1-08-runs-bend-early width=0.97}
Độ lệch của định luật đơn giản, số đo trừ số tính. Trong một phép khớp tốt, các điểm sẽ nhảy lên nhảy xuống. Ở ba lần đo loãng, chúng bắt đầu trên không và kết thúc dưới không.
:::

@fig:mmk-bend-early cho thấy các độ lệch. Nếu chỉ có sự ngẫu nhiên, cộng và trừ sẽ nối nhau chẳng theo trật tự nào. Ở đây thì có trật tự. Các lần đo loãng bắt đầu bằng dấu cộng và kết thúc bằng dấu trừ: enzyme *lúc đầu nhanh hơn số tính, về sau chậm hơn*. Có cái gì đó làm nó chậm lại trong lúc đo, mà việc cơ chất giảm thì ta đã tính rồi. Trong ống còn thứ gì thay đổi nữa?

## Các sản phẩm quay lại {#sec:mmk-products}

Trong ống, sản phẩm dồn lại ngày một nhiều. Sucrose được làm từ một glucose và một fructose. Vậy mỗi thứ có hình của một nửa cơ chất, và mỗi thứ vừa với một phần của cái túi. Khi một trong hai còn ngồi đó thì không sucrose nào vào được (@fig:mmk-in-the-pocket). Lúc đầu chưa có thứ nào. Cuối cùng thì chẳng còn gì khác.

::: figure fig:mmk-in-the-pocket {fig=b1-08-products-in-the-pocket width=0.97}
Mười hai cái túi, lúc sớm và lúc muộn trong cùng một lần đo (tính cho 83 mmol/L; các vị trí là ngẫu nhiên). Về sau có ít sucrose hơn, và glucose cùng fructose chiếm một số túi trong chốc lát.
:::

Michaelis và Menten đo cả chuyện này. Họ cho glucose hoặc fructose vào ống ngay từ đầu và xem phản ứng chậm đi bao nhiêu. Hai sản phẩm chiếm chỗ với các hằng số 91 và 58,8 mmol/L [@johnson2011]. Ở đây số lớn nghĩa là khách ngồi không chặt: cần khoảng chừng ấy để lấp một nửa số túi mà nếu không có nó thì sẽ trống. Và vì hai thứ luôn ra với lượng $P$ bằng nhau, một con số là đủ cho cả hai:
$$ a = \frac{1}{\qty{58.8}{mmol/L}} + \frac{1}{\qty{91}{mmol/L}} = \qty{0.0280}{L/mmol}. $$

::: derivation der:mmk-with-products (Định luật có phanh)
Bây giờ một cái túi hoặc trống, hoặc chứa S, hoặc bị một sản phẩm chiếm. Gọi phần trống là $e$. Phần chứa S là $e[\mathrm{S}]/K_\mathrm{M}$, như trước. Phần chứa một sản phẩm là $e\,a[\mathrm{P}]$. Ba phần cộng lại bằng một:
$$ e\left(1 + \frac{[\mathrm{S}]}{K_\mathrm{M}} + a[\mathrm{P}]\right) = 1. $$
Tốc độ là $r_\mathrm{max}$ nhân với phần chứa S. Nhân cả tử lẫn mẫu với $K_\mathrm{M}$:
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{[\mathrm{S}] + K_\mathrm{M}\,(1 + a[\mathrm{P}])}. $$ {#eq:mmk-with-products}
:::

Hãy đọc nó: tốc độ cao nhất vẫn thế, còn $K_\mathrm{M}$ *có vẻ* lớn hơn, theo hệ số $1 + a[\mathrm{P}]$. Với 36 mmol/L mỗi sản phẩm, hệ số ấy là hai. Cơ chất nhiều như nước lũ thì đẩy được các sản phẩm sang bên, vì hai bên tranh nhau cùng một chỗ. Chương 9 của tập này nói về những vị khách kiểu ấy.

::: figure fig:mmk-brake {fig=b1-08-slide-the-products width=0.97 interactive=slide-the-products}
Hai lần đo khi có và khi không có cái phanh của sản phẩm, tính với cùng hai con số. Trong dung dịch loãng cũng như trong dung dịch đặc hơn, cái phanh lộ ra muộn. Hãy bật rồi tắt nó và nhìn mười phút đầu, ở đó gần như chẳng có gì xảy ra.
:::

::: derivation der:mmk-integrated (Công thức cho cả một lần đo)
Đặt $[\mathrm{S}] = [\mathrm{S}]_0 - P$ vào @eq:mmk-with-products rồi nghịch đảo. Thời gian cho một bước nhỏ $\mathrm{d}P$ là
$$ r_\mathrm{max}\,\mathrm{d}t = \left(1 + K_\mathrm{M}\,\frac{1 + aP}{[\mathrm{S}]_0 - P}\right)\mathrm{d}P. $$
Tách phân số ra. Vì $1 + aP = (1 + a[\mathrm{S}]_0) - a([\mathrm{S}]_0 - P)$, nó bằng
$$ \frac{1 + aP}{[\mathrm{S}]_0 - P} = \frac{1 + a[\mathrm{S}]_0}{[\mathrm{S}]_0 - P} - a . $$
Bây giờ mỗi phần đều cộng được từ không đến $P$:
$$ r_\mathrm{max}\,t = P\,(1 - K_\mathrm{M}a) + K_\mathrm{M}\,(1 + a[\mathrm{S}]_0)\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]_0 - P}. $$ {#eq:mmk-integrated}
Với $a = 0$, đây lại là @eq:mmk-integrated-simple, và phải như thế mới đúng.
:::

::: lean der:mmk-integrated
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng mỗi lần đo bắt đầu không có sản phẩm và đi theo @eq:mmk-with-products đều tuân theo công thức này, chừng nào còn cơ chất. Ở mỗi thời điểm chỉ có một lượng sản phẩm khớp với công thức. Nó cũng kiểm tra ba phần trong @der:mmk-with-products. Việc sản phẩm ngồi vào cùng một túi, và việc $a$ và $K_\mathrm{M}$ giữ nguyên trong lúc đo, thì đưa vào làm giả thiết.
:::

::: example ex:mmk-one-row (Tính tay cho một mẫu)
Trong lần đo với 83 mmol/L, phần 0,575 đã phản ứng sau 90 phút. Nếu $K_\mathrm{M}$ là 16,4 mmol/L thì riêng mẫu này cho $r_\mathrm{max}$ bằng bao nhiêu?

*Lời giải.* Sản phẩm là $P = 0{,}575 \times 83 = 47{,}7$ mmol/L. Phần thứ nhất của @eq:mmk-integrated là $47{,}7 \times (1 - 16{,}4 \times 0{,}0280) = 25{,}8$ mmol/L. Phần thứ hai là $16{,}4 \times (1 + 0{,}0280 \times 83) \times \ln(1/0{,}425) = 16{,}4 \times 3{,}32 \times 0{,}856 = 46{,}6$ mmol/L. Vậy
$$ r_\mathrm{max} = \frac{\qty{25.8}{} + \qty{46.6}{}}{90} = \qty{0.80}{mmol/(L min)}. $$

*Kiểm tra.* Tốc độ trung bình của 90 phút đầu là $47{,}7/90 = 0{,}53$ mmol/(L min). Tốc độ cao nhất phải lớn hơn số ấy, và đúng là lớn hơn.
:::

## Năm lần đo bỏ phiếu {#sec:mmk-five-vote}

Bây giờ, nếu giả định một $K_\mathrm{M}$, bạn đổi được mỗi mẫu thành một giá trị của $r_\mathrm{max}$. Cả năm ống đều nhận cùng một lượng enzyme, nên $r_\mathrm{max}$ phải *như nhau trong cả năm ống*. Đó là một phép thử. Hãy thử năm giá trị của $K_\mathrm{M}$ và lấy $r_\mathrm{max}$ trung bình của mỗi lần đo:

| $K_\mathrm{M}$ giả định, mmol/L | lần đo 20,8 | lần đo 41,6 | lần đo 83 | lần đo 166,7 | lần đo 333 |
| --------------- | --- | --- | --- | --- | --- |
| 5 | 0,44 | 0,49 | 0,57 | 0,68 | 0,69 |
| 10 | 0,58 | 0,61 | 0,66 | 0,71 | 0,71 |
| 16,4 | 0,75 | 0,77 | 0,78 | 0,75 | 0,73 |
| 20 | 0,85 | 0,86 | 0,85 | 0,77 | 0,74 |
| 30 | 1,12 | 1,10 | 1,04 | 0,84 | 0,77 |

Table: Trung bình của tốc độ cao nhất từ mỗi lần đo, tính bằng mmol/(L min), có kể các sản phẩm trong túi.

Với 5, các lần đo loãng nói rằng enzyme chậm, còn các lần đo đặc nói rằng nó nhanh. Với 30 thì ngược lại. Chỉ gần 16 cả năm mới đồng ý với nhau. Hãy nhìn dọc cột cuối nữa. Lần đo với 333 hầu như chẳng quan tâm bạn lấy $K_\mathrm{M}$ nào: đằng nào thì túi của nó cũng đầy. Nó cho bạn biết $r_\mathrm{max}$. Rồi hai lần đo loãng cho bạn biết $K_\mathrm{M}$.

::: example ex:mmk-fit-1913 (Cả hai con số từ 29 mẫu)
Bình phương tối thiểu làm đúng việc ấy, với mọi mẫu cùng một lúc. Có kể các sản phẩm trong túi, kết quả là
$$ K_\mathrm{M} = \qty{16.4}{} \pm \qty{1.2}{mmol/L}, \qquad r_\mathrm{max} = \qty{0.764}{} \pm \qty{0.028}{mmol/(L min)}. $$

*Kiểm tra.* Bây giờ một mẫu bình thường lệch 0,019. Khi không kể các sản phẩm, con số ấy là 0,034. Phép khớp không được thêm con số nào, vì $a$ đã được đo trong những ống khác. Michaelis và Menten tìm ra 16,7 mmol/L bằng bút chì, thước kẻ và bảng tra [@johnson2011].
:::

::: figure fig:mmk-fit {fig=b1-08-fit-with-products width=0.97}
Toàn bộ 29 mẫu và năm lần đo tính ra, với hai con số chung cho tất cả. *Phía dưới:* những gì còn lại. Các độ lệch chỉ còn lớn bằng một nửa lúc trước.
:::

Bây giờ mọi thứ đã được giải thích chưa? Hãy nhìn phần dưới của @fig:mmk-fit thêm lần nữa. Lần đo với 333 mmol/L đến cuối vẫn tụt lại, chừng 0,025. Hai tác giả thấy rằng trên khoảng 0,4 mol/L đường, tốc độ lại đi *xuống* [@johnson2011]. Vậy có thể lần đo đặc nhất đã cảm thấy một điều mà định luật của ta không có. Ta để ngỏ chuyện này. Một phép khớp trung thực có chỗ nó không khớp, và trang giấy nên nói rõ chỗ ấy ở đâu.

## Hai con số chắc đến đâu? {#sec:mmk-how-sure}

Sau mỗi con số có một dấu "±". Đó là một sai số chuẩn: cỡ của sự thay đổi mà độ phân tán của các mẫu có thể ngẫu nhiên gây ra. Nó từ đâu đến? Hãy dời hai con trượt của @fig:mmk-slide-fit và theo dõi tổng các bình phương.

::: figure fig:mmk-slide-fit {fig=b1-08-slide-the-fit width=0.97 interactive=slide-the-fit}
Các lần đo với ba cặp số. *Bên trái:* $K_\mathrm{M}$ quá nhỏ. *Ở giữa:* cặp tốt nhất. *Bên phải:* $K_\mathrm{M}$ quá lớn, với $r_\mathrm{max}$ hợp với nó nhất. Dưới mỗi hình là tổng bình phương của các độ lệch.
:::

Bạn sẽ gặp một điều bất ngờ. Cho $K_\mathrm{M}$ hơi lớn quá thì khớp kém đi. Bây giờ cho cả $r_\mathrm{max}$ lớn lên, và phần lớn chỗ hỏng được chữa lại. Với 16,4 và 0,764, tổng là 0,0094. Với $K_\mathrm{M}$ = 20, nó lên đến 0,030 nếu bạn để nguyên $r_\mathrm{max}$, và chỉ lên đến 0,012 nếu bạn nâng $r_\mathrm{max}$ lên 0,84. *Hai con số có thể cùng nhau nói dối.* Trên bản đồ của tổng ấy, đây là một thung lũng dài và hẹp (@fig:mmk-valley).

::: figure fig:mmk-valley {fig=b1-08-valley-of-the-fit width=0.97}
Tổng các bình phương vẽ thành bản đồ, tính cho 29 mẫu. Dấu chấm là cặp tốt nhất. Vòng trong là những cặp cách nó khoảng một sai số chuẩn, và nó dài mà mảnh. Nét đứt là mọi cặp có cùng tỉ số $r_\mathrm{max}/K_\mathrm{M}$.
:::

Thung lũng nghiêng cùng phía với nét đứt, nhưng thoải hơn. Trên nét đứt, tỉ số $r_\mathrm{max}/K_\mathrm{M}$ giữ nguyên, và theo @eq:mmk-low-end thì tỉ số ấy là độ dốc khi có ít cơ chất. Tính theo phần trăm, các mẫu của ta biết $K_\mathrm{M}$ đến 7,6 và $r_\mathrm{max}$ đến 3,6. Chúng biết tỉ số đến 4,4, tốt hơn chính $K_\mathrm{M}$. Khi đọc hai hằng số của một enzyme trong một bài báo, bạn hãy nhớ rằng sai số của chúng đi thành đôi.

::: example ex:mmk-leave-one-out (Bỏ đi một lần đo)
Hãy khớp lại năm lần, mỗi lần bỏ ra một lần đo.

| Không có lần đo | 20,8 | 41,6 | 83 | 166,7 | 333 |
| --------------- | --- | --- | --- | --- | --- |
| $K_\mathrm{M}$, mmol/L | 14,7 | 16,8 | 16,0 | 17,1 | 17,6 |
| $r_\mathrm{max}$, mmol/(L min) | 0,73 | 0,77 | 0,75 | 0,78 | 0,79 |

Các giá trị nằm giữa 14,7 và 17,6. Lần đo loãng nhất và lần đo đặc nhất quan trọng hơn cả, mỗi lần cho một đầu của đường cong.

*Kiểm tra.* Độ trải rộng này có cỡ của dấu ± trong phép khớp, mà không cần giả định gì về sự ngẫu nhiên. Đó là một phép thử thô mà bạn giải thích cho ai cũng được.
:::

Bạn có thể đi thêm một bước và bỏ luôn cái phanh đã đo. Hãy để 29 mẫu tự tìm ba con số, $K_\mathrm{M}$, $r_\mathrm{max}$ và $a$. Chúng cho 16,4; 0,764 và $a$ = 0,028 ± 0,006 L/mmol. Hai tác giả đã đo được 0,0280 trong *những ống khác*. Không ai nói cho phép khớp biết điều đó. Khi hai con đường không biết gì về nhau mà gặp nhau ở một con số, bạn có thể bắt đầu tin vào bức tranh.

::: figure fig:mmk-check-fit {fig=b1-08-check-which-fit width=0.97}
Cho câu kiểm tra dưới đây. Độ lệch của ba phép khớp (tự đặt ra cho trang này), số đo trừ số tính, theo thời gian của một lần đo.
:::

::: check chk:the-table-of-1913
1. Trong ba phép khớp ở @fig:mmk-check-fit, bạn tin phép nào? Các độ lệch của hai phép kia nói gì với bạn?
2. Vì sao lần đo với 333 mmol/L cho biết quá ít về $K_\mathrm{M}$?
3. Một người bạn đo năm tốc độ ở 100, 200, 300, 400 và 500 mmol/L sucrose. Trong hai con số, con số nào sẽ tốt và con số nào sẽ tệ?
4. Sau khi một nửa của dung dịch 83 mmol/L đã bị cắt, $1 + a[\mathrm{P}]$ bằng bao nhiêu? Điều đó có nghĩa gì với enzyme?
:::
