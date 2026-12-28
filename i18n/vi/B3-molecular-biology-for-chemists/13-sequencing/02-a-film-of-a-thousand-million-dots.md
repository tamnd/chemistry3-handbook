---
title: Một bộ phim có một tỉ chấm
source: content/B3-molecular-biology-for-chemists/13-sequencing/02-a-film-of-a-thousand-million-dots.md
source_hash: 91c488bb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái thang thì xếp trước rồi mới đọc sau. Việc này cần một khối gel, một làn và một giờ hoặc hơn, và cuối cùng một làn cho một văn bản. Có thể đọc *trong lúc* chuỗi đang dài ra không? Khi đó không phải xếp gì cả, và bạn có thể theo dõi nhiều văn bản cùng một lúc.

## Một chữ chặn gỡ ra được {#sec:sqc-undone}

Có một cái khó. Polymerase không đợi máy ảnh. Trong *E. coli* nó thêm hàng trăm chữ mỗi giây. Bạn sẽ phải giữ nó lại sau mỗi chữ, nhìn, rồi cho nó đi tiếp.

Chữ chặn của mục trước giữ nó lại vĩnh viễn. Vì thế các nhà hoá học đã làm ra một chữ chặn chỉ giữ *trong một lúc*. Nhóm OH ở đầu 3′ của nó có đó, nhưng một nhóm nhỏ đậy lên nó như cái nắp trên cây bút. Một chất màu treo trên chữ ấy, mỗi loại chữ một màu. Cả cái nắp lẫn chất màu đều cắt đi được, và khi đó đầu 3′ lại tự do như trước [@bentley2008].

::: figure fig:sqc-undone {fig=b3-13-stopper-that-can-be-undone width=1}
Một lượt: thêm một chữ, nhìn, giải phóng cái đầu. Rồi lại từ đầu.
:::

Một lượt có ba động tác.

1. *Thêm.* Cả bốn loại chữ đến cùng nhau, chữ nào cũng có nắp và chất màu của nó. Enzyme nhận chữ khớp, và cái nắp chặn nó lại.
2. *Nhìn.* Những gì không gắn vào thì được rửa đi. Một cái đèn làm các chất màu phát sáng, và màu cho biết chữ nào đã đến.
3. *Giải phóng.* Chất màu và cái nắp được cắt đi. Chuỗi đã sẵn sàng cho chữ tiếp theo.

Hãy so với cái thang. Ở đó chữ chặn thì hiếm, và mỗi chuỗi gặp nó một lần. Ở đây chữ *nào* cũng là chữ chặn, và chuỗi nào cũng bị dừng trong mỗi lượt. Cái từng là điểm kết thúc của chuỗi đã thành đèn đỏ ở một ngã tư.

Bốn loại chữ còn tranh nhau chỗ ấy, vì chúng có mặt cùng một lúc. Điều này giúp giữ các chữ sai ở ngoài.

## Vì sao là một chấm chứ không phải một phân tử {#sec:sqc-dots}

Một phân tử chất màu trên một phân tử DNA cho ít ánh sáng. Vì thế mỗi phân tử được chép *tại chỗ* trước khi bắt đầu đọc. Một mạch đơn được gắn vào một tấm kính, và người ta chép nó bằng những đoạn mồi cũng gắn vào tấm ấy. Các bản chép không bơi đi được. Sau vài lượt có một đốm nhỏ mang cùng một văn bản nhiều lần. Nó rộng khoảng một micrômét [@bentley2008]. Dưới kính hiển vi, nó là một chấm.

Giờ tấm kính mang được rất nhiều văn bản cạnh nhau, mỗi văn bản một chỗ riêng. Hãy chụp bốn bức ảnh trong mỗi lượt, mỗi màu một bức. Chấm nào sáng trong bức ảnh của G thì vừa thêm một chữ G.

::: figure fig:sqc-dots {fig=b3-13-dots-in-four-frames width=1}
Cùng một góc của tấm kính trong bốn lượt. Hãy theo một chấm từ bức ảnh này sang bức ảnh khác, và bạn đọc được văn bản của nó. Tự đặt ra cho trang này.
:::

Có chỗ cho bao nhiêu chấm? Giả sử mỗi micrômét vuông có một chấm. Khi đó một tỉ chấm cần một tỉ micrômét vuông, mà như thế chỉ là 10 cm², diện tích của một con tem lớn. Nếu mỗi chấm cho 150 chữ, một tấm cho $1{,}5 \times 10^{11}$ chữ. Đó là 49 lần độ dài của văn bản người.

::: definition def:sqc-read (Đoạn đọc) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **đoạn đọc** là dãy chữ mà một phương pháp cho ra từ một đoạn DNA, trong một lần đọc. Độ dài của nó là số chữ của nó. Một đoạn đọc không có địa chỉ: nó không nói mình đến từ chỗ nào của văn bản.
:::

Câu cuối cùng là câu quan trọng. Tấm kính không biết một chấm lấy văn bản của mình từ đâu. Nó cho một tỉ mẩu theo thứ tự mà máy ảnh tìm thấy chúng.

## Vì sao các đoạn đọc ngắn {#sec:sqc-out-of-step}

Một chuỗi có thể dài ra đến hàng nghìn chữ. Vì sao người ta dừng sau khoảng 150 lượt? Vì một chấm là một đám đông, và một đám đông phải bước đúng nhịp.

Trong mỗi lượt, vài chuỗi của chấm không nhận được chữ của mình, hoặc cái nắp của chúng không rời ra. Từ đó chúng chậm hơn một chữ. Vài chuỗi khác đi trước hai chữ. Khi đó chấm phát ra màu của chữ đúng, trộn với màu của các chữ láng giềng. Giả sử trong mỗi lượt có một tỉ lệ $f$ các mạch lạc nhịp. Sau $n$ lượt, tỉ lệ các mạch còn giữ đúng nhịp là
$$ s_n = (1 - f)^n . $$ {#eq:sqc-in-step}

::: figure fig:sqc-out-of-step {fig=b3-13-out-of-step width=1}
Tỉ lệ các mạch trong một chấm còn đúng nhịp, cho ba giá trị của $f$. Các giá trị là ví dụ và không thuộc về một cái máy nào.
:::

Với $f = 0{,}005$, tức một mạch trong hai trăm, 78 phần trăm còn đúng nhịp sau 50 lượt, 47 phần trăm sau 150 lượt và 22 phần trăm sau 300 lượt. Đó là cùng luỹ thừa như trong cái thang của @sec:sqc-how-far, và nó làm cùng một việc: *mỗi bước có thể gần như hoàn hảo, thế mà độ dài vẫn có hạn.*

Hãy để ý điều gì *không* phải là lí do. Các mạch không đứt, và enzyme không mệt. Nếu bạn đọc được một phân tử duy nhất, thì không có láng giềng nào lạc nhịp với nó được. Hãy giữ điều này cho mục sau.

## Một chữ tốt đến mức nào? {#sec:sqc-quality}

Một cái máy thấy một chấm sáng nửa xanh lục nửa đỏ thì không nên viết "G" rồi im lặng về nỗi nghi ngờ của mình. Vì vậy cạnh mỗi chữ có một con số cho xác suất $P$ rằng chữ này sai.

::: definition def:sqc-quality (Chất lượng của một chữ) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Chất lượng* của một chữ trong một đoạn đọc là $Q = -10 \log_{10} P$, trong đó $P$ là xác suất để chữ ấy sai [@wikipediaphred2026].
:::

$Q$ tăng thêm mười bậc thì lỗi ít đi mười lần.

| Chất lượng | Xác suất sai | Số lỗi trung bình trong 150 chữ |
| ---: | ---: | ---: |
| Q10 | 1 trên 10 | 15 |
| Q20 | 1 trên 100 | 1,5 |
| Q30 | 1 trên 1000 | 0,15 |
| Q40 | 1 trên 10 000 | 0,015 |

::: example ex:sqc-150-letters (Một trăm năm mươi chữ tốt)
Một đoạn đọc có 150 chữ, tất cả đều là Q30. Bao nhiêu phần các đoạn đọc như thế hoàn toàn không có lỗi?

Mỗi chữ đúng với xác suất 0,999, nên cả đoạn đọc đúng với $0{,}999^{150} = 0{,}86$. Khoảng một trong bảy đoạn đọc có lỗi ở đâu đó.

Với Q20, câu trả lời là $0{,}99^{150} = 0{,}22$. Một chữ "đúng 99 phần trăm" nghe thì hay, thế mà bốn trong năm đoạn đọc có lỗi.
:::

::: figure fig:sqc-quality {fig=b3-13-quality-in-tens width=1}
Tỉ lệ các đoạn đọc 150 chữ không có lỗi, theo chất lượng của các chữ.
:::

Con số ấy là một *lời khẳng định của cái máy*. Chưa ai nhìn chữ ấy lần thứ hai. Khi đặt các đoạn đọc cạnh một văn bản đã biết rõ, người ta kiểm tra được Q30 có thật sự nghĩa là một lỗi trong một nghìn chữ hay không. Một phòng thí nghiệm tốt làm việc này.

::: figure fig:sqc-check-dots {fig=b3-13-check-dots width=1}
Năm lượt của một góc nhỏ có ba chấm.
:::

::: check chk:sqc-dots
Hãy nhìn @fig:sqc-check-dots.

1. Đọc văn bản của các chấm 1 và 2.
2. Chấm 3 sáng bằng hai màu từ lượt thứ hai trở đi. Hãy nêu hai lí do khiến một chấm có thể như thế.
3. Trong một lượt, máy ảnh xê dịch đi một bề rộng của chấm. Điều gì xảy ra với các đoạn đọc?
4. Vì sao *cả* bốn loại chữ trong ống đều phải có nắp, kể cả những chữ không khớp?
:::
