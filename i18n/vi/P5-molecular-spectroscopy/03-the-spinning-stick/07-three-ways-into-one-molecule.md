---
title: Ba lối vào một phân tử
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/07-three-ways-into-one-molecule.md
source_hash: 67c1965e
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các hằng số là số đo. Các độ dài của chúng tôi ở cuối bài thì được tính ra. Chưa có bạn đọc nào làm bài thực hành này giúp chúng tôi.

## Câu hỏi

Hai liên kết của carbonyl sulfide dài bao nhiêu? Bạn có năm hằng số vô tuyến với bảy chữ số trở lên. Có ba lần thay nguyên tử, và lần nào cũng dẫn đến một câu trả lời. Ba câu trả lời ấy có giống nhau không?

Trước hết hãy viết một ước đoán. Ba câu trả lời sẽ khớp nhau trong khoảng ______ pm.

::: lab lab:rgd-ocs-from-isotopes (Năm hằng số và hai liên kết) {kind=data data=ocs-constants}

Bạn cần một cây bút chì và một máy tính bỏ túi có bộ nhớ. Công việc mất khoảng một tiếng rưỡi. Carbonyl sulfide là chất độc và cháy được, và trong bài này không có gì cần đến chất khí ấy.

::: figure fig:rgd-data-table {fig=p5-03-data-ocs-table width=1}
Năm loại carbonyl sulfide. Các hằng số $B$ của trạng thái thấp nhất là số đo [@nisttriatomic]. Vạch đầu tiên đứng ở $2B$, và chúng tôi tính nó từ đó. Nguyên tử được đánh dấu là nguyên tử đã thay.
:::

Các khối lượng tính bằng u: ¹⁶O 15,99491; ¹⁸O 17,99916; ¹²C đúng bằng 12; ¹³C 13,00335; ³²S 31,97207; ³⁴S 33,96787.

1. **Các moment.** Tính $I = 5{,}053790\times 10^{9}/B$ cho phân tử thường gặp và cho các phân tử có ³⁴S, ¹³C và ¹⁸O. Với $B$ tính bằng megahéc, $I$ có đơn vị u pm². Giữ bảy chữ số, vì bạn sẽ cần các hiệu.
2. **Các hiệu.** Lấy từng moment trong ba moment kia trừ đi moment của phân tử thường gặp.
3. **Ba câu hỏi cho ba nguyên tử.** Dùng @eq:rgd-where-is-it để tính $z_\mathrm{S}$, $z_\mathrm{C}$ và $z_\mathrm{O}$. Khối lượng $M$ của phân tử thường gặp là 59,96699 u.
4. **Câu trả lời thứ nhất.** Oxygen và carbon đứng ở một phía của khối tâm, còn lưu huỳnh ở phía kia. Tính O-C bằng $z_\mathrm{O} - z_\mathrm{C}$ và C-S bằng $z_\mathrm{C} + z_\mathrm{S}$.
5. **Một phép thử.** Thế cân bằng có đúng không? Tính $m_\mathrm{O}z_\mathrm{O} + m_\mathrm{C}z_\mathrm{C}$ và $m_\mathrm{S}z_\mathrm{S}$.
6. **Câu trả lời thứ hai.** Chỉ lấy $z_\mathrm{S}$, và tìm hai số kia từ thế cân bằng và từ moment, như trong @ex:rgd-ocs-two-lengths.
7. **Câu trả lời thứ ba.** Chỉ lấy $z_\mathrm{O}$. Thế cân bằng là $m_\mathrm{S}z_\mathrm{S} - m_\mathrm{C}z_\mathrm{C} = m_\mathrm{O}z_\mathrm{O}$. Phần còn lại của moment là $m_\mathrm{S}z_\mathrm{S}^2 + m_\mathrm{C}z_\mathrm{C}^2 = I - m_\mathrm{O}z_\mathrm{O}^2$.
8. **So sánh.** Viết ba cặp độ dài vào một bảng. Chúng khác nhau từ chữ số nào? Câu nào về liên kết phải là sai?

:::

## Chúng tôi đã tìm thấy gì

Hãy làm phần của bạn trước.

| Nguyên tử thay | $\Delta I$, u pm² | $z$, pm |
| --- | ---: | ---: |
| ³⁴S | 20 822,0 | 103,83 |
| ¹³C | 2682,4 | 52,14 |
| ¹⁸O | 54 862,9 | 168,19 |

| Lối đi | O-C, pm | C-S, pm |
| --- | ---: | ---: |
| cả ba vị trí | 116,05 | 155,96 |
| chỉ vị trí của lưu huỳnh | 116,29 | 155,96 |
| chỉ vị trí của oxygen | 115,51 | 156,59 |

*Thế cân bằng.* Một bên cho 3315,8 và bên kia cho 3319,6. Với một phân tử cứng, hai bên sẽ bằng nhau. Chúng lệch nhau một phần nghìn, trong khi các hằng số chính xác hơn thế một nghìn lần.

**Dữ liệu nói gì.** O-C là 116 pm và C-S là 156 pm, dù bạn đi lối nào. Chữ số tiếp theo thì tuỳ lối đi. Lỗi không ở các tần số. Chúng ta đã giả định rằng thay một nguyên tử thì liên kết vẫn dài như cũ. Điều này đúng với thung lũng, nhưng không đúng với độ dài trung bình của một phân tử đang dao động (@sec:rgd-pairs-disagree).

**Điều mà dữ liệu không nói.** Từ những con số này, bạn không thể biết cặp nào trong ba cặp là tốt nhất. Muốn biết điểm thấp nhất của thung lũng, người ta cần những chiếc lược của các phân tử dao động mạnh hơn.

**Một cái bẫy.** Một máy tính chỉ hiện năm chữ số thì ở đây cho kết quả vô nghĩa. Trong hiệu $\Delta I$ của ¹³C, hai chữ số đầu trong bảy chữ số triệt tiêu nhau. Hãy thử một lần với các moment làm tròn đến bốn chữ số.

**Thay đổi một điều.** Bảng còn một hằng số thứ năm, của ³³S. Hãy tính $z_\mathrm{S}$ từ nó. Lưu huỳnh có ở đúng chỗ lúc trước không? (Chúng tôi lại được 103,83 pm, lệch không quá 0,003 pm.)
