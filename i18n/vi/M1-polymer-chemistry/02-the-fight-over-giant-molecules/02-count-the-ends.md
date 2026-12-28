---
title: Đếm các đầu mạch
source: content/M1-polymer-chemistry/02-the-fight-over-giant-molecules/02-count-the-ends.md
source_hash: dae3ddd8
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mạch nào cũng có hai đầu {#sec:gnt-two-ends}

Bạn đứng trong một căn phòng tối đầy dây thừng. Bạn không thấy chúng dài bao nhiêu. Nhưng bạn có thể sờ dọc sàn nhà và đếm các đầu dây. Bạn cũng biết tất cả các dây cộng lại nặng bao nhiêu. Một sợi dây dài bao nhiêu?

Một nửa số đầu dây là số sợi dây, và lấy tổng khối lượng chia cho số ấy thì được khối lượng của một sợi. Cả phương pháp chỉ có thế. Nó dùng được khi hai đầu của mạch khác phần giữa *về mặt hoá học*, để có một phản ứng tìm ra chúng và bỏ qua phần giữa.

Trong cellulose, một đầu của mỗi mạch là đặc biệt. Các vòng nối với nhau theo cách khiến vòng cuối ở một phía còn giữ một nhóm mà mọi vòng khác đã dùng mất. Trong một polyester, đầu mạch có thể là một nhóm acid (axit), và bạn đếm được các nhóm acid bằng cách chuẩn độ: một base (bazơ) nhỏ từng giọt vào cho đến khi acid phản ứng hết, và thể tích của nó cho ra số đếm.

::: figure fig:gnt-ends {fig=m1-02-ends-on-a-chain width=1}
Cùng 200 mắt xích, một lần là mười mạch 20 mắt xích và một lần là một mạch 200 mắt xích. Các đầu mạch màu đỏ. Hai mươi đầu đỏ so với hai.
:::

::: derivation der:gnt-mass-from-ends (Khối lượng mol từ số đầu mạch) {lean="none: một phép đếm và một phép chia"}
Gọi $m$ là khối lượng của mẫu và $n_\text{end}$ là lượng đầu mạch mà phản ứng tìm ra. Giả sử mỗi mạch có đúng một đầu như thế. Khi đó số mạch bằng số đầu mạch. Khối lượng mol là khối lượng chia cho lượng mạch, vậy
$$ M = \frac{m}{n_\text{end}} . $$ {#eq:gnt-ends}
Nếu phản ứng tìm ra cả hai đầu của mỗi mạch, số mạch bằng một nửa số đầu, và vế phải có thêm thừa số 2. Nếu các mạch dài ngắn khác nhau, $M$ là một trung bình trong đó mỗi mạch được tính một lần, vì phản ứng hỏi mỗi mạch một lần.
:::

Chương 3 đặt tên cho trung bình này. Ở đây chỉ cần nhớ ai được hỏi: các mạch, từng mạch một.

## Một gam và một cái burette {#sec:gnt-burette}

Có bao nhiêu đầu mạch? Ít, và mạch càng dài thì càng ít.

::: example ex:gnt-ends-in-a-gram (Số đầu mạch trong một gam)
Một mẫu có những mạch 5700 g/mol, và một mẫu khác có 225 000 g/mol. Đó là mẫu ngắn nhất và mẫu dài nhất của bài giảng. Mỗi mạch có một đầu đếm được. Trong 1,0 g có bao nhiêu đầu? Và chúng dùng hết bao nhiêu dung dịch base 0,10 mol/L?

Theo @eq:gnt-ends, lượng đầu mạch là $m/M$. Với các mạch ngắn, đó là
$$ n_\text{end} = \frac{\qty{1.0}{g}}{\qty{5700}{g/mol}} = \qty{0.175}{mmol}, $$
và với các mạch dài là 0,0044 mmol. Thể tích base cần dùng là 1,75 mL cho mạch ngắn và 0,044 mL cho mạch dài.

*Kiểm tra:* tỉ số của hai khối lượng mol là 39, và tỉ số của hai thể tích cũng thế.
:::

Bây giờ hãy nhìn thể tích thứ hai. Nó vào khoảng một giọt. Bạn muốn đo một thứ, và cái bạn phải đo là một giọt duy nhất bám trên thành thuỷ tinh.

::: figure fig:gnt-ends-per-gram {fig=m1-02-ends-per-gram width=1}
Số đầu mạch trong một gam theo độ dài của mạch. Năm điểm bên trái là các mẫu của trang mở đầu. Tính cho mỗi mạch một đầu đếm được.
:::

Giả sử bạn đọc thể tích được đến 0,03 mL. Khi đó 1,75 mL được biết đến 2 phần trăm, và không ai phàn nàn. Với các mạch 15 800 g/mol, bạn có 0,63 mL, và sai số là 5 phần trăm. Với các mạch 225 000 thì là 70 phần trăm. Phương pháp không gãy ở một điểm. Nó mờ dần đi (@fig:gnt-limit).

::: figure fig:gnt-limit {fig=m1-02-limit-of-the-titration width=1}
Khối lượng mol mà bạn sẽ báo cáo, khi thể tích sai 0,03 mL về phía này hoặc phía kia. Dải màu hẹp ở bên trái và loe ra như miệng kèn. Tính cho 1 g và một base 0,10 mol/L.
:::

Đây không phải là điều chúng tôi bịa ra. Con số lớn nhất tính từ đầu mạch trong bảng của bài giảng là 15 100. Với những mạch dài hơn, bài giảng nói, phân tử khối này "không thể xác định được" [@staudinger1953, page 406]. Hình vẽ cho bạn biết vì sao. Ngày nay bạn sẽ tìm được những cách đếm đầu mạch tốt hơn, bằng màu hoặc bằng phổ NMR, và mỗi cách đẩy miệng kèn sang phải. Không cách nào khép được nó lại.

## Khi phép đếm nói dối {#sec:gnt-when-it-lies}

@eq:gnt-ends cần những gì là đúng? Mỗi mạch có đúng số đầu mà bạn nghĩ. Và mọi thứ bạn đếm đều nằm trên một mạch. Cả hai điều đều có thể sai.

- *Chất bẩn có cùng nhóm.* Một chút acid nhỏ bị đếm như đầu mạch. Bạn thấy quá nhiều mạch, và $M$ ra quá nhỏ.
- *Nhánh.* Một mạch có một nhánh thì có ba đầu. Bạn tưởng nó là một mạch rưỡi.
- *Vòng.* Một vòng không có đầu nào. Phép đếm bỏ qua nó, nhưng cái cân thì không, và $M$ ra quá lớn.
- *Đầu bị mất.* Nhóm ở đầu mạch đã phản ứng với một thứ khác ở dọc đường. $M$ lại ra quá lớn.

::: remark rem:gnt-direction (Nó nói dối về phía nào?)
Với mỗi lỗi, bạn nói được con số dời về phía nào, trước khi biết nó dời bao nhiêu. Hãy tập thành thói quen. Khi hai phương pháp không khớp nhau, *phía lệch* thường cho bạn biết lỗi ở ai.
:::

::: check chk:gnt-mass-from-ends
@fig:gnt-check-ends có ba mẫu, mỗi mẫu 2,0 g. Mỗi mạch có một đầu đếm được.

1. Tính ba khối lượng mol.
2. Trong ba kết quả, bạn ít tin kết quả nào nhất, nếu lượng đầu mạch được biết đến 0,002 mmol?
3. Mẫu C có lẫn một chút acid nhỏ. Khối lượng mol thật của nó lớn hơn hay nhỏ hơn con số của bạn?
:::

::: figure fig:gnt-check-ends {fig=m1-02-check-mass-from-ends width=1}
Cho @chk:gnt-mass-from-ends. Các giá trị do chúng tôi đặt ra.
:::
