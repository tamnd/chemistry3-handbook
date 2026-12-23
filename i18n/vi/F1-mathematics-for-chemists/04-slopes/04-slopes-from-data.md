---
title: Độ dốc từ số liệu
source: content/F1-mathematics-for-chemists/04-slopes/04-slopes-from-data.md
source_hash: e8023c16
translator: agent:vi-2026-12
reviewed_by: ""
---

Lúc mười một giờ rưỡi, phản ứng của Wilhelmy đã chậm dần suốt ba tiếng rưỡi, đúng như phải thế. Rồi nó lại nhanh lên. Từ phút 180 đến phút 210, góc giảm 0,108 độ mỗi phút. Nửa giờ tiếp theo, nó giảm 0,117, rồi sau đó lại là 0,108. Hình bên phải của @fig:slo-wilhelmy-points cho thấy chỗ nhô lên ấy.

::: figure fig:slo-wilhelmy-points {fig=f1-04-wilhelmy-points width=1}
Trái: hai mươi số đo của năm 1850. Phải: độ lớn của độ dốc giữa mỗi số đo và số đo kế tiếp. Số liệu: [@leicester1952].
:::

Nửa giờ trước buổi trưa ấy đã xảy ra chuyện gì? Có ai lắc cái ống chăng? Nắng chiếu vào chăng? Hãy tự nghĩ ra một nguyên nhân trước khi đọc tiếp.

Hãy nhìn các con số trong bảng. Số nào cũng kết thúc bằng ,00, ,25, ,50 hoặc ,75. Wilhelmy đọc dụng cụ của mình đến một phần tư độ. Một phần tư độ trong 30 phút là 0,008 độ mỗi phút, và đó là toàn bộ chỗ nhô. Có lẽ chẳng có chuyện gì xảy ra cả. Chỉ từ một bước này, bạn không thể biết.

Hình bên trái trơn tru, hình bên phải thì trồi sụt. Mỗi độ dốc giữa hai số cạnh nhau là *hiệu* của hai con số gần bằng nhau, và các sai số nhỏ không mất đi trong hiệu ấy. Chúng là phần lớn của những gì còn lại.

## Tín hiệu còn ít, nhiễu còn nguyên {#sec:slo-noise}

Sai số của một độ dốc lớn chừng nào? Giả sử mỗi số đo lệch khoảng $\sigma$ (đọc là "xích-ma"), lúc lên, lúc xuống. Chương 11 của tập này nói rõ ở đây chữ "khoảng" nghĩa là gì.

::: derivation der:slo-noise (Sai số của độ dốc lấy từ hai số đo) {lean="none: một bảng đủ cả bốn trường hợp; quy tắc tổng quát là der:sca-sum trong tập F3"}
Hãy làm cho đơn giản: mỗi số đo sai đúng $+\sigma$ hoặc $-\sigma$, và số này không biết gì về số kia. Có bốn trường hợp, khả năng xảy ra như nhau:

| Sai số của số thứ nhất | Sai số của số thứ hai | Sai số của hiệu | Bình phương |
| --- | --- | --- | --- |
| $+\sigma$ | $+\sigma$ | $0$ | $0$ |
| $+\sigma$ | $-\sigma$ | $-2\sigma$ | $4\sigma^2$ |
| $-\sigma$ | $+\sigma$ | $+2\sigma$ | $4\sigma^2$ |
| $-\sigma$ | $-\sigma$ | $0$ | $0$ |

Trung bình của các bình phương là $2\sigma^2$, nên sai số thường gặp của hiệu là $\sqrt{2}\,\sigma$. Khoảng thời gian $\Delta t$ đọc từ đồng hồ, và ta coi nó là chính xác. Vậy sai số thường gặp của độ dốc là
$$ \frac{\sqrt{2}\,\sigma}{\Delta t}. $$ {#eq:slo-noise}
:::

Trong công thức này không có tín hiệu. Phản ứng nhanh hay chậm thì sai số vẫn thế. Chỉ có khoảng thời gian giữa hai số đo là giúp được. Lấy hai số đo gần nhau hơn mười lần thì sai số của độ dốc lớn gấp mười lần. @fig:slo-two-readings cho thấy điều đó bằng một cây thước.

::: figure fig:slo-two-readings {fig=f1-04-two-readings width=1}
Hai số đo, mỗi số có sai số 0,1 độ, và hai đường thẳng vẽ từ đầu các thanh sai số. Hai bên có các thanh như nhau. Khi khoảng thời gian giữa hai số đo dài gấp đôi, hai đường thẳng khác nhau ít đi một nửa.
:::

Hãy thay số của đường vào. Riêng việc làm tròn đến một phần tư độ đã gây ra sai số thường gặp 0,07 độ, nên ta lấy $\sigma = 0{,}1$ độ. Với các số đo cách nhau 15 phút, @eq:slo-noise cho 0,009 độ mỗi phút, và với 30 phút là 0,005. Một chỗ nhô 0,008 giữa hai độ dốc như thế chưa đáng để bạn chạy ra cửa sổ xem có gì.

## Gần quá, xa quá {#sec:slo-too-close}

Vậy cứ lấy những số đo cách xa nhau. Có mất gì không? Với đường thì ta không kiểm tra được, vì không ai biết độ dốc thật. Ta hãy thử trên một đường cong đã biết độ dốc. Cho @fig:slo-noise, một máy tính lấy $\mathrm{e}^{-0{,}1\,t}$ với $t$ tính bằng phút, đọc nó cứ nửa phút một lần, rồi cộng vào mỗi số một sai số ngẫu nhiên khoảng 0,01. Các quy tắc ở @sec:the-rules cho độ dốc thật.

::: figure fig:slo-noise {fig=f1-04-noise width=1}
Các độ dốc từ cùng những số đo mô phỏng. (a) Từ hai số cạnh nhau. (b) Từ hai số cách nhau 3 phút. (c) Từ hai số cách nhau 16 phút. Trong (a), vài độ dốc nằm ngoài khung hình.
:::

Trong (a), các độ dốc không dùng được. Có những độ dốc còn dương, như thể chất ấy đang quay lại. Trong (b), chúng đi theo đường thật. Trong (c), chúng trơn tru nhất, và chúng sai: trong nửa đầu, chúng nằm dưới độ dốc thật. Một sai số như thế còn tệ hơn sự tản mát trong (a), vì trong hình chẳng có gì báo cho bạn.

Chuyện gì đã xảy ra trong (c)? Trong 16 phút, đường cong uốn đi, và cát tuyến không có độ dốc mà đường cong có ở chính giữa. Vậy có hai sai số. Khi hai số đo rời xa nhau, nhiễu nhỏ đi, còn sai số do độ cong lớn lên. @fig:slo-choose-the-step cộng chúng lại cho độ dốc tại phút 10.

::: figure fig:slo-choose-the-step {fig=f1-04-choose-the-step width=0.85 interactive=slope-step}
Sai số của độ dốc lấy từ hai số đo, một số trước và một số sau phút 10, cho đường cong mô phỏng. Hai phần được cộng theo bình phương.
:::

Lựa chọn tốt nhất nằm gần 9 phút, nơi hai sai số gần bằng nhau. Khi đó độ dốc là 0,037 trên phút với sai số 0,002, khoảng năm phần trăm. Hãy nhìn thêm xem quanh điểm thấp nhất, đường cong thoải thế nào. Với 7 phút hay 11 phút, kết quả cũng gần tốt bằng. Bạn không cần tìm cho ra bước tốt nhất. Bạn chỉ cần tránh xa hai đầu.

::: pitfall pit:slo-connect-the-dots (Chương trình nối các điểm)
Bảng tính tính độ dốc giữa các số cạnh nhau trong một giây, rồi vẽ một đường nối tất cả. Kết quả là một đường răng cưa lởm chởm, và ở chiếc răng nào mắt ta cũng tìm ra một câu chuyện. Trước khi giải thích một chiếc răng, hãy tính $\sqrt{2}\,\sigma/\Delta t$ rồi so sánh.
:::

## Hãy dùng mọi số đo {#sec:slo-fit}

Từ phút 30 đến phút 90 có năm số đo, mà độ dốc lấy từ hai đầu thì vứt đi ba số. Một đường thẳng đi qua cả năm sẽ dùng hết. Đường thẳng tốt nhất, theo phương pháp bình phương tối thiểu, có độ dốc

$$ \frac{\sum (t - \bar{t})\,\alpha}{\sum (t - \bar{t})^2}, $$ {#eq:slo-fit}

trong đó $\sum$ nghĩa là "cộng cho mọi số đo", và $\bar{t}$ (đọc là "t ngang") là trung bình của các thời điểm. Chương 12 suy ra công thức này. Nói bằng lời: mỗi số đo được tính theo khoảng cách của nó đến điểm giữa, nên những số ở ngoài cùng nặng kí nhất.

::: example ex:slo-fit (Năm số đo, một độ dốc)
Các thời điểm là 30, 45, 60, 75 và 90 phút, với trung bình 60. Khoảng cách đến trung bình là $-30$, $-15$, $0$, $15$ và $30$. Các góc là 41,00; 38,25; 35,75; 33,25 và 30,75 độ. Tổng ở tử số là
$$ 30 \times (\qty{30.75}{} - \qty{41.00}{}) + 15 \times (\qty{33.25}{} - \qty{38.25}{}) = -\qty{382.5}{}, $$
và tổng ở mẫu số là $900 + 225 + 0 + 225 + 900 = 2250$. Độ dốc là
$$ \frac{-\qty{382.5}{}}{2250} = -\qty{0.170}{} $$
độ mỗi phút. Chỉ riêng hai đầu thì cho $-0{,}171$.
:::

Có bõ công không? Sai số của độ dốc này là $\sigma$ chia cho căn của tổng ở mẫu số, $0{,}1/\sqrt{2250} = 0{,}0021$ độ mỗi phút. Hai đầu cho 0,0024. Chỉ có năm số đo thì lợi chẳng bao nhiêu, vì đằng nào hai số ngoài cùng cũng làm phần lớn công việc. Với 21 số đo trong cùng một giờ ấy, sai số sẽ là 0,0012, chỉ bằng một nửa. Nhiều số đo thì quả có giúp, và chúng còn cho bạn thấy chỗ uốn cong, hay một số lệch hẳn ra ngoài.

## Các độ dốc của đường nói gì {#sec:slo-sugar-law}

Bây giờ ta đã biết cách đọc bảng số của năm 1850. Hãy lấy bốn độ dốc, mỗi độ dốc từ hai số đo ở hai bên một điểm giữa, và không quá gần nhau. @fig:slo-wilhelmy-chords vẽ chúng.

::: figure fig:slo-wilhelmy-chords {fig=f1-04-wilhelmy-chords width=0.85}
Bốn độ dốc trong ngày đo của năm 1850, tính bằng độ mỗi phút. Đường nét đứt là góc mà Wilhelmy tính cho lúc phản ứng kết thúc.
:::

Các độ dốc nhỏ dần, và góc tiến dần về điểm cuối của nó. Hai điều ấy có liên quan với nhau không? Hãy chia cái này cho cái kia.

::: example ex:slo-wilhelmy (Từ hai mươi số đo đến một định luật)
Điểm cuối ở $-18{,}54$ độ. Ở phút 60, góc là 35,75 độ, nên nó còn phải đi 54,29 độ. Khoảng cách ấy là phần đường còn lại, nhìn qua dụng cụ. Độ dốc ở đó là $-0{,}167$, và $-0{,}167/54{,}29 = -0{,}0031$ trên phút. Làm như thế cho cả bốn:

| Điểm giữa, min | Độ dốc, độ mỗi phút | Khoảng cách đến điểm cuối | Độ dốc chia cho khoảng cách, trên phút |
| --- | --- | --- | --- |
| 7,5 | −0,200 | 63,79° | −0,0031 |
| 60 | −0,167 | 54,29° | −0,0031 |
| 240 | −0,113 | 30,04° | −0,0037 |
| 450 | −0,044 | 14,04° | −0,0031 |

Độ dốc giảm còn chưa đến một phần tư. Cột cuối gần như không đổi. Nó được tính trước khi làm tròn các độ dốc, nên chữ số cuối của bạn có thể khác một đơn vị.
:::

Mỗi phút có khoảng 0,3 phần trăm lượng đường *hãy còn đó* phản ứng, buổi sáng cũng thế mà buổi chiều cũng thế. Theo @eq:slo-relative, cột cuối là độ dốc của một logarit, và một giá trị không đổi nghĩa là một đường cong hàm mũ. Không ai đưa công thức vào. Nó từ các số đo mà ra. @fig:slo-wilhelmy-relative vẽ điều đó cho cả mười chín cặp số cạnh nhau.

::: figure fig:slo-wilhelmy-relative {fig=f1-04-wilhelmy-relative width=0.85}
Độ lớn của độ dốc theo khoảng cách đến điểm cuối. Các thanh đứng cho biết sai số với $\sigma$ = 0,1 độ. Đường thẳng đi qua điểm không.
:::

Các điểm nằm quanh đường thẳng, nhưng không phải điểm nào cũng cách nó trong phạm vi thanh sai số. Bốn điểm liền nhau từ 19 đến 32 độ đều nằm phía trên, cách đường thẳng từ ba đến sáu lần sai số của chúng. Chúng thuộc về khoảng từ mười một rưỡi đến hai rưỡi chiều. Hai điểm cuối nằm phía dưới, cách hai lần và gần bốn lần sai số. Chúng thuộc về hai giờ cuối, từ bốn rưỡi đến sáu rưỡi chiều. Bảng của năm 1850 còn ghi vài nhiệt độ: 15,5 °C lúc đầu, 18 °C sau năm tiếng rưỡi, và 14,5 °C lúc chiều tối. Ống ấm hơn thì phản ứng nhanh hơn, như bạn đã thấy ở @sec:slo-ten-degrees. Vậy các điểm cao có thể là do căn phòng ấm, còn các điểm thấp là do buổi chiều tối mát.

Điểm đầu tiên trong bốn điểm cao chính là chỗ nhô. Hãy nhìn lại xem khi ấy bạn biết được gì về nó. Bước từ 0,108 lên 0,117 không lớn hơn nhiễu, và riêng bước ấy chẳng nói lên điều gì. Phải có đường thẳng, cho biết các điểm đáng lẽ nằm ở đâu, và ba điểm kế bên nằm cùng một phía, thì chỗ nhô mới thành một phần của một điều có thật. Sai số có ích ở chỗ đó. Nó cho bạn biết khi nào một bước còn quá ít để kể một câu chuyện, và khi nào nhiều bước gộp lại thì đủ.

::: check chk:slopes-from-data
1. Một nhiệt kế đọc đến 0,1 K, với sai số thường gặp 0,1 K. Mỗi giây bạn đọc một lần. Sai số của độ dốc giữa hai số cạnh nhau lớn chừng nào? Còn trong một phút?
2. Một người bạn lấy độ dốc tại phút 10 từ các số đo ở phút 10 và phút 14, còn bạn lấy từ phút 8 và phút 12. Khoảng thời gian giữa hai số đo như nhau. Sai số do độ cong của ai nhỏ hơn, và vì sao? Hãy vẽ phác ra.
3. Vì sao độ dốc của đường thẳng tốt nhất không đổi khi mọi số đo đều cao hơn 0,5?
4. Trong (c) của @fig:slo-noise, lúc đầu mọi độ dốc đều nằm về một phía của đường thật. Với một đường cong đi lên, như $\mathrm{e}^{+0{,}1\,t}$, chúng sẽ nằm trên hay dưới độ dốc thật?
:::

Từ đầu đến giờ, độ dốc là thứ phải tìm. Có một giá trị của độ dốc mà các nhà hoá học đi tìm hết lần này đến lần khác, và đó là giá trị đơn giản nhất: không.
