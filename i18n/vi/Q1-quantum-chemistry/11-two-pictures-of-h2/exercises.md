---
title: Bài tập
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/exercises.md
source_hash: bc768a2f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên, hai sao cần hai ý, và ba sao có thể tốn cả một buổi tối. Phần lời giải có gợi ý cho mỗi bài ba sao. Khoảng cách tính bằng bohr và năng lượng tính bằng hartree, trừ khi bài nói khác đi.

## Những bước đầu tiên

::: exercise exr:pic-name-the-terms {level=1 kind=computation}
Hai electron ở trong orbital $\mathrm{A} + 2\mathrm{B}$ của một phân tử có hai nguyên tử không như nhau.

1. Hãy nhân ra $[\mathrm{A}(1) + 2\mathrm{B}(1)]\,[\mathrm{A}(2) + 2\mathrm{B}(2)]$. Những số hạng nào là ion, và mỗi số hạng có trọng số nào?
2. Bỏ qua sự xen phủ. Trong 25 lần nhìn, bao nhiêu lần cả hai electron ở B, bao nhiêu lần cả hai ở A, bao nhiêu lần mỗi bên một electron?
3. Nguyên tử nào mang dấu trừ của liên kết này?
:::

::: exercise exr:pic-the-wrong-end {level=1 kind=data}
Lấy một electron ra khỏi một nguyên tử fluorine (flo) tốn 17,42 eV, và một nguyên tử fluorine trả lại 3,40 eV khi nhận một electron [@kramida2024; @linstrom2026].

1. Từ hai nguyên tử, cái giá của $\ce{F+}$ và $\ce{F-}$ là bao nhiêu?
2. Một chương trình đặt hai electron của liên kết trong $\ce{F2}$ vào một orbital. Nếu mọi thứ khác trong chương trình đều đúng, đường cong của nó kết thúc cao hơn hai nguyên tử tự do bao nhiêu?
3. Liên kết của $\ce{F2}$ tốn chừng 1,6 eV. Chương trình nói gì về một phân tử đang bị kéo ra?
4. *Con số này không nói điều gì?* Câu 2 có nghĩa là chương trình cho độ dài liên kết sai không?
:::

::: exercise exr:pic-fill-the-corners {level=1 kind=computation}
Hãy vẽ bốn tờ giấy như ở @fig:pic-check-equal, mỗi tờ có bốn góc AA, BB, AB và BA. Viết trọng số của bốn hàm sau đây vào các góc.

1. $\psi_+(1)\,\psi_+(2)$
2. $\psi_-(1)\,\psi_-(2)$
3. $\psi_+(1)\,\psi_-(2) - \psi_-(1)\,\psi_+(2)$
4. $\psi_+(1)\,\psi_-(2) + \psi_-(1)\,\psi_+(2)$

Lấy trọng số lớn nhất của mỗi tờ là 1. Tờ nào là triplet của @sec:pic-triplet? Tờ nào đặt cả hai electron ở một nguyên tử, ở mọi khoảng cách?
:::

::: exercise exr:pic-read-three-curves {level=1 kind=data}
Hãy dùng @fig:pic-curve-of-each. Năng lượng được tính từ hai nguyên tử tự do.

1. Đọc độ sâu và độ dài của cả ba thung lũng, chính xác nhất mà bạn đọc được.
2. Hai trong các đường cong ở bên phải vẫn nằm dưới 0. Một đường cắt vạch 0. Ở đâu?
3. Một phân tử nằm trong thung lũng của đường cong cắt vạch 0 ấy. Đường cong này sẽ báo trước điều gì cho một phân tử bị kéo ra đến 2 Å, và sự thật là gì?
:::

## Hai ý cùng một lúc

::: exercise exr:pic-make-it-one {level=2 kind=derivation}
1. Hãy chỉ ra rằng diện tích dưới $[\mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)]^2$, lấy trên mọi vị trí của cả hai electron, là $2 + 2S^2$.
2. Với dấu trừ thì nó là bao nhiêu? Điều gì xảy ra với hàm triplet khi $R$ tiến đến 0?
3. Có người dùng $1/\sqrt2$ thay cho mẫu số đúng. Diện tích sai bao nhiêu phần trăm ở 1,4 bohr ($S$ = 0,7529) và ở 4 bohr ($S$ = 0,1893)?
:::

::: exercise exr:pic-share-at-three-bohr {level=2 kind=computation}
*Trước khi tính:* ở gần độ dài liên kết, các số hạng ion có trọng số 0,26. Bạn đoán ở 3 bohr sẽ nhiều hơn hay ít hơn? Hãy viết ra.

Với nguyên tử giữ nguyên ở 3 bohr, hai cấu hình có −0,9828 và −0,5750; $H_{12} = 0{,}1737$ và $S = 0{,}3485$.

1. Tìm năng lượng thấp của hàm trộn.
2. Hệ số đứng trước cấu hình thứ hai là $c = (E - H_{11})/H_{12}$. Hãy tính $c$, $t$ và $\lambda$.
3. Ở đây, cấu hình thứ hai có phần lớn hơn hẳn so với ở gần độ dài liên kết. Vậy mà các số hạng ion lại nhỏ đi. Hai điều này đi với nhau thế nào?
4. *Con số không nói điều gì?* Một người bạn đọc ra $\lambda^2$ rồi nói: "Cả hai electron ở một nguyên tử trong 2 phần trăm số lần nhìn." Câu này sai ở đâu? Hãy dùng @fig:pic-weights ở 4 bohr.
:::

::: exercise exr:pic-not-half-ionic {level=2 kind=computation views=true}
Trong hydrogen fluoride, cặp electron của liên kết đã dời về phía fluorine. Từ moment lưỡng cực, Tập P1 tìm thấy rằng 41 phần trăm của một điện tích đã chuyển sang (@chk:between-the-corners). Hãy đặt cả hai electron vào một orbital $c_\mathrm{F}\,\mathrm{F} + c_\mathrm{H}\,\mathrm{H}$ và bỏ qua sự xen phủ.

1. Hãy mô tả liên kết theo ba góc nhìn: phép đo tìm thấy gì, cặp electron ở đâu, và ta viết nó thế nào.
2. Mỗi electron mang đến cho fluorine điện tích $c_\mathrm{F}^2$. Một cặp chia đều thì mang đến một phần hai mỗi electron. Hãy chỉ ra rằng $c_\mathrm{F}^2 = 0{,}705$ và $c_\mathrm{H}^2 = 0{,}295$.
3. Trong 100 lần nhìn, bao nhiêu lần cả hai electron ở F, bao nhiêu lần cả hai ở H, bao nhiêu lần mỗi bên một electron?
4. Bây giờ hãy dựng một hàm khác: mỗi nguyên tử một electron, thêm số hạng có cả hai ở F, và không có số hạng nào có cả hai ở H. Cả hai phải ở F thường xuyên đến đâu để điện tích vẫn như thế? Hãy so với câu 3. Momen lưỡng cực có phân xử được giữa hai hàm không?
:::

::: exercise exr:pic-lithium-hydride {level=2 kind=data views=true}
Lithium (liti) cho đi một electron với giá 5,39 eV, và hydrogen nhận nó với 0,75 eV [@kramida2024; @linstrom2026]. @fig:pic-problem-lih có hai đường cong cho một cặp Li và H: hai nguyên tử trung hoà, và hai ion hút nhau với $14{,}40/R$ electronvolt, $R$ tính bằng ångström.

1. Hai đường cong cắt nhau ở khoảng cách nào?
2. Phân tử dài 1,596 Å và có moment lưỡng cực 5,88 D [@linstrom2026]. Một điện tích trọn vẹn ở khoảng cách này sẽ cho 7,66 D. Đó là tỉ lệ bao nhiêu?
3. Hãy mô tả cặp này ở gần điểm thấp nhất và ở 10 Å theo ba góc nhìn: bạn có thể đo được gì, các electron ở đâu, hàm có những số hạng nào.
4. Một bức tranh có một orbital cho cả hai electron: nó có phải là bước đầu tiên tốt khi ở gần không, và khi ở xa?
:::

::: figure fig:pic-problem-lih {fig=q1-11-problem-lih width=0.95}
Cho @exr:pic-lithium-hydride: hai nguyên tử trung hoà, và hai ion được coi như hai điện tích điểm. Lực đẩy ở khoảng cách ngắn không được tính đến, nên hình vẽ dừng lại trước điểm thấp nhất.
:::

::: exercise exr:pic-the-push-of-the-triplet {level=2 kind=data}
Với nhiều hàm, chương trình của chúng tôi tìm được cho triplet những năng lượng tốt hơn bảng trong @ex:pic-triplet.

| $R$, bohr | 1,4 | 2 | 3 | 4 | 5 | 6 |
| --- | --: | --: | --: | --: | --: | --: |
| $E$, $E_\mathrm{h}$ | −0,7817 | −0,8965 | −0,9717 | −0,99313 | −0,99847 | −0,99964 |

1. Ở 1,4; 2 và 3 bohr, triplet cao hơn hai nguyên tử bao nhiêu electronvolt? Hàm đơn giản đã quá cao bao nhiêu?
2. Khi thêm một bohr, độ cao này giảm bao nhiêu lần, từ 3 đến 4 và từ 4 đến 5?
3. Trong một chất khí ở 300 K, một nguyên tử có chừng 0,026 eV để tiêu. Hai nguyên tử có spin như nhau đến gần nhau được bao nhiêu?
4. Hãy so khoảng cách của bạn với độ dài của phân tử.
:::

::: exercise exr:pic-two-kinds-of-hydrogen {level=2 kind=context}
Proton cũng có spin, và hai proton theo cùng một quy tắc như hai electron. Trong $\ce{H2}$, spin của hai proton làm thành một singlet hoặc một triplet. Phân tử quay, và singlet chỉ cho phép các trạng thái quay $J = 0, 2, 4, \ldots$ Triplet chỉ cho phép $J = 1, 3, 5, \ldots$ Loại thứ nhất gọi là hydrogen *para*, loại thứ hai gọi là *ortho* (@fig:pic-problem-kinds).

1. Trong hydrogen ấm, mỗi hàm spin trong bốn hàm gặp thường xuyên như nhau. Tỉ số giữa ortho và para là bao nhiêu?
2. Bước từ $J = 0$ lên $J = 1$ là 118,6 cm⁻¹. Với một mol thì đó là bao nhiêu kJ? (Một cm⁻¹ là 0,01196 kJ/mol.)
3. Trong chất lỏng ở 20 K, gần như mọi phân tử muốn trạng thái thấp nhất, và cuối cùng 99,8 phần trăm là para [@wikipediaspinisomers2026]. Nhưng sự thay đổi thì chậm. Bao nhiêu nhiệt toả ra từ một mol chất lỏng mới làm trong khi nó thay đổi?
4. Một mol chất lỏng cần 0,904 kJ để sôi. Vì sao những nơi sản xuất hydrogen lỏng để cho sự thay đổi xảy ra *trước khi* đổ đầy bồn chứa?
:::

::: figure fig:pic-problem-kinds {fig=q1-11-problem-hydrogen-of-two-kinds width=0.95}
Cho @exr:pic-two-kinds-of-hydrogen: các trạng thái quay thấp nhất, para ở bên trái và ortho ở bên phải.
:::

## Cho một buổi tối dài

::: exercise exr:pic-a-third-road {level=3 kind=derivation}
Năm 1949, Coulson và Fischer để cho mỗi hàm *nghiêng* sang bên kia: $a = \mathrm{A} + \kappa\mathrm{B}$ và $b = \mathrm{B} + \kappa\mathrm{A}$, rồi đặt vào mỗi hàm một electron: $a(1)\,b(2) + b(1)\,a(2)$ [@shaik2021].

1. Hãy nhân ra, rồi gom theo $C$ và $I$.
2. Hãy chỉ ra rằng đây là hàm của @der:pic-one-mixing với $\lambda = \dfrac{2\kappa}{1 + \kappa^2}$.
3. $\kappa$ nào cho $\lambda = 0{,}2645$? $\kappa = 0$ và $\kappa = 1$ cho gì?
4. Một đồng nghiệp nói rằng hàm này không có số hạng ion, vì mỗi electron có một hàm riêng. Người ấy có đúng không? Bây giờ bạn nói gì về từ "ion"?
:::

::: exercise exr:pic-the-end-of-the-curve {level=3 kind=estimation}
Ở xa, bức tranh có mỗi nguyên tử một electron cho một phần lợi đi gần đúng theo $S^2$.

1. Hãy thử điều đó. Năng lượng của nguyên tử giữ nguyên là −1,0025247 ở 5 bohr; −1,0005092 ở 6 và −1,0000174 ở 8. Bình phương của độ xen phủ là 0,009327; 0,002218 và 0,0001035. Tỉ số có ổn định không?
2. Vì sao là $S^2$ mà không phải $S$ như ở ion?
3. Đường cong đã biết có −1,0008357; −1,0000556 và −1,0000088 ở 6, 8 và 10 bohr. Ở 10 bohr, hàm cho −1,0000005. Phần còn thiếu ở 6, 8 và 10 bohr lớn bao nhiêu?
4. Phần này giảm như một hàm mũ hay như một luỹ thừa của $1/R$? Hãy tìm luỹ thừa ấy từ hai giá trị cạnh nhau. Một lực hút như thế có thể từ đâu đến, nếu không phải từ việc dùng chung?
:::

::: exercise exr:pic-twist-a-double-bond {level=3 kind=computation views=true}
Trong ethene, hai hàm p đứng cạnh nhau, mỗi nguyên tử carbon (cacbon) một hàm, và có hai electron trong chúng (@fig:pic-problem-twist). Bây giờ một nửa phân tử bị xoay đi một góc $\theta$. Độ xen phủ của hai hàm là $S = S_0\cos\theta$. Hai nguyên tử carbon ở yên chỗ của mình.

1. Ở 90°, $S$ bằng không, và $\psi_+$ cùng $\psi_-$ có năng lượng như nhau. Đặt cả hai electron vào $\psi_+$: hàm này có tỉ lệ số hạng ion là bao nhiêu, và hai nguyên tử carbon cách nhau bao xa?
2. Khi ấy hai cấu hình có cùng năng lượng $E_0$, và $H_{12} = k$ với $k > 0$. Hãy tìm năng lượng thấp của hàm trộn, cùng với $c$, $t$ và $\lambda$.
3. Hãy mô tả phân tử bị xoắn theo ba góc nhìn. Bạn chọn bước đầu tiên nào cho nó, và vì sao điều quyết định không phải là khoảng cách?
4. Ở 90°, $X$ của @eq:pic-heitler-london chỉ còn lực đẩy $K$, và nó dương. Trong bức tranh này, singlet hay triplet có năng lượng thấp hơn?
:::

::: figure fig:pic-problem-twist {fig=q1-11-problem-dihydrogen-in-carbon width=0.95}
Cho @exr:pic-twist-a-double-bond: ethene, phẳng và bị xoắn, với hai hàm p mà hai electron ở trong đó.
:::

::: exercise exr:pic-fit-a-spring {level=3 kind=data}
Ở gần điểm thấp nhất, đường cong đã biết gần như là một cái lò xo. Hãy lấy năm điểm này [@pachucki2010]:

| $R$, bohr | 1,0 | 1,2 | 1,4 | 1,6 | 1,8 |
| --- | --: | --: | --: | --: | --: |
| $E$, $E_\mathrm{h}$ | −1,124540 | −1,164935 | −1,174476 | −1,168583 | −1,155069 |

1. Hằng số của một lò xo là $k = [E(R - h) + E(R + h) - 2E(R)]/h^2$. Hãy tính nó ở 1,4 bohr với $h = 0{,}2$.
2. Dao động có $\sqrt{k/\mu}$ theo đơn vị nguyên tử, với $\mu = 918{,}1$ cho hai proton. Một đơn vị như thế là 219 475 cm⁻¹. Hãy so với giá trị đo được, 4401 cm⁻¹.
3. Một quy tắc tốt hơn dùng cả năm điểm: $k = [-E_{1{,}0} + 16E_{1{,}2} - 30E_{1{,}4} + 16E_{1{,}6} - E_{1{,}8}]/(12h^2)$. Nó cho gì?
4. Vì sao kết quả thứ nhất quá cao hai phần trăm? Điều này nói gì về từ "lò xo"?
:::

::: exercise exr:pic-orbitals-are-wrong {level=3 kind=context}
Một trang mạng viết: "**Orbital là sai.** Chúng nói rằng một phân tử $\ce{H2}$ bị gãy thì biến thành $\ce{H+}$ và $\ce{H-}$ trong một nửa số lần. Nhà hoá học nào cũng biết đó là chuyện vô lí. Các electron thật ngồi thành cặp giữa các nguyên tử. Hãy vứt orbital của bạn đi!" (Trang này do chúng tôi đặt ra.)

1. Trong đó có gì đúng?
2. Hãy tìm hai chỗ sai, và đưa ra một con số để phản bác mỗi chỗ.
3. Bạn sẽ hỏi người viết câu gì về bức tranh *của chính ông ấy*?
4. Hãy viết một câu trả lời công bằng, dài nhất là 60 từ. Nó không được nói rằng một trong hai bức tranh đã thắng.
:::
