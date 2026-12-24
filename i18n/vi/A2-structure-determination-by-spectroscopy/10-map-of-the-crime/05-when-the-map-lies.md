---
title: Khi tấm bản đồ nói dối
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/05-when-the-map-lies.md
source_hash: 8dae92be
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tấm bản đồ do một cái máy làm ra, và người ta đã bảo máy phải chờ cái gì. Nó có thể cho thấy đốm ở chỗ không có sợi chỉ nào, và nó có thể im lặng ở chỗ có một sợi. Mọi ví dụ trong mục này lấy từ hai tệp đo được.

## Một đốm của một liên kết lọt qua {#sec:crs-one-bond}

HMBC dành cho những tương tác nhỏ, và máy cố bỏ những tương tác lớn đi. Với một tín hiệu cao như tín hiệu này thì máy không làm được. Hãy nhìn lại dải của $\ce{CH3}$ ở 1,28, ngang tầm nguyên tử carbon của *chính nó*, G ở 27,9.

::: figure fig:crs-slips-through {fig=a2-10-one-bond-slips-through width=1}
Hai đốm ngang tầm G, mỗi đốm ở một bên của tín hiệu proton, và không có gì ngay dưới tín hiệu. Khoảng cách giữa chúng là 126 Hz, và đó là tương tác qua một liên kết. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ các đường từ tệp số liệu thô.
:::

Có hai đốm, ở 1,407 và ở 1,155, và tín hiệu proton ở 1,28 đứng chính giữa chúng, nơi tấm bản đồ trống không. Hãy nhân khoảng cách với tần số: $0{,}252 \times 499{,}8 = 126$ Hz. Chỉ có tương tác qua một liên kết mới lớn như vậy. Trong bản đồ HSQC, máy đẩy các nguyên tử carbon trong lúc lắng nghe, và hai nửa chập lại làm một. Trong HMBC, máy không làm thế, nên cặp đốm vẫn còn.

Quy tắc thì dễ: *một cặp đốm ở bên trái và bên phải một tín hiệu, cách nhau từ 120 đến 180 Hz, là một liên kết.* Chỉ hydrogen ở đầu một liên kết ba, trên $\ce{C#C}$, mới có cặp rộng hơn, khoảng 250 Hz. Mối nguy nằm ở một nửa của cặp. Nếu nửa ấy rơi gần một tín hiệu proton khác, sẽ có người tưởng nó là đốm của tín hiệu đó.

## Bốn liên kết, và hơn nữa {#sec:crs-four-bonds}

Bảng của @sec:crs-hmbc-linalool có các đốm i với D (259) và i với I (223). Trong cấu trúc hoàn chỉnh, cả hai đường đi đều dài bốn liên kết: H, G, E, A, D. Trong COSY, c có đốm yếu với f và với g, và đó cũng là bốn liên kết. Vậy mấy chữ "hai hoặc ba liên kết" là một thói quen của tự nhiên chứ không phải một định luật. Tương tác qua bốn liên kết thường nhỏ hơn 1 Hz hoặc 2 Hz, nhưng một tín hiệu cao làm cho cả một tương tác nhỏ như thế cũng hiện ra.

Hãy so sánh trong cùng một cột. Các đốm của i qua hai và ba liên kết có hơn 5000, còn các đốm qua bốn liên kết có dưới 300. Đó là một hệ số hai mươi. So sánh như vậy là công bằng, vì mọi đốm trong một cột đến từ cùng những proton. So 259 của i với 211 của c thì không công bằng.

## Đốm vắng mặt {#sec:crs-missing}

Bây giờ là trường hợp ngược lại, và nó nguy hiểm hơn. Proton c ngồi trên C, và bên cạnh là B, cách hai liên kết. Đốm này đáng lẽ phải có trên tấm bản đồ. Chúng tôi đã nhìn vào chỗ ấy, và ở đó chỉ có nhiễu.

Vì sao? Máy chờ một thời gian cố định để các tương tác nhỏ có tác dụng. Trong tệp này, thời gian ấy là 0,0625 s. Nó hợp với một tương tác 8 Hz, vì nửa vòng của một tương tác 8 Hz mất $1/(2 \times 8)$ s. Trong một mô hình đơn giản, phần tín hiệu chuyển sang được là

$$ \text{phần} = |\sin(\pi J t)| $$ {#eq:crs-share}

với hằng số tương tác $J$ và thời gian chờ $t$.

::: example ex:crs-window (Một tấm bản đồ dành cho 8 Hz làm gì với 2 Hz?)
Lấy $t = 0{,}0625$ s và tính phần chuyển sang được cho các tương tác 8, 4, 2 và 1 Hz.

| $J$ | $\pi J t$ | phần |
| --- | --- | --- |
| 8 Hz | 1,571 | 1,00 |
| 4 Hz | 0,785 | 0,71 |
| 2 Hz | 0,393 | 0,38 |
| 1 Hz | 0,196 | 0,20 |

Một cặp có 2 Hz mất gần hai phần ba tín hiệu, và một cặp có 1 Hz mất bốn phần năm. Mô hình này còn dễ tính. Trong ống thật, tín hiệu cũng tắt dần trong lúc máy chờ, và một tương tác nhỏ dễ khuất hơn dưới bề rộng của các vạch. Nếu tấm bản đồ có nhiều nhiễu thì một đốm như vậy mất hẳn.

Và cửa sổ này còn một mép nữa. Ở $J = 16$ Hz, phần chuyển sang được bằng 0, vì tín hiệu đã đi sang rồi lại quay về.
:::

::: figure fig:crs-missing {fig=a2-10-spot-that-is-missing width=1}
Phần tín hiệu chuyển sang được, với một tấm bản đồ dành cho 8 Hz, theo @eq:crs-share. Hai và ba liên kết có tương tác từ gần 0 đến hơn 10 Hz. Những tương tác ở mép trái cho đốm yếu hoặc không cho đốm nào. Kết quả tính.
:::

Tương tác qua hai liên kết có thể là bất cứ gì, từ mạnh đến gần bằng 0, và khi có một liên kết đôi thì nó thường nhỏ. Trong linalool, điều này khớp với những gì ta thấy ở c với B. Chúng tôi chưa đo tương tác này, nên "khớp" là tất cả những gì ta được phép nói. Trên cùng tấm bản đồ, đốm của a với D chỉ cao gấp 8 lần nhiễu, và đó cũng là qua hai liên kết ở một liên kết đôi.

Vậy đây là quy tắc cho mọi tấm bản đồ của tập này: **một đốm là một manh mối, còn một đốm vắng mặt là một manh mối yếu.** Đừng bao giờ gạch bỏ một nghi phạm chỉ vì vắng một đốm. Nếu bạn cần manh mối ấy, hãy đo lại tấm bản đồ với thời gian chờ dài hơn, hoặc hỏi một proton khác đáng lẽ cũng thấy nguyên tử carbon đó. Với B thì có ba proton khác: f, g và e.

## Những dải của một tín hiệu cao {#sec:crs-strips}

Cái bẫy cuối cùng không liên quan gì đến liên kết. Hãy nhìn suốt chiều cao của tấm bản đồ ở 1,28 ppm.

::: figure fig:crs-strips {fig=a2-10-strips-of-a-tall-line width=1}
Cột ở 1,28 ppm, suốt trục carbon. Giữa các đốm thật là một dải đốm giả. Ở 136,0 và 153,3 ppm, chúng cao gấp 73 và 75 lần nhiễu. Đốm ở 75,98 có 93, nhưng nó đứng sát đốm cao của E và có thể là chân của đốm ấy. Vùng tương ứng ở ngay bên cạnh, tại 0,95 ppm, thì sạch. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; các đường cong là những lát cắt của chúng tôi qua tệp số liệu thô.
:::

Khi máy lặp lại phép đo vài trăm lần, các tín hiệu cao không bao giờ trở lại với đúng chiều cao cũ. Nhiệt độ xê dịch một chút, một chiếc xe tải chạy qua, một bộ khuếch đại trôi dần. Với một tín hiệu nhỏ thì điều đó không quan trọng. Với một tín hiệu cao, nó để lại vết trên suốt cả cột. Ở 153,3 ppm trong cột này có một đốm cao gấp 75 lần nhiễu, trong khi linalool không có nguyên tử carbon nào ở đó cả. Xét theo chiều cao, nó có thể qua mặt ta như một manh mối: đốm thật của b với F chỉ có 55.

Làm sao phân biệt một dải với một đốm? Hãy kiểm tra ba điều. Đốm có đứng đúng dưới một tín hiệu cao không? Có thêm những đốm khác ở trên và ở dưới nó, tại những độ chuyển dịch mà danh sách carbon để trống không? Rồi hãy so chiều cao của nó với dải ấy, chứ không so với nhiễu ở những chỗ sạch.

Trong COSY cũng vậy, và thêm một cái bẫy nữa. Trong tệp số liệu thô của linalool, cả một hàng đốm đứng ở 4,62 ppm, nơi không có tín hiệu nào. Đó là chính giữa tờ phổ, tần số mà máy phát ra. Vì vậy trong @fig:crs-cosy-linalool, chúng tôi chỉ giữ những gì đứng ở cả hai phía của đường chéo. Một hàng như thế không có đốm sinh đôi.
