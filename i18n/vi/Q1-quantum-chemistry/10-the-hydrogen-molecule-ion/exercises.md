---
title: Bài tập
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/exercises.md
source_hash: ada4a3f1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên, hai sao cần hai ý, và ba sao có thể tốn cả một buổi tối. Phần lời giải có gợi ý cho mỗi bài ba sao. Khoảng cách tính bằng bohr và năng lượng tính bằng hartree, trừ khi bài nói khác đi.

## Những bước đầu tiên

::: exercise exr:ion-three-overlaps {level=1 kind=computation}
Hãy tính độ xen phủ của hai nguyên tử hydrogen ở 1, 3 và 5 bohr. Từ 1 đến 3 nó giảm bao nhiêu lần, và từ 3 đến 5 bao nhiêu lần? Không cần tính, bạn nghĩ nó còn bao nhiêu ở 20 bohr?
:::

::: exercise exr:ion-two-from-three {level=1 kind=computation}
Ở 1,5 bohr, hai hàm hydrogen giữ nguyên có $S$ = 0,7252, $\alpha$ = −0,4170 và $\beta$ = −0,4370.

1. Hãy tìm $E_+$ và $E_-$.
2. Mỗi năng lượng ấy khác $\alpha$ bao nhiêu? So tỉ số với @rem:ion-antibonding.
3. Một ion ở trạng thái $\psi_+$ có được giữ lại ở khoảng cách này không?
:::

::: exercise exr:ion-lithium {level=1 kind=data}
@fig:ion-problem-lithium cho thấy điểm thấp nhất của bốn đường cong: $\ce{H2}$, $\ce{H2+}$, $\ce{Li2}$ và $\ce{Li2^+}$ [@linstrom2026; @dunning2024].

1. Đọc độ dài và độ sâu của mỗi đường.
2. Với hydrogen, còn lại bao nhiêu phần của độ sâu khi một trong hai electron liên kết ra đi?
3. Hãy hỏi như thế với lithium (liti). Nó có hợp với câu "hai electron làm liên kết mạnh hơn một electron" không?
4. *Con số này không nói điều gì?* Từ độ sâu của $\ce{Li2^+}$, có người kết luận rằng liên kết trong đó cũng ngắn hơn trong $\ce{Li2}$. Bạn trả lời thế nào?
:::

::: figure fig:ion-problem-lithium {fig=q1-10-problem-lithium-dimer-ion width=0.95}
Cho @exr:ion-lithium: điểm thấp nhất của bốn đường cong. Năng lượng được tính từ các phần tách rời.
:::

::: exercise exr:ion-which-has-a-node {level=1 kind=computation views=true}
Lấy hai trạng thái của $\ce{H2+}$ và mô tả mỗi trạng thái theo ba cách nhìn.

1. Ánh sáng làm gì với một ion ở trạng thái dưới, và điều gì xảy ra với một ion ở trạng thái trên?
2. Electron ở đâu, và ở đâu thì không bao giờ tìm thấy nó? Hãy nói cho một người bạn không nhìn được các bản đồ.
3. Viết cả hai hàm, và từ công thức tìm xem $\psi_-$ bằng 0 ở đâu.
:::

## Hai ý cùng một lúc

::: exercise exr:ion-make-it-one {level=2 kind=derivation}
Hãy chứng tỏ rằng diện tích dưới $\psi_+^2$ trong @eq:ion-two-functions bằng 1, và làm như thế với $\psi_-^2$. Rồi có người dùng $1/\sqrt2$ cho cả hai. Ở 2,5 bohr, diện tích sai bao nhiêu phần trăm với tổng, và bao nhiêu với hiệu?
:::

::: exercise exr:ion-density-in-the-middle {level=2 kind=computation}
*Trước khi tính:* so với một nửa của mỗi nguyên tử, bạn nghĩ mật độ ở chính giữa tăng nhiều lần hơn khi hai proton ở gần nhau hay khi chúng ở xa nhau? Hãy viết ra.

1. Chứng tỏ rằng thừa số ấy là $2/(1 + S)$ với tổng.
2. Tính nó ở 1; 2,5 và 6 bohr.
3. Tính mật độ của tổng ở chính giữa, tại 2 và 6 bohr. Bây giờ hãy nói trong một câu vì sao một thừa số lớn không có nghĩa là một liên kết mạnh.
:::

::: exercise exr:ion-read-the-slope {level=2 kind=derivation}
Hãy nhìn @fig:ion-two-costs và chỉ dùng @eq:ion-virial.

1. Đường cong $E(R)$ giảm khi bạn đi vào từ xa. Hãy chứng tỏ rằng khi ấy động năng nhỏ hơn $-E$.
2. Ở 4 bohr, năng lượng chính xác là −0,5461 và độ dốc là 0,0270. Hãy tìm cả hai năng lượng. Cái nào thấp hơn trong nguyên tử tự do?
3. Ở 1,5 bohr, năng lượng là −0,5823 và độ dốc là −0,1031. Hãy làm lại.
4. Có khoảng cách nào mà *cả hai* năng lượng đều thấp hơn trong nguyên tử tự do không? Hãy dùng hình vẽ, rồi dùng bài đọc ở @sec:ion-two-costs.
:::

::: exercise exr:ion-helium-and-a-proton {level=2 kind=data views=true}
Đặt một electron gần một hạt nhân helium (heli) và một proton. @fig:ion-problem-heh có hai đường cong thấp nhất của $\ce{HeH^{2+}}$, chính xác.

1. Hai đường cong kết thúc ở bên phải tại −2 và −0,5. Ở mỗi đầu có gì? Kiểm tra cả hai con số bằng năng lượng của một nguyên tử có một electron, $-Z^2/2$.
2. Có liên kết ở trạng thái thấp nhất không? Ở 8 bohr, năng lượng của nó là −1,875. Định luật lâu đời nào cho con số này?
3. Mô tả trạng thái thấp nhất theo ba cách nhìn, và so nó với $\ce{H2+}$. Electron ở đâu?
4. Đường cong thứ hai có một thung lũng nông ở gần 4 bohr. Nó sâu bao nhiêu electronvolt, nếu năng lượng ở đó là −0,5311? Một ion trong thung lũng này có ở lại đó không?
:::

::: figure fig:ion-problem-heh {fig=q1-10-problem-heh-two-plus width=0.95}
Cho @exr:ion-helium-and-a-proton: hai đường cong thấp nhất của một electron với một hạt nhân helium và một proton.
:::

::: exercise exr:ion-three-weights {level=2 kind=data}
Hãy dùng bảng ở @ex:ion-three-ions. Một hạt nhân tritium nặng bằng 5496,9 electron, một deuteron bằng 3670,5 và một proton bằng 1836,2.

1. Với hai hạt nhân như nhau, khối lượng rút gọn bằng nửa khối lượng của một hạt nhân. Hãy chứng tỏ rằng năng lượng điểm không của $\ce{H2+}$ và $\ce{D2+}$ gần như tỉ lệ với một chia cho căn bậc hai của nó.
2. Hãy báo trước năng lượng điểm không của $\ce{T2+}$ và năng lượng làm vỡ nó.
3. Tỉ số ở câu 1 không đúng hẳn bằng tỉ số của các căn. Điều này nói gì về đường cong?
4. Vì sao *khoảng cách tốt nhất* của đường cong không cho bạn biết mình đang có ion nào trong ba ion?
:::

::: exercise exr:ion-jellyfish {level=2 kind=context}
Một tạp chí in hình $\ce{H2+}$: hai quả bóng đỏ ở bên trái và bên phải, và giữa chúng là một con sứa xanh phát sáng, mỗi tay giữ một quả bóng. Dòng chữ bên dưới nói: "Electron ngồi đúng ở chính giữa và dán hai hạt nhân lại với nhau. Việc này giải phóng năng lượng được cất trong liên kết." (Hình và dòng chữ là do chúng tôi nghĩ ra.)

1. Trong đó có gì đúng?
2. Hãy tìm ba điều mà chương này sẽ nói theo cách khác. Với mỗi điều, hãy cho một con số nếu có thể.
3. Hãy viết một dòng chữ tốt hơn, dài nhất là 30 chữ.
:::

## Cho một buổi tối dài

::: exercise exr:ion-more-up {level=3 kind=derivation}
1. Chứng minh @rem:ion-antibonding từ @eq:ion-lcao.
2. Hai electron ở trong $\psi_+$ và hai ở trong $\psi_-$, và chúng không cảm thấy nhau. Hãy chứng tỏ rằng tổng của bốn năng lượng là $4\alpha - \dfrac{4S(\beta - \alpha S)}{1 - S^2}$.
3. Số hạng thứ hai có dấu gì? Nó nói gì về hai nguyên tử helium?
:::

::: exercise exr:ion-far-away {level=3 kind=derivation}
Ở xa, proton là một điện tích nhỏ đối với nguyên tử. Chương 9 thấy rằng một nguyên tử trong điện trường $F$ được lợi $\frac12\,\alpha_\mathrm{pol}F^2$, và với hydrogen $\alpha_\mathrm{pol} = 4{,}5$ trong các đơn vị này.

1. Hãy chứng tỏ rằng ở khoảng cách lớn, năng lượng của ion đi theo $-0{,}5 - 2{,}25/R^4$.
2. Ở 10 bohr, hai năng lượng chính xác là −0,500579 và −0,499901. Trung bình của chúng không có $\beta$ ở trong. Hãy so nó với công thức của bạn.
3. Ở cùng khoảng cách ấy, phần của liên kết đến từ việc dùng chung lớn bao nhiêu? Một nửa khoảng chênh năng lượng giữa hai mức là một thước đo tốt.
4. Phần nào trong hai phần thắng ở 15 bohr? Ở đó, hai năng lượng là −0,5000489 và −0,5000421.
:::

::: exercise exr:ion-let-them-lean {level=3 kind=computation}
Ngoài hàm $\mathrm{e}^{-\zeta r}$, hãy cho mỗi nguyên tử của cặp thêm một hàm p nằm dọc theo đường thẳng. Nhờ đối xứng, chỉ còn lại hai hàm: tổng của hai hàm tròn (1) và cặp hàm p nghiêng vào trong (2). Ở 2 bohr, với các kích thước do một chương trình chọn, các diện tích là
$$ H_{11} = -\qty{0.58651}{}, \quad H_{12} = -\qty{0.35751}{}, \quad H_{22} = \qty{0.34020}{}, \quad S_{12} = \qty{0.40549}{}, \quad S_{11} = S_{22} = 1. $$

1. Viết ra bài toán 2×2 của Chương 7 và tìm năng lượng thấp hơn.
2. Bây giờ thung lũng sâu bao nhiêu electronvolt? Bao nhiêu trong đó đến từ việc nghiêng?
3. Hàm (2) có năng lượng *+0,34*, cao hơn nguyên tử tự do rất nhiều. Làm sao nó giúp được?
4. Trong hàm trộn tốt nhất có bao nhiêu (2), so với (1)?
:::

::: exercise exr:ion-three-protons {level=3 kind=derivation}
Ba proton đứng ở ba góc của một tam giác có ba cạnh bằng nhau $R$, và một electron đi đến (@fig:ion-problem-triangle). Hãy cho mỗi proton một hàm. Cả ba có cùng $\alpha_3$, và mỗi cặp có cùng $\beta_3$ và $S$.

1. Chứng tỏ rằng hàm $\phi_\mathrm{A} + \phi_\mathrm{B} + \phi_\mathrm{C}$ có năng lượng $E = \dfrac{\alpha_3 + 2\beta_3}{1 + 2S}$.
2. Chứng tỏ rằng $\phi_\mathrm{A} - \phi_\mathrm{B}$ có $\dfrac{\alpha_3 - \beta_3}{1 - S}$. Hàm nào khác có cùng năng lượng?
3. Ở 2,5 bohr, $\alpha_3$ = −0,081, $\beta_3$ = −0,160 và $S$ = 0,458, đã tính lực đẩy của cả ba proton. Hãy tính năng lượng thấp nhất. So nó với $\ce{H2+}$ và một proton ở xa, −0,565 với cùng các hàm ấy.
4. Một electron có giữ được ba proton không? Khi có electron thứ hai thì điều gì thay đổi, và điều gì không?
:::

::: figure fig:ion-problem-triangle {fig=q1-10-problem-triangle-of-protons width=0.95}
Cho @exr:ion-three-protons: ba proton với một electron và với hai electron, và các mức mà ba hàm tạo ra.
:::

::: exercise exr:ion-one-electron-of-carbon {level=3 kind=context}
Bạn được nhờ đánh giá một báo cáo: "Chúng tôi có một tinh thể trong đó hai nguyên tử carbon được giữ bằng *một* electron."

1. Tia X cho khoảng cách giữa hai nguyên tử. Những khoảng cách nào sẽ chống lại lời khẳng định, và vì sao một khoảng cách giữa 154 và 335 pm chưa phải là bằng chứng?
2. Một electron độc thân (electron không có bạn cặp) có thể được nhận ra bằng nam châm. Điều đó cho thấy gì, và không cho thấy gì?
3. Hai nguyên tử đung đưa ngược chiều nhau. Tần số cho bạn biết điều gì mà khoảng cách không cho biết?
4. Hãy nêu thêm một điều có thể giữ hai nguyên tử ở 292 pm mà không cần liên kết nào giữa chúng. Bạn sẽ thử điều đó thế nào?
:::
