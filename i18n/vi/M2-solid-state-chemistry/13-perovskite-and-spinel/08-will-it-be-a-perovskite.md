---
title: Bài thực hành với dữ liệu, nó có là perovskite không?
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/08-will-it-be-a-perovskite.md
source_hash: 67603fa4
translator: agent:vi-2026-12
reviewed_by: ""
---

Goldschmidt hỏi ba bán kính rồi đưa ra câu trả lời. Bây giờ bạn là người vạch ra các giới hạn. Hai mươi oxide đang chờ, và chất nào cũng đã có người đo.

::: lab lab:pvk-tolerance (Nó có là perovskite không?) {kind=data data=M2/tolerance}
**Câu hỏi.** Những giới hạn nào của thừa số dung sai phân loại hai mươi oxide tốt nhất, và với các chất khác, giới hạn của bạn đáng giá đến đâu?

**Dữ liệu.** Hai mươi chất này do chúng tôi chọn từ 576 chất rắn trong một bài báo năm 2019 [@bartel2019]. Các bán kính là những bán kính mà các tác giả đã dùng, từ bảng của Shannon. "Có" nghĩa là người ta đã tìm thấy chất này với cấu trúc perovskite, thẳng hoặc nghiêng.

| Số | Oxide | Tìm thấy | Số | Oxide | Tìm thấy |
| --: | ------ | ---- | --: | ------ | ---- |
| 1 | MgSiO₃ | có | 11 | SrGeO₃ | có |
| 2 | MgGeO₃ | không | 12 | SrTiO₃ | có |
| 3 | MgTiO₃ | không | 13 | SrSnO₃ | có |
| 4 | CaSiO₃ | có | 14 | SrZrO₃ | có |
| 5 | CaGeO₃ | có | 15 | SrCeO₃ | có |
| 6 | CaTiO₃ | có | 16 | BaSiO₃ | không |
| 7 | CaSnO₃ | có | 17 | BaGeO₃ | không |
| 8 | CaZrO₃ | có | 18 | BaTiO₃ | có |
| 9 | BaCeO₃ | có | 19 | BaSnO₃ | có |
| 10 | SrSiO₃ | không | 20 | BaZrO₃ | có |

| Ion | Bán kính, pm | Ion | Bán kính, pm |
| ------ | -----: | ------ | -----: |
| Mg²⁺ (8 hàng xóm) | 89 | Si⁴⁺ | 40 |
| Ca²⁺ (12) | 134 | Ge⁴⁺ | 53 |
| Sr²⁺ (12) | 144 | Ti⁴⁺ | 60 |
| Ba²⁺ (12) | 161 | Sn⁴⁺ | 69 |
| O²⁻ | 140 | Zr⁴⁺ | 72 |
| | | Ce⁴⁺ | 87 |

Shannon không có giá trị nào cho magnesium với mười hai hàng xóm, nên các tác giả lấy giá trị cho tám. Với titanium, họ làm tròn 60,5 thành 60.

**An toàn.** Đây là công việc với một cái bảng và một cây bút chì. Các hợp chất của barium tan được thì độc, và không ai cần đến chất rắn nào trong số này để làm bài.

**Làm như sau.**

1. Tính thừa số của cả hai mươi chất bằng @eq:pvk-tolerance. Bảng tính thì tiện, nhưng bút chì là đủ.
2. Vẽ một trục từ 0,80 đến 1,20. Đặt từng oxide lên đó, dấu đặc cho "có" và dấu rỗng cho "không".
3. Chọn hai giới hạn phân loại hai mươi chất tốt nhất có thể. Ghi chúng ra.
4. Đếm số lần trúng của các giới hạn của bạn. Rồi đếm số lần trúng của các giới hạn 0,825 và 1,059 của bài báo.
5. Quy tắc "lúc nào cũng có" trúng bao nhiêu lần?
6. Bây giờ là câu hỏi quan trọng. Bài báo có 369 oxide. Trên tất cả chúng, giới hạn của bạn sẽ tốt hơn hay kém hơn giới hạn của bài báo? Viết ra một phỏng đoán và một lí do trước khi đọc tiếp.

**Bạn ghi lại gì.** Một bảng có hai mươi thừa số, hình vẽ của bạn, các giới hạn của bạn, ba con số về số lần trúng, và phỏng đoán ở bước 6.
:::

## Chúng tôi tìm thấy gì {#sec:pvk-lab-limits}

Hãy che phần này lại cho đến khi bạn viết xong phỏng đoán.

| Oxide | $t_\mathrm{G}$ | | Oxide | $t_\mathrm{G}$ | |
| ------ | -----: | ---- | ------ | -----: | ---- |
| MgTiO₃ | 0,810 | không | CaGeO₃ | 1,004 | có |
| MgGeO₃ | 0,839 | không | SrTiO₃ | 1,004 | có |
| SrCeO₃ | 0,885 | có | BaZrO₃ | 1,004 | có |
| MgSiO₃ | 0,900 | có | BaSnO₃ | 1,018 | có |
| CaZrO₃ | 0,914 | có | SrGeO₃ | 1,041 | có |
| CaSnO₃ | 0,927 | có | BaTiO₃ | 1,064 | có |
| BaCeO₃ | 0,938 | có | CaSiO₃ | 1,076 | có |
| SrZrO₃ | 0,947 | có | BaGeO₃ | 1,103 | không |
| SrSnO₃ | 0,961 | có | SrSiO₃ | 1,116 | không |
| CaTiO₃ | 0,969 | có | BaSiO₃ | 1,182 | không |

*Bước 3 và 4.* Những giới hạn như 0,85 và 1,09 phân loại cả hai mươi chất mà không sai chất nào. Giới hạn của bài báo sai ba chất: MgGeO₃, BaTiO₃ và CaSiO₃. Vậy giới hạn của bạn tốt hơn, 20 so với 17?

*Bước 5.* "Lúc nào cũng có" trúng 15 trong 20 lần.

*Bước 6.* Chúng tôi đem 0,85 và 1,09 thử trên cả 369 oxide. Chúng đúng với 282 chất, còn giới hạn của bài báo đúng với 305. Trên cả 576 chất rắn thì là 416 so với 425.

Vậy quy tắc hoàn hảo của bạn lại là quy tắc kém hơn. Vì sao? Bạn đặt các giới hạn *sau khi* đã thấy hai mươi chất. Với hai con số tự do và một hàng hai mươi điểm thì trúng hết là chuyện dễ. Một quy tắc cho thấy giá trị của nó ở những chất mà nó chưa thấy. Đây là câu có ích nhất của bài thực hành này, và nó đúng cho mọi quy tắc trong mọi ngành khoa học.

*Hãy nhìn những chất bị loại.* Ba trong năm chất không phải perovskite có silicon hoặc germanium (gecmani) cùng với một ion lớn: thừa số trên 1,1. Hai chất còn lại có magnesium, ion A nhỏ nhất. Trong danh sách không có carbonate (cacbonat) hay borate (borat) nào. Chúng tôi chọn hai mươi chất từ những họ mà thừa số làm việc tốt. Trên 369 oxide, nó đúng 83 phần trăm.

*Còn một cái bẫy nữa.* MgSiO₃ và CaSiO₃ ghi là "có", vậy mà không hòn đá nào ngoài vườn là perovskite. Chúng có cấu trúc này dưới áp suất ở sâu trong Trái Đất (@sec:pvk-under-your-feet). "Tìm thấy với cấu trúc này" không nói là ở áp suất nào.

Chưa có người nào làm bài thực hành này với chương sách trong tay.
