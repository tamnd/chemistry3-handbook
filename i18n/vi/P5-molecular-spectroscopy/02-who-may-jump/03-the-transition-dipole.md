---
title: Moment lưỡng cực chuyển mức
source: content/P5-molecular-spectroscopy/02-who-may-jump/03-the-transition-dipole.md
source_hash: 2dd745e8
translator: agent:vi-2026-12
reviewed_by: ""
---

Đám mây sóng sánh xa đến đâu? Đó là câu hỏi của mục này, và câu trả lời là một con số cho mỗi cặp trạng thái. Từ con số ấy suy ra một vạch mạnh đến đâu và một phân tử bị kích thích sống được bao lâu.

## Ba hàm và một diện tích {#sec:jmp-three-functions}

Hãy lấy mật độ của trạng thái trộn và hỏi vị trí trung bình. Hai phần đứng yên cho ta điểm giữa. Phần đung đưa cho
$$ \langle x\rangle = \frac L2 + x_{21}\cos\frac{2\pi(E_2-E_1)t}{h}, \qquad x_{21} = \int \psi_2\,x\,\psi_1\,\mathrm{d}x. $$ {#eq:jmp-mean-place}
Tích phân có ba thừa số: trạng thái mà electron rời đi, vị trí, và trạng thái mà nó đi đến. Ở mỗi vị trí, bạn nhân ba con số, rồi cộng lại trên mọi vị trí. Kết quả là một độ dài. Nó nói vị trí trung bình đi ra xa điểm giữa bao nhiêu về mỗi bên (@fig:jmp-three).

::: figure fig:jmp-three {fig=p5-02-three-functions-one-product width=1}
Từ trên xuống dưới: trạng thái 1, vị trí tính từ điểm giữa, trạng thái 2, và tích của ba cái. Diện tích của tích, kể cả dấu, là con số mà ta cần.
:::

Nhân với điện tích thì nó là một moment lưỡng cực. Với một phân tử có nhiều điện tích, ta cộng trên tất cả.

::: definition def:jmp-transition-dipole (Moment lưỡng cực chuyển mức)
**Moment lưỡng cực chuyển mức** của hai trạng thái $i$ và $f$ là
$$ \boldsymbol\mu_{fi} = \int \psi_f^{*}\,\hat{\boldsymbol\mu}\,\psi_i\,\mathrm{d}\tau, $$ {#eq:jmp-transition-dipole}
trong đó $\hat{\boldsymbol\mu}$ là tổng của từng điện tích nhân với vị trí của nó. Đại lượng này có độ lớn, tính bằng debye, và có hướng.
:::

Đừng lẫn nó với moment lưỡng cực của một trạng thái. Đặt cùng một trạng thái ở hai bên, $\boldsymbol\mu_{ii}$ là moment lưỡng cực thông thường, đứng yên. Moment lưỡng cực chuyển mức thuộc về *hai* trạng thái, và nó là lưỡng cực của sự đung đưa giữa chúng. Một trạng thái có thể không có moment lưỡng cực nào, mà con đường đi ra khỏi nó vẫn có thể có một moment lớn.

Chọn mốc 0 ở đâu có quan trọng không? Hãy tính vị trí từ bức tường hay từ điểm giữa: $x$ thay đổi một con số cố định $c$. Tích phân thay đổi $c\int\psi_2\psi_1\,\mathrm{d}x$, và diện tích này bằng 0, vì hai trạng thái khác nhau thì vuông góc với nhau (@eq:ope-orthogonal). Vậy câu trả lời giữ nguyên.

## Các con số của cái hộp {#sec:jmp-box-numbers}

::: example ex:jmp-box-one-to-two (Ba bước nhảy trong một cái hộp)
Với cái hộp, ta tính được mọi diện tích này. Với $\psi_j = \sqrt{2/L}\,\sin(j\pi x/L)$, kết quả là
$$ x_{kj} = -\frac{8jk\,L}{\pi^2(j^2-k^2)^2} \quad\text{nếu } j + k \text{ lẻ, và } 0 \text{ nếu tổng ấy chẵn.} $$ {#eq:jmp-box-area}

*Từ 1 lên 2.* $8 \cdot 1 \cdot 2/(\pi^2 \cdot 3^2) = 16/(9\pi^2) = 0{,}180$. Đám mây đi ra mỗi bên 0,180 chiều dài của cái hộp.

*Từ 1 lên 3.* Tổng $1 + 3$ là số chẵn, nên diện tích bằng 0.

*Từ 1 lên 4.* $8 \cdot 1 \cdot 4/(\pi^2 \cdot 15^2) = 0{,}0144$. Con số này không bằng 0, nhưng nhỏ hơn 12,5 lần so với từ 1 lên 2. Chúng ta sẽ thấy rằng phải tính theo bình phương. Vậy với ánh sáng mạnh như nhau, vạch này yếu hơn $12{,}5^2 = 156$ lần.

*Nhìn lại.* Câu trả lời cho câu hỏi ở đầu chương là "không" và "có, nhưng yếu". Dấu trừ ở đây không có ý nghĩa gì, vì ta có quyền lật cả một hàm.
:::

@fig:jmp-areas cho thấy vì sao. Trong tích của bước 1 lên 2, hai diện tích ở hai bên điểm giữa có *cùng* dấu, nên chúng cộng vào nhau. Trong tích của bước 1 lên 3, chúng trái dấu và bằng nhau.

::: figure fig:jmp-areas {fig=p5-02-area-of-the-product width=1}
Tích của trạng thái dưới, vị trí và trạng thái trên, cho bước 1 lên 2 và bước 1 lên 3. Vị trí tính từ điểm giữa. Phần tô màu: các diện tích mang dấu cộng và dấu trừ.
:::

::: example ex:jmp-dye-in-debye (Phẩm màu như một cái hộp)
Các electron trong mạch của một phẩm màu cư xử gần giống các electron trong một cái hộp (@sec:box-chain). Cho cái hộp dài 1 nm, với các trạng thái 1, 2 và 3 đã đầy. Bước nhảy đầu tiên đi từ 3 lên 4. @eq:jmp-box-area cho
$$ \frac{8 \cdot 3 \cdot 4}{\pi^2 \cdot 7^2} \times \qty{1}{nm} = \qty{0.1985}{nm}. $$
Một điện tích nguyên tố dời đi 1 nm tạo ra moment lưỡng cực 48,03 D. Vậy moment lưỡng cực chuyển mức là $0{,}1985 \cdot 48{,}03 = 9{,}53$ D.

*Nhìn lại.* Con số này gấp năm lần moment lưỡng cực của nước. Nó không thuộc về trạng thái nào. Nó là độ lớn của sự đung đưa.
:::

## Mũi tên có hướng {#sec:jmp-direction}

Cái hộp chỉ có một hướng. Phân tử có ba hướng, và moment lưỡng cực chuyển mức là một mũi tên ở trong phân tử. Ở một phẩm màu dài, mũi tên nằm dọc theo mạch. Ánh sáng có trường hướng dọc theo mũi tên thì bám được trọn vẹn. Ánh sáng có trường nằm ngang mũi tên thì không tìm thấy gì. Ở giữa hai trường hợp ấy, chỉ cái bóng của mũi tên là đáng kể, tức là $\mu\cos\theta$ (@fig:jmp-arrow).

::: figure fig:jmp-arrow {fig=p5-02-arrow-of-the-dipole width=1}
Cùng một phân tử phẳng, vẽ ba lần, với mũi tên của moment lưỡng cực chuyển mức và hướng của trường. Con số là phần còn lại của độ mạnh trọn vẹn, $\cos^2\theta$.
:::

Trong chất khí hay chất lỏng, các phân tử nằm theo mọi hướng. Trung bình của $\cos^2\theta$ trên mọi hướng là $\tfrac13$, vì bình phương của ba cái bóng dọc theo $x$, $y$ và $z$ cộng lại thành trọn bình phương, và không hướng nào đặc biệt. Một phần ba này có mặt trong mọi công thức cho chất khí. Trong một tấm màng kéo căng có phẩm màu, hay trong một chiếc lá, các mũi tên có thể nằm có trật tự. Khi ấy màu sắc tuỳ vào cách bạn xoay ánh sáng.

## Tốc độ tỉ lệ với bình phương {#sec:jmp-square}

::: law law:jmp-rate-goes-with-the-square (Tốc độ và bình phương) {evidence=xp:jmp-oh-in-a-trap lean="none: một định luật của tự nhiên, lấy từ lí thuyết về ánh sáng và vật chất trong P16"}
Tốc độ của một bước nhảy nhờ ánh sáng giữa hai trạng thái tỉ lệ với $\lvert\boldsymbol\mu_{fi}\rvert^2$. Điều này đúng cho đường đi lên, cho đường đi xuống khi ánh sáng gọi, và cho đường tự rơi xuống. Nó đúng với ánh sáng yếu: trong khoảng thời gian mà một phân tử còn đung đưa cùng nhịp với ánh sáng, chẳng hạn cho đến khi một phân tử bên cạnh va vào nó, chỉ có ít phân tử nhảy.
:::

Vì sao là bình phương? Vì moment lưỡng cực được tính đến hai lần. Một moment lớn hơn trộn trạng thái trên vào với biên độ lớn hơn, và xác suất là bình phương của biên độ (@law:ope-shares). Với ánh sáng đi ra, bạn đã biết lí do từ sóng: đung đưa mạnh gấp đôi thì trường mạnh gấp đôi, và năng lượng gấp bốn.

::: derivation der:jmp-life (Một trạng thái kích thích sống bao lâu) {lean="none: một công thức của lí thuyết ánh sáng, với một thừa số lấy từ P16"}
Hãy bắt đầu bằng một cái ăng-ten. Một lưỡng cực đung đưa với tần số $\nu$ và lên đến $p$ ở mỗi bên phát ra công suất
$$ P = \frac{(2\pi\nu)^4\,p^2}{12\pi\varepsilon_0c^3}. $$ {#eq:jmp-aerial}
Đây là một định luật của điện học, từ thời chưa có lượng tử. (Physics 3.0 dẫn nó ra.) Một photon có năng lượng $h\nu$. Vậy $P/h\nu$ cho biết mỗi giây có bao nhiêu photon rời đi.

Với một phân tử thì $p$ là bao nhiêu? Sự đung đưa của một trạng thái trộn đều lên đến $\mu_{ul}$. Nhưng một phân tử ở trạng thái trên không phải là trạng thái trộn đều, và định luật cũ không trả lời được. Lí thuyết đầy đủ nói: hãy đặt $p = 2\mu_{ul}$. Chúng ta lấy thừa số này từ P16. Phần còn lại là phép nhân:
$$ A_{ul} = \frac{16\pi^3\nu^3}{3\varepsilon_0hc^3}\,\lvert\mu_{ul}\rvert^2. $$ {#eq:jmp-life}
$A_{ul}$ là xác suất trong mỗi giây để trạng thái trên $u$ rơi xuống trạng thái dưới $l$. Nếu không có đường nào khác đi xuống, thời gian sống trung bình là $\tau = 1/A_{ul}$.
:::

Khi làm việc với các con số, hãy đặt số sóng theo cm⁻¹ và moment lưỡng cực theo debye. Khi ấy
$$ A_{ul} = \qty{3.136e-7}{}\;\mathrm{s^{-1}} \times \left(\frac{\mu_{ul}}{\mathrm D}\right)^2 \left(\frac{\tilde\nu}{\mathrm{cm^{-1}}}\right)^3. $$ {#eq:jmp-handy}

::: example ex:jmp-life-of-a-shake (Thời gian sống của một dao động)
Hydrogen chloride rơi từ mức dao động thứ nhất xuống mức thấp nhất với 2886 cm⁻¹ và 0,072 D. Khi ấy
$$ A = \qty{3.136e-7}{} \cdot \qty{0.072}{}^2 \cdot 2886^3 = \qty{39}{s^{-1}}, $$
và thời gian sống là 26 ms. *Nhìn lại.* Thế có lâu không? Liên kết dao động một lần trong 11,6 fs. Vậy phân tử dao động khoảng hai triệu triệu lần rồi ánh sáng của nó mới đi ra. Trong một chất khí thật, nó va vào phân tử khác từ lâu trước đó, và cho năng lượng đi mà không cần ánh sáng.
:::

::: example ex:jmp-life-of-lyman (Thời gian sống của một electron ở trên cao)
Một nguyên tử hydrogen rơi từ 2p xuống 1s với ánh sáng 121,567 nm, tức là 82 259 cm⁻¹. Tích phân với hai hàm cho 0,745 lần bán kính Bohr, tức là 1,893 D. Vậy
$$ A = \qty{3.136e-7}{} \cdot \qty{1.893}{}^2 \cdot \qty{82259}{}^3 = \qty{6.26e8}{s^{-1}}, $$
và thời gian sống là 1,60 ns.
:::

Các bảng của National Institute of Standards and Technology cho $6{,}265 \times 10^8$ s⁻¹ với bước nhảy này [@kramida2024]. Phép tính của chúng ta khớp với nó đến một phần nghìn. Nhưng con số trong bảng cũng lại là một phép tính. Có thời gian sống nào mà người ta đã theo dõi thật không?

::: experiment xp:jmp-oh-in-a-trap (Một phân tử chờ trong bóng tối)
Năm 2005, một nhóm ở Berlin và Nijmegen hãm chậm OH, một phân tử gồm một nguyên tử oxygen và một nguyên tử hydrogen, cho đến khi nó gần như đứng yên. Họ giữ nó trong một cái bẫy làm bằng điện trường, trong chân không, ở trạng thái dao động thứ nhất. Ở đó không có gì chạm vào các phân tử. Nhóm đếm xem sau những khoảng thời gian khác nhau còn lại bao nhiêu. Thời gian sống của dao động đo được là 59,0 ms, với độ không đảm bảo 2,0 ms. Từ moment lưỡng cực chuyển mức, tính ra từ các đám mây electron, họ đã tính được 57,7 ms, với độ không đảm bảo 1,0 ms [@vandemeerakker2005].
:::

Ở đây, vế phải và vế trái của @eq:jmp-life đến từ hai nơi khác nhau. Chúng gặp nhau.

## Màu sắc tính theo luỹ thừa ba {#sec:jmp-cube}

Giữa dao động và electron, thời gian sống khác nhau 16 triệu lần. Các moment lưỡng cực chỉ giải thích được 700 lần trong số đó. Phần còn lại là do màu sắc. Trong @eq:jmp-life, tần số đứng với luỹ thừa ba.

::: example ex:jmp-nu-cubed (Cùng một moment lưỡng cực ở hai vùng)
Hãy cho một phân tử 1 D cho một bước nhảy quay ở 3,8 cm⁻¹ và 1 D cho một bước nhảy của electron ở 25 000 cm⁻¹. Hai tốc độ khác nhau
$$ \left(\frac{\qty{25000}{}}{\qty{3.8}{}}\right)^3 = \qty{2.8e11}{}. $$
Phân tử quay sẽ chờ 16 giờ, còn electron chờ 0,2 µs.
:::

Vì thế từ "ánh sáng" có những khuôn mặt khác nhau đến vậy. Các phân tử được ánh sáng tử ngoại nâng lên thì sáng lên trong vòng vài nanô giây. Các phân tử quay nhanh hơn những phân tử bên cạnh thì hầu như không bao giờ tự phát sáng. Chúng trút bớt năng lượng khi va vào một thứ gì đó. @fig:jmp-life-map cho thấy các thời gian sống trên toàn bộ dải, và @fig:jmp-four-regions xếp bốn trong số đó vào một bảng.

::: figure fig:jmp-life-map {fig=p5-02-from-dipole-to-life width=1}
Thời gian sống theo số sóng, với các moment lưỡng cực chuyển mức 0,1; 1 và 10 D. Tính bằng công thức của mục này. Cả hai thang đi theo luỹ thừa của mười.
:::

::: figure fig:jmp-four-regions {fig=p5-02-same-dipole-other-colour width=1}
Một moment lưỡng cực 1 D ở bốn vùng ánh sáng. Các năng lượng được cho bằng số sóng.
:::

::: check chk:jmp-which-is-longer
@fig:jmp-check-longer cho thấy hai phân tử, mỗi phân tử có một trạng thái trên và một trạng thái dưới, cùng với độ lớn của moment lưỡng cực chuyển mức.

1. Trạng thái trên của phân tử nào, A hay B, sống lâu hơn?
2. Lâu hơn mấy lần?
3. Bạn sẽ đổi điều gì để hai thời gian sống bằng nhau?
:::

::: figure fig:jmp-check-longer {fig=p5-02-check-which-is-longer width=0.9}
Dành cho câu hỏi. Độ cao của các mức được vẽ đúng tỉ lệ, còn các con số là tự nghĩ ra.
:::

## Từ diện tích đến moment lưỡng cực {#sec:jmp-area}

Với đường đi lên, người ta đo xem ánh sáng mất đi bao nhiêu. Chương 1 đã cho mỗi phân tử một tấm bia hứng ánh sáng, tính bằng cm². Hãy cộng tấm bia trên cả vạch, dọc theo trục tính bằng cm⁻¹, và bạn có *diện tích của vạch*, tính bằng cm² nhân cm⁻¹, tức là cm. Nó là tính chất của phân tử, không phải của cái ống. Với một chất khí mà gần như mọi phân tử ở trạng thái dưới,
$$ \text{diện tích} = \frac{2\pi^2\tilde\nu}{3\varepsilon_0hc}\,\lvert\mu_{ul}\rvert^2 = \qty{4.162e-19}{}\;\mathrm{cm} \times \frac{\tilde\nu}{\mathrm{cm^{-1}}}\left(\frac{\mu_{ul}}{\mathrm D}\right)^2. $$ {#eq:jmp-area}

Đây lại là một phần ba, dành cho các hướng, và đây là bình phương. Công thức là một cây cầu đi được hai chiều. Lí thuyết đến từ bên phải với một moment lưỡng cực và nói một vạch sẽ tối đến đâu. Phép đo đến từ bên trái. Dải dao động của carbon monoxide có diện tích 1,032 × 10⁻¹⁷ cm ở 2143 cm⁻¹ [@exomolco]. Vậy moment lưỡng cực chuyển mức của nó là
$$ \mu = \sqrt{\frac{\qty{1.032e-17}{}}{\qty{4.162e-19}{} \cdot 2143}}\;\mathrm D = \qty{0.108}{}\;\mathrm D. $$
Với hydrogen chloride, chính phép tính ấy cho 0,072 D từ 6,27 × 10⁻¹⁸ cm ở 2886 cm⁻¹ [@exomolhcl]. Vậy bảng đầu tiên của chương này là một bảng của hai moment lưỡng cực chuyển mức, đang cải trang.
