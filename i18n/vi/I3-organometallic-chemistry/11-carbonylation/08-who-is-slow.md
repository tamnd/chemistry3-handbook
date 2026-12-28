---
title: Ai chậm?
source: content/I3-organometallic-chemistry/11-carbonylation/08-who-is-slow.md
source_hash: bfd4dd1a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai lò phản ứng, mỗi lò tám lần đo. Những lượng bị thay đổi thì giống nhau ở cả hai lò. Ở một lò, kim loại là rhodium, ở lò kia là iridium. Bạn biết bánh xe trông ra sao. Bây giờ hãy để các con số nói nó bị kẹt ở đâu.

## Câu hỏi {#sec:cbn-runs-question}

*Trong mỗi lò phản ứng, dạng nào giữ kim loại, và một thứ lấy iodide đi giúp được lò nào?*

Các lần đo này được *tính ra, không phải đo được*. Một chương trình lấy hai định luật của chương này, chọn các con số của nó, rồi thêm những sai số nhỏ vào kết quả. Mọi lượng đều là bội số của các lượng trong lần 1. Mỗi lò có lần đo thứ nhất của chính nó, vì vậy các bảng *không* cho biết kim loại nào nhanh hơn.

:::: lab lab:cbn-who-is-slow (Hai lò phản ứng, mỗi lò tám lần đo) {kind=data data=carbonylation-runs}

| Lần | Kim loại | Iodomethane | Carbon monoxide | Iodide tự do | Chất giúp | Tốc độ với rhodium | Tốc độ với iridium |
| ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 1 | 1 | 1 | 1 | 1 | không | 1,01 | 0,99 |
| 2 | 2 | 1 | 1 | 1 | không | 2,02 | 2,00 |
| 3 | 1 | 2 | 1 | 1 | không | 2,06 | 1,03 |
| 4 | 1 | 1 | 2 | 1 | không | 1,03 | 1,92 |
| 5 | 1 | 1 | 1 | 2 | không | 1,01 | 0,56 |
| 6 | 1 | 1 | 1 | 4 | không | 0,95 | 0,35 |
| 7 | 1 | 1 | 1 | 1 | có | 0,99 | 1,87 |
| 8 | 1 | 2 | 4 | 2 | không | 2,00 | 1,87 |

Table: Các lần đo được tính ra. Chất giúp là một phức nhận lấy một nửa lượng iodide tự do.

1. Tính bốn cái bậc cho rhodium từ các lần 2 đến 5. Nếu tốc độ tăng theo thừa số $f$ khi lượng chất tăng gấp đôi, thì bậc là $\ln f/\ln 2$.
2. Làm như thế cho iridium.
3. Làm tròn mỗi bậc đến một số nguyên. Bậc nào phải làm tròn đi nhiều nhất?
4. Với mỗi kim loại, hãy nói cái gì phải đến với dạng đang chờ và cái gì phải rời nó. Viết ra công thức của dạng đang chờ.
5. Với iridium, tính lại bậc theo iodide chỉ từ lần 5 và lần 6. Nó có giống như từ lần 1 và lần 5 không?
6. Nhìn lần 7. Chất giúp làm gì trong mỗi lò? Hãy so với lần 4.
7. Che dòng cuối lại. Từ các bậc của bạn, hãy đoán trước lần 8 cho cả hai kim loại. Rồi mới nhìn.
8. Tốc độ với iridium theo công thức $(1 + 700x)/(1 + x)$, trong đó $x$ là tỉ số giữa phức có ba carbon monoxide và phức đang chờ. Giả sử $x = 0{,}01$ trong lần 1. Bao nhiêu phần acid đến từ phức hiếm?

::::

## So sánh {#sec:cbn-runs-compare}

| Thay đổi | Rhodium: thừa số | Bậc | Iridium: thừa số | Bậc |
| --- | ---: | ---: | ---: | ---: |
| kim loại × 2 | 2,00 | 1,00 | 2,02 | 1,01 |
| iodomethane × 2 | 2,04 | 1,03 | 1,04 | 0,06 |
| carbon monoxide × 2 | 1,02 | 0,03 | 1,94 | 0,96 |
| iodide tự do × 2 | 1,00 | 0,00 | 0,57 | −0,82 |

*Rhodium.* Một iodomethane phải đến, và không có gì phải rời đi. Hình vuông $\ce{[Rh(CO)2I2]^-}$ đứng chờ.

*Iridium.* Một carbon monoxide phải đến, và một iodide phải rời đi. Iodomethane đã ở trên kim loại rồi. Vậy $\ce{[CH3Ir(CO)2I3]^-}$ đứng chờ.

*Bậc không phải số nguyên.* Từ lần 1 và lần 5, bậc theo iodide là −0,82. Từ lần 5 và lần 6 là $\ln(0{,}35/0{,}56)/\ln 2 = -0{,}68$. Càng có nhiều iodide thì nó càng ít quan trọng. Vì sao? Phức đang chờ cũng có thể tự mình chuyển methyl của nó, một cách chậm chạp, và con đường này không cần mất iodide. Khi iodide đã đẩy lùi phức hiếm, những gì còn lại là con đường chậm.

*Chất giúp.* Với rhodium, nó không làm gì. Với iridium, nó mang lại thừa số 1,89. Như thế bằng carbon monoxide gấp đôi, vì cả hai việc đều làm thương số của carbon monoxide và iodide lớn gấp đôi.

*Lần 8.* Với rhodium, chỉ iodomethane là đáng kể, và tốc độ phải là 2. Với iridium, carbon monoxide gấp bốn và iodide gấp đôi làm thương số lớn gấp đôi, vậy tốc độ phải là tốc độ của lần 4. Chương trình khi không có sai số cho 2,00 và 1,86.

*Phần đóng góp.* Phức hiếm cho $700 \times 0{,}01 = 7$ phần và phức kia cho 1. Vậy $7/8 = 88$ phần trăm acid đến từ một nguyên tử iridium trong một trăm.

*Chắc chắn đến đâu?* Các sai số có độ rộng 2 phần trăm. Một bậc tính từ hai tốc độ như thế có sai số khoảng 0,04, vì sai số của hai tốc độ cộng thành $\sqrt 2 \times 2 = 2{,}8$ phần trăm, và $0{,}028/\ln 2 = 0{,}04$. Vậy 0,06 cho iodomethane coi như bằng không. Còn −0,82 thì *không* coi như bằng −1 được.

## Thay đổi một điều {#sec:cbn-runs-change}

Có người dựng một lò phản ứng thứ ba. Ở đó phức acetyl $\ce{[(CH3CO)M(CO)I3]^-}$ đứng chờ, vì hầu như không có carbon monoxide nào vào được chất lỏng. Các lần 2 đến 7 sẽ có những con số nào?

(2; 1; 2; 1; 1 và 1. Bậc theo carbon monoxide là một, như với iridium, nhưng iodide không quan trọng. Vậy các lần đo với iodide phân biệt được hai trường hợp. Đây là đầu bên phải của bánh xe rhodium: khi có quá ít carbon monoxide, @eq:cbn-rate dừng lại, và giai đoạn thứ ba là giai đoạn chậm.)
