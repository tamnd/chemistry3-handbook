---
title: Ba con số và nhiều nút
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/04-three-numbers-and-many-nodes.md
source_hash: 2855974a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một trạng thái của hydrogen có một cái tên dài với ba con số. Nhưng bạn đọc được cả ba từ một hình vẽ, nếu biết phải đếm cái gì. Hãy đếm những chỗ mà hàm *không có gì*.

## Hai loại nút {#sec:hat-two-kinds}

Hàm là một tích, $R(r)\,Y(\theta, \varphi)$. Một tích bằng không khi một trong các thừa số của nó bằng không. Vậy có hai loại nút (@fig:hat-nodes-as-surfaces).

- *Nút ở một khoảng cách.* Ở đâu $R(r)$ bằng không thì hàm bằng không theo mọi hướng. Nút ấy là một mặt cầu quanh hạt nhân.
- *Nút ở một hướng.* Ở đâu $Y$ bằng không thì hàm bằng không ở mọi khoảng cách. Nút ấy đi qua hạt nhân. Nó là một mặt phẳng, hoặc một cặp mặt nón như ở $\mathrm{d}_{z^2}$.

::: figure fig:hat-nodes-as-surfaces {fig=q1-05-nodes-as-surfaces width=1}
Các mặt mà ở đó hàm bằng không, với 2s, $2\mathrm{p}_z$, $3\mathrm{p}_z$, $3\mathrm{d}_{xz}$ và $3\mathrm{d}_{z^2}$. Mặt cầu đến từ khoảng cách, mặt phẳng và mặt nón đến từ hướng.
:::

Có bao nhiêu nút? Câu trả lời đã nằm trong mục trước. Hàm $u$ là cái đuôi $\mathrm{e}^{-\kappa r}$ nhân với một tổng các luỹ thừa từ $r^{\ell+1}$ đến $r^n$. Đưa $r^{\ell+1}$ ra ngoài thì còn lại một đa thức bậc $n - \ell - 1$. Nó bằng không ở nhiều nhất $n - \ell - 1$ chỗ, và ở đây nó bằng không ở đúng chừng ấy chỗ. Hướng cho thêm $\ell$ nút (@sec:hat-what-they-count).

::: law law:hat-nodes (Đếm nút) {lean="none: đếm các chỗ bằng không, phần dẫn ra có trong bài"}
Một trạng thái của hydrogen có các số $n$ và $\ell$ thì có $n - \ell - 1$ nút tròn và $\ell$ nút đi qua hạt nhân. Tất cả là $n - 1$ nút.
:::

Quy tắc này đúng cho các hàm đứng yên, có $\cos$ và $\sin$. Một hàm quay, có $\mathrm{e}^{\mathrm{i}m_\ell\varphi}$, thì không có mặt phẳng nút nào đi qua trục. Thay vào đó, pha của nó chạy vòng quanh.

::: figure fig:hat-node-count-table {fig=q1-05-node-count-table width=0.95}
Hai loại nút của sáu trạng thái đầu tiên. Một cái vòng tô kín là một nút tròn, một đường thẳng là một nút đi qua hạt nhân. Mỗi mức có nhiều hơn mức bên dưới một nút.
:::

::: example ex:hat-find-nodes (Các nút của 3s, 3p và 3d ở đâu?)
Hãy lấy các ngoặc trong bảng ở @sec:hat-all-levels, với $x = r/a_0$.

- *3s.* Cái ngoặc là $1 - \frac23x + \frac2{27}x^2$. Nó bằng không khi $x = \frac{9 \pm 3\sqrt3}{2}$, tức là 1,90 và 7,10. Vậy có hai mặt cầu, ở 101 và 376 pm.
- *3p.* Cái ngoặc là $x - \frac16x^2$. Nó bằng không khi $x = 6$, một mặt cầu ở 318 pm. (Nó cũng bằng không khi $x = 0$, nhưng đó là mặt phẳng đi qua hạt nhân và đã được đếm ở đó.)
- *3d.* Hàm $x^2\mathrm{e}^{-x/3}$ không có nút nào ở một khoảng cách. Cả hai nút là mặt phẳng, hoặc là một cặp mặt nón.

Mỗi trạng thái trong ba trạng thái này có hai nút.
:::

## Vì sao mức thấp nhất không có nút {#sec:hat-why-none}

Nhiều nút hơn thì mức cao hơn: trong cái hộp, trên lò xo và trên vòng tròn đều thế, và ở đây cũng thế. Một hàm đi từ dương sang âm thì phải cong nhiều hơn, mà cong là năng lượng chuyển động. Trạng thái thấp nhất của một electron không có nút nào, trong mọi bài toán của cuốn sách này.

Trong nguyên tử, một nút tròn và một nút đi qua hạt nhân có giá như nhau. Đó là điều bất ngờ của @sec:hat-three-ladders, nói bằng lời khác. Hai loại nút không có gì chung, một loại thuộc về việc đi ra đi vào, loại kia thuộc về việc đi vòng quanh. Lực hút với $1/r$ cho chúng cùng một giá.

## Cắt qua một đám mây {#sec:hat-slice}

Đám mây giấu bên trong của nó. Vậy hãy cắt nó ra. @fig:hat-slice-through-a-cloud có ba trạng thái của mức thứ ba với một vết cắt đi qua hạt nhân. Trên trang web, bạn có thể đưa vết cắt ra xa chính giữa và xem hoa văn thay đổi thế nào. Trong mọi vết cắt gặp nó, một nút tròn trông như một cái vòng. Cái vòng nhỏ dần rồi biến mất, như một lát hành khi cắt gần đến đầu củ. Một mặt phẳng thì vẫn là một đường thẳng.

::: figure fig:hat-slice-through-a-cloud {fig=q1-05-slice-through-a-cloud width=1 interactive=slice-through-a-cloud}
Vết cắt qua 3s, $3\mathrm{p}_z$ và $3\mathrm{d}_{xz}$ của hydrogen. Xanh lam là dương và cam là âm, và màu đậm nghĩa là giá trị của hàm lớn. Các đường nét đứt là nút.
:::

## Mười sáu trạng thái và các hình vuông {#sec:hat-count-states}

Một mức có bao nhiêu trạng thái? Với mỗi $\ell$ từ 0 đến $n - 1$ có $2\ell + 1$ hàm của hướng. Tổng của $n$ số lẻ đầu tiên là $n^2$. P1 có hình vẽ cho thấy vì sao (@der:orb-count). Vậy bốn mức đầu tiên có 1, 4, 9 và 16 trạng thái (@fig:hat-sixteen-states).

::: figure fig:hat-sixteen-states {fig=q1-05-sixteen-states width=0.95}
Các trạng thái của bốn mức đầu tiên. Trong mỗi hình vuông, các ô có cùng một chữ thuộc về một $\ell$, mỗi $m_\ell$ có một ô. Với hai spin, các con số thành 2, 8, 18 và 32.
:::

Các số 2, 8, 18 và 32 là độ dài của những lớp electron làm nên bảng tuần hoàn. Chúng gấp đôi các số chính phương, vì electron có một spin với hai giá trị. Đó là đề tài của chương sau. Cái ta có ở đây là phần lớn hơn của khuôn mẫu, và nó đến từ một sóng phải vừa quanh một điểm.

## Đã có ai nhìn thấy một nút chưa? {#sec:hat-seen-node}

Suốt một thời gian dài, các nút của nguyên tử chỉ là chuyện trên giấy. Năm 2013, một nhóm có phòng thí nghiệm ở Amsterdam đặt các nguyên tử hydrogen vào một điện trường 808 V/cm. Ánh sáng laser nâng electron lên những trạng thái ở gần $n = 30$, cao đến mức điện trường kéo được nó ra. Các electron bay nửa mét đến một máy dò, và ở đó nhóm nghiên cứu gom được một bức hình, chấm này đến chấm khác [@stodolna2013].

Trong một điện trường, hướng và khoảng cách không còn là các chữ thích hợp. Người ta dùng những tổng khác của $n^2$ trạng thái thuộc một mức, và một trong các số của chúng, $n_1$, đếm các nút dọc theo một trong các chữ mới. Bức hình có những cái vòng với các vòng tối ở giữa. Với $n_1$ = 0, 1, 2 và 3, nó không có vòng tối nào, rồi có một, hai và ba vòng tối. @exr:hat-rings-on-a-screen để bạn tự đếm.

Người ta không chụp ảnh chính các nguyên tử. Thứ đến được máy dò là sóng của những electron đã rời nguyên tử, và sóng này mang theo đúng số nút ấy. Nhóm nghiên cứu nói rõ điều đó ngay trong những dòng đầu, và một bài tường thuật tốt cũng nên nói như vậy.

::: check chk:hat-nodes
1. 5d có mấy nút, và mấy nút trong đó là mặt cầu?
2. Hãy gọi tên trạng thái trong mỗi vết cắt của @fig:hat-check-nodes. Vết cắt nào cũng đi qua hạt nhân, và không trạng thái nào ở trên $n = 3$.
3. Những trạng thái nào của hydrogen không có nút tròn? Hãy nêu một quy tắc.
4. Có trạng thái nào với $n = 4$ mà có bốn nút không? Với $n = 4$ mà không có nút nào đi qua hạt nhân?
:::

::: figure fig:hat-check-nodes {fig=q1-05-check-nodes width=1}
Dành cho câu hỏi thứ hai. Ba vết cắt, tất cả trên cùng một thang đo.
:::
