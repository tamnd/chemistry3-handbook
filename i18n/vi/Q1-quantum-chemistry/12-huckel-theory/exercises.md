---
title: Bài tập
source: content/Q1-quantum-chemistry/12-huckel-theory/exercises.md
source_hash: d1e6b2bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra giấy. Mọi mức được cho bằng $x$, nghĩa là năng lượng là $\alpha + x\beta$. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:huc-ring-with-a-tail {level=1 kind=computation}
Ba nguyên tử carbon 1, 2 và 3 làm thành một vòng. Nguyên tử thứ tư treo ở nguyên tử 1.

- *(a)* Viết bảng các số không và số một. Nó có bao nhiêu số một?
- *(b)* Có người nói rằng $x = 2{,}170$ là một mức, với các hệ số 0,612; 0,523; 0,523 và 0,282 cho các nguyên tử từ 1 đến 4. Hãy thử điều đó ở từng nguyên tử bằng quy tắc của các nguyên tử kề.
- *(c)* Các mức còn lại là 0,311; −1 và −1,481. Tổng cho bốn electron là bao nhiêu, và phần lợi so với hai liên kết đôi là bao nhiêu?
- *(d)* Bạn có đánh dấu sao được cho phân tử này không? Bạn thấy điều gì ở các mức?
:::

::: exercise exr:huc-ring-of-nine {level=1 kind=computation}
Tìm các mức của một vòng chín nguyên tử, bằng cái compa hoặc bằng @eq:huc-ring. Cần bao nhiêu electron để lấp đến hết một cặp mức? Khi ấy vòng có điện tích nào? Tính tổng cho 8, 9 và 10 electron.
:::

::: exercise exr:huc-which-ring-gains {level=1 kind=computation views=true}
Trong các ion sau, ion nào được lấp đến hết một cặp mức, ion nào không?

- *(a)* vòng ba có một điện tích âm;
- *(b)* vòng bốn có hai điện tích dương;
- *(c)* vòng năm có một điện tích dương;
- *(d)* vòng bảy có một điện tích âm;
- *(e)* vòng chín có một điện tích âm.

Bây giờ hãy đổi góc nhìn. Với (c) và (d), hãy vẽ đa giác trong đường tròn của nó và đặt các electron lên các đỉnh. Rồi đổi góc nhìn một lần nữa. Hãy nói bằng lời: *phân tử* có thể làm gì với các nguyên tử của nó nếu cặp mức cuối cùng không đầy?
:::

::: exercise exr:huc-red-to-blue {level=1 kind=data}
Hãy đặt các vòng sáu cạnh nhau thành một hàng. Mô hình cho các khoảng chênh sau ở đường biên: 2 với một vòng; 1,236 với hai; 0,828 với ba; 0,590 với bốn và 0,439 với năm vòng, tất cả tính theo đơn vị $\beta$. Ba vòng là anthracene. Nó nhận ánh sáng có bước sóng đến khoảng 375 nm [@wikipediaanthracene2026], và bạn thấy một thứ bột trắng.

- *(a)* Độ lớn nào của $\beta$, tính bằng eV, khớp với điều này?
- *(b)* Với nó, bạn chờ đợi những bước sóng nào cho bốn vòng và cho năm vòng? Mỗi chất ấy lấy màu nào ra khỏi ánh sáng trắng (@fig:huc-problem-red-to-blue)?
- *(c)* Bốn vòng có màu từ vàng đến cam [@wikipediatetracene2026], và năm vòng có màu xanh lam sẫm [@wikipediapentacene2026]. Mô hình đúng ở chỗ nào?
:::

::: figure fig:huc-problem-red-to-blue {fig=q1-12-problem-red-to-blue width=1}
Cho @exr:huc-red-to-blue. Các phân tử có ba, bốn và năm vòng thành hàng, khoảng chênh của chúng theo mô hình, và màu của phần ánh sáng mà mắt bạn thấy được.
:::

## Hai ý cùng một lúc

::: exercise exr:huc-chain-of-five {level=2 kind=derivation}
Một mạch có năm nguyên tử. Đừng dùng @eq:huc-chain. Hãy dùng tấm gương ở chính giữa.

- *(a)* Những hàm đổi dấu qua gương có $c_3 = 0$, $c_4 = -c_2$ và $c_5 = -c_1$. Tìm hai mức của chúng bằng quy tắc của các nguyên tử kề.
- *(b)* Những hàm còn lại có $c_4 = c_2$ và $c_5 = c_1$. Tìm ba mức của chúng.
- *(c)* Mạch có năm electron. Electron không có bạn cặp ở đâu? Cho biết xác suất của nó ở từng nguyên tử.
- *(d)* So với một hình vẽ có hai liên kết đôi và một dấu chấm. Dấu chấm có thể đứng ở những nguyên tử nào?
:::

::: exercise exr:huc-benzyl {level=2 kind=computation}
Lấy benzene và gắn thêm một nguyên tử carbon vào một góc. Đó là cái khung của benzyl, có bảy nguyên tử. Hãy đánh dấu sao cho nguyên tử ở ngoài, rồi cứ cách một nguyên tử lại đánh một dấu.

- *(a)* Bao nhiêu nguyên tử có sao? Từ đó suy ra điều gì về các mức?
- *(b)* Trong một hàm nằm ở $\alpha$, nguyên tử nào cũng có tổng các nguyên tử kề bằng không. Hãy bắt đầu với hệ số $a$ ở góc đối diện với nguyên tử ngoài, rồi đi khắp phân tử. Tìm cả bảy hệ số.
- *(c)* Làm cho tổng các bình phương bằng 1.
- *(d)* Cation không có electron nào trong hàm này. Điện tích dương của nó ở đâu, và mỗi chỗ có bao nhiêu? Bạn có cần máy tính cho việc này không?
:::

::: exercise exr:huc-two-rings-one-bond {level=2 kind=computation}
Trước khi tính: hai vòng benzene được nối với nhau bằng một liên kết. Trong một phân tử phẳng, mọi hàm của đám mây đều chạm được vào nhau, nên phẳng hẳn phải là tốt nhất. Bạn có chờ đợi rằng phân tử ấy phẳng không?

Mô hình cho $16{,}383\beta$ với phân tử phẳng có mười hai electron. Liên kết giữa hai vòng có bậc 0,370. Nếu hai vòng bị xoay so với nhau một góc $\theta$, sự ghép của riêng liên kết này là $\beta\cos\theta$.

- *(a)* Phần lợi so với hai phân tử benzene là bao nhiêu, tính bằng kJ/mol, với $\beta$ lấy từ nhiệt của benzene?
- *(b)* Tổng là bao nhiêu khi $\theta = 90°$?
- *(c)* Trong thể khí, người ta thấy phân tử có $\theta$ = 44°. Làm cho nó phẳng tốn 6,0 kJ/mol, và xoay nó đến 90° tốn 6,5 kJ/mol [@wikipediabiphenyl2026]. Mô hình không biết điều gì?
- *(d)* Liên kết giữa hai vòng phải dài bao nhiêu?
:::

::: exercise exr:huc-test-the-length-rule {level=2 kind=data}
Azulene không có mặt trong số những phân tử đã làm nên đường thẳng ở @fig:huc-order-against-length. Vì thế nó có thể thử đường thẳng ấy. Đây là các bậc liên kết theo mô hình và các độ dài đo được [@nistgeometry2022]. Các nguyên tử 3a và 8a là hai nguyên tử chung của hai vòng.

| Liên kết | Bậc | Độ dài, pm |
| --------- | ------ | ------ |
| 1 với 2 | 0,656 | 140,5 |
| 3 với 3a | 0,596 | 141,4 |
| 3a với 4 | 0,586 | 137,7 |
| 4 với 5 | 0,664 | 140,7 |
| 5 với 6 | 0,639 | 139,8 |
| 3a với 8a | 0,401 | 148,4 |

- *(a)* Tính sáu độ dài bằng @eq:huc-length. Độ lệch lớn nhất là bao nhiêu?
- *(b)* Theo mô hình thì liên kết nào dài nhất? Và theo phép đo?
- *(c)* Một cô bạn dùng đường thẳng này để nói liên kết nào ngắn nhất trong năm liên kết ở vành ngoài. Bạn có để cô ấy làm thế không?
:::

::: exercise exr:huc-twins {level=2 kind=computation views=true}
Bạn treo một nhóm vào một nguyên tử $r$ của một phân tử. Nhóm ấy hút electron, và mô hình đưa điều này vào bằng một thay đổi duy nhất: ở nguyên tử $r$, đường chéo có $\alpha + 0{,}2\beta$. Khi thay đổi nhỏ, mỗi mức dịch đi một đoạn bằng thay đổi ấy nhân với bình phương hệ số của mức ở $r$.

- *(a)* Trong naphthalene, cả hai hàm ở đường biên có bình phương 0,181 ở C1. Khoảng chênh $1{,}236\beta$ thay đổi thế nào?
- *(b)* Trong azulene, hàm đầy ở đường biên có bình phương 0,295 ở C1, còn hàm trống có 0,004. Ở C6, các bình phương là 0 và 0,261. Khoảng chênh là $0{,}878\beta$. Nó thay đổi thế nào nếu nhóm đứng ở C1? Và ở C6?
- *(c)* Bây giờ hãy đổi góc nhìn: *bước sóng* được nhận vào thay đổi thế nào, và màu chuyển về phía nào? Rồi đổi góc nhìn một lần nữa và tìm cả hai trường hợp ở @fig:huc-why-azulene-is-blue, không dùng con số nào.
:::

::: exercise exr:huc-fullerene {level=2 kind=data}
Quả bóng $\ce{C60}$ ở @fig:huc-problem-fullerene có 60 nguyên tử, mỗi nguyên tử có ba nguyên tử kề. Nó không phẳng, nên ở đây mô hình không có đầy đủ quyền. Một máy tính cho các mức sau. Con số đứng sau dấu · nói có bao nhiêu hàm cùng một mức.

3 · 1; 2,757 · 3; 2,303 · 5; 1,820 · 3; 1,562 · 4; 1 · 9; 0,618 · 5; −0,139 · 3; −0,382 · 3; −1,303 · 5; −1,438 · 3; −1,618 · 5; −2 · 4; −2,562 · 4; −2,618 · 3

- *(a)* Xếp 60 electron vào. Mức cuối cùng có đầy không? Khoảng chênh lớn bao nhiêu?
- *(b)* Tính năng lượng cho mỗi nguyên tử. Benzene có 1,333, và một tấm phẳng vô tận có 1,575.
- *(c)* Quả bóng có thể nhận thêm bao nhiêu electron trước khi phải mở đến mức sau mức kế tiếp?
- *(d)* Các mức không nằm thành cặp đối nhau. Điều này cho bạn biết gì về các vòng?
- *(e)* 30 liên kết giữa hai hình lục giác có bậc 0,601, và 60 liên kết ở các hình ngũ giác có bậc 0,476. Hãy thử điều này với tổng của bạn ở (b). Những liên kết nào ngắn hơn?
:::

::: figure fig:huc-problem-fullerene {fig=q1-12-problem-fullerene width=0.9}
Cho @exr:huc-fullerene. Quả bóng có 60 nguyên tử carbon. Các nét lục sẫm là liên kết giữa hai hình lục giác, còn các nét xám thuộc về một hình ngũ giác.
:::

## Cho một buổi tối dài

::: exercise exr:huc-one-electron-each {level=3 kind=derivation}
Hãy chứng minh câu cuối cùng của @law:huc-pairing. Phân tử là luân phiên, mỗi nguyên tử trong $N$ nguyên tử của nó góp một electron, $N$ chẵn và không có mức nào ở $\alpha$. Hãy chứng tỏ rằng $q_r = 1$ với mọi nguyên tử. Rồi nói xem điều gì thay đổi nếu có vài mức nằm ở $\alpha$ và mỗi mức ấy giữ một electron. Những bậc liên kết nào phải bằng không nếu bạn tính $\sum_j n_jc_{jr}c_{js}$ cho hai nguyên tử cùng có sao?
:::

::: exercise exr:huc-gain-dies {level=3 kind=derivation}
Các vòng có $N$ nguyên tử với $N$ electron, $N$ chẵn.

- *(a)* Hãy chứng tỏ rằng tổng của $x$ trên các electron là $4/\sin(\pi/N)$ khi $N = 4n + 2$ và $4/\tan(\pi/N)$ khi $N = 4n$.
- *(b)* Với mạch hở, tổng ấy là $2/\sin\frac{\pi}{2(N+1)} - 2$. Hãy chứng tỏ rằng khi $N$ lớn, cả hai loại vòng đều được lợi $2 - 4/\pi = 0{,}727$ so với mạch.
- *(c)* *Hiệu* giữa hai loại vòng mất đi nhanh thế nào? Từ $N$ nào trở đi thì nó nhỏ hơn 0,1?
- *(d)* Điều này nói gì về câu "một vòng có 30 electron là thơm vì 30 bằng $4 \cdot 7 + 2$"?
:::

::: exercise exr:huc-overlap-back {level=3 kind=derivation}
Hãy đưa độ xen phủ $s$ của các nguyên tử kề trở lại. Phương trình là $\mathsf H c = E\,\mathsf S c$ với $\mathsf H = \alpha\,\mathsf 1 + \beta\,\mathsf A$ và $\mathsf S = \mathsf 1 + s\,\mathsf A$.

- *(a)* Hãy chứng tỏ rằng mỗi vectơ riêng của $\mathsf A$ là nghiệm của phương trình này, và tìm ra @eq:huc-overlap.
- *(b)* Tính cả hai mức của ethene khi $s = 0{,}25$. Điều gì xảy ra nếu bạn đặt bốn electron vào đó? Điều này nói gì về hai nguyên tử helium?
- *(c)* Tính lại phần lợi của butadiene và của benzene. Tỉ số của hai phần lợi có giống như trước không?
- *(d)* Điều này có chữa được chuyện hai giá trị của $\beta$ lấy từ nhiệt không?
:::

::: exercise exr:huc-gap-that-stays {level=3 kind=data}
Butadiene, hexatriene và octatetraene nhận ánh sáng ở 217, 252 và 304 nm [@wikipediaconjugated2026].

- *(a)* Hãy chứng tỏ rằng một mạch có số nguyên tử $N$ chẵn thì có khoảng chênh $4\sin\frac{\pi}{2(N+1)}$, tính theo đơn vị $\beta$.
- *(b)* Vẽ ba năng lượng, tính bằng eV, theo khoảng chênh này, rồi kẻ một đường thẳng qua chúng. Nó cho giá trị nào với một mạch vô tận?
- *(c)* Chất màu của cà rốt có một mạch 22 nguyên tử carbon và nhận ánh sáng ở khoảng 470 nm [@clark2023]. Đường thẳng của bạn nói gì? Một đường thẳng đi qua gốc và qua điểm của butadiene nói gì, và khi ấy củ cà rốt có màu nào?
- *(d)* Phần năng lượng vẫn còn lại khi mạch trở nên vô tận là từ đâu đến?
:::

::: exercise exr:huc-triangles {level=3 kind=context}
Hãy cắt những hình tam giác ra khỏi một tấm gồm các hình lục giác, như ở @fig:huc-problem-graphene-edge. Hình thứ nhất là benzene, hình tiếp theo có 13 nguyên tử carbon và hình thứ ba có 22.

- *(a)* Đánh dấu sao cho chúng. Mỗi hình có bao nhiêu nguyên tử có sao và bao nhiêu nguyên tử không có sao?
- *(b)* Ít nhất bao nhiêu mức nằm ở $\alpha$? Bao nhiêu electron ở đó?
- *(c)* Bạn chờ đợi điều gì về các spin trong hình tam giác thứ ba?
- *(d)* Những electron này ở trên những nguyên tử nào, có sao hay không có sao? Hãy nhìn vào mép: mỗi cạnh của hình tam giác phô ra loại nguyên tử nào?
- *(e)* Phân tử có 22 nguyên tử được tạo ra và nhìn thấy lần đầu trên một bề mặt vào năm 2017 [@wikipediatriangulene2026]. Vì sao cho nó vào một cái lọ lại khó?
:::

::: figure fig:huc-problem-graphene-edge {fig=q1-12-problem-graphene-edge width=1}
Cho @exr:huc-triangles. Ba hình tam giác ghép từ các hình lục giác, có 6, 13 và 22 nguyên tử carbon. Các mép chạy theo hình chữ chi.
:::
