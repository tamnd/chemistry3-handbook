---
title: Hai dung dịch đệm làm thành một cái thước
source: content/A1-quantitative-analysis/12-electrodes-in-use/02-two-buffers-make-a-ruler.md
source_hash: f6e078c8
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái que cho một điện áp, còn chúng ta muốn một pH. Ta phải biết gì về cái que?

## Điểm 0 và độ dốc {#sec:elc-zero-slope}

Phương trình Nernst cho biết một điện áp đi theo một hoạt độ như thế nào. Với thuỷ tinh, nó nói: mỗi lần hoạt độ của oxonium ở bên ngoài giảm mười lần thì điện áp giảm cùng một bước. Giảm mười lần là một đơn vị pH. Vậy điện áp là một đường thẳng theo pH, và nó đi xuống.

Một đường thẳng cần hai con số. Cặp tốt nhất cho ta là chỗ đường thẳng cắt mức 0, và độ dốc của nó.

::: law law:elc-slope (Độ dốc của một điện cực) {evidence=lab:elc-buffer-with-temperature lean="none: một định luật của tự nhiên; lí do của nó có trong P7"}
Điện áp $E$ của một điện cực pH so với điện cực so sánh của nó là
$$ E = S\,(\mathrm{pH}_0 - \mathrm{pH}). $$ {#eq:elc-line}
Ở đây $\mathrm{pH}_0$ là pH mà tại đó điện áp bằng 0, và $S$ là *độ dốc*, tức là điện áp ứng với một đơn vị pH. Với một điện cực hoàn hảo ở nhiệt độ $T$
$$ S = \frac{RT \ln 10}{F} = \qty{0.19842}{mV/K} \times T, \qquad S = \qty{59.16}{mV} \text{ ở 25 °C.} $$ {#eq:elc-slope}
:::

Với một ion có điện tích $z$, độ dốc là $S/z$. Một ion dương làm điện áp đi lên khi có nhiều ion hơn, một ion âm làm nó đi xuống. Vì sao hệ số là $RT/F$ là việc của P7, Chương 5. Còn các điện cực thật có theo nó hay không là việc của phép đo. Năm 1988, Cục Tiêu chuẩn Quốc gia kể lại một phép thử với một que thuỷ tinh và năm dung dịch đệm từ pH 3,6 đến 10,0. Cả năm nằm trên một đường thẳng, và không cái nào lệch quá 0,002 đơn vị [@wu1988]. Bạn sẽ gặp năm con số ấy ở @lab:elc-buffer-with-temperature. Trong phép thử thứ hai, họ đặt điểm 0 bằng một dung dịch đệm, coi độ dốc hoàn hảo của @eq:elc-slope là đã cho, rồi đo tất cả các dung dịch còn lại. Hai phép thử khớp với nhau, và bản báo cáo tin thang đo của mình đến 0,003 đơn vị. Vậy độ dốc của một que tốt cũng có đúng độ lớn.

Nhưng đường thẳng *nào*? Một que hoàn hảo có cùng một chất lỏng ở trong và ở ngoài sẽ có điểm 0 tại pH của chất lỏng ấy, gần 7. Một que thật có điểm 0 ở đâu đó gần đấy. Hai lớp da của thuỷ tinh không giống hệt nhau, một lớp già hơn hoặc bẩn hơn. Cái nút góp thêm vài milivôn. Tất cả những thứ ấy dời đường thẳng đi, và mỗi ngày một khác. Độ dốc cũng thay đổi. Một lớp da mệt mỏi đã mất bớt chỗ cho proton, và nó cho chừng 56 mV ở nơi đáng lẽ phải là 59.

Không bảng nào biết được điều này về cái que của bạn. Vì vậy bạn hỏi chính cái que.

## Hai điểm làm thành một đường thẳng {#sec:elc-two-points}

Một [dung dịch đệm]{.idx} cho máy đo là một dung dịch có pH đã được người khác đo, cẩn thận hơn bạn nhiều. Hãy nhúng que vào hai dung dịch như thế. Bạn được hai điểm, và hai điểm thì định ra một đường thẳng (@fig:elc-two-buffers).

::: figure fig:elc-two-buffers {fig=a1-12-two-buffers-one-line interactive=zero-and-slope width=0.98}
Hai dung dịch đệm, đường thẳng qua chúng, và một mẫu ở giữa. Các điện áp do chúng tôi đặt ra. Trên bản mạng, bạn làm điện cực già đi và dời điểm 0 của nó, và cái máy không được báo tin sẽ chỉ sai.
:::

::: example ex:elc-two-buffers (Hai dung dịch đệm và một mẫu)
Ở 25 °C, một cái que cho 5,4 mV trong dung dịch đệm có pH 6,86 và 172,0 mV trong dung dịch đệm có pH 4,01. Trong mẫu nó cho 91,0 mV.

*Độ dốc:* điện áp tăng $172{,}0 - 5{,}4 = 166{,}6$ mV, và pH giảm 2,85 đơn vị. Vậy $S = 166{,}6/2{,}85 = 58{,}46$ mV cho một đơn vị.

*Đánh giá:* $58{,}46/59{,}16 = 0{,}988$. Cái que có 98,8 phần trăm của độ dốc hoàn hảo.

*Mẫu:* tính từ pH 4,01, điện áp đã giảm $172{,}0 - 91{,}0 = 81{,}0$ mV. Đó là $81{,}0/58{,}46 = 1{,}386$ đơn vị. Vậy pH là $4{,}01 + 1{,}39 = 5{,}40$.

*Điểm 0:* đường thẳng ở mức 0 mV khi pH bằng $6{,}86 + 5{,}4/58{,}46 = 6{,}95$.
:::

Trong ví dụ này bạn không làm gì mà máy không làm. Khi bạn bấm phím "hiệu chuẩn", nó cất giữ hai điện áp. Khi bạn nhúng que vào mẫu, nó kẻ đường thẳng.

Hãy chọn hai dung dịch đệm sao cho mẫu nằm ở giữa chúng. Ra ngoài khoảng ấy, bạn tin đường thẳng mà không nhìn. Nước chanh ở 2,4 là một trường hợp như vậy: 4,01 và 6,86 đều ở cùng một phía của nó. Chai thứ hai nên là dung dịch đệm có pH 1,68 thì tốt hơn.

Bây giờ bạn giải thích được trang đầu của chương này. Que cũ cho 242 mV trong nước chanh. Một cái máy tin vào điểm 0 ở 7,00 và vào độ dốc hoàn hảo thì nói $7{,}00 - 242/59{,}16 = 2{,}91$. Hai cái chai cho thấy điểm 0 đã dời đến 6,72 và độ dốc chỉ còn 56,14 mV. Vậy cùng điện áp ấy có nghĩa là $6{,}72 - 242/56{,}14 = 2{,}41$.

Vì sao hai chai mà không phải một? Với một dung dịch đệm, bạn đặt được điểm 0, còn độ dốc thì bạn phải tin. @exr:elc-lie cho thấy lòng tin ấy có thể đắt đến đâu.

Nhìn vào độ dốc cũng là cách khám sức khoẻ rẻ nhất cho một cái que. Mỗi lần, hãy ghi nó lại. Khi nó giảm hết tuần này sang tuần khác thì lớp da của thuỷ tinh đang mệt hoặc bẩn. Thấp đến đâu là quá thấp? Điều đó tuỳ câu hỏi của bạn. Với hai dung dịch đệm ở hai bên mẫu, ngay cả một que già cũng cho con số đúng, vì đường thẳng của nó đã được đo. Nó chỉ kéo giãn các sai số của bạn thêm một chút.

## Độ dốc cảm thấy cái lạnh {#sec:elc-temperature}

Trong @eq:elc-slope có chữ $T$. Ở 5 °C độ dốc là 55,19 mV và ở 55 °C là 65,11 mV (@fig:elc-slope-temperature).

::: figure fig:elc-slope-temperature {fig=a1-12-slope-with-temperature width=0.98}
Độ dốc của một điện cực hoàn hảo từ 0 đến 55 °C. Bên trái: độ dốc theo nhiệt độ. Bên phải: chính đường thẳng ấy ở ba nhiệt độ. Cả ba cắt nhau tại điểm 0 của cái que, ở đây là 7,00. Được tính ra từ @eq:elc-slope.
:::

::: example ex:elc-slope-in-the-cold (Độ dốc ở 5 °C)
Trong một dòng suối ở 5 °C, độ dốc hoàn hảo là bao nhiêu?

$T = 278{,}15$ K, vậy $S = 0{,}19842 \times 278{,}15 = 55{,}19$ mV. Như thế là ít hơn ở 25 °C 6,7 phần trăm.

Một máy đo đã được chỉnh ở 25 °C, và không ai bảo nó rằng nước lạnh. Mẫu cho 110,4 mV, và điểm 0 của cái que là 7,00. pH thật là $7{,}00 - 110{,}4/55{,}19 = 5{,}00$. Máy tính ra $7{,}00 - 110{,}4/59{,}16 = 5{,}13$.
:::

Gần điểm 0 thì lỗi này nhỏ, vì ở đó điện áp nhỏ. Càng xa 7, nó càng lớn. Phần lớn các máy đo có một nhiệt kế trong que và tự xoay đường thẳng. Người ta gọi đó là bù nhiệt độ, và đó là một việc tốt mang một cái tên dở. Nó hiệu chỉnh độ dốc. Nó không hiệu chỉnh *mẫu*. Khi bạn làm ấm một tách trà, pH của trà thay đổi thật, và máy cho thấy sự thay đổi ấy.

## Dung dịch đệm cũng cảm thấy {#sec:elc-buffer-temperature}

Con số trên một chai dung dịch đệm chỉ đúng ở một nhiệt độ. Cái chai ghi 6,86 có 6,95 khi ở trong tủ lạnh (@fig:elc-buffer-temperature).

::: figure fig:elc-buffer-temperature {fig=a1-12-buffer-with-temperature width=0.98}
pH được chứng nhận của một dung dịch đệm gồm hai phosphate, từ 5 đến 50 °C. Các thanh là độ không đảm bảo đo của giấy chứng nhận, 0,010. Số liệu từ [@srm186g].
:::

::: example ex:elc-cold-buffer (Một dung dịch đệm lấy từ tủ lạnh)
Giấy chứng nhận ghi 6,951 ở 5 °C; 6,864 ở 25 °C và 6,833 ở 50 °C [@srm186g]. Có người lấy chai ra khỏi tủ lạnh, nhúng que vào ngay và bảo máy "đây là 6,86".

Máy học một điểm 0 sai. Nó gọi 6,95 là 6,86. Từ lúc ấy, mọi số chỉ đều thấp đi 0,09. Tính theo hoạt độ của oxonium, đó là $10^{0{,}087} = 1{,}22$ lần, tức là thừa 22 phần trăm.
:::

Từ đó có hai thói quen. Hãy để các dung dịch đệm và các mẫu về cùng một nhiệt độ. Và hãy dùng giá trị ứng với nhiệt độ ấy, theo cái bảng trên chai.

## Ai nói cho dung dịch đệm biết? {#sec:elc-chain}

Đường thẳng của bạn đến từ hai cái chai. Còn cái chai lấy con số của nó ở đâu? Nếu câu trả lời là "từ một máy đo pH" thì ta chạy vòng tròn.

::: figure fig:elc-chain {fig=a1-12-where-does-ph-come-from width=1}
Một pH từ đâu mà có. Chuỗi bắt đầu bằng một pin không có nút và không có quả cầu thuỷ tinh, và kết thúc trong cốc của bạn. Ở mỗi bước, sai số có thể có lại lớn thêm. Các con số được giải thích trong bài.
:::

Đứng đầu chuỗi (@fig:elc-chain) là một pin có một điện cực hydrogen và một điện cực bạc có áo, cả hai ở trong *cùng một* dung dịch. Không có nút nên không có thế khuếch tán. Điện cực hydrogen trong đó lặp lại được chính mình đến 0,02 mV [@wu1988]. Người ta đã dùng những pin như thế để làm giấy chứng nhận của @fig:elc-buffer-temperature. Bản thân phép đo chỉ góp chừng 0,001 vào độ không đảm bảo đo.

Thế mà giấy chứng nhận lại ghi 0,010. Vì sao nhiều hơn hẳn thế? Pin đo oxonium và chloride cùng một lúc, dưới dạng một tích. Muốn tách hai thứ ra, phải có ai đó nói hệ số hoạt độ của chloride *là* bao nhiêu, mà không ai đo được số ấy cho riêng một loại ion (@def:act-mean-activity-coefficient). Vì vậy các nhà hoá học đã thoả thuận một công thức cho nó, một người họ hàng của quy tắc Davies. Con số 0,010 là cái giá của sự thoả thuận [@srm186g].

Điều này đáng để dừng lại một lát. pH là một trong những con số được đo nhiều nhất của hoá học. Vậy mà các chữ số cuối của nó không tìm thấy trong tự nhiên. Chúng đến từ một quy tắc mà con người đã thoả thuận với nhau. Cái chai trên giá của bạn là bản sao của một bản sao của một chuẩn như thế. Với máy đo, bạn sao thêm một lần nữa.

::: check chk:elc-old-electrode
@fig:elc-check-old có các đường thẳng của ba cái que ở 25 °C.

1. Que nào khoẻ nhất? Que nào có độ dốc tốt và điểm 0 bị dời?
2. Que bị dời có còn dùng được không?
3. Cả ba chỉ được đặt bằng một dung dịch đệm, ở pH 6,86. Que nào cho sai số lớn ở pH 4?
4. Máy nói "độ dốc 103 phần trăm". Trước hết bạn nghĩ đến điều gì?
:::

::: figure fig:elc-check-old {fig=a1-12-check-old-electrode width=0.98}
Dùng cho phần kiểm tra. Điện áp của ba cái que theo pH. Các đường thẳng do chúng tôi đặt ra.
:::
