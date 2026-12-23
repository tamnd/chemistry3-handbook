---
title: Câu trả lời chắc chắn đến đâu?
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/05-how-sure-is-the-answer.md
source_hash: 8af0aa49
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta có một lí thuyết mang trong mình một lỗi, và ta không biết lỗi ấy nằm ở đâu. Bảng số năm 1923 có 28 điểm. Đến giờ ta mới dùng một điểm. Bây giờ đến lượt 27 điểm kia lên tiếng.

## Lỗi nằm ở đâu? {#sec:sqz-pattern}

Với mỗi điểm, ta chia phần ammonia tính được cho phần đo được, với đúng khối khí đã ở trong ống: 76,2 phần trăm hydrogen, 23,5 phần trăm nitơ và 0,3 phần trăm argon. Rồi ta lấy trung bình ở mỗi áp suất.

| Áp suất theo atm | Số điểm | Khí lí tưởng, lệch theo phần trăm | Khí thực, lệch theo phần trăm |
| ------ | ------ | ------ | ------ |
| 10 | 8 | +5,5 | +6,1 |
| 30 | 7 | +3,8 | +5,3 |
| 50 | 7 | +2,6 | +5,0 |
| 100 | 6 | −1,2 | +3,1 |

Lệch +5 phần trăm nghĩa là ta tính ra 10,5 trong khi ống có 10,0.

Hãy đọc hai cột từ trên xuống. Với khí lí tưởng, độ lệch *đi bộ*, từ +5,5 đến −1,2. Trên đường nó đi qua số không, và gần chỗ ấy chính là lần trúng may mắn của @ex:sqz-ideal. Với khí thực, độ lệch ở trong khoảng +3 đến +6 với mọi áp suất. Nó lớn hơn, và nó gần như *đứng yên*. (Nó vẫn giảm một chút. Ta sẽ trở lại chuyện này ở @lab:sqz-ammonia-1923.)

Một độ lệch đứng yên thì đáng có hơn. Nó cho biết rằng một thứ đang sai, và thứ ấy không để ý gì đến áp suất. Trong phép tính, các hệ số hoạt áp để ý đến áp suất hơn mọi thứ khác, và ở 10 atmôtphe chúng gần như không có gì để nói. Thế mà chính ở đó độ lệch lại lớn nhất. Vậy lỗi chính không nằm ở chất khí. Nó phải nằm ở phần còn lại, và phần còn lại là $K$.

Một hằng số lớn quá 11 hay 12 phần trăm là đủ gây ra chuyện này, vì phần ammonia đi theo căn của $K$, hay kém hơn một chút. Một hằng số lấy từ những bảng số tốt làm sao lại lớn quá 12 phần trăm được? Bạn biết câu trả lời từ Chương 12. Chẳng cần nhiều.

## 0,35 kilôjun là bao nhiêu? {#sec:sqz-doubt}

Các bảng cho nhiệt tạo thành của ammonia là −45,90 kJ/mol [@janaf1998]. Uỷ ban CODATA nói $-45{,}94 \pm 0{,}35$ [@cox1989]. Chương 3 đã kể ±0,35 từ đâu ra. Người ta đốt ammonia, nhiệt tạo thành là hiệu nhỏ của những lượng nhiệt lớn, và một phần nghìn của một lượng nhiệt lớn thì không còn nhỏ nữa (@ex:tab-ammonia-by-burning). "0,35 kJ này ta sẽ phải trả giá", ta đã nói ở đó. Đây là hoá đơn.

::: example ex:sqz-uncertainty (Điều mà bảng số không biết)
Hệ vẫn là hỗn hợp ở 450 °C và 100 atmôtphe. Phần ammonia của nó có thể nằm cách câu trả lời của ta bao xa, nếu $\Delta_\mathrm{f}H^\circ$ của ammonia có độ không đảm bảo là 0,35 kJ/mol? Phương trình tạo ra hai phân tử, vậy $\Delta G^\circ$ có độ không đảm bảo là 0,70 kJ/mol. Trong $K$, đó là hệ số
$$ \mathrm{e}^{\qty{0.70}{}/\qty{6.013}{}} = \qty{1.12}{}. $$
Vậy $K$ nằm giữa $4{,}4 \times 10^{-5}$ và $5{,}5 \times 10^{-5}$. @eq:sqz-root cho 15,5 đến 16,9 phần trăm với khí lí tưởng. Với khí thực là 16,2 đến 17,6 phần trăm.

*Cách thứ hai.* Phần ammonia đi theo $\sqrt{K}$, vậy 12 phần trăm trong $K$ là 6 phần trăm trong $q$. Đường cong uốn xuống và để lại bảy phần mười của số ấy, tức là 4,2 phần trăm của 16,9, bằng 0,7. Khoảng của ta là $16{,}9 \pm 0{,}7$.
:::

Giá trị đo được 16,35 nằm trong khoảng này. Vậy lí thuyết tốt hơn chưa bao giờ mâu thuẫn với cái ống. Nó nói "từ 16,2 đến 17,6", còn ta thì nghe thành "16,9". Và lí thuyết khí lí tưởng nói "từ 15,5 đến 16,9" rồi trúng vào giữa. Một câu trả lời không kèm độ không đảm bảo đã khiến ta hỏi sai câu hỏi, đó là lí thuyết nào gần hơn.

Nỗi ngờ nào lớn, nỗi ngờ nào có thể quên đi? @fig:sqz-budget-of-errors đặt chúng cạnh nhau.

::: figure fig:sqz-budget-of-errors {fig=p3-13-budget-of-errors width=1}
Mỗi nỗi ngờ làm gì với 16,9 phần trăm ở 450 °C và 100 atmôtphe, tính bằng điểm phần trăm. Một phần trăm cho áp suất là do chúng tôi đoán, vì chúng tôi không có con số nào cho áp kế. Các số khác lấy từ những nguồn đã nêu trong bài.
:::

## Nỗi ngờ nào lớn bao nhiêu {#sec:sqz-budget}

Larson và Dodge biết nhiệt độ đến 0,5 °C. Trong $K$, đó là 1,2 phần trăm (@ex:sqz-ten-degrees), và trong phần ammonia là 0,07 điểm. Họ cho rằng sai số lớn nhất của một hằng số họ đo là 3 phần trăm, gộp mọi thứ trong thí nghiệm [@larson1923]. Như thế là 0,18 điểm. Nhiệt tạo thành thì gây ra 0,7. *Nỗi ngờ lớn nhất nằm trong bảng số, đâu phải trong ống.*

Câu chuyện rẽ sang một hướng lạ. Một phép phân tích khí của năm 1923, với sắt nóng và một dòng khí chậm, biết $K$ rõ hơn các nhiệt lượng kế bốn lần. Vậy sao ta lại dùng nhiệt lượng kế để đoán trước cái ống? Ta có thể lật ngược bài toán.

## Lật ngược lại {#sec:sqz-turned}

Hãy coi nhiệt tạo thành là ẩn số. Dịch nó đi một chút $\delta$, tính cả 28 điểm, và nhìn các độ lệch. Cứ dịch cho đến khi chúng nhỏ hết mức có thể (@fig:sqz-enthalpy-that-fits).

::: figure fig:sqz-enthalpy-that-fits {fig=p3-13-enthalpy-that-fits width=1 interactive=enthalpy-that-fits}
28 điểm của năm 1923 và một con số của bảng. Mỗi chấm là phần ammonia tính được chia cho phần đo được, với khí thực và đúng khối khí năm 1923. Ở đây nhiệt tạo thành là của bảng, và mọi chấm đều nằm quá cao.
:::

Độ dịch tốt nhất là +0,35 kJ/mol. Nó biến −45,90 thành −45,55 kJ/mol. Trung bình của các độ lệch đi từ +5,0 phần trăm về gần bằng không, và độ lệch lớn nhất là 2,7 phần trăm (@fig:sqz-errors-before-and-after). Một con số dời chỗ, và 28 điểm đứng vào hàng.

::: figure fig:sqz-errors-before-and-after {fig=p3-13-errors-before-and-after width=1}
Độ lệch trung bình ở mỗi áp suất, trước và sau khi dịch một lượng nhiệt đi +0,35 kJ/mol, như nhau trong cả hai hình. Với khí lí tưởng, cách này không ăn thua: dịch bao nhiêu đi nữa, độ lệch vẫn đi bộ theo áp suất.
:::

Đây có phải là một thắng lợi của việc chỉnh cho khớp, khi một con số tự do giải thích được mọi thứ? Hãy hỏi xem phép chỉnh *không* làm được gì. Dịch một lượng nhiệt thì $K$ ở đâu cũng thay đổi gần như cùng một số lần. Nó có thể nâng hay hạ mọi chấm cùng lúc. Nó không thể san phẳng một độ dốc. Với khí lí tưởng, trước khi dịch, độ lệch đi 6,7 điểm từ 10 đến 100 atmôtphe, và sau độ dịch hợp với chúng nhất, nó vẫn đi 5,5 điểm. Chỉ khi ta đưa $\phi$ vào, chúng mới phẳng ra. Vậy 28 điểm cho ta hai câu trả lời: đưa khí thực vào là đúng, và lượng nhiệt thì hơi quá lớn.

## Ngọn lửa đối với ống {#sec:sqz-three-heats}

Ta cần −45,55, còn bảng nói −45,90. Ta đã tìm ra điều gì mới chăng? Đã có người đến đó trước ta. Hãy mở chính trang ammonia trong các bảng JANAF [@janaf1998]. Những người lập bảng đã lấy lượng ammonia của Larson và Dodge cùng của ba nhóm khác, rồi tính ra nhiệt từ đó như ta đã làm, với dụng cụ tốt hơn cho phần khí thực. Bên cạnh, họ đặt các nhiệt lượng kế: nhiệt cháy, và nhiệt toả ra từ một dòng khí trong khi nó phản ứng. @fig:sqz-three-values-of-one-heat có danh sách của họ và con số của ta.

::: figure fig:sqz-three-values-of-one-heat {fig=p3-13-three-values-of-one-heat width=1}
Nhiệt tạo thành của ammonia ở 25 °C. Trên cùng là hai giá trị mà các bảng in ra, cùng khoảng của chúng. Ở giữa là kết quả của các nhiệt lượng kế, và bên dưới là kết quả từ cân bằng trong bốn cái ống, tất cả lấy từ trang ammonia của các bảng JANAF. Dưới cùng là con số do chúng tôi chỉnh cho khớp. Ba giá trị của thế kỉ 19, từ −47,7 đến −50,6, được bỏ ra ngoài. Số liệu: [@cox1989; @janaf1998].
:::

Với Larson và Dodge, họ có −45,52. Ba cái ống kia cho −45,44; −45,40 và −45,48, và hai trong số đó đứng ở áp suất 1 atmôtphe. Ở đó $\phi$ không có tiếng nói nào. Vậy nhân chứng thứ hai mà ta nên đòi hỏi đã có sẵn: người khác, ống khác, không vướng chuyện khí thực, và cùng một lượng nhiệt trong vòng 0,15. Bốn nhiệt lượng kế nói từ −45,90 đến −46,44. Hai nhóm không chồng lên nhau.

Những người lập bảng đã làm gì? Họ giữ −45,90, con số của nhiệt lượng kế có sai số công bố nhỏ nhất, và cho nó một khoảng ±0,4. Và họ viết rằng khoảng chênh 0,1 kilocalorie giữa ống và nhiệt lượng kế "remains unresolved", nghĩa là vẫn chưa có lời giải [@janaf1998]. Số ấy là 0,4 kJ/mol. Một con số in ra là một quyết định, và quyết định này do những người biết rõ cả hai phía đưa ra.

Giá trị của ta nằm trong khoảng của họ và ra ngoài khoảng của CODATA 0,04 kJ/mol. Đó chưa phải là mâu thuẫn. Một khoảng kiểu này không phải là bức tường, và con số của chính ta cũng có chỗ đáng ngờ. Ngờ bao nhiêu? Ta gọi tên được vài phần của nó. Một hằng số lệch 3 phần trăm thì làm nhiệt dịch đi 0,09 kJ/mol. Nếu ta lấy khí lí tưởng thì giá trị tốt nhất sẽ là −45,67, vậy một sai số bằng một phần mười trong $\phi$ chỉ đáng khoảng 0,01.

Còn các entropy? Ở 700 K, dịch $\Delta S^\circ$ đi 1 J/(K mol) trông giống hệt như dịch nhiệt tạo thành đi 0,35 kJ/mol. Nhưng CODATA biết ba entropy ở 25 °C đến 0,05; 0,004 và 0,003 J/(K mol) [@cox1989]. Gộp lại, đó là 0,1 trong $\Delta S^\circ$, tức là 0,04 kJ/mol. Chúng không thể là thủ phạm. Nhiệt dung của ammonia nóng cũng chẳng đáng ngờ hơn. Trang ấy cho nó, và cả entropy, đến 0,025 J/(K mol) ngay cả ở 1000 K [@janaf1998]. Dù vậy, trang ấy có một lời cảnh báo nhỏ: với Larson và Dodge, còn sót lại một độ trôi theo nhiệt độ, bằng 1,0 ± 0,6 J/(K mol) entropy cho một mol ammonia.

Các điểm của chính ta có phân biệt được nhiệt với entropy không? Về nguyên tắc thì được. Entropy dịch $\ln K$ đi như nhau ở mọi nhiệt độ, còn nhiệt thì dịch nó nhiều hơn ở chỗ lạnh. Trước khi dịch, độ lệch là 7,2 phần trăm ở 325 °C và gần 4 phần trăm ở phía nóng, vậy chúng chỉ về phía nhiệt. Nhưng ở 325 °C chỉ có một điểm. Chúng tôi sẽ không xây nhà trên một điểm ấy.

Vậy đây là một câu mà ta bảo vệ được: *Lượng ammonia năm 1923, các entropy của bảng và phương trình Peng-Robinson khớp với nhau nếu ammonia hình thành kèm khoảng 45,55 kJ/mol. Ba cái ống khác nói gần như thế. Các nhiệt lượng kế nói nhiều hơn 0,4, và trong những gì chúng tôi đọc, chưa ai cho biết vì sao.* Câu ấy yếu hơn "bảng số sai". Nó cũng nói được nhiều hơn hẳn câu "lí thuyết và thí nghiệm phù hợp với nhau".

## Tiếp theo bạn sẽ đo gì? {#sec:sqz-what-next}

Người ta đã thử lấy ammonia từ những cái ống khác, và nó đồng ý với cái ống đầu tiên. Vậy nhân chứng tiếp theo không được dùng chung dụng cụ nào với các ống, cũng không dùng chung với các ngọn lửa. Ánh sáng là một nhân chứng như vậy: Tập P6 cho thấy người ta lấy năng lượng và entropy của phân tử từ phổ của chúng như thế nào.

Hoá học tốt thường trông như thế này. Lí thuyết đúng, thí nghiệm nào cũng cẩn thận, và ở giữa chúng có bốn phần mười kilôjun chẳng ai đặt mua. Bạn có thể xua chúng đi bằng mấy chữ "phù hợp tốt". Hoặc bạn có thể hỏi chúng là của ai. Lần này câu hỏi dẫn từ một cái ống thép đến ngọn lửa ammonia trong một nhiệt lượng kế, và đến một câu in chữ nhỏ mà phần lớn người dùng bảng không bao giờ đọc.

::: check chk:how-sure
1. Một lí thuyết lệch +8, +4, 0 và −4 phần trăm ở bốn áp suất. Một lí thuyết khác lệch +5, +6, +5 và +6. Bạn sửa cái nào trước, và tìm lỗi ở đâu?
2. Nhiệt tạo thành của ammonia có độ không đảm bảo là 0,35 kJ/mol. Điều này làm gì với $K$ ở 25 °C, tính theo phần trăm? Vì sao nhiều hơn so với ở 450 °C?
3. @fig:sqz-check-what-to-measure kể bốn thí nghiệm mới. Thí nghiệm nào phân biệt được nhiệt sai với $\phi$ sai? Thí nghiệm nào phân biệt được nhiệt sai với entropy sai?
4. Một người bạn nói: "Bạn cứ dịch nhiệt cho đến khi khớp. Thế thì chẳng chứng minh được gì." Phần nào của câu này đúng?
:::

::: figure fig:sqz-check-what-to-measure {fig=p3-13-check-what-to-measure width=1}
Dùng cho câu 3. Bốn dự định cho thí nghiệm mới, trên giấy.
:::
