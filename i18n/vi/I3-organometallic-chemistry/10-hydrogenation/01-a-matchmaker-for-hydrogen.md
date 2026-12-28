---
title: Bà mối cho hydrogen
source: content/I3-organometallic-chemistry/10-hydrogenation/01-a-matchmaker-for-hydrogen.md
source_hash: 8f83a0a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hydrogen và ethene đều là những chất khí cực kì dễ cháy [@pubchem2026]. Hai chất có lí do chính đáng để phản ứng với nhau, và đó là một phản ứng không có lửa: ethane có năng lượng thấp hơn hai chất ấy 136 kJ cho mỗi mol (@sec:which-alkene-is-lower). Vậy mà phản ứng không xảy ra.

## Nhiều năm trong một cái chai {#sec:hyg-years}

::: figure fig:hyg-wait {fig=i3-10-hydrogen-and-alkene-wait width=1}
Hydrogen và ethene trong một cái hộp. Các phân tử va vào nhau suốt, và chẳng có gì xảy ra.
:::

Ethene và hydrogen có thể ở chung một cái chai nhiều năm (@sec:alk-hydrogen). Mỗi giây, mỗi phân tử bị va hàng tỉ lần. Trừ một vài ngoại lệ, hydrogen không làm gì các hợp chất của carbon khi không có kim loại [@wikipediahydrogenationpage2026].

Bạn có thể biến chữ "không làm gì" này thành một con số. Đó là một con số nghèo nàn, một giới hạn, nhưng nó vẫn nói lên điều gì đó.

::: example ex:hyg-how-high-at-least (Bức vách cao ít nhất bao nhiêu?)
*Câu hỏi.* Giả sử cái chai đứng yên mười năm ở 25 °C, và sau đó chưa đến một phần trăm số phân tử ethene đã thành ethane. Bức vách cao ít nhất bao nhiêu? Và bức vách cao bao nhiêu đối với một nguyên tử rhodium quay được 700 vòng trong một giờ?

*Cái chai.* Mười năm là $3{,}16 \times 10^8$ s. Một phần trăm trong thời gian ấy nghĩa là một tốc độ nhỏ hơn
$$\frac{0.01}{3.16 \times 10^8\ \mathrm{s}} = 3.2 \times 10^{-11}\ \mathrm{s^{-1}}.$$

*Từ tốc độ đến độ cao.* Phương trình Eyring (@eq:pas-eyring) có thừa số $k_\mathrm{B}T/h = 6{,}2 \times 10^{12}\ \mathrm{s^{-1}}$ ở 25 °C, và $RT = 2{,}479$ kJ/mol. Vậy độ cao ít nhất là
$$2.479 \times \ln\frac{6.2 \times 10^{12}}{3.2 \times 10^{-11}} = 2.479 \times 53.6 = 133\ \mathrm{kJ/mol}.$$

*Rhodium.* 700 vòng trong một giờ là 0,19 vòng trong một giây. Từ đó ta có $2{,}479 \times \ln(6{,}2 \times 10^{12}/0{,}19) = 77$ kJ/mol.

*Nhìn lại.* Con số thứ nhất là một mức sàn chứ không phải một kết quả. Cái chai có thể nằm yên một trăm năm và bức vách cao hơn 6 kJ/mol, mà ta vẫn không biết. Con số thứ hai là độ cao mà *một vòng quay* cảm thấy, nhìn từ chỗ kim loại đứng chờ. Kim loại tiết kiệm ít nhất 56 kJ/mol. Về tốc độ, đó là một thừa số lớn hơn một tỉ.
:::

::: figure fig:hyg-wall {fig=i3-10-wall-without-a-metal width=1}
Một ngọn đồi khi không có kim loại, và một con đường qua nhiều ngọn đồi thấp khi có kim loại. Hình dạng chỉ là hình phác. Hai độ cao là của ví dụ, và độ cao bên trái chỉ là một giới hạn dưới. Chúng là năng lượng Gibbs, còn 136 kJ/mol trên đường xuống là nhiệt, vì vậy đừng lấy số này trừ số kia.
:::

## Vì sao chúng không đến được với nhau {#sec:hyg-why-not}

Hydrogen có một cặp electron, và cặp ấy nằm trong đám mây giữa hai nguyên tử. Alkene cũng có một cặp để đem cho, trong đám mây dẹt của mình. Vậy hai bên gặp nhau khi tay ai cũng đầy, và không bên nào có một chỗ vừa trống vừa thấp. Muốn trao đổi trực tiếp, cả hai nguyên tử hydrogen phải chạm vào cả hai nguyên tử carbon trong cùng một lúc. Khi ấy đám mây đầy đè lên đám mây đầy, và đó là bức vách cao. Ngôn ngữ của các orbital có một cái tên ngắn cho chuyện này, và O3 kể vì sao có những cuộc gặp như thế được phép còn những cuộc khác thì không.

Với đôi này, một bà mối cần hai tài. Bà phải tách được hydrogen ra, và phải giữ được alkene ở sát bên. Kim loại có cả hai. Nó có những đám mây chứa electron, và nó đẩy được các electron ấy vào đám mây trống của $\ce{H2}$, làm cặp đôi này rời nhau. Và nó có những đám mây trống để alkene đặt electron của mình vào (@sec:hap-gives).

Nhưng tất cả những việc ấy cần chỗ.

## Hai chỗ cạnh nhau {#sec:hyg-two-places}

::: figure fig:hyg-places {fig=i3-10-two-places-needed width=1}
Những gì kim loại phải có để mời khách. Các ô vuông □ là vị trí trống (@def:ctn-empty-place). Chúng phải là láng giềng, vì hydrogen chỉ bước sang alkene từ bên cạnh.
:::

Nhìn vào số đếm là thấy ngay. Một phức có 18 electron thì đã đầy. Nếu hydrogen phải đến dưới dạng hai nguyên tử, kim loại cần ít hơn 2 electron, tức là nhiều nhất 16. Nếu alkene cũng phải đến, nó cần 14. Một chất xúc tác cho phản ứng này phải có lúc xuống đến 14 electron, hoặc phải cho đi một thứ gì đó ở giữa chừng.

Còn một điều kiện thứ hai, và phép đếm không cho thấy nó. Nguyên tử hydrogen và alkene phải là *láng giềng*. Nếu chúng nằm ở hai phía đối diện của kim loại, chúng cách nhau xa nhất mà hai chỗ có thể cách nhau, và không gì có thể bước từ bên này sang bên kia.

Bây giờ hãy nhìn phức đỏ. Rhodium đứng giữa một hình vuông, quanh nó là một chlorine và ba phosphine. Nó có 16 electron. Một hình vuông phẳng của một kim loại có tám electron d thì bằng lòng với 16 (@sec:ctn-square). Phía trên và phía dưới hình vuông đáng lẽ còn chỗ, nhưng ba phosphine thì to. Chúng chen nhau đến mức hình vuông bị bẻ cong.

::: figure fig:hyg-red-complex {fig=i3-10-rhodium-with-three-phosphines width=1 interactive=rhodium-with-three-phosphines}
Phức trong không gian, không vẽ các nguyên tử hydrogen. Bạn đang thấy bạn ghép iridium của nó, từ bản ghi của một tinh thể thuộc phạm vi công cộng [@cod4102955]. Phức rhodium có cùng cách xây dựng, và bài báo về nó nói rằng hai dạng tinh thể giống nhau [@goodman2010rhodium].
:::

Trong tinh thể của phức rhodium, hai phosphine đối diện nhau cách kim loại 233 và 232 pm. Phosphine thứ ba, đối diện với chlorine, ở gần hơn, 221 pm [@zaichenko2026]. Một phosphine làm lỏng láng giềng đối diện với mình, còn chlorine làm việc ấy ít hơn nhiều. Hãy nhớ lấy chi tiết nhỏ này. Nó đoán trước phosphine nào sẽ rời đi: một trong hai phosphine bị giữ kém chặt hơn. Và người ta cũng đã tìm thấy đúng như vậy. Trong chất lỏng, phosphine rời đi luôn là một trong hai phosphine ở bên cạnh chlorine, không bao giờ là phosphine đối diện với nó [@goodman2010rhodium].

::: check chk:hyg-who-needs-what
Có bốn phức trong @fig:hyg-check-places. Với mỗi phức, hãy nói nó nhận ngay được gì: hydrogen dưới dạng hai nguyên tử, một alkene, cả hai, hay không gì cả. Phức nào phải cho ai đó đi trước đã?

::: figure fig:hyg-check-places {fig=i3-10-check-who-needs-what width=1}
Bốn phức với số đếm của chúng. L là một phosphine.
:::
:::

Từ đây suy ra một điều, và nó lạ. Để trở thành chất xúc tác, phức này phải mất một phần của chính mình. Đó là hạt giống của câu trả lời cho câu hỏi mở đầu. Chúng ta sẽ để nó lớn lên.
