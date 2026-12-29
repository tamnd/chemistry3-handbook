---
title: Điệu nhảy
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/03-the-dance.md
source_hash: 789f8ee2
translator: agent:vi-2026-12
reviewed_by: ""
---

Đặt một giọt sữa pha loãng dưới một kính hiển vi mạnh, và trong đó không có gì đứng yên. Mỗi quả cầu nhỏ run rẩy, xoay, nhảy sang bên rồi quay lại. Bạn có thể xem nó cả một năm. Nhà thực vật học Robert Brown thấy điều này năm 1827, với những hạt nhỏ lấy từ phấn hoa, rồi với bột thuỷ tinh, và cả với một mẩu của tượng Nhân sư [@pearle2010]. Sự run rẩy ấy mang tên ông.

::: figure fig:stl-look-here {fig=p8-10-look-here-first width=1}
Một hạt giữa các phân tử nước. Phân tử nào cũng đập vào nó. Mũi tên đậm là phần còn lại khi cộng mọi cú đập của một khoảnh khắc.
:::

## Những cú đập không triệt tiêu hết {#sec:stl-hits}

**Chuyển động Brown** là chuyển động không ngừng của một mảnh nhỏ trong chất lỏng hoặc chất khí, do các cú đập của những phân tử quanh nó gây ra. Tập P1 kể Perrin đã chứng minh điều này như thế nào (@sec:perrin-counts). Ở đây ta chỉ cần nguyên nhân và độ lớn.

Các phân tử nước đập vào hạt từ mọi phía, không bao giờ dứt. Số cú đập từ bên trái và từ bên phải gần bằng nhau. Nhưng chỉ gần bằng. Khoảnh khắc này có thêm vài cú từ bên trái, khoảnh khắc sau có thêm vài cú từ phía trên.

::: figure fig:stl-hits {fig=p8-10-hits-that-do-not-cancel width=1}
Cùng một hạt ở ba khoảnh khắc. Các mũi tên là tổng các cú đập ở mỗi phía, và bên dưới là phần còn lại. Không ai nhắm, và không hướng nào hơn hướng nào. Mô phỏng.
:::

Vậy hạt nhận một cú đẩy nhỏ, rồi một cú khác theo một hướng mới. Mỗi cú đẩy bé tí, điều đó không quan trọng. Quan trọng là chúng không bao giờ hết.

## Căn bậc hai của thời gian {#sec:stl-root-of-time}

Với những cú đẩy như thế, một hạt đi được bao xa? Bạn đã biết câu trả lời từ bước đi ngẫu nhiên: *bình phương* quãng đường tăng theo thời gian, $\langle x^2\rangle = 2Dt$. Trong thời gian gấp bốn, hạt chỉ đi xa gấp hai.

::: figure fig:stl-path {fig=p8-10-path-of-a-grain width=1 interactive=stl-path-of-a-grain}
Một chuyến đi của một hạt, nhìn trọn vẹn, và một phần mười thời gian của nó dưới kính lúp. Phần nhỏ trông cũng rối như cả chuyến đi. Mô phỏng. Trên trang web, bạn có thể chọn số bước.
:::

::: figure fig:stl-root-of-time {fig=p8-10-root-of-time width=1}
Quãng đường điển hình về một phía theo thời gian, cho ba hạt trong nước ở 25 °C. Trên cả hai trục, mỗi bước là mười lần. Mọi đường đều có độ dốc một phần hai. Tính toán.
:::

Với một hạt thì $D$ là bao nhiêu? Hơi ấm thì đẩy, còn chất lỏng thì níu lại.

::: law law:stl-stokes-einstein (Sự khuếch tán của một quả cầu) {lean="none: một định luật của Einstein, một bài tập của chương này suy ra nó cho hạt từ hai dòng triệt tiêu nhau"}
Một quả cầu đường kính $d$ trong một chất lỏng có độ nhớt $\eta$ có hệ số khuếch tán
$$ D = \frac{k_\mathrm{B}T}{3\pi\eta\,d} . $$ {#eq:stl-stokes-einstein}
Quãng đường điển hình về một phía trong thời gian $t$ là $\sqrt{2Dt}$. Định luật đúng cho một quả cầu lớn so với các phân tử của chất lỏng, ở xa thành bình và xa các quả cầu khác.
:::

Bạn đã gặp nó trong Tập P4 cho một phân tử, với bán kính thay cho đường kính (@eq:cro-stokes-einstein). Hãy để ý thứ *không* có trong đó: khối lượng riêng. Một quả cầu bằng vàng nhảy múa giống hệt một quả cầu bằng sáp cùng kích thước. Ở @exr:stl-law-of-the-dance bạn sẽ tự tìm ra định luật này.

::: example ex:stl-dance (Một giây và một giờ)
Bốn hạt thạch anh đi được bao xa về một phía trong một giây, và trong một giờ? Hãy so với sự rơi.

*Với 1 µm.* $D = 4{,}116\times10^{-21}/(3\pi \times 8{,}90\times10^{-4} \times 1{,}0\times10^{-6}) = 4{,}9\times10^{-13}$ m²/s. Trong một giây, $\sqrt{2 \times 4{,}9\times10^{-13}} = 9{,}9\times10^{-7}$ m. Trong một giờ, quãng đường dài gấp $\sqrt{3600} = 60$ lần.

| Đường kính | Điệu nhảy, 1 s | Rơi, 1 s | Điệu nhảy, 1 giờ | Rơi, 1 giờ |
| --- | --- | --- | --- | --- |
| 10 µm | 0,31 µm | 101 µm | 19 µm | 36 cm |
| 1 µm | 0,99 µm | 1,01 µm | 59 µm | 3,6 mm |
| 100 nm | 3,1 µm | 0,010 µm | 0,19 mm | 36 µm |
| 10 nm | 9,9 µm | 0,0001 µm | 0,59 mm | 0,36 µm |

*Nhìn lại.* Trong một giây, với hạt 1 µm, sự rơi và điệu nhảy đưa hạt đi xa như nhau. Trong một giờ thì sự rơi đã thắng, sáu mươi so với một. Hạt nhỏ nhất trong một giây nhảy múa xa gấp một trăm nghìn lần quãng nó rơi. "31 năm" cho mười xentimét của nó là một con số không có ý nghĩa.
:::

## Bên nào thắng? {#sec:stl-who-wins}

::: figure fig:stl-fall-against-dance {fig=p8-10-fall-against-dance width=1}
Sự rơi và điệu nhảy của một hạt thạch anh trong một giây, theo kích thước của nó. Hai đường cắt nhau ở 1 µm. Với một giờ, cả hai đường đi lên, đường của sự rơi lên nhiều hơn, và chỗ cắt dời đến 0,19 µm. Tính toán.
:::

Sự rơi đi theo thời gian, còn điệu nhảy chỉ đi theo căn bậc hai của nó. Vậy nếu đợi đủ lâu thì với hạt nào sự rơi cũng thắng điệu nhảy. Trong một giây, đường biên ở 1 µm, trong một giờ ở 0,19 µm, trong một ngày ở 0,10 µm. Có phải vì thế mà cuối cùng mọi hạt đều nằm dưới đáy?

Không, và ở đây phần lớn mọi người đi lạc. Một hạt ở dưới đáy không đứng yên. Cú đẩy tiếp theo có thể nâng nó lên. Câu hỏi không phải là một hạt có bao giờ xuống đến đáy hay không. Hạt nào cũng xuống. Câu hỏi là chúng lại bị ném lên cao đến đâu, và đó là câu hỏi về năng lượng.

## Không có mũi tên nào hướng lên {#sec:stl-no-arrow}

Trước khi tính năng lượng, hãy nhìn hạt đang lơ lửng ở giữa cốc. Cái gì giữ nó ở trên?

::: figure fig:stl-no-push {fig=p8-10-no-hidden-push width=1}
Những gì tác dụng lên một hạt lơ lửng, và những gì người ta hay vẽ thêm bên cạnh. Lực đẩy của nước có thật, và nó nhỏ hơn trọng lượng. Hai mũi tên kia không tồn tại.
:::

Có lực đẩy của nước, và nó quá nhỏ. Không có lực nào khác hướng lên, không có sức đẩy của đám đông bên dưới, cũng không có ý muốn toả ra của hạt. Các cú đập đến từ dưới cũng nhiều như từ trên. Vậy mà có những hạt đi lên. Trong giây vừa qua, vài hạt tình cờ nhận được nhiều cú đập từ dưới hơn, và trong giây tới sẽ là những hạt khác.

Hãy so nó với một thang máy chậm trong một ngôi nhà mà mọi người bấm nút không cần nhìn. Không ai muốn lên tầng mười. Vậy mà bạn vẫn sẽ gặp ai đó ở trên ấy.

::: check chk:stl-dance (Tự kiểm tra)
1. Một hạt đi được 2 µm trong một giây. Thường thì nó cần bao lâu cho 20 µm?
2. Hai quả cầu cùng kích thước. Một quả bằng vàng, quả kia bằng sáp. Trong một giây, quả nào nhảy múa đi xa hơn? Quả nào rơi nhanh hơn?
3. Nước ấm lên, từ 25 đến 50 °C, và độ nhớt của nó giảm còn 0,55 mPa s. $D$ gấp mấy lần, và phần lớn là do đâu?
4. "Trong một tháng thì sự rơi thắng điệu nhảy ngay cả với hạt 100 nm, nên sau một tháng mọi hạt đều nằm dưới đáy." Trong câu này, chỗ nào đúng và chỗ nào sai?
:::
