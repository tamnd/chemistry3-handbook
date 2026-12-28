---
title: Có đủ thời gian không?
source: content/P9-photochemistry/08-excited-molecules-are-new-molecules/03-is-there-time.md
source_hash: 954631bb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hằng số acid là một lời hứa về kết cục. Nó nói bao nhiêu phân tử đã mất proton khi mọi thứ đã yên. Nó không nói là khi nào. Với một cái chai trên kệ thì không sao, vì cái chai chờ được. Một phân tử kích thích thì không chờ.

## Một proton chạy đua với đồng hồ {#sec:nap-clock}

Bạn đã có công cụ cho việc này từ Chương 2. Một acid kích thích có nhiều lối ra: nó có thể phát sáng, nó có thể mất năng lượng thành nhiệt, và bây giờ nó có thể mất proton. Hãy gọi hằng số tốc độ của lối mới này là $k_\mathrm{PT}$, viết theo *proton transfer*, sự chuyển proton. Nếu không có lối mới, acid kích thích sẽ có thời gian sống $\tau_0$. Khi ấy phần mất proton là một hằng số tốc độ chia cho tổng (@eq:jab-shares):

$$ \Phi_\mathrm{PT} = \frac{k_\mathrm{PT}}{k_\mathrm{PT} + 1/\tau_0} = \frac{k_\mathrm{PT}\,\tau_0}{1 + k_\mathrm{PT}\,\tau_0} . $$ {#eq:nap-in-time}

Tích $k_\mathrm{PT}\,\tau_0$ là một con số không có đơn vị. Nó nói proton sẽ rời đi bao nhiêu lần trong một thời gian sống. Với 1, cuộc đua kết thúc ngang nhau, một nửa và một nửa. Với 10, tỉ số là mười trên một.

::: figure fig:nap-clock {fig=p9-08-proton-against-the-clock width=1}
Pyranine trong nước sau photon. Dòng proton rộng đến mức hầu như không còn gì cho sự phát sáng của acid. Các bề rộng được vẽ cho 90 ps và cho một thời gian sống 4 ns, mà chúng tôi chọn làm một giá trị thường gặp.
:::

::: example ex:nap-pyranine (Chất màu của bút đánh dấu)
*Câu hỏi.* Trong nước, proton của một phân tử pyranine kích thích sang các phân tử nước bên cạnh trong vòng 90 ps [@sulzner2025]. Thời gian sống thường gặp của những chất màu như thế là vài nanô giây, nên hãy lấy $\tau_0$ = 4 ns. Phần nào mất proton trước khi ánh sáng đi ra?

*Đoán trước đã.* 4 ns dài gấp khoảng bốn mươi lần 90 ps. Vậy gần như tất cả.

*Tính.* $k_\mathrm{PT} = 1/(90 \times 10^{-12}\ \mathrm{s}) = 1{,}1 \times 10^{10}\ \mathrm{s^{-1}}$. Tích với 4 ns là 44, và phần ấy là $44/45$ = 0,98.

*Nhìn lại.* Ta đã coi sự mất proton như một con đường không có lối về. Thật ra một số proton quay về phân tử của mình trước khi đi được xa, và sự phát sáng của acid có một cái đuôi yếu và dài [@sulzner2025]. Ước lượng này nói "gần như tất cả", không nói "98,0 phần trăm".
:::

Bây giờ hãy lấy ra điều bạn đã viết lúc đầu. Ở pH 5, các phân tử trong tối là acid, 99,4 phần trăm trong số chúng. Vậy *acid nhận photon*. Và 98 trong 100 acid kích thích mất proton trước khi kịp phát sáng. Vậy *base phát sáng*. Đó là điều người ta thấy: trong nước ở mọi pH từ 4 đến 10, pyranine chỉ có một dải, ở 510 nm, và dải ấy là của base [@hurley2021]. Từ 4 đến 6, trong cốc hầu như không có base trước khi ánh sáng đến.

Nếu bạn đã viết "acid nhận ánh sáng và base phát sáng" thì bạn đã thấy chương này nói về điều gì.

## Cùng một acid trong một chất lỏng khác {#sec:nap-five-liquids}

Trong một phòng thí nghiệm khác, pyranine được hoà tan trong ethanol chứ không phải trong nước. Phân tử kích thích vẫn là loại phân tử ấy. Ánh sáng vẫn thế. Nhưng ở đây sự phát sáng nằm ở 418 nm, và đó là sự phát sáng của *acid* [@hurley2021]. Ethanol nhận proton kém hơn nước, và proton không đi kịp.

Sự khác nhau có thể lớn đến đâu? Các nhà hoá học đã làm ra những chất họ hàng của pyranine mạnh hơn nhiều. Một chất trong số đó, mà tài liệu gọi là B, có p$K_\mathrm{a}^*$ = −3,9. Trong ánh sáng, nó cho proton hăng gần như một acid vô cơ mạnh. Với B, các hằng số tốc độ đã biết trong năm chất lỏng [@sulzner2025].

| Chất lỏng | $k_\mathrm{PT}$, s⁻¹ | thời gian trung bình để mất proton | phần kịp lúc, với 4 ns |
| --- | --- | --- | --- |
| nước | 3 × 10¹¹ | 3,3 ps | 0,999 |
| methanol | 8 × 10⁹ | 125 ps | 0,97 |
| ethanol | 5 × 10⁹ | 200 ps | 0,95 |
| DMSO | 1,25 × 10⁹ | 800 ps | 0,83 |
| acetone | 0,25 × 10⁹ | 4 ns | 0,50 |

Hai cột số đầu là các giá trị đã công bố. Cột cuối là phép tính của chúng tôi, với một thời gian sống cho cả năm chất lỏng, còn thật ra mỗi chất lỏng có thời gian sống riêng.

::: figure fig:nap-too-late {fig=p9-08-right-but-too-late width=1}
Phần mất proton kịp lúc, theo hằng số tốc độ, với một thời gian sống 4 ns. Các chấm nằm ở những hằng số tốc độ đo được của acid quang B trong năm chất lỏng. Đường cong là @eq:nap-in-time.
:::

Trong nước, một thời gian sống đủ dài cho một nghìn lần mất proton. Trong acetone, nó đủ cho một lần. Một acid quang yếu hơn trong cùng acetone ấy sẽ phải thua cuộc đua này, dù hình vuông năng lượng của nó trông đẹp đến đâu.

::: misconception mis:nap-can-does (Điều được phép về năng lượng thì xảy ra)
*Vì sao người ta nghĩ vậy.* Với các chất trên kệ, người ta thường chờ được, và khi ấy năng lượng quyết định.

*Sai ở đâu* (@sec:nap-five-liquids). Hình vuông nói cuối cùng proton sẽ ở đâu. Thời gian sống nói khi nào là cuối cùng. Một phản ứng đúng về năng lượng mà đến quá muộn thì không xảy ra.

*Một phép thử.* Cùng phân tử pyranine kích thích ấy phát sáng như một base trong nước và như một acid trong ethanol. Nếu chỉ năng lượng của chính phân tử là đáng kể thì một chất lỏng kém hơn không thể đổi màu của nó trở lại.
:::

## Hai câu hỏi, theo thứ tự này {#sec:nap-two-questions}

Từ đây, bạn có một cách làm cho mọi phản ứng của một phân tử kích thích. Trước hết hãy hỏi: *về năng lượng, nó có thể không?* Hình vuông trả lời câu này. Sau đó hãy hỏi: *có đủ thời gian không?* Tích của một hằng số tốc độ và một thời gian sống trả lời câu này. Hai lần "có" nghĩa là ta sẽ thấy phản ứng ấy.

Câu thứ hai có ba tay nắm. Bạn có thể làm bước ấy nhanh hơn, bằng một đối tác tốt hơn. Bạn có thể đưa đối tác lại gần hơn hoặc lấy nhiều hơn. Hoặc bạn có thể lấy một phân tử sống lâu hơn. Tay nắm thứ ba là lí do các nhà hoá học yêu thích một muối mà bạn sẽ gặp ở mục 5.

Còn proton thì sao? Khi ánh sáng đã đi ra, phân tử là một base tối trong nước có pH 5, và đó không phải là dạng nó ưa thích. Nó nhận lại một proton. Vậy một ánh chớp có thể ném nhiều proton vào nước cùng một lúc rồi để chúng quay về, và các nhà hoá sinh dùng pyranine để tạo ra một cú nhảy pH như thế và theo dõi xem các proton làm gì [@hurley2021].

::: check chk:nap-enough-time
Trong @fig:nap-check-time, đường cong được vẽ cho một acid kích thích có thời gian sống 10 ns. P, Q và R là ba chất lỏng.

1. Trong chất lỏng nào, cuộc đua ngang nhau? Hãy đọc $k_\mathrm{PT}$ ở đó và so sánh nó với thời gian sống.
2. Trong chất lỏng R, bước ấy nhanh gấp một trăm lần trong Q. Phần kịp lúc lớn bao nhiêu?
3. Có người tìm được một phân tử thứ hai với cùng ba hằng số tốc độ ấy và một thời gian sống 1 ns. Ba phần của nó là bao nhiêu?
:::

::: figure fig:nap-check-time {fig=p9-08-check-enough-time width=1}
Cho @chk:nap-enough-time. Một acid tự nghĩ ra với thời gian sống 10 ns.
:::
