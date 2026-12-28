---
title: Lò xo và khối lượng
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/02-springs-and-masses.md
source_hash: 3913686f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn phải biết gì về một phân tử để báo trước các điệu múa của nó? Mỗi lò xo cứng đến đâu, và mỗi nguyên tử nặng bao nhiêu. Không cần gì khác. Trong mục này, mỗi thứ ấy có một cái bảng, và các điệu múa hiện ra.

## Liên kết này kéo liên kết kia {#sec:nmd-coupling}

Hãy lấy hai quả cầu bằng nhau. Mỗi quả treo trên lò xo riêng, và một lò xo yếu nối hai quả với nhau. Có người kéo quả bên trái rồi thả ra. Lúc đầu chỉ quả bên trái đung đưa. Nhưng mỗi lượt đung đưa nó lại kéo lò xo yếu, và quả bên phải bắt đầu chuyển động. Sau một lúc, quả bên trái đứng yên, còn quả bên phải có hết năng lượng. Rồi tất cả quay trở lại (@fig:nmd-two-masses).

::: figure fig:nmd-two-masses {fig=p5-06-two-hanging-masses width=1}
Hai quả cầu bằng nhau với một lò xo yếu ở giữa. Năng lượng đi từ quả này sang quả kia rồi trở lại. Các đường cong được tính cho một sự ghép yếu hơn nhiều so với sự ghép trong nước.
:::

::: definition def:nmd-coupling (Sự ghép dao động) {lean="none: một định nghĩa"}
Hai chuyển động có **sự ghép dao động** khi độ dịch chuyển của chuyển động này làm thay đổi lực tác dụng lên chuyển động kia.
:::

Trong phân tử có hai cách để ghép với nhau. Cách thứ nhất không cần thêm lò xo nào. Hai liên kết O-H của nước có chung nguyên tử oxygen. Khi liên kết trái dài ra, oxygen dịch sang trái một chút, và điều này làm liên kết phải cũng thay đổi. Cách thứ hai đi qua các electron. Khi một liên kết dãn ra, các electron tự xếp lại, và liên kết kia mạnh lên hay yếu đi một chút.

Trong nước, năng lượng đổi chỗ nhanh đến đâu? Hai điệu múa kéo dãn cách nhau 99 cm⁻¹. Một liên kết vừa bị kéo là tổng của hai điệu múa này. Sau thời gian $1/(2c\,\Delta\tilde\nu)$, một điệu múa đi trước điệu kia nửa lượt đung đưa, và tổng của chúng nằm ở liên kết còn lại:
$$ t = \frac{1}{2 \cdot (\qty{2.998}{} \times 10^{10}\ \text{cm/s}) \cdot \qty{99.14}{}\ \text{cm}^{-1}} = \qty{1.68}{} \times 10^{-13}\ \text{s} = 168\ \text{fs}. $$
Một lượt đung đưa mất 9 fs. Vậy liên kết trái trao năng lượng của nó cho liên kết phải trong vòng 19 lượt.

## Hai cái bảng {#sec:nmd-tables}

Hãy nhìn ba nguyên tử xếp thành một hàng, như trong carbon dioxide, và chỉ cho chúng chuyển động dọc theo hàng. Nguyên tử 1 dịch đi $u_1$, nguyên tử 2 dịch đi $u_2$, nguyên tử 3 dịch đi $u_3$. Lực lên mỗi nguyên tử lớn bao nhiêu?

Nếu cả phân tử dịch đi như nhau, không gì dãn ra, và không có lực nào. Nếu chỉ nguyên tử 1 đi ra ngoài một đơn vị, liên kết của nó kéo nó về, và cũng liên kết ấy kéo nguyên tử 2 đi theo. Vậy mỗi độ dịch chuyển gây ra một lực lên từng nguyên tử. Với ba nguyên tử, đó là chín con số. Ta viết chúng vào *bảng lò xo* $\mathbf F$. Hàng nói nguyên tử nào chịu lực, còn cột nói nguyên tử nào đã dịch chuyển.

*Bảng khối lượng* $\mathbf M$ thì đơn giản. Nó có các khối lượng trên đường chéo, và mọi chỗ khác đều là số 0 (@fig:nmd-tables).

::: figure fig:nmd-tables {fig=p5-06-springs-table-masses-table width=1}
Hai cái bảng cho carbon dioxide dọc theo hàng của nó. $k$ là lò xo của một liên kết, còn $k_{12}$ nói liên kết này cảm thấy liên kết kia đến đâu. Mỗi hàng của bảng bên trái có tổng bằng 0.
:::

Bây giờ hãy hỏi về một điệu múa. Trong một điệu múa, mọi nguyên tử đung đưa với cùng một $\omega$. Vậy lực lên nguyên tử $i$ phải là $-\omega^2 m_i u_i$. Đó là định luật Newton cho một vật đang đung đưa. Bảng lò xo nói lực *là* bao nhiêu, còn bảng khối lượng nói lực *phải là* bao nhiêu. Hai bên chỉ khớp nhau với những chuyển động đặc biệt.

::: law law:nmd-secular (Lò xo đối với khối lượng) {evidence=lab:nmd-foretell-light-water lean="none: định luật Newton cho các độ dịch chuyển nhỏ; phần đại số nằm trong F1"}
Các điệu múa $\mathbf u$ của một phân tử và tần số $\omega$ của chúng là nghiệm của
$$ \mathbf F\,\mathbf u = \omega^2\,\mathbf M\,\mathbf u, \qquad \text{nên}\qquad \det(\mathbf F - \omega^2\mathbf M) = 0. $$ {#eq:nmd-secular}
$\mathbf F$ là bảng lò xo và $\mathbf M$ là bảng khối lượng.

*Giới hạn:* các độ dịch chuyển nhỏ, nên mỗi lò xo kéo tỉ lệ với độ dãn của nó.

*Bằng chứng:* ba lò xo lấy từ ba vạch báo trước sáu vạch khác trong vòng 1,4 phần trăm (@lab:nmd-foretell-light-water).
:::

Nói bằng lời: hãy tìm những chuyển động mà trong đó các lò xo cho mỗi nguyên tử đúng cái lực nó cần để giữ một nhịp chung. Có bao nhiêu cột thì có bấy nhiêu nghiệm. Vài nghiệm có $\omega = 0$. Ở các nghiệm này, phân tử chỉ đi chỗ khác hoặc quay, và không lò xo nào dãn ra.

Trong F1, trước tiên bạn chia cho căn của các khối lượng. Khi ấy chỉ còn một ma trận, và các trị riêng của nó là $\omega^2$ (@der:eig-co2). Hai cách là một. Ở đây ta giữ hai bảng, vì ở mục sau ta thay một bảng và để nguyên bảng kia.

Để có số sóng tính bằng cm⁻¹ từ lò xo tính bằng N/m và khối lượng tính bằng u, hãy dùng một con số cho mọi phân tử:
$$ \tilde\nu = \qty{130.28}{}\ \text{cm}^{-1} \cdot \sqrt{\lambda}, \qquad \lambda = \omega^2 \ \text{tính bằng (N/m)/u}. $$ {#eq:nmd-units}

## Để máy tính làm bước cuối {#sec:nmd-computer}

Với ba nguyên tử trên một hàng, bạn giải được phương trình bằng tay. Với nước thì mất một trang, và với phân tử có mười nguyên tử thì không ai làm. Máy tính cần sáu dòng:

```python
import numpy as np
F = np.array([[1551, -1418, -133], [-1418, 2836, -1418], [-133, -1418, 1551]])
M = np.diag([15.995, 12.000, 15.995])
squares = np.linalg.eigvals(np.linalg.inv(M) @ F)
print(130.279 * np.sqrt(np.sort(abs(squares))))
```

Nó in ra 0.0, 1336.8 và 2348.6. Số đầu là phân tử đi chỗ khác. Số thứ hai và số thứ ba là hai điệu múa kéo dãn của carbon dioxide. Các con số trong bảng từ đâu ra? Từ ví dụ tiếp theo.

::: example ex:nmd-carbon-dioxide (Một lò xo thì không đủ)
Carbon dioxide có hai liên kết bằng nhau. Cùng nhịp thì chúng cho 1337 cm⁻¹, ngược nhau thì cho 2349 cm⁻¹ [@nistco2vib2026]. (Số thứ nhất là điểm giữa của một cặp vạch. Vì sao lại là một cặp, bạn sẽ thấy ở @sec:nmd-fermi.) *Một* lò xo cho mỗi liên kết có giải thích được cả hai con số không?

Trước hết là ước đoán. Trong điệu múa nào thì nguyên tử carbon chuyển động, và điều này làm gì với tần số?

Phép tính. Ta biết hai điệu múa nhờ hình dạng của chúng.
$$ \text{cùng nhịp:}\ \ \lambda = \frac{k + k_{12}}{m_\ce{O}}, \qquad \text{ngược nhau:}\ \ \lambda = (k - k_{12})\left(\frac1{m_\ce{O}} + \frac2{m_\ce{C}}\right). $$ {#eq:nmd-co2}
Trước hết hãy đặt $k_{12} = 0$. Khi ấy lò xo biến mất khỏi tỉ số:
$$ \frac{\tilde\nu_\text{ngược nhau}}{\tilde\nu_\text{cùng nhịp}} = \sqrt{1 + \frac{2m_\ce{O}}{m_\ce{C}}} = \sqrt{1 + \frac{2 \cdot \qty{15.995}{}}{\qty{12.000}{}}} = \qty{1.915}{} . $$
Tỉ số đo được là $2349/1337 = 1{,}757$. *Không* lò xo nào sửa được điều này. Mô hình quá đơn giản.

Bây giờ hãy để các liên kết cảm thấy nhau. Vạch thứ nhất cho $k + k_{12} = 1684$ N/m, và vạch thứ hai cho $k - k_{12} = 1419$ N/m. Vậy $k = 1551$ N/m và $k_{12} = 133$ N/m.

*Nhìn lại.* Dấu cộng của $k_{12}$ nói gì? Khi liên kết này dài ra, liên kết kia muốn ngắn lại. Có đúng thế không? Hãy bỏ hẳn một nguyên tử oxygen. Trên giấy, còn lại carbon monoxide. Chất khí này giết người, và không ai nhìn thấy hay ngửi thấy nó, nên nhà nào có đốt thứ gì cũng cần có một máy báo khí [@epaco2026]. Trên trang này, nó chỉ là một độ dài. Liên kết của nó dài 112,8 pm. Trong carbon dioxide, liên kết dài 116,2 pm [@nistgeometry2022]. Dấu ấy đúng.
:::

::: figure fig:nmd-with-and-without {fig=p5-06-co2-with-and-without width=1}
Hai điệu múa kéo dãn của carbon dioxide. Hai hàng trên được tính khi không có sự ghép. Hàng thứ ba có sự ghép, và hàng cuối cùng là số đo.
:::

Đừng quá tự hào về hàng thứ ba. Hai lò xo được làm ra từ hai vạch, nên chúng *phải* cho lại hai vạch ấy. Một mô hình chỉ chứng tỏ giá trị của mình bằng một con số mà nó chưa từng thấy. Mục sau làm điều đó.

## Lò xo giữa cứng hơn thì sao {#sec:nmd-stronger}

Hãy quay lại với hai quả cầu. Trong @fig:nmd-slide, bạn làm lò xo giữa cứng lên. Hai điệu múa đi ra xa nhau. Nhưng chỉ một trong hai dịch chuyển. Khi hai quả cầu đung đưa cùng nhịp, lò xo giữa luôn giữ nguyên độ dài, nên nó không làm gì. Khi chúng đung đưa ngược nhau, lò xo ấy bị kéo rồi bị nén, và điệu múa này nhanh hơn.

::: figure fig:nmd-slide {fig=p5-06-strength-of-the-coupling width=1 interactive=strength-of-the-coupling}
Hai quả cầu bằng nhau trên hai lò xo như nhau. Càng sang phải, lò xo giữa càng cứng. Không có lò xo giữa thì cả hai điệu múa có cùng một tần số. Các đường cong được tính ra. Trong hình động, bạn chọn độ cứng, kéo một quả cầu ra và thấy cả hai.
:::

Đây là lí do nước có hai vạch. Hai liên kết bằng nhau mà xa lạ với nhau thì sẽ có *một* vạch. Khoảng cách giữa hai vạch cho bạn biết chúng cảm thấy nhau đến đâu.

::: figure fig:nmd-check-co2 {fig=p5-06-check-which-dance-is-lower width=1}
Cho phần tự kiểm tra: hai điệu múa của một phân tử. Các mũi tên vẽ dài gấp ba mươi lần.
:::

::: check chk:nmd-springs (Tự kiểm tra)
1. Điệu múa nào trong @fig:nmd-check-co2 nằm thấp hơn, A hay B? Hãy nêu lí do có dùng từ "carbon".
2. Mọi lò xo của một phân tử cứng lên gấp đôi. Các vạch của nó dịch đi theo thừa số nào?
3. Vì sao mỗi hàng của bảng bên trái trong @fig:nmd-tables phải có tổng bằng 0?
4. Một phân tử có hai liên kết bằng nhau nằm xa nhau. Bạn dự đoán có mấy vạch cho dao động kéo dãn của chúng?
:::
