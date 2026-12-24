---
title: Khớp chính đường cong
source: content/P4-chemical-kinetics/03-honest-fits/02-fit-the-curve-itself.md
source_hash: 1be18f3c
translator: agent:vi-2026-12
reviewed_by: ""
---

Người ta lấy logarit vì họ có một cây thước. Thước chỉ phán xét được đường thẳng và không phán xét được gì khác, và trong một thời gian dài đó là một lí do tốt. Bạn thì có một cái máy cộng các bình phương trong nháy mắt. Đường có thẳng hay không, nó chẳng bận tâm.

Vậy ta hãy để các số đọc như chúng vốn có. Định luật nói rằng $c = c_0\,\mathrm{e}^{-kt}$. Chọn hai con số bất kì cho $c_0$ và $k$ thì bạn có một đường cong. Nó sẽ lệch khỏi các điểm vài milimét thuỷ ngân ở chỗ này chỗ kia. Đường cong tốt nhất là đường lệch ít nhất.

::: definition def:hon-sum-of-squares (Tổng các bình phương của một đường cong) {lean="none: một định nghĩa, không có gì để chứng minh"}
Các số đọc là $c_i$ ở các thời điểm $t_i$, và một định luật $f(t)$ có vài con số tự do trong đó. Tổng các bình phương là
$$ Q = \sum_{i=1}^{N} \big(c_i - f(t_i)\big)^2. $$ {#eq:hon-sum-of-squares}
Giá trị tốt nhất của các con số tự do là những giá trị làm cho $Q$ nhỏ nhất. Khi sai số của các điểm khác nhau, mỗi bình phương có trọng số $1/u_i^2$ đứng trước.
:::

Đây là tổng ở F3 (@eq:fit-sum-of-squares), với một đường cong ở chỗ của đường thẳng. Ta viết nó là $Q$, vì trong tập này $S$ là một tín hiệu.

::: figure fig:hon-squares-under-a-curve {fig=p4-03-squares-under-a-curve width=1}
Điều mà một chương trình cộng lại. Bên trái là một phỏng đoán tồi: $k$ = 0,060 mỗi phút với lượng lúc đầu 331 mmHg. Mỗi khoảng hở giữa điểm và đường cong là cạnh của một hình vuông, và các hình vuông thì lớn. Bên phải là đường cong tốt nhất: các hình vuông vẫn ở đó, nhưng không mắt nào thấy được.
:::

## Một thung lũng có một chỗ thấp nhất {#sec:hon-valley}

Mỗi cặp số $(k, c_0)$ cho một $Q$. Hãy coi các cặp là các chỗ trên một bản đồ, và $Q$ là độ cao của mặt đất. Khi đó khớp là đi bộ đến chỗ thấp nhất.

::: figure fig:hon-valley-of-squares {fig=p4-03-valley-of-squares width=1}
Bản đồ của lần chạy 26, với những đường có cùng $Q$. Chỗ thấp nhất ở $k$ = 0,0914 mỗi phút và $c_0$ = 339,8 mmHg, với $Q$ = 2,8 mmHg². Thung lũng dài và nằm nghiêng. Khi $k$ tăng thì $c_0$ cũng phải tăng, nếu không đường cong rời khỏi các điểm.
:::

Hai điều trên bản đồ này cho bạn biết một chuyện gì đó. Điều thứ nhất là con số ở chỗ thấp nhất. Đường cong lệch khỏi 16 điểm với tổng là 2,8, nên độ phân tán là $\sqrt{2{,}8/14} = 0{,}45$ mmHg. Như thế là nhỏ hơn mức 1 mmHg của áp kế. Làm sao một phép khớp lại tốt hơn số đọc được? Các con số của bài báo được lấy từ một đường cong mà các tác giả vẽ qua các số đọc của họ (trang 56). Một đường cong do bàn tay cẩn thận vẽ ra thì trơn hơn áp kế. Vậy các điểm trong bảng này phân tán ít hơn mức mà một dụng cụ cho, và độ không đảm bảo đo tính từ độ phân tán của chúng thì quá nhỏ. Hãy nhớ điều này.

Điều thứ hai là độ nghiêng. Hai con số bị buộc vào nhau. Ở @sec:an-end-that-nobody-knows ta sẽ phải trả giá cho điều đó.

Và vì sao $c_0$ bằng 339,8 mmHg, trong khi bài báo ghi 331,3 lúc đầu? Các tác giả bấm đồng hồ khi cái bình lạnh vào bể nước ấm, và họ nói rằng chỉ hiệu của các thời điểm mới có nghĩa (trang 56). Đường cong đã khớp đi qua 331,3 ở 0,28 phút, khoảng 17 giây sau số 0 của đồng hồ. Một cái bình cần một lúc mới ấm lên, nên điều này không lạ. Nếu bạn ép đường cong đi qua 331,3 ở thời điểm 0, bạn được $k$ = 0,0885 ± 0,0004, mẩu giấy thứ năm trên bàn. Các phần dư giảm từ +4 xuống −2 rồi quay lại, và trông chúng chẳng có gì là ngẫu nhiên. Hãy để lượng lúc đầu tự do, trừ khi bạn đã đo nó.

## Bằng tay, với chín tổng {#sec:hon-grid}

Bạn có thể tìm chỗ thấp nhất bằng bút chì. Lấy ba giá trị cho $k$ và ba giá trị cho $c_0$. Tính $Q$ cho chín cặp. Đánh dấu số nhỏ nhất, rồi làm một cái lưới mịn hơn quanh nó.

::: figure fig:hon-grid-by-hand {fig=p4-03-grid-by-hand width=1}
Chín tổng cho lần chạy 26, tính bằng mmHg². Số nhỏ nhất là 2,9, ở chính giữa. Cái lưới tiếp theo mịn gấp mười lần theo $k$, và nó nằm quanh chỗ này.
:::

Hãy nhìn dọc theo hàng $k$ = 0,0930. Giá trị nhỏ nhất ở đó nằm ở đầu bên phải, tại 342. Trong hàng $k$ = 0,0900 nó nằm ở đầu bên trái, tại 338. Đây lại là độ nghiêng ấy, nhìn thấy trong chín con số.

Đó là một việc làm trung thực, và mất khoảng mười phút với một bảng tính. Chúng tôi khuyên bạn làm một lần. Sau đó bạn biết một chương trình muốn nói gì khi nó báo "đã hội tụ" (converged).

::: figure fig:hon-walk-to-the-lowest {fig=p4-03-walk-to-the-lowest width=1 interactive=walk-to-the-lowest}
Hãy tự di chuyển $k$ và $c_0$, và nhìn đường cong, các khoảng hở và tổng. Đổi một con số đến khi $Q$ lại tăng, rồi đổi con số kia. Bạn đi xuống theo từng bậc thang, và độ nghiêng của thung lũng bắt bạn rẽ nhiều lần.
:::

## Một chương trình đi như thế nào {#sec:hon-how-a-program-walks}

Một chương trình không đi từng bước sang ngang. Nó đứng ở một chỗ, nhìn các độ dốc của đường cong, và giả vờ rằng ở gần chỗ này định luật là một đường thẳng theo $k$ và $c_0$. Với một đường thẳng thì không cần tìm chỗ thấp nhất, chỉ cần tính ra (@eq:fit-slope). Vậy chương trình nhảy đến đó, nhìn lại, rồi nhảy nữa. Từ 0,050 mỗi phút nó đến 0,0749; 0,0896; 0,0914, và ở lại đó. (F5 viết một chương trình như thế.)

Cách này chạy tốt khi phỏng đoán đầu tiên tốt. Khi không, có những chuyện lạ. Từ 0,20 mỗi phút, cũng công thức ấy nhảy đến −0,05, một phản ứng chạy ngược thời gian. Từ đó nó cần thêm năm cú nhảy mới về đến nhà. Từ 0,25 thì nó không về nhà nữa.

::: figure fig:hon-start-guess-matters {fig=p4-03-start-guess-matters width=1}
Độ cao của mặt đất theo $k$, với $c_0$ giữ ở 331,3 mmHg. Có một thung lũng và bên cạnh nó là một cao nguyên. Một đường cong có $k$ lớn thì bằng 0 ở mọi số đọc, và khi đó $k$ lớn đến đâu cũng không quan trọng. Các mũi tên cho thấy các cú nhảy từ 0,05 và cú nhảy đầu tiên từ 0,25.
:::

Các chương trình người ta bán thì cẩn thận hơn với những cú nhảy, và phần lớn thời gian bạn không thấy gì cả. Nhưng chúng cần bạn cho một chỗ bắt đầu. Hãy lấy nó từ đường thẳng của logarit: độ dốc của đường ấy là một phỏng đoán đầu tiên rất tốt, và đó là một cách dùng tốt cho nó. Sau đó hãy vẽ đường cong cùng với các điểm. Một chương trình đã lạc đường cũng in ra những con số kèm dấu ±.

::: example ex:hon-start-guess (Chỗ bắt đầu từ hai điểm)
Ở phút 3 còn 258,4 mmHg, và ở phút 10 còn 135,6. Giữa hai điểm, logarit giảm $\ln(258{,}4/135{,}6)$, trong $t = \qty{7}{min}$. Với $c_1 = \qty{258.4}{mmHg}$ và $c_2 = \qty{135.6}{mmHg}$, phỏng đoán đầu tiên là
$$ k = \frac{\ln(c_1/c_2)}{t} = \qty{0.0921}{1/min}. $$
Nó cách đường cong tốt nhất chưa đến 1 phần trăm.
:::

## Cùng một việc, hai lần {#sec:hon-same-thing-twice}

Bây giờ ta trả lời được câu hỏi ở cuối mục trước. Đường thẳng của logarit với các trọng số $c^2$ cho 0,09136. Đường cong cho 0,09137. Chúng bằng nhau có phải là tình cờ không?

Không. Nếu đường cong lệch khỏi một điểm một khoảng nhỏ $\delta$, thì đường thẳng của logarit lệch khỏi nó $\delta/c$. Bình phương lên rồi nhân với trọng số $c^2$, bạn được $\delta^2$. Hai người cộng cùng những bình phương ấy. Vậy đường thẳng có trọng số chính là phép khớp của đường cong, vẽ trên một tờ giấy khác. Nó đúng chừng nào các khoảng hở còn nhỏ so với $c$, còn đường cong thì không cần điều kiện ấy.

Vậy logarit có ích gì? Nó có ích cho mắt bạn. Một chỗ uốn ẩn trong một đường cong đi xuống sẽ nhảy ra khỏi một đường thẳng. Vậy hãy nhìn logarit, và khớp đường cong.

::: check chk:fit-the-curve-itself
1. Vì sao chương trình bình phương các khoảng hở trước khi cộng?
2. Một người bạn khớp một đường cong với 12 số đọc và được $Q$ = 40. Một người bạn khác có 60 số đọc và $Q$ = 150. Lần nào cũng có hai con số tự do. Các điểm của ai nằm gần đường cong hơn?
3. Chương trình của bạn nói $k$ = −340 mỗi phút cho một sự giảm dần. Bạn làm gì tiếp?
4. @fig:hon-check-lowest là một bản đồ của $Q$ cho một lần chạy khác. Hãy đọc cặp tốt nhất. Nếu có người nói với bạn rằng $k$ là 0,11, bạn lấy $c_0$ nào?
:::

::: figure fig:hon-check-lowest {fig=p4-03-check-lowest width=0.8}
Cho câu hỏi 4 của phần kiểm tra. Những đường có cùng $Q$ của một lần chạy tự đặt ra.
:::

Bạn đã có đường cong tốt nhất trong loại của nó. Loại ấy có đúng không?
