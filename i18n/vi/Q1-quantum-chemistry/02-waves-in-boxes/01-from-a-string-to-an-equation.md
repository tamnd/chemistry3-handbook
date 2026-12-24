---
title: Từ sợi dây đến phương trình
source: content/Q1-quantum-chemistry/02-waves-in-boxes/01-from-a-string-to-an-equation.md
source_hash: dfa4dd75
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong P1, electron ở trong hộp là một sóng có *chiều dài*. Bước sóng cho tốc độ, và tốc độ cho năng lượng. Trong cái hộp có sàn phẳng thì cách ấy dùng được. Trong nguyên tử thì không.

Hãy đi về phía hạt nhân. Lực hút mạnh dần lên, nên ở đó electron có nhiều năng lượng chuyển động hơn, và sóng của nó phải ngắn hơn. Nhưng một sóng cứ đi một quãng lại ngắn đi một chút thì không có chiều dài nào để bạn đo từ đỉnh này sang đỉnh kia. Vậy ta đã hỏi sai khi hỏi về bước sóng. Ta cần một điều gì đó của sóng mà bạn đọc được *tại một chỗ*.

## Độ cong tại một chỗ {#sec:box-bend}

Hãy nhìn một sợi dây đàn ghi-ta lúc đang rung (@fig:box-string-to-equation). Khi dây có một bụng, đường cong dài và thoai thoải. Khi vẫn dây ấy có ba bụng, nó quay gấp hơn hẳn. Bạn nhét càng nhiều nửa sóng vào giữa hai đầu, dây càng phải cong.

::: figure fig:box-string-to-equation {fig=q1-02-string-to-equation width=1}
Vẫn hai đầu ấy, một lần có một nửa sóng, một lần có ba. Các đường tròn cho thấy ở đỉnh đồi dây quay gấp đến đâu. Số nửa sóng gấp ba thì bán kính đường tròn còn một phần chín.
:::

Độ cong đo được bằng một con số. Đó là đạo hàm cấp hai, tức mức thay đổi của độ dốc (@eq:slo-second trong F1). Trên ngọn đồi nó âm, dưới thung lũng nó dương, và nơi đường cong đi thẳng thì nó bằng không (@fig:box-curvature-by-finger).

::: figure fig:box-curvature-by-finger {fig=q1-02-curvature-by-finger width=0.9}
Một đường cong, và những đường tròn áp khít nó ở ba chỗ. Trên đồi độ cong âm, dưới thung lũng độ cong dương. Ở giữa hai chỗ ấy có một thoáng đường cong đi thẳng, và độ cong bằng không.
:::

Bây giờ lấy một hàm sin có bước sóng $\lambda$ và tính độ cong của nó. Mỗi lần lấy đạo hàm đưa ra ngoài một thừa số $2\pi/\lambda$, và hai lần lấy đạo hàm biến sin thành trừ sin:
$$ \psi = A\sin\frac{2\pi x}{\lambda}, \qquad \frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -\left(\frac{2\pi}{\lambda}\right)^2 \psi . $$ {#eq:box-bend-of-sine}

Hãy đọc chỗ này thật chậm, vì mọi cái khéo nằm cả ở đây. Bản thân độ cong thì thay đổi dọc theo sóng. Nó lớn ở các đỉnh và bằng không ở các nút. Nhưng độ cong *chia cho độ cao* thì ở chỗ nào cũng như nhau, và bằng $-(2\pi/\lambda)^2$. Vậy bạn không phải đi từ đỉnh này sang đỉnh kia nữa. Hãy đứng ở bất cứ đâu trên sóng, đo độ cao và độ cong ở đó, và bạn biết bước sóng.

Hãy thử với con số. Một sóng dài 2 nm có một đỉnh cao 1. Độ cong ở đó là $-(2\pi/2)^2 = -9{,}87$ cho mỗi nanômét vuông. Xuống nửa chừng, nơi độ cao là 0,5, độ cong là $-4{,}93$. Sóng dài 1 nm thì cong gấp bốn.

## Độ cong là năng lượng chuyển động {#sec:box-bend-is-energy}

Phần còn lại chỉ là ghép sổ sách. Theo de Broglie, $m_\mathrm{e}v = h/\lambda$ (@eq:orb-de-broglie trong P1). Vậy năng lượng chuyển động là
$$ \tfrac12 m_\mathrm{e}v^2 = \frac{h^2}{2m_\mathrm{e}\lambda^2} = \frac{\hbar^2}{2m_\mathrm{e}}\left(\frac{2\pi}{\lambda}\right)^2, \qquad \hbar = \frac{h}{2\pi}. $$ {#eq:box-motion}

Chữ $\hbar$ đọc là "h gạch". Nhờ nó, ta khỏi phải viết $2\pi$ suốt ngày. Đặt @eq:box-bend-of-sine vào đây, và bước sóng biến mất:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = (\text{năng lượng chuyển động}) \times \psi . $$

*So với độ cao của mình, sóng nào cong hơn thì có nhiều năng lượng chuyển động hơn.* Chỉ có thế. Hệ số đứng trước chỉ đổi độ cong ra electronvolt.

::: example ex:box-bend-constant (Hệ số đứng trước)
Với electron,
$$ \frac{\hbar^2}{2m_\mathrm{e}} = \frac{\const[6]{h}^2}{8\pi^2 \times \const[6]{m_e}} = \qty{0.0381}{eV.nm^2}. $$
Sóng dài 2 nm có độ cong $-9{,}87$ cho mỗi nm² và mỗi đơn vị độ cao. Vậy nó có $0{,}0381 \times 9{,}87 = 0{,}376$ eV. Đó là mức thấp nhất của căn phòng 1 nm, như ở @ex:orb-one-nanometre trong P1.
:::

Bây giờ đến một bước không còn là sổ sách nữa. Electron có năng lượng toàn phần $E$ cố định. Tại chỗ $x$, nó có thế năng $V(x)$. Phần còn lại cho chuyển động là $E - V(x)$, và phần này mỗi chỗ một khác. Ta *đòi hỏi* rằng ở mỗi chỗ, sóng phải có độ cong ứng với phần còn lại ấy.

::: law law:box-wave-equation (Phương trình sóng của electron trên một đường thẳng) {evidence=lab:box-the-dyes-of-kuhn lean="none: một định luật của thiên nhiên, được kiểm tra qua các kết quả của nó"}
Electron có năng lượng toàn phần $E$ và thế năng $V(x)$ thì có hàm sóng $\psi(x)$ thoả mãn
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V(x)\,\psi = E\,\psi . $$ {#eq:box-wave-equation}
Hàm sóng không có chỗ nhảy. Nơi nào $V$ hữu hạn, nó cũng không có chỗ gãy.
:::

Đó là **phương trình Schrödinger** cho một electron và một hướng, với những trạng thái có năng lượng cố định. Erwin Schrödinger công bố nó năm 1926 [@schrodinger1926]. Chúng ta không suy ra nó. Ta dựng nó từ một sợi dây và một công thức của de Broglie, rồi kéo nó sang những nơi mà cả hai chưa từng đến. Không ai chứng minh được một bước như thế trên giấy. Nó đáng tin là nhờ những gì thu được từ nó: các mức của hydrogen (hiđro) ở Chương 5, liên kết ở Chương 10, và bốn màu ở ngay chương này.

@fig:box-equation-as-a-sentence đặt lời bên cạnh phương trình. Ở Chương 3, ba số hạng có tên riêng, và thời gian bước vào.

::: figure fig:box-equation-as-a-sentence {fig=q1-02-equation-as-a-sentence width=1}
Phương trình, đọc từ trái sang phải. Độ cong trả giá cho chuyển động, thế năng tuỳ vào chỗ đứng, và tổng thì ở đâu cũng là một con số.
:::

Để làm bằng bút chì thì viết kiểu khác tiện hơn. Hãy giải ra độ cong, và đặt vào con số của @ex:box-bend-constant. Nghịch đảo của nó là 26,25. Vậy với năng lượng tính bằng eV và chiều dài tính bằng nm,
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -\qty{26.25}{}\,(E - V)\,\psi . $$ {#eq:box-pencil-form}

Ở mỗi chỗ, phương trình bảo đường cong phải quay thế nào, và không nói gì thêm. Hãy cho nó một độ cao, một độ dốc và một năng lượng, nó sẽ vẽ nốt phần còn lại.

## Chỗ nhanh, chỗ chậm {#sec:box-step}

Cho thế năng có một bậc. Bên trái bậc, nó bằng không, bên phải là 2 eV. Một electron đi tới với cả thảy 3 eV. Bên trái nó có 3 eV cho chuyển động, bên phải chỉ còn 1 eV. Qua bậc, năng lượng $E$ của nó không đổi. Độ cong thì đổi.

Theo @eq:box-motion, sóng dài 0,708 nm ở bên trái và 1,23 nm ở bên phải (@fig:box-flat-high-low-potential). Hai phần phải nối với nhau ở chỗ bậc, không nhảy và không gãy. Vì thế sóng dài hơn cũng là sóng *cao* hơn. Điều này có lí. Electron đi chậm ở đâu thì bạn hay gặp nó ở đó hơn. Người đi bộ cũng vậy: bạn hay gặp họ ở đoạn đường họ đi chậm.

::: figure fig:box-flat-high-low-potential {fig=q1-02-flat-high-low-potential width=0.9}
Một electron 3 eV đi qua một bậc 2 eV. Nơi còn nhiều năng lượng cho chuyển động thì sóng ngắn và thấp. Vạch $E$ nằm ngang, vì năng lượng toàn phần ở hai bên như nhau. Hình tính ra.
:::

## Không đủ năng lượng {#sec:box-bend-away}

Bây giờ hạ năng lượng toàn phần xuống 1 eV. Ở bên phải, nó nhỏ hơn $V$. Quả bóng thì sẽ quay lại ở chỗ bậc. Phương trình thì không quay lại. Nó chỉ đổi một cái dấu.

Khi $E$ lớn hơn $V$, độ cong trái dấu với $\psi$. Ở trên trục, đường cong quay xuống, ở dưới trục, nó quay lên. Vậy lần nào nó cũng trở về trục, cắt trục, rồi lại trở về. Đó là một sóng.

Khi $E$ nhỏ hơn $V$, độ cong *cùng* dấu với $\psi$. Ở trên trục, đường cong quay lên, ở dưới trục, nó quay xuống. Nó tránh xa trục (@fig:box-bend-toward-the-axis). Đường cong như thế không bao giờ dao động. Nó chạy vọt đi, hoặc, nếu độ dốc vừa đúng, nó hạ xuống trục và nằm luôn ở đó. Hãy nhớ hình này. Ở @sec:soft-walls-and-a-pencil, chính nó quyết định những năng lượng nào được phép.

::: figure fig:box-bend-toward-the-axis {fig=q1-02-bend-toward-the-axis width=1}
Bên trái, $E$ ở trên $V$: đường cong luôn quay về trục. Bên phải, $E$ ở dưới $V$: đường cong luôn tránh xa trục. Có một đường ở bên phải xuất phát với đúng độ dốc để hạ dần về không.
:::

::: remark
**Vậy ở đó năng lượng chuyển động có âm không?** Bạn có thể đọc $E - V$ là năng lượng chuyển động tại chỗ $x$. Khi ấy ở trong bậc nó sẽ âm, mà chưa ai từng thấy điều đó. Lối ra đã có trong P1: electron không có cùng một lúc cả vị trí và tốc độ (@sec:orb-cannot-lie-still). Năng lượng chuyển động *trung bình* là một con số đo được, và nó luôn dương. Còn điều mà phương trình nói tới tại một chỗ là độ cong.
:::

::: check chk:box-equation
1. Ở chỗ có độ cao 2, hàm sóng có độ cong $-3$. Ở chỗ có độ cao $-1$ thì độ cong là bao nhiêu, nếu $V$ ở đó vẫn như vậy?
2. Hai electron bay trên sàn phẳng, và sóng này dài bằng nửa sóng kia. Năng lượng của chúng so với nhau thế nào?
3. Trong @fig:box-check-bending có ba mẩu cắt ra từ một đường cong. Bên trái bậc, năng lượng $E$ ở trên $V$, bên phải thì ở dưới. Những mẩu nào có thể lấy từ bên trái?
4. Một đường cong nằm trên trục và đi thẳng suốt một quãng dài. Ở đó bạn biết gì về $E$ và $V$?
:::

::: figure fig:box-check-bending {fig=q1-02-check-bending width=1}
Dùng cho câu hỏi thứ ba. Ba mẩu của các hàm sóng, vẽ cùng với trục.
:::
