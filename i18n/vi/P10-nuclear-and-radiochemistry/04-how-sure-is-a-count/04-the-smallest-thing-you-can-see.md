---
title: Thứ nhỏ nhất bạn thấy được
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/04-the-smallest-thing-you-can-see.md
source_hash: 4d698ac5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phòng thí nghiệm kiểm tra nấm để tìm caesium-137 (xesi). Máy đếm trống hiện 120 tiếng lách tách trong một giờ, nấm cho 133. Trong nấm có gì không? Hiệu là $13 \pm 16$. Bạn không thể nói là có. Nhưng bạn có thể nói là không chăng?

## Hai cách sai {#sec:sur-two-mistakes}

Phải có ai đó kẻ một vạch trước khi bắt đầu đếm: "Nếu số đếm thực nằm trên vạch này, ta nói là có gì đó." Dù kẻ vạch ở đâu, sự ngẫu nhiên cũng có thể vượt qua nó từ cả hai phía.

- *Báo động giả.* Mẫu không chứa gì, nhưng tình cờ có nhiều tiếng, và số đếm thực nằm trên vạch.
- *Bỏ sót.* Mẫu có chứa gì đó, nhưng tình cờ có ít tiếng, và số đếm thực nằm dưới vạch.

Bạn đã gặp cặp này ở mẫu trắng của một phương pháp hoá học (@sec:cal-two-errors), và bạn biết nó từ cái máy báo khói trong bếp. Cho nó nhạy hơn, nó kêu ầm lên mỗi lần bạn nướng bánh mì. Cho nó kém nhạy đi, một đêm nào đó nó sẽ im lặng.

::: figure fig:sur-two-hills {fig=p10-04-two-hills-two-mistakes width=1 interactive=two-hills-two-mistakes}
Số đếm thực của nhiều mẫu không có nguồn (ngọn đồi bên trái) và của nhiều mẫu có một nguồn vừa đủ lớn (ngọn đồi bên phải), khi số đếm nền là 200. Vạch $L_\mathrm{C}$ cắt năm phần trăm khỏi mỗi ngọn đồi. Trong hình động, bạn đẩy vạch và nguồn.
:::

*Không vạch nào tránh được cả hai cái sai.* Trong @fig:sur-two-hills, hãy đẩy nó sang phải, và số báo động giả giảm xuống trong khi số bỏ sót tăng lên. Chỉ có một điều làm cả hai cùng nhỏ đi. Hai ngọn đồi phải đứng xa nhau hơn, và muốn thế thì bạn cần nhiều tiếng lách tách hơn hoặc một số đếm nền thấp hơn.

## Vạch thứ nhất: có gì ở đó không? {#sec:sur-first-line}

Ta chấp nhận báo động giả trong năm phần trăm số trường hợp. Con số này là một thói quen chứ không phải một định luật của tự nhiên. Một toà án có thể muốn một con số khác với một căn bếp.

::: derivation der:sur-lines (Hai vạch từ một số đếm nền) {lean="none: hai đường cong hình chuông và một phương trình bậc hai, với các tỉ lệ năm phần trăm được chọn"}
*Ta cần:* mẫu và nền được đếm trong cùng một khoảng thời gian, và trong khoảng ấy nền cho trung bình $B$ tiếng. $B$ ít nhất chừng 20, để dùng được một đường cong hình chuông. Trên đường cong hình chuông, năm phần trăm nằm cao hơn trung bình quá 1,645 lần độ phân tán.

1. *Không có nguồn* thì cả hai số đếm có trung bình $B$. Số đếm thực có trung bình 0, và theo @eq:sur-net độ phân tán của nó là $\sqrt{B + B}$. Năm phần trăm nằm trên
$$ L_\mathrm{C} = \qty{1.645}{}\,\sqrt{2B} . $$ {#eq:sur-critical}
2. *Có một nguồn* cho trung bình $x$ tiếng thì số đếm thực có trung bình $x$ và độ phân tán $\sqrt{x + 2B}$. Ngọn đồi của nó rộng hơn một chút.
3. Ta chỉ muốn năm phần trăm của ngọn đồi này nằm dưới vạch. Vậy vạch phải nằm thấp hơn $x$ đúng 1,645 lần độ phân tán: $x - L_\mathrm{C} = 1{,}645\,\sqrt{x + 2B}$.
4. Bình phương hai vế và dùng $1{,}645^2 = 2{,}71$. Bên phải là $2{,}71\,x + 2{,}71 \cdot 2B$, và phần cuối chính là $L_\mathrm{C}^2$. Nó triệt tiêu với cùng bình phương ấy ở bên trái. Còn lại $x^2 - 2\,L_\mathrm{C}\,x = 2{,}71\,x$. Chia cho $x$ và gọi $x$ này là mức phát hiện:
$$ L_\mathrm{D} = \qty{2.71}{} + 2\,L_\mathrm{C} = \qty{2.71}{} + \qty{3.29}{}\,\sqrt{2B} . $$ {#eq:sur-detect}

*Nó nói gì.* Cả hai vạch phụ thuộc vào số đếm nền và không vào gì khác. Ngay cả khi không có số đếm nền nào, bạn vẫn cần trung bình khoảng ba tiếng, vì nếu ít hơn thì sự im lặng quá thường gặp. Bạn đã biết con số này từ @ex:sur-none-seen.
:::

Hai vạch có hai việc khác nhau, và trong nhiều báo cáo chúng bị lẫn lộn. $L_\mathrm{C}$ dùng *sau* khi đo. Bạn đem số đếm thực so với nó và nói "phát hiện" hay "không phát hiện". $L_\mathrm{D}$ dùng *trước* khi đo. Nó cho biết một nguồn phải mạnh đến đâu để bạn hầu như không bỏ sót nó. Một cuốn sổ tay được dùng trong nhiều phòng thí nghiệm cho đúng hai công thức này [@marlapdetection2004].

Trở lại với nấm. Số đếm nền là 120, nên $L_\mathrm{C} = 1{,}645\sqrt{240} = 25$. Số đếm thực là 13, và nó nằm dưới vạch. Câu trả lời là "không phát hiện". Một nguồn phải cho 54 tiếng trong một giờ thì bạn mới khá chắc là sẽ thấy nó.

## Một giờ mua được gì {#sec:sur-what-time-buys}

::: example ex:sur-ten-minutes (Mười phút, hai giờ, một đêm)
*Câu hỏi.* Số đếm nền là 2 tiếng mỗi phút. Bạn thấy được tốc độ đếm nhỏ đến đâu khi đếm mẫu và nền, mỗi bên 10, 100 hay 1000 phút?

*Mười phút.* $B = 20$, nên $\sqrt{2B} = 6{,}32$. Vạch thứ nhất là $1{,}645 \times 6{,}32 = 10{,}4$ tiếng. Vạch thứ hai là $2{,}71 + 2 \times 10{,}4 = 23{,}5$ tiếng. Chia cho mười phút, đó là 2,35 mỗi phút, nhiều hơn cả chính số đếm nền.

*Các trường hợp kia.* Cũng làm như thế:

| Thời gian mỗi bên | $B$ | $L_\mathrm{C}$ | $L_\mathrm{D}$ | Tốc độ nhỏ nhất, mỗi phút |
| --: | --: | --: | --: | --: |
| 10 min | 20 | 10,4 | 23,5 | 2,35 |
| 100 min | 200 | 32,9 | 68,5 | 0,69 |
| 1000 min | 2000 | 104 | 211 | 0,21 |

*Nhìn lại.* Tính bằng số tiếng thì các vạch *lớn lên* theo thời gian. Cái nhỏ đi là tốc độ đếm. Thời gian gấp một trăm lần làm tốc độ nhỏ nhất thấy được giảm khoảng mười một lần. Khi thời gian dài, nó lại đi theo căn bậc hai.
:::

Ở 20 tiếng thì các đường cong hình chuông có lừa ta không? Chúng tôi đã cộng các xác suất chính xác của mọi cặp số đếm bằng @eq:sur-poisson. Với ba hàng của bảng, báo động giả xảy ra trong 4,8; 5,2 và 4,9 phần trăm số trường hợp, còn bỏ sót trong 5,0; 4,8 và 5,1 phần trăm. Hai vạch giữ đúng lời hứa.

::: figure fig:sur-times {fig=p10-04-table-of-times width=1}
Tốc độ đếm nhỏ nhất thấy được trong 95 trên 100 trường hợp, theo thời gian của mỗi số đếm trong hai số. Ba đường ứng với ba số đếm nền, và các chấm là các hàng của bảng. Tính bằng @eq:sur-detect.
:::

Các đường cong trong @fig:sur-times cho thấy hai lối đi xuống. Bạn có thể đi sang phải, tức là đợi. Hoặc bạn có thể nhảy xuống đường nằm dưới, và đó là điều Libby đã làm.

## "Không phát hiện" nói gì {#sec:sur-not-found}

Hãy nghĩ đến một căn hầm không có đèn. Bạn đứng ở cửa và tìm một con mèo. "Tôi không thấy con mèo nào" có thể mang hai nghĩa. Nếu bạn có một ngọn đèn tốt thì không có con mèo nào cả. Nếu bạn chỉ có một cây nến thì con mèo có thể đang ngồi ở góc xa. *Câu ấy đáng giá đúng bằng ngọn đèn.*

::: figure fig:sur-not-found {fig=p10-04-not-found-is-a-number width=1}
Cùng một căn hầm tối, hai lần. Với một cây nến, nhiều thứ có thể nấp được. Với một ngọn đèn, chỉ thứ nhỏ mới nấp được. "Không phát hiện" cần có độ mạnh của ngọn đèn đi kèm.
:::

Vậy một bản báo cáo tốt không bao giờ viết "0", và không bao giờ chỉ viết "không phát hiện". Nó viết: "Không phát hiện. Phương pháp này sẽ thấy được 54 tiếng mỗi giờ trong 95 trên 100 trường hợp." Khi ấy người đọc biết những gì vẫn còn có thể nấp ở đó. Sau Mục 4.5, bạn có thể đổi số tiếng ấy thành becquerel cho mỗi kilôgam, và trong các báo cáo về thực phẩm và nước thì nó đứng như thế.

Còn hai quy tắc nữa, và cả hai thường bị vi phạm.

*Hãy giữ con số, cả khi nó nhỏ hay nằm dưới không.* Số đếm thực $-8 \pm 15$ không phải là sai. Khi không có nguồn nào cả, khoảng một nửa các số đếm thực nằm dưới không. Nếu một phòng thí nghiệm vứt những số ấy đi và giữ lại các số kia, trung bình của nhiều mẫu sạch sẽ trông như một sự ô nhiễm nhỏ. Sự ô nhiễm ấy được làm ra bằng một cái sọt rác.

*Đừng chọn vạch sau khi đã thấy số đếm.* Nếu không, con số năm phần trăm chẳng còn nghĩa gì. Bạn sẽ giống một người bắn cung bắn trước rồi mới vẽ bia.

::: figure fig:sur-check-found {fig=p10-04-check-found-or-not width=1}
Dùng cho các câu hỏi tự kiểm tra. Số đếm thực của năm mẫu kèm độ không chắc, tự nghĩ ra. Số đếm nền là 120 tiếng trong cùng khoảng thời gian.
:::

::: check chk:sur-the-smallest-thing-you-can-see
1. Trong @fig:sur-check-found, với những mẫu nào thì bạn nói "phát hiện"?
2. Mẫu V có số đếm thực dưới không. Một đồng nghiệp muốn viết 0. Bạn trả lời thế nào?
3. Số đếm nền là 50 tiếng. Hãy tính cả hai vạch.
4. Một phòng thí nghiệm kiểm tra 200 mẫu sạch với vạch $L_\mathrm{C}$. Nó sẽ nói "phát hiện" khoảng bao nhiêu lần?
:::
