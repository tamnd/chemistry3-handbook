---
title: Bốn chất rắn, ba chất lỏng và một cái thước
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/09-four-solids.md
source_hash: dc3fcd4a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cái thước, một máy tính bỏ túi cùng các hình và bảng dưới đây, hoặc một bảng tính và tệp `data/P8/four-solids`. Các ảnh và các góc lấy từ một bộ dữ liệu mở của một phòng thí nghiệm chế tạo máy đo góc tiếp xúc [@saini2026]. Chúng tôi đã đo các bề rộng và chiều cao trên ảnh. Chưa có người thứ hai nào kiểm tra lại.

## Câu hỏi {#sec:wtn-ask-four-solids}

Một cái máy vẽ hai đường thẳng lên một bức ảnh và in ra một góc có một chữ số sau dấu phẩy. Cái thước có tìm được đúng như thế không? Và nếu nước có góc lớn hơn một chất lỏng khác thì chất rắn có giữ nước yếu hơn không?

::: figure fig:wtn-six-drops {fig=p8-03-six-drops width=1}
Sáu giọt chất lỏng với cây kim còn cắm bên trong. Dưới mỗi chân giọt, bạn thấy ảnh gương của giọt trong tấm phẳng. Các đường và các số màu xanh là của phòng thí nghiệm. Ảnh: G. S. Saini và Droplet Lab Research Team [@saini2026], CC BY 4.0.
:::

::: lab lab:wtn-four-solids (Cái thước so với cái máy) {kind=data data=P8/four-solids materials=none}

Bảng thứ nhất cho góc của ba chất lỏng trên bốn chất rắn. Mỗi số là trung bình của hai hoặc ba bức ảnh ở 22 °C. "Phía trước" nghĩa là chất lỏng đang được bơm vào giọt, và "phía sau" nghĩa là chất lỏng đang được hút ra. Ở những ô ghi "không có", chúng tôi không lấy được số nào như thế từ dữ liệu.

| Chất rắn | nước, phía trước | phía sau | glycerol, phía trước | phía sau | ethylene glycol, phía trước | phía sau |
| -------------- | -------- | -------- | -------- | -------- | -------- | -------- |
| Teflon | 107,2° | 87,6° | 102,0° | 80,0° | 81,8° | 56,6° |
| nylon | 91,0° | 52,5° | 75,2° | không có | 57,0° | không có |
| thuỷ tinh hữu cơ | 77,6° | 60,7° | 77,8° | 55,3° | 54,9° | 37,1° |
| thuỷ tinh | 43,7° | không có | 53,1° | không có | 27,7° | không có |

Các sức căng là 72,5 mN/m cho nước, 63,4 cho glycerol và 48,4 cho ethylene glycol [@dropletlabtensions2026].

**Việc của bạn.**

1. Trong mỗi bức ảnh của @fig:wtn-six-drops, hãy đo bề rộng $w$ của chân giọt và chiều cao $h$ của giọt tính từ chân, theo milimét trên trang giấy. Tính góc theo @eq:wtn-cap.
2. So sánh từng kết quả với trung bình của hai số trong ảnh. Độ chênh có lúc dương và có lúc âm không?
3. Nêu một nguyên nhân làm cái thước cho kết quả quá nhỏ ở mọi giọt.
4. Tính công bám dính cho cả mười hai cặp, với các góc phía trước (@eq:wtn-adhesion).
5. Hãy nhìn bốn công của mỗi chất lỏng, và ba công của mỗi chất rắn. Nhóm nào trong hai nhóm nằm sát nhau hơn?
6. Trên Teflon, nước cho góc 107° và ethylene glycol cho góc 82°. Teflon có giữ ethylene glycol mạnh hơn không? Hãy trả lời bằng các số của bạn, và so sánh chúng với sức mà mỗi chất lỏng giữ chính mình.
7. Một giọt nước và một giọt ethylene glycol bám trên một bức tường Teflon. Chân của hai giọt rộng như nhau. Giọt nào được giữ mạnh hơn (@eq:wtn-hold)?

:::

Hãy tự làm trước. Phần còn lại của trang có kết quả của chúng tôi.

## So sánh {#sec:wtn-compare-four-solids}

| Ảnh | bề rộng và chiều cao chúng tôi đo, pixel | theo cái thước | đường vẽ của phòng thí nghiệm | độ chênh |
| ------------------------ | -------- | -------- | -------- | -------- |
| nước trên Teflon | 697; 366 | 93° | 109° | −16° |
| ethylene glycol trên Teflon | 619; 226 | 72° | 82° | −10° |
| nước trên thuỷ tinh hữu cơ | 672; 245 | 72° | 78° | −5° |
| nước trên nylon | 577; 253 | 83° | 90° | −7° |
| nước trên thuỷ tinh | 690; 115 | 37° | 43° | −6° |
| ethylene glycol trên thuỷ tinh | 1017; 105 | 23° | 27° | −4° |

Table: Các pixel là của những bức ảnh ở kích thước ban đầu, không phải của trang này. Chỉ tỉ số là quan trọng.

**Cái thước lúc nào cũng cho kết quả quá nhỏ.** Một lỗi của bàn tay sẽ lệch về cả hai phía. Lỗi này chỉ lệch về một phía, nên nó có nguyên nhân. Trọng lượng ép các giọt bẹt xuống (@fig:wtn-weight-flattens), và một giọt bẹt không phải là một phần của quả cầu. Cây kim cũng góp phần, vì nó giữ một ít chất lỏng ở trên cao hoặc hút một ít vào. Chúng tôi không nói được mỗi phần lớn bao nhiêu, vì các bức ảnh không có thước tỉ lệ.

**Ở đâu hai bên hợp nhau nhất?** Độ chênh nhỏ nhất là ở ethylene glycol trên thuỷ tinh. Nhưng hãy nhìn các số như những phần: 4° của 27° nhiều hơn 5° của 78°.

::: figure fig:wtn-work-of-twelve {fig=p8-03-work-of-twelve width=0.95}
Công bám dính của mười hai cặp. Mỗi hàng là một chất rắn, và mỗi dấu là một chất lỏng. Ba dấu nằm sát nhau trên Teflon, và xa nhau trên thuỷ tinh. Tính từ các trung bình của [@saini2026].
:::

| Công bám dính, mJ/m² | nước | glycerol | ethylene glycol |
| -------------- | -------- | -------- | -------- |
| Teflon | 51 | 50 | 55 |
| nylon | 71 | 80 | 75 |
| thuỷ tinh hữu cơ | 88 | 77 | 76 |
| thuỷ tinh | 125 | 101 | 91 |
| sức giữ chính mình, $2\gamma$ | 145 | 127 | 97 |

**Chất rắn quyết định công.** Trên Teflon, ba chất lỏng cần 50 đến 55 mJ/m², gần như nhau. Với cùng một chất lỏng, công đi từ 51 đến 125. Vậy công bám dính chủ yếu là của chất rắn, ít nhất với ba chất lỏng này.

**Thế thì góc là gì?** Teflon giữ cả hai chất lỏng mạnh như nhau. Nhưng nước giữ chính mình bằng 145, còn ethylene glycol bằng 97. Phần của nước là 35 %, phần của ethylene glycol là 57 %, và góc chỉ cho thấy phần ấy (@eq:wtn-share). *Nước đứng cao trên Teflon vì nước giữ lấy nước, chứ không phải vì Teflon đẩy nó ra.*

**Trên tường.** Với nước, dấu ngoặc trong @eq:wtn-hold là $0{,}042+0{,}296 = 0{,}338$, còn với ethylene glycol là $0{,}550-0{,}143 = 0{,}408$. Nhân với sức căng, ta được 24 và 20 mN/m. Nước được giữ mạnh hơn một chút, dù nó "không thấm ướt" bức tường.

## Nếu số của bạn lạ {#sec:wtn-strange-rulers}

| Bạn thấy gì | Có thể là do đâu |
| ------------------------------ | ---------------------------------------- |
| các góc lớn gấp đôi góc của chúng tôi | bạn đã đo xuống tận cuối ảnh gương; chân giọt là chỗ các đường màu xanh bắt đầu |
| góc của giọt thứ nhất lớn hơn 100° | bạn đã lấy chỗ rộng nhất của giọt chứ không phải chân giọt, hoặc ngược lại; hãy thử cả hai |
| công của nước lớn hơn 145 mJ/m² | cosin đã được tính với góc ở một đơn vị khác |

## Thay đổi một điều {#sec:wtn-change-the-liquid}

Bộ dữ liệu có một chất lỏng thứ tư, dầu silicone. Trên Teflon, nó có góc 24°, còn trên ba chất rắn kia nó loang bẹt ra. Sức căng của nó không có trong bảng của chúng tôi. Hãy giả sử công trên Teflon lại gần 52 mJ/m². Từ góc này suy ra sức căng nào? (Bạn nên được 27 mN/m.) Rồi hãy tìm sức căng của một loại dầu silicone trong bảng thông số của nó, và xem lời đoán "một công cho mọi chất lỏng" tốt đến đâu.
