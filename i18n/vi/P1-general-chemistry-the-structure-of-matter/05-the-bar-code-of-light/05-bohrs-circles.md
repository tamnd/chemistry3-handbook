---
title: Những vòng tròn của Bohr
source: content/P1-general-chemistry-the-structure-of-matter/05-the-bar-code-of-light/05-bohrs-circles.md
source_hash: 6ab594d0
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã có cái thang của hydrogen, đo tới năm chữ số. Trong đó không có gì nói *vì sao*. Vì sao electron có những năng lượng này mà không có năng lượng nào khác? Con số 13,598 eV từ đâu ra? Năm 1913 Niels Bohr thử vẽ một nguyên tử có cái thang như thế. Biểu tượng quen thuộc của nguyên tử, một dấu chấm có các vòng bao quanh, lớn lên từ hình vẽ của ông. Hình vẽ ấy sai, và bạn nên biết chính xác nó sai ở đâu.

## Một bức tranh có lỗ thủng {#sec:lin-a-picture-with-a-hole}

Chương 4 để lại cho ta một hạt nhân nặng với các electron nhẹ ở xung quanh. Điện tích trái dấu hút nhau. Vậy ý nghĩ đầu tiên là một mặt trời nhỏ có các hành tinh: electron chạy quanh hạt nhân, và lực hút giữ nó trên vòng tròn.

Bức tranh này có một lỗ thủng. Một điện tích chạy vòng tròn đáng lẽ phải phát ánh sáng không ngừng, như các điện tích trong ăng-ten của đài phát thanh phát ra sóng. Ánh sáng mang năng lượng đi. Vậy vòng tròn phải co lại, và cuối cùng electron rơi vào hạt nhân [@bohr1922, p. 12]. Trên đường rơi, nó sẽ cho đủ mọi màu chứ không cho vạch nào (@fig:lin-falling-electron). Theo lập luận này thì không nguyên tử nào tồn tại được, thế mà bạn lại được làm bằng nguyên tử.

::: figure fig:lin-falling-electron {fig=p1-05-falling-electron width=1}
Một mặt trời nhỏ với một hành tinh, và ánh sáng của nó. Đường đi ở bên trái được vẽ ít vòng để bạn nhìn rõ. Dải ở trên bên phải là thứ mà đường đi này sẽ cho, còn dải bên dưới là thứ mà một ngọn đèn cho thật.
:::

Bohr không vá lỗ thủng. Ông cắm một tấm biển: chỗ này cấm.

::: model mod:lin-bohr (Nguyên tử một electron của Bohr) {lean="none: một mô hình với các giả thiết, không phải một mệnh đề để chứng minh"}
1. Electron chạy trên một vòng tròn quanh hạt nhân, được giữ bằng lực hút giữa các điện tích.
2. Chỉ một số vòng tròn là được phép. Trong hydrogen, bán kính của chúng là $n^2 a_0$, với $n = 1, 2, 3, \ldots$ và $a_0 = \qty{52.9}{pm}$.
3. Trên một vòng tròn được phép, electron không phát ánh sáng. Một photon chỉ phát ra khi electron nhảy từ một vòng tròn sang vòng tròn nhỏ hơn.

Hai điện tích trái dấu $e$ cách nhau một khoảng $r$ có năng lượng $-(\qty{1.440}{eV.nm})/r$. Chuyển động trên vòng tròn trả lại một nửa. Vậy trên vòng tròn thứ $n$
$$ E_n = -\frac{\qty{1.440}{eV.nm}}{2\,n^2 a_0} = -\frac{\qty{1.440}{eV.nm}}{2 \times \qty{0.0529}{nm}} \cdot \frac{1}{n^2} = -\frac{\qty{13.6}{eV}}{n^2}. $$ {#eq:lin-bohr}
:::

Cái thang hiện ra, với đúng con số đứng trước. @fig:lin-bohr-model vẽ các vòng tròn và cho biết năng lượng ứng với mỗi vòng.

::: figure fig:lin-bohr-model {fig=p1-05-bohr-model width=1}
Ba vòng tròn đầu tiên của Bohr, vẽ đúng tỉ lệ. Không nguyên tử nào trông giống hình bên trái.
:::

Bạn có thể nói rằng $a_0$ đã được chọn sao cho khớp. Không phải. Bohr tính nó từ điện tích của electron, khối lượng của electron và hằng số Planck. Cả ba đã được đo trên những thứ khác, trên giọt dầu, trên các tia trong ống và trên vật nóng, chưa bao giờ trên các vạch của hydrogen. Với các chữ số ngày nay, ba con số ấy cho 13,606 eV. Hạt nhân không nặng vô cùng nên cũng chuyển động một chút, và khi sửa điều này thì kết quả là 13,598 eV. Giá trị đo được là 13,5984 eV [@sansonetti2005].

Đó là một thành công lớn, và nó kèm theo món quà thứ hai. Vòng tròn nhỏ nhất có đường kính 0,106 nm. Đó là cỡ của một nguyên tử, mà không ai đưa kích thước ấy vào từ trước.

## Một electron và hai proton {#sec:lin-one-electron-two-protons}

Một mô hình phải nói được điều gì mới. Mô hình của Bohr nói được chuyện gì xảy ra khi hạt nhân có điện tích lớn hơn. Hãy lấy helium, có $Z = 2$ proton, và bỏ đi một trong hai electron. Còn lại ion $\ce{He+}$, và nó có một electron như hydrogen.

Bây giờ hạt nhân kéo mạnh gấp đôi. Vòng tròn nhỏ đi một nửa. Điện tích gấp đôi ở khoảng cách bằng một nửa cho năng lượng gấp *bốn*. Với số đơn vị điện tích hạt nhân $Z$, hệ số là $Z^2$:
$$ E_n = -\qty{13.6}{eV} \times \frac{Z^2}{n^2} \qquad \text{khi có một electron.} $$ {#eq:lin-one-electron}

@fig:lin-hydrogen-and-ion vẽ hai cái thang. Muốn giải phóng electron của $\ce{He+}$ thì phải tốn $4 \times 13{,}6 = 54{,}4$ eV. Các bảng của NIST ghi 54,418 eV [@sansonetti2005]. Đây có phải là một phép thử cho mô hình không? Không, vì con số này không phải là số đo. NIST tính nó từ lí thuyết đầy đủ cho một electron, lí thuyết ấy tính cả những hiệu ứng nhỏ mà Bohr bỏ qua, và cơ sở dữ liệu của NIST đánh dấu những giá trị như thế [@kramida2024]. Phép thử là một vạch mà có người đã nhìn thấy. Ví dụ dưới đây có một vạch.

::: figure fig:lin-hydrogen-and-ion {fig=p1-05-hydrogen-and-ion width=0.85}
Cái thang của $\ce{H}$ và của $\ce{He+}$ trên cùng một thang đo. Bậc thứ hai của ion cao bằng bậc thứ nhất của hydrogen. Bậc nào của ion cao bằng bậc thứ hai của hydrogen?
:::

::: example ex:lin-helium-ion (Một vạch lam của ion helium)
Electron của $\ce{He+}$ nhảy từ mức 4 xuống mức 3. Năng lượng là
$$ \qty{54.418}{eV} \times \left(\frac{1}{9} - \frac{1}{16}\right) = \qty{2.6453}{eV}, $$
và bước sóng là 1239,84/2,6453 = 468,7 nm trong chân không, tức 468,6 nm trong không khí. Đó là màu lam. Trong hydrogen, cũng bước nhảy ấy, từ 4 xuống 3, nằm trong vùng hồng ngoại ở 1876 nm, dài gấp bốn lần. Bảng số ghi một vạch mạnh của $\ce{He+}$ ở 468,57 nm trong không khí.
:::

Những vạch như thế từng gây rắc rối. Một số ngôi sao cho một dãy vạch giống dãy của Balmer đến mức Rydberg gán chúng cho hydrogen. Nhưng không ai làm ra được chúng trong hydrogen tinh khiết. Chúng chỉ hiện ra khi một dòng điện mạnh đi qua hydrogen có lẫn helium. Khi đặt $Z = 2$ vào công thức của Bohr, chủ nhân của chúng lộ diện: đó là ion của helium [@bohr1922, p. 20].

@fig:lin-two-rows đặt hai dãy cạnh nhau. Cứ hai vạch của ion thì có một vạch đứng gần như trùng với một vạch của hydrogen, và giữa hai vạch như thế ion còn thêm một vạch nữa. Vì sao lại như vậy, và vì sao chỉ *gần như*? Bạn có thể tự tìm ra cả hai lí do trong @exr:lin-ion-beside-hydrogen.

::: figure fig:lin-two-rows {fig=p1-05-two-rows width=1}
Một dãy vạch của $\ce{He+}$, tính bằng công thức, đặt trên bốn vạch của hydrogen. Đường nét đứt nối hai vạch cách nhau chưa đến 0,3 nm.
:::

## Hai electron là quá nhiều {#sec:lin-two-electrons-are-too-many}

Bây giờ hãy trả lại electron thứ hai. Nguyên tử helium có hai electron, và chúng đẩy nhau. Bạn vẫn vẽ được một vòng tròn với mỗi electron ở một bên hạt nhân. Nếu tính năng lượng ra, thì giải phóng một electron phải tốn 28,9 eV. Giá trị đo được là 24,59 eV [@sansonetti2005]. @fig:lin-bohr-fails-helium đặt ba trường hợp cạnh nhau.

::: figure fig:lin-bohr-fails-helium {fig=p1-05-bohr-fails-helium width=0.85}
Đúng hai lần, rồi sai 18 phần trăm. Điều duy nhất thay đổi là số electron.
:::

Với hydrogen, mô hình đúng đến một phần vạn. Với ngay nguyên tử tiếp theo trong bảng, nó sai 18 phần trăm, và chọn vòng tròn khéo đến đâu cũng không sửa được. Mà phần lớn hoá học là chuyện của những nguyên tử nhiều electron, nên hoá học không thể đứng trên những vòng tròn này.

Rắc rối còn sâu hơn một con số sai. Electron trong nguyên tử không có đường đi. Câu hỏi lúc này nó ở đâu và lát nữa nó sẽ ở đâu không có câu trả lời, và Chương 6 có thí nghiệm cho thấy điều đó. Vì vậy từ "quỹ đạo", hiểu là một đường chạy, cũng ra đi cùng với các vòng tròn.

Còn lại những gì? Hãy trở về với những gì đã đo được. Các *mức* ở lại, vì chúng suy ra từ các vạch chứ không từ các vòng tròn. Bước nhảy từ mức này sang mức kia ở lại, và photon mang phần chênh lệch đi cũng ở lại. Chúng đã có mặt trong @sec:from-lines-to-levels, trước khi ta vẽ một vòng tròn nào.

Làm sao một bức tranh sai lại cho những con số đúng? Với một electron, lí thuyết thay thế nó cho đúng công thức ấy của năng lượng, mà trong đó không có vòng tròn nào. Bohr có một phần đúng, là các mức, nằm bên trong một phần sai. Hãy nhớ điều này khi một mô hình khớp với số liệu. Con số đúng ủng hộ bức tranh đứng sau nó, nhưng không biến bức tranh ấy thành sự thật.

::: check chk:bohrs-circles
1. $\ce{Li^{2+}}$ có ba proton và một electron. Cần bao nhiêu năng lượng để giải phóng electron ấy?
2. Tính bước sóng của bước nhảy từ 2 xuống 1 trong $\ce{He+}$. Nó nằm trong vùng nào của quang phổ?
3. Vòng tròn thứ tư của Bohr trong hydrogen có bán kính bao nhiêu?
4. Trong những thứ sau, thứ nào đã được đo, thứ nào chỉ thuộc về bức tranh: 13,598 eV, 212 pm của vòng tròn thứ hai, 121,57 nm của một vạch Lyman?
5. Một người bạn tính các vạch của nguyên tử helium trung hoà bằng cách đặt $Z = 2$ vào @eq:lin-one-electron. Bạn nói gì với bạn ấy?
:::
