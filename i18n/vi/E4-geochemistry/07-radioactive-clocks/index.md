---
title: Đồng hồ phóng xạ
source: content/E4-geochemistry/07-radioactive-clocks/index.md
source_hash: "5eacb73c"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:wcl-opening {fig=e4-07-opening-grain-in-a-sandstone width=1}
Một hòn đá từ cát của một con sông cổ, và một hạt trong đó được vẽ to hơn nhiều. Bên dưới là trục thời gian: hạt nằm gần một đầu, còn con sông đến sau rất lâu.
:::

Ở miền tây nước Úc có dãy Jack Hills. Ngày xưa, đá ở đó là cát và sỏi do nước chảy bồi lại. Nước đã cạn từ lâu. Cát đã thành đá cứng, và về sau còn nóng lên thêm nhiều lần.

Giữa các hạt thạch anh có những hạt nhỏ của một khoáng vật khác. Đó là zircon, $\ce{ZrSiO4}$. Trong đá granite, phần lớn hạt zircon rộng 0,1 đến 0,3 mm [@wikipediazircon2026]. Cát lắng lại vào khoảng 3000 triệu năm trước. Một trong các hạt zircon có tuổi 4404 triệu năm [@wikipediajackhills2026]. Nó già hơn hòn đá đang chứa nó, và già hơn mọi khối đá trên Trái Đất mà người ta từng định tuổi [@wikipediaoldestrocks2026].

Không ai nhìn thấy hạt này lớn lên. Nó có uranium, và có chì do uranium biến thành. Nhưng không ai ghi lại trong nó có gì vào ngày đầu tiên.

*Làm sao một hạt cát tự cho biết tuổi của mình?*

Bạn đã đọc đồng hồ phóng xạ ở Tập P10. Ở đó, lúc nào bạn cũng biết trước một điều gì đó về lúc ban đầu. Tấm vải lanh bắt đầu với carbon của không khí. Zircon bắt đầu mà không có chì, dung nham bắt đầu mà không có argon. Phần lớn khoáng vật không dễ dãi như thế. Ngay từ đầu trong chúng đã có nguyên tử con, và không ai nói được là bao nhiêu. Trong chương này, bạn vẫn định tuổi được chúng. Bí quyết là hỏi nhiều khoáng vật của cùng một hòn đá, và để chính chúng nói luôn về lúc ban đầu.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói mỗi con số tuổi là tuổi của sự kiện nào;
- giải thích vì sao một khoáng vật đã có sẵn nguyên tử con chỉ cho ra tuổi khi ta phải đoán, và nói cái đoán ấy phải trả giá bao nhiêu;
- vẽ một đường đẳng thời từ một bảng số, rồi đọc độ dốc, tỉ số ban đầu và tuổi từ đó;
- ghi tuổi kèm độ không đảm bảo, và nói đó là độ không đảm bảo nào;
- tính hai tuổi từ một hạt zircon, và nói hai tuổi khác nhau có nghĩa là gì;
- nêu những gì làm một chiếc đồng hồ mở ra, và xếp các đồng hồ theo mức độ dễ bị nhiệt đặt lại từ đầu;
- chọn đồng hồ cho một câu hỏi.

## Bạn đã sẵn sàng chưa?

1. Rubidium-87 có chu kì bán rã $4{,}97 \times 10^{10}$ năm. Mỗi năm bao nhiêu phần của nó phân rã? Xem @def:clk-decay-constant và @eq:clk-half-life.
2. Một hạt kín không có nguyên tử con lúc ban đầu. Hôm nay, cứ mỗi nguyên tử mẹ nó có một nguyên tử con. Bao nhiêu chu kì bán rã đã trôi qua? Xem @eq:old-daughter-to-mother.
3. Bạn kẻ một đường thẳng qua mười điểm. Phần dư là gì, và những điểm nào xoay đường thẳng mạnh nhất? Xem @def:fit-residual và @sec:fit-votes.
4. Trong bảng tuần hoàn, rubidium đứng dưới kali (potassium), còn strontium đứng dưới calcium. Khoáng vật nào chứa nhiều rubidium hơn: một mica có kali, hay một feldspar có calcium?

Đáp án: (1) $\ln 2/(4{,}97 \times 10^{10}) = 1{,}39 \times 10^{-11}$ của nó. (2) Một. (3) Phần dư là khoảng cách từ một điểm đến đường thẳng, đo theo chiều đứng. Các điểm ở hai đầu xoay đường thẳng mạnh nhất. (4) Mica, vì ion rubidium vào chỗ của ion kali.

## Dự đoán

Một khối granite đông đặc. Vào ngày đầu tiên, hai khoáng vật của nó có cùng tỉ số strontium-87 trên strontium-86. So với strontium của mình, một khoáng vật có nhiều rubidium gấp mười lần khoáng vật kia. Rubidium-87 phân rã thành strontium-87. Bạn vẽ mỗi khoáng vật thành một điểm: rubidium theo chiều ngang, tỉ số strontium theo chiều đứng. Bây giờ hãy chờ 300 triệu năm.

- **A.** Cả hai điểm lên cao như nhau, vì cả hai già như nhau. Đường thẳng qua chúng vẫn nằm ngang.
- **B.** Điểm có nhiều rubidium hơn lên cao hơn. Đường thẳng nghiêng đi, và nó vẫn gặp trục đứng ở đúng tỉ số cũ.
- **C.** Điểm có nhiều rubidium hơn lên cao hơn. Nhưng tỉ số cũ đã mất vĩnh viễn, nên phải biết nó từ một nguồn khác.

Hãy viết ra chữ cái bạn chọn và một lí do. @sec:wcl-the-line-turns sẽ trở lại câu này.
