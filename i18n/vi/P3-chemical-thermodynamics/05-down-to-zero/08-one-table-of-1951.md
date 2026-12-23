---
title: Một cái bảng của năm 1951
source: content/P3-chemical-thermodynamics/05-down-to-zero/08-one-table-of-1951.md
source_hash: 80aa2d5f
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi, hoặc một bảng tính. Các giá trị lấy từ bảng trong bài báo năm 1951 [@furukawa1951]. Một chương trình đã gõ chúng hai lần từ bản quét. Chưa có người nào so chúng với trang gốc hay làm bài thực hành này.

## Câu hỏi

Bạn có nhiệt dung của benzoic acid ở 14 nhiệt độ. Một mol *chất lỏng* có bao nhiêu entropy ở 410 K? Không ai đo được điều này trong một lần, vì trên đường có một cái góc ở gần không, một đoạn dốc dài và một bước nhảy.

Trước khi bắt đầu, hãy viết ra một phỏng đoán. Phần ở dưới 100 K sẽ cho khoảng ______ phần trăm của tất cả.

::: lab lab:low-benzoic-1951 (Từ 0 đến 410 K) {kind=data data=P3/benzoic-acid-1951 materials=none}

**Điều bạn đã biết.** $C_p$ tính bằng J/(mol K) ở 14 nhiệt độ. Tinh thể nóng chảy ở 395,52 K và nhận 18 000 J/mol. Hai dòng cuối thuộc về chất lỏng.

| $T$, K | $C_p$ | $T$, K | $C_p$ | $T$, K | $C_p$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 1,923 | 80 | 55,85 | 300 | 147,66 |
| 20 | 11,00 | 100 | 63,93 | 350 | 170,84 |
| 30 | 21,92 | 150 | 82,90 | 395,52 | 192,74 |
| 40 | 31,68 | 200 | 102,89 | 395,52, lỏng | 250,60 |
| 60 | 45,88 | 250 | 124,71 | 410, lỏng | 259,86 |

**Việc của bạn.**

1. Bắt đầu từ cái góc. Dùng quy tắc một phần ba cho quãng từ 0 K đến 10 K.
2. Chia mỗi $C_p$ cho $T$ của nó. Giữ bốn chữ số sau dấu phẩy.
3. Với mỗi bước từ dòng này sang dòng tiếp theo, lấy trung bình của hai giá trị rồi nhân với bề rộng của bước. Đó là diện tích của một dải có mép trên nghiêng.
4. Cộng dần từ chỗ lạnh. Ghi lại tổng ở 100 K, ở 200 K, ở 300 K và ở 395,52 K.
5. Cộng bước nhảy.
6. Cộng dải cuối, cho chất lỏng đến 410 K.

:::

## So sánh

| Ở | Tổng của bạn | Bảng năm 1951 |
| --- | --- | --- |
| 10 K | 0,64 | 0,645 |
| 40 K | 18,4 | 18,71 |
| 100 K | 61,9 | 62,42 |
| 200 K | 118,4 | 118,46 |
| 300 K | 168,5 | 168,49 |
| 395,52 K, tinh thể | 215,2 | 215,19 |
| 395,52 K, lỏng | 260,7 | 260,70 |
| 410 K, lỏng | 269,9 | 269,87 |

Ở 100 K, tổng của bạn thấp quá 0,5, rồi đến 200 K nó lại đúng. Hãy nhìn @fig:low-cp-over-t để thấy vì sao. Ở gần đỉnh, đường cong uốn xuống, nên nó nằm cao hơn mép trên thẳng của dải. Xa hơn về bên phải, nó uốn theo chiều kia, và ở đó các dải lớn quá. Ở đây hai sai số triệt tiêu nhau. *Đó là may mắn, và người làm giỏi không trông vào may mắn.* Cách chữa đàng hoàng là lấy nhiều dải hơn ở chỗ lạnh.

Phần ở dưới 100 K là 62 trên 270, tức là 23 phần trăm. Bước nhảy lúc nóng chảy cho 17 phần trăm, ở đúng một nhiệt độ duy nhất.

## Đổi một điều

- Giả sử ba nhà khoa học không có bể nào lạnh hơn nitrogen lỏng, 77 K. Họ sẽ phải bắt đầu ở đó với quy tắc một phần ba. $C_p$ ở 77 K là 54,45 J/(mol K). Họ sẽ mất bao nhiêu entropy? Bảng có 46,93 ở 77 K.
- Giả sử họ dừng ở 20 K. Khi ấy họ mất bao nhiêu?

Đáp án: một phần ba của 54,45 là 18,15. Vậy sẽ thiếu 28,8 J/(mol K), tức là 17 phần trăm của giá trị ở 25 °C. Một phần ba của 11,00 là 3,67, còn bảng có 4,47. Vậy sẽ thiếu 0,8 J/(mol K). Hydrogen lỏng ở @fig:low-opening có mặt ở đó không phải vô cớ.
