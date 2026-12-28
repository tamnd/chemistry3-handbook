---
title: Thực hành số liệu, có là bán kính hay không
source: content/M2-solid-state-chemistry/04-filling-the-holes/08-radii-or-not.md
source_hash: 72389715
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu các ion là những quả bóng thì khoảng cách nào cũng là tổng của hai bán kính. Bạn thử điều này với mười lăm tinh thể. Vài tinh thể sẽ không chịu theo, và đáng xem đó là những ai.

::: lab lab:hol-radii-or-not (Có là bán kính hay không) {kind=data data=M2/distances-and-radii}
**Câu hỏi.** Ở những tinh thể nào thì khoảng cách giữa hai hàng xóm là tổng các bán kính, và những tinh thể còn lại có gì chung?

**Dữ liệu.** Các khoảng cách được tính từ mười lăm tệp của Crystallography Open Database. Số ở cột thứ hai là số của tệp. Nguồn được ghi trong phần ghi chú của chương này.

| Tinh thể | Tệp | Hàng xóm của kim loại, của X | Khoảng cách, pm |
| ---------------- | -------: | ------: | -----: |
| Li₂O | 4121514 | 4, 8 | 199,8 |
| MgO | 9008671 | 6, 6 | 210,6 |
| CaO | 9008605 | 6, 6 | 240,5 |
| TiO₂, rutile | 9004141 | 6, 3 | 195,9 |
| NaF | 9007457 | 6, 6 | 231,7 |
| KF | 9008652 | 6, 6 | 267,4 |
| CaF₂ | 2300449 | 8, 4 | 236,6 |
| NaCl | 9003308 | 6, 6 | 282,0 |
| KCl | 9003112 | 6, 6 | 314,4 |
| KI | 9008654 | 6, 6 | 353,3 |
| ZnS | 9000107 | 4, 4 | 234,2 |
| CdS | 9008862 | 4, 4 | 253,2 |
| AgBr | 9008596 | 6, 6 | 288,7 |
| AgI | 1529745 | 4, 4 | 281,7 |
| CdI₂ | 9009138 | 6, 3 | 298,5 |

Trong rutile, CdS và AgI, các khoảng cách từ một ion kim loại không bằng nhau cả, và bảng ghi số trung bình. Các bán kính lấy từ bảng của Shannon [@shannonpymatgen2023; @shannoncompiled2026]. Số trong ngoặc là số hàng xóm.

| Ion | Bán kính, pm |
| ------ | ------------------------- |
| Li⁺ | 59 (4); 76 (6) |
| Na⁺; K⁺ | 102 (6); 138 (6) |
| Mg²⁺ | 72 (6) |
| Ca²⁺ | 100 (6); 112 (8) |
| Ti⁴⁺ | 60,5 (6) |
| Zn²⁺ | 60 (4); 74 (6) |
| Cd²⁺ | 78 (4); 95 (6) |
| Ag⁺ | 100 (4); 115 (6) |
| O²⁻ | 136 (3); 138 (4); 140 (6); 142 (8) |
| F⁻ | 130 (3); 131 (4); 133 (6) |
| S²⁻; Cl⁻ | 184 (6); 181 (6) |
| Br⁻; I⁻ | 196 (6); 220 (6) |

Với bốn ion cuối, bảng chỉ có giá trị ứng với sáu hàng xóm. Hãy dùng nó cho mọi tinh thể.

**An toàn.** Bài này làm với một cái bảng và một cây bút chì. Các hợp chất của cadmium thì độc, và không ai cần đến chất rắn ấy ở đây.

**Cách làm.**

1. Với mỗi tinh thể, chọn hai bán kính ứng với đúng số hàng xóm, rồi cộng lại.
2. Tính độ lệch theo phần trăm: khoảng cách trừ tổng, chia cho tổng.
3. Vẽ khoảng cách theo tổng. Kẻ thêm đường thẳng mà trên đó hai số bằng nhau.
4. Đánh dấu mọi tinh thể lệch hơn 3 phần trăm. Trong chúng có những kim loại nào?
5. Làm lại bước 1 cho ZnS với bán kính của kẽm ứng với *sáu* hàng xóm. Bây giờ độ lệch là bao nhiêu?

**Bạn ghi lại gì.** Một bảng mười lăm hàng với hai cột tổng và độ lệch, hình bạn vẽ, và hai câu: một câu nói với những tinh thể nào thì bạn tin được vào tổng các bán kính, câu kia nói những trường hợp ngoại lệ có gì chung.
:::

## Chúng tôi tìm thấy gì {#sec:hol-lab-radii}

Hãy che phần này lại cho đến khi bạn vẽ xong hình. Một chương trình của chúng tôi đã làm cùng cái bảng ấy.

| Tinh thể | Tổng, pm | Lệch, % | Tinh thể | Tổng, pm | Lệch, % |
| ------ | -----: | -----: | ------ | -----: | -----: |
| Li₂O | 201 | −0,6 | KCl | 319 | −1,4 |
| MgO | 212 | −0,7 | KI | 358 | −1,3 |
| CaO | 240 | +0,2 | ZnS | 244 | −4,0 |
| TiO₂ | 196,5 | −0,3 | CdS | 262 | −3,4 |
| NaF | 235 | −1,4 | AgBr | 311 | −7,2 |
| KF | 271 | −1,3 | AgI | 320 | −12,0 |
| CaF₂ | 243 | −2,6 | CdI₂ | 315 | −5,2 |
| NaCl | 283 | −0,4 | | | |

::: figure fig:hol-lab-line-of-radii {fig=m2-04-lab-line-of-radii width=1}
Mười lăm khoảng cách theo tổng các bán kính. Mười điểm nằm trên đường thẳng, lệch không quá 3 phần trăm. Năm điểm nằm dưới nó, từ 3,4 đến 12 phần trăm.
:::

*Bước 4.* Năm tinh thể ấy là ZnS, CdS, AgBr, AgI và CdI₂. Các kim loại là kẽm, cadmium và bạc. Cả năm khoảng cách đều quá *ngắn*, không có khoảng cách nào quá dài.

*Điều đó có thể có nghĩa gì.* Kẽm, cadmium và bạc có lớp d đầy ở dưới các electron ngoài cùng, và các bạn liên kết của chúng ở đây có những đám mây to, mềm. Những cặp như thế góp chung electron, và một cặp electron chung kéo hai nguyên tử lại gần hơn mức mà hai quả bóng có thể đến (@sec:hol-soft). Hình bạn vẽ không chứng minh điều này. Nó cho biết nên nhìn vào đâu.

*Bước 5.* Với 74 pm thì tổng là 258 pm và độ lệch là −9,2 phần trăm. Vậy hơn một nửa của độ lệch ấy sẽ là do chọn sai trong bảng. Đó là lỗi hay gặp nhất khi dùng bán kính.

Bây giờ lại phải cẩn thận. Các oxide và fluoride nằm trên đường thẳng: bạn nên ngạc nhiên đến mức nào? Không nhiều. Các bán kính được *làm ra* từ những khoảng cách đo được, phần lớn là trong các oxide và fluoride. Một phép thử như thế nhìn cùng một thứ hai lần. Đáng chú ý hơn là các chloride và iodide của sodium và potassium. Và trong bảng có hai bán kính yếu: các giá trị cho bạc với bốn và sáu hàng xóm được ghi ở đó là tính từ một quy tắc, chứ không phải là trung bình của nhiều tinh thể. Một phần độ lệch của AgBr và AgI có thể đến từ đây.

Chưa có người nào cầm chương này mà làm bài thực hành ấy.
