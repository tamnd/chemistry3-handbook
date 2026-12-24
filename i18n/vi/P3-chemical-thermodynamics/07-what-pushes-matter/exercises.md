---
title: Bài tập
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/exercises.md
source_hash: 05a3977a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $RT = \qty{2.479}{kJ/mol}$ ở 25 °C và $\qty{2.579}{kJ/mol}$ ở 37 °C, hằng số Faraday 96485 C/mol, và một cái thước. Trước khi tính, hãy nói bằng lời xem vật chất đi về phía nào. Mọi hỗn hợp ở đây đều là hỗn hợp trên giấy.

## Những bài ngắn {#sec:pot-short-ones}

::: exercise exr:pot-three-rooms {level=1 kind=context}
Ba căn phòng nằm thành một hàng, có một cánh cửa giữa phòng 1 và phòng 2, và một cánh cửa giữa phòng 2 và phòng 3. @fig:pot-problem-three-rooms cho thấy thế hoá học của một chất trong từng phòng lúc đầu. Lúc đầu, chất ấy đi qua mỗi cánh cửa theo chiều nào? Mức chung ở lúc cuối phải nằm giữa hai giá trị nào? Và bạn có nói được $\mu$ trong phòng 1 lúc cuối cao hơn hay thấp hơn lúc đầu không?
:::

::: figure fig:pot-problem-three-rooms {fig=p3-07-problem-three-rooms width=0.85}
Cho @exr:pot-three-rooms. Ba căn phòng và một chất, với thế hoá học lúc đầu.
:::

::: exercise exr:pot-washing-day {level=1 kind=computation}
Quần áo ướt phơi trên dây ở 25 °C. Độ ẩm là 80 phần trăm. $\mu$ của nước giảm bao nhiêu khi nó đi từ vải ra không khí? Ở độ ẩm nào thì mức giảm ấy lớn gấp đôi?
:::

::: exercise exr:pot-curve-from-two-curves {level=1 kind=data views=true}
@fig:pot-two-partial-volumes có hai thể tích riêng phần. Hãy đọc cả hai ở phần mol 0,5. Bây giờ trở lại với hình kia: vẽ các trục cho $V_\mathrm{m}$ theo $x_\mathrm{B}$, đánh dấu hai số vừa đọc lên hai mép, rồi vẽ cái thước. Nó chạm vào đường cong ở độ cao nào? Sau đó, nói bằng một câu xem cái thước làm gì khi bạn dời điểm ấy sang phải.
:::

::: exercise exr:pot-exactly-a-litre {level=1 kind=computation}
Một đồng nghiệp cần một phép tính trên giấy: những thể tích bằng nhau nào của nước và cồn sẽ cho đúng một lít hỗn hợp ở 20 °C? Hãy dùng trang mở đầu. Vì sao ở đây được dùng quy tắc tỉ lệ thuận đơn giản, dù các thể tích không cộng lại được?
:::

::: exercise exr:pot-potassium-ninety {level=1 kind=computation}
Một tế bào có 100 mmol/L potassium ở bên trong và 4 mmol/L ở bên ngoài, tại 37 °C, và điện thế bên trong thấp hơn bên ngoài 90 mV. Tính hai phần của $\Delta\tilde\mu$ cho một mol trên đường ra. Ion potassium tự đi về phía nào, và lực đẩy ấy mạnh bao nhiêu so với lực đẩy lên ion sodium trong @ex:pot-sodium?
:::

## Mỗi bài hai ý {#sec:pot-two-ideas}

::: exercise exr:pot-natural-gas {level=2 kind=computation}
Một loại khí thiên nhiên có các phần mol 0,85 methane, 0,10 ethane và 0,05 nitơ. Một mol của nó đã mất bao nhiêu năng lượng Gibbs khi hình thành từ các phần của nó, ở 25 °C và 1 bar? Một nhà máy phải trả ít nhất bao nhiêu công để tách một mét khối? Hãy coi các chất khí là lí tưởng.
:::

::: exercise exr:pot-wrong-row {level=2 kind=data}
Khi chúng tôi lập kế hoạch cho chương này, một chương trình đã đọc trang bảng năm 1913 giúp chúng tôi. @fig:pot-problem-table-with-error cho thấy thể tích riêng phần của cồn tính từ các con số của nó giữa 88 và 98 phần trăm, mỗi lần từ hai hàng đứng cạnh nhau. Nó đã đọc các khối lượng riêng sau:

| Phần trăm | 90 | 91 | 92 | 93 | 94 | 95 | 96 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Khối lượng riêng, g/mL | 0,81797 | 0,81529 | 0,81257 | 0,80549 | 0,80705 | 0,80424 | 0,80138 |

Hàng nào sai, và ở đó phải là số nào, chính xác đến khoảng 0,0001? Làm sao một hàng sai lại làm hỏng được hai điểm của hình, một điểm lệch lên và một điểm lệch xuống? Bạn sẽ làm gì trước khi sửa tệp số liệu?
:::

::: figure fig:pot-problem-table-with-error {fig=p3-07-problem-table-with-error width=1}
Cho @exr:pot-wrong-row. Thể tích mol riêng phần của cồn tính từ các cặp hàng, theo những gì chương trình đã đọc.
:::

::: exercise exr:pot-soil-to-leaf {level=2 kind=context}
Một cuốn sách làm vườn tính trạng thái của nước thành áp suất: *thế nước* là $\psi = (\mu - \mu_\mathrm{pure\ water})/V_\mathrm{m}$, trong đó $\mu_\mathrm{pure\ water}$ là của nước tinh khiết và $V_\mathrm{m} = \qty{18.07}{cm^3/mol}$. Đất ẩm có −0,05 MPa, và −1,5 MPa là điểm héo thường dùng, ở đó một số cây héo đi mà không hồi lại được [@brito2019]. Hãy đổi cả hai ra J/mol. Sau đó tính $\psi$ cho không khí ở 25 °C có độ ẩm 50 phần trăm. Đặt đất, lá và không khí lên một thang, như trong @fig:pot-problem-tree. $\psi$ trong lá phải thấp đến đâu để nước lên được 20 m từ đất ẩm, nếu không mất gì trên đường? Trên cả con đường, bậc lớn nhất nằm ở đâu?
:::

::: figure fig:pot-problem-tree {fig=p3-07-problem-tree width=1}
Cho @exr:pot-soil-to-leaf. Từ đất đến không khí qua một cái cây cao 20 m, để trống các con số. Độ cao của các bậc không đúng tỉ lệ.
:::

::: exercise exr:pot-one-kilometre {level=2 kind=estimation}
Không khí ở 15 °C đứng yên và cân bằng. Khi lên cao 1 km, $\mu$ của nitơ giảm bao nhiêu, và của oxygen giảm bao nhiêu? Dùng kết quả ấy để ước lượng phần oxygen ở 1 km, nếu ở dưới là 21 phần trăm. Không khí thật có cùng một tỉ lệ ở cả hai độ cao. Ta đã quên điều gì?
:::

::: exercise exr:pot-test-that-cannot-fail {level=2 kind=derivation}
Bắt đầu từ hai số đọc trên cái thước, @eq:pot-tangent. Lấy đạo hàm của mỗi số theo $x_\mathrm{B}$, và chứng tỏ rằng $x_\mathrm{A}\,\mathrm{d}V_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}V_\mathrm{B} = 0$ với *mọi* đường cong trơn $V_\mathrm{m}(x_\mathrm{B})$, kể cả một đường do ai đó bịa ra. Điều này nói gì về phép thử trong @lab:pot-ethanol-water?
:::

::: exercise exr:pot-helmholtz-price {level=2 kind=derivation}
Năng lượng Helmholtz là $A = G - pV$. Từ @eq:pot-dg, hãy chứng tỏ rằng $\mathrm{d}A = -S\,\mathrm{d}T - p\,\mathrm{d}V + \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$. Phải giữ cố định những đại lượng nào để $\mu_\mathrm{B}$ là một độ dốc của $A$? Ta đã dùng điều này ở đâu?
:::

## Những bài dài hơn {#sec:pot-longer-ones}

::: exercise exr:pot-tangent-rule {level=3 kind=derivation}
Hãy chứng minh quy tắc tiếp tuyến. Viết thể tích toàn phần thành $V = n\,V_\mathrm{m}(x_\mathrm{B})$ với $n = n_\mathrm{A} + n_\mathrm{B}$ và $x_\mathrm{B} = n_\mathrm{B}/n$. Tìm $(\partial x_\mathrm{B}/\partial n_\mathrm{B})$ và $(\partial x_\mathrm{B}/\partial n_\mathrm{A})$, dùng quy tắc đạo hàm của tích và quy tắc đạo hàm của hàm hợp, và đi đến @eq:pot-tangent. Sau đó chứng tỏ rằng hai kết quả cho lại tổng đơn giản.
:::

::: exercise exr:pot-two-paths {level=3 kind=data}
Tìm thể tích mol riêng phần của cồn ở 44 phần trăm theo hai cách. Các hàng năm 1913 ứng với 42 và 46 phần trăm có 0,93107 và 0,92257 g/mL.

*Cách 1.* Giữ cố định 1000 g nước. Tính xem ở hai hàng ấy có bao nhiêu mol cồn đi kèm, và tính hai thể tích toàn phần. Sau đó dùng @def:pot-partial-molar.

*Cách 2.* Tính $V_\mathrm{m}$ và $x_\mathrm{B}$ cho cả hai hàng rồi dùng cái thước, @eq:pot-tangent.

Hãy so sánh với mọi chữ số mà bạn có. Bạn sẽ chỉ cách nào cho một người bạn, và vì sao?
:::

::: exercise exr:pot-carbon-from-air {level=3 kind=computation}
Trong mỗi triệu phân tử không khí có 420 phân tử carbon dioxide. Cần ít nhất bao nhiêu công để lấy một mol khí ấy ra khỏi một lượng không khí lớn và có nó tinh khiết ở 1 bar, tại 25 °C? Hãy cho cả kết quả tính bằng kJ cho mỗi kilôgam. Đốt carbon thì toả ra 393,5 kJ cho mỗi mol carbon dioxide. Công ít nhất ấy ăn mất bao nhiêu phần của số này? Và vì sao giá tăng lên nếu một cái máy lấy đi một nửa số khí ấy trong phần không khí của nó, chứ không chỉ một chút?
:::

::: exercise exr:pot-heat-of-mixing {level=3 kind=data views=true}
Hai chất lỏng A và B ấm lên khi trộn vào nhau. @fig:pot-problem-heat-of-mixing cho thấy enthalpy trộn của một mol hỗn hợp theo $x_\mathrm{B}$, với một cặp chất trong mô hình. Quy tắc cái thước đúng với enthalpy cũng như với thể tích. Hãy đọc các enthalpy trộn mol riêng phần $H_\mathrm{A}$ và $H_\mathrm{B}$ tại $x_\mathrm{B} = 0{,}25$. Sau đó kể lại điều ấy bằng lời cho người rót: những giọt B đầu tiên trong nhiều A cho bao nhiêu nhiệt, tính cho mỗi mol B? Cuối cùng, vẽ phác $H_\mathrm{B}$ theo $x_\mathrm{B}$.
:::

::: figure fig:pot-problem-heat-of-mixing {fig=p3-07-problem-heat-of-mixing width=1}
Cho @exr:pot-heat-of-mixing. Enthalpy trộn của một cặp chất lỏng trong mô hình, tính cho một mol hỗn hợp, với một cái thước đặt tại 0,25.
:::

::: exercise exr:pot-curved-drop {level=3 kind=derivation}
Trong một giọt nước, áp suất cao hơn trong không khí xung quanh, vì lớp da của nó co lại. Dùng @eq:pot-dmu-dp để chứng tỏ rằng $\mu$ của nước trong một giọt cao hơn trong một mặt hồ phẳng, và một giọt nhỏ nằm cao hơn một giọt lớn. Hai giọt có kích thước khác nhau lơ lửng cạnh nhau trong không khí đã đầy đối với mặt hồ. Chuyện gì xảy ra với mỗi giọt? Để có một con số, hãy lấy áp suất trội $\Delta p = 2\gamma/r$ với sức căng bề mặt $\gamma = \qty{0.072}{N/m}$ và bán kính 0,1 µm.
:::
