---
title: Dùng điện cực
source: content/A1-quantitative-analysis/12-electrodes-in-use/index.md
source_hash: ea7e24d1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:elc-opening {fig=a1-12-opening-two-readings width=1}
Một cốc nước chanh và một máy đo có điện cực cũ. Bên trái: vừa lấy ra khỏi ngăn kéo. Bên phải: sau hai dung dịch đệm. Hình vẽ, và các con số do chúng tôi đặt ra.
:::

Một máy đo đứng bên cạnh một cốc nước chanh. Que thuỷ tinh của nó nằm trong ngăn kéo từ mùa hè năm ngoái. Có người tráng que bằng nước, nhúng nó vào nước chanh và đọc được 2,9. Rồi một đồng nghiệp đi đến, lắc đầu và lấy hai cái chai nhỏ trên giá xuống. Chị nhúng que vào chai thứ nhất, vào chai thứ hai, vặn một cái gì đó, rồi lại nhúng nó vào nước chanh. Bây giờ vẫn cái máy ấy nói 2,4 (@fig:elc-opening). Không ai uống cốc nước chanh này nữa: từ lúc cái que được nhúng vào, nó là một mẫu.

Nửa đơn vị pH là gấp ba lần về lượng acid. Nước chanh không thay đổi. Cái que không thay đổi. Cái đã thay đổi là điều mà máy tin về cái que của nó.

Chuyện này phải làm bạn nghi ngờ. Máy đo không có lưỡi và không có chất màu nào. Nó có một quả cầu bằng thuỷ tinh mỏng, hai sợi dây và một ô cửa nhỏ có một con số. Nếu con số ấy phụ thuộc vào hai cái chai trên giá thì con số từ đâu mà có?

Còn một điều nữa đáng nghi. Trong một cốc được khuấy mà không ai chạm vào, một máy đo tốt đi từ 6,42 lên 6,43 rồi quay về. Trông như một dụng cụ cẩn thận. Nhưng 0,01 đơn vị là 2,3 phần trăm lượng acid. Một cái cân sai 2,3 phần trăm sẽ bị ném ra khỏi phòng thí nghiệm.

Vậy điện cực là một dụng cụ đo kì lạ. Nó làm việc trong máu, trong sữa và trong súp, nó không cần màu, nó không lấy gì ra khỏi cốc, và một cái que bao được mười luỹ thừa của mười về lượng acid. Thế mà mỗi số chỉ của nó là một lời đoán cần được giúp. Trong chương này bạn học cách giúp nó, và học cách nói sau đó con số tốt đến đâu.

Trong dải bảy động từ của Chương 1, chính điện cực làm việc *đo*. Hai cái chai làm việc *so sánh* (@fig:elc-look-here).

::: figure fig:elc-look-here {fig=a1-12-look-here-first width=1}
Hãy nhìn vào đây trước. Hai sợi dây dẫn đến máy đo. Trên cả quãng đường từ sợi này đến sợi kia, có một chỗ mà mẫu làm nên sự khác nhau. Hình vẽ.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói hai điện cực của một cặp làm gì, và cái nào đứng yên;
- biến các số chỉ trong hai dung dịch đệm thành một điểm 0 và một độ dốc, và dựa vào đó mà đánh giá một điện cực;
- biến một sai số tính bằng milivôn thành một sai số của nồng độ;
- tìm một điểm cuối từ những điểm nằm trước nó;
- chọn một điện cực cho bạc, calcium hoặc fluoride, và kể ra nó còn trả lời những ion nào khác.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Một pin và điện áp của nó* (P2, Chương 11). Hai nửa của một phản ứng ở hai chỗ, một sợi dây nối giữa chúng, và một cầu muối. Một vôn kế trên sợi dây cho biết các electron bị đẩy mạnh đến đâu (@def:ele-cell-voltage).

*Phương trình Nernst* (@law:ele-nernst). Ở 25 °C, khi thương số của một phản ứng thay đổi mười lần thì điện áp dịch đi 59,16 mV chia cho số electron.

*Hoạt độ* (@sec:act-ph). Trong nước muối, một ion được tính ít hơn nồng độ của nó. pH là $-\log_{10} a$, với $a$ là hoạt độ của ion oxonium.

*Vách đứng* của một đường cong chuẩn độ (Chương 5). Gần điểm cuối, pH chạy vọt lên, và trước đó là một đoạn dài gần như nằm ngang.

1. Một điện áp đi theo logarit của một nồng độ. Nồng độ tăng gấp đôi. Bạn nhân 59,16 mV với số nào?
2. pH giảm từ 6,0 xuống 5,7. Hoạt độ của oxonium tăng gấp mấy lần?
3. Bạn chuẩn độ 25,0 mL một acid yếu, và điểm cuối ở 20,0 mL. Ở 10,0 mL có gì đặc biệt?
4. Trong nước muối, ion nào được tính ít hơn, sodium hay calcium?

Đáp số là: 0,301, tức là 17,8 mV; 2,0; một nửa lượng acid đã được dùng hết, và pH ở gần $\mathrm{p}K_\mathrm{a}$; calcium, vì điện tích của nó được tính bằng bình phương.

## Dự đoán

Có người chuẩn độ một acid yếu bằng một base, ghi pH sau mỗi lần thêm và vẽ đường cong. Rồi cà phê đổ lên cuốn sổ, và trang cuối mất đi, đúng trang có vách đứng. Trang đầu có bảy điểm, và tất cả đều nằm ở đoạn gần như nằm ngang. Bạn có còn tìm được điểm cuối không? Nếu có thì tốt đến đâu: đến một mililít, hay đến một giọt?

Hãy viết ra câu trả lời của bạn. @sec:elc-gran làm việc này với bốn điểm.
