---
title: Bài tập
source: content/Q1-quantum-chemistry/09-small-disturbances/exercises.md
source_hash: 3bd3f6c2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể tốn cả một buổi tối, và phần lời giải có gợi ý cho mỗi bài ba sao. Hãy nói *dấu* của một độ dời trước khi tính nó, và viết ra. Những con số không có nguồn là số tự đặt ra. Một hartree là 27,2114 eV, một bohr là 52,918 pm, và cái hộp dài 1 nm có các mức $n^2 \times 0{,}3760$ eV.

## Những bước đầu tiên

::: exercise exr:nud-quarter-bump {level=1 kind=computation}
Trong một cái hộp dài 1 nm, sàn được nâng lên 0,1 eV trên cả *nửa* ở giữa, từ 0,25 đến 0,75 nm.

- *(a)* Trong các trạng thái 1, 2 và 3, trạng thái nào cảm thấy nó nhiều nhất, trạng thái nào ít nhất? Hãy đoán từ @fig:nud-where, ở đó cái bướu thì hẹp.
- *(b)* Tỉ lệ đám mây của trạng thái $n$ nằm trên bướu là $\frac12 + \frac1\pi$ với $n = 1$, $\frac12$ với $n = 2$ và $\frac12 - \frac1{3\pi}$ với $n = 3$. Hãy tính ba độ dời ở bậc một.
- *(c)* Bước nhảy từ mức 1 lên mức 2 thay đổi bao nhiêu, và vạch này dời về phía đỏ hay phía xanh?
- *(d)* Độ dời của một trạng thái có số $n$ lớn là bao nhiêu? Hãy trả lời không dùng công thức.
:::

::: exercise exr:nud-sign-of-a-shift {level=1 kind=context views=true}
Một phẩm màu có một mạch với số chỗ lẻ. Electron nhận ánh sáng đi từ mức 1 lên mức 2. Một nhà hoá học thay nguyên tử ở chính giữa, và vạch dời về phía đỏ.

- *(a)* Nguyên tử mới đã đặt một cái bướu hay một cái hố vào giữa hộp?
- *(b)* Hãy kể điều đó bằng ba hình: sàn của hộp, đám mây của các trạng thái 1 và 2 ở trên nó, và hai mức trước và sau.
- *(c)* Trong một phẩm màu dài hơn cùng loại, bước nhảy đi từ mức 2 lên mức 3. Người ta cũng thay nguyên tử như thế. Vạch của nó dời về phía nào?
:::

::: exercise exr:nud-argon-in-a-field {level=1 kind=computation}
*Trước khi tính.* Một nguyên tử argon có 18 electron, và độ phân cực hoá của nó là 1,664 Å³. Nó đứng trong một trường $5\times10^7$ V/m. Điểm giữa của đám mây sẽ dời chừng bằng kích thước của nguyên tử, một phần trăm kích thước ấy, hay ít hơn bán kính của hạt nhân, chừng $4\times10^{-15}$ m?

- *(a)* Hãy tính $\alpha_\mathrm{p}$ theo $\mathrm{C^2\,m^2/J}$. ($4\pi\varepsilon_0 = \qty{1.1127e-10}{C^2/(J.m)}$.)
- *(b)* Hãy tính moment lưỡng cực, theo C m và theo debye. (1 D là $3{,}336\times10^{-30}$ C m.)
- *(c)* Đám mây gồm 18 electron đã dời bao xa?
- *(d)* Đó là bao nhiêu năng lượng, tính bằng eV? Hãy so với 0,026 eV, năng lượng mà nhiệt có thể cho ở nhiệt độ phòng.
:::

::: exercise exr:nud-dye {level=1 kind=context}
Trong một phân tử phẩm màu, mười electron ngồi trong một cái hộp dài 1,2 nm, mỗi mức hai electron. Phẩm màu nhận ánh sáng khi một electron đi từ mức 5 lên mức 6. Bây giờ người ta thay nguyên tử ở giữa bằng một nguyên tử hút electron mạnh hơn. Sàn hạ xuống 0,3 eV trên đoạn 0,1 nm chính giữa.

- *(a)* Hãy tính bước nhảy từ mức 5 lên mức 6 trong hộp phẳng, theo eV, và bước sóng. (Một photon 1 eV có bước sóng 1239,84 nm.)
- *(b)* Đoạn chính giữa giữ 14,5 phần trăm đám mây của trạng thái 5 và 3,0 phần trăm đám mây của trạng thái 6. Vì sao con số thứ nhất lớn hơn nhiều như thế?
- *(c)* Hãy tính cả hai độ dời ở bậc một, và bước sóng mới.
- *(d)* Một người bạn nói: "Nguyên tử mới hút electron, vậy ánh sáng phải có ít năng lượng hơn." Bạn ấy đã quên điều gì?
:::

## Hai ý cùng một lúc

::: exercise exr:nud-one-neighbour {level=2 kind=computation}
Trong cái hộp dài 1 nm, sàn của nửa phải cao hơn sàn của nửa trái 0,02 eV.

- *(a)* Hãy cho biết bậc một mà không tính.
- *(b)* Diện tích $\int\psi_1\psi_2\,\mathrm{d}x$ trên nửa phải là $-\frac{4}{3\pi}$. Hãy tính độ ghép với trạng thái 2.
- *(c)* Hãy tính phần góp của trạng thái 2 và độ dời ở bậc hai. Đám mây nghiêng về phía nào?
- *(d)* Tổng đầy đủ qua mọi láng giềng là $-6{,}65\times10^{-5}$ eV. Ở đây một láng giềng có đủ không? Vì sao độ nghiêng của @ex:nud-tilted-floor lại cho kết quả tốt hơn?
:::

::: exercise exr:nud-ring {level=2 kind=derivation}
Một electron chạy trên một cái vòng. Các trạng thái của nó là $\mathrm{e}^{\mathrm{i}M\varphi}/\sqrt{2\pi}$, và hai trạng thái $+M$ và $-M$ có cùng năng lượng (Chương 4). Bây giờ một chỗ của vòng bị thay đổi: trên một cung ngắn có góc $w$, năng lượng cao hơn $h$ (@fig:nud-problem-ring).

- *(a)* Bậc một cho gì với $M = 0$?
- *(b)* Hãy chứng tỏ rằng độ ghép giữa $M = 1$ và $M = -1$ là $\frac{h}{2\pi}\sin w$, nếu bạn tính $\varphi$ từ điểm giữa của cung.
- *(c)* Chỗ bị thay đổi chọn những hàm trộn nào? Hãy vẽ chúng, và tính độ dời của chúng với $h = 1$ eV và $w = 0{,}2$ rad.
- *(d)* Một trong hai độ dời gần bằng 0. Làm sao bạn có thể thấy trước điều này trong hình vẽ?
:::

::: figure fig:nud-problem-ring {fig=q1-09-problem-tilted-ring width=0.8}
Cho @exr:nud-ring. Một cái vòng có một chỗ bị thay đổi.
:::

::: exercise exr:nud-nucleus {level=2 kind=estimation}
Cho đến giờ, proton là một điểm. Một proton thật là một quả cầu nhỏ. Nếu điện tích của nó lấp đầy một quả cầu một cách đều đặn thì bán kính quả cầu là $R = 1{,}086\times10^{-15}$ m. Bên ngoài quả cầu không có gì thay đổi. Bên trong, electron bị hút yếu hơn so với một điểm (@fig:nud-problem-nucleus). Tính trung bình, thế năng bên trong cao hơn $0{,}3/R$ hartree, với $R$ tính bằng bohr.

- *(a)* Đám mây của 1s có mật độ $1/\pi$ ở hạt nhân, tính theo $a_0^{-3}$. Electron ở trong quả cầu với xác suất bao nhiêu?
- *(b)* Hãy chứng tỏ rằng bậc một là $\tfrac25R^2$, và tính nó theo eV. Mức đi lên hay đi xuống?
- *(c)* Muon là một người anh nặng cân của electron. Trong một nguyên tử gồm một proton và một muon, mọi chiều dài nhỏ hơn 185,84 lần và mọi năng lượng lớn hơn 185,84 lần. Ở đó độ dời lớn bao nhiêu?
- *(d)* Vì sao những nhà vật lí muốn biết kích thước của proton lại chịu khó làm việc với muon?
:::

::: figure fig:nud-problem-nucleus {fig=q1-09-problem-nucleus-with-size width=0.9}
Cho @exr:nud-nucleus. Thế năng của một electron ở gần một điểm và ở gần một quả cầu có cùng điện tích.
:::

::: exercise exr:nud-charge-near-argon {level=2 kind=computation}
Một ion có một điện tích nằm cách một nguyên tử argon một khoảng $R$ (@fig:nud-problem-charge). Trường của nó ở chỗ nguyên tử là $\frac{e}{4\pi\varepsilon_0R^2}$. Ta coi trường này là như nhau trong cả nguyên tử.

- *(a)* Hãy chứng tỏ rằng năng lượng là $-\frac12\,\alpha'\,\frac{e^2}{4\pi\varepsilon_0}\frac{1}{R^4}$, trong đó $\alpha' = 1{,}664$ Å³ là thể tích của độ phân cực hoá.
- *(b)* Hãy tính nó ở 400 pm, theo eV và theo kJ/mol. ($\frac{e^2}{4\pi\varepsilon_0} = 1{,}440$ eV nm.)
- *(c)* Ở khoảng cách gấp đôi, nó thành bao nhiêu?
- *(d)* Ion là Na⁺ hay Cl⁻ thì có khác gì không? Và kết quả ở 300 pm có gì đáng ngờ?
:::

::: figure fig:nud-problem-charge {fig=q1-09-problem-charge-near-atom width=0.9}
Cho @exr:nud-charge-near-argon. Một ion và một nguyên tử có đám mây đang nghiêng.
:::

::: exercise exr:nud-three-equal {level=2 kind=derivation}
Chín hàm thuộc về mức thứ ba của hydrogen: 3s, ba hàm 3p và năm hàm 3d. Một trường $F$ dọc theo $z$ chỉ ghép những hàm có cùng số $M$. Tính bằng hartree, và chưa kể dấu, các độ ghép là $3\sqrt6\,F$ giữa 3s và 3p với $M = 0$, $3\sqrt3\,F$ giữa 3p và 3d với $M = 0$, và $\tfrac92F$ giữa 3p và 3d với $M = 1$ và với $M = -1$.

- *(a)* Hãy xếp chín hàm thành các nhóm có cùng $M$.
- *(b)* Hãy giải nhóm có $M = \pm1$ và nhóm có $M = \pm2$.
- *(c)* Hãy chứng tỏ rằng nhóm có $M = 0$ có các độ dời 0 và $\pm9F$.
- *(d)* Có bao nhiêu vị trí, và mỗi vị trí có bao nhiêu hàm? Hãy kiểm tra tổng của bạn.
:::

::: exercise exr:nud-two-series {level=2 kind=data}
Bảng có các số hạng của hai chuỗi trong chương này. Chuỗi bên trái là hydrogen trong trường $F = 0{,}05$, tính bằng hartree. Chuỗi bên phải là năng lượng ion hoá của helium, tính bằng eV.

| Bậc theo $F$ | Hydrogen, $E_\mathrm{h}$ | Bậc theo lực đẩy | Helium, eV |
| -------- | -------- | -------- | -------- |
| 0 | −0,500000 | 0 | +54,42 |
| 2 | −0,005625 | 1 | −34,01 |
| 4 | −0,000347 | 2 | +4,29 |
| 6 | −0,000077 | 3 | −0,12 |

- *(a)* Hãy cộng dồn cả hai chuỗi, từng bước một.
- *(b)* Hãy chia mỗi số hạng cho số hạng đứng trước nó. Ở chuỗi nào tỉ số giảm, và ở chuỗi nào nó bắt đầu tăng?
- *(c)* Trong hai chuỗi, bạn tin chuỗi nào sẽ đi tiếp được, và vì sao? Hãy dùng @sec:nud-turns-bad.
- *(d)* Tổng bên trái cho −0,50605. Con số này *không* nói điều gì về một nguyên tử hydrogen trong một trường như thế?
:::

## Cho một buổi tối dài

::: exercise exr:nud-best-guess {level=3 kind=derivation}
Hãy tìm độ phân cực hoá của hydrogen bằng công cụ của Chương 7. Lấy hàm thử $\phi = (1 + cz)\,\psi_0$ có một cái núm $c$, tính bằng bohr và hartree.

- *(a)* Hãy chứng tỏ rằng độ xen phủ của $\phi$ với chính nó là $1 + c^2$.
- *(b)* Hãy chứng tỏ rằng năng lượng nằm trên $-\tfrac12$ một khoảng $\frac{\frac12c^2 + 2cF}{1 + c^2}$.
- *(c)* Hãy tìm $c$ tốt nhất với một trường nhỏ, và độ phân cực hoá. Nó bằng bao nhiêu phần trăm của giá trị đúng?
- *(d)* Có khi nào một hàm thử cho độ phân cực hoá của 1s quá *lớn* không? Bạn sẽ thêm gì vào $\phi$ để đến gần hơn?
:::

::: exercise exr:nud-fit {level=3 kind=data}
Một chương trình đã giải nguyên tử hydrogen trong trường bằng một ma trận lớn. Nó cho các năng lượng này.

| $F$ | $E/E_\mathrm{h}$ |
| -------- | -------- |
| 0,002 | −0,50000900 |
| 0,004 | −0,50003601 |
| 0,006 | −0,50008107 |
| 0,008 | −0,50014423 |
| 0,010 | −0,50022556 |
| 0,020 | −0,50090922 |

- *(a)* Bạn muốn có độ phân cực hoá và cả hệ số tiếp theo của chuỗi. Bạn sẽ vẽ cái gì theo cái gì để được một đường thẳng? Hãy thử trước khi đọc tiếp.
- *(b)* Hãy tính $(E + \tfrac12)/F^2$ cho sáu trường và vẽ nó theo $F^2$.
- *(c)* Hãy đọc chỗ đường thẳng cắt trục đứng, và độ dốc. So với @eq:nud-long-series.
- *(d)* Điểm cuối không nằm trên đường thẳng của các điểm kia. Nó lệch về phía nào, và vì sao?
- *(e)* Điểm đầu không giúp gì cho độ dốc. Vì sao?
:::

::: exercise exr:nud-spring {level=3 kind=derivation}
Một hạt gắn vào lò xo có năng lượng $\frac12k_\mathrm{f}x^2$. Bây giờ một lực không đổi $f$ kéo nó, $\hat H' = -fx$.

- *(a)* Hãy tìm độ dời chính xác của mọi mức. (Hãy viết $\frac12k_\mathrm{f}x^2 - fx$ thành một bình phương và một phần dư.)
- *(b)* Trạng thái thấp nhất chỉ được $x$ ghép với trạng thái kế tiếp, và diện tích ghép là $\sqrt{\hbar/2m\omega}$. Hãy tính bậc hai rồi so sánh.
- *(c)* Một electron gắn vào lò xo trong một điện trường: độ phân cực hoá của nó là bao nhiêu?
- *(d)* Lò xo phải có hằng số lực nào để nó mềm như một nguyên tử hydrogen? Hãy cho kết quả theo N/m.
- *(e)* Với lò xo, chuỗi dừng lại sau bậc hai. Với hydrogen, nó không bao giờ dừng. Hãy nói bằng lời xem có gì khác.
:::

::: exercise exr:nud-why-second-fails {level=3 kind=context views=true}
Ba mức nằm ở 0, 0 và 1 eV. Mỗi mức được ghép với từng mức kia, độ ghép 0,1 eV.

- *(a)* Hãy thử bậc hai cho mức thứ nhất. Phần nào của tổng bị hỏng?
- *(b)* Hãy dịch phần này của công thức thành một hình có các mức và các mũi tên, và thành một câu không có kí hiệu nào.
- *(c)* Hãy trộn hai mức bằng nhau trước. Bạn được hai hàm trộn nào, ở những năng lượng nào, và độ ghép của chúng với mức thứ ba là bao nhiêu?
- *(d)* Bây giờ hãy dùng bậc hai cho mức thứ ba. Hãy cho cả ba năng lượng. Một máy tính tìm ra −0,1000; 0,0783 và 1,0217 eV.
- *(e)* Hãy vẽ ba mức trước khi ghép, sau bước thứ nhất và sau bước thứ hai.
:::

::: exercise exr:nud-tear-off {level=3 kind=estimation}
Một trường phải mạnh đến đâu để giật được electron ra khỏi hydrogen? Ở phía mà trường hạ năng lượng, electron có thế năng $-\frac1r - Fr$, tính bằng bohr và hartree.

- *(a)* Đường cong này có một điểm cao nhất. Nó ở đâu, và cao bao nhiêu?
- *(b)* Ở trường nào thì điểm cao nhất hạ xuống đến mức thứ nhất, $-\tfrac12$? Hãy cho biết trường theo V/m, và vị trí.
- *(c)* Hãy làm như thế cho mức thứ hai, và cho một mức $n$.
- *(d)* Hãy nêu hai điều mà phép ước lượng này bỏ qua. Mỗi điều đẩy đáp án về phía nào?
:::
