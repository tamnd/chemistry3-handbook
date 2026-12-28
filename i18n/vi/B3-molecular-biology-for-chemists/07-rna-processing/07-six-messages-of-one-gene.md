---
title: Sáu lời nhắn của một gen
source: content/B3-molecular-biology-for-chemists/07-rna-processing/07-six-messages-of-one-gene.md
source_hash: 147c3edb
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, giấy kẻ ô và một cái thước.

## Câu hỏi {#sec:rnp-six-question}

Một cơ sở dữ liệu liệt kê sáu lời nhắn cho gen insulin. Chúng cho bao nhiêu protein khác nhau? Tôi đoán là ______ .

::: lab lab:rnp-messages-of-insulin (Sáu lời nhắn của một gen) {kind=data data=B3/messages-of-insulin}

Bảng này lấy từ Ensembl [@ensemblinsulin2026]. Các vị trí được đếm dọc theo bản chép của gen, và vị trí 13 là chữ 1 của gen theo cách đếm của cuốn sách này. "1 đến 80" nghĩa là mọi chữ từ 1 đến 80 đều có trong lời nhắn.

| Lời nhắn | Mảnh thứ nhất | Mảnh thứ hai | Mảnh cuối | Từ kết thúc |
| --- | ---: | ---: | ---: | --- |
| INS-201 | 1 đến 80 | 234 đến 437 | 1225 đến 1443 | có |
| INS-202 | 13 đến 54 | 234 đến 437 | 1225 đến 1443 | có |
| INS-203 | không có | 18 đến 437 | 1225 đến 1443 | có |
| INS-204 | không có | 64 đến 437 | 1350 đến 1439 | không |
| INS-205 | không có | 251 đến 437 | 1261 đến 1370 | có |
| INS-206 | 13 đến 54 | 234 đến 437 | 1233 đến 1443 | không |

Ở cả sáu, văn bản cho protein bắt đầu ở vị trí 251, bằng AUG. Ở INS-202, nó kết thúc ở vị trí 1370, bằng từ kết thúc.

**Việc của bạn.**

1. **Các chữ.** Mỗi lời nhắn có bao nhiêu chữ?
2. **Đúng tỉ lệ.** Hãy vẽ sáu lời nhắn, cái này dưới cái kia, 1 mm cho 10 chữ. Vẽ các mảnh thành hộp và phần bị cắt bỏ thành một nét mảnh. Đánh dấu vị trí 251 ở mỗi hàng.
3. **Phía sau 251 có gì khác?** Cả sáu đều có mảnh kéo đến 437. Với mỗi lời nhắn, hãy viết ra mảnh cuối thiếu bao nhiêu chữ ở phần đầu, so với INS-202.
4. **Chia cho ba.** Với những lời nhắn nào thì các từ phía sau mối nối vẫn như ở INS-202?
5. **Các protein.** Những lời nhắn nào cho cùng một protein? Protein của INS-205 có bao nhiêu amino acid, nếu INS-202 cho 110?
6. **Một câu.** Hãy viết ra một điều mà danh sách này không nói cho bạn biết.
:::

## Hãy so sánh {#sec:rnp-six-compare}

*Bước 1.* 503, 465, 639, 464, 297 và 457 chữ.

*Bước 2.* Ba hàng đầu nằm trong @fig:rnp-three-messages.

*Bước 3.* Ba lời nhắn đầu không thiếu chữ nào. INS-204 thiếu $1350 - 1225 = 125$ chữ, INS-205 thiếu 36, và INS-206 thiếu 8.

*Bước 4.* Với ba lời nhắn đầu, và với INS-205, vì $36 = 3 \times 12$. Ở INS-204 và INS-206, số dư là 2. Ở đó mọi từ phía sau mối nối đều là từ khác, và từ kết thúc đúng không được đọc. Vì thế cột của chúng ghi "không".

*Bước 5.* INS-201, 202 và 203 cho cùng 110 amino acid. INS-205 cho $110 - 12 = 98$. Mười hai cái bị thiếu là các số từ 63 đến 74. Chúng nằm trong một đoạn mà về sau bị cắt ra khỏi protein và không có trong insulin của máu [@uniprotinsulinhuman2026]. Chuỗi ngắn ấy có còn gập lại và được cắt đúng cách không? Bảng không nói được, và chúng tôi chưa đọc phép thử nào về chuyện này.

Vậy sáu lời nhắn cho hai protein kết thúc đúng chỗ, và hai văn bản không có chỗ kết thúc. Một tế bào có một bộ phận kiểm soát tìm ra những lời nhắn không có từ kết thúc và phá chúng đi.

*Bước 6.* Câu của chúng tôi là: "Danh sách không nói một tế bào thật sự làm ra lời nhắn nào trong số này, và mỗi thứ bao nhiêu." Một lời nhắn có trong danh sách vì có người đã một lần tìm thấy một mẩu của nó. Một lần trượt tay trong một triệu lần đúng là đủ.

## Các con số này không làm được gì {#sec:rnp-six-limits}

Một danh sách không có cột cho *bao nhiêu lần*. Để điền cột ấy, bạn phải đếm các lời nhắn trong một mô nhất định vào một ngày nhất định. Nó cũng không có cột cho *để làm gì*. Và vài lời nhắn trong sáu cái bắt đầu hoặc kết thúc ở giữa một mảnh, như INS-205 bắt đầu bằng chữ đầu tiên của văn bản. Có thể lời nhắn ấy vốn dài hơn, và người ta chỉ tìm thấy một phần của nó.

Danh sách cũng thay đổi. Chúng tôi lấy nó vào tháng 12 năm 2026. Nếu hôm nay bạn xem và thấy bảy, thì cả bạn và chúng tôi đều không nhầm.
