---
title: Lúc chạy
source: content/B2-metabolism-and-bioenergetics/14-the-whole-body/03-on-a-run.md
source_hash: be44486d
translator: agent:vi-2026-12
reviewed_by: ""
---

Người làm ví dụ đứng dậy và chạy. Chỉ trong một giây, cơ cần nhiều ATP hơn hẳn lúc trước. Tim cần một phút mới theo kịp. Trước lúc đó thì ai trả, và sau một giờ thì ai trả?

## Ba người trả tiền {#sec:bdy-three-payers}

Bạn đã biết cả ba từ các chương trước.

1. *Phosphocreatine* đưa phosphate của mình cho ADP trong một bước (@def:adp-phosphocreatine). Nó có mặt ngay, và sau vài giây thì hết.
2. *Glycogen đến lactate* không cần oxygen. Nó thức dậy trong vài giây và cho ít ATP từ mỗi đơn vị glucose.
3. *Oxygen* đốt đường và chất béo đến cùng. Nó cho nhiều nhất, và nó đến sau cùng, vì hơi thở và tim cần thời gian.

Hãy làm một mô hình. Một người chạy bắt đầu từ lúc nghỉ và giữ nguyên một nhịp. Nhu cầu ATP bằng nhau trong mỗi giây, và ta gọi nó là 1. Ta chọn hai quy tắc. Phần của phosphocreatine giảm theo $e^{-t/\tau_1}$. Phần của oxygen tăng theo $1 - e^{-t/\tau_2}$. Phần còn lại phải đến từ glycogen kết thúc thành lactate:

$$ s_\text{lactate} = 1 - e^{-t/\tau_1} - \left(1 - e^{-t/\tau_2}\right) = e^{-t/\tau_2} - e^{-t/\tau_1}. $$ {#eq:bdy-three-shares}

Trong hình, ta lấy $\tau_1 = 10$ s và $\tau_2 = 40$ s. Hai khoảng thời gian này là do chúng tôi chọn, không phải đo. Một nghiên cứu về người đua xe đạp nước rút dùng các quy tắc cùng dạng, với những khoảng thời gian tìm riêng cho từng người [@dunst2026].

::: figure fig:bdy-who-pays {fig=b2-14-who-pays-on-a-run interactive=who-pays-on-a-run width=1}
Ai trả khi chạy giữ một nhịp. Một mô hình với các giá trị tự chọn: 10 s cho phosphocreatine, 40 s cho oxygen, và một phần tư oxygen dành cho chất béo. Mỗi nấc trên trục thời gian là một hệ số mười. Tính theo @eq:bdy-three-shares.
:::

Hãy đọc đồ thị từ trái sang phải.

- *Ở 1 giây,* phosphocreatine trả 90 phần trăm.
- *Ở 18 giây,* lactate lên đến đỉnh, gần một nửa của tất cả.
- *Ở một phút,* oxygen trả 78 phần trăm.
- *Sau ba phút,* hai người trả đầu tiên không còn nữa. Từ đây chỉ có những ngọn lửa cháy.

Có một điểm dễ bỏ sót. Những người trả tiền không chờ nhau. Cả ba bắt đầu ngay trong giây đầu tiên.

## Đường hay chất béo {#sec:bdy-sugar-or-fat}

Oxygen đốt cái gì? Chất khí cho ta biết (@sec:nut-mixture). Hãy lấy chín người chạy của @sec:bdy-one-missing-enzyme. Buổi sáng họ chạy một giờ với nhịp nhanh và đều. Trung bình họ hấp thụ 2,60 L oxygen mỗi phút và thở ra 2,40 L $\ce{CO2}$ [@iwayama2021]. Với mọi chữ số của bảng thì tỉ số là 0,925. Theo @eq:nut-share, đường có $(0{,}925 - 0{,}70)/0{,}30 = 0{,}75$ của oxygen, và chất béo có một phần tư còn lại.

Ở phút thứ mười, tỉ số là 0,928, và ở phút thứ sáu mươi, nó là 0,922. Vậy trong giờ ấy các phần hầu như không thay đổi. Khi chạy nhiều giờ và glycogen xuống thấp, phần của chất béo lớn lên [@braunsperger2026].

*Sao không đốt toàn chất béo?* Kho chất béo lớn hơn rất nhiều mà. Nhưng với cùng một lượng ATP, chất béo cần nhiều oxygen hơn. Glucose cho 32 ATP với 6 $\ce{O2}$, tức 5,3 cho mỗi phân tử. Palmitic acid cho 106 với 23, tức 4,6. Khi cái giới hạn của một cuộc chạy nhanh là oxygen, đường cho nhiều hơn khoảng 16 phần trăm ATP từ mỗi $\ce{O2}$. Còn một giới hạn thứ hai: chất béo chỉ cháy được nhanh đến một mức nào đó. Trong một nghiên cứu, mức cao nhất vào khoảng 0,4 g mỗi phút, trên xe đạp ở một nửa công suất tối đa [@braunsperger2026]. Khi đi bộ chậm, phần lớn oxygen dành cho chất béo, và khi chạy nhanh, phần lớn dành cho đường.

Thế còn các cánh cửa? Một cái cơ đang làm việc tự đưa GLUT4 vào bức tường của mình, không cần lời nhắn của insulin [@wikipediaglut42026]. Như thế là hay, vì lúc chạy thì insulin thấp.

Trong giờ chạy ấy, glycogen ở bắp chân giảm từ 88 xuống 59 mmol/L, tức một phần ba. Trong gan, nó giảm từ 185 xuống 130 [@iwayama2021]. Cơ trả bằng kho của chính mình, và gan trả cho máu.

## Vòng tròn của hai người nhà Cori {#sec:bdy-cori}

Lactate rồi ra sao? Phần lớn bị đốt trong các cơ và trong tim (@sec:fer-it-travels). Phần còn lại đi đến gan, và ở đó nó lại thành glucose.

::: definition def:bdy-cori-cycle (Chu trình Cori) {lean="none: định nghĩa một con đường đi qua hai cơ quan"}
Trong *chu trình Cori*, glucose thành lactate ở một cơ quan, máu chở lactate đến gan, gan xây glucose từ đó, và máu chở glucose trở lại.
:::

Nó mang tên Carl và Gerty Cori, hai người đã tìm ra nó trong những năm 1920 [@wikipediacoricycle2026].

::: figure fig:bdy-cori {fig=b2-14-cori-circle width=1}
Vòng tròn đi qua hai cơ quan. Với mỗi glucose, cơ được 2 ATP, và gan trả 6 phosphate. Carbon trở về đầy đủ.
:::

::: example ex:bdy-cori (Ai trả cho một vòng?)
Một glucose đi một vòng quanh vòng tròn. Cơ, gan và cả cơ thể được gì hay mất gì?

*Cơ:* glucose → 2 lactate, được 2 ATP.

*Gan:* 2 lactate → glucose. Hai electron của mỗi lactate làm đầy một khay, và con đường đi lên cần đúng 2 NADH này. Cái giá là 4 ATP và 2 GTP, tức 6 phosphate.

*Cơ thể:* $2 - 6 = -4$. Mỗi vòng tốn 4 ATP.

*Ai trả?* Gan đốt chất béo để trả. Một palmitic acid cho 106 ATP. Chừng ấy trả 6 phosphate cho $106/6 = 17{,}7$ vòng.

*Kiểm tra.* Sáu nguyên tử carbon đi ra và sáu trở về. Không được thêm đường, và cũng không mất đường. Nếu đây là một cỗ máy làm ra ATP từ hư không thì tổng phải dương. Nó âm, đúng như phải thế.
:::

Trả sáu để được hai thì có dại không? Cơ nhận 2 ATP của mình *ngay bây giờ*, lúc nó cần, và không cần oxygen. Gan trả sau, bằng chất béo. Nhìn từ cả cơ thể thì *chất béo đã trả cho cú nước rút, còn đường chỉ chở tiền*.

Ở hồng cầu, cũng vòng tròn ấy chạy suốt. Hồng cầu lấy một glucose, trả hai lactate, và gan làm chúng thành một glucose. Vì thế phần đường mà hồng cầu cần được dùng đi dùng lại.

::: figure fig:bdy-run-map {fig=b2-14-on-a-run-map width=1}
Tấm bản đồ lúc chạy. Đang mở là con đường từ glycogen đi xuống, con đường đến lactate, vòng tròn và chuỗi, và ngọn lửa của chất béo.
:::

::: check chk:bdy-run
@fig:bdy-check-run cho thấy ba đường cong của một người chạy có những khoảng thời gian khác với của ta.

1. Đường nào là phosphocreatine, đường nào là oxygen, và đường nào là lactate?
2. Lúc nào thì phosphocreatine và oxygen trả phần bằng nhau?
3. Tim của người này chậm hơn hay nhanh hơn tim của người chạy trong mô hình của ta? Bạn thấy điều đó ở đâu?
:::

::: figure fig:bdy-check-run {fig=b2-14-check-run width=1}
Cho @chk:bdy-run. Phần của ba người trả tiền trong một mô hình thứ hai.
:::
