---
title: Mililít của ai?
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/04-whose-millilitres.md
source_hash: a2ea0496
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại với một lít mà chỉ có 965 mL. Ta đã hỏi phần chỗ bị mất là của ai. Ba phần vừa rồi đã dựng xong công cụ cho việc này, và nó được làm ra cho năng lượng. Nó dùng được cho thể tích mà không phải sửa gì.

Thể tích là một hàm trạng thái, và nó gấp đôi khi hệ gấp đôi. Ở @sec:pot-plain-sum, ta chỉ dùng có bấy nhiêu điều về $G$. Vậy thể tích cũng phải có một độ dốc theo từng lượng chất, và nó phải là một tổng đơn giản của các lượng chất nhân với độ dốc.

## Một mol chiếm bao nhiêu chỗ {#sec:pot-room-of-a-mole}

::: definition def:pot-partial-molar (Đại lượng mol riêng phần) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho $Z$ là một đại lượng gấp đôi khi hệ gấp đôi, như thể tích, enthalpy hay năng lượng Gibbs. **Đại lượng mol riêng phần** của chất B là độ dốc của $Z$ theo lượng chất B, khi nhiệt độ, áp suất và mọi lượng chất khác giữ nguyên:
$$ Z_\mathrm{B} = \left(\frac{\partial Z}{\partial n_\mathrm{B}}\right)_{T,\,p,\,\text{các chất khác: } n}. $$ {#eq:pot-partial}
:::

Thế hoá học là một thành viên của gia đình này: nó là năng lượng Gibbs mol riêng phần. *Thể tích mol riêng phần* $V_\mathrm{B}$ cho biết thể tích của một hồ hỗn hợp lớn tăng bao nhiêu khi thêm vào một mol B nữa. Hãy đặt $V$ vào chỗ của $G$ trong @der:pot-plain-sum, và bước nào cũng vẫn đúng:
$$ V = n_\mathrm{A}V_\mathrm{A} + n_\mathrm{B}V_\mathrm{B}. $$ {#eq:pot-volume-sum}
Đây là câu trả lời cho câu hỏi "của ai". Số hạng thứ nhất là chỗ của nước và số hạng thứ hai là chỗ của cồn, cả hai đều *trong hỗn hợp này*. Hai phần chỗ ấy lấp đầy chiếc cốc và không còn dư gì.

Giữa các thành viên của gia đình còn có một mối liên hệ. Đạo hàm bậc hai không quan tâm đến thứ tự (@thm:var-schwarz ở tập F1). Vậy
$$ \left(\frac{\partial\mu_\mathrm{B}}{\partial p}\right)_{T,n} = \frac{\partial}{\partial p}\frac{\partial G}{\partial n_\mathrm{B}} = \frac{\partial}{\partial n_\mathrm{B}}\frac{\partial G}{\partial p} = \left(\frac{\partial V}{\partial n_\mathrm{B}}\right)_{T,p} = V_\mathrm{B}. $$ {#eq:pot-mu-and-volume}
Trong một hỗn hợp, thể tích mol riêng phần cho biết giá của B tăng nhanh bao nhiêu khi bạn nén. Với một chất tinh khiết, đây lại chính là @eq:pot-dmu-dp.

## Một cái thước trên một đường cong {#sec:pot-tangent}

Làm sao tìm được $V_\mathrm{B}$? Bạn có thể thêm một giọt cồn vào một cái bể lớn rồi đọc mực nước. Với bảng năm 1913 thì không cần bể nào. Lấy từng hàng, tính các lượng chất trong 100 g, rồi chia thể tích cho tổng lượng chất. Kết quả là thể tích của một mol hỗn hợp, $V_\mathrm{m} = V/(n_\mathrm{A}+n_\mathrm{B})$. @fig:pot-volume-of-mixtures-1913 vẽ nó cho cả 101 hàng.

::: figure fig:pot-volume-of-mixtures-1913 {fig=p3-07-volume-of-mixtures-1913 width=1}
Bên trên, thể tích của một mol hỗn hợp nước và cồn ở 20 °C theo phần mol của cồn, tính từ các khối lượng riêng năm 1913 [@osborne1913, pages 424 and 425]. Đường thẳng nối hai chất lỏng tinh khiết. Bên dưới, khoảng cách đến đường thẳng ấy, được phóng to. Mọi hỗn hợp đều nằm dưới đường thẳng.
:::

Các điểm võng xuống dưới đường thẳng, nhiều nhất là 1,1 cm³ cho mỗi mol hỗn hợp, ở chỗ phần mol khoảng 0,4. Trong đường cong này có cả hai câu trả lời. Chia @eq:pot-volume-sum cho tổng lượng chất:
$$ V_\mathrm{m} = x_\mathrm{A}V_\mathrm{A} + x_\mathrm{B}V_\mathrm{B}. $$ {#eq:pot-molar-volume-sum}
Và bây giờ đến cái thước của @fig:pot-tangent-two-amounts. Đặt nó lên đường cong tại thành phần mà bạn quan tâm, sao cho nó chạm vào đường cong mà không cắt qua. Đọc nó ở hai mép của hình.

::: figure fig:pot-tangent-two-amounts {fig=p3-07-tangent-two-amounts width=1 interactive=tangent-two-amounts}
Quy tắc tiếp tuyến. Cái thước chạm vào đường cong tại một thành phần. Ở chỗ nó gặp mép trái, bạn đọc $V_\mathrm{A}$, và ở chỗ nó gặp mép phải, bạn đọc $V_\mathrm{B}$, cả hai đều ứng với thành phần ấy. Đường cong được vẽ võng gấp tám lần so với thật để bạn nhìn thấy, còn các con số bên cạnh là số thật.
:::

Lí do như sau. Tiếp tuyến là một đường thẳng có độ dốc $\mathrm{d}V_\mathrm{m}/\mathrm{d}x_\mathrm{B}$. Từ điểm $x_\mathrm{B}$ đến mép phải còn một đoạn $1 - x_\mathrm{B}$, và đến mép trái là một đoạn $x_\mathrm{B}$. Vậy hai số đọc được là
$$ V_\mathrm{B} = V_\mathrm{m} + (1 - x_\mathrm{B})\,\frac{\mathrm{d}V_\mathrm{m}}{\mathrm{d}x_\mathrm{B}}, \qquad V_\mathrm{A} = V_\mathrm{m} - x_\mathrm{B}\,\frac{\mathrm{d}V_\mathrm{m}}{\mathrm{d}x_\mathrm{B}}. $$ {#eq:pot-tangent}
Để chứng tỏ hai số này là các độ dốc của @def:pot-partial-molar thì cần một trang tính đạo hàm cẩn thận. Bạn sẽ làm việc đó ở @exr:pot-tangent-rule, và lời giải có đủ từng bước. Cũng có một cách kiểm tra nhanh không tốn công: thay cả hai vào @eq:pot-molar-volume-sum, và các số hạng có độ dốc triệt tiêu nhau.

::: example ex:pot-alcohol-and-water (35 mililít bị thiếu)
Hệ là hỗn hợp của 500 mL nước và 500 mL cồn ở 20 °C, tức là 27,71 mol và 8,57 mol. Ranh giới đóng kín. Bây giờ chỗ của ai nhỏ đi?

Phần mol của cồn là $8{,}57/36{,}28 = 0{,}236$. Lấy hai hàng của bảng ở gần điểm này, 40 và 48 phần trăm. Hàng thứ nhất có $x_\mathrm{B} = 0{,}2068$ và $V_\mathrm{m} = \qty{25.467}{cm^3/mol}$, hàng thứ hai có 0,2652 và 27,723. Độ dốc giữa hai hàng là
$$ \frac{\qty{27.723}{} - \qty{25.467}{}}{\qty{0.2652}{} - \qty{0.2068}{}} = \qty{38.6}{cm^3/mol}. $$
Ở chính giữa, tại 0,2360, dây cung có độ cao 26,595. Với @eq:pot-tangent
$$ V_\mathrm{B} = \qty{26.595}{} + \qty{0.764}{} \times \qty{38.6}{} = \qty{56.1}{cm^3/mol}, \qquad V_\mathrm{A} = \qty{26.595}{} - \qty{0.236}{} \times \qty{38.6}{} = \qty{17.5}{cm^3/mol}. $$
Các chất lỏng tinh khiết có 58,36 và 18,05 cm³/mol. Vậy mỗi mol cồn chiếm ít chỗ hơn trước 2,3 cm³, và mỗi mol nước ít hơn khoảng 0,6 cm³. Nhân với các lượng chất. Cồn mất $8{,}57 \times 2{,}28 = \qty{19}{mL}$ và nước mất $27{,}71 \times 0{,}57 = \qty{16}{mL}$.

*Cách thứ hai.* Tổng các phần chỗ phải bằng thể tích mà khối lượng riêng cho. Các lượng chất nhân với phần chỗ cho $8{,}567 \times 56{,}10 + 27{,}706 \times 17{,}47 = \qty{964.7}{mL}$, và khối lượng riêng của hỗn hợp cho $893{,}8/0{,}92652 = \qty{964.7}{mL}$.
:::

Vậy cả hai đều mất chỗ, và mất gần như nhau. Tính cho mỗi mol thì cồn mất nhiều hơn, nhưng nước lại nhiều gấp ba.

## Nơi cồn nhỏ nhất {#sec:pot-minimum}

Hãy trượt cái thước dọc theo đường cong và mỗi lần ghi lại cả hai số đọc. @fig:pot-two-partial-volumes cho thấy kết quả. Trên phần lớn quãng đường, bức tranh êm ả. Gần mép trái thì có chuyện lạ: chỗ của cồn lúc đầu nhỏ đi rồi mới lớn lên.

::: figure fig:pot-two-partial-volumes {fig=p3-07-two-partial-volumes width=1}
Hai thể tích mol riêng phần trong các hỗn hợp cồn và nước ở 20 °C, tìm bằng tiếp tuyến từ bảng năm 1913. Mỗi thể tích có thang đo riêng. Các đường gạch là những chất lỏng tinh khiết. Chỗ nhô nhẹ của nước nằm ngay trên chỗ trũng của cồn.
:::

::: example ex:pot-minimum (Cồn trong nhiều nước)
Một mol cồn chiếm bao nhiêu chỗ trong nước gần như chưa có cồn, và bao nhiêu ở nơi trũng nhất? Hệ là một bể hỗn hợp lớn ở 20 °C, và một mol cồn đi qua ranh giới của nó.

*Nước gần như tinh khiết.* Các hàng ứng với 0 và 2 phần trăm có $x_\mathrm{B} = 0$ và 0,00792, với $V_\mathrm{m} = 18{,}047$ và $\qty{18.337}{cm^3/mol}$. Độ dốc là $0{,}290/0{,}00792 = \qty{36.7}{cm^3/mol}$, và ở chính giữa dây cung có 18,192:
$$ V_\mathrm{B} = \qty{18.192}{} + \qty{0.996}{} \times \qty{36.7}{} = \qty{54.7}{cm^3/mol}. $$
*Ở chỗ trũng.* Các hàng ứng với 10 và 20 phần trăm có 0,0416 và 0,0891, với 19,537 và $\qty{21.177}{cm^3/mol}$. Độ dốc là $\qty{34.6}{cm^3/mol}$, độ cao ở chính giữa là 20,357 và $x_\mathrm{B}$ là 0,065:
$$ V_\mathrm{B} = \qty{20.357}{} + \qty{0.935}{} \times \qty{34.6}{} = \qty{52.7}{cm^3/mol}. $$
Cồn tinh khiết chiếm 58,4 cm³. Vậy trong một hỗn hợp như thế, một mol cồn chiếm ít hơn gần 6 cm³ so với khi ở một mình. Cũng tại chỗ ấy, nước có $20{,}357 - 0{,}065 \times 34{,}6 = \qty{18.1}{cm^3/mol}$, *nhiều hơn* một chút so với khi ở một mình.
:::

Vì sao các phân tử lại nằm khít hơn khi có láng giềng thuộc loại khác? Hình ảnh thường gặp là một tấm lưới. Các phân tử nước giữ nhau theo những góc nhất định, nên giữa chúng có những khe trống, và một phần nhỏ của phân tử khác có thể nằm vào một khe (@fig:pot-why-they-fit). Đó là một phỏng đoán phù hợp với các con số. Khối lượng riêng không thể chứng tỏ được điều này. Thể tích cho biết có bao nhiêu chỗ, chứ không nói gì về ai ngồi ở đâu.

::: figure fig:pot-why-they-fit {fig=p3-07-why-they-fit width=1}
Một hình ảnh cho việc mất chỗ, và chỉ là hình ảnh. Bên trái, một tấm lưới có những khe trống. Bên phải, một đầu của phân tử cồn nằm vào một khe. Nếu hình ảnh này sai thì các con số của phần này vẫn y nguyên.
:::

Thể tích riêng phần có thể âm không? Không có gì trong @eq:pot-partial cấm điều đó. Năm 2025, một nhóm nghiên cứu đã đo rất cẩn thận khối lượng riêng của dung dịch loãng của mười sáu muối. Với mười lăm muối, thể tích là dương. Một mol muối ăn thêm 16,4 mL vào một bể nước lớn ở 25 °C. Muối thứ mười sáu, magnesium sulfate, cho −4,7 mL: cho nó vào bể thì mực nước *hạ xuống* [@onuk2025]. @fig:pot-salt-that-shrinks-water cho thấy ba trong số mười sáu muối ấy. Cách giải thích thường gặp là một ion nhỏ mang điện tích gấp đôi kéo nước xung quanh lại sát mình đến mức phần chỗ mà nước mất nhiều hơn phần chỗ mà muối chiếm.

::: figure fig:pot-salt-that-shrinks-water {fig=p3-07-salt-that-shrinks-water width=1}
Một mol muối thêm bao nhiêu vào thể tích của một lượng nước lớn ở 25 °C, theo các phép đo năm 2025 [@onuk2025]. Cột của magnesium sulfate đi xuống.
:::

## Hai đường cong nắm tay nhau {#sec:pot-gibbs-duhem}

Hãy nhìn lại @fig:pot-two-partial-volumes. Ở chỗ cồn đi xuống thì nước đi lên. Ở chỗ cồn gần như đứng yên thì nước giảm nhanh. Có phải ngẫu nhiên không? Những dòng sau đây nói là không, và chúng đúng với mọi đại lượng là một tổng đơn giản.

::: derivation der:pot-gibbs-duhem (Định luật Gibbs-Duhem)
Tổng đơn giản là $G = \sum_\mathrm{B} n_\mathrm{B}\mu_\mathrm{B}$. Hãy thay đổi trạng thái một chút, theo cách nào cũng được. Cả hai thừa số đều có thể thay đổi, nên theo quy tắc đạo hàm của tích
$$ \mathrm{d}G = \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B} + \sum_\mathrm{B}n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B}. $$
Cũng độ biến thiên nhỏ ấy là @eq:pot-dg:
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$
Lấy dòng thứ nhất trừ dòng thứ hai. Vế trái là số không, và các tổng có $\mathrm{d}n_\mathrm{B}$ triệt tiêu nhau:
$$ S\,\mathrm{d}T - V\,\mathrm{d}p + \sum_\mathrm{B}n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0. $$ {#eq:pot-gibbs-duhem}
Ở nhiệt độ và áp suất không đổi, với hai chất thì còn lại
$$ n_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A} + n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0. $$
Với thể tích, các bước cũng y như vậy, chỉ đặt $V_\mathrm{B}$ vào chỗ của $\mu_\mathrm{B}$. Ở $T$ và $p$ không đổi, $\mathrm{d}V = \sum V_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$, nên $n_\mathrm{A}\,\mathrm{d}V_\mathrm{A} + n_\mathrm{B}\,\mathrm{d}V_\mathrm{B} = 0$.
:::

::: lean der:pot-gibbs-duhem
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:pot-gibbs-duhem cho số chất bất kì. Nhiệt độ, áp suất và mọi lượng chất có thể thay đổi cùng một lúc. Nó dùng tổng đơn giản và @eq:pot-dg, và không dùng gì khác về các chất.
:::

Nói bằng lời: ở nhiệt độ và áp suất không đổi, các cái giá trong một hỗn hợp không thể cùng thay đổi tuỳ ý. Nếu một giá tăng thì giá kia phải giảm, và chất nào có ít hơn thì giá của nó phải đi xa hơn. Mỗi $\mathrm{d}\mu$ được nhân với lượng chất của nó.

Hãy thử với các thể tích. Từ 40 đến 50 phần trăm theo khối lượng, $V_\mathrm{B}$ tăng từ 55,68 lên 56,53 và $V_\mathrm{A}$ giảm từ 17,59 xuống 17,32 cm³/mol. Các phần mol trung bình là 0,756 với nước và 0,244 với cồn:
$$ \qty{0.756}{} \times (\qty{-0.27}{}) + \qty{0.244}{} \times \qty{0.85}{} = -\qty{0.204}{} + \qty{0.207}{} = \qty{0.003}{}. $$
Trong phạm vi chữ số cuối cùng, đó là số không. @fig:pot-one-up-one-down vẽ tổng này cho cả bảng.

::: figure fig:pot-one-up-one-down {fig=p3-07-one-up-one-down width=1}
Độ dốc của hai thể tích riêng phần theo phần mol, mỗi độ dốc nhân với phần mol của chính nó, từ bảng năm 1913. Đường này là ảnh trong gương của đường kia, và tổng của chúng bằng không.
:::

Định luật này có một công dụng thực tế, và nó rất nghiêm. Có người đo $\mu$ của nước trong nhiều dung dịch, việc này làm được nhờ hơi nước. Khi ấy $\mu$ của muối tự suy ra, dù chưa hề có chút muối nào bay hơi. Còn nếu có người đo cả hai mà chúng không khớp nhau thì trong công việc có chỗ sai (@fig:pot-gibbs-duhem-as-check).

::: figure fig:pot-gibbs-duhem-as-check {fig=p3-07-gibbs-duhem-as-check width=1}
Hai cột của một bảng được đo bằng hai cách khác nhau. Định luật Gibbs-Duhem buộc chúng với nhau. Sai ở một cột thì sẽ lộ ra.
:::

::: check chk:whose-millilitres
1. @fig:pot-check-tangent cho thấy thể tích của một mol hỗn hợp hai chất lỏng, với một cái thước đặt lên. Hãy đọc $V_\mathrm{A}$ và $V_\mathrm{B}$ tại điểm mà cái thước chạm vào. Thể tích của các chất lỏng tinh khiết là bao nhiêu?
2. Cũng trong hình ấy, có chỗ nào mà $V_\mathrm{A}$ và $V_\mathrm{B}$ bằng nhau không? Bạn sẽ đặt thước ở đâu?
3. Magnesium sulfate có thể tích mol riêng phần −4,7 cm³/mol trong dung dịch loãng. Có phải bản thân muối ấy có thể tích âm không?
4. Trong một hỗn hợp có 9 mol nước cho mỗi mol cồn, $\mu$ của nước giảm 10 J/mol khi thêm một chút cồn. $\mu$ của cồn tăng bao nhiêu?
:::

::: figure fig:pot-check-tangent {fig=p3-07-check-tangent width=0.85}
Cho các câu 1 và 2. Thể tích của một mol hỗn hợp hai chất lỏng, với một tiếp tuyến.
:::
