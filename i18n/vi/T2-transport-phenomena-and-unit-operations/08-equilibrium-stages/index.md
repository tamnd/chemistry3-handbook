---
title: Các bậc cân bằng
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/index.md
source_hash: d192698b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:eqs-opening-shirt-and-buckets {fig=t2-08-opening-shirt-and-buckets width=1}
Ba cách dùng cùng một lượng nước. Ở (a), toàn bộ nước đi qua cái áo một lần. Ở (b), nước đến làm ba phần. Ở (c), nước gặp ba cái áo, hết cái này đến cái khác, và nước sạch nhất luôn đến với cái áo sạch nhất. Màu cho biết còn lại bao nhiêu xà phòng. Do tính ra.
:::

Bạn vừa giặt một cái áo, và bây giờ phải giũ cho hết xà phòng. Bên cạnh bạn là một xô nước sạch. Bạn cho cái áo vào cả xô? Hay bạn chia nước ra ba cái chậu nhỏ và giũ ba lần?

Ai giặt bằng tay thì phần nhiều biết câu trả lời. Giũ ba lần nhỏ thì sạch hơn giũ một lần lớn. Với các số tròn của chúng tôi, sau một lần lớn còn một phần tư xà phòng, còn sau ba lần nhỏ thì còn một phần tám (@fig:eqs-opening-shirt-and-buckets). Nước thì vẫn bằng ấy.

Nhưng còn cách thứ ba, và nó chỉ để lại một phần bốn mươi. Cách này không cần nhiều nước hơn, cũng không cần nước nóng hơn. Nó cần một *thứ tự* tốt hơn. Thứ tự ấy là gì, và vì sao nó làm được nhiều thế?

::: figure fig:eqs-three-views-stage {fig=t2-08-three-views-stage width=1}
Cùng một thứ dưới ba góc nhìn: một cái nồi kín đang sôi, các phân tử ở ranh giới giữa chất lỏng và hơi, và một điểm trên một đường cong.
:::

Câu trả lời cho cái áo cũng là câu trả lời cho một câu hỏi khác: làm sao tách hai chất lỏng mà chất nào cũng sôi? Một nồi hỗn hợp đang sôi cho một thứ hơi khá hơn chất lỏng một chút (@fig:eqs-three-views-stage). Hơi ấy không bao giờ tinh khiết. Nhà máy lặp lại bước nhỏ này hết lần này đến lần khác, và nó xếp các bước theo đúng thứ tự của những cái áo.

::: figure fig:eqs-look-here-first {fig=t2-08-look-here-first width=1}
Hãy nhìn vào đây trước. Một cái hộp, hai dòng vào, hai dòng ra. Hai dòng đi ra thì đồng ý với nhau. Cả chương làm từ cái hộp này.
:::

Vậy ta cần một ý, và nó là một cái hộp (@fig:eqs-look-here-first). Chúng tôi gọi nó là một bậc. Trong chương này bạn học xem một bậc làm gì, nối các bậc thành chuỗi ra sao, và vì sao một chuỗi không có đường về thì hầu như chẳng cho bạn gì.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói cái gì đi ra khỏi một bậc, và tính nó;
- đọc và vẽ giản đồ cho biết mỗi chất lỏng có hơi nào;
- nối các bậc thành chuỗi, và tính xem bạn được gì, mất gì;
- nói vì sao một phần sản phẩm phải quay về;
- vẽ đường làm việc từ một phép cân bằng, và bước những bước đầu tiên trên giấy;
- dùng cùng cái hộp ấy cho cái áo, cho cái phễu và cho cái tháp.

## Bạn đã sẵn sàng chưa?

1. Một bồn nhận 100 mol hỗn hợp, và 40 mol đi ra ở dạng hơi. Bao nhiêu đi ra ở dạng lỏng? Nguyên liệu có 50 mol chất A, và hơi có 30 mol A. Phần mol của A trong chất lỏng là bao nhiêu?
2. Trong hỗn hợp của hai chất lỏng giống nhau, A có phần mol 0,5. Ở nhiệt độ này, A tinh khiết có áp suất hơi 1,4 bar. Áp suất riêng phần của A là bao nhiêu?
3. Một đường thẳng đi qua (0; 0,2) và (1; 0,9). Độ dốc của nó là bao nhiêu?

Đây là câu trả lời. Ở câu 1 là 60 mol và 20/60 = 0,33. Ở câu 2 là 0,7 bar. Ở câu 3 là 0,7. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Một bồn tách nguyên liệu làm hai.** Cái gì vào thì ra, với từng chất một (@def:fls-flash). Phép cân bằng không nói mỗi lớp có bao nhiêu A. Bạn cần thêm một điều nữa: hai lớp đồng ý với nhau ở chỗ nào.

> **Định luật Raoult.** Khi các phân tử của hỗn hợp giống nhau, mỗi chất lỏng góp áp suất của chính nó lúc tinh khiết, nhân với phần mol của nó: $p_\mathrm{A} = x_\mathrm{A}\,p_\mathrm{A}^*$ (@law:mix-raoult). Các phần cộng lại thành áp suất chung (@eq:mix-total).

## Dự đoán

Một chất lỏng nửa benzene nửa toluene đang sôi. Bạn lấy chút hơi đầu tiên và biến tất cả chỗ ấy thành chất lỏng. Bạn lại đun sôi chất lỏng này, lấy hơi đầu tiên của nó, và cứ thế. Trong mỗi lần hơi, *tỉ số* giữa benzene và toluene lớn gấp 2,5 lần trong chất lỏng. Sau bao nhiêu bước như vậy thì nó là 99 phần trăm benzene?

- sau 2
- sau 5
- sau 20
- không bao giờ

Hãy ghi một câu trả lời. Rồi ghi thêm một con số nữa: nếu lúc đầu bạn có một bồn đầy, thì cuối cùng bạn còn bao nhiêu chất lỏng tinh khiết ấy? @sec:eqs-chain-of-boilings trả lời cả hai.

Benzene gây ung thư, và cả hai chất lỏng đều cháy. Trong chương này chúng chỉ là những con số trên giấy, và không ai cần có chúng trên bàn.
