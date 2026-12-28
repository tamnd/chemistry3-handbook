---
title: Ước tính bỏ sót những gì
source: content/M2-solid-state-chemistry/06-what-holds-salt-together/04-what-the-estimate-leaves-out.md
source_hash: 0c584b4d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các đám mây đều hút nhau {#sec:hld-clouds}

Với muối nào trong số này, ước tính đơn giản cũng hụt vài phần trăm. Một sai lệch lúc nào cũng cùng dấu thì không phải là tình cờ. Còn thiếu một thứ gì đó biết hút.

Bạn biết lực hút này từ những nguyên tử không mang chút điện tích nào. Các electron của hai hàng xóm chuyển động và tránh nhau một chút. Từ đó có lực phân tán, thứ làm cho argon hoá lỏng khi lạnh. Các ion cũng có electron. Một ion chloride có số electron bằng một nguyên tử argon, và nó giữ chúng lỏng hơn. Vì vậy ở trong muối các đám mây cũng hút nhau, chloride với sodium và chloride với chloride.

Lực hút này giảm nhanh, theo luỹ thừa sáu của khoảng cách. Nó nhỏ. Năm 1933, Mayer tính ra rằng dù vậy nó vẫn lớn hơn nhiều so với điều người ta từng tin [@mayer1933].

## Bảng cân đối của muối {#sec:hld-balance}

Bây giờ mọi phần có thể vào chung một bảng tính. Chúng ta lấy các hằng số của lực đẩy và của các đám mây đã được lập cho muối và in trong một bài báo mở [@zykova2005]. Người ta chọn chúng sao cho mô hình cho ra đúng tinh thể, vậy đừng gọi kết quả là một dự báo. Phép cộng các phần trên mọi ion là do chúng tôi tự làm.

| Phần | kJ/mol | Lấy từ đâu |
| --- | --: | --- |
| lực hút của các điện tích | −861,0 | hằng số và khoảng cách |
| lực đẩy của các đám mây | +107,6 | một hàm mũ, từng hàng xóm một |
| lực hút của các đám mây | −24,3 | các số hạng có $1/d^6$ |
| chuyển động không bao giờ ngừng | +6,0 | chuyển động lượng tử ở 0 K |
| tổng | −772 | |
| từ chiếc thang làm từ nhiệt | −787 | nhiệt đo ở 25 °C |

::: figure fig:hld-four-parts {fig=m2-06-four-parts-of-the-energy width=1}
Bảng cân đối của muối. Thang bắt đầu từ −720, nên mũi tên thứ nhất bị cắt bớt. Các đám mây kéo tổng xuống dưới ước tính, còn chuyển động nâng nó lên một chút.
:::

Phần cuối cần đôi lời. Ngay cả ở độ không tuyệt đối, các ion cũng không bao giờ đứng yên. Phần chuyển động còn lại ấy có năng lượng $\tfrac98R\theta_\mathrm{D}$ cho mỗi mol nguyên tử (@eq:qui-zero-point). Một mol muối có hai mol ion, và nhiệt độ Debye của muối là 321 K [@lewis1967], tính ra 6,0 kJ/mol.

Tổng hụt 2 % so với chiếc thang. Lỗi tại mô hình hay tại phép so sánh? Cả hai đều có phần: chiếc thang không ứng với 0 K, còn các hằng số thì mang theo sai số của những phép đo đứng sau chúng. Chúng ta để ngỏ 2 % ấy, không gạt nó đi.

::: figure fig:hld-coulomb {fig=m2-06-error-coulomb-is-all width=1}
Hai bảng cân đối. Trong (a), lực hút của các điện tích được gọi là năng lượng mạng lưới, và nó sâu quá 9 %. Trong (b), có thêm các phần khác đi cùng.
:::

> **Bạn ít tin phần nào nhất?** Không phải lực hút: đó là hình học cộng với một khoảng cách đo được. Không phải chuyển động: nó nhỏ và đã đo. Chỗ yếu là lực đẩy và các đám mây. Có thể làm phần này lớn lên nếu cũng làm phần kia lớn lên, và nhìn vào tổng thì hầu như không thấy.

## Vì sao có caesium chloride {#sec:hld-caesium-chloride}

Bây giờ hãy trở lại khoảng hở ở @sec:hld-eight-should-win. Kiểu CsCl có hằng số tốt hơn một chút, và nó thua vì khoảng cách dài hơn. Các đám mây nói gì?

Trong kiểu CsCl, các hàng xóm thứ hai ở gần, chỉ xa gấp 1,155 lần khoảng cách ngắn nhất. Trong kiểu NaCl, chúng ở 1,414. Một lực có $1/d^6$ nhận ra điều đó. Nếu bạn cộng $1/d^6$ trên mọi hàng xóm, lấy hàng xóm gần nhất làm đơn vị, thì kiểu NaCl cho 8,4 và kiểu CsCl cho 12,3. Gần gấp rưỡi!

Với sodium chloride thì chừng ấy chưa đủ. Với các hằng số của nó, các đám mây sẽ cho −33 thay vì −24 kJ/mol, mà phần thiệt trong mô hình đơn giản của chúng ta là hơn 20. Nhưng ion caesium và ion iodide có những đám mây to và mềm với nhiều electron. Ở đó các đám mây hút mạnh hơn nhiều, và chúng làm cán cân nghiêng sang phía kia. Đó là cách Mayer giải thích kiểu của $\ce{CsCl}$, $\ce{CsBr}$ và $\ce{CsI}$ [@mayer1933].

Vậy một phần chỉ bằng 3 % của năng lượng quyết định cả hình mẫu. Giống như trong một cuộc bầu cử: các đảng lớn ngang phiếu nhau, và đảng nhỏ quyết định.

Còn một cách thứ hai để làm nghiêng cán cân. Hãy nén. Ở khoảng 27 đến 30 GPa, muối ăn chuyển sang kiểu CsCl, và thể tích của nó giảm khoảng 5 % [@badin2021; @rastogi2022]. Áp suất trả công cho thể tích nhỏ. Bạn có thể tự ước tính áp suất này ở @exr:hld-squeeze-into-eight.

::: check chk:what-the-estimate-leaves-out
1. Với $\ce{LiF}$ ở 201,4 pm, các phần là: lực hút −1205,6, lực đẩy +181,4, các đám mây −19,0 kJ/mol [@devereux2026]. Tổng là bao nhiêu, và nó cách số 1046 của chiếc thang bao xa, khi chưa cộng chuyển động?
2. Ion lithium có hai electron, còn ion iodide có 54. Bạn nghĩ muối nào sẽ có phần của các đám mây lớn nhất, $\ce{LiF}$ hay $\ce{CsI}$?
:::
