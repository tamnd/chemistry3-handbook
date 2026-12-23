---
title: Những gì còn lại
source: content/P4-chemical-kinetics/03-honest-fits/03-what-is-left-over.md
source_hash: dce6741f
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy số đọc, trừ đi giá trị của đường khớp, rồi nhìn những gì còn lại. Phần còn lại ấy gọi là phần dư (F3, Chương 9), và nó là phần của số liệu mà định luật của bạn không giải thích được. Nếu định luật đúng, chỉ còn lại sai số của các số đọc. Chúng phải trông giống sai số: lên và xuống, không theo kế hoạch nào.

Vậy một phép khớp tốt để lại những phần dư nhàm chán. Những phần dư thú vị là một lời nhắn.

## Ba bậc trước toà {#sec:hon-three-orders}

Chương 2 có các đường cong của bậc không, bậc một và bậc hai (@sec:fad-the-power). Ta khớp cả ba với lần chạy 26, mỗi đường với lượng lúc đầu tốt nhất và hằng số tốt nhất của riêng nó. Định luật nào cũng có cơ hội tốt nhất mà nó có thể có.

::: figure fig:hon-residuals-of-three-orders {fig=p4-03-residuals-of-three-orders width=1}
Lần chạy 26 với ba định luật, và bên dưới mỗi định luật là những gì còn lại. Bậc không dừng ở số không và để lại những khoảng hở đến 32 mmHg. Bậc hai để lại đến 28. Bậc một để lại chưa đến 1 mmHg, và phần dư của nó được vẽ cùng tỉ lệ với các hình khác.
:::

::: example ex:hon-order-by-residual (Tìm bậc từ những gì còn lại)
Con số $\bar{d}$ là độ lớn trung bình của một phần dư, không kể dấu, trong lần chạy 26.

| Bậc | $\bar{d}$, mmHg | $\bar{d}$ so với lúc đầu | $r^2$ | Dấu của các phần dư |
| --- | --- | --- | --- | --- |
| 0 | 14,5 | 4,4 % | 0,950 | `+++--------+++++` |
| 1 | 0,35 | 0,11 % | 0,99997 | `+++-+----++-++++` |
| 2 | 13,5 | 4,1 % | 0,958 | `--+++++++-------` |

Hai định luật lệch khỏi các điểm nhiều gấp bốn mươi lần định luật thứ ba. Áp kế được đọc đến 1 mmHg, nên chỉ có bậc một sống chung được với những số liệu này. Các dấu cũng nói vậy. Bậc hai quá cao, rồi quá thấp, rồi lại quá cao. Một đường cong sai hình dạng cắt qua số liệu hai lần, và giữa hai lần cắt, các phần dư giữ nguyên một dấu.
:::

Hãy nhìn cột $r^2$. Nó so đường cong của bạn với chỗ không có định luật nào cả, tức là một đường nằm ngang (@def:fit-r2). Giá trị 0,958 nghe như một điểm số gần đầu lớp, mà định luật đứng sau nó sai 28 mmHg ở cuối lần chạy. Vậy $r^2$ không phán xét được một định luật. Các phần dư thì được.

## Học cách đọc phần dư {#sec:hon-read-residuals}

Một hoạ tiết trong các phần dư có một hình dạng, và hình dạng ấy thường có một nguyên nhân mà bạn gọi được tên.

::: figure fig:hon-patterned-residuals {fig=p4-03-patterned-residuals width=1}
Bốn bộ phần dư có cùng một độ phân tán. Nhiễu: không còn gì để tìm. Một hình cánh cung: đường cong sai hình dạng. Một cú nhảy: có chuyện gì đó xảy ra vào một thời điểm, như khi có người chạm vào dụng cụ. Một xu hướng ở cuối: giá trị cuối sai, hoặc số 0 của dụng cụ bị trôi. Tất cả đều tự đặt ra.
:::

Hình cánh cung là thứ mà một bậc sai để lại. Cú nhảy thì phần lớn chẳng liên quan gì đến hoá học, và cuốn sổ có thể biết về nó nhiều hơn máy tính: "11:20, mở cửa". Xu hướng ở cuối là đề tài của mục tiếp theo.

Rồi còn có hình quạt, hẹp ở một bên và rộng ở bên kia. Nó không nói gì chống lại định luật. Nó nói rằng các điểm có sai số khác nhau, còn bạn thì đã cho chúng trọng số bằng nhau.

Hoạ tiết đến mức nào là quá nhiều? Có một phép thử nhỏ không cần công thức. Hãy đếm xem dấu đổi bao nhiêu lần từ điểm này sang điểm kế tiếp.

::: figure fig:hon-runs-of-signs {fig=p4-03-runs-of-signs width=1}
Dấu của các phần dư trong lần chạy 26 cho hai mẩu giấy. Nếu chúng do ngẫu nhiên làm ra, cứ khoảng hai điểm kề nhau thì dấu đổi một lần: 7,5 lần đổi trong 15 bước, với độ không đảm bảo đo 1,9. Đường thẳng phiếu bằng nhau của mẩu 1 có 2 lần. Đường cong của mẩu 3 có 8 lần.
:::

Nếu mỗi bước là một lần tung đồng xu, thì 15 lần tung chỉ cho 2 mặt ngửa hoặc ít hơn 4 lần trong 1000. Vậy các phần dư của mẩu 1 không phải là tình cờ: cộng ở đầu, trừ ở giữa, và một số cộng lớn ở điểm cuối. Đường thẳng đã bị kéo. (Phép thử này thô. Bản thân phép khớp làm các điểm kề nhau hơi khác nhau, còn một bảng được đọc từ một đường cong vẽ tay thì làm chúng giống nhau. Hãy coi nó là một gợi ý để nhìn kĩ, không phải là một bản án.)

::: figure fig:hon-residual-reader {fig=p4-03-residual-reader width=1 interactive=residual-reader}
Hãy chọn bậc, và chọn xem bạn theo dõi lần chạy bao lâu. Bên dưới đường cong bạn thấy những gì còn lại. Hãy bắt đầu với bậc hai và một lần chạy ngắn, rồi tìm thời điểm mà nó không trốn được nữa.
:::

## Một lần chạy không nói gì {#sec:hon-too-short}

Nếu bạn đã chơi với @fig:hon-residual-reader, bạn đã gặp bài học thứ hai của mục này. Một định luật sai cần *chỗ* để lộ mặt.

@fig:hon-too-short-to-know có một lần chạy bị dừng khi 30 phần trăm đã phản ứng. Tín hiệu của nó có sai số khoảng 1 phần trăm. Bậc một để lại độ phân tán 0,70, và bậc hai để lại 0,77. Cả hai bộ phần dư trông như nhiễu, và chúng đúng là nhiễu. Bạn có thể tung đồng xu cũng được. Nhưng về tương lai thì hai định luật bất đồng. Cho phút 30, định luật thứ nhất hứa còn lại 17 phần trăm, còn định luật thứ hai hứa 32.

::: figure fig:hon-too-short-to-know {fig=p4-03-too-short-to-know width=1}
Hai định luật qua cùng mười điểm. Trong phạm vi lần chạy, không ai phân biệt được chúng. Hãy đi theo hai đường cong đến phút 30, và một số đọc ở đó sẽ quyết định. Các số đọc tự đặt ra, với độ phân tán bằng 1 phần trăm của lượng lúc đầu.
:::

Bao lâu là đủ lâu? Chương 2 đã nhìn khoảng hở *lớn nhất*, với một lượng lúc đầu đã biết (@sec:fad-how-far). Bây giờ lượng lúc đầu cũng tự do, và ta lấy khoảng hở trung bình. Ta để máy tính làm ra những điểm hoàn hảo của bậc một, không có sai số nào, rồi khớp bậc hai với chúng tốt hết mức có thể. Những khoảng hở còn lại là tất cả những gì mà định luật sai có thể cho bạn thấy.

| Phần đã phản ứng | Khoảng hở trung bình của định luật sai, % của lượng lúc đầu | $r^2$ của định luật sai |
| --- | --- | --- |
| 30 % | 0,4 | 0,998 |
| 50 % | 1,4 | 0,992 |
| 75 % | 3,6 | 0,974 |
| 90 % | 5,9 | 0,951 |

(Trung bình ở đây là căn của trung bình các bình phương, cho 20 điểm cách đều nhau.) Hãy so cột giữa với dụng cụ của bạn. Với sai số 1 phần trăm cho mỗi số đọc, bạn không phân biệt được bậc một với bậc hai trong 30 phần trăm đầu tiên. Sau 75 phần trăm thì vài điểm là đủ.

Và hãy nhìn cột cuối. Nó đi ngược chiều! Lần chạy càng *ngắn* thì $r^2$ của định luật sai càng đẹp. Ai dừng sớm thì được một con số đẹp cho một định luật mà chưa ai kiểm tra.

::: pitfall pit:hon-too-good (Quá tốt cũng là một lời nhắn)
Giả sử dụng cụ của bạn có sai số 1 mmHg mà các phần dư của bạn là 0,1. Đừng ăn mừng. Có người đã làm trơn các con số trước khi chúng đến tay bạn, hoặc chương trình có số con số tự do bằng số điểm của bạn. Trong lần chạy 26, độ phân tán là 0,45 mmHg, mà áp kế thì được đọc đến 1. Ta biết lí do (@sec:hon-valley), và ta sẽ không dùng độ phân tán nhỏ này mà không kèm một lời ghi chú.
:::

::: check chk:what-is-left-over
1. Phép khớp bậc một cho một lần chạy để lại các dấu này: `----+++++++++---`. Bạn thử điều gì tiếp theo?
2. Một người bạn cho bạn xem $r^2$ = 0,9991 của một đường thẳng của logarit và nói rằng bậc là một. Bạn hỏi xin hình nào?
3. Một lần chạy bị dừng ở 25 phần trăm. Bậc một và bậc hai khớp tốt như nhau. Trong báo cáo bạn viết gì về bậc?
4. @fig:hon-check-pattern cho thấy những gì còn lại sau một đường thẳng đơn giản của logarit với phiếu bằng nhau. Áp kế có cùng một sai số ở mọi lúc. Ở đây cái gì sai: định luật, hay một thứ khác?
:::

::: figure fig:hon-check-pattern {fig=p4-03-check-pattern width=0.8}
Cho câu hỏi 4 của phần kiểm tra. Phần dư của $\ln c$, với một đường thẳng phiếu bằng nhau. Các số đọc tự đặt ra của một sự giảm dần bậc một.
:::

Cho đến giờ, luôn có người nói với ta lần chạy kết thúc ở đâu. Nếu không ai biết thì sao?
