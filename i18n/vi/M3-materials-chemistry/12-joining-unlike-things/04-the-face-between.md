---
title: Mặt tiếp giáp ở giữa
source: content/M3-materials-chemistry/12-joining-unlike-things/04-the-face-between.md
source_hash: 401a777f
translator: agent:vi-2026-12
reviewed_by: ""
---
Cho đến giờ ta chỉ nói rằng các thành phần "gắn với nhau", và chưa nhìn kĩ hơn. Bây giờ ta nhìn. Trong một chiếc thuyền, các sợi thuỷ tinh kết thúc ở đâu đó giữa lòng chất nhựa. Không ai giữ hai đầu của chúng. *Lực kéo đi vào một sợi bằng cách nào, khi không ai kéo sợi ấy?*

## Đi qua mặt bên {#sec:ply-through-the-side}

::: figure fig:ply-side {fig=m3-12-load-through-the-side width=1}
Một sợi trong nhựa bị kéo từ trái sang phải. Nhựa dãn nhiều hơn sợi và kéo lê mặt bên của sợi. Bên dưới là ứng suất trong sợi từ đầu này đến đầu kia.
:::

Lực đi vào qua mặt bên. Nhựa muốn dãn ra, sợi thì hầu như không, nên nhựa kéo lê dọc theo lớp da của sợi. Sự kéo lê ấy là một ứng suất cắt (@def:vsc-shear-stress). Ta viết $\tau$ cho ứng suất cắt lớn nhất mà mặt tiếp giáp chịu được. Ngay ở đầu sợi chưa có gì được trao sang, và ứng suất của sợi bằng 0. Cứ mỗi bước đi vào trong lại có thêm một ít lực. Ở giữa, ứng suất lớn nhất.

Bạn cũng làm thế với một sợi dây thừng trong nắm tay. Một ngón tay không giữ được nó. Đoạn dây trong tay càng dài, bạn đưa vào càng nhiều lực.

Đoạn ấy phải dài bao nhiêu? Đủ dài để đưa tải của sợi lên đến độ bền của nó.

::: definition def:ply-critical-length (Chiều dài tới hạn) {lean="none: định nghĩa từ một mô hình với ứng suất cắt không đổi"}
**Chiều dài tới hạn của sợi**, $\ell_\mathrm{c}$, là chiều dài ngắn nhất mà ở đó ứng suất ở giữa sợi có thể đạt đến độ bền của sợi. Một sợi ngắn hơn thì bị rút ra khỏi nền. Một sợi dài hơn thì có thể bị kéo đứt.
:::

::: derivation der:ply-critical (Một lần cân bằng lực)
Lấy một nửa của một sợi có đường kính $d$, từ đầu sợi đến giữa sợi. Lớp da của nó có diện tích $\pi d \cdot \ell/2$, và mặt tiếp giáp có thể trao sang lực $\tau \pi d \ell/2$. Ở giữa, muốn đứt thì sợi cần $\sigma_\mathrm{f} \cdot \pi d^2/4$. Đặt hai giá trị bằng nhau:
$$ \ell_\mathrm{c} = \frac{\sigma_\mathrm{f}\, d}{2\tau} . $$ {#eq:ply-critical}
Ta đã coi $\tau$ là không đổi dọc theo cả lớp da. Với một mặt tiếp giáp đang trượt thì đây là một hình ảnh tốt, còn với một mặt giữ kiểu đàn hồi thì nó thô.
:::

*Đọc nó.* Một sợi bền cần nhiều chiều dài hơn, vì phải đổ đầy nhiều hơn. Một sợi dày cũng cần nhiều hơn, vì diện tích của nó tăng nhanh hơn lớp da. Một mặt tiếp giáp tốt hơn làm chiều dài ấy ngắn lại.

::: figure fig:ply-short {fig=m3-12-too-short-to-break width=1}
Ứng suất trong ba sợi cùng loại, dài một phần tư, đúng bằng và gấp bốn lần chiều dài tới hạn. Một mô hình với ứng suất cắt không đổi ở mặt tiếp giáp.
:::

::: example ex:ply-critical (Một sợi bị kéo đứt cho đến khi không đứt nữa)
*Câu hỏi.* Rodricks và các đồng nghiệp đặt một sợi thuỷ tinh dày 16,8 µm vào nhựa rồi kéo nhựa. Sợi đứt hết lần này đến lần khác thành những mẩu ngày càng ngắn, cho đến khi không còn chỗ đứt mới. Chiều dài trung bình của những mẩu cuối cùng là 0,40 mm. Mặt tiếp giáp tốt đến đâu?

*Chiều dài tới hạn.* Một mẩu dài hơn $\ell_\mathrm{c}$ một chút vẫn đứt thêm một lần, thành hai nửa. Vậy các mẩu cuối cùng có mọi chiều dài từ $\ell_\mathrm{c}/2$ đến $\ell_\mathrm{c}$, và trung bình là $\tfrac34\ell_\mathrm{c}$. Từ đó $\ell_\mathrm{c} = 0{,}40/0{,}75 = \qty{0.53}{mm}$. Bài báo nói 0,54 [@rodricks2022].

*Mặt tiếp giáp.* Một mẩu có chiều dài này có độ bền 3179 MPa. Hãy xoay @eq:ply-critical lại:
$$ \tau = \frac{\sigma_\mathrm{f} d}{2\ell_\mathrm{c}} = \frac{3179 \times \qty{0.0168}{}}{2 \times \qty{0.53}{}} = \qty{50}{MPa} . $$

*Nhìn lại.* Bài báo cho 51 ± 8 MPa. Không ai đặt được dụng cụ đo lên lớp da của một sợi như thế. Sợi ấy tự đo, bằng cách đứt. Và hãy nhìn chiều dài: 0,53 mm bằng ba mươi lần bề dày. Một sợi dài một milimét đã làm được phần lớn công việc của nó. *Vì thế người ta có thể chặt sợi ra rồi khuấy vào nhựa.*
:::

Một sợi dài chỉ phí mất hai đầu của nó. Ứng suất trung bình trong một sợi có chiều dài $\ell$ bằng ứng suất đầy đủ nhân với $1 - \ell_\mathrm{c}/(2\ell)$, vì mỗi đầu mất một hình tam giác. Ở mười lần chiều dài tới hạn, còn lại 95 phần trăm.

## Một chất lỏng phải chịu vào {#sec:ply-wet}

Nhựa đến ở dạng lỏng và về sau mới rắn lại. Trong quãng ấy, nó phải len vào mọi khe giữa các sợi. Trong một mái chèo có đến một triệu sợi.

::: figure fig:ply-bubble {fig=m3-12-resin-that-does-not-wet width=1}
Các sợi trong một lát cắt, hai lần. Bên trái, nhựa làm ướt các sợi và lấp đầy những khe hẹp. Bên phải thì không, và không khí ở lại chỗ hai sợi chạm nhau.
:::

Bạn đã biết câu hỏi này từ cái chảo: giọt lỏng trải ra hay đứng thành giọt (@def:pan-contact-angle)? Với góc tiếp xúc nhỏ, nhựa tự kéo mình vào các khe, như nước trong chiếc khăn. Với góc lớn, nó ở ngoài. Khi ấy còn lại một bọt khí đúng ở chỗ các sợi gần nhau nhất. Một bọt khí không trao được tải. Với một vết nứt, nó còn là một lời mời, vì chỗ hở đã có sẵn ở đó.

## Một bàn tay có hai mặt {#sec:ply-fingers}

Thuỷ tinh và nhựa vốn không phải bạn bè. Bề mặt thuỷ tinh mang những nhóm oxygen và hydrogen, và nước bám vào đó rất tốt. Nhựa thì là một búi mạch carbon. Nếu nước len vào giữa hai bên, nó chiếm chỗ của nhựa, từng phân tử một.

::: figure fig:ply-fingers {fig=m3-12-fingers-between-strangers width=1}
Mặt tiếp giáp giữa thuỷ tinh và nhựa, một lần để trần và một lần có lớp phủ gồm những phân tử với hai đầu khác nhau. Hình phác, không theo tỉ lệ: mỗi phân tử vẽ như một sợi dây có hai đầu.
:::

Vì vậy người ta đặt một thứ thứ ba vào giữa, một lớp phủ chỉ dày cỡ chiều dài phân tử của nó. Mỗi phân tử ấy có hai đầu khác nhau. Đầu này liên kết với oxygen trên thuỷ tinh, đuôi kia nối vào các mạch của nhựa [@tabrizian2023]. Nó làm việc như một người phiên dịch nói được cả hai thứ tiếng. Những bó sợi dùng cho thuyền nhận lớp phủ ấy trước khi nhựa đến. Không có liên kết, chúng có thể trượt trong nhựa [@wikipediafiberglass2026].

*Nó nặng bao nhiêu?* Gần như chẳng nặng gì. Một lớp phủ 1 nm, cỡ do chúng tôi chọn, trên một sợi 16,8 µm chiếm một phần bốn nghìn thể tích. Vậy mà nó quyết định $\tau$, do đó quyết định chiều dài tới hạn, và do đó quyết định bao nhiêu thuỷ tinh làm được việc của mình. Ta sẽ còn gặp thêm những thứ nhỏ có quyền quyết định như thế.

Vậy có phải một mặt tiếp giáp bền lúc nào cũng tốt nhất không? Nghe thì có vẻ thế. Mục sau nói là không.

::: figure fig:ply-check-face {fig=m3-12-check-pulled-or-broken width=1}
Hai mặt gãy, nhìn từ bên cạnh. Trong cả hai, cùng loại sợi nằm trong cùng loại nhựa.
:::

::: check chk:ply-the-face-between
1. Trong một hình của @fig:ply-check-face, mặt tiếp giáp giữa sợi và nhựa là tốt, trong hình kia là kém. Hình nào là hình nào? Các lỗ kể cho bạn điều gì?
2. Người ta làm một sợi dày gấp đôi, mọi thứ khác giữ nguyên. Chiều dài tới hạn của nó ra sao? Vì sao những người làm sợi chuộng sợi mảnh, với hai lí do?
3. Hai đầu của một sợi không gánh tải. Vì sao chặt sợi dài 5 mm vẫn tốt hơn là 0,5 mm, nếu chiều dài tới hạn là 0,53 mm?
:::
