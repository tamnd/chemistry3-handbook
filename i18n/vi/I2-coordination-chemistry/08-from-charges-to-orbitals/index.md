---
title: Từ điện tích đến orbital
source: content/I2-coordination-chemistry/08-from-charges-to-orbitals/index.md
source_hash: c4f5914d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mlo-opening {fig=i2-08-opening-two-orders width=1}
Sáu phối tử quanh chromium. Bên trái là thứ tự mà điện tích đoán trước, bên phải là thứ tự đo được [@libretextscrystalfield2022; @libretextslancashire2023]. Hãy đi theo hai đường đậm.
:::

Hãy tưởng tượng một cuộc thi. Phối tử nào đẩy hai kệ của chromium ra xa nhau nhất thì được giải.

Fluoride ra vạch xuất phát đầu tiên. Nó nhỏ nên đến được sát kim loại, và nó có trọn một điện tích âm. Rồi carbon monoxide đến. Nó chẳng có điện tích nào, và cặp electron tự do của nó lười đến mức hầu như không chất nào phản ứng với nó. Trong mô hình của Chương 4, phối tử là một điện tích điểm, và điểm càng gần, điện tích càng lớn thì khe càng rộng. Vậy chưa ai chạy mà kết quả đã rõ.

Rồi người ta đo. Fluoride đạt $\qty{16050}{cm^-1}$. Carbon monoxide đạt 34 150. Kẻ được tin tưởng nhất đã thua, thua hơn hai lần.

*Các điện tích sai ở đâu?*

Trước hết phải công bằng với fluoride. Cuộc thi ấy chưa sòng phẳng. Fluoride được đo với chromium(III), còn carbon monoxide với chromium(0), vì carbon monoxide chỉ thích những kim loại có điện tích thấp. Mà kim loại cũng góp phần, như Chương 5 đã cho thấy. Vậy ta lấy một cặp khác, fluoride và cyanide. Cả hai có điện tích 1−, cả hai đứng quanh chromium(III), và cyanide còn đứng xa hơn. Kết quả là 16 050 và 26 600. Cùng một kim loại, và fluoride lại thua.

Vậy các điện tích điểm sai đúng vào chỗ ta hỏi chúng một con số. Trong chương này, ta coi các phối tử là chính chúng. Chúng không phải là những cái điểm. Chúng là ion và phân tử có đám mây electron riêng, và các đám mây ấy có thể xen phủ với đám mây của kim loại. Từ chuyện hydrogen, bạn đã biết khi đó có gì: hai sóng đi vào, hai orbital đi ra, một thấp hơn và một cao hơn. Ta không cần gì thêm. Ta sẽ dùng đúng một quy tắc ấy cho chín đám mây của kim loại và sáu đám mây của các phối tử. Cuối chương, hai kệ lại đứng đó, và khe giữa chúng có một ý nghĩa mới.

Có thể bạn đã thấy bức hình thu được, một cái thang có nhiều bậc và những chữ nhỏ. Nhiều người học thuộc nó vào tối trước ngày thi. Xin bạn đừng làm thế. Ta sẽ dựng nó trong ba bước, và bước nào cũng trả lời cùng một câu hỏi ngắn: đám mây này có khớp với đám mây kia không?

## Mục tiêu

Sau chương này, bạn có thể:

- nhìn các dấu mà nói được một đám mây của phối tử và một đám mây của kim loại có khớp nhau không;
- tìm bạn ghép cho từng đám mây của kim loại, và nói vì sao ba đám mây d không có bạn ghép nào;
- vẽ cái thang của một phức có sáu phối tử và xếp electron vào đó;
- nói phối tử cho π và phối tử nhận π làm gì với kệ dưới, và nhờ đó giải thích dãy phối tử ở Chương 5;
- tính khe từ hai con số của một phối tử, và nói hai con số ấy không cho biết được điều gì;
- chọn một trong hai mô hình cho một câu hỏi cho trước.

## Bạn đã sẵn sàng chưa?

Bạn cần ba điều.

*Hai orbital cho ra hai orbital.* Khi hai sóng cùng dấu gặp nhau, chúng cộng lại, và có một orbital năng lượng thấp hơn. Khi trái dấu, chúng triệt tiêu nhau ở giữa, và có một orbital năng lượng cao hơn (@fig:mag-waves-add-or-cancel). Hai mức càng gần nhau và hai đám mây xen phủ càng tốt thì các mức dời đi càng nhiều (@sec:eig-unequal).

*Khớp về đối xứng.* Nếu một nửa đám mây gặp dấu cộng, nửa kia gặp dấu trừ theo đúng cách như thế, thì hai phần triệt tiêu nhau. Khi đó chẳng có gì xảy ra cả, dù hai đám mây gần nhau đến đâu. Bạn đã thấy điều này với một đám mây p bên cạnh liên kết ở @fig:mag-sigma-pi-turn. Chương 10 của Tập F7 sẽ biến nó thành một phương pháp. Ở đây đôi mắt bạn là đủ.

*Dãy phối tử.* Chloride, fluoride, nước, ammonia, en, cyanide, carbon monoxide: theo thứ tự này, khe tăng dần (@def:hue-spectrochemical-series).

1. Hai orbital cao bằng nhau xen phủ. Có mấy orbital đi ra?
2. Bốn electron vào hai orbital ở câu 1. Có được lợi gì không?
3. Chromium(III) có mấy electron d, và chúng ở kệ nào?
4. Trên cùng một kim loại, nước hay ammonia cho khe rộng hơn?

Câu trả lời là: hai; không, orbital trên lấy đi ít nhất là bằng những gì orbital dưới cho; ba, tất cả ở kệ dưới; ammonia.

## Dự đoán

Lá cỏ $\mathrm{d}_{xy}$ nằm giữa các trục. Một phối tử trên trục *x* mang đến một đám mây tròn có dấu cộng. Hai đám mây xen phủ nhau nhiều đến đâu?

- nhiều, vì phối tử ở gần
- ít, vì phối tử chỉ chạm vào mép lá
- bằng không

Hãy viết lựa chọn của bạn ra, kèm một câu nêu lí do. @sec:mlo-nobody có câu trả lời.
