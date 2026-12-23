---
title: Bài tập
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/exercises.md
source_hash: 863399f5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính, và viết điều bạn đoán ra giấy. Những con số không ghi nguồn là do chúng tôi đặt ra. Lúc nào bạn cũng có thể dùng các số này: $a_0 = 52{,}918$ pm, $E_\mathrm{h} = 27{,}2114$ eV, $hc = 1239{,}84$ eV nm, và 13,598 eV cho cái giá của electron trong hydrogen.

## Những bước đầu tiên

::: exercise exr:hat-which-jump {level=1 kind=computation}
Ba câu hỏi về ánh sáng của hydrogen.

- *(a)* Một electron rơi từ $n = 5$ xuống $n = 3$. Ánh sáng có bước sóng bao nhiêu? Bạn có nhìn thấy nó không?
- *(b)* Một vạch trong vùng tử ngoại có bước sóng 97,25 nm. Nó kết thúc ở $n = 1$. Nó bắt đầu ở đâu?
- *(c)* Một học sinh tìm thấy một vạch ở 500 nm trong ánh sáng của một đèn hydrogen. Đó có phải là vạch của hydrogen không?
:::

::: exercise exr:hat-nodes-of-four-p {level=1 kind=computation}
Hàm $R(r)$ của 4p có cái ngoặc $1 - \frac14x + \frac1{80}x^2$, với $x = r/a_0$, và đứng trước nó là thừa số $x$.

- *(a)* Trạng thái $4\mathrm{p}_z$ có mấy nút, và thuộc những loại nào?
- *(b)* Tìm bán kính của các nút tròn, tính bằng pm.
- *(c)* Khi $x$ lớn, số hạng nào đứng trước hàm mũ, và nó liên quan gì đến số 4?
:::

::: exercise exr:hat-change-the-units {level=1 kind=computation}
Một chương trình tính phân tử in ra các con số theo đơn vị nguyên tử.

- *(a)* Liên kết của $\ce{N2}$ dài 2,075 bohr. Đó là bao nhiêu picômét?
- *(b)* Hai dạng của một phân tử chênh nhau 0,0100 hartree. Đó là bao nhiêu eV, và bao nhiêu kJ/mol?
- *(c)* Năng lượng toàn phần của $\ce{He+}$ là bao nhiêu hartree? Còn năng lượng trung bình của lực hút trong đó?
- *(d)* Một người bạn viết: "Năng lượng của nguyên tử hydrogen là −13,6 hartree." Sai ở đâu?
:::

::: exercise exr:hat-which-curve-is-which {level=1 kind=context views=true}
Bốn đường cong phân bố xuyên tâm bị rơi mất nhãn. Đường A có một ngọn đồi, ở 212 pm. Đường B có hai ngọn đồi, một ngọn nhỏ ở 40 pm và một ngọn lớn ở 277 pm. Đường C có một ngọn đồi, ở 53 pm. Đường D có một ngọn đồi, ở 476 pm. Cả bốn đều thuộc về hydrogen, và không đường nào ở trên $n = 3$.

- *(a)* Gọi tên bốn trạng thái.
- *(b)* Với đường B, hãy vẽ ba thứ cạnh nhau: vết cắt qua đám mây với các dấu của nó, hàm $u$, và mức của nó trong các mức từ 1 đến 3.
- *(c)* Hai trong bốn trạng thái có cùng năng lượng. Đó là hai trạng thái nào, và làm sao bạn biết điều này từ các đường cong?
:::

## Hai ý cùng một lúc

::: exercise exr:hat-three-averages {level=2 kind=derivation}
*Trước khi tính.* Ngọn đồi của 1s ở $a_0$, và khoảng cách trung bình là $1{,}5\,a_0$. Bạn dự đoán căn bậc hai của trung bình của $r^2$ nằm ở đâu: gần hạt nhân hơn ngọn đồi, giữa hai số ấy, hay xa hơn cả hai?

- *(a)* Dùng @eq:hat-areas để chứng tỏ rằng diện tích dưới $4x^2\mathrm{e}^{-2x}$ bằng một.
- *(b)* Tìm trung bình của $r^2$ với 1s, và căn bậc hai của nó, tính bằng pm.
- *(c)* Một nửa của electron nằm trong vòng 71 pm. Vậy bây giờ có bốn "kích thước". Hãy xếp chúng thành một hàng, và nói ngắn gọn mỗi kích thước trả lời câu hỏi nào.
- *(d)* Với $\ce{He+}$ thì cả bốn thay đổi thế nào?
:::

::: exercise exr:hat-hill-of-two-p {level=2 kind=derivation}
Ở mỗi mức có một trạng thái có $\ell$ lớn nhất, bằng $n - 1$: 1s, 2p, 3d, 4f. Các trạng thái này không có nút tròn.

- *(a)* Tìm ngọn đồi của phân bố xuyên tâm của 2p.
- *(b)* Chứng tỏ rằng khi $\ell = n - 1$ thì hàm $u$ là $r^n\mathrm{e}^{-r/na_0}$, không kể một thừa số, và ngọn đồi ở $n^2a_0$.
- *(c)* Các vòng tròn của Bohr có bán kính $n^2a_0$. Trong hai bức tranh, điều gì giống nhau và điều gì không?
- *(d)* Đáy của $V_\ell$ với $\ell = 1$ ở $2a_0$ (@fig:hat-wall-from-turning). Vì sao ngọn đồi của 2p không nằm ở đó?
:::

::: exercise exr:hat-inside-the-proton {level=2 kind=estimation}
Một proton có bán kính chừng 0,84 fm [@codata2022].

- *(a)* Trước hết hãy ước lượng, bằng luỹ thừa của mười: phần nào của electron trong 1s nằm bên trong proton? Bạn chỉ cần tỉ số của hai bán kính.
- *(b)* Bây giờ hãy tính. Trong một quả cầu nhỏ như thế, $\mathrm{e}^{-2x}$ bằng một.
- *(c)* Làm như vậy với 2p, chỉ cần một luỹ thừa của tỉ số ấy. Vì sao ở đây nhỏ hơn nhiều đến thế?
- *(d)* Một muon nặng gấp 207 lần một electron. Nó ở trong proton thường xuyên hơn bao nhiêu lần? Nhờ nó người ta đo được cái gì?
:::

::: exercise exr:hat-an-unknown-slice {level=2 kind=context views=true}
Một hình vẽ cho thấy một vết cắt qua một trạng thái của hydrogen. Vết cắt là mặt phẳng của $x$ và $z$, và hạt nhân nằm ở giữa. Hàm bằng không trên một vòng tròn bán kính 318 pm và trên cả trục $x$. Nó không bằng không ở chỗ nào khác.

- *(a)* Đó là trạng thái nào?
- *(b)* Vẽ vết cắt, có dấu cộng và dấu trừ.
- *(c)* Bạn sẽ thấy gì trong một vết cắt theo mặt phẳng của $x$ và $y$?
- *(d)* Bây giờ hãy đưa vết cắt đầu tiên ra xa hạt nhân 200 pm, dọc theo $y$. Bán kính của vòng tròn là bao nhiêu? Còn ở 400 pm?
- *(e)* Vẽ phân bố xuyên tâm. Nó có mấy ngọn đồi? Nút nào nó không cho thấy?
:::

::: exercise exr:hat-lines-of-helium {level=2 kind=computation}
Trong một chất khí nóng, một số nguyên tử helium đã mất một electron. Electron còn lại cũng làm ra các vạch.

- *(a)* Chứng tỏ rằng các bước nhảy của $\ce{He+}$ từ một $n$ chẵn xuống 4 có năng lượng gần như của các vạch Balmer.
- *(b)* Một nhà thiên văn thấy các vạch ở 656,20; 541,31; 486,08; 454,29 và 434,00 nm. Đó là những bước nhảy nào? Những vạch nào trong đó không có bạn cặp ở hydrogen?
- *(c)* Cũng theo phép tính ấy, bạn cặp của vạch đầu tiên ở 656,47 nm. Vì sao hai số không bằng nhau?
- *(d)* Hạt nhân của helium nặng bằng 7294,3 electron. Hãy tính độ dịch theo phần triệu, và so với câu (c).
:::

::: exercise exr:hat-fifty {level=2 kind=context}
Giữa các ngôi sao có những nguyên tử hydrogen có $n = 50$, và trong phòng thí nghiệm người ta tạo ra chúng bằng laser (@fig:hat-problem-large-atoms).

- *(a)* Trạng thái có $\ell = 49$ lớn bao nhiêu? Hãy so nó với 1s, và với một thứ mà bạn biết.
- *(b)* Năng lượng nào giữ electron? Hãy so với 26 meV, chừng bằng số năng lượng mà một phân tử bên cạnh trong chất khí ở nhiệt độ phòng có thể cho.
- *(c)* Nguyên tử rơi từ $n = 51$ xuống $n = 50$. Nó phát ra bước sóng nào, và đó là loại bức xạ gì?
- *(d)* Mức này có bao nhiêu trạng thái, không kể spin?
- *(e)* Vì sao không ai tìm thấy một nguyên tử như thế trong một cốc nước?
:::

::: figure fig:hat-problem-large-atoms {fig=q1-05-problem-large-atoms width=0.9}
Cho @exr:hat-fifty. Ngọn đồi của phân bố xuyên tâm với các trạng thái có $\ell = n - 1$, theo $n$.
:::

## Cho một buổi tối dài

::: exercise exr:hat-right-angle {level=3 kind=derivation}
Hai trạng thái có năng lượng khác nhau của cùng một nguyên tử thì có độ xen phủ bằng không (Chương 3). Với các trạng thái s, điều này nghĩa là diện tích dưới $R_1R_2\,r^2$ bằng không. Hãy tìm 2s chỉ từ điều này.

- *(a)* Lấy $R = (1 + cx)\,\mathrm{e}^{-x/2}$, với $x = r/a_0$. Số $c$ nào làm cho độ xen phủ với 1s bằng không?
- *(b)* So với @ex:hat-two-s. Ở đó ta đã hỏi một điều khác. Hai đòi hỏi có khớp nhau không?
- *(c)* Tìm thừa số đứng trước làm cho diện tích dưới $P(r)$ bằng một.
- *(d)* Theo lập luận này, và không cần tính gì cả, vì sao 2s buộc phải có một nút?
- *(e)* Ta có phải đòi rằng 2p có độ xen phủ bằng không với 1s không?
:::

::: exercise exr:hat-half-rule {level=3 kind=derivation}
Trung bình của $1/r$ cho biết năng lượng trung bình của lực hút.

- *(a)* Tính $\langle 1/x\rangle$ với 1s, 2s và 2p, trong đó $x = r/a_0$.
- *(b)* So các kết quả với $1/n^2$. Năng lượng trung bình của lực hút ở mỗi trạng thái là bao nhiêu hartree?
- *(c)* Còn lại bao nhiêu cho năng lượng chuyển động? Hãy viết quy tắc một nửa của Chương 1 trong một dòng.
- *(d)* 2s và 2p có hai đám mây khác nhau. Thế mà cả hai trung bình đều khớp. Hãy dùng điều này để giải thích vì sao ngọn đồi bên trong của 2s không làm cho nó thấp hơn 2p.
- *(e)* Hạt nhân trở thành $\ce{He^{2+}}$. Ba năng lượng thay đổi thế nào?
:::

::: exercise exr:hat-two-p-by-pencil {level=3 kind=computation}
Hãy tìm năng lượng của 2p bằng bút chì, với những bước lớn 100 pm. Quy tắc là quy tắc của Chương 2: độ thay đổi mới của độ cao bằng độ thay đổi cũ cộng với $0{,}2625\,(V_\ell - E) \times$ độ cao, với các năng lượng tính bằng eV.

- *(a)* Tính $V_\ell$ với $\ell = 1$ ở 100, 200 và cứ thế đến 700 pm.
- *(b)* Bắt đầu với độ cao 0 và 1,000 ở 0 và 100 pm. Đi đến 800 pm với $E = -4{,}0$ eV, rồi làm lại với $E = -3{,}6$ eV.
- *(c)* Năng lượng nào thấp quá, và năng lượng nào cao quá? Hãy đoán mức từ hai độ cao cuối cùng.
- *(d)* Giá trị chính xác là −3,40 eV. Các bước của ta dài gấp đôi bán kính Bohr. Cây bút chì thô này làm việc tệ nhất ở đâu, và bạn sẽ thay đổi điều gì?
:::

::: exercise exr:hat-two-unknown-nuclei {level=3 kind=data}
@lab:hat-the-heavy-line kết thúc bằng một câu hỏi. Bạn có tìm được *cả hai* khối lượng từ ánh sáng không?

- *(a)* Dùng @eq:hat-mass-factor để chứng tỏ rằng $\lambda/\lambda_\infty - 1 = m_\mathrm{e}/m_\mathrm{N}$, trong đó $\lambda_\infty$ là bước sóng với một hạt nhân không chuyển động.
- *(b)* Với $n = 4$, các hằng số tự nhiên cho $\lambda_\infty = 486{,}0091$ nm. Hãy tự tính số này từ $E_\mathrm{h}$ và $hc = 1239{,}84198$ eV nm.
- *(c)* Các vạch đo được ở 486,2691 nm và 486,1358 nm [@kramida2024]. Tìm khối lượng của mỗi hạt nhân, lấy khối lượng electron làm đơn vị.
- *(d)* Các khối lượng cân trong bẫy ion là 1836,15 và 3670,48 [@codata2022]. Mỗi khối lượng của bạn sai bao nhiêu phần trăm? Vì sao hạt nhân nặng hơn lại sai nhiều hơn?
- *(e)* Tính tỉ số của hai khối lượng bạn tìm được. Vì sao nó tốt hơn chính các khối lượng ấy?
:::

::: exercise exr:hat-rings-on-a-screen {level=3 kind=context views=true}
Trong thí nghiệm ở @sec:hat-seen-node, các nguyên tử hydrogen nằm trong một điện trường 808 V/cm, và electron từ các trạng thái ở gần $n = 30$ rơi lên một màn hình [@stodolna2013]. @fig:hat-problem-measured-orbital có bốn hoa văn. Chúng tôi tính chúng từ các hàm của hydrogen, với các số $n_1$ = 0, 1, 2 và 3. Đó không phải là hình chụp từ thí nghiệm.

- *(a)* Đếm các vòng tối, và cho mỗi hoa văn số $n_1$ của nó.
- *(b)* Trong một điện trường, người ta xếp các mức theo $n_1$, $n_2$ và $m_\ell$, với $n_1 + n_2 + |m_\ell| + 1 = n$. Tìm $n_2$ của bốn hoa văn, với $m_\ell = 0$ và $n = 30$.
- *(c)* Với $n = 3$, hãy chứng tỏ rằng cách xếp này cũng cho chín trạng thái.
- *(d)* So điện trường ấy với lực hút của proton ở khoảng cách $30^2a_0$, tính bằng V/cm.
- *(e)* Ở phía mà điện trường kéo, thế năng là $-1{,}440/r - Fr$, tính bằng eV và nm. Nó có một cái đèo ở độ cao $-2\sqrt{1{,}440\,F}$. Một electron có $n = 30$ có ra qua đèo được không?
- *(f)* Vẽ ba thứ cạnh nhau cho $n_1 = 2$: các vòng trên màn hình, sóng từ giữa màn hình ra ngoài, và thế năng của câu (e) với mức của electron.
:::

::: figure fig:hat-problem-measured-orbital {fig=q1-05-problem-measured-orbital width=1}
Cho @exr:hat-rings-on-a-screen. Bốn hoa văn trên một màn hình, tính ra. Sáng nghĩa là nhiều electron.
:::
