---
title: Nên viết gì?
source: content/A3-instrumental-analysis/03-the-smallest-amount/04-what-to-write.md
source_hash: 20030f15
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tìm thấy chưa phải là đo được {#sec:det-found-not-measured}

Một cốc cho 46,6 đơn vị. Số này cao hơn vạch nhiều, vậy trong cốc có manganese. Đường chuẩn đổi 6,6 đơn vị thành 1,6 µg/L. Bạn có được in "1,6 µg/L" không?

Hãy nhìn độ phân tán. Một số đọc run khoảng 2 đơn vị, ứng với 0,5 µg/L. Vậy kết quả của bạn là $1{,}6 \pm 0{,}5$ µg/L, và độ không đảm bảo bằng 30 phần trăm của giá trị. Bạn biết là *có*. Còn có bao nhiêu thì bạn biết rất kém.

::: example ex:det-error-at-the-limit (Ba mươi phần trăm và mười phần trăm)
Độ phân tán của một số đọc thì như nhau ở mọi chỗ gần sàn. Nó chiếm bao nhiêu phần của tín hiệu, khi tín hiệu bằng 3,3 lần độ phân tán, và khi bằng mười lần?

Ở $3{,}3\,s$, phần ấy là $s/(3{,}3\,s) = 0{,}30$, tức là 30 phần trăm. Ở $10\,s$, nó là $s/(10\,s) = 0{,}10$, tức là 10 phần trăm.

*Có hợp lí không?* Trong mô hình của ta, mười lần độ phân tán là 20 đơn vị, tức là 5 µg/L. Độ không đảm bảo của một số đọc vẫn là 0,5 µg/L. Nhiễu không thay đổi. Chỉ có tín hiệu lớn hơn.
:::

::: figure fig:det-error-floor {fig=a3-03-error-near-the-floor width=1}
Độ phân tán của một số đọc, tính thành phần của lượng chất, trong mô hình của ta. Ở giới hạn phát hiện nó là 30 phần trăm, và ở 5,0 µg/L nó là 10 phần trăm.
:::

Đường cong trong @fig:det-error-floor không có bậc nào, nên một lần nữa phải có người quyết định. Nhiều phòng thí nghiệm lấy mười lần độ phân tán [@harveylimit2026], và bản hướng dẫn về thuốc cũng vậy [@fdaq2r22024]:

::: definition def:det-quantification (Giới hạn định lượng) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Giới hạn định lượng** (limit of quantification) là lượng nhỏ nhất mà phương pháp còn cho được một con số kèm một độ không đảm bảo nói rõ. Khi lấy mười lần độ phân tán của mẫu trắng, nó là
$$ x_\mathrm{LOQ} = \frac{10\,s_\mathrm{B}}{b_1} , $$ {#eq:det-loq}
và một số đọc ở lượng này có độ phân tán bằng 10 phần trăm giá trị của nó.
:::

Thế là có ba vùng, và ở mỗi vùng bạn được nói một điều khác nhau (@fig:det-zones).

::: figure fig:det-zones {fig=a3-03-three-zones width=1}
Ba vùng cho một *số đọc* trong mô hình của ta. Ranh giới thứ nhất là cái vạch ở 0,82 µg/L, ranh giới thứ hai là giới hạn định lượng ở 5,0 µg/L. Lời hứa, 1,6 µg/L, không phải là ranh giới giữa hai vùng. Đó là điều bạn viết khi một số đọc rơi vào vùng thứ nhất.
:::

## Năm kết quả và năm câu {#sec:det-five-sentences}

Năm mẫu đã được đọc. Đường chuẩn của ta đổi số đơn vị thành những con số sau. Trong báo cáo nên viết gì?

::: figure fig:det-words {fig=a3-03-words-for-a-report width=1}
Năm kết quả của mô hình, và điều người đọc nên được thấy.
:::

Hãy đi qua @fig:det-words từ trên xuống.

- *7,3 µg/L.* Nó cao hơn giới hạn định lượng. Hãy viết con số kèm độ không đảm bảo.
- *2,9 µg/L.* Nó cao hơn vạch, vậy là có cái gì đó. Nó thấp hơn 5,0, vậy con số còn thô. Hãy viết rằng đã tìm thấy và rằng lượng ấy nhỏ hơn 5,0 µg/L. Bạn được ghi thêm con số thô nếu ghi kèm độ không đảm bảo của nó.
- *0,3 µg/L.* Nó thấp hơn vạch. Mẫu trắng trông như thế đấy. Hãy viết "không phát hiện, nhỏ hơn 1,6 µg/L".
- *−0,4 µg/L.* Nó thấp hơn trung bình của các mẫu trắng. Đây không phải là lỗi, và cứ hai mẫu trắng thì một mẫu như vậy. Câu viết vẫn như trên: "không phát hiện, nhỏ hơn 1,6 µg/L".
- *Cái chai bị vỡ.* Hãy viết "không đo". Đó không phải là một kết quả, và không ai được tưởng nó là kết quả.

Vì sao trong câu thứ ba lại là 1,6 mà không phải 0,82? Vì người đọc không cần biết cái vạch của bạn ở đâu. Người ấy muốn biết trong nước của mình có thể có bao nhiêu. Nếu có 1,6 µg/L hoặc hơn, thì trong ít nhất 95 trên 100 trường hợp bạn đã thấy nó. Đó là lời hứa, và chữ "nhỏ hơn" nói lời hứa ấy cho người đọc.

::: pitfall pit:det-half-a-sentence ("Không phát hiện" mới là nửa câu)
Khi thiếu con số, mấy chữ này nói cùng một điều cho một cái máy tìm ra được một phần triệu gam và cho một cái máy chưa bật. Nửa thứ hai là "nhỏ hơn", rồi đến giới hạn. Nửa thứ ba, cho ai thích đếm kiểu ấy, là giới hạn đã được tính bằng cách nào.
:::

*Hãy giữ lại các con số gốc.* Bản báo cáo là cho người đọc. Trong sổ của bạn, 0,3 vẫn là 0,3 và −0,4 vẫn là −0,4. Nếu bạn viết số 0 vào chỗ của chúng, thì trung bình của nhiều mẫu trắng không còn bằng 0 nữa, và mọi điều bạn còn có thể học từ chúng đều mất.

## Trung bình của những gì không thấy {#sec:det-mean-with-less-than}

Phòng thí nghiệm xét nghiệm nước của mười cái giếng. Sáu giếng cho con số: 1,9; 2,2; 2,4; 3,0; 3,5 và 5,0 µg/L. Với bốn giếng còn lại, danh sách ghi "nhỏ hơn 1,6". Trung bình là bao nhiêu?

Bạn phải đặt *một cái gì đó* vào chỗ của bốn giếng ấy. Có ba thói quen (@fig:det-zeros).

::: figure fig:det-zeros {fig=a3-03-zeros-in-a-mean width=1}
Cùng mười cái giếng ấy, ba lần. Các chấm rỗng là bốn giếng ghi "nhỏ hơn 1,6". Bên trái chúng được tính là 0, ở giữa là một nửa giới hạn, và bên phải là bằng giới hạn. Một mô hình.
:::

- Với số 0, trung bình là $18{,}0/10 = 1{,}8$ µg/L.
- Với một nửa giới hạn, nó là $(18{,}0 + 4 \times 0{,}8)/10 = 2{,}1$ µg/L.
- Với chính giới hạn, nó là $(18{,}0 + 4 \times 1{,}6)/10 = 2{,}4$ µg/L.

Con số nào đúng? Chẳng con số nào là đo được. Nhưng có hai con số dùng được, số đầu và số cuối. Chúng là hai bức tường: bốn giếng kia không thể có ít hơn 0, và hầu như không thể có nhiều hơn giới hạn. Vậy trung bình nằm giữa 1,8 và 2,4 µg/L. *Đây* là một câu đúng. Còn một nửa giới hạn là một phỏng đoán trông như một phép đo.

Và bây giờ là một điều bất ngờ. Đừng hỏi trung bình nữa, hãy hỏi *trung vị*, tức là cái giếng ở chính giữa danh sách. Với mười giếng, nó nằm giữa giếng thứ năm và giếng thứ sáu. Bốn giếng chưa biết đều ở đầu thấp, dù chúng là bao nhiêu. Vậy giếng thứ năm là 1,9, giếng thứ sáu là 2,2, và trung vị là 2,05 µg/L. Không cần thói quen nào cả. Chừng nào số giá trị nấp dưới giới hạn còn ít hơn một nửa, trung vị chẳng bận tâm đến chúng.

::: check chk:det-report
@fig:det-check-report là một trang báo cáo.

1. Có một dòng làm người đọc hiểu lầm nhiều hơn mọi dòng khác. Dòng nào?
2. Bạn sửa nó thế nào?
:::

::: figure fig:det-check-report {fig=a3-03-check-repair-a-report width=0.9}
Dùng cho @chk:det-report. Bốn dòng trong báo cáo về một vòi nước. Một mô hình.
:::

Trở lại bàn bếp. "Không phát hiện," bản báo cáo nói. Nếu có nửa câu thứ hai, nó sẽ nói: "không phát hiện, nhỏ hơn 1,6 µg/L". Khi ấy chẳng ai phải hỏi ta nữa. *Trong cốc vẫn có thể có bao nhiêu manganese?* Tới khoảng 1,6 µg trong một lít. *Con số ấy là bao nhiêu?* Nó nằm trong sổ của phòng thí nghiệm, đâu đó thấp hơn 0,82. *Ai đã quyết định?* Con người, bằng một cái vạch và hai khả năng sai.
