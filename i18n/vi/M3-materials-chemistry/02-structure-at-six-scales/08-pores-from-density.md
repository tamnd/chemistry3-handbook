---
title: "Bài thực hành với số liệu: lỗ rỗng tính từ khối lượng riêng"
source: content/M3-materials-chemistry/02-structure-at-six-scales/08-pores-from-density.md
source_hash: 0e82a92c
translator: agent:vi-2026-12
reviewed_by: ""
---
Sáu khối nhỏ nằm trên bàn. Tất cả đều là alumina. Có người đã cân và đo chúng, rồi ngâm từng khối trong nước và cân lại. Bạn hãy tìm xem bao nhiêu phần của mỗi khối là chỗ trống, và khối nào hợp với việc nào. Có một dòng bị sai.

::: lab lab:spo-pores-from-density (Sáu khối trắng) {kind=data data=M3/grains-model}
**Câu hỏi.** Độ xốp của mỗi khối là bao nhiêu, và kích thước nào trong bảng chắc chắn là sai?

**Số liệu.** Mọi con số đều do chúng tôi nghĩ ra. Khối lượng riêng của alumina đặc là 3,987 g/cm³ [@wikipediaaluminiumoxide2026]. Cột cuối là khối lượng nước đã vào trong. Các kích thước được đọc với sai số 0,1 mm.

| Khối | Khối lượng (g) | Kích thước (mm) | Nước hút vào (g) |
| :-- | --: | :-- | --: |
| A | 7,90 | 20,0 × 20,0 × 5,0 | 0,00 |
| B | 8,64 | 30,0 × 20,0 × 4,0 | 0,20 |
| C | 12,00 | 25,0 × 25,0 × 8,0 | 1,95 |
| D | 15,15 | 40,0 × 10,0 × 10,0 | 0,02 |
| E | 22,60 | 50,0 × 50,0 × 2,0 | 0,01 |
| F | 6,73 | 15,0 × 15,0 × 15,0 | 0,10 |

1. Tính thể tích, khối lượng riêng và độ xốp của mỗi khối.
2. Có một kết quả không thể xảy ra. Đó là kết quả nào, và vì sao? Trong ba kích thước của khối ấy, kích thước nào dễ bị đọc sai nhất?
3. Tính độ xốp hở từ lượng nước, với khối lượng riêng 1,00 g/cm³. Phần còn lại là lỗ kín.
4. Hãy giao việc cho các khối: một cái lọc cho khí nóng, một khối nhẹ để giữ nhiệt, một cái ống không được rò. Khối nào hợp, và con số nào đã quyết định?
5. Độ xốp của khối A chắc đến mức nào, nếu mỗi kích thước có sai số 0,1 mm?
:::

## So sánh {#sec:spo-blocks-compare}

| Khối | Khối lượng riêng (g/cm³) | Độ xốp | hở | kín |
| :-- | --: | --: | --: | --: |
| A | 3,95 | 0,9 % | 0 % | 0,9 % |
| B | 3,60 | 9,7 % | 8,3 % | 1,4 % |
| C | 2,40 | 39,8 % | 39,0 % | 0,8 % |
| D | 3,79 | 5,0 % | 0,5 % | 4,5 % |
| E | 4,52 | không thể có | 0,2 % | |
| F | 1,99 | 50,0 % | 3,0 % | 47,0 % |

*Chỗ sai.* Khối E sẽ đặc hơn cả alumina không có một lỗ rỗng nào. Không độ xốp nào có thể âm. Cạnh mỏng là nghi can, vì ở đó một chút nhầm lẫn gây sai nhiều nhất. Nếu là 2,4 mm thay cho 2,0 mm thì khối lượng riêng là 3,77 g/cm³, và khối có 5,5 phần trăm lỗ rỗng. Nhưng đó chỉ là chúng tôi đoán. Việc đúng phải làm là đo lại khối E, chứ không ngồi ở bàn mà sửa bảng.

*Các công việc.* C là cái lọc: gần như mọi lỗ rỗng của nó đều hở. F là khối nhẹ: một nửa của nó là không khí, và không khí ấy bị nhốt kín. A và D có thể làm cái ống không rò. B trông gần đặc như D, vậy mà nó rò, vì các lỗ của nó hở. Chỉ nhìn độ xốp thì người ta đã xếp B và D vào một chỗ. Lần cân thứ hai đã tách chúng ra.

*Khối A.* Kích thước 5,0 mm có sai số 2 phần trăm. Vậy độ xốp là $0{,}9 \pm 2$ phần trăm, và khối này cũng có thể là đặc hoàn toàn.

*Điều mà bảng này không nói được.* Một lỗi làm cho khối trông *nhẹ hơn* thì không cho ra con số vô lí. Nếu kích thước của B bị sai, sẽ không ai thấy. Một dòng sai đã tự lộ ra. Điều đó không có nghĩa là năm dòng kia đều đúng.
