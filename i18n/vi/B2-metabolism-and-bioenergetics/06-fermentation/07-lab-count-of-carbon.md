---
title: Sản phẩm mà không ai đo
source: content/B2-metabolism-and-bioenergetics/06-fermentation/07-lab-count-of-carbon.md
source_hash: 3e608155
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba sự lên men có một lỗ hổng {#sec:fer-count-of-carbon}

Một phòng thí nghiệm cho ba loại tế bào lên men glucose khi không có oxygen. Người ta đo những gì đi ra. Lần nào cũng quên một sản phẩm. Bạn tìm ra được nó bằng một cây bút chì.

**Chưa có người nào làm thử.** Một tác tử AI đặt ra các khối lượng cho trang này và kiểm tra các tổng bằng một chương trình. Không có tế bào nào được dùng, và chưa có người nào làm hết bài này.

::: lab lab:fer-count-of-carbon (Tìm sản phẩm mà không ai đo) {kind=data data=three-fermentations}

Bạn cần giấy, bút chì và máy tính. Bài này không dùng chất nào, nên bạn không cần kính bảo hộ. Nó mất khoảng 40 phút.

*Số liệu.* Lần nào cũng có 1802 mg glucose, tức 10,0 mmol, đã mất đi. Các acid được ghi ở dạng acid, và mỗi khối lượng có thể sai khoảng 2 phần trăm.

| Tế bào | Những gì đo được, theo mg |
| --- | ---------------------- |
| A | acid lactic 893, CO₂ 446 |
| B | glycerol 371, ethanol 640, CO₂ 698 |
| C | acid acetic 1189, CO₂ 893 |

*Các con số giúp bạn.* Khối lượng mol theo g/mol, và số electron của mỗi phân tử trên đường đến CO₂:

| Sản phẩm | Khối lượng mol | Carbon | Electron |
| --- | ---: | ---: | ---: |
| acid lactic | 90,08 | 3 | 12 |
| ethanol | 46,07 | 2 | 12 |
| glycerol | 92,09 | 3 | 14 |
| acid acetic | 60,05 | 2 | 8 |
| CO₂ | 44,01 | 1 | 0 |
| hydrogen, H₂ | 2,016 | 0 | 2 |

1. Hãy đoán trước. Trong ba trường hợp, lỗ hổng ở đâu lớn nhất?
2. Đổi mỗi khối lượng thành mmol.
3. Cộng carbon lại và so với 60 mmol đã đi vào.
4. Cộng electron lại và so với 240 mmol đã đi vào.
5. Chia số electron thiếu cho số carbon thiếu. Sản phẩm nào khớp? Có bao nhiêu mmol?
6. Hãy nghi ngờ. Lấy khối lượng lớn nhất của trường hợp B cao thêm 2 phần trăm. Hai con số thiếu thay đổi bao nhiêu?

:::

## Chúng tôi tìm thấy gì {#sec:fer-count-found}

| Tế bào | Carbon thiếu | Electron thiếu | Electron cho mỗi carbon |
| --- | ---: | ---: | ---: |
| A | 20,1 mmol | 121 mmol | 6,0 |
| B | 4,3 mmol | 17 mmol | 4,0 |
| C | 0,1 mmol | 82 mmol | không có carbon |

- **A đã làm ra ethanol,** 10 mmol. Sáu electron cho mỗi nguyên tử carbon là con số của ethanol, và trong danh sách không sản phẩm nào khác có con số ấy. Vậy từ một glucose, các tế bào này làm ra lactate, ethanol và CO₂, mỗi thứ một.
- **C đã làm ra hydrogen,** 41 mmol. Không thiếu carbon, nhưng thiếu một phần ba số electron. Sản phẩm duy nhất không có carbon mà mang electron là H₂. Một chất khí mà không ai thu lại!
- **B là một cái bẫy.** Bốn electron cho mỗi nguyên tử carbon thì khớp với acid acetic, 2,1 mmol, *và* cả với acid lactic, 1,4 mmol. Sổ sách không phân biệt được hai chất, vì cả hai đều có công thức $(\ce{CH2O})_n$. Khi đặt ra trường hợp này, chúng tôi đã lấy acid acetic. Bạn không thể biết được điều đó.

Còn nghi ngờ thì sao? Ở trường hợp B, thêm 2 phần trăm CO₂ làm số carbon thiếu đổi từ 4,3 thành 4,0. Thêm 2 phần trăm ethanol làm số electron thiếu giảm từ 17 xuống 14. Một lỗ hổng nhỏ là hiệu của những con số lớn, và nó chịu sai số của tất cả chúng. Ở A và C, lỗ hổng lớn, và chúng đứng vững.

Ba trường hợp này có đúng điều mà định luật hứa: bạn thử được một danh sách sản phẩm mà không cần biết một enzyme nào. *Nếu các electron không khép lại thì có gì đó thiếu trong danh sách của bạn, chứ không phải thiếu trong tự nhiên.*
