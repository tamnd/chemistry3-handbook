---
title: Tóm tắt
source: content/B3-molecular-biology-for-chemists/13-sequencing/summary.md
source_hash: c0c5e011
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn có cả cuốn sách, còn tất cả những gì bạn có thể có là những mẩu không có địa chỉ và có chỗ nhoè. Câu trả lời là "gần như". Nhiều mẩu lấp gần hết các khoảng trống, và nhiều lá phiếu sửa đúng gần hết các chữ. Cái còn lại là những chỗ mà cùng những từ ấy cứ đứng đi đứng lại, và những chỗ mà mọi lá phiếu mắc cùng một lỗi.

Hãy lấy điều bạn đã đoán ra. Sau khi đọc "một lần", 37 phần trăm của văn bản chưa từng được thấy. Nếu bạn viết "không có", bạn đã nghĩ đến một người đọc bắt đầu từ trang một. Nếu bạn viết 5 phần trăm, bạn đã ở độ phủ 3, và với 14 phần trăm thì ở độ phủ 2.

::: figure fig:sqc-summary {fig=b3-13-summary-sequencing width=1}
Ba tín hiệu cho những mẩu có lỗi. Việc đếm và ghép làm chúng thành một văn bản.
:::

- *Một chỗ dừng làm cho một chữ hiện ra.* Một chuỗi không có OH ở 3′ thì kết thúc vĩnh viễn. Khi các chỗ dừng hiếm, độ dài của chúng là một cái thang, và cái thang là một văn bản (@def:sqc-dna-sequencing).
- *Một chấm là một đám đông.* Mỗi lượt thêm một chữ gỡ ra được. Đám đông lạc nhịp theo $(1 - f)^n$, nên các đoạn đọc ngắn.
- *Một cái lỗ nhìn vào một mạch.* Khoảng năm chữ trong lỗ quyết định dòng điện. Các đoạn đọc dài, và một dãy chỉ gồm một chữ là một khoảng lặng dài.
- *Độ phủ.* $c = Nl/L$, và tỉ lệ $\mathrm{e}^{-c}$ còn chưa đọc khi ngẫu nhiên chọn các chỗ (@law:sqc-unread).
- *Một cuộc bỏ phiếu.* Năm đoạn đọc có 5 phần trăm lỗi thì cùng nhau sai trong 0,12 phần trăm. Điều này đúng cho những lỗi rơi ngẫu nhiên. Với một điểm yếu chung thì chỉ phương pháp khác mới giúp được.
- *Các đoạn lặp.* Khi một đoạn xuất hiện ba lần và không đoạn đọc nào dài hơn nó, có hai văn bản khớp với mọi đoạn đọc. Ở đó điều quan trọng là độ dài.

## Chỗ hay sai, và cái gì giúp được

| Chỗ hay sai | Cái gì giúp được |
| --- | --- |
| Đọc một cái thang từ trên xuống | Chuỗi ngắn nhất là chữ đầu tiên, ở 5′ |
| Lấy văn bản của cái thang làm văn bản của khuôn | Mạch mới mang các chữ bạn |
| Nghe "Q20" mà hiểu là "không có lỗi" | Hãy đếm số lỗi trong cả một đoạn đọc |
| Coi độ phủ là một lời hứa | Nó là một số trung bình, và $\mathrm{e}^{-c}$ số chữ không có đoạn đọc nào |
| Tin một cuộc bỏ phiếu trong một dãy chỉ gồm một chữ | Hãy hỏi các lỗi có biết về nhau không |
| Thêm các đoạn đọc ngắn cho một đoạn lặp dài | Một đoạn đọc vươn từ bên này sang bên kia |

## Năm câu hỏi cho ngày mai

1. Vì sao chữ chặn trong một cái thang phải hiếm?
2. Phương pháp nào trong ba phương pháp không có đám đông, và nhờ thế nó được gì, mất gì?
3. Một văn bản đã được đọc hai lần. Bao nhiêu phần của nó chưa ai thấy?
4. Vì sao mười chữ giống nhau lại trông như tám chữ đối với một cái lỗ?
5. Hai văn bản nào khớp với cùng một đống mẩu, và cái gì sẽ phân biệt được chúng?
