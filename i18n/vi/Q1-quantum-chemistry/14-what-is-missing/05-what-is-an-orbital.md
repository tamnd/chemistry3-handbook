---
title: Orbital là gì?
source: content/Q1-quantum-chemistry/14-what-is-missing/05-what-is-an-orbital.md
source_hash: 2ff88b07
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã đi đến cuối tập sách, với một electron, hai electron rồi nhiều electron. Còn hai việc phải làm. Việc thứ nhất là một tấm bản đồ cho những bước tiếp theo. Việc thứ hai là một câu hỏi đã đợi từ tập P1: orbital *là* gì?

## Ba con đường đi tiếp {#sec:mis-three-ways}

Tất cả các cấu hình thì quá nhiều. Một định thức thì quá ít. Giữa hai đầu ấy có vài con đường, và mỗi tập tiếp theo đi một đường.

::: figure fig:mis-ladder-to-the-next-volumes {fig=q1-14-ladder-to-the-next-volumes width=1}
Ba con đường đi tiếp từ định thức tốt nhất. Q2 hỏi nó có thể tốt đến đâu và với giá nào. Q3 thêm các cấu hình theo một thứ tự khôn ngoan. Q4 bỏ hàm sóng lại và làm việc với mật độ.
:::

- *Ở lại với một định thức và dùng nó cho giỏi.* Chọn bộ hàm nào, tìm hình dạng ra sao, tính dao động thế nào, những sai số nào tự rơi đi? Đó là Tập Q2.
- *Thêm các cấu hình, nhưng không phải tất cả.* Trước hết là các cặp, rồi đến việc các cặp ảnh hưởng đến nhau. Chùm tương tác ở @ex:mis-four-bonds thuộc về đây, và các phương pháp cho những liên kết đang đứt cũng vậy. Đó là Tập Q3.
- *Đổi câu hỏi.* Cũng có thể tìm năng lượng từ mật độ của các electron, một ngọn đồi theo ba chiều thay cho một hàm của mọi electron. Về nguyên tắc thì khi ấy không thiếu gì. Trong thực tế có một số hạng phải đoán, và đó là phần còn thiếu của chương này trong bộ quần áo mới. Đó là Tập Q4.

::: remark
**Câu hỏi nào, tập nào?** Hãy hỏi hai điều. *Có cặp nào bị tách ra không?* Nếu không, độ dài, hình dạng hay dao động có thể lấy từ một định thức (Q2) hoặc từ mật độ (Q4). Nếu có, bạn cần phần còn thiếu, và Q3 hoặc Q4 có nó. *Có electron nào phải quyết định không?* Nếu có, hãy bắt đầu với nhiều hơn một định thức (Q3).
:::

Các cấu hình kéo đến đông như thế là vì một lí do, và bạn đã thấy nó ở helium. Hãy đặt một electron vào một chỗ và cho electron kia đi ngang qua. Hàm chính xác có một mũi nhọn chĩa xuống ở nơi chúng gặp nhau, một chỗ gãy (@sec:hli-distance). Các orbital ở đó thì trơn. Muốn dựng một chỗ gãy từ những đường cong trơn, bạn cần rất nhiều đường (@fig:mis-cusp-of-two-electrons).

::: figure fig:mis-cusp-of-two-electrons {fig=q1-14-cusp-of-two-electrons width=1}
Hàm sóng của helium khi cả hai electron cách hạt nhân 0,5 bohr, theo góc giữa chúng. Bốn bộ có ngày càng nhiều kiểu hàm, từ chỉ có s cho đến s, p, d, f và g. Chúng đến gần một chỗ gãy ở 0° mà không bao giờ tới. Do máy tính tính ra.
:::

Việc ấy giống như dựng một góc tường từ những viên đá tròn. Đá càng nhỏ thì góc càng đẹp, nhưng bao nhiêu viên cũng không làm nó sắc được. Cách chữa đã có từ lâu: đưa chính khoảng cách $r_{12}$ vào hàm sóng, như Hylleraas đã làm cho helium (Chương 8). Tập Q3 làm điều đó cho các phân tử.

## Hai bộ orbital, một phân tử {#sec:mis-same-density}

Ethene có một liên kết đôi. Trong Tập P1, liên kết ấy gồm hai orbital khác nhau: một $\sigma$ nằm trong mặt phẳng của các nguyên tử, và một $\pi$ ở phía trên và phía dưới mặt phẳng ấy. Chương trình cũng tìm ra như thế. Nhưng bạn có thể xoay hai orbital vào nhau:
$$ \psi_\mathrm{a} = \frac{\psi_\sigma + \psi_\pi}{\sqrt2}, \qquad \psi_\mathrm{b} = \frac{\psi_\sigma - \psi_\pi}{\sqrt2} . $$ {#eq:mis-bent}
Ta nhận được hai orbital như nhau, một cong lên và một cong xuống, như hai quả chuối (@fig:mis-same-density-other-orbitals). Trong hai bức tranh, bức nào đúng?

::: figure fig:mis-same-density-other-orbitals {fig=q1-14-same-density-other-orbitals width=1}
Liên kết đôi của ethene, cắt dọc qua hai nguyên tử carbon. Phía trên là σ và π. Phía dưới là hai orbital cong. Bên phải là mật độ của bốn electron, như nhau cho cả hai. Tính với một định thức và bộ cc-pVTZ.
:::

::: derivation der:mis-turn (Không có gì thay đổi)
*Bước 1. Định thức.* Lấy hai electron cùng spin ở trong $\psi_\sigma$ và $\psi_\pi$. Định thức của chúng có hai cột. Hãy đặt $\psi_\mathrm{a}$ và $\psi_\mathrm{b}$ vào thế chỗ hai cột ấy. Theo các quy tắc ở @sec:spi-three-rows, bạn được cộng cột này vào cột kia mà giá trị vẫn giữ nguyên. Hai cột mới là những tổng như thế, có thừa số đứng trước.

*Bước 2. Thừa số.* Với hai hàng, hãy viết ra:
$$ \begin{vmatrix} \psi_\mathrm{a}(1) & \psi_\mathrm{b}(1) \\ \psi_\mathrm{a}(2) & \psi_\mathrm{b}(2) \end{vmatrix} = \frac12\bigl[(\sigma_1 + \pi_1)(\sigma_2 - \pi_2) - (\sigma_1 - \pi_1)(\sigma_2 + \pi_2)\bigr] = -(\sigma_1\pi_2 - \pi_1\sigma_2) . $$
Đó là định thức cũ với dấu ngược lại.

*Bước 3. Đọc kết quả.* Không ai đo được dấu của một hàm sóng. Vậy hai bộ orbital mô tả *cùng một trạng thái*. Năng lượng, mật độ, moment lưỡng cực và mọi con số khác đều bằng nhau.
:::

Với mật độ, bạn thấy điều đó chỉ bằng một dòng: $\psi_\mathrm{a}^2 + \psi_\mathrm{b}^2 = \psi_\sigma^2 + \psi_\pi^2$, vì các số hạng chéo triệt tiêu nhau. Góc nào cũng thế, không riêng gì 45°. Hãy tự xoay cặp orbital ở @fig:mis-turn-the-orbitals.

::: figure fig:mis-turn-the-orbitals {fig=q1-14-turn-the-orbitals width=1 interactive=turn-the-orbitals}
Bạn xoay một cặp orbital, một s và một p của cùng một nguyên tử. Mỗi orbital đổi dạng của mình. Tổng hai mật độ vẫn giữ nguyên ở mọi điểm. Trang in cho thấy 0° và 45°.
:::

Vậy câu hỏi "orbital nào là orbital đúng?" không có câu trả lời, chừng nào bạn còn hỏi về cả phân tử. Chỉ có những orbital *hữu ích*. $\sigma$ và $\pi$ thuộc về các mức, và khi ánh sáng lấy đi một electron, chúng cho bạn biết cái giá (@law:scf-koopmans). Hai orbital cong thuộc về hình vẽ có hai vạch giữa hai nguyên tử. P1 dùng cả hai, và bây giờ bạn thấy vì sao làm thế là được phép.

## Một câu trả lời thành thật {#sec:mis-honest}

Năm 2004, một bài báo có tên "Tomographic imaging of molecular orbitals" (chụp cắt lớp các orbital phân tử) [@itatani2004]. Người ta quay các phân tử nitrogen về cùng một hướng rồi chiếu vào những chớp laser ngắn. Từ ánh sáng quay trở lại, các tác giả tính ra một bức ảnh trông giống orbital cao nhất của nitrogen, có đủ đồi và nút. Vậy có phải người ta đã chụp ảnh một orbital?

Phép đo là thật, và bức ảnh cũng thật. Nhưng hãy nghĩ xem cái gì đã được đo. Một electron rời phân tử rồi quay lại. Một thí nghiệm như thế so sánh *hai trạng thái*: phân tử có 14 electron, và ion có 13 electron. Hàm nối hai trạng thái ấy có dạng gần đúng của một orbital. Nó có tên riêng, và nó tồn tại cả với các trạng thái chính xác, nơi không còn định thức nào. Truhlar và bốn tác giả khác nói thẳng: cái nhìn thấy trong những thí nghiệm như thế không phải là các orbital của một định thức, mà là những hàm giữa hai trạng thái này [@truhlar2019]. Krylov đã viết cả một bài báo về việc chúng hữu ích đến đâu [@krylov2020].

::: figure fig:mis-what-pictures-show {fig=q1-14-what-pictures-show width=1}
Một thí nghiệm so sánh cái gì khi có người đưa ra ảnh của một orbital: phân tử lúc trước và ion lúc sau. Chỗ khác nhau có dạng gần đúng của một orbital.
:::

Vậy đây là câu trả lời của chúng tôi, trong ba câu.

- Orbital là một hàm của *một* electron, và ta tạo ra nó để có thể dựng hàm sóng của nhiều electron từ nó.
- Với nguyên tử hydrogen, nó là chính trạng thái. Với mọi thứ khác, nó là một viên gạch, và những viên gạch khác cũng xây được đúng ngôi nhà ấy.
- Những viên gạch tốt nhất nói đúng được đôi điều về chuyện xảy ra khi *một* electron đi hay đến, và vì thế các nhà hoá học thấy được chúng trong các phép đo của mình.

Như thế là ít hơn điều một số cuốn sách hứa. Vậy mà vẫn nhiều. Với một định thức gồm những orbital tốt, bạn có hơn 99 phần trăm năng lượng của gần như bất kì phân tử nào, có hình dạng của nó, và có một từ cho mỗi liên kết của nó.

::: check chk:mis-orbital
1. Trong ba câu ở @fig:mis-check-orbital, những câu nào đúng?
2. Có người xoay hai orbital của liên kết σ và liên kết π trong ethene đi 30° chứ không phải 45°. Năng lượng của định thức thay đổi ra sao?
3. Bạn có thể xoay một orbital đã đầy vào một orbital *trống* theo cách ấy mà không có gì thay đổi không?
4. Bạn cần Q4 cho câu hỏi nào và Q3 cho câu hỏi nào: hình dạng của một dược chất có 60 nguyên tử; năng lượng để kéo $\ce{F2}$ ra?
:::

::: figure fig:mis-check-orbital {fig=q1-14-check-orbital width=0.95}
Dành cho câu 1. Ba câu về orbital.
:::
