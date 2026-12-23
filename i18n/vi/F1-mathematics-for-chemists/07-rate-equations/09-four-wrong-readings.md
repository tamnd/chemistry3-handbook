---
title: Bốn cách đọc sai
source: content/F1-mathematics-for-chemists/07-rate-equations/09-four-wrong-readings.md
source_hash: 1e822582
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phương trình tốc độ có thể được giải không một lỗi nào mà vẫn bị đọc sai. Kinsey Bain và các đồng nghiệp mời 44 sinh viên nói to điều mình nghĩ trong lúc giải thích và dùng những phương trình như thế. Các tác giả muốn xem người ta ghép toán học với hoá học ra sao, và các sinh viên làm việc ấy theo rất nhiều cách khác nhau [@bain2018]. Gültekin Cakmakci giao các bài tập về tốc độ phản ứng cho 191 học sinh và sinh viên. Nhiều ý sai của học sinh phổ thông vẫn còn ở những người sắp trở thành giáo viên [@cakmakci2010].

Vậy không ai miễn nhiễm cả, và chính chúng tôi cũng đã rơi vào từng cái bẫy trong bốn cái này. Hãy trả lời câu hỏi trong mỗi khung trước khi đọc tiếp.

::: misconception mis:req-empty (B nhiều nhất khi A đã hết)
A biến thành B, và B biến thành C. Có người muốn được càng nhiều B càng tốt, nên cô ấy đợi cho đến khi A hết sạch. Đó có phải lúc tốt nhất để dừng không?

Không. Cô ấy đến quá muộn. Ở đỉnh, B được bao nhiêu thì mất bấy nhiêu, mà nó chỉ được thêm khi A vẫn còn (@sec:req-top). Với $k_1 = 0{,}10$ và $k_2 = 0{,}15$ mỗi phút, đỉnh đến sau 8,1 phút, và lúc ấy còn 44 phần trăm A. Sau 40 phút, A còn chưa đến 2 phần trăm, mà khi ấy B đã giảm xuống 3 phần trăm (@fig:req-empty-at-the-top). Hình ảnh nằm sau lỗi này là một cái xô đổ sang một cái xô khác. Nó sẽ đúng nếu B đợi cho đến khi toàn bộ A đã tới. Nhưng một phân tử B không đợi các phân tử khác.
:::

::: figure fig:req-empty-at-the-top {fig=f1-07-empty-at-the-top width=1}
Trái: một hình mà nhiều người vẽ, với đỉnh của B ở chỗ A hết. Phải: các đường cong với 0,10 và 0,15 mỗi phút. Ở đỉnh của B, một phần khá lớn của A vẫn còn.
:::

::: misconception mis:req-slow-first (Bước chậm phải đi trước, nếu không thì không tính)
Trong một bình, bước chậm là bước đầu trong hai bước, và trong một bình khác nó là bước sau. Các hằng số đều như nhau. Trong bình nào thì sản phẩm đến muộn hơn?

Không bình nào cả. Sản phẩm đợi cả hai bước, và bước chậm chiếm phần lớn hơn của thời gian đợi, dù nó đứng ở đâu (@sec:req-bottleneck). Điều mà thứ tự thay đổi là lượng B ở dọc đường. Khi bước chậm đi sau thì B dồn lại. Ý sai này có một cái lõi đúng, lấy từ một trường hợp riêng. Trong nhiều cơ chế, bước chậm là bước đầu, và khi ấy B hiếm đến nỗi bạn khó thấy nó.
:::

::: misconception mis:req-compute-now (Dấu bằng nghĩa là "tính đi")
Dòng chữ viết $\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}] - k_2[\mathrm{B}]$. Một bạn thay vào các lượng ban đầu, 64 và 0, với $k_1 = 0{,}10$ mỗi phút, và được 6,4. "Tốt," bạn ấy nói, "nghiệm là 6,4." Có đúng không?

Không. Bạn ấy đã tìm được độ dốc ở một thời điểm. Một phút sau, A ít hơn và đã có một ít B, và vẫn dòng ấy cho một con số khác, là 4,9 với $k_2 = 0{,}15$ mỗi phút (@fig:req-compute-now). Nghiệm của phương trình là cả một đường cong, và tại mỗi điểm của nó, độ dốc phải khớp với vế phải (@sec:req-answer-is-a-curve). Hãy đọc dấu ấy là "bằng, ở mọi thời điểm". Việc bạn ấy làm vẫn có ích. Đó là bước đầu tiên của chuyến đi bộ ở @sec:req-walk.
:::

::: figure fig:req-compute-now {fig=f1-07-compute-now width=1}
Một phương trình và nhiều độ dốc. Dòng ấy cho 6,4 mỗi phút lúc đầu, 2,8 sau ba phút, 0 ở đỉnh và −0,8 sau 20 phút. Nghiệm là đường cong có độ dốc đúng tại mọi điểm của nó.
:::

::: misconception mis:req-good-fit (Khớp tốt chứng tỏ cơ chế là đúng)
Đường cong của A → B → C lệch khỏi các điểm đo 1 phần trăm. Bản thân các điểm ấy đúng đến 1 phần trăm. Thế là cơ chế đã được chứng minh chăng?

Không. Ở @sec:req-swap, hai cơ chế, chậm rồi nhanh và nhanh rồi chậm, cho cùng một đường cong đến mọi chữ số. Cơ chế này khớp thì cơ chế kia cũng khớp, mà trong tự nhiên chỉ một trong hai xảy ra. Khớp kém có thể cho thấy một cơ chế là sai. Khớp tốt thì giữ nó lại trong cuộc đua, cùng với mọi cơ chế khác cho cùng đường cong ấy. Muốn chọn giữa chúng, bạn cần một thí nghiệm mà chúng dự đoán khác nhau, như sợi dây nóng ở @sec:req-decide.
:::

::: check chk:four-wrong-readings
Câu nào trong các câu sau là sai? Hãy sửa lại. (a) "Ở đỉnh của mình, B nhiều bằng A." (b) "Khi bước thứ hai chậm, B dồn lại." (c) "Tôi đã đo C từng phút một, rất cẩn thận. Vậy tôi biết bước nào là bước chậm." (d) "Lúc đầu nồng độ của B bằng không, nên độ dốc của nó cũng bằng không."
:::
