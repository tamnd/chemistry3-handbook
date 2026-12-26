---
title: Tám nguyên tử lưu huỳnh
source: content/B1-biochemistry/05-folding/07-eight-sulfur-atoms.md
source_hash: 739fd7dd
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhóm của Anfinsen cần nhiều năm để tìm ra cysteine nào liên kết với cysteine nào. Có vị trí các nguyên tử, bạn làm việc ấy trong mười phút. Sau đó bạn tìm xem mỗi cầu nối đáng giá bao nhiêu. Bạn cần một cây bút chì và một máy tính bỏ túi, và không phải chạm vào chất nào.

::: lab lab:fld-ribonuclease (Cầu nối nào quan trọng nhất?) {kind=data data=ribonuclease-bridges}

**Phần một: các cặp.** Bảng này cho khoảng cách, tính bằng ångström, giữa từng hai nguyên tử trong tám nguyên tử lưu huỳnh của các cysteine ở ribonuclease, tính từ tệp 7RSA [@wlodawer1988].

| Cys | 40 | 58 | 65 | 72 | 84 | 95 | 110 |
| ---- | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
| 26 | 13,1 | 23,6 | 23,4 | 22,1 | 2,0 | 12,4 | 23,3 |
| 40 | | 29,6 | 26,8 | 26,2 | 12,7 | 2,0 | 28,9 |
| 58 | | | 10,7 | 9,5 | 21,9 | 29,1 | 2,0 |
| 65 | | | | 2,0 | 21,7 | 27,0 | 8,7 |
| 72 | | | | | 20,3 | 26,4 | 7,6 |
| 84 | | | | | | 11,9 | 21,6 |
| 95 | | | | | | | 28,5 |

Table: Khoảng cách giữa các nguyên tử lưu huỳnh của các cysteine ở ribonuclease, tính bằng ångström.

1. Những cặp nào liên kết với nhau? Trong các cặp *không* liên kết, khoảng cách nhỏ nhất là bao nhiêu? Có chỗ nào đáng ngờ không?
2. Với mỗi cầu nối, hãy đếm số gốc của cái vòng mà nó khép lại, từ cysteine đầu đến cysteine thứ hai, không tính cysteine đầu.
3. Một chuỗi đang mở, và các nhóm SH của nó tình cờ gặp nhau. Theo bạn, cặp nào gặp nhau nhiều nhất? Đó có phải là một cặp đúng không?

**Phần hai: lấy đi một cầu nối.** Klink và các cộng sự làm ra bốn dạng mới của ribonuclease. Ở mỗi dạng, hai cysteine đã được thay bằng alanine, nên thiếu một cầu nối. Cả bốn dạng vẫn cuộn gấp và vẫn cắt RNA. Sau đó họ đo nhiệt độ nóng chảy và lượng nhiệt mà sự mở ra thu vào [@klink2000].

| Protein | $T_\mathrm{m}$ / K | nhiệt của sự mở ra / kJ/mol |
| ------------------------ | ----: | ----: |
| đủ bốn cầu nối | 335 | 476 |
| thiếu 65-72 | 316 | 384 |
| thiếu 40-95 | 312 | 323 |
| thiếu 26-84 | 300 | 294 |
| thiếu 58-110 | 299 | 190 |

Table: Sự nóng chảy của ribonuclease khi thiếu một cầu nối, ở pH 6, làm tròn từ các giá trị của bài báo.

4. Dùng @eq:fld-stability tính $\Delta G$ của sự cuộn gấp ở 25 °C (298,15 K) cho cả năm. Hãy cẩn thận với dấu của $\Delta H$.
5. Dùng @eq:fld-unfolded-share tính phần đang mở.
6. Trên giấy kẻ ô, đánh một dấu chéo cho mỗi cầu nối trong bốn cầu nối (@fig:fld-lab-plot): sang phải là cỡ của vòng ở câu 2, lên trên là số độ mà $T_\mathrm{m}$ đã giảm. Bạn thấy gì?

:::

::: figure fig:fld-lab-plot {fig=b1-05-lab-melt-by-hand width=0.85}
Đồ thị trống cho câu 6. Sang phải một xentimét là 10 gốc, lên trên một xentimét là 10 độ.
:::

## Hãy so sánh {#sec:fld-data-compare}

*Câu 1.* 26 với 84, 40 với 95, 58 với 110, 65 với 72, tất cả đều ở 2,0 Å. Khoảng cách kế tiếp là 7,6 Å, giữa 72 và 110. Không có gì đáng ngờ cả.

*Câu 2.* Các vòng có 58, 55, 52 và 7 gốc.

*Câu 3.* 65 và 72 chỉ cách nhau bảy chỗ. Chúng gặp nhau nhiều hơn hẳn hai cysteine cách nhau 80 chỗ. Cặp này là một cặp đúng. Cặp gần nhau kế tiếp là 58 và 65, cũng cách bảy chỗ, và cặp này sai. Vậy ở gần nhau trên chuỗi không chọn ra được các cầu nối đúng.

*Câu 4 và 5.*

| Protein | $\Delta G$ ở 25 °C / kJ/mol | phần đang mở |
| ------------------------ | ----: | ----: |
| đủ bốn cầu nối | −52 | $7 \times 10^{-10}$ |
| thiếu 65-72 | −22 | 0,016 % |
| thiếu 40-95 | −14 | 0,3 % |
| thiếu 26-84 | −1,8 | 32 % |
| thiếu 58-110 | −0,5 | 45 % |

Số của bạn có thể khác ở chữ số thứ hai. Với hàng đầu tiên, công thức đã ra ngoài giới hạn của mình, vì 25 °C thấp hơn $T_\mathrm{m}$ đến 37 độ. Giá trị tốt hơn là −42 (@sec:fld-melting). Với hai hàng cuối, công thức dùng tốt, vì ở đó 25 °C gần với $T_\mathrm{m}$. Để trên bàn của bạn, hai protein này đã mở gần một nửa.

*Câu 6.* Mất cầu nối có vòng nhỏ thì $T_\mathrm{m}$ giảm 19 độ, mất ba cầu nối có vòng lớn thì giảm 23, 35 và 36 độ. Vậy vòng nhỏ ít quan trọng nhất. Từ cán cân, bạn đoán trước được đúng điều ấy: một cầu nối có ích vì nó lấy bớt tự do của chuỗi *mở*, và vòng lớn thì lấy đi nhiều hơn. Nhưng ba vòng lớn gần bằng cỡ nhau mà chênh nhau đến 13 độ. Vậy cỡ của vòng chưa phải là toàn bộ câu chuyện. Bốn dấu chéo thì ít quá, và đừng ai kẻ một đường thẳng qua chúng.

*Và điều chính.* Cả bốn dạng vẫn cuộn gấp. Cầu nối làm cho hình tự nhiên chắc hơn, chứ không chọn ra hình ấy. Bạn đã thấy điều này hai lần, một lần từ phía Anfinsen và một lần từ phía này.
