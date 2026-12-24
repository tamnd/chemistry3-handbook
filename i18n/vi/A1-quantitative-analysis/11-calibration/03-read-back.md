---
title: Đọc ngược lại
source: content/A1-quantitative-analysis/11-calibration/03-read-back.md
source_hash: b23fe214
translator: agent:vi-2026-12
reviewed_by: ""
---

Để làm ra đường thẳng, bạn đi từ lượng chất đến tín hiệu. Trong công việc hằng ngày bạn đi theo chiều kia. Máy nói 0,231, và bạn muốn biết trong cốc có bao nhiêu. Tính thì dễ, và ta đã làm ở @sec:cal-five-and-blank: 4,60 mg/L. Nhưng bạn dám đứng ra bảo đảm cho bao nhiêu chữ số trong đó?

## Đi xuống từ một đường có bề rộng {#sec:cal-read-down}

Ở đây có hai điều không chắc chắn, và điều nọ không biết gì về điều kia. Số chỉ của mẫu phân tán. Và đường thẳng không nằm đúng chỗ bạn đã kẻ, vì sáu điểm giữ nó cũng đã phân tán. Vậy bạn không đi ngang từ một độ cao đến một đường. Bạn đi từ một dải đến một dải, và thứ rơi xuống trục là một đoạn của trục chứ không phải một điểm (@fig:cal-read-back).

::: figure fig:cal-read-back {fig=a1-11-read-back width=1}
Từ tín hiệu đến lượng chất. Dải của số chỉ gặp dải của đường thẳng, và cái bóng trên trục ở dưới là câu trả lời. Độ phân tán được vẽ lớn gấp 40 lần trong ví dụ. Thanh hơi hẹp hơn chỗ hai dải cắt nhau, vì hai sự không may hiếm khi đến cùng một lúc.
:::

::: example ex:cal-read-back (Một thức uống màu vàng, đã pha loãng)
Có người pha loãng một thức uống màu vàng bằng nước, mười lần. Cốc đựng thức uống loãng được đo một lần và cho $A = 0{,}231$. Trong thức uống có bao nhiêu chất màu?

*Giá trị.* Trong thức uống loãng nó là $c = (0{,}231 - 0{,}0010)/0{,}0500 = 4{,}60$ mg/L.

*Thanh.* @eq:cal-read-back có $s/B = 0{,}0012/0{,}0500 = 0{,}024$ mg/L ở phía trước. Dưới dấu căn có $1/M = 1$, $1/N = 0{,}167$ và $(4{,}60 - 5)^2/70 = 0{,}002$. Căn bậc hai của 1,169 là 1,081, nên $u = 0{,}026$ mg/L.

*Trở lại với thức uống.* Nhân với mười, thức uống có $46{,}0 \pm 0{,}3$ mg/L.

*Có hợp lí không?* Hãy nhìn xem số hạng nào lớn. Đó là số 1, tức là lần đo duy nhất của mẫu. Bản thân đường thẳng chỉ góp 0,010 mg/L. Và nếu việc pha loãng tốt đến 0,5 phần trăm thì nó góp thêm phần riêng của nó là 0,2 mg/L vào thanh của thức uống. Công thức không biết điều này, nên bạn phải nhớ lấy.
:::

Bạn có muốn tính thanh từ độ không đảm bảo đo của $A_0$ và của $B$, hai con số mà bảng tính nào cũng in ra không? Nhiều người làm thế, và ở đây nó cho 0,032 thay vì 0,026. Lỗi này khó thấy. Hai sai số ấy không tách rời nhau. Nếu các điểm tình cờ làm đường thẳng nghiêng lên một chút thì độ dốc ra quá lớn *và* hằng số ra quá nhỏ. Ở giữa khoảng đo, hai sai số ấy gần như triệt tiêu nhau. @eq:cal-read-back đã tính đến điều đó, vì nó xuất phát từ giữa các điểm chứ không từ số 0.

## Chỗ tốt nhất tuỳ vào câu hỏi {#sec:cal-waist}

Bề rộng của câu trả lời nhỏ nhất ở nồng độ trung bình của các mẫu chuẩn và tăng lên về hai phía. Tập F3 đã vẽ nó như một cái kèn loe (F3, @sec:fit-trumpet). Khi đo một lần, hầu như không thấy được cái eo: 0,026 mg/L ở giữa và 0,030 ở hai đầu. Khi đo mẫu nhiều lần thì số 1 biến mất, và cái eo hiện ra (@fig:cal-waist, bên trái).

::: figure fig:cal-waist {fig=a1-11-bar-with-a-waist width=1}
Thanh của câu trả lời dọc theo khoảng đo của ví dụ. Bên trái tính bằng mg/L, bên phải tính bằng phần trăm của lượng chất. Chỗ tốt nhất ở hình bên trái là chính giữa, còn ở hình bên phải là đầu trên.
:::

Nhưng bây giờ hãy hỏi một câu khác. Thanh lớn bao nhiêu *phần trăm của kết quả*? Khi ấy bạn phải chia cho $c$, và bức hình thay đổi (@fig:cal-waist, bên phải). Ở 1 mg/L, thanh là 2,8 phần trăm của lượng chất. Ở 5 mg/L nó là 0,5 phần trăm, và ở 10 mg/L nó là 0,3 phần trăm. Nếu ai đó hỏi "còn lại bao nhiêu phần trăm chất màu?" thì đầu trên của đường thẳng là chỗ tốt hơn chính giữa.

Vậy hãy pha loãng một mẫu đậm sao cho nó rơi vào nửa trên của khoảng đo, và đừng loãng hơn nữa. Ai pha loãng nó một trăm lần "cho chắc ăn" thì rơi xuống đầu dưới, nơi cũng con số 0,0012 ấy là một phần lớn của một con số nhỏ.

## Đo thêm hay làm thêm cốc? {#sec:cal-more}

Bạn còn mười lăm phút. Bạn đo lại mẫu, hay bạn làm thêm mẫu chuẩn? Hãy nhìn hai số hạng $1/M$ và $1/N$. Số hạng lớn hơn đáng cho bạn bỏ thời gian. Với mẫu ở 4,60 mg/L:

| Số lần đo mẫu $M$ | 1 | 2 | 3 | 5 | 10 | mãi mãi |
| --- | --: | --: | --: | --: | --: | --: |
| $u$, mg/L, đường thẳng có 6 cốc | 0,026 | 0,020 | 0,017 | 0,015 | 0,012 | 0,010 |
| $u$, mg/L, đường thẳng có 12 cốc | 0,025 | 0,018 | 0,016 | 0,013 | 0,010 | 0,007 |

Hai lần đo thêm đầu tiên đem lại nhiều. Sau đó bạn trả ngày càng nhiều để được ngày càng ít, và bạn không bao giờ xuống được dưới 0,010. Phần cuối cùng này thuộc về đường thẳng, và không lần đo mẫu nào chạm được đến nó (@fig:cal-more).

::: figure fig:cal-more {fig=a1-11-more-points-or-more-readings width=1}
Thanh ở 4,60 mg/L theo số lần đo mẫu, với một đường thẳng có 6 cốc và một đường thẳng có 12 cốc. Mỗi đường cong đi xuống đến cái đáy của riêng nó.
:::

Với một mẫu thì quy tắc đơn giản. Khi $M$ bằng $N$, hai số hạng lớn bằng nhau, và đến đó thì dừng. Với bốn mươi mẫu thì khác. Bây giờ đo thêm một lần nghĩa là bạn phải đo thêm bốn mươi lần, còn đường thẳng thì chỉ làm một lần. Khi có nhiều mẫu, một đường thẳng tốt hơn là cách rẻ hơn.

Và thế nào là một lần làm lại? Nếu bạn đo cùng một cốc ba lần thì bạn lấy trung bình cái nhiễu của máy. Nếu bạn pha loãng thức uống ba lần và đo mỗi cốc một lần thì bạn lấy trung bình cái nhiễu của máy *và* của chiếc pipette. Cách thứ hai tốn thêm một chút thời gian và nói được nhiều hơn hẳn. Một kết quả có thanh lấy từ ba lần đo cùng một cốc thì có một thanh quá ngắn, và bạn sẽ không nhận ra điều đó.

## Sai số mà cả hai cùng có {#sec:cal-shared}

Đây là một trường hợp mà công thức quá cẩn thận. Hai thức uống được đo trên cùng một đường thẳng, mỗi thứ năm lần. Chúng cho 4,60 và 4,66 mg/L, và mỗi con số có $u = 0{,}015$. Chúng có khác nhau không?

Ý đầu tiên của bạn là cộng các bình phương: $\sqrt{0{,}015^2 + 0{,}015^2} = 0{,}021$. Hiệu là 0,06, chưa đến ba lần con số ấy. Nhưng hãy nghĩ đến đường thẳng. Nếu nó nằm quá cao thì *cả hai* kết quả đều quá nhỏ, và nhỏ đi cùng một lượng. Trong phép trừ, phần này biến mất. Còn lại là hai bộ, mỗi bộ năm lần đo:
$$ u(c_1 - c_2) = \frac{s}{B}\sqrt{\frac{1}{5} + \frac{1}{5}} = \qty{0.024}{} \times \qty{0.632}{} = \qty{0.015}{}\ \mathrm{mg/L} . $$
Hiệu gấp bốn lần độ không đảm bảo đo của nó, và đó là một sự khác nhau thật.

Điều này đáng biết trước khi bạn lập kế hoạch. Nếu bạn muốn so sánh hai mẫu, hãy đo chúng trong cùng một ngày và trên cùng một đường thẳng, lần này sát lần kia. Khi ấy cái thước có sai một chút cũng không sao. Nếu bạn muốn so kết quả của mình với kết quả của một phòng thí nghiệm khác thì bạn không được món quà ấy. Ở đó cả thanh đều phải tính, và sai số của dung dịch gốc cộng thêm vào.

::: check chk:cal-read-back
@fig:cal-check-read-back có một đường thẳng với năm mẫu chuẩn. Các điểm phân tán quanh nó với $s = 0{,}004$.

1. Đọc độ dốc và hằng số từ hình vẽ.
2. Mẫu cho $A = 0{,}170$. Nồng độ của nó là bao nhiêu?
3. Thanh lớn bao nhiêu nếu bạn đo mẫu một lần? Còn bốn lần?
4. Một mẫu khác cho $A = 0{,}52$. Bạn làm gì?
:::

::: figure fig:cal-check-read-back {fig=a1-11-check-read-back width=1}
Dùng cho phần kiểm tra. Năm mẫu chuẩn, đường tốt nhất của chúng và độ cao của một mẫu.
:::

Tất cả những điều này đúng nếu chất màu trong thức uống cho cùng một tín hiệu như chất màu trong các cốc nước của bạn. Có đúng thế không?
