---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/12-databases/summary.md
source_hash: 73f6f4d8
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:dbs-summary {fig=f5-12-summary-databases width=1}
Đường đi của một bản ghi: từ lời khẳng định của một người đến một dòng trong bảng của bạn, kèm chỗ trong chương nơi mỗi bước được làm.
:::

1. *Bản ghi là một lời khẳng định.* Có người đo, có người gõ, có người chép. Một con số không kèm đơn vị, điều kiện và nguồn thì mới chỉ là nửa bản ghi (@def:dbs-record).
2. *Chữ số kiểm tra nghe được những lần trượt tay.* Nó cho biết có chỗ sai, chứ không cho biết sai cái gì. Nó không biết con số có thuộc về cái lọ này không (@alg:dbs-check-digit, @mis:dbs-in-the-database).
3. *Câu trả lời có ba chữ số đứng trước.* Hãy đọc chúng trước khi đọc văn bản. Rồi cũng hãy đọc văn bản, vì một lời xin lỗi có thể về cùng với số 200 (@sec:dbs-page).
4. *Hãy hỏi như một người khách.* Kho trước, quy định sau, một câu hỏi, một khoảng nghỉ, một cái tên thật. Gặp lời từ chối thì dừng (@alg:dbs-ask).
5. *Hãy thử bằng một điều bạn đã biết.* Khối lượng riêng tính từ ô mạng cho biết ngay một tinh thể có bị ghi sai số phân tử hay không (@law:dbs-density).
6. *Khi hai con số không khớp,* hãy hỏi về đơn vị, dấu, nhiệt độ và dạng của chất. Khi hai con số khớp nhau, hãy hỏi xem chúng có thật là hai không (@mis:dbs-two-is-proof).
7. *Ghép theo một khoá và đếm những gì đã mất* (@alg:dbs-merge).

Một năm nữa bạn có thể quên các từ về mạng, vì chúng thay đổi. Các câu hỏi thì còn lại. Ai nói thế? Tôi có kiểm tra được không? Nếu nó sai thì tôi đã thấy gì?

## Công thức

| Công thức | Dùng để làm gì | Khi nào nó hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $\rho = Z M / (N_\mathrm{A} V)$ | thử một bản ghi về tinh thể bằng cái cân | khi tinh thể có chỗ trống hoặc lẫn nguyên tử lạ |
| $c = \left(\sum_i i\, d_i\right) \bmod 10$ | tính chữ số kiểm tra $c$ từ các chữ số $d_i$, đếm từ bên phải | khi hai lần trượt tay bù trừ nhau, hoặc khi chỗ chênh nhau 5 rơi vào một vị trí chẵn |
| $n = t / (t_\mathrm{a} + t_\mathrm{p})$ | tính số câu hỏi trong thời gian $t$, với $t_\mathrm{a}$ cho mỗi câu trả lời và $t_\mathrm{p}$ cho mỗi khoảng nghỉ | khi chương trình không đợi câu trả lời |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $Z$ | số đơn vị công thức trong một ô mạng của tinh thể | @sec:dbs-density |
| $V$ | thể tích của ô mạng, Å³ | @sec:dbs-density |
| $\rho$ | khối lượng riêng, g/cm³ | @sec:dbs-density |
| $M$ | khối lượng mol, g/mol | @sec:dbs-density |
| $N_\mathrm{A}$ | hằng số Avogadro, 1/mol | @sec:dbs-density |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai mới trả lời. Trong ngoặc là mục để bạn quay lại xem.

1. Trong một bản ghi tốt, bảy thứ nào đứng quanh một con số? (@sec:dbs-fields)
2. Vì sao phải nhân các chữ số với vị trí của chúng? (@sec:dbs-check-digit)
3. Một chương trình nhận được 301, 404 và 429. Mỗi lần như thế nó làm gì? (@sec:dbs-status)
4. Một chương trình lịch sự nhìn vào đâu trước khi hỏi? (@sec:dbs-store)
5. Khối lượng riêng của ô mạng thấy được gì, và không thấy được gì? (@sec:dbs-density)
6. Khi nào hai cơ sở dữ liệu chỉ tính là một nhân chứng? (@sec:dbs-witness)
