---
title: Những vạch thiếu
source: content/M2-solid-state-chemistry/05-reading-a-structure/04-lines-that-are-missing.md
source_hash: b818aba4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mặt phẳng ở giữa các mặt phẳng {#sec:pdr-planes-between}

Hãy nhìn muối theo hai hướng. Trước hết lấy các mặt phẳng (200). Mặt phẳng nào cũng có ion sodium và ion chloride nằm cạnh nhau. Mọi mặt phẳng đều giống nhau, và ở góc của vạch 200 tất cả cùng nhịp. Mọi thứ cộng lại.

Bây giờ lấy hướng của (111), từ đỉnh này sang đỉnh đối diện. Ở đây các mặt phẳng thay phiên nhau: một mặt chỉ có ion chloride, mặt kế tiếp chỉ có ion sodium. Khoảng cách $d_{111}$ là từ một mặt phẳng chloride đến mặt phẳng chloride kế tiếp. Mặt phẳng sodium nằm chính giữa. Vậy sóng của nó trễ nửa sóng, và nó tác động *ngược lại* chloride.

::: figure fig:pdr-two-waves-in-step {fig=m2-05-two-waves-in-step width=1}
Muối nhìn từ bên cạnh. Ở (a), cả hai loại ion nằm trong mỗi mặt phẳng, và các sóng cộng lại. Ở (b), các mặt phẳng $\ce{Cl-}$ và $\ce{Na+}$ thay phiên nhau, và các sóng tác động ngược nhau. Còn lại một sóng nhỏ, vì $\ce{Cl-}$ có nhiều electron hơn.
:::

Chính các electron hắt tia X trở lại. Ion $\ce{Cl-}$ có 18 electron và $\ce{Na+}$ có 10. Ở (200) chúng được cộng vào nhau, và ở (111) thì lấy số này trừ số kia. Đó là toàn bộ ý tưởng của mục này. Phần còn lại là việc ghi sổ.

## Tới và lui: các mũi tên trong ô mạng {#sec:pdr-two-arrows}

Ta cần một quy tắc ghi sổ cho bất kì nguyên tử nào ở bất kì chỗ nào. Hãy lấy các mặt phẳng $(hkl)$ và một nguyên tử ở chỗ $(x, y, z)$, viết thành phân số của các cạnh. Từ một mặt phẳng đến mặt phẳng kế tiếp, sóng đi hết một vòng trọn. Con số
$$ hx + ky + lz $$
cho biết nguyên tử cách mặt phẳng qua đỉnh gốc bao nhiêu vòng. Nếu là số nguyên thì nguyên tử nằm trên một mặt phẳng, và sóng của nó cùng nhịp. Nếu là số nguyên cộng một nửa thì nó nằm chính giữa hai mặt phẳng, và sóng của nó lộn ngược.

Côsin của góc quay làm việc này cho ta. Nó bằng $+1$ khi cùng nhịp, $-1$ khi lộn ngược, và 0 ở một phần tư vòng.

::: definition def:pdr-structure-factor (Thừa số cấu trúc) {lean="none: một định nghĩa; tổng này cộng các sóng của những nguyên tử"}
**Thừa số cấu trúc** của các mặt phẳng $hkl$ là tổng các sóng của mọi nguyên tử trong một ô mạng, mỗi sóng có độ lớn và độ trễ của nó. Khi ô mạng có tâm đối xứng ở đỉnh, tức là với mỗi nguyên tử ở $(x,y,z)$ có một nguyên tử như thế ở $(-x,-y,-z)$, nó là
$$ F_{hkl} = \sum_j f_j \cos 2\pi(hx_j + ky_j + lz_j). $$ {#eq:pdr-structure-factor}
Tổng lấy qua mọi nguyên tử $j$ của một ô mạng. Số $f_j$ cho biết nguyên tử tán xạ mạnh đến đâu, đếm bằng electron.
:::

Nếu không có tâm đối xứng như thế thì có thêm một tổng thứ hai với các sin, và hai tổng ghép với nhau như hai cạnh góc vuông của một tam giác. Chúng tôi để việc đó cho tập về tinh thể, A6. Ở chất lỏng có một đường cong mang tên gần giống, $S(Q)$, trong @sec:rdf-way-back. Đó là một thứ khác: nó tả các nguyên tử trong chất lỏng giữ khoảng cách với nhau ra sao, và nó không có các số $hkl$.

Đầu dò không thấy $F$. Nó đếm tia, và số tia đi theo bình phương, $F^2$. Vậy dấu trừ bị mất, và một phần thông tin mất theo. Chỗ mất ấy gọi là "bài toán pha", và A6 phải sống với nó.

::: derivation der:pdr-salt (Hai loại vạch của muối) {lean="none: một tổng của tám côsin bằng cộng hoặc trừ một"}
Một ô mạng của muối có bốn $\ce{Cl-}$ ở $(0,0,0)$, $(\tfrac12,\tfrac12,0)$, $(\tfrac12,0,\tfrac12)$ và $(0,\tfrac12,\tfrac12)$, và bốn $\ce{Na+}$ ở những chỗ ấy dời đi $(\tfrac12,0,0)$.

*Bốn chỗ của một loại.* Với $\ce{Cl-}$, các số $hx+ky+lz$ là $0$, $\tfrac{h+k}{2}$, $\tfrac{h+l}{2}$ và $\tfrac{k+l}{2}$. Nếu $h$, $k$ và $l$ đều chẵn hoặc đều lẻ thì đó là các số nguyên. Cả bốn côsin là $+1$, và tổng là $4f_-$. Nếu chẵn lẻ lẫn lộn thì hai côsin là $+1$ và hai là $-1$, và tổng là 0.

*Loại kia.* Dời một ion đi nửa cạnh thì thêm $h/2$ vòng. Với $h$ chẵn, không có gì thay đổi. Với $h$ lẻ, cả bốn sóng lộn ngược. Vậy
$$ F_{hkl} = \begin{cases} 4(f_- + f_+) & h, k, l \text{ đều chẵn,}\\ 4(f_- - f_+) & h, k, l \text{ đều lẻ,}\\ 0 & \text{lẫn lộn.} \end{cases} $$ {#eq:pdr-salt}
:::

::: figure fig:pdr-sum-in-the-cell {fig=m2-05-sum-in-the-cell width=1}
Tổng ấy vẽ bằng mũi tên, mỗi ion của ô mạng một mũi tên, dài theo số electron của nó. Tới và tới cho 112. Tới và lui cho 32 ở muối, và không còn gì ở potassium chloride.
:::

::: example ex:pdr-electrons (Một vạch lẻ yếu đến đâu?)
Lấy số electron làm $f$: 10 cho $\ce{Na+}$, 18 cho $\ce{Cl-}$ và 18 cho $\ce{K+}$. Tính cho một chồng mặt phẳng, vạch lẻ của muối mạnh bao nhiêu so với vạch chẵn?
$$ \left(\frac{4(18 - 10)}{4(18 + 10)}\right)^2 = \left(\frac{8}{28}\right)^2 = \qty{0.082}{}. $$
Đó là 8 %. Với $\ce{KCl}$ thì là $(0/36)^2 = 0$. Các vạch lẻ biến mất.
:::

Câu trả lời cho câu hỏi mở đầu là đây. Bột B là potassium chloride. Nó có cùng cấu trúc với muối, nhưng hai ion của nó có cùng số electron, và với tia X thì chúng trông giống nhau.

::: figure fig:pdr-slide-the-second-ion {fig=m2-05-slide-the-second-ion width=1 interactive=slide-the-second-ion}
Một vạch lẻ mạnh đến đâu khi bạn của $\ce{Cl-}$ có nhiều hay ít electron hơn. Ba chấm là những ion thật, và đường cong là $\bigl(\tfrac{18-n}{18+n}\bigr)^2$. Hãy thay đổi số electron và xem các vạch lẻ mất đi rồi trở lại.
:::

## Giống một khối lập phương đơn giản {#sec:pdr-like-a-simple-cube}

Bây giờ đến dự đoán của bạn. Cho mọi ion của muối bằng nhau. Các vạch lẻ biến mất, chỉ các vạch chẵn ở lại. Trong năm vạch dưới 60° còn ba: 200, 220 và 222.

Hãy nhìn những gì còn lại. Tổng các bình phương là 4, 8, 12, 16. Chia cho 4 thì thành 1, 2, 3, 4. Đó là dãy của một khối lập phương *đơn giản* có cạnh bằng một nửa. Và đúng là như thế: tám quả bóng bằng nhau ở những chỗ này đứng ở đỉnh của những khối lập phương nhỏ cạnh $a/2$. Giản đồ không nói dối. Nó tả chất rắn như tia X nhìn thấy.

Vậy hai tinh thể của Bragg có cùng một cấu trúc, và cái hình đơn giản hơn là do các ion chứ không phải do cách sắp xếp. Về sau ông kể rằng chính cặp này đã dẫn ông đến cấu trúc của cả hai [@bragg1922; @bragg1913].

::: example ex:pdr-kcl (Hai vạch của potassium chloride)
Cạnh của $\ce{KCl}$ là 629,31 pm ở 25 °C [@swanson1953a]. Với tia 154,06 pm, vạch 200 phải đứng ở 28,34° và vạch 220 ở 40,51°. Bảng có 28,35° và 40,53°, tính từ các khoảng cách của nó.

Nếu không biết cấu trúc, bạn sẽ gọi hai vạch này là 100 và 110 của một khối lập phương đơn giản có cạnh 314,7 pm. Cái nào đúng? Khối lượng riêng quyết định. Khối nhỏ chỉ có chỗ cho một ion, nên khối này sẽ chứa $\ce{K+}$ và khối bên cạnh chứa $\ce{Cl-}$. Một cái hộp không lần nào cũng như lần nào thì không phải là ô mạng.
:::

## Thiếu có lí do, thiếu do tình cờ {#sec:pdr-missing-for-a-reason}

Vậy là có hai kiểu im lặng. Vạch 100 của muối thiếu vì các sóng của những ion *bằng nhau* triệt tiêu nhau. Nó sẽ thiếu với bất kì ion nào, có bao nhiêu electron cũng vậy, miễn là chúng nằm trên một mạng tâm mặt. Vạch 111 của potassium chloride thiếu vì hai ion *khác nhau* tình cờ to bằng nhau đối với tia X.

::: definition def:pdr-systematic-absence (Sự tắt hệ thống) {lean="none: một định nghĩa; các tổng nằm trong bài viết quanh nó"}
**Sự tắt hệ thống** là một nhóm vạch phải thiếu ở mọi chất rắn có một mạng nhất định, dù các nguyên tử của nó là gì. Các mặt trượt và các trục xoắn cũng có những nhóm như thế.
:::

Các quy tắc ở @sec:pdr-squares-that-add thuộc loại này, và bây giờ mỗi quy tắc chỉ là một dòng tính.

- *Tâm khối.* Hai nguyên tử bằng nhau, ở $(0,0,0)$ và $(\tfrac12,\tfrac12,\tfrac12)$. Nguyên tử thứ hai trễ $\tfrac{h+k+l}{2}$ vòng. Với tổng lẻ thì nó lộn ngược, và $F = f - f = 0$.
- *Tâm mặt.* Bốn nguyên tử bằng nhau. Khi chẵn lẻ lẫn lộn thì hai chống lại hai, và $F = 0$.

Sự tắt hệ thống nói về cách sắp xếp, và nó chính xác. Sự thiếu do tình cờ nói về các nguyên tử, và nó chỉ đúng đến mức mà sự tình cờ cho phép.

::: check chk:lines-that-are-missing
Ở nhiệt độ phòng, sắt có mạng tâm khối. Trong sáu vạch ở @fig:pdr-check-which-is-gone, nó có những vạch nào? Các mặt phẳng (100) thì khối lập phương nào cũng có. Vì sao chúng không cho vạch?
:::

::: figure fig:pdr-check-which-is-gone {fig=m2-05-check-which-is-gone width=1}
Dùng cho @chk:lines-that-are-missing.
:::

## So với phép đo {#sec:pdr-against-measurement}

Các cường độ trong bảng có khớp không? Theo cách đếm electron thì mọi vạch chẵn của muối mạnh như nhau. Bảng nói khác: 200 có 100, 220 có 55, 222 có 15 [@swanson1953]. Còn thiếu ba điều.

1. *Số bản sao.* Khối lập phương có 6 mặt phẳng loại (200) nếu đếm cả hai phía, 12 loại (220) và 8 loại (111). Trong một thứ bột, tất cả rơi vào cùng một vòng, nên càng nhiều bản sao thì vạch càng mạnh.
2. *Độ lớn của ion.* Các electron của nó không nằm ở một điểm. Ở góc lớn, sóng từ hai phía của cùng một ion lệch nhịp với nhau. Vậy $f$ giảm khi góc tăng.
3. *Chính cái góc.* Vòng ở góc nhỏ thì nhỏ, và các tia của nó dồn sát nhau; còn có một thừa số do hướng dao động của tia X. Cả hai cùng nhân cường độ với $(1+\cos^2 2\theta)/(\sin^2\theta\cos\theta)$.

::: figure fig:pdr-fall-with-angle {fig=m2-05-fall-with-angle width=1}
Ở mỗi góc, một ion trông như có bao nhiêu electron, với tia 154,06 pm. Ở 0° là con số đầy đủ. Các đường cong lấy từ một công thức đã công bố [@waasmaier1995].
:::

Hãy nhìn hai đường cong ở trên. $\ce{K+}$ và $\ce{Cl-}$ đều bắt đầu từ 18. Nhưng potassium có 19 proton và chlorine có 17, nên $\ce{K+}$ giữ các electron của nó chặt hơn và gần hơn. Ở 24,5°, chỗ vạch 111 của $\ce{KCl}$ phải đứng, hai đường cong không còn bằng nhau nữa. Sự tình cờ ấy không hoàn hảo.

::: figure fig:pdr-salt-against-potash {fig=m2-05-salt-against-potash width=1}
Các vạch tính được của cả hai muối. Các chấm đen là cường độ đo được, trong đó vạch mạnh nhất là 100 [@swanson1953; @swanson1953a]. Thang bên trái là cường độ, còn độ cao đi theo căn bậc hai của nó.
:::

| Vạch | $\ce{NaCl}$, đếm electron | $\ce{NaCl}$, tính đầy đủ | $\ce{NaCl}$, đo được | $\ce{KCl}$, tính đầy đủ | $\ce{KCl}$, đo được |
| --- | --: | --: | --: | --: | --: |
| 111 | 15 | 8,5 | 13 | 0,5 | không có |
| 200 | 100 | 100 | 100 | 100 | 100 |
| 220 | 90 | 65 | 55 | 67 | 59 |
| 311 | 10 | 1,9 | 2 | 0,4 | không có |
| 222 | 37 | 21 | 15 | 22 | 23 |

Cột thứ hai đã có số bản sao và thừa số của góc, nhưng nó lấy 10 và 18 electron ở mọi góc. Nó cho quá nhiều với 220, 311 và 222. Phép tính đầy đủ đến gần hơn ở ba vạch này. Nó vẫn quá cao ở phần lớn các vạch, vì chúng tôi bỏ qua việc các ion dao động quanh chỗ của mình. Hai người đo cùng một chất rắn cũng cho kết quả khác nhau, đôi khi khác nhiều. Vậy hãy dùng cường độ như "mạnh", "yếu" hoặc "không có", chứ đừng dùng đến hai chữ số.

Và hãy nhìn cột thứ năm. Các vạch lẻ của $\ce{KCl}$ *không* bằng 0. Chúng bằng nửa phần trăm vạch mạnh nhất. Những người năm 1953 không ghi chúng, và điều đó không mâu thuẫn: họ ghi cường độ bằng số phần trăm nguyên. Một vạch quá yếu để thấy được không giống một vạch không thể có.
