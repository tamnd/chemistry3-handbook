---
title: Đi quanh cái hạt
source: content/B3-molecular-biology-for-chemists/03-packing-two-metres/07-round-the-bead.md
source_hash: 4b80958c
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi.

## Câu hỏi {#sec:pkg-data-question}

Bạn có vị trí các nguyên tử của một cái hạt thật, và chưa có gì được vẽ ra. Từ hai danh sách những con số, bạn có tìm được DNA đi quanh như thế nào không? Tôi đoán rằng một nguyên tử phosphorus nằm xa trục nhiều nhất gấp ______ lần một nguyên tử khác.

::: lab lab:pkg-round-the-bead (Đi quanh cái hạt) {kind=data data=B3/path-round-the-bead}

Các con số lấy từ bản ghi 1KX5 của Protein Data Bank [@davey2002]. Chúng tôi đặt một trục xuyên qua cái hạt sao cho DNA đi quanh trục ấy. Cặp ở giữa mang số 0.

*Danh sách thứ nhất* đi theo 22 nguyên tử phosphorus của một mạch. Nó cho khoảng cách từ chúng đến trục của cái hạt.

| Nguyên tử | nm | Nguyên tử | nm | Nguyên tử | nm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| −18 | 5,24 | −10 | 4,38 | −2 | 3,17 |
| −17 | 5,14 | −9 | 4,84 | −1 | 3,56 |
| −16 | 4,85 | −8 | 5,10 | 0 | 4,17 |
| −15 | 4,34 | −7 | 5,04 | 1 | 4,68 |
| −14 | 3,67 | −6 | 4,73 | 2 | 4,93 |
| −13 | 3,40 | −5 | 4,17 | 3 | 4,97 |
| −12 | 3,42 | −4 | 3,62 | | |
| −11 | 3,82 | −3 | 3,21 | | |

*Danh sách thứ hai* đi theo điểm giữa của các cặp. Nó cho góc mà sợi đã đi quanh trục.

| Cặp | Góc | Cặp | Góc | Cặp | Góc |
| ---: | ---: | ---: | ---: | ---: | ---: |
| −70 | 40° | −20 | 268° | 30 | 498° |
| −60 | 85° | −10 | 314° | 40 | 544° |
| −50 | 131° | 0 | 360° | 50 | 589° |
| −40 | 177° | 10 | 406° | 60 | 635° |
| −30 | 223° | 20 | 452° | 70 | 679° |

**Việc của bạn.**

1. **Vẽ danh sách thứ nhất.** Đặt số của nguyên tử theo chiều ngang và khoảng cách theo chiều đứng, từ 3 đến 5,5 nm. Nối các điểm bằng một đường trơn.
2. **Đỉnh và đáy.** Đường ấy cao nhất ở những nguyên tử nào, và thấp nhất ở những nguyên tử nào? Từ đỉnh này đến đỉnh kế tiếp là bao nhiêu bước?
3. **Làn sóng ấy là gì?** Hãy nói trong một câu vì sao khoảng cách lên rồi xuống.
4. **Ở giữa.** Lấy trung bình của một đỉnh và một đáy. Nó cho bạn biết gì? Còn một nửa hiệu của chúng?
5. **Ở phía trong bao nhiêu lần?** Cái hạt có 147 cặp. Mạch này chạm vào mặt trong bao nhiêu lần? Cả hai mạch cộng lại thì bao nhiêu lần?
6. **Đi quanh.** Ở giữa danh sách thứ hai, mười cặp ứng với bao nhiêu độ? Bao nhiêu cặp làm thành một vòng trọn?
7. **Tất cả.** 146 bước làm thành bao nhiêu vòng? Hãy so với con số 1,67 trong sách.
8. **Một độ dài.** Các cặp cách nhau 0,33 nm. Một vòng dài bao nhiêu, và từ đó suy ra bán kính nào? So nó với bước 4.
:::

## Hãy so sánh {#sec:pkg-data-compare}

::: figure fig:pkg-data {fig=b3-03-data-distance-round-the-bead width=1}
Khoảng cách từ mỗi nguyên tử phosphorus của một mạch đến trục của cái hạt. Các chấm là vị trí trong bản ghi, còn đường vẽ chỉ nối chúng lại. Đường nằm ngang là khoảng cách trung bình của các cặp. Dữ liệu: Davey và cộng sự 2002, bản ghi 1KX5, Protein Data Bank, CC0 1.0. Chúng tôi đã khớp trục và tính các khoảng cách.
:::

*Bước 2.* Các đỉnh ở −18, −8 và 3, các đáy ở −13 và −2. Từ đỉnh đến đỉnh là 10 và 11 bước.

*Bước 3.* Mạch xoắn quanh trục của chính chuỗi xoắn của nó. Vì vậy trong mỗi vòng xoắn 10 hoặc 11 cặp, nó ở phía ngoài một lần và ở phía trong một lần.

*Bước 4.* $(5{,}10 + 3{,}17)/2 = 4{,}1$ nm. Đó là chỗ mà trục của DNA chạy qua. Một nửa của hiệu là 1,0 nm, và đó là khoảng cách từ phosphorus đến trục của chuỗi xoắn. Hai vòng tròn khác cỡ nằm trong một làn sóng.

*Bước 5.* Trong cả danh sách, mạch này có 14 đỉnh, vậy nó ở phía trong khoảng 14 lần. Mạch kia cũng ở phía trong bấy nhiêu lần, lệch đi vài cặp. Protein giữ DNA ở nơi mà rãnh hẹp quay vào trong, ở giữa hai mạch. Vậy ta đếm 14 chỗ chứ không phải 28.

*Bước 6.* Khoảng 45,8° cho mười cặp. Một vòng trọn cần 79 cặp.

*Bước 7.* $146 \times 4{,}57° = 667°$, tức 1,85 vòng. Ở hai đầu, sợi chạy thẳng hơn, và phép đếm trọn vẹn của bản ghi là 1,83. Con số 1,67 trong sách bỏ qua hai đầu này. Mọi con số ấy đều tả cùng một cái hạt.

*Bước 8.* $79 \times 0{,}33 = 26$ nm, và $26/2\pi = 4{,}1$ nm. Nó khớp với bước 4. *Hai danh sách không biết gì về nhau cho cùng một vòng tròn.*

## Những con số này không làm được gì {#sec:pkg-data-limits}

Chúng đến từ một tinh thể ở nhiệt độ thấp, với một văn bản DNA được chọn vì nó cho tinh thể tốt. Trong nhân, hai đầu sợi cứ rời ra rồi lại nằm xuống, và danh sách chỉ cho thấy một trạng thái. Nó cũng không nói được cho bạn biết cái gì giữ sợi. Muốn biết thì bạn cần các nguyên tử của protein, và các năng lượng.
