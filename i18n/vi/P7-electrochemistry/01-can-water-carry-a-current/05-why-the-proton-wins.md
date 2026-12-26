---
title: Vì sao proton thắng?
source: content/P7-electrochemistry/01-can-water-carry-a-current/05-why-the-proton-wins.md
source_hash: 7b45dcd9
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong cuộc đua một giờ, ion $\ce{H+}$ đi xa gần gấp năm lần $\ce{K+}$. Một proton trần thì có thể nhanh, vì nó nhỏ đến thế. Nhưng trong nước không có proton trần. Nó ngồi trên một phân tử nước, thành $\ce{H3O+}$, và các phân tử nước khác bám vào đó. Phải mang nặng như vậy, đáng lẽ nó phải về cuối.

## Chạy tiếp sức mà không ai chạy {#sec:mob-relay}

Tập P4 đã gặp cùng câu đố này từ phía tốc độ phản ứng, và ở đó có sẵn bức tranh (@sec:cro-two-protons). Một proton sang phân tử nước kế bên, dọc theo một liên kết hydrogen. Rồi một proton *khác* rời phân tử ấy ở phía bên kia. Hãy nhìn @fig:mob-relay-of-protons. Sau hai bước ngắn, điện tích dương đã ở xa thêm hai phân tử, mà không phân tử nào đổi chỗ. Theodor Grotthuss nghĩ ra ý này năm 1806: mỗi nguyên tử oxygen chuyển đi một hydrogen và cùng lúc nhận một hydrogen khác [@wikipediagrotthuss2026]. Chi tiết các bước nối nhau thế nào thì đến nay vẫn còn bàn cãi.

::: figure fig:mob-relay-of-protons {fig=p7-01-relay-of-protons width=1}
Ba thời điểm của một cuộc chạy tiếp sức. Hydrogen được tô màu là hydrogen sắp chuyển. Dấu ở phía trên đi theo điện tích. Các phân tử ở yên tại chỗ. Hình vẽ phẳng, không theo tỉ lệ.
:::

Ion hydroxide làm ngược lại. Nó là một phân tử nước thiếu một proton. Một phân tử bên cạnh cho nó một proton, và bây giờ chỗ trống nằm ở phân tử bên cạnh. Vậy chỗ trống đi một chiều, còn các proton đi chiều kia. Trong cuộc đua, $\ce{OH-}$ về nhì.

Một bức tranh hay chưa phải là một lí do. Nếu $\ce{H+}$ đi như một viên bi thì có gì khác? Nước ấm loãng hơn nước lạnh, nên viên bi nào trong đó cũng nhanh lên. Từ 25 lên 50 °C, độ nhớt giảm 1,63 lần [@iapws2011]. Theo bảng năm 1920, $\ce{K+}$ nhanh lên 1,54 lần, gần bằng thế. Còn $\ce{H+}$ chỉ nhanh lên 1,33 lần [@fowle1920, page 352]. Trong @fig:mob-warm-water-carries-better, ion potassium đi theo nước, còn proton đi đường riêng. Điều này hợp với một hạt mang điện không bị kéo lê qua nước. Nhưng nó không chứng minh được cuộc tiếp sức, vì nó không nói proton làm gì thay vào đó.

::: figure fig:mob-warm-water-carries-better {fig=p7-01-warm-water-carries-better width=1}
Hai ion mang điện tốt hơn bao nhiêu lần so với lúc 25 °C. Các điểm từ Bảng 424 của [@fowle1920]. Đường cong là nghịch đảo độ nhớt của nước, tính bằng công thức của [@iapws2011]. Một viên bi trong chất lỏng trơn mịn sẽ ở ngay trên đường ấy.
:::

Có hai lời nhắc. Muốn chạy tiếp sức thì phải có một chuỗi phân tử nước, nên cách này dùng được trong nước và trong vài chất lỏng giống nước, không phải trong mọi chất lỏng. Và nó không làm cho giấm dẫn điện tốt. $\ce{H+}$ là hạt mang điện giỏi nhất, nhưng trong giấm, cứ 220 phân tử acid mới có một phân tử cho được $\ce{H+}$.

## Ai chở phần nào? {#sec:mob-share}

Trong một muối, cả hai loại ion đều mang điện, mà chúng không nhanh như nhau. Vậy chúng không chở những phần bằng nhau.

::: definition def:mob-transport-number (Số tải của ion) {lean="none: một định nghĩa"}
**Số tải của ion** B là phần dòng điện do loại ion này chở:
$$ t_\mathrm{B} = \frac{I_\mathrm{B}}{I} = \frac{c_\mathrm{B}\lambda_\mathrm{B}}{\sum_i c_i\lambda_i}. $$ {#eq:mob-share}
Nó không có đơn vị. Tất cả các số tải trong một dung dịch cộng lại bằng 1.
:::

Khi chỉ có một muối loại 1:1, nồng độ tự mất đi, và $t_+ = \lambda_+/(\lambda_+ + \lambda_-)$.

::: example ex:mob-share (Hai phần góp, và chúng làm gì với một acid)
Hệ là dung dịch loãng của $\ce{HCl}$ và của $\ce{KCl}$ ở 25 °C. Các ion dương chở phần nào?

*Acid.* $t(\ce{H+}) = 350/425{,}5 = 0{,}82$. Chloride có 0,18 còn lại.

*Muối.* $t(\ce{K+}) = 74{,}5/150{,}0 = 0{,}497$. Vậy hai ion của potassium chloride mỗi bên chở một nửa, chỉ lệch chưa đến 1 phần trăm.

*Phần góp ấy làm gì.* Hãy cho, trong đầu, một mol electron đi qua một hộp acid. Ở một bản cực, $\ce{H+}$ nhận electron và thành khí hydrogen. Ở bản kia, khí hydrogen lại thành $\ce{H+}$. Ở bản thứ nhất, một mol $\ce{H+}$ biến mất. Dòng điện đưa tới được bao nhiêu? Chỉ 0,82 mol. Vậy cuối cùng ở đó thiếu 0,18 mol $\ce{H+}$. Bây giờ có thừa dấu trừ không? Không: cũng trong lúc ấy, 0,18 mol $\ce{Cl-}$ đã đi khỏi. Chất lỏng cạnh bản cực đã mất 0,18 mol của cả acid, và nó vẫn trung hoà. Bản thứ hai thì được thêm đúng bấy nhiêu.
:::

::: figure fig:mob-share-of-the-current {fig=p7-01-share-of-the-current width=1}
Hai hàng ion, trước và sau. Hàng dương đi bốn chỗ và hàng âm đi một chỗ, như trong hydrochloric acid. Bốn điện tích dương và một điện tích âm đã đi qua vạch giữa, nên phần của ion dương là 0,8.
:::

Các hàng ion trong @fig:mob-share-of-the-current cho thấy phép đếm. Ở giữa hộp chẳng mất gì: cái gì rời một mẩu chất lỏng ở phía này thì cũng có bấy nhiêu vào ở phía kia. Chỉ hai đầu thay đổi. Ở đó, chất lỏng loãng đi tại một bản và đặc lên tại bản kia. Một bình điện mà bạn sạc quá nhanh gặp đúng rắc rối này, và Chương 9 tính xem nhiều nhất có thể có bao nhiêu ion đi tới được một bản cực.

::: figure fig:mob-check-share {fig=p7-01-check-share width=1}
Phần của ion dương trong tám dung dịch loãng ở 25 °C, tính từ các độ dẫn điện giới hạn. Câu hỏi 1 ở cuối mục này dùng đến nó.
:::

## Làm sao nhìn thấy phần góp? {#sec:mob-border}

Cộng 10 cho mỗi ion dương và bớt 10 của mỗi ion âm thì mọi tổng của những viên gạch vẫn như cũ. Vậy người ta đã chia 425,5 thành 350 và 75,5 bằng cách nào? Phải nhìn thấy một loại ion đi mà không có loại kia đi cùng.

Hãy hình dung một ống hẹp dựng đứng như trong @fig:mob-borders-that-move. Bên dưới là hydrochloric acid, và bên trên, rót thật nhẹ, là một muối có cùng ion âm nhưng ion dương chậm hơn. Dòng điện đẩy các ion dương đi xuống. Ranh giới giữa hai chất lỏng đi cùng chúng, nhanh đúng bằng $\ce{H+}$. Vì sao nó không nhoè ra? Giả sử một ion $\ce{H+}$ nhanh bị tụt lại giữa các ion chậm. Chất lỏng chậm dẫn điện kém, nên điện trường trong đó mạnh hơn. Nó đẩy kẻ đến muộn đi tới cho đến khi về lại với các ion cùng loại. Một ion chậm chạy vượt lên thì rơi vào điện trường yếu, và lại bị đuổi kịp. Ranh giới tự giữ cho mình sắc nét.

::: figure fig:mob-borders-that-move {fig=p7-01-borders-that-move width=1}
Một cái ống có hai dung dịch, trước và sau khi có dòng điện một lúc. Ranh giới đã đi xuống cùng các ion hydrogen. Mọi $\ce{H+}$ từng nằm giữa hai vạch đều đã qua vạch dưới. Hình vẽ một thí nghiệm, không theo tỉ lệ.
:::

Bây giờ hãy đếm. Trong lúc điện tích $Q$ đi qua, ranh giới quét qua thể tích $V$. Mọi $\ce{H+}$ của thể tích ấy đã qua vạch dưới, tức $cV$ mol, mang theo điện tích $cVF$. Đó là phần $t_+Q$ của toàn bộ. Vậy
$$ t_+ = \frac{z_+ c\,V F}{Q}. $$ {#eq:mob-border}
Với acid 0,1 mol/L và 10 C, phần góp 0,82 cho $V = 0{,}823 \times 10/(100 \times 96{\,}485) = \qty{8.5e-7}{m^3}$. Đó là 0,85 mL, đọc được trên một ống thuỷ tinh có vạch. Phần còn lại là kiên nhẫn và một nhiệt độ không đổi.

## Nhiều ion cùng lúc {#sec:mob-many}

Một chất lỏng thật có nhiều hơn một muối. Mỗi loại ion góp phần của mình:
$$ \kappa = \sum_\mathrm{B} c_\mathrm{B}\lambda_\mathrm{B}. $$ {#eq:mob-mixture}
Với các giá trị giới hạn, đây là một ước lượng cao hơn thật, như ở hầu hết chương này. Càng nhiều muối, nó càng cao quá.

Hãy cho một nhúm muối ăn vào giấm, 1,5 g trong 200 mL. Như thế có 0,128 mol/L $\ce{Na+}$ và bấy nhiêu $\ce{Cl-}$, còn $\ce{H+}$ vẫn ở gần 0,004 mol/L. Các phần là $3{,}8 \times 350$ cho $\ce{H+}$, $128 \times 50{,}9$ cho sodium và $128 \times 75{,}5$ cho chloride. Tổng cộng gấp 12 lần giấm lúc trước, và phần của $\ce{H+}$ tụt xuống còn 7 hoặc 8 phần trăm. Người chạy giỏi nhất gần như chẳng chở gì, vì có quá ít người như thế. *Bao nhiêu* thắng *nhanh thế nào*.

Bây giờ bạn đọc được @fig:mob-conductance-scale chưa? Từ thứ nước tinh khiết nhất đến loại acid dẫn điện tốt nhất, nó trải qua hơn bảy luỹ thừa của mười. Độ linh động của mọi ion thì nằm gọn trong một luỹ thừa. Phần còn lại là do số ion.

::: figure fig:mob-conductance-scale {fig=p7-01-conductance-scale width=1}
Độ dẫn điện của sáu chất lỏng ở 25 °C trên một thang luỹ thừa của mười. Các giá trị cho nước tinh khiết, nước uống và nước biển lấy từ [@wikipediaelectrolytic2026], của acid lấy từ [@hamer1970], còn hai loại giấm được tính trong chương này.
:::

Hãy trở lại các câu hỏi ở trang đầu. Ion mang điện, còn electron dừng lại ở kim loại. Ion đi vài xentimét trong một giờ, và cái đèn không chờ chúng. Ion nhỏ lại thường là ion chậm, vì nó kéo theo nhiều nước hơn. Hai loại ion chia nhau công việc theo tốc độ và số lượng của mình. Và phần chua của giấm chạy nhanh vì ở mỗi bước, điện tích lại đổi người mang.

::: check chk:why-the-proton-wins
1. Một cái cầu giữa hai chất lỏng nên có một muối mà hai ion nhanh như nhau. Bạn chọn muối nào trong @fig:mob-check-share? Chương 2 cho thấy nó dùng để làm gì.
2. Trong $\ce{NaOH}$, ion sodium có phần góp 0,21. Hãy tính phần của sodium trong $\ce{NaCl}$. Vì sao nó khác, dù vẫn là ion ấy?
3. Bạn thêm vào hydrochloric acid vừa đủ $\ce{NaOH}$ để trung hoà. Thể tích và số ion gần như không đổi. Độ dẫn điện tăng, giảm hay giữ nguyên?
4. Một hỗn hợp có 1 mmol/L $\ce{HCl}$ và 5 mmol/L $\ce{KCl}$. Ion nào chở phần lớn nhất?
:::
