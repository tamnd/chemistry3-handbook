---
title: Tóm tắt
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/summary.md
source_hash: 0f7c82b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Cỗ máy làm ra mọi protein, ở trái tim của nó, không phải là protein. Nó giữ hai đầu RNA cạnh nhau, và chừng ấy đủ để nối hai amino acid. Nó thử ba cặp chữ, trả tiền, rồi thử chúng lần nữa. Nó không làm được gì hơn, và cũng không cần gì hơn.

Hãy lấy dự đoán của bạn ra. Với một lỗi trên 1000 từ, 74 % số chuỗi có 300 amino acid không có lỗi nào. Một lỗi ở một từ có vẻ hiếm. Nhưng tỉ lệ của mọi từ nhân với nhau, và vì thế độ dài có ý nghĩa.

::: figure fig:rbs-summary {fig=b3-09-summary-ribosome width=1}
Ba vị trí, một trái tim RNA, hai lần nhìn, một cái giá. Cả chương trong một hàng.
:::

- *Ba vị trí.* Một RNA vận chuyển đã nạp vào ở A, giữ chuỗi ở P và rời đi từ E (@def:rbs-ribosome). Trong mỗi lượt, cả chuỗi nhảy sang amino acid mới, chứ không phải ngược lại.
- *Một amine tấn công một ester.* Liên kết không cần ATP hay GTP nào ở ribosome, vì nó đã được trả tiền khi amino acid được nạp.
- *RNA làm việc.* Không có mạch bên nào của protein đứng ở chỗ tạo liên kết (@def:rbs-peptidyl-transferase-centre). Bước này nhanh hơn trong nước $2 \times 10^7$ lần. Đó là 42 kJ/mol, và tất cả đến từ việc giữ đúng chỗ.
- *Một phép thử thì yếu.* Một ứng viên gần đúng được giữ kém hơn một chút, và nó rơi ra sớm hơn. Một phép thử để lọt tốt nhất là tỉ lệ $\mathrm{e}^{-\Delta\Delta G/RT}$ của các lỗi.
- *Hai phép thử nhân với nhau.* Điều này chạy được nếu có một bước không chạy ngược ở giữa (@law:rbs-two-chances). GTP mua chiều đi ấy. Ý này có tên là *sự đọc sửa động học* (@def:rbs-kinetic-proofreading), và ribosome thật còn có thêm một mẹo.
- *Bắt đầu và kết thúc.* Một cặp đoạn ngắn, hay một cuộc đi bộ từ cái mũ, định khung đọc. Ở từ kết thúc, một protein cho nước vào, và chuỗi rời ra.
- *Bốn liên kết phosphate* mất đi cho mỗi amino acid. Phần lớn số ấy thành nhiệt. Thứ nó mua là trật tự.
- *Đủ tốt.* Ribosome sai một lần trên 1000 đến 10 000 từ. Cẩn thận hơn sẽ tốn thời gian và tốn các ứng viên đúng, mà một bản hỏng thì không tồn tại lâu.

## Chỗ hay sai, và cái gì giúp được

| Chỗ hay sai | Cái gì giúp được |
| --- | --- |
| Bạn cho amino acid mới nhảy lên chuỗi | Hỏi cái gì buộc vào P trước bước này, và cái gì buộc vào A sau bước này |
| Bạn cho ribosome kiểm tra amino acid | Các chữ và amino acid cách nhau 8 nm |
| Bạn đặt GTP vào liên kết mới | Viết ra bước nào cắt nó: phép thử và bước dời |
| Bạn cộng lỗi của hai phép thử | Nhân các tỉ lệ |
| Bạn lấy $1 - nf$ làm tỉ lệ không có lỗi | Dùng $(1 - f)^n$, vì vài chuỗi có hai lỗi |
| Bạn đòi một cỗ máy không có lỗi | Hỏi nó sẽ tốn gì, và ai sẽ trả |

## Năm câu hỏi cho ngày mai

1. Đầu nào của một protein được làm ra trước, và bạn biết điều đó từ bước 3 như thế nào?
2. Vì sao ribosome đầu tiên có thể đã già hơn protein đầu tiên?
3. Một phép thử không có thời gian. Nó tốt đến đâu, kể cả khi ứng viên sai được giữ kém hơn nhiều?
4. Vì sao một phép thử thứ hai không có khoản trả nào thì chẳng được lợi gì?
5. Một chuỗi 200 amino acid tốn bao nhiêu liên kết phosphate, và ở những bước nào?
