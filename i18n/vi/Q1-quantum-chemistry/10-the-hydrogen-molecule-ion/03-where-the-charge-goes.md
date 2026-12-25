---
title: Điện tích đi đâu
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/03-where-the-charge-goes.md
source_hash: 76a21eb0
translator: agent:vi-2026-12
reviewed_by: ""
---

Hàm sóng có hai dấu, còn đám mây thì không có dấu nào. Trong mục này ta bỏ các dấu lại phía sau. Ta lấy bình phương và hỏi một câu: so với hai nguyên tử, bây giờ chỗ nào có nhiều electron hơn, và chỗ nào có ít hơn?

## Cách đọc bản đồ của một đám mây {#sec:ion-reading-a-map}

Đám mây choán đầy không gian, còn tờ giấy thì phẳng. Vậy ta cắt phân tử bằng một mặt phẳng qua cả hai proton, rồi ghi mật độ ở mỗi chỗ của mặt phẳng. Sau đó ta nối những chỗ có mật độ bằng nhau bằng một đường, như bản đồ vùng núi nối những chỗ cao bằng nhau.

::: figure fig:ion-contours {fig=q1-10-contour-map-explained width=1}
Từ ngọn đồi đến các đường. Trên: mật độ của tổng dọc theo đường thẳng qua hai proton. Dưới: cũng đám mây ấy trên mặt phẳng, với một đường cho mỗi độ cao được đánh dấu ở trên. Hai đường kề nhau khác nhau một thừa số hai. Ra ngoài nữa, các đường tiếp tục với cùng bước ấy.
:::

@fig:ion-contours cho thấy cả hai cách nhìn. Hai thói quen giúp bạn đọc một bản đồ như thế.

*Hãy hỏi bước giữa hai đường là bao nhiêu.* Ở đây, mỗi đường có mật độ bằng một nửa đường ngay phía trong nó. Nếu các bước bằng nhau, bạn sẽ thấy các đường chen chúc ở hai proton và không có đường nào ở ngoài.

*Hãy tìm những chỗ nhọn.* Mật độ có một đỉnh ở mỗi proton, và hai đỉnh ấy là những chỗ cao nhất của cả bản đồ. Chỗ chính giữa hai proton là một cái đèo giữa hai ngọn núi, và không bao giờ là một đỉnh núi.

::: figure fig:ion-maps {fig=q1-10-maps-of-sum-and-difference width=1}
Bản đồ của tổng và của hiệu ở 131,9 pm, khoảng cách tốt nhất của hai hàm giữ nguyên. Các đường ở hai bản đồ ứng với cùng những giá trị. Đường nét đứt ở bên phải là mặt phẳng mà ở đó hiệu không có chút mật độ nào.
:::

@fig:ion-maps có bản đồ của cả hai trạng thái. Bản đồ bên trái là một đám mây có hai đỉnh. Bản đồ bên phải là hai đám mây tránh xa chỗ giữa. Chỉ nhìn một cái, bạn có thể tin rằng mình thấy toàn bộ câu chuyện ở đây. Vậy ta hãy đếm.

## Đếm electron {#sec:ion-count-the-charge}

Vật để so sánh công bằng không phải là một nguyên tử hydrogen. Electron của $\ce{H2+}$ thuộc về hai proton, nên ta so nó với *một nửa* nguyên tử ở mỗi proton, ở cùng khoảng cách. Đó là cái bạn sẽ có nếu electron ở A trong một nửa thời gian và ở B trong nửa còn lại, và không có gì được dùng chung.

::: example ex:ion-charge-between (Giữa hai mặt phẳng)
*Đặt một mặt phẳng qua mỗi proton,* vuông góc với đường thẳng nối chúng. Bao nhiêu phần của electron ở giữa hai mặt phẳng? Khoảng cách là 131,9 pm.

| Đám mây | Giữa hai mặt phẳng | Ở chính giữa, trên một bohr khối | Ở một proton, trên một bohr khối |
| --- | --: | --: | --: |
| một nửa của mỗi nguyên tử | 0,488 | 0,026 | 0,160 |
| tổng | 0,552 | 0,036 | 0,128 |
| hiệu | 0,316 | 0 | 0,248 |

*Đọc cột thứ nhất.* Mỗi phía của proton có một nửa của nguyên tử tự do. Hai nửa phía trong của hai nửa nguyên tử đáng lẽ cho 0,50, nhưng một ít của mỗi cái đuôi vươn qua mặt phẳng bên kia. Với tổng, tỉ lệ ở giữa hai mặt phẳng tăng từ 0,49 lên 0,55. *Đó là một thay đổi nhỏ.* Sáu phần trăm của electron đã đi vào phía trong.

*Chỗ chính giữa.* Ở đó, mật độ của tổng lớn hơn $2/(1 + S) = 1{,}37$ lần. Trong Tập P1, thừa số này là 1,26 ở một khoảng cách ngắn hơn (@ex:mag-in-the-middle).
:::

::: example ex:ion-density-at-the-nucleus (Nó từ đâu đến?)
*Ở một proton,* mật độ của một nguyên tử hydrogen bình thường là $1/\pi = 0{,}318$. Một nửa của nó là 0,159, và cái đuôi của nửa kia thêm vào 0,001. Tổng có
$$ \psi_+^2 = \frac{(1 + \mathrm{e}^{-R})^2}{2\pi\,(1 + S)} = \frac{\qty{1.0827}{}^2}{2\pi \times \qty{1.4597}{}} = \qty{0.128}{}. $$

Vậy mật độ ở mỗi proton đã *giảm* một phần năm. Diện tích dưới bình phương phải giữ nguyên bằng một. Chỗ giữa được bao nhiêu thì những chỗ khác phải nhường bấy nhiêu. Đó là những chỗ gần hai proton và những chỗ ở phía sau chúng.
:::

::: figure fig:ion-difference-map {fig=q1-10-difference-map width=1}
Tổng trừ đi một nửa của mỗi nguyên tử, ở 131,9 pm. Nét liền, tím đỏ: nhiều electron hơn trước. Nét đứt, xám: ít hơn. Phần mất nhiều nhất ở ngay hai proton.
:::

@fig:ion-difference-map cho thấy tất cả cùng một lúc. Cộng mọi thứ ở bên trong các nét liền, bạn được 0,076. Vậy 8 phần trăm của một electron đã dời chỗ khi hai nguyên tử giữ nguyên bắt đầu dùng chung nó.

Hãy nhớ nó dời đi *từ* đâu. Xét về lực hút thì chỗ ngay tại proton là chỗ tốt nhất trong cả phân tử. Ở chính giữa, electron cách cả hai proton 1,25 bohr. Ở đó nó có $-2/1{,}25 = -1{,}6$ hartree. Ở chỗ cách một proton nửa bohr và cách proton kia hai bohr, nó có $-2 - 0{,}5 = -2{,}5$ hartree. Electron nào đi vào giữa là đi *lên dốc*, rời xa các điện tích dương. Bây giờ bạn thấy vì sao câu "electron ngồi giữa hai hạt nhân, và ở đó nó được lợi nhất" không thể là lí do của liên kết. Phải có thứ khác trả giá cho cuộc leo dốc.

::: figure fig:ion-cut {fig=q1-10-cut-through-the-map width=1 interactive=cut-through-the-map}
Hãy chọn một đường cắt ngang bản đồ và xem mật độ dọc theo nó. Nét liền là tổng, còn nét đứt là một nửa của mỗi nguyên tử.
:::

Với @fig:ion-cut, bạn có thể đi xuyên qua đám mây. Ở giữa, đường nét liền cao hơn ở mọi chỗ. Ra xa hơn, đường nét đứt vượt lên trên nó ở gần trục. Hãy tìm vị trí mà trên đó hai đường có cùng lượng electron.

Đám mây của tổng vẫn chỉ là một phỏng đoán. Đám mây chính xác đi xa hơn theo cùng hướng ấy. Ở cùng khoảng cách, nó có 0,654 phần của electron ở giữa hai mặt phẳng, và 0,18 phần của một electron đã dời chỗ. Cuối chương ta sẽ trở lại với sự khác nhau này, vì đó là phần mà phỏng đoán của chúng ta còn thiếu.

::: figure fig:ion-check-map {fig=q1-10-check-map width=1}
Cho câu 1 của phần tự kiểm tra. Ba bản đồ có các đường ứng với cùng những giá trị.
:::

::: check chk:where-the-charge-goes
1. Trong @fig:ion-check-map, một bản đồ là tổng, một là hiệu, và một là một nửa của mỗi nguyên tử. Cái nào là cái nào? Hãy nói bạn đã nhìn vào đâu.
2. Hiệu chỉ có 0,316 phần của electron ở giữa hai mặt phẳng. Phần còn lại ở đâu?
3. Ở một proton, hiệu có mật độ *cao hơn* một nửa của mỗi nguyên tử. Sao có thể như thế, nếu trạng thái này phá vỡ liên kết?
4. Một bản đồ trong tạp chí có các bước bằng nhau giữa các đường, và ở gần các hạt nhân có một vệt đen. Vệt đen ấy là gì?
:::

Điện tích đi vào giữa và leo lên một ngọn đồi trên đường đi. Ai trả giá?
