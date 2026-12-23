---
title: Bài tập
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/exercises.md
source_hash: 268552bc
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính, và viết điều bạn đoán ra giấy. Những con số không ghi nguồn là do chúng tôi đặt ra. Lúc nào bạn cũng có thể dùng các số này: 1 cm⁻¹ là 0,01196 kJ/mol; $k_\mathrm{B}T$ ở 25 °C là 207,2 cm⁻¹; và $\hbar/(4\pi c)$ với các đơn vị u, pm và cm⁻¹ là 168 576, nên $R^2 = 168\,576/(m_\mathrm{r}\tilde B)$ cho một phân tử quay.

## Những bước đầu tiên

::: exercise exr:vib-spring-of-oxygen {level=1 kind=computation}
Bước đầu tiên của $\ce{O2}$ là 1556 cm⁻¹, và một nguyên tử oxygen có 15,995 u.

- *(a)* Một lượt dao động mất bao lâu?
- *(b)* Tìm hằng số lực, coi như liên kết là một lò xo hoàn hảo.
- *(c)* Nó gần với hằng số của $\ce{N2}$ hơn hay của $\ce{F2}$ hơn trong @fig:vib-table-of-bonds? Bạn biết gì về liên kết của ba phân tử này?
:::

::: exercise exr:vib-nitrogen-at-rest {level=1 kind=computation}
Các hằng số của $\ce{N2}$ là 2358,6 và 14,3 cm⁻¹ [@huberherzberg2026].

- *(a)* Mức thấp nhất nằm trên đáy thung lũng bao nhiêu, tính bằng cm⁻¹ và bằng kJ/mol?
- *(b)* Cứ mỗi phân tử ở bậc thấp nhất thì có bao nhiêu phân tử ở bậc thứ hai, ở 25 °C và trong một ngọn lửa 3000 K?
:::

::: exercise exr:vib-which-is-which {level=1 kind=computation}
Bốn loại hydrogen chloride có vạch đầu tiên ở 2886, 2884, 2091 và 1739 cm⁻¹. Các phân tử là $\ce{H^{35}Cl}$, $\ce{H^{37}Cl}$, $\ce{D^{35}Cl}$ và $\ce{T^{35}Cl}$. Khối lượng của T là 3,016 u.

- *(a)* Vạch nào thuộc về phân tử nào? Hãy đoán trước.
- *(b)* Thử lại điều bạn đoán bằng các khối lượng rút gọn.
- *(c)* Vì sao đổi nguyên tử chlorine thì vạch dời đi ít đến thế?
:::

::: exercise exr:vib-cloud-between-stars {level=1 kind=data}
Giữa các ngôi sao có những đám mây hydrogen lạnh, với một ít $\ce{CO}$ ở trong. Người ta không nhìn thấy hydrogen ấy, nên các nhà thiên văn lần theo các vạch của $\ce{CO}$ [@wikipediamolecularcloud2026]. Một kính thiên văn đếm được 1,50 phân tử có $J = 1$ cho mỗi phân tử có $J = 0$. Con số này là tự đặt ra.

- *(a)* Vạch đầu tiên của $\ce{CO}$ có tần số 115,27 GHz. Ở nhiệt độ nào thì $k_\mathrm{B}T = h\nu$?
- *(b)* Đám mây lạnh đến mức nào? (@fig:vib-problem-interstellar-co cho phép bạn thử lại.)
- *(c)* Cứ mỗi phân tử có $J = 1$, bạn dự đoán có bao nhiêu phân tử có $J = 2$?
:::

::: figure fig:vib-problem-interstellar-co {fig=q1-04-problem-interstellar-co width=0.95}
Cho @exr:vib-cloud-between-stars. Số phân tử $\ce{CO}$ ở một mức cho mỗi phân tử ở mức ngay dưới, theo nhiệt độ. Số tính ra.
:::

## Hai ý cùng một lúc

::: exercise exr:vib-half-and-half {level=2 kind=derivation}
Ở trạng thái thấp nhất của một lò xo, năng lượng là $\tfrac12\hbar\omega$. Trong đó bao nhiêu là chuyển động, và bao nhiêu nằm trong lò xo?

- *(a)* Hình chuông $\psi_0^2$ có độ trải $\Delta x = b/\sqrt2$. Tính năng lượng trung bình của lò xo.
- *(b)* Tính năng lượng chuyển động trung bình từ @eq:vib-bend-of-bell, không dùng phép trừ.
- *(c)* Trạng thái $v = 1$ có hàm $q\,\mathrm{e}^{-q^2/2}$. Hãy chứng tỏ rằng ở đó trung bình của $q^2$ là $\tfrac32$. Bạn có thể dùng $\int q^4\mathrm{e}^{-q^2}\mathrm{d}q = \tfrac32\int q^2\mathrm{e}^{-q^2}\mathrm{d}q$ trên cả trục số. Điều này nói gì về hai nửa?
:::

::: exercise exr:vib-two-chlorides {level=2 kind=data}
Hai vạch đầu tiên của $\ce{H^{35}Cl}$ quay nằm ở 20,88 và 41,74 cm⁻¹, còn của $\ce{D^{35}Cl}$ ở 10,78 và 21,56. (Tính từ các hằng số đo được [@huberherzberg2026].) Các khối lượng rút gọn là 0,9796 và 1,9044 u.

- *(a)* Tìm độ dài của cả hai liên kết.
- *(b)* Các electron làm ra cùng một thung lũng cho cả hai. Vậy vì sao hai độ dài của bạn không như nhau? Độ dài nào gần điểm thấp nhất của thung lũng hơn, ở 127,46 pm?
- *(c)* Trong các vạch ở trên, bạn thấy $2 \times 20{,}88$ là 41,76 chứ không phải 41,74. Đó là gì?
:::

::: exercise exr:vib-hydrogen-or-deuterium {level=2 kind=context views=true}
Trong bước chậm của một phản ứng, một liên kết C−H bị phá. Vạch của nó nằm ở 2900 cm⁻¹. Trong bình thứ hai, cùng phân tử ấy có D thay cho nguyên tử H này. Ở đỉnh đồi, liên kết lỏng đến mức sự rung của chính nó gần như không đáng kể.

- *(a)* Vẽ ba thứ cạnh nhau: điều một người theo dõi cả hai bình nhìn thấy, hai phân tử trên đường đi của chúng, và đường cong năng lượng với hai mức xuất phát.
- *(b)* Bạn dự đoán vạch của liên kết C−D nằm ở đâu? Chỉ lấy nguyên tử carbon làm bạn cặp, với 12 u.
- *(c)* Ở 25 °C, bình thứ nhất nhanh hơn bao nhiêu lần? Còn ở 227 °C?
- *(d)* Một thí nghiệm cho thấy chỉ nhanh hơn 1,1 lần. Bạn kết luận gì?
:::

::: exercise exr:vib-hill {level=2 kind=derivation}
Tỉ lệ của một mức thì tỉ lệ với $(2J+1)\,\mathrm{e}^{-aJ(J+1)}$, trong đó $a = \hbar^2/(2Ik_\mathrm{B}T)$.

- *(a)* Hãy coi $J$ là một số có giá trị tuỳ ý. Chứng tỏ rằng đỉnh đồi nằm ở $J_\mathrm{max} = \sqrt{1/(2a)} - \tfrac12$.
- *(b)* Đỉnh đồi của $\ce{HCl}$ ở 25 °C nằm ở đâu? Hằng số $\hbar^2/(2I)$ là 10,44 cm⁻¹.
- *(c)* Khi có nhiều mức, tổng của mọi thừa số gần bằng $1/a$. Chứng tỏ rằng độ cao của đỉnh đồi là $\sqrt{2a/\mathrm{e}}$. Nó thay đổi thế nào khi chất khí nóng lên gấp bốn? So với @ex:vib-most-frequent-turn.
:::

::: exercise exr:vib-warm-iodine {level=2 kind=data}
Bảng này có tỉ lệ của các mức của $\ce{I2}$, tính bằng phần trăm, từ các hằng số của nó [@huberherzberg2026]. Số nào cũng được làm tròn, nên một hàng có thể lệch khỏi 100 một phần mười.

| $v$ | 0 | 1 | 2 | 3 | 4 | 5 | mọi mức cao hơn |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 25 °C | 64,2 | 22,9 | 8,2 | 3,0 | 1,1 | 0,4 | 0,2 |
| 727 °C | 26,0 | 19,2 | 14,1 | 10,4 | 7,7 | 5,7 | 16,9 |

- *(a)* Các số trong mỗi hàng giảm gần như theo cùng một thừa số từ ô này sang ô kế tiếp. Tìm hai thừa số ấy, và giải thích thừa số thứ nhất bằng bước 213,3 cm⁻¹.
- *(b)* Giờ bạn đã có hai thừa số. Hãy tìm bước từ mỗi thừa số, coi như bạn chưa biết nó, rồi so hai kết quả.
- *(c)* Ở 727 °C, cứ mỗi phân tử $\ce{HCl}$ ở bậc thấp nhất thì có bao nhiêu phân tử ở bậc thứ hai?
- *(d)* Bước đầu tiên của $\ce{I2}$ là 213,3 cm⁻¹, và số hiệu chỉnh $\tilde\omega_\mathrm{e}x_\mathrm{e}$ của nó là 0,61. Các phân tử ở bậc thứ hai cũng có thể lên tiếp. Bước của chúng nhỏ hơn bao nhiêu? (Hai nguyên tử giống nhau không nhận ánh sáng ở những bước này. Chúng để lộ các bước ấy khi ánh sáng tán xạ, và P5 kể chuyện đó.)
:::

::: exercise exr:vib-glow-of-the-ground {level=2 kind=context views=true}
Mặt đất ấm và phát sáng, bằng ánh sáng hồng ngoại mà bạn không nhìn thấy. Không khí phần lớn là $\ce{N2}$ và $\ce{O2}$, với một ít $\ce{CO2}$. Ánh sáng chỉ làm rung được một phân tử nếu sự rung ấy đưa điện tích qua lại (@fig:vib-problem-greenhouse).

- *(a)* Bước của $\ce{N2}$ là 2330 cm⁻¹ và của $\ce{O2}$ là 1556. Không khí nào trong hai khí này nhận ánh sáng ở đó. Vì sao?
- *(b)* $\ce{CO2}$ là một phân tử thẳng, $\ce{O=C=O}$. Nó có thể rung theo ba cách: hai nguyên tử O cùng đi ra rồi cùng đi vào (1333 cm⁻¹), nguyên tử C đi về phía O này rồi về phía O kia (2349), hoặc phân tử uốn cong (667) [@nistco2vib2026]. Hãy vẽ chúng. Cách nào có thể nhận ánh sáng?
- *(c)* Hai trong số các vạch này mạnh. Vạch nào lấy nhiều ánh sáng của mặt đất hơn? Hãy đọc từ hình.
- *(d)* Một người bạn nói: "$\ce{CO2}$ chỉ chiếm 0,04 phần trăm không khí, nên nó không thể quan trọng." Câu này thiếu điều gì?
- *(e)* Vẽ ba thứ cạnh nhau: một cánh đồng ấm vào ban đêm, như một máy ảnh hồng ngoại nhìn thấy nó qua một lớp $\ce{CO2}$; phân tử đang uốn; và bước của nó trên một cái thang.
:::

::: figure fig:vib-problem-greenhouse {fig=q1-04-problem-greenhouse width=0.95}
Cho @exr:vib-glow-of-the-ground. Ánh sáng của một bề mặt ở 15 °C theo số sóng, tính từ công thức Planck, cùng vị trí của ba dao động của $\ce{CO2}$ [@nistco2vib2026].
:::

## Cho một buổi tối dài

::: exercise exr:vib-end-of-the-ladder {level=3 kind=computation}
Liên kết của $\ce{I2}$ mạnh đến đâu? Chỉ lấy hai hằng số từ đáy thung lũng của nó, 214,50 và 0,6147 cm⁻¹ [@huberherzberg2026].

- *(a)* Ở số $v + 1$ nào thì một bước bằng không?
- *(b)* Đầu trên của cái thang này cao hơn đáy bao nhiêu, tính bằng cm⁻¹ và bằng kJ/mol?
- *(c)* Theo các nhiệt tạo thành, một nguyên tử iodine ở thể khí có 106,76 kJ/mol và khí $\ce{I2}$ có 62,42 [@cox1989]. Phá liên kết tốn bao nhiêu?
- *(d)* Với $\ce{H2}$, công thức này cho kết quả cao hơn 4 phần trăm. Bây giờ sai số lớn bao nhiêu? Nêu lí do, và nói phép đo nào sẽ giúp được.
:::

::: exercise exr:vib-spring-with-a-pencil {level=3 kind=computation}
Tìm mức thấp nhất của một lò xo như bạn đã làm ở Chương 2, từng bước một bằng bút chì. Dùng @eq:vib-plain, $\psi'' = (q^2 - 2\epsilon)\psi$, và những bước 0,5 theo $q$.

- *(a)* Viết ra quy tắc cho một bước. Bước đầu tiên có gì đặc biệt?
- *(b)* Đi từ $q = 0$ đến $q = 3$ với $\epsilon = 0{,}4$ và với $\epsilon = 0{,}6$. Hai đường cong cho bạn biết gì?
- *(c)* Làm lại với $\epsilon = 0{,}5$, và so các độ cao của bạn với $\mathrm{e}^{-q^2/2}$.
- *(d)* Cuối cùng, đường cong của câu (c) đi xuống dưới trục một chút. Vậy mức 0,5 có sai không?
:::

::: exercise exr:vib-heavy-stays-behind {level=3 kind=estimation}
Một chất rắn lạnh có những lỗ nhỏ, và trong mỗi lỗ có thể có một phân tử hydrogen. Nó được giữ ở đó như bằng ba lò xo, mỗi chiều của không gian một cái. Bước của cả phân tử $\ce{H2}$ là 100 cm⁻¹ theo mỗi chiều. Mọi con số này là tự đặt ra.

- *(a)* Bước của một phân tử $\ce{D2}$ trong cùng cái lỗ ấy là bao nhiêu?
- *(b)* Ở trạng thái thấp nhất, lấy $\ce{D2}$ ra khỏi lỗ tốn hơn lấy $\ce{H2}$ ra bao nhiêu năng lượng?
- *(c)* Cộng $\mathrm{e}^{-E_v/(k_\mathrm{B}T)}$ trên mọi bậc của một lò xo. Chứng tỏ rằng tổng là $Z = 1/(2\sinh\tfrac s2)$ với $s = \hbar\omega/(k_\mathrm{B}T)$.
- *(d)* Một chất khí có $\ce{H2}$ và $\ce{D2}$ bằng nhau nằm trên chất rắn, và chỉ ít lỗ có phân tử. Khi ấy, trong các lỗ có $r = (Z_{\ce{D2}}/Z_{\ce{H2}})^3/2^{3/2}$ phân tử $\ce{D2}$ cho mỗi phân tử $\ce{H2}$. Thừa số cuối thuộc về chất khí: ở đó phân tử nặng cũng có nhiều trạng thái hơn (P3). Tính $r$ ở 25 °C, 77 K, 40 K và 20 K.
- *(e)* Vì sao trong căn phòng ấm $r$ gần bằng một đến thế? Và ở 5 K, điều gì sẽ cản bạn?
:::

::: exercise exr:vib-missing-lines {level=3 kind=data}
Có người đo các vạch của một chất khí có phân tử quay, qua một lớp không khí ẩm. Nước trong không khí che mất phần lớn các vạch. Còn lại bốn vạch: 62,6; 124,8; 145,4 và 206,7 cm⁻¹.

- *(a)* Tìm bước. Giữa chúng thiếu bao nhiêu vạch?
- *(b)* Mỗi vạch thuộc về $J$ nào?
- *(c)* Chất khí có H và $\ce{^{35}Cl}$. Liên kết dài bao nhiêu?
- *(d)* Chia mỗi vạch cho $J + 1$ của nó. Tìm một giá trị tốt hơn cho hằng số, và ước tính $D$.
- *(e)* Bạn sẽ tìm vạch kế tiếp ở đâu?
:::

::: exercise exr:vib-spring-of-a-hydrogen-bond {level=3 kind=estimation}
Một liên kết hydrogen giữa hai phân tử nước đáng giá chừng 20 kJ/mol. Khi hai phân tử xa nhau thêm chừng 50 pm thì liên kết gần như không còn. Cả hai con số đều thô.

- *(a)* Dựng một parabol từ hai con số này và ước tính hằng số lực. So với $\ce{HCl}$ thì thế nào?
- *(b)* Coi mỗi phân tử nước là một quả cầu 18 u. Bước đầu tiên nằm ở đâu, tính bằng cm⁻¹?
- *(c)* Độ trải của liên kết này ở 0 K lớn bao nhiêu?
- *(d)* Ở 25 °C, cứ mỗi liên kết ở bậc thấp nhất thì có bao nhiêu liên kết ở bậc thứ hai?
- *(e)* Trong hai câu, hãy nói đời sống của một liên kết hydrogen trong nước ấm khác với đời sống của liên kết O−H bên cạnh nó thế nào.
:::
