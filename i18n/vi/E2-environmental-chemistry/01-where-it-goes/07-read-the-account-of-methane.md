---
title: Đọc cuốn sổ của methane
source: content/E2-environmental-chemistry/01-where-it-goes/07-read-the-account-of-methane.md
source_hash: 0c3e19e8
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập bài thực hành này trên giấy. Mọi con số trong bảng đầu tiên đều lấy từ bài báo của Saunois và cộng sự. Chưa có bạn đọc nào làm hết bài.

## Câu hỏi

Bạn có kiểm tra được bản cân đối của một chất khí cho cả Trái Đất, ngay trên bàn bếp, với một cây bút chì không? Bạn không cần phép đo nào của riêng mình. Gần bảy mươi nhà khoa học đã mở số liệu của họ cho mọi người, và một bản cân đối được lập ra là để kiểm tra.

Hãy viết ra trước khi bắt đầu: trong các nhóm sau, nhóm nào thải ra nhiều methane nhất? Đầm lầy và hồ, trang trại và chất thải, hay than, dầu và khí đốt? Và chỗ hở trong một cuốn sổ phải lớn đến đâu thì bạn thôi không tin cuốn sổ ấy nữa?

::: lab lab:wdg-methane-budget (Hãy tự cộng lấy) {kind=data data=methane-budget}

**Các con số.** Triệu tấn methane mỗi năm, trung bình cho các năm 2010 đến 2019. Trong ngoặc là nghiên cứu thấp nhất và cao nhất. "Từ dưới lên" là cộng từng nguồn một. "Từ trên xuống" là bắt đầu từ methane đo được trong không khí. Nguồn: Bảng 3 của Saunois và cộng sự [@saunois2025], CC BY 4.0. Các dòng này có trong `data/E2/methane-budget`.

| Dòng | Từ dưới lên | Từ trên xuống |
| --- | ---: | ---: |
| đất ngập nước, hồ và sông | 248 [159 đến 369] | 165 [145 đến 214] |
| các nguồn tự nhiên khác | 63 [24 đến 93] | 43 [40 đến 46] |
| nông nghiệp và chất thải | 211 [195 đến 231] | 228 [213 đến 242] |
| trong đó: bò và các vật nuôi khác | 112 [107 đến 118] | |
| trong đó: lúa | 32 [25 đến 37] | |
| trong đó: bãi rác và chất thải | 69 [56 đến 80] | |
| than, dầu và khí đốt | 120 [117 đến 125] | 115 [100 đến 124] |
| đốt gỗ và cây cỏ | 28 [21 đến 39] | 27 [26 đến 27] |
| **tổng các nguồn, như bài báo in** | 669 [512 đến 849] | 575 [553 đến 586] |
| bị phá huỷ trong không khí | 602 [496 đến 747] | 521 [485 đến 532] |
| đất hút vào | 31 [11 đến 49] | 35 |
| **tổng các lối thoát, như bài báo in** | 633 [507 đến 796] | 554 [520 đến 567] |
| **mức tăng trong không khí, đo được** | 20,9 [20,1 đến 21,7] | 20,9 |

**Việc của bạn.**

1. *Cộng.* Cộng năm nhóm nguồn ở cả hai cột. So sánh với tổng đã in.
2. *Khớp sổ.* Ở cả hai cột, lấy các nguồn trừ các lối thoát. So sánh với mức tăng.
3. *Tỉ lệ.* Phần nào trong tất cả các nguồn là do con người? Hãy lấy nông nghiệp và chất thải, than, dầu và khí đốt, và phần đốt. Làm ở cả hai cột. (Một phần của việc đốt là cháy tự nhiên, nên tỉ lệ của bạn hơi cao. Bài báo cho 358 và 369 Tg do con người.)
4. *Tìm chỗ hở.* Ở dòng nào hai cột khác nhau nhiều nhất? Chỗ khác nhau ấy có lớn hơn các khoảng trong ngoặc không?
5. *Bao lâu?* Trong những năm ấy, không khí chứa 5033 Tg. Hãy tính thời gian lưu từ mỗi tổng của các lối thoát.
6. *Đánh giá.* Hãy viết ba câu. Câu thứ nhất bắt đầu bằng "Ta biết rằng". Câu thứ hai bắt đầu bằng "Ta chưa biết". Câu thứ ba bắt đầu bằng "Muốn biết, tôi sẽ đo".

:::

## Chúng tôi tìm thấy gì

*Cộng.* Từ dưới lên, năm nhóm cho 670, và từ trên xuống cho 578. Các tổng đã in là 669 và 575. Những chênh lệch nhỏ này không phải là lỗi. Mỗi dòng đã được làm tròn, và mỗi dòng là trung bình của một bộ nghiên cứu khác. Một tổng khớp đến chữ số cuối cùng mới đáng ngờ hơn.

*Khớp sổ.* Từ dưới lên $669 - 633 = 36$, và từ trên xuống $575 - 554 = 21$. Mức tăng là 20,9. Cột thứ hai khớp vì được lập ra từ chính mức tăng. Cột thứ nhất lệch 15. Đó là hai phần trăm của 669, mà riêng khoảng của dòng lớn nhất đã rộng 210. Vậy cột thứ nhất gần khớp một phần là nhờ may.

*Tỉ lệ.* Từ dưới lên $211 + 120 + 28 = 359$ trên 669, tức 54 phần trăm. Từ trên xuống là 370 trên 575, tức 64 phần trăm. Vậy "khoảng 60 phần trăm methane là do con người" là một câu công bằng, còn "đúng 60 phần trăm" thì không.

*Chỗ hở.* Dòng của đất ngập nước, với 83. Hai khoảng trùng nhau từ 159 đến 214. Vậy hai cách tính không mâu thuẫn với nhau. Chúng chưa đủ tốt để mâu thuẫn.

*Bao lâu.* $5033/633 = 8{,}0$ năm, và $5033/554 = 9{,}1$ năm. Ngay cả thời gian methane ở lại, ta cũng chỉ biết với độ sai chừng một năm.

**Kết quả của bạn loại bỏ điều gì.** "Methane là do bò, phần còn lại không đáng kể." Bò và các vật nuôi khác cho 112 trên 669, một phần sáu. "Thiên nhiên thải ra nhiều hơn con người, nên ta làm gì cũng thế thôi." Ở cả hai cột, con người thải ra hơn một nửa.

**Nó không nói điều gì.** Bản cân đối là trung bình của mười năm và của cả Trái Đất. Nó không cho bạn biết về một trang trại, một đường ống hay một năm nào cả.
