---
title: Mạnh đến đâu
source: content/P5-molecular-spectroscopy/04-the-shaking-spring/02-how-strong.md
source_hash: cda42837
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao dải của carbon monoxide mạnh hơn dải của hydrogen chloride, dù lưỡng cực của nó nhỏ hơn mười lần [@nelson1967]? Chương 2 đã trả lời bằng lời: lưỡng cực phải *thay đổi*. Bây giờ chúng ta gắn một con số vào đó. Khi ấy sẽ lộ ra một điều lạ về carbon monoxide.

## Độ dốc {#sec:shk-slope}

Hãy vẽ lưỡng cực của một phân tử theo độ dài liên kết. Các nguyên tử chỉ đung đưa vài picômét. Trên quãng ngắn ấy, đường cong gần như là một đường thẳng, và một đường thẳng thì có độ dốc.

::: definition def:shk-dipole-slope (Độ dốc lưỡng cực) {lean="none: một định nghĩa"}
*Độ dốc lưỡng cực* $\mu'$ của một liên kết là sự thay đổi của lưỡng cực khi độ dài thay đổi một chút, ở điểm thấp nhất của thung lũng:
$$ \mu' = \left(\frac{\mathrm d\mu}{\mathrm dR}\right)_{R_\mathrm e}. $$
Đơn vị của nó trong chương này là debye trên picômét, D/pm.
:::

Tích phân của Chương 2 làm gì với nó? Lưỡng cực là $\mu_0 + \mu'(R - R_\mathrm e)$. Phần thứ nhất là một số cố định, và nó cho 0 giữa hai trạng thái khác nhau. Trong phần thứ hai có tích phân của chính độ dài, từ $v = 0$ lên $v = 1$. Với một lò xo hoàn hảo, tích phân này có một giá trị đơn giản: nó là độ trải $\Delta R$ của trạng thái thấp nhất. (Hãy đặt $q = (R - R_\mathrm e)/(\sqrt2\,\Delta R)$ vào @eq:jmp-spring, với $v = 0$.) Vậy
$$ \mu_{10} = \mu'\,\Delta R. $$ {#eq:shk-slope}

Nói bằng lời: *moment lưỡng cực chuyển mức là độ dốc nhân với độ đung đưa*. Cả hai thừa số đều dễ hình dung. Các nguyên tử đi bao xa, và trên quãng ấy lưỡng cực thay đổi bao nhiêu?

::: example ex:shk-slope (Độ dốc của hai chất khí)
*Từ diện tích đến moment lưỡng cực chuyển mức.* Diện tích của các dải đã cho 0,0723 D với $\ce{HCl}$ và 0,1076 D với $\ce{CO}$ (@sec:jmp-area).

*Chia cho độ đung đưa.* Với $\ce{HCl}$, đó là $0{,}0723/7{,}7 = 0{,}0094$ D/pm. Với $\ce{CO}$, đó là $0{,}1076/3{,}39 = 0{,}032$ D/pm.

*Nhìn lại.* Lưỡng cực của $\ce{CO}$ thay đổi nhanh hơn gấp ba. Các nguyên tử của nó đung đưa chưa đến nửa quãng, vậy mà moment lưỡng cực chuyển mức của nó vẫn lớn hơn. Với bình phương ở trong diện tích, và với thừa số dành cho màu, dải của nó ra mạnh gấp 1,6 lần.
:::

0,0094 D/pm có nghĩa gì đối với các điện tích? Nếu bạn mang một điện tích nguyên tố đi 1 pm, bạn tạo ra một lưỡng cực 0,048 D. Vậy trong $\ce{HCl}$, mọi việc giống như hydrogen mang theo 0,20 điện tích khi nó chuyển động. Con số này gần với điện tích mà lưỡng cực lúc nghỉ cần đến, 0,18. Ở đây, bức tranh về một đầu cộng cố định và một đầu trừ cố định không tệ. Trong $\ce{CO}$, cũng phép tính ấy cho 0,66 điện tích, còn lúc nghỉ thì chỉ có 0,02. Bức tranh ấy đổ vỡ. Khi liên kết này dài ra, một đám mây electron dời từ đầu này sang đầu kia.

## Về phía nào? {#sec:shk-which-way}

Trong diện tích của một dải có *bình phương* của độ dốc. Vì vậy nó không nói lưỡng cực lớn lên hay nhỏ đi khi liên kết dài ra. Muốn biết, người ta phải đo lưỡng cực của phân tử ở $v = 0$ rồi đo lại ở $v = 1$, nơi liên kết trung bình dài hơn một chút.

Các danh sách của ExoMol có câu trả lời ấy. Vạch của một phân tử đang quay càng mạnh khi lưỡng cực càng lớn. Các danh sách có những vạch như thế cho phân tử ở $v = 0$, ở $v = 1$ và cao hơn, và từ đó chúng tôi lấy ra lưỡng cực của mỗi trạng thái [@exomolco; @exomolhcl]:

| Trạng thái | Độ dài trung bình của HCl, pm | Lưỡng cực của HCl, D | Độ dài trung bình của CO, pm | Lưỡng cực của CO, D |
| ------ | ------------ | ------------ | ------------ | ------------ |
| $v = 0$ | 129,0 | 1,109 | 113,2 | 0,110 |
| $v = 1$ | 132,0 | 1,139 | 114,0 | 0,085 |
| $v = 2$ | 135,0 | 1,168 | 114,8 | 0,059 |
| $v = 3$ | 138,0 | 1,196 | 115,6 | 0,033 |

(Các độ dài trung bình được tính từ đường cong của @sec:shk-morse.) Lưỡng cực của hydrogen chloride lớn lên theo độ dài. Lưỡng cực của carbon monoxide thì *nhỏ đi*. Một phép tính chỉ đi từ các electron cho bốn trạng thái của nó 0,108; 0,083; 0,057 và 0,030 D [@koput2024]. Với carbon monoxide, người ta còn biết cả chiều của lưỡng cực, và nó làm phần lớn mọi người ngạc nhiên. *Carbon* là đầu âm, dù oxygen là nguyên tử giữ electron chặt hơn (@sec:lew-formal-not-real). Đi theo đường thẳng thì lưỡng cực bằng 0 khi liên kết dài hơn lúc nghỉ khoảng 3 phần trăm. Dài hơn nữa thì oxygen là đầu âm.

::: figure fig:shk-dipole-length {fig=p5-04-dipole-against-length width=1}
Lưỡng cực của hai phân tử ở gần độ dài lúc nghỉ. Các điểm: bốn trạng thái dao động, lấy từ các danh sách của ExoMol, đặt ở độ dài trung bình của chúng. Các đường: thẳng, với độ dốc mà diện tích của các dải cho ra. Các mũi tên chỉ từ đầu âm đến đầu dương.
:::

Hãy nhìn @fig:shk-dipole-length. Các đường không đến từ các điểm. Chúng đến từ *diện tích* của các dải dao động, còn các điểm đến từ vạch của những phân tử đang quay. Hai phép đo khác nhau cho cùng độ lớn của độ dốc. Chỉ các điểm mới biết dấu của nó.

Vậy lưỡng cực nhỏ của carbon monoxide là một sự tình cờ. Hai hiệu ứng lớn gần như triệt tiêu nhau ở đúng độ dài mà liên kết đang có. Kéo dãn một chút là phá thế cân bằng, và vì vậy độ dốc lớn.

## Lưỡng cực không phải là độ dốc {#sec:shk-not-a-slope}

@fig:shk-slope-strength đặt bốn trường hợp cạnh nhau. Hai trường hợp đầu có cùng một lưỡng cực lúc nghỉ và độ dốc khác nhau, và chỉ độ dốc quyết định dải. Trường hợp thứ ba có độ dốc mà không có lưỡng cực. Một liên kết đơn độc của hai nguyên tử không làm được điều này vì tính đối xứng, nhưng một điệu múa của carbon dioxide thì làm được (@sec:jmp-shake-it). Trường hợp thứ tư là nitơ. Hai đầu giống nhau ở mọi độ dài, nên lưỡng cực bằng 0 ở khắp nơi, và một đường bằng 0 ở khắp nơi thì không có độ dốc.

::: figure fig:shk-slope-strength {fig=p5-04-slope-is-the-strength width=1}
Bốn đường của một lưỡng cực theo độ dài, và dải mà mỗi đường cho ra. Độ cao của dải đi theo bình phương của độ dốc. Vẽ phỏng chứ không phải đo.
:::

::: check chk:shk-strong-or-weak
@fig:shk-check-strong cho thấy lưỡng cực của ba phân tử tự nghĩ ra theo độ dài. Chúng có các khối lượng như nhau và lò xo như nhau.

1. Hãy sắp ba dải dao động từ mạnh đến yếu.
2. Dải mạnh nhất và dải yếu nhất hơn kém nhau bao nhiêu lần?
3. Phân tử nào có các vạch mạnh nhất trong vùng vi ba, nơi các phân tử quay?
:::

::: figure fig:shk-check-strong {fig=p5-04-check-strong-or-weak width=0.9}
Cho câu hỏi trên. Ba phân tử tự nghĩ ra.
:::

## Người làm hoá học dùng nó ra sao {#sec:shk-polar-bonds}

Từ đó có một quy tắc kinh nghiệm, và nó chỉ là quy tắc kinh nghiệm. Liên kết giữa những nguyên tử khác nhau nhiều, như C=O và O-H, thường có độ dốc lớn, vì một điện tích dời đi cùng với các nguyên tử. Liên kết giữa hai nguyên tử carbon thường có độ dốc nhỏ. Vì vậy một liên kết C=O trong một phân tử có bốn mươi liên kết có thể làm ra dải mạnh nhất của cả phổ. Mục 5 trở lại chuyện này.

Quy tắc ấy có thể đánh lừa. $\ce{HCl}$ là một phân tử có liên kết phân cực và một dải khiêm tốn. Muốn biết độ dốc, phải đo nó hoặc tính đám mây electron. Không bảng độ âm điện nào chứa nó.
