---
title: Bao nhiêu đất?
source: content/T3-green-chemistry/07-carbon-that-grows/06-how-much-land.md
source_hash: a75ff244
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần giấy, bút chì và máy tính bỏ túi. Các năng suất là số liệu của người khác, còn diện tích thì bạn tính.

**Dữ liệu.** Our World in Data có một trang với năng suất của nhiều loại cây trồng, theo từng quốc gia, cho từng năm kể từ 1961 [@owidcropyields2026]. Các con số đến từ Tổ chức Lương thực và Nông nghiệp Liên Hợp Quốc. Thư mục `data/T3/crop-yields` giữ một phần nhỏ của chúng trong một bảng: mía, củ cải đường và ngô, mỗi loại ở ba quốc gia và trên toàn thế giới.

::: lab lab:cgr-how-much-land (Bao nhiêu đất cho một triệu tấn?) {kind=data data=T3/crop-yields materials=none}

Một triệu tấn ethene là công việc của một nhà máy lớn trong một năm. Muốn có đủ nguyên liệu thì phải trồng trên bao nhiêu đất? Dùng @eq:cgr-hectares với $Y = 0{,}85$. Với tích của $s$, $w$ và $Y$, lấy 0,0390 cho mía, 0,0502 cho củ cải và 0,1765 cho ngô. Bạn cần khoảng 40 phút.

| Cây trồng | Quốc gia | Năng suất năm 1961, t/ha | Năng suất năm 2024, t/ha | Diện tích năm 1961, triệu ha | Diện tích năm 2024, triệu ha |
| --- | --- | ---: | ---: | ---: | ---: |
| mía | Brazil | 43,45 | 75,58 | | |
| mía | Ấn Độ | 45,59 | 78,95 | | |
| mía | Thái Lan | 31,75 | 55,28 | | |
| củ cải | Pháp | 36,84 | 79,18 | | |
| củ cải | Đức | 29,89 | 83,90 | | |
| củ cải | Ba Lan | 27,53 | 66,32 | | |
| ngô | Brazil | 1,31 | 5,43 | | |
| ngô | Nigeria | 0,81 | 2,03 | | |
| ngô | Hoa Kỳ | 3,92 | 11,25 | | |

: Bốn cột đầu lấy từ [@owidcropyields2026].

1. *Đoán trước đã.* Diện tích lớn nhất và nhỏ nhất của năm 2024 hơn kém nhau bao nhiêu lần: 2, 5 hay hơn 10?
2. Kiểm tra ba thừa số 0,0390; 0,0502 và 0,1765 bằng bảng ở @sec:cgr-fields-and-years.
3. Điền hai cột cuối. Diện tích cho một tấn tính bằng hecta cũng là diện tích cho một triệu tấn tính bằng triệu hecta. Vì sao?
4. Ruộng nào cần ít đất nhất vào năm 2024? Ruộng nào cần ít nhất vào năm 1961?
5. Với mỗi loại cây, chia diện tích lớn nhất của năm 2024 cho diện tích nhỏ nhất. Với loại cây nào thì *nơi trồng* quan trọng nhất?
6. Hàng nào đã tăng nhiều nhất kể từ 1961? Bạn nghĩ ra được những lí do nào? Còn cái gì có thể đã tăng cùng với năng suất mà không có trong bảng?
7. Mở tệp ra và xem các năm 2018 đến 2021. Tìm năm xấu nhất của mỗi hàng. Năm ấy nhà máy sẽ cần thêm bao nhiêu đất?
8. Có người viết: "Củ cải cần ít đất hơn mía." Hãy viết lại câu này sao cho bảng của bạn ủng hộ nó.

:::

## Bảng cho thấy điều gì {#sec:cgr-what-the-table-shows}

| Cây trồng | Quốc gia | Diện tích năm 1961, triệu ha | Diện tích năm 2024, triệu ha |
| --- | --- | ---: | ---: |
| mía | Brazil | 0,59 | 0,34 |
| mía | Ấn Độ | 0,56 | 0,32 |
| mía | Thái Lan | 0,81 | 0,46 |
| củ cải đường | Pháp | 0,54 | 0,25 |
| củ cải đường | Đức | 0,67 | 0,24 |
| củ cải đường | Ba Lan | 0,72 | 0,30 |
| ngô | Brazil | 4,32 | 1,04 |
| ngô | Nigeria | 6,99 | 2,79 |
| ngô | Hoa Kỳ | 1,45 | 0,50 |

Các diện tích của năm 2024 hơn kém nhau 11,7 lần. Trong cùng một loại cây, số lần ấy là 1,4 với mía, 1,3 với củ cải đường và 5,5 với ngô. Vậy chữ "ngô" nói được rất ít nếu bên cạnh không ghi quốc gia.

Hàng nào cũng tăng năng suất kể từ 1961, và ngô ở Brazil tăng nhiều nhất, gấp bốn lần. Ta nghĩ đến giống tốt hơn, nước tưới, máy móc và phân bón. Thứ cuối cùng quan trọng với chúng ta: một vụ mùa tăng gấp đôi nhờ phân bón gấp đôi thì không miễn phí. Bảng không biết gì về điều đó, và trong phần bài tập bạn sẽ tính một chất khí sinh ra từ nó.

Vào một năm xấu, các con số nhảy vọt. Năm 2020 Thái Lan sẽ cần 0,59 triệu hecta thay cho 0,34 vào năm 2018. Pháp cần 0,32 vào năm 2020, và 0,24 vào các năm 2018 và 2021. Một nhà máy không thể thuê thêm một phần ba đất vào tháng Tám. Nó mua đường từ nơi khác, và khi ấy mảnh ruộng của một người khác nằm trong bảng cân đối của nó.

Một câu công bằng là: "Ở ba quốc gia này và vào năm 2024, củ cải đường cần 0,24 đến 0,30 hecta cho một tấn ethene, còn mía cần 0,32 đến 0,46, nếu cả hai có phần đường như chúng tôi đã giả định." Câu ấy dài. Nó cũng là câu duy nhất đúng.
