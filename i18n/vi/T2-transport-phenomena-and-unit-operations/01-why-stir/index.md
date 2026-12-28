---
title: Vì sao phải khuấy?
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/index.md
source_hash: bc7ea99c
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:stw-opening-striped-glass {fig=t2-01-opening-striped-glass width=1}
Cùng một cái cốc, nhìn từ bên cạnh, bốn lần trong ba ngày. Nước đường nằm ở đáy, và các sọc sau cốc trông như bị bẻ cong ở chỗ nước ngọt chuyển sang nước trong. Không ai đụng vào cốc. Các độ cao là do tính ra.
:::

Rót nước đường xuống đáy cốc, rồi rót nước trong lên trên. Đặt cốc trước một tờ giấy có sọc chéo. Nước đường bẻ cong ánh sáng nhiều hơn nước trong. Vì thế các sọc trông như bị cong ở vùng nước ngọt chuyển sang nước trong, và bạn nhìn thấy đường leo lên như thế nào.

Bây giờ hãy đợi. Sau một giờ, mép trên của vùng cong lên được 2 mm. Sau một ngày là 1 cm. Sau ba ngày nó leo được bằng bề ngang ngón tay cái (@fig:stw-opening-striped-glass). Nước trong cốc sâu 8 cm, và phần lớn nước ở trên vẫn trong như ngày đầu.

Thế nhưng phân tử nào trong cốc cũng chuyển động, không lúc nào nghỉ. Trong không khí, các phân tử bay hàng trăm mét mỗi giây. Sao lại có thứ nhanh như thế mà chẳng đi đến đâu? Và nếu không ai khuấy, đường ở đáy cốc cần bao lâu mới lên đến mặt nước?

::: figure fig:stw-three-views-spreading {fig=t2-01-three-views-spreading width=1}
Cùng một giờ ấy, nhìn theo ba cách: điều bạn thấy, điều các phân tử làm, và điều đường cong nói. Đám đông là mô phỏng với một hạt giống cố định.
:::

Chương này trả lời bằng một đồng xu. Mỗi phân tử bước sang trái hoặc sang phải, và nó không có đích nào cả (@fig:stw-three-views-spreading). Một đám đông gồm những người đi như thế cứ rộng dần ra, và một công thức ngắn cho biết nhanh đến đâu. Có công thức ấy, bạn nói được đi hết bất kì quãng đường nào thì mất bao lâu. Chương nào của tập này cũng sẽ dùng đến nó.

::: figure fig:stw-look-here-first {fig=t2-01-look-here-first width=1}
Hãy nhìn vào đây trước. Một người đi, một đồng xu, hai mũi tên dài bằng nhau. Mọi điều trong chương này đều đi ra từ hình vẽ ấy.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được một phân tử làm gì, và một đám đông phân tử làm gì;
- ước lượng thời gian từ quãng đường, và quãng đường từ thời gian;
- tìm ra định luật Fick bằng cách đếm xem ai bước qua một vạch;
- đoán được trong chất khí, chất lỏng và chất rắn các chất toả ra nhanh đến đâu, sai không quá mười lần;
- nói được cái thìa làm gì, và kể một trường hợp khuấy cũng như không.

## Bạn đã sẵn sàng chưa?

1. Một phân tử nitơ trong phòng bạn bay với tốc độ khoảng 500 m/s. Trong một giây nó bay được tổng cộng bao xa?
2. Căn bậc hai của $10^{-8}$ là bao nhiêu, và bình phương của 0,3 là bao nhiêu?
3. Mười số đo có trung bình là 20 và độ lệch chuẩn là 2. Khoảng hai phần ba những số đo như thế nằm giữa hai số nào?

Đây là câu trả lời. Ở câu 1 là 500 m, với rất nhiều chỗ rẽ trên đường (@ex:gas-speeds). Ở câu 2 là $10^{-4}$ và 0,09. Ở câu 3 là 18 và 22 (@def:sca-standard-deviation). Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc hai khung sau.

> **Nhanh, và va chạm liên tục.** Ở nhiệt độ phòng, các phân tử không khí bay vài trăm mét mỗi giây. Cứ bay được khoảng một phần mười nghìn milimét là mỗi phân tử lại va vào một phân tử khác và rẽ sang hướng mới (@sec:hit-free-path).

> **Quả chuông có bề rộng.** Nhiều chuyện ngẫu nhiên nhỏ cộng lại cho một đường cong giống quả chuông (@mod:sca-bell). Khoảng 68 % các trường hợp nằm cách chỗ giữa không quá một độ lệch chuẩn, và khoảng 95 % nằm cách không quá hai độ lệch chuẩn.

## Chương này đứng ở đâu

::: figure fig:stw-map-of-part-one {fig=t2-01-map-of-part-one width=1}
Phần thứ nhất của tập này. Một lát mỏng, ba thứ đi qua nó, và năm chương. Chương này là chương màu xanh lục có đồng xu.
:::

Dòng si-rô, dòng nhiệt và dòng phân tử cùng theo một quy tắc (@fig:stw-map-of-part-one). Ta bắt đầu với các phân tử, vì ở đó bạn đếm được. Chương 2 lấy chính lát mỏng ấy cho sức đẩy của một lớp chất lỏng đang chảy, còn Chương 3 lấy nó cho nhiệt.

## Dự đoán

Một cốc trà đứng trên bàn, sâu 8 cm. Tất cả đường nằm trong một lớp mỏng ở đáy, đã tan hết. Trà đã nguội bằng nhiệt độ phòng, và không ai đụng vào cốc. Đến khi nào thì mặt trên *ngọt bằng một nửa* so với lúc cuối cùng?

- sau một giờ
- sau một ngày
- sau ba tuần
- sau một năm

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:stw-closed-cup, và đến lúc ấy bạn tự tính được.
