---
title: Sự phát sáng
source: content/P9-photochemistry/03-the-glow/index.md
source_hash: 152d40f1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:glo-opening {fig=p9-03-opening-in-and-out width=1}
Một bàn tay trên một bánh xe màu, và một cái đèn sau một bức tường. Bạn xoay bánh xe, và đèn sáng hoặc không sáng. Màu của nó thì giữ nguyên.
:::

Hãy tưởng tượng một cái hộp có một bánh xe ở bên ngoài. Bánh xe có đủ các màu của cầu vồng, và bạn được xoay tuỳ thích. Màu tím đi vào. Màu lục đi ra. Bạn xoay sang xanh lam, và đi ra vẫn chính màu lục ấy, mạnh hơn một chút. Bạn xoay sang vàng, và cái hộp tối đi.

Những cái hộp như thế có thật, và chúng bé tí. Mỗi cái là một protein, một cái thùng dài bốn phần triệu milimét với một chất màu ở giữa. Một trong những cái đầu tiên được tìm thấy trong một con sứa [@wikipediagfp2026]. Ngày nay có cả một gia đình. Chúng ta mang ba thành viên của gia đình ấy đi suốt chương này. Một cái phát sáng xanh lam, một cái phát sáng lục và một cái phát sáng vàng.

Cả ba đều làm hai điều lạ. Thứ nhất, ánh sáng đi ra luôn *đỏ hơn một chút* so với ánh sáng đi vào tốt nhất. Thứ hai, nếu bạn vẽ cả hai loại ánh sáng thành đường cong, hai đường cong trông như một khuôn mặt và hình của nó trong gương. Không ai đặt một tấm gương vào cái thùng cả.

*Bạn được chọn màu đi vào. Bạn không được chọn màu đi ra. Vậy ai chọn?*

Chương 2 đã đếm xem một phân tử kích thích trở thành gì: một phần phát sáng, phần còn lại thì không. Chương này đi theo phần phát sáng. Nó hỏi photon có màu gì, và phân tử chờ được bao lâu trước khi cho photon đi. Bạn sẽ thấy rằng một đường cong trên giấy, đường hấp thụ, biết câu trả lời cho cả hai câu. Không chính xác hoàn toàn, nhưng sát hơn người ta tưởng.

## Mục tiêu

Sau chương này bạn có thể:

- dùng hai lần nguội ngắn để giải thích vì sao sự phát sáng đỏ hơn ánh sáng đã gây ra nó, và nói bao nhiêu năng lượng ở lại;
- đọc hình dạng của sự phát sáng từ một đường hấp thụ, và nói khi nào cách này không dùng được;
- nói vì sao màu đi vào làm thay đổi độ mạnh của sự phát sáng mà không làm thay đổi màu của nó, và nêu các ngoại lệ;
- từ một phổ, ước lượng xem một phân tử có thể phát sáng nhanh đến đâu;
- nói vì sao một chất màu có hai màu trong hai chất lỏng, và vì sao một chất màu lỏng lẻo thì tối.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Các hạt nhân đứng yên.* Một electron nhảy nhanh đến mức các hạt nhân đứng yên. Vì vậy mũi tên của ánh sáng đi thẳng đứng lên, và nó thường kết thúc ở một bậc cao hơn của sự rung (@sec:fcp-lands). Mỗi vạch mạnh đến đâu là tuỳ sự xen phủ của hai đám mây (@law:fcp-overlap).

*Cuộc đua.* Một phân tử kích thích có nhiều lối ra, mỗi lối có một hằng số tốc độ. Phần của sự phát sáng là $\Phi_\mathrm{f} = k_\mathrm{f}\tau$, trong đó $\tau$ là thời gian sống. Chương 2 nói đầy đủ về điều này, và @sec:glw-clock có cái nhìn đầu tiên.

*Số sóng.* Số sóng là một chia cho bước sóng, và nó lớn lên cùng nhịp với năng lượng (@def:wlt-term-value). Có $10^7$ nm trong một xentimét, nên 500 nm là $10^7/500 = 20\,000$ cm⁻¹.

*Năng lượng của ánh sáng.* Một mol photon có bước sóng $\lambda$ mang năng lượng $119\,627\ \mathrm{kJ\,nm/mol}$ chia cho $\lambda$ (@law:lin-photon).

1. Ánh sáng nào có nhiều năng lượng hơn cho mỗi photon, 450 hay 600 nm? Với một mol thì là bao nhiêu?
2. Viết 400 nm và 625 nm thành số sóng.
3. Một chất màu có $k_\mathrm{f} = 2 \times 10^{8}\ \mathrm{s^{-1}}$ và thời gian sống 3 ns. Phần nào của các phân tử kích thích của nó phát sáng?
4. Thung lũng trên của một phân tử dời sang một bên. Mũi tên của ánh sáng kết thúc ở bậc thấp nhất hay ở cao hơn?

Các câu trả lời là: 450 nm, với 266 so với 199 kJ; 25 000 và 16 000 cm⁻¹; 0,6; phần lớn là ở cao hơn.

## Dự đoán

Một chất màu nhận ánh sáng tím, và nó cũng nhận ánh sáng xanh lam. Chúng ta gửi ánh sáng tím đến nó và nhìn sự phát sáng. Rồi chúng ta gửi ánh sáng xanh lam.

1. Sự phát sáng nào xanh hơn: lần thứ nhất, lần thứ hai, hay không lần nào?
2. Một chất màu thứ hai nhận ánh sáng mạnh gấp mười lần chất thứ nhất ở mọi màu. Trong hai chất, khi đã bị kích thích, chất nào cho photon của nó đi sớm hơn? Hay là không biết được?

Hãy viết các câu trả lời của bạn ra, và bạn chắc đến đâu, từ 0 đến 100. Mục 3 bàn về câu thứ nhất, và Mục 4 bàn về câu thứ hai.
