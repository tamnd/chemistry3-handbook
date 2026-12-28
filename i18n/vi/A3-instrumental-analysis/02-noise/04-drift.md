---
title: Sự trôi
source: content/A3-instrumental-analysis/02-noise/04-drift.md
source_hash: 6fe7a641
translator: agent:vi-2026-12
reviewed_by: ""
---

## Buổi sáng, cái đèn thức dậy {#sec:noi-drift}

Tám giờ sáng, bạn bật máy. Đèn của máy còn nguội. Suốt nửa giờ, cứ mỗi phút nó lại sáng thêm một chút, cho đến khi nóng đủ mức của nó (@fig:noi-morning). Trong nửa giờ ấy, số đọc nào cũng cao hơn số đọc trước một chút. Bạn không làm gì sai, và cái cốc cũng không thay đổi.

::: figure fig:noi-morning {fig=a3-02-lamp-in-the-morning width=1}

Ánh sáng của một cái đèn trong giờ đầu tiên, tính bằng phần trăm của ánh sáng khi đèn đã nóng. Trong phần tô xám, không ai nên đo. Một mô hình.

:::

::: definition def:noi-drift (Sự trôi) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}

**Sự trôi** là sự thay đổi chậm của số đọc theo một chiều, trong khi ở mẫu không có gì thay đổi.

:::

Nhìn độ phân tán của mười số đọc nhanh thì không thấy sự trôi. Nó có mặt trong tất cả, và trong số nào cũng gần như nhau. Còn trung bình thì sao? Trong một trung bình, những sai số khi lên khi xuống sẽ co lại. Sự trôi chỉ đi một chiều. Đo lặp không làm nó mòn đi. Đo lặp chỉ cho nó thêm thời gian.

## Khi nào thì dừng {#sec:noi-when-to-stop}

Hãy tính điều này cho một trường hợp. Bạn đọc một mẫu trắng, chỉnh về 0, rồi đọc mẫu của mình $n$ lần. Một số đọc run $s$. Từ số đọc này đến số đọc tiếp theo, máy trôi $d$. Sai số của trung bình là bao nhiêu?

- *Nhiễu* của trung bình là $s/\sqrt{n}$. Phần này giảm.
- *Sự trôi*: số đọc cuối lệch khoảng $nd$, còn số đọc đầu gần như không lệch. Trung bình lệch một nửa chừng ấy, $nd/2$. Phần này tăng.

Hai phần không biết gì về nhau, nên bình phương của chúng cộng lại:

$$ \text{sai số} = \sqrt{\frac{s^2}{n} + \left(\frac{n\,d}{2}\right)^{2}}. $$ {#eq:noi-error-of-mean}

Lúc đầu sai số giảm, rồi nó tăng. Ở giữa có một số lần đọc tốt nhất:

$$ n_\mathrm{best} = \left(\frac{2\,s^2}{d^2}\right)^{1/3}. $$ {#eq:noi-best-n}

Một bài ở cuối chương để bạn tự tìm ra công thức này (@exr:noi-best-number). Ở đây ta thử nó.

::: example ex:noi-when-to-stop (Khi nào thì dừng)

Một số đọc run 0,5, và mỗi lần đọc máy trôi 0,02. Đọc bao nhiêu lần là tốt nhất?

Đoán trước đã: sự trôi nhỏ hơn nhiễu 25 lần. Vậy có lẽ trong một trăm lần đọc đầu tiên nó chẳng quan trọng gì.

| Số lần đọc $n$ | Nhiễu $s/\sqrt{n}$ | Sự trôi $nd/2$ | Sai số |
| ---: | ---: | ---: | ---: |
| 1 | 0,50 | 0,01 | 0,50 |
| 4 | 0,25 | 0,04 | 0,25 |
| 11 | 0,15 | 0,11 | 0,19 |
| 16 | 0,13 | 0,16 | 0,20 |
| 64 | 0,06 | 0,64 | 0,64 |
| 100 | 0,05 | 1,00 | 1,00 |

Theo công thức, $n_\mathrm{best} = (2 \times 0{,}25/0{,}0004)^{1/3} = 1250^{1/3} = 10{,}8$, vậy là mười một lần đọc. Bảng cũng nói thế.

*Điều này có nghĩa là:* một trăm số đọc tệ gấp đôi *một* số đọc. Trong khoảng từ 6 đến 18 lần đọc, sai số không bao giờ cao hơn giá trị thấp nhất quá 16 phần trăm, nên bạn không cần trúng đúng số tốt nhất. Nhưng bạn phải biết là có số ấy.

:::

::: figure fig:noi-stop {fig=a3-02-two-errors-cross width=1 interactive=stop-in-time}

Nhiễu của trung bình giảm, sự trôi tăng, và sai số thấp nhất ở gần chỗ hai đường cắt nhau. Vẽ cho các con số của @ex:noi-when-to-stop. Trên web, bạn chọn nhiễu và sự trôi, và số lần đọc tốt nhất dời chỗ. Số liệu do tính toán.

:::

Ai dùng một cái máy cũng nên biết hai con số này của nó, $s$ và $d$. Vấn đề tiếp theo là làm sao thắng được $d$.

## Mẫu trắng, mẫu, mẫu trắng {#sec:noi-between}

Bạn không chặn được sự trôi, nhưng hỏi được nó đã đi đến đâu. Hãy đọc mẫu trắng *thêm một lần* sau khi đọc mẫu. Nếu máy trôi đều, thì vào lúc đọc mẫu, mẫu trắng ở đúng giữa hai lần đọc của nó (@fig:noi-between):

$$ \text{tín hiệu} = y_\mathrm{sample} - \frac{y_\mathrm{B1} + y_\mathrm{B2}}{2}. $$ {#eq:noi-between}

::: figure fig:noi-between {fig=a3-02-blank-sample-blank width=1}

Một số đọc tự nó leo lên. Nếu chỉ dùng mẫu trắng thứ nhất, tín hiệu trông quá lớn. Dùng đường nối hai mẫu trắng thì đúng. Một mô hình.

:::

Lấy mẫu trắng thứ nhất là 20,0, mẫu là 51,0 và mẫu trắng thứ hai là 24,0. Nếu chỉ dùng mẫu trắng thứ nhất, tín hiệu là 31,0. Dùng cả hai thì tín hiệu là $51{,}0 - 22{,}0 = 29{,}0$. Nếu chỉ dùng mẫu trắng thứ hai thì là 27,0. Trong ba người phân tích ấy, có hai người sai 2 đơn vị, và cả hai đều tận mắt thấy điều mình báo cáo.

Mẹo này có từ lâu, và người ta cũng dùng nó khi cân: A, B, rồi lại A (@der:tru-drift). Nó tốn thêm một lần đọc, và nó đưa thêm một ít nhiễu vào. Cái giá là $\sqrt{1 + 1/2} = 1{,}22$ lần nhiễu của một số đọc. Với một mẫu trắng thì là $\sqrt{1 + 1} = 1{,}41$. Vậy nó còn rẻ hơn cách chỉ đọc mẫu trắng một lần.

Mẹo có tác dụng chừng nào máy trôi *đều* giữa hai mẫu trắng. Nếu đường trôi cong đi hoặc quay ngược lại, hãy đọc hai mẫu trắng gần nhau hơn.

## Hai lối cho một cái đèn {#sec:noi-two-beams}

Nếu cái đèn thay đổi từng giây một thì sao? Không bàn tay nào đủ nhanh để đặt mẫu trắng vào. Nhưng có thể cho ánh sáng đi hai lối cùng một lúc (@fig:noi-two-beams). Một cái gương chia chùm sáng. Nửa này đi qua mẫu, nửa kia đi qua mẫu trắng, và máy chia số đọc này cho số đọc kia. Nếu đèn yếu đi 3 phần trăm thì cả hai số đọc đều yếu đi 3 phần trăm, và tỉ số không hề hay biết.

::: figure fig:noi-two-beams {fig=a3-02-two-beams width=1}

Một cái đèn và hai lối đi. Điều cái đèn làm có mặt trong cả hai số đọc, nên nó mất đi trong tỉ số. Điều mỗi đầu dò tự làm thì ở lại.

:::

Tỉ số lấy đi thứ mà hai lối *có chung*. Nó không lấy đi nhiễu hạt, vì các photon của lối trái không biết gì về các photon của lối phải. Trong bài thực hành ở nhà của bạn, một dải giấy trắng đặt cạnh tấm thẻ làm đúng công việc của lối thứ hai.

## Một đường nền có thật {#sec:noi-real-floor}

Đến đây, mọi bản ghi trong chương đều do chúng tôi đặt ra. Sau đây là một bản ghi do một cái máy làm ra (@fig:noi-real). Một chất lỏng chảy qua đầu dò trong 15 phút. Trong ba phút cuối không còn gì đi ra nữa, chỉ còn chất lỏng tinh khiết. Trên màn hình của máy, đó là một đường nằm ngang, vì pic lớn nhất cao gần bốn triệu đơn vị. Chúng tôi phóng to nó cho đến khi thấy nó run.

::: figure fig:noi-real {fig=a3-02-real-baseline width=1}

Bên trái: ba phút cuối của một bản ghi có thật, cứ 0,64 s một số đọc. Bên phải: hai nhóm số đọc cạnh nhau cách nhau bao xa, khi lấy trung bình của 1, 2, 4 và cứ thế đến 32 số đọc. Đường nét đứt là điều mà định luật căn bậc hai cho. Số liệu đo thật. Dữ liệu: Fischer và những người khác [@fischer2023], CC BY 4.0; hình do chúng tôi vẽ.

:::

Bạn thấy một độ run mịn, những sóng chậm dài khoảng nửa phút, và một sự trôi đi xuống. Ở đây lấy trung bình của nhiều số đọc cạnh nhau có ích gì không? Nửa bên phải của hình trả lời. Hãy xếp các số đọc thành từng cặp nhóm, và hỏi trung bình của hai nhóm cạnh nhau cách nhau bao xa. Với từng số đọc đơn lẻ, khoảng cách là 16 đơn vị. Nếu chúng không biết gì về nhau thì các nhóm 16 số đọc chỉ cách nhau 4 đơn vị. Thật ra chúng cách nhau 36.

Phần lớn khoảng cách này là do đường nền đi xuống đều đều, và một mẫu trắng ở mỗi bên sẽ lấy phần ấy đi. Vì vậy chúng tôi bỏ phần đi xuống thẳng ấy ra khỏi bản ghi rồi tính lại. Bây giờ các nhóm 16 số đọc cách nhau 17. Con số này vẫn gấp bốn lần mức định luật căn bậc hai cho phép, và lần này là do các sóng chậm.

Vậy với cái máy này, nhìn một chỗ lâu mười giây trở lên thì không có lợi. Các sóng và sự trôi đã ăn hết những gì phép lấy trung bình đem lại. Đây không phải là lỗi của những người đã làm bản ghi. Các pic của họ cao hàng nghìn đơn vị, và cái sàn không làm phiền họ. Nhưng ai tìm một pic *nhỏ* trong bản ghi này thì đã gặp giới hạn, và giới hạn ấy không phải là các photon.

::: check chk:noi-chart

Trong @fig:noi-check-chart, có người đã đọc cùng một mẫu trắng 60 lần trong hai giờ, trên hai cái máy.

1. Máy nào có nhiễu lớn hơn từ số đọc này sang số đọc khác?
2. Máy nào bị trôi?
3. Bạn đọc được một mẫu một lần, ngay sau mẫu trắng. Bạn chọn máy nào? Còn nếu phải đọc ba mươi mẫu sau một mẫu trắng?

:::

::: figure fig:noi-check-chart {fig=a3-02-check-a-chart width=1}

Dùng cho @chk:noi-chart. Số liệu mô phỏng.

:::
