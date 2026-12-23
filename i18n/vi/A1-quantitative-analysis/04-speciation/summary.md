---
title: Tóm tắt
source: content/A1-quantitative-analysis/04-speciation/summary.md
source_hash: 8e7da86e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên nhãn vẫn ghi "citric acid". Bây giờ bạn đọc nó như tên chung của bốn loại hạt, và pH cho biết mỗi loại có bao nhiêu. Trong nước chanh ở trang đầu, phần lớn còn nguyên; trong máu, gần như tất cả không còn proton nào; và cái ấm đun nước thì ở đâu đó giữa hai đầu. @fig:spc-summary có con đường đi từ cái tên đến con số.

::: figure fig:spc-summary {fig=a1-04-summary-four-lines width=1}
Bốn câu hỏi, luôn theo thứ tự này. Các con số thuộc về citric acid. Thanh là cho pH 5. Các cuốn sổ và chỗ cắt là cho nước chanh có soda, 0,050 mol/L acid và 0,020 mol/L sodium.
:::

- *Chất là thứ mà ai đó đã cân. Dạng là thứ đang bơi trong nước* (@def:spc-speciation).
- *Cái thang cho mọi tỉ phần.* Hãy bắt đầu bằng 1, nhân với $10^{\mathrm{pH} - \mathrm{p}K_i}$ ở mỗi bậc, rồi chia cho tổng (@der:spc-shares).
- *Các tỉ phần cộng lại bằng một* (@law:spc-shares-add-to-one). Phép kiểm tra này cần, nhưng chưa đủ. Hãy nhìn cả hằng số gần nhất.
- *Một con số cho cả đám đông:* điện tích trung bình $\bar{z}$ cho biết trung bình một phân tử đã mất bao nhiêu proton (@def:spc-mean-charge).
- *Vật chất:* thứ đã được cân thì vẫn ở đó, trong mọi dạng của nó gộp lại (@sec:spc-mass).
- *Điện tích:* cộng và trừ bằng nhau, và một ion có hai điện tích được tính hai lần (@law:spc-charge-balance).
- *Nước cũng cho.* Lần nào cũng hãy viết $K_\mathrm{w}/h$ ra (@sec:spc-water-gives).
- *Một dòng cho mọi hỗn hợp,* và một pH thoả mãn nó. Mười lần chia đôi tìm ra pH ấy đến 0,01 (@eq:spc-line, @sec:spc-halving).
- *Công thức gần đúng có một tấm bản đồ.* Nó thất bại khi acid mạnh so với nồng độ của mình, và khi acid loãng hay yếu đến mức nước cũng đáng kể (@sec:spc-short-fails).
- *Trên giấy với các logarit, acid là một cái góc có những cánh thẳng,* và một pH là một chỗ cắt (@der:spc-straight-lines, @sec:spc-read-crossing).

## Cái gì hỏng, và cái gì giúp được

| Cái gì hỏng | Cái gì giúp được |
| --- | --- |
| "Trong đó có citric acid", vậy trong đó có $\mathrm{H_3Cit}$ | hỏi pH, rồi hỏi các tỉ phần |
| Cân bằng điện tích thiếu hệ số 2 hoặc 3 của một ion | viết điện tích dưới mỗi ion trước khi cộng |
| Hệ số đứng trong cân bằng vật chất | sổ vật chất đếm hạt, sổ điện tích đếm điện tích |
| Một acid loãng có pH 8 | acid không bao giờ biến nước thành base: hãy đưa nước vào cân bằng |
| Một hàng tỉ phần cộng lại được 100 mà vẫn sai | bạn đang ở phía nào của hằng số gần nhất? |
| "Acid yếu" bị đọc thành "phân tử còn nguyên" | ai đã tạo ra pH, acid này hay chất khác? |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $h$ | nồng độ của $\ce{H3O+}$ chia cho 1 mol/L, không có đơn vị | @sec:spc-ladder |
| $\alpha_i$ | tỉ phần của dạng đã mất $i$ proton, không có đơn vị | @der:spc-shares |
| $\bar{z}$ | số proton trung bình mà một phân tử đã mất, không có đơn vị | @def:spc-mean-charge |
| $c_\mathrm{T}$ | nồng độ tổng của một acid trong mọi dạng của nó, mol/L | @sec:spc-mass |
| $K_\mathrm{w}$ | hằng số của nước, $10^{-14}$ ở 25 °C | @sec:spc-water-gives |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời sau một ngày. Mục để xem lại ghi trong ngoặc.

1. Một cái chai ghi "0,1 mol/L phosphate". Bây giờ bạn biết gì, và không biết gì? (@sec:spc-substance-form)
2. Ở pH nào thì hai dạng cạnh nhau phổ biến như nhau? (@sec:spc-four-curves)
3. Trong cuốn sổ nào thì $\ce{CO3^2-}$ được tính hai lần, và vì sao trong cuốn kia thì không? (@sec:spc-charge)
4. Vì sao dòng đầy đủ có một đáp số chứ không phải hai? (@sec:spc-one-answer)
5. Bạn đẩy dải giấy xuống một đơn vị. Bạn đã làm gì với dung dịch? (@sec:spc-sheet-and-strip)
