---
title: Một cái lỗ nói lắp
source: content/B3-molecular-biology-for-chemists/13-sequencing/07-a-pore-that-stammers.md
source_hash: a08daf41
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi.

## Câu hỏi {#sec:sqc-pore-question}

Đây là mười hai đoạn đọc của một cái lỗ, đặt lên một văn bản đã biết. Loại lỗi nào thường gặp nhất, và nó nằm ở đâu? Tôi đoán các chữ *sai / thiếu / thừa* là thường gặp nhất.

::: lab lab:sqc-a-pore-that-stammers (Một cái lỗ nói lắp) {kind=data data=B3/pore-reads}

Năm 2020, một phòng thí nghiệm đưa kết quả của một lần chạy thử vào một kho lưu trữ mở [@ena2020lambda]. DNA ấy là của phage lambda, và cả 48 502 chữ của nó đều đã biết [@enalambda2026]. Một phage nhiễm vào vi khuẩn và không nhiễm vào gì khác. Chúng tôi đã lấy 4000 đoạn đọc đầu tiên, và một chương trình tìm chỗ của chúng trong văn bản đã biết [@li2018minimap].

::: figure fig:sqc-twelve-reads {fig=b3-13-data-twelve-reads width=1}
Các chữ từ 24 862 đến 24 901 của phage lambda, và mười hai đoạn đọc đầu tiên trong tệp đi ngang chúng. Dấu chấm là một chữ đúng. Chữ trên nền đỏ là chữ sai, dấu gạch là chữ thiếu, và chữ nhỏ phía trên hàng là chữ thừa.
:::

**Việc của bạn.**

1. **Đếm.** Với mỗi đoạn đọc trong @fig:sqc-twelve-reads, hãy đếm các chữ sai, thiếu và thừa. Viết ba tổng số ở phía dưới.
2. **Tỉ lệ lỗi.** Khúc này có 40 chữ. Cứ 100 chữ của văn bản thì có bao nhiêu lỗi?
3. **Chỗ.** Tám chữ A đứng cạnh nhau trong khúc này. Chúng là một phần năm số chữ. Bao nhiêu chữ thiếu nằm trong số đó?
4. **Bỏ phiếu.** Hãy cho mười hai đoạn đọc bỏ phiếu về chữ đứng trước tám chữ A, rồi về *số* chữ A. Cuộc bỏ phiếu nào đúng?
5. **Cả lần chạy.** Bảng dưới đây có số đếm của cả 3992 đoạn đọc đã tìm được chỗ. Một "dãy" là một hàng gồm cùng một chữ, và dãy dài 1 là một chữ có láng giềng khác nó ở cả hai bên. Hãy tính tỉ lệ các chữ thiếu và các chữ sai trong mỗi hàng của bảng.

**Bảng 1. Các dãy một chữ trong cả văn bản.**

| Độ dài của dãy | Số chữ đã xem | Thiếu | Sai |
| --- | ---: | ---: | ---: |
| 1 và 2 | 7 342 771 | 156 947 | 141 947 |
| 3 và 4 | 1 222 322 | 48 639 | 22 688 |
| 5 đến 8 | 214 594 | 21 364 | 3900 |

6. **Một câu.** Hãy viết một câu nói cái lỗ này làm kém điều gì, và một câu nói điều gì nó làm tốt như ở mọi chỗ khác.
:::

## Hãy so sánh {#sec:sqc-pore-compare}

*Bước 1.* Có 9 chữ sai, 16 chữ thiếu và 9 chữ thừa. Hơn một nửa số chữ sai đến từ đoạn đọc 8, và gần một nửa số chữ thừa đến từ đoạn đọc 115. Đoạn đọc 14 không có lỗi nào. Vậy các lỗi không rơi đều lên các đoạn đọc.

*Bước 2.* Đó là 34 lỗi trên $12 \times 40 = 480$ chữ, tức 7,1 lỗi cho 100 chữ. Trong cả lần chạy thì là khoảng 6 lỗi cho 100 chữ.

*Bước 3.* Chín trong 16 chữ thiếu nằm trong dãy tám chữ A. Dãy ấy là một phần năm của văn bản, thế mà hơn một nửa số chữ thiếu ở đó.

*Bước 4.* Mười một trong mười hai đoạn đọc nói G đứng trước dãy, và G là đúng. Với số chữ A, hãy bỏ ra các đoạn đọc 8 và 108, vì chúng có một chữ khác bên trong dãy. Mười đoạn còn lại bỏ phiếu như sau.

| Số chữ A | 6 | 7 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: |
| Các đoạn đọc | 64, 142, 156 | 12, 47, 105 | 14, 104, 115 | 98 |
| Số phiếu | 3 | 3 | 3 | 1 |

Sáu, bảy và tám, mỗi con số có ba phiếu. *Cuộc bỏ phiếu không tìm ra sự thật.*

Hai cuộc bỏ phiếu đến từ cùng những đoạn đọc. Cuộc thứ nhất gần như chắc chắn, còn cuộc thứ hai chẳng đáng giá bao nhiêu. Trong trường hợp thứ nhất, các lỗi do ngẫu nhiên; trong trường hợp thứ hai, mọi đoạn đọc có cùng một điểm yếu.

*Bước 5.* Các chữ thiếu là 2,1, 4,0 và 10,0 phần trăm. Các chữ sai là 1,9, 1,9 và 1,8 phần trăm.

::: figure fig:sqc-run-errors {fig=b3-13-data-errors-of-a-pore width=1}
Các chữ thiếu và các chữ sai theo độ dài của dãy, từ cả 3992 đoạn đọc đã tìm được chỗ. Trong một dãy bảy hoặc tám chữ, cứ sáu chữ thì mất một.
:::

*Bước 6.* Một câu trả lời có thể là: "Cái lỗ này làm mất chữ, và một chữ lặp lại càng dài thì càng mất nhiều. Nó có nhầm chữ này với chữ khác hay không thì không tuỳ vào dãy." Lí do nằm ở @sec:sqc-silence. Một chữ sai đến từ hai dòng điện trông giống nhau. Một chữ thiếu đến từ một khoảng thời gian mà không ai đo được tốt.

## Các con số này không làm được gì {#sec:sqc-pore-limits}

*Chúng là một lần chạy.* Đó là một lần chạy thử, được đưa vào kho lưu trữ năm 2020. Trang của kho lưu trữ nêu tên cái máy. Nó không nêu loại lỗ nào hay chương trình nào đã đổi dòng điện thành các chữ. Một cái lỗ khác và một chương trình khác cho những con số khác, nên không được viết bên dưới chúng rằng "một cái lỗ có sáu phần trăm lỗi".

*Chúng được đếm sau khi một chương trình đã đặt các đoạn đọc lên văn bản.* Trong một dãy, không ai nói được chữ *nào* trong tám chữ A bị thiếu. Chương trình phải đặt chỗ trống ở đâu đó, và nó đặt ở đầu bên trái. Chỉ có số lượng là thật.

*Tám trong 4000 đoạn đọc không tìm được chỗ.* Chúng là gì thì bảng này không nói được.
