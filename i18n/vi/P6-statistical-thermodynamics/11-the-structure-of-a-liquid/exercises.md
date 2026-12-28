---
title: Bài tập
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/exercises.md
source_hash: 4cf56f03
translator: agent:vi-2026-12
reviewed_by: ""
---

Các hằng số của thiên nhiên có ở phần đầu tập sách. Nếu bài không nói gì khác, argon ở 85 K có 21,25 nguyên tử trong 1 nm³. Đường cong trơn của cặp argon có $\sigma_\mathrm{p} = 0{,}3486$ nm và $\varepsilon_\mathrm{p}/k = 118$ K (@eq:vir-smooth).

::: exercise exr:rdf-two-rods {level=1 kind=computation}
**Đếm trước đã.** Hai que, mỗi que chiếm hai chỗ, nằm trên một hàng sáu chỗ. Chúng giống hệt nhau.

*(a)* Hãy vẽ mọi cách. Có bao nhiêu cách?

*(b)* Xếp loại chúng theo bước từ que thứ nhất đến que thứ hai.

*(c)* Bây giờ uốn hàng thành một vòng sáu chỗ, để nó không còn hai đầu. Hãy giữ que thứ nhất. Khi đi vòng sang phải, que thứ hai có bao nhiêu cách cho mỗi bước?

*(d)* Ở câu (b), cái gì làm cho bước ngắn hay gặp hơn, khi không có que thứ ba?
:::

::: exercise exr:rdf-ten-counts {level=1 kind=computation}
Quanh mười hạt cườm của một cái khay, có người đếm vòng từ 6 đến 8 mm: 3, 2, 1, 3, 1, 2, 3, 2, 3, 1. Ngẫu nhiên cho 1,22 cho mỗi hạt.

*(a)* Tỉ số là bao nhiêu?

*(b)* Một số đếm $n$ vật phân tán chừng $\sqrt n$. Tỉ số này chắc đến đâu?

*(c)* Phải hỏi bao nhiêu hạt để nó chắc đến 5 %?
:::

::: exercise exr:rdf-which-picture {level=1 kind=data views=true}
@fig:rdf-problem-trays có ba cái khay với hạt cườm 6 mm, và ba đường cong.

*(a)* Đường cong nào thuộc về khay nào?

*(b)* Với mỗi khay, hãy nói bằng một câu xem một hạt "biết" gì về một hạt cách nó 18 mm.

*(c)* Hãy tự vẽ các quả cầu của một chất khí, một chất lỏng và một tinh thể trong ba cái hộp nhỏ, và phác đường cong ở dưới mỗi hộp.
:::

::: figure fig:rdf-problem-trays {fig=p6-11-problem-three-trays width=1}
Ba mảnh của những cái khay có 60, 200 và 300 hạt, và ba đường cong không xếp đúng thứ tự. Mô phỏng.
:::

::: exercise exr:rdf-far-ring {level=1 kind=estimation}
Trong cái khay của Mục 1, với 200 hạt trên 14 400 mm², hãy nhìn vòng từ 30 đến 32 mm.

*(a)* Trong vòng có khoảng bao nhiêu hạt?

*(b)* Vì sao bạn biết được điều này mà không cần đường cong?

*(c)* Vòng từ 6 đến 8 mm có 2 hạt, còn vòng xa này có 5. Có người nói rằng các hạt thích ở xa nhau. Bạn trả lời sao?
:::

::: exercise exr:rdf-first-shell-table {level=2 kind=computation}
Một chất lỏng do chúng tôi đặt ra có 10,0 phân tử trong 1 nm³. Hàm $g(r)$ của nó bằng không cho đến 0,40 nm. Sau đó nó có các trung bình sau đây trong những lớp dày 0,05 nm:

| lớp, từ, nm | 0,40 | 0,45 | 0,50 | 0,55 | 0,60 | 0,65 |
| --- | --: | --: | --: | --: | --: | --: |
| $g(r)$ | 1,2 | 2,6 | 1,9 | 1,1 | 0,7 | 0,8 |

*(a)* Ngẫu nhiên sẽ đặt bao nhiêu phân tử vào mỗi lớp trong năm lớp đầu?

*(b)* Cho đến thung lũng có bao nhiêu láng giềng?

*(c)* Chất lỏng này giống argon hay giống nước? Nêu hai lí do.

*(d)* Lớp nào có nhiều phân tử nhất? Vì sao đó không phải là lớp rộng chỗ nhất?
:::

::: exercise exr:rdf-three-energies {level=2 kind=computation}
Ở 300 K, một chất lỏng có $g(r) = 2{,}5$ ở đỉnh, 0,4 ở thung lũng và 1,0 ở xa.

*(a)* Tính $-RT\ln g(r)$ cho cả ba, theo kJ/mol.

*(b)* Một cặp phải trả bao nhiêu để đi từ đỉnh, qua thung lũng, ra đến bên ngoài, và phải trả bao nhiêu trên đường về?

*(c)* Có người gọi con số thứ nhất là "năng lượng của liên kết". Nêu hai lí do để không gọi như thế.
:::

::: exercise exr:rdf-net-of-squares {level=2 kind=derivation}
Các điểm nằm ở góc của một mạng ô vuông có cạnh bằng 1.

*(a)* Lấy một điểm. Tìm năm khoảng cách gần nhất và số điểm ở mỗi khoảng cách.

*(b)* Có bao nhiêu điểm trong khoảng cách 2,5, không kể điểm đầu tiên? So với diện tích của hình tròn.

*(c)* Hàm $g(r)$ trông thế nào ở các khoảng cách này, và ở giữa chúng thì sao?

*(d)* Mạng ấm lên và mỗi điểm dao động một chút quanh chỗ của nó. Đường cong ở gần $r = 1$ và ở gần $r = 100$ thay đổi ra sao?
:::

::: exercise exr:rdf-thin-argon {level=2 kind=computation}
Argon ở 150 K, với 0,20 nguyên tử trong 1 nm³.

*(a)* Tính $g(r)$ ở 0,33; 0,3486; 0,391 và 0,50 nm từ đường cong của cặp.

*(b)* Ngẫu nhiên sẽ đặt bao nhiêu nguyên tử vào một quả cầu bán kính 0,52 nm quanh một nguyên tử?

*(c)* Bây giờ dùng thung lũng vách thẳng: $d = 0{,}307$ nm, $\lambda = 1{,}70$, $\varepsilon/k = 93$ K. Có bao nhiêu láng giềng ở trong thung lũng?

*(d)* Argon lỏng có khoảng mười hai. Điều này nói gì với bạn về hai trạng thái ấy?
:::

::: exercise exr:rdf-crowd {level=2 kind=context}
Trong @fig:rdf-opening có 150 người đứng trên một khoảng 10 m nhân 7,5 m. Không ai đứng cách người khác dưới 0,5 m.

*(a)* Ngẫu nhiên sẽ đặt bao nhiêu người ở cách một người từ 0,5 m đến 1,0 m?

*(b)* Quanh người màu đỏ có bốn người. Quanh 88 người đứng cách mép ít nhất 1 m, trung bình là 5,0. Tỉ số là bao nhiêu?

*(c)* Người thật thì đứng thành đôi và thành gia đình. Bạn sẽ thấy điều ấy trên đường cong như thế nào?

*(d)* Đường cong *không* nói với bạn điều gì về đám đông? Kể hai điều.
:::

::: exercise exr:rdf-ring-on-screen {level=2 kind=data}
**Đây có phải là một phép thử không?** Tia X có bước sóng 0,154 nm đi qua một chất lỏng chưa biết. Vòng mạnh nhất đứng ở $2\theta = 28°$ tính từ chùm tia. (Các con số do chúng tôi đặt ra.)

*(a)* Tính $Q$.

*(b)* Một cặp duy nhất phải cách nhau bao xa để có đỉnh đầu tiên ở $Q$ này?

*(c)* Với argon ở 85 K, vòng mạnh nhất ở $Q = 19{,}9$ trên nm, và các nguyên tử của nó cách nhau 0,364 nm. Quy tắc của câu (b) dùng ở đây tốt đến đâu?

*(d)* Từ một vòng, bạn có nói được rằng chất lỏng ấy là argon không?
:::

::: exercise exr:rdf-two-samples {level=2 kind=data views=true}
@fig:rdf-problem-two-liquids có các đường cong của hai mẫu, A và B. Cả hai là cùng một chất, do một chương trình đếm.

*(a)* Mẫu nào nóng hơn? Nêu hai dấu hiệu.

*(b)* Mẫu A có 19,8 nguyên tử trong 1 nm³, còn mẫu B có 14,2. Đổ hai mẫu có cùng khối lượng vào cốc đặt trên cân thì trông chúng thế nào?

*(c)* Hãy vẽ một mảnh nhỏ của mỗi mẫu, bằng các nguyên tử.

*(d)* Đỉnh thứ nhất đứng ở gần như cùng một khoảng cách trong cả hai. Khối lượng riêng của mẫu B thấp hơn 28 %. Phần chỗ ấy đi đâu?
:::

::: figure fig:rdf-problem-two-liquids {fig=p6-11-problem-two-liquids width=0.9}
Hai mẫu của cùng một chất, mô phỏng. Trục bắt đầu ở 0,2 nm.
:::

::: exercise exr:rdf-one-factor {level=3 kind=derivation}
Một hàng dài có $M$ chỗ trống và $N$ que. Mỗi que chiếm $l$ chỗ. Mọi thứ tự của các que và các chỗ trống đều là cách, và cách nào cũng được tính như nhau.

*(a)* Bắt đầu từ cuối một que. Khi $M$ và $N$ lớn, khả năng để vật tiếp theo là một chỗ trống bằng bao nhiêu? Gọi nó là $q$.

*(b)* Chỉ ra rằng khả năng gặp đúng $m$ chỗ trống trước que tiếp theo là $q^m(1 - q)$.

*(c)* Chia cho ngẫu nhiên. Tìm $g$ khi chạm nhau cho những que năm chỗ phủ 80 % của hàng.

*(d)* Tìm $g$ ở mười chỗ cho cùng hàng ấy. Có hai loại cách dẫn đến đó.
:::

::: exercise exr:rdf-pressure-from-touch {level=3 kind=derivation}
Những que cứng dài $d$ nằm trên một đoạn thẳng dài $L$, ở bất kì chỗ nào, và $\rho = N/L$. Tổng trên mọi cách là $Z(L, d)$.

*(a)* Hãy kéo dãn đoạn thẳng và mọi vị trí thêm cùng một phần nhỏ $s$. Chỉ ra rằng $Z(L + sL, d)$ bằng $(1 + s)^N$ lần cái tổng trên đoạn thẳng cũ, cho những que dài $d/(1 + s)$.

*(b)* Các que dài thêm một đoạn nhỏ $\delta$. Những cách nào mất đi? Chỉ ra rằng $\ln Z$ giảm đi $N\rho\,g(d)\,\delta$.

*(c)* Ghép hai kết quả lại và tìm $p/(kT) = \rho + \rho^2d\,g(d)$.

*(d)* Trong @exr:vir-rods-in-full bạn đã tìm được $p/(kT) = \rho/(1 - \rho d)$. Vậy $g(d)$ là gì, và nó bằng bao nhiêu khi các que phủ 80 % đoạn thẳng? So với con số 2,78 của những que năm chỗ.
:::

::: exercise exr:rdf-tray-not-level {level=3 kind=data}
Có người làm bài thực hành với hạt cườm và được các tỉ số sau, trong những vòng rộng $d/3$ kể từ $d$ trở ra: 2,8; 1,6; 1,1; 1,6; 1,5; 1,3; 1,3; 1,4; 1,3. (Các con số do chúng tôi đặt ra.)

*(a)* Đường cong này có gì không ổn?

*(b)* Khay không nằm ngang, và các hạt dồn về một phía. Chúng nằm trên phần nào của khay?

*(c)* Nếu rải ra cả khay thì các hạt che 39 %. Phần khay mà chúng nằm đầy đến đâu?

*(d)* Có thể chia tất cả các tỉ số cho 1,33 rồi yên tâm không? Vẫn còn gì khác với đường cong của một cái khay nằm ngang?
:::

::: exercise exr:rdf-how-large {level=3 kind=estimation}
Bạn định làm một mô hình của argon lỏng ở 85 K.

*(a)* Bạn muốn thấy ba lớp, cho đến 1,2 nm. Trong một cái hộp mà đi ra ở mặt này thì trở vào ở mặt đối diện, một nguyên tử không được thấy hình của chính nó, nên cạnh hộp phải dài gấp đôi con số ấy. Bạn cần ít nhất bao nhiêu nguyên tử?

*(b)* Bạn lấy 500 nguyên tử và những lớp dày 0,01 nm. Trong một tấm hình, có bao nhiêu cặp ở trong lớp của đỉnh, từ 0,36 đến 0,37 nm?

*(c)* Sau một tấm hình, chiều cao của đỉnh chắc đến đâu, và cần bao nhiêu tấm để được 1 %?

*(d)* Vì sao lấy 36 tấm hình liên tiếp thật nhanh thì không ích gì?
:::
