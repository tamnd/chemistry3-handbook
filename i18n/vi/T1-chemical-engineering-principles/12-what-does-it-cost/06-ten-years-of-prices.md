---
title: Mười một năm giá cả
source: content/T1-chemical-engineering-principles/12-what-does-it-cost/06-ten-years-of-prices.md
source_hash: 1d6f3bb5
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:cos-lab-question}

Ammonia được làm từ khí. Vậy khi khí đắt lên, ammonia cũng phải đắt lên. Trong những năm nào giá khí giải thích được giá ammonia, và trong những năm nào thì không?

Có hai cơ quan giữ các con số ấy, và cả hai đều cho không. Cục Khảo sát Địa chất Hoa Kỳ ghi lại giá ammonia mỗi năm, còn Eurostat hỏi những nơi dùng nhiều ở Liên minh châu Âu xem họ trả bao nhiêu tiền khí.

::: lab lab:cos-ammonia (Khí có giải thích được giá không?) {kind=data data=ammonia-and-gas}

Bạn làm việc với một bảng mười một năm. Làm trên giấy thì mất khoảng 45 phút, dùng bảng tính thì nhanh hơn. Bạn chỉ đọc, tính và vẽ.

Ammonia tính bằng đô la cho một tấn ngắn, đúng như trong nguồn. Khí của Hoa Kỳ tính bằng đô la cho một triệu đơn vị nhiệt Anh (Btu), và một triệu Btu là 1,055 GJ. Khí của Liên minh châu Âu tính bằng euro cho một gigajun, chưa có thuế, mỗi nửa năm một con số. Đây là năm trong mười một năm ấy.

| Năm | Ammonia, Hoa Kỳ, đô la cho một tấn ngắn | Khí, Hoa Kỳ, đô la cho một triệu Btu | Khí, châu Âu, nửa đầu năm, euro cho một GJ | Khí, châu Âu, nửa cuối năm, euro cho một GJ |
| ---: | ---: | ---: | ---: | ---: |
| 2019 | 232 | 2,60 | 5,86 | 4,66 |
| 2020 | 213 | 2,07 | 3,95 | 3,78 |
| 2021 | 578 | 4,12 | 5,65 | 13,62 |
| 2022 | 1070 | 6,63 | 21,92 | 29,55 |
| 2023 | 470 | 2,60 | 15,14 | 11,31 |

1. Trước khi tính: theo bạn, khí chiếm phần nào trong giá của một tấn? Hãy ghi một con số phần trăm.
2. Lấy năm năm này, hoặc cả mười một năm trong tệp `data/T1/ammonia-and-gas/extract/ammonia-and-gas.csv`. Đổi giá ammonia ra đô la cho một tấn, và giá khí Hoa Kỳ ra đô la cho một gigajun. Với khí châu Âu, lấy trung bình của hai nửa năm.
3. Một tấn ammonia cần 30 GJ. Tính xem lượng khí ấy tốn bao nhiêu, cho từng năm và ở cả hai nơi.
4. Với Hoa Kỳ, lấy tiền khí cho một tấn chia cho giá của một tấn. Bạn có phần của khí.
5. Vẽ hai đồ thị, cái này trên cái kia, cùng các năm: ở trên là giá ammonia, ở dưới là hai khoản tiền khí.
6. Với mỗi bước từ năm này sang năm sau, ghi "cùng tăng", "cùng giảm" hoặc "không cùng nhau", mỗi loại khí ghi một lần.

:::

## Kết quả ra sao?

::: figure fig:cos-data-prices {fig=t1-12-data-prices width=1}
Các con số của bài thực hành. Bên trái là giá một tấn ammonia ở Hoa Kỳ và phần khí ở trong đó. Bên phải là cùng lượng khí ấy ở Liên minh châu Âu, tính bằng euro. Nguồn: Cục Khảo sát Địa chất Hoa Kỳ [@usgsnitrogen2020; @usgsnitrogen2021; @usgsnitrogen2022; @usgsnitrogen2023; @usgsnitrogen2024; @usgsnitrogen2025; @usgsnitrogen2026] và Eurostat [@eurostatgas2026].
:::

| Năm | Ammonia, Hoa Kỳ, đô la cho một tấn | 30 GJ khí, Hoa Kỳ, đô la | Phần của khí, phần trăm | 30 GJ khí, châu Âu, euro |
| ---: | ---: | ---: | ---: | ---: |
| 2019 | 256 | 74 | 29 | 158 |
| 2020 | 235 | 59 | 25 | 116 |
| 2021 | 637 | 117 | 18 | 289 |
| 2022 | 1179 | 189 | 16 | 772 |
| 2023 | 518 | 74 | 14 | 397 |
| 2024 | 485 | 60 | 12 | 296 |
| 2025 | 496 | 98 | 20 | 317 |

*Chúng lên xuống cùng nhau.* Từ 2020 đến 2022, cả hai loại khí và ammonia đều tăng, và sau 2022 cả ba đều giảm. Đến đây thì ý ấy đúng.

*Nhưng ở Hoa Kỳ, độ lớn không khớp.* Khí ở đó đắt lên gấp ba, còn ammonia gấp năm. Năm 2022, khí cho một tấn tốn 189 đô la, mà một tấn mang về 1179. Giá khí của Hoa Kỳ không giải thích được điều đó.

*Loại khí kia có thể giúp.* Ở Liên minh châu Âu, khí cho một tấn trong năm ấy tốn 772 euro. Một nhà máy ở đó mà bán rẻ hơn thì lỗ theo từng tấn. Nhiều nhà máy đã dừng, ammonia trở nên khan hiếm, mà ammonia thì đi bằng tàu biển. Vậy có thể một người mua ở Texas đã trả một cái giá do khí của châu Âu làm nên. Điều này hợp với các con số. Các con số không chứng minh nó.

Đó là câu trả lời cho câu hỏi ở trang đầu chương, trong chừng mực chúng tôi trả lời được. Các nhà máy không thay đổi. *Giá* không phải là *chi phí* của nhà máy đã làm ra tấn ấy. Nó nằm gần chi phí của nhà máy đắt nhất mà người ta vẫn còn cần đến.

## Chắc đến đâu?

- 30 GJ là số tròn của chúng tôi cho mọi năm và mọi nhà máy. Nhà máy cũ cần nhiều hơn. Hãy lấy 36 GJ cho châu Âu rồi xem câu nào của bạn phải sửa.
- Giá ammonia năm 2025 là số ước tính của nguồn, còn giá khí của Hoa Kỳ thì ghi lại khi mỗi năm chưa kết thúc.
- Hai loại khí không có cùng một kiểu giá. Một bên là giá ở một nơi giao dịch. Bên kia là số mà những nơi dùng nhiều đã trả, kể cả theo những hợp đồng kí từ nhiều năm trước.
- Số trung bình của cả năm giấu đi nhiều điều. Giá khí châu Âu cao nhất vào mùa hè năm 2022.
- Ở đây đô la và euro đứng cạnh nhau. Trong những năm ấy, một euro đáng giá hơn một đô la một chút, hoặc gần bằng.
- Không con số nào được điều chỉnh theo lạm phát. Một đô la của năm 2015 mua được nhiều hơn một đô la của năm 2025.
- Mười một cặp số đi cùng nhau là một gợi ý, không phải một nguyên nhân. Mùa xuân năm 2022 có một cuộc chiến ở châu Âu, và trước đó là những năm đầu của một đại dịch. Cả hai làm xáo động nhiều thứ, không chỉ riêng khí.

*Điều mà cái bảng hoàn toàn không nói được.* Ai đã trả 1179 đô la? Tháng 9 năm 2022, nông dân ở Liên minh châu Âu trả tiền phân đạm nhiều hơn một năm trước 149 phần trăm [@eufertilisers2022]. Ai đã phải nghỉ việc, ở nhà máy nào, trong bao lâu? Và ai không có phân bón rồi thu hoạch ít hơn? Không có cột nào cho những người ấy. Một cuốn sổ giá cả cũng có đường bao, và họ đứng ở ngoài.

## Thay đổi một điều

Hãy nhìn năm 2023 và 2024. Khí của Hoa Kỳ rẻ như năm 2019 và 2020, mà ammonia đắt gấp đôi hồi đó. Hãy ghi hai lí do có thể có, và với mỗi lí do, ghi con số bạn sẽ tìm tiếp theo.
