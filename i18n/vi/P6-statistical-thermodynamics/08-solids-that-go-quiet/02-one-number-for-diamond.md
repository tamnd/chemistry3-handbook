---
title: Một con số cho kim cương
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/02-one-number-for-diamond.md
source_hash: 08932e76
translator: agent:vi-2026-12
reviewed_by: ""
---

Quy tắc năm 1819 cần mọi dao động đều đang thức. Vậy hãy hỏi lại câu hỏi của Chương 5: *bậc đầu tiên có nhỏ so với $kT$ không?*

## Những lò xo không khởi động được {#sec:qui-cannot-start}

Một dao động là một cái thang có các bậc bằng nhau (@law:vib-ladder). Giả sử mỗi nguyên tử của tinh thể treo giữa ba lò xo như nhau, và mọi nguyên tử có cùng loại lò xo. Khi đó cả tinh thể chỉ có một loại bậc. Ta viết nó thành một nhiệt độ, $\theta_\mathrm{E}$, với $\varepsilon = k\theta_\mathrm{E}$. Chữ E là Einstein.

Bây giờ hãy nhìn hai cái thang bên cạnh $kT$ ở 25 °C.

::: figure fig:qui-cannot-start {fig=p6-08-springs-that-cannot-start width=1}
Cái thang của một lò xo trong chì và trong kim cương, vẽ theo cùng một tỉ lệ. Vùng gạch chéo cao bằng $kT$ ở 25 °C. Các con số cho biết trong một nghìn lò xo có bao nhiêu cái đứng ở mỗi mức.
:::

Bậc của chì là chừng 50 K. Ở 298 K, các lò xo của nó trải ra trên nhiều mức. Trong một nghìn cái, chỉ 154 cái ở mức thấp nhất. Nếu bạn làm tinh thể ấm lên một chút, lò xo nào cũng leo lên một chút.

Bậc của kim cương là chừng 1300 K, tức hơn bốn lần $kT$. Trong một nghìn lò xo, 987 cái ở mức thấp nhất, 13 cái ở mức thứ nhất, và không cái nào cao hơn. Cái kho không trả nổi bậc đầu tiên cho chúng, trừ những lần hiếm hoi trả được một món lớn. Vậy gần như mọi lò xo của kim cương đều đứng yên *trên cái thang của mình*. Khi bạn làm viên đá ấm lên một độ, chỉ thêm vài lò xo nhận được gói đầu tiên.

Hãy để ý những gì chúng ta đã không nói. Ta không nói rằng các nguyên tử bị đông cứng, hay tê cóng vì lạnh. Tay bạn cũng ấm bằng viên đá. Nguyên tử của kim cương không chậm vì có ai giữ chúng lại. Chúng thiếu một *bậc vừa tầm*. Một cầu thang có bậc cao một mét chẳng giúp gì cho người chỉ nhấc chân lên được hai mươi xentimét.

::: law law:qui-einstein (Một bậc cho mọi nguyên tử) {lean="none: cái thang của Chương 3, lấy ba lần cho mỗi nguyên tử"}
Nếu mỗi nguyên tử của tinh thể dao động trong ba lò xo có cùng một bậc $k\theta_\mathrm{E}$, thì một mol nguyên tử có nhiệt dung
$$ C_V = 3R\,\frac{x^2\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2}, \qquad x = \frac{\theta_\mathrm{E}}{T}. $$ {#eq:qui-einstein}
:::

Ở đây không có gì mới. Đó là @eq:stp-vib-heat, lấy ba lần. Đây là **mô hình Einstein** của chất rắn. Khi $x$ nhỏ, nó cho $3R$, tức quy tắc năm 1819. Khi $x$ lớn, nó đi về không.

## Mười hai điểm {#sec:qui-twelve-points}

Heinrich Friedrich Weber đã đo nhiệt dung của kim cương từ −51 °C đến 985 °C. Một con số phải đủ cho tất cả các điểm của ông.

::: example ex:qui-diamond (Bốn trong mười hai điểm)
Lấy $\theta_\mathrm{E}$ = 1300 K. Ở 306,4 K
$$ x = \frac{\qty{1300}{K}}{\qty{306.4}{K}} = \qty{4.243}{}, \qquad \mathrm{e}^x = \qty{69.6}{}, $$
$$ C_V = \qty{24.94}{J/(mol.K)}\times\frac{\qty{4.243}{}^2\times\qty{69.6}{}}{\qty{68.6}{}^2} = \qty{6.64}{J/(mol.K)}. $$
Weber đo được 6,62. Hãy làm ba điểm nữa theo cùng cách:

| $T$, K | $x$ | từ một bậc, J/(K mol) | đo được, J/(K mol) |
| ----: | ----: | -------------: | -------------: |
| 222,4 | 5,845 | 2,48 | 3,19 |
| 306,4 | 4,243 | 6,64 | 6,62 |
| 520,0 | 2,500 | 15,19 | 15,19 |
| 1258,0 | 1,033 | 22,84 | 23,04 |

*Nhìn lại.* Chỉ một con số, mà nhiệt dung tăng lên bảy lần, trong bài báo cũng như trong viên đá. Ba trong bốn điểm khớp trong vòng 1 %. Điểm lạnh nhất thì không: nó thấp hơn 0,7 J/(K mol). Đừng quên điểm này.
:::

::: figure fig:qui-twelve-points {fig=p6-08-twelve-points-one-number width=1}
Chấm: mười hai nhiệt dung của kim cương, do Weber đo [@einstein1907]. Đường cong: một bậc 1300 K cho mọi nguyên tử. Đường gạch là $3R$.
:::

Trong @fig:qui-move-step, bạn tự tìm ra con số ấy. Bậc quá thấp thì đường cong đi lên quá sớm. Bậc quá cao thì đường cong đến quá muộn. Với các điểm này, chỗ tốt nhất là 1296 K, và ở đó đường cong lệch khỏi chúng trung bình 0,5 J/(K mol).

::: figure fig:qui-move-step {fig=p6-08-move-the-step width=1 interactive=move-the-step}
Ba đường cong với 900, 1300 và 1800 K trên mười hai điểm. Trong hình động, bạn kéo cái bậc, và một con số cho biết đường cong lệch khỏi các điểm bao nhiêu.
:::

## 1300 K nghĩa là gì? {#sec:qui-what-it-means}

Đó không phải là nhiệt độ của vật nào. Đó là độ cao của một bậc, đo bằng cái thước là $k$. Bạn cũng có thể viết nó thành ánh sáng. Một gói ánh sáng có cùng năng lượng thì có bước sóng 11 µm. Đó là hồng ngoại.

::: example ex:qui-einsteins-own-number (Con số của chính tác giả)
Ông lấy dòng ở 331,3 K. Nhiệt dung của nó là 7,69 J/(K mol), tức 0,308 của $3R$. Từ đường cong ông tìm ra cái bậc, rồi in nó thành một bước sóng: 11,0 µm. Viết thành nhiệt độ thì đó là
$$ \theta_\mathrm{E} = \frac{hc}{k\lambda} = \frac{\qty{0.014388}{m.K}}{\qty{11.0e-6}{m}} = \qty{1308}{K}. $$

*Nhìn lại.* Số khớp nhất với cả mười hai điểm là 1296 K. Vậy ông đã chọn được một dòng tốt. Cho cột cuối của @fig:qui-opening, ông dùng các hằng số của thời mình. Với chúng, cũng 11,0 µm ấy là 1325 K. Nếu bạn chia cột thứ nhất cho cột cuối, bạn được con số này mười hai lần. Hay là không?
:::

Bước sóng mới là phần táo bạo. Nếu các nguyên tử của tinh thể dao động với một bậc, thì ánh sáng hồng ngoại có đúng bậc ấy phải làm chúng dao động. Với các muối, người ta đã đo ánh sáng này từ trước: muối mỏ hấp thụ ánh sáng ở 51,2 µm và potassium chloride ở 61,2 µm [@einstein1907]. Các con số của nhiệt và của ánh sáng rơi vào cùng một đầu của thang (@fig:qui-colours). Một bài sẽ tính nhiệt dung từ một màu như thế. Với chính kim cương thì không thử được theo cách này. Ánh sáng chỉ kéo được điện tích, mà hai nguyên tử giống nhau thì không có (@sec:ifr-silent).

::: figure fig:qui-colours {fig=p6-08-colour-of-the-step width=1}
Thang ánh sáng từ 0,3 đến 300 µm. Các dấu phía trên: ánh sáng mà tinh thể hấp thụ, theo bảng năm 1907. Các dấu phía dưới: những bậc khớp với nhiệt dung của kim cương, silicon, đồng và chì.
:::

Điều gì làm một bậc cao? Cái thang của lò xo cho biết (@law:vib-ladder): bậc đi theo $\sqrt{k_\mathrm{f}/m}$. Lò xo cứng làm nó cao, nguyên tử nặng làm nó thấp (@fig:qui-stiff-light).

::: figure fig:qui-stiff-light {fig=p6-08-stiff-and-light width=1}
Hai cách để có bậc cao: lò xo cứng hoặc nguyên tử nhẹ. Kim cương có cả hai, chì không có cách nào.
:::

Hãy so kim cương với chì. Các bậc là 1300 K và 50 K, hơn nhau 26 lần. Nguyên tử chì nặng gấp 17,3 lần nguyên tử carbon, và căn bậc hai của số này chỉ là 4,15. Phần còn lại là do lò xo: nó phải cứng hơn $(26/4{,}15)^2$, tức chừng 39 lần. Vậy nhiệt dung của một viên đá cho bạn biết các nguyên tử của nó giữ nhau chặt đến đâu. Chính vì thế mà bốn chất rắn nằm dưới vạch của @fig:qui-ten-solids là những chất nhẹ và cứng.

## Một đường cong cho tất cả {#sec:qui-one-curve}

Trong @eq:qui-einstein chỉ có tỉ số $T/\theta_\mathrm{E}$. Vậy mọi chất rắn có cùng một đường cong, chỉ kéo dãn theo con số riêng của mình. Lấy nhiệt dung của mười một chất rắn ở 100, 200 và 298 K. Cho mỗi chất một con số, rồi vẽ tất cả theo $T/\theta_\mathrm{E}$.

::: figure fig:qui-one-curve {fig=p6-08-one-curve-for-all width=1}
Nhiệt dung của mười một chất rắn [@janaf1998] theo nhiệt độ chia cho bậc của từng chất. Bậc lấy từ nhiệt dung ở 100 K. Vậy các điểm ở 100 K nằm trên đường cong là do chúng tôi chọn, và câu hỏi còn mở là về hai mươi hai điểm kia.
:::

Trong @fig:qui-one-curve, điểm của silicon ở 298 K và điểm của nhôm ở 200 K nằm cạnh nhau. Trên một đường cong chung hoàn hảo, chất này ở nhiệt độ này cũng như chất kia ở nhiệt độ kia. Kim cương ở 1000 K làm đúng những gì đồng làm ở 180 K. Các nhà vật lí nói đến những trạng thái tương ứng.

Bây giờ hãy tìm những điểm trượt ra ngoài. Trong hai mươi hai điểm, mười sáu điểm nằm cách đường cong không quá 0,06, tính theo phần của $3R$. Chì và sắt ở 298 K nằm cao hơn, 0,08 và 0,09. Silicon và beryllium ở 200 K nằm thấp hơn, 0,088 và 0,063. Boron trượt xa nhất: thấp hơn 0,15 ở 200 K và 0,19 ở 298 K. Ở 100 K, chỉ những dao động rẻ nhất của boron đang thức. Cái bậc mà chúng cho ra quá thấp so với tất cả các dao động khác.

Vậy mỗi chất rắn một con số thì làm được nhiều, nhưng không làm được tất cả. @sec:qui-too-quiet đi tiếp chuyện này ở vùng lạnh.

::: check chk:qui-lead-or-diamond
@fig:qui-check-curves có bốn đường cong không ghi tên. Chúng là của chì, đồng, silicon và kim cương. *(a)* Đường nào của chất nào? *(b)* Một chất rắn thứ năm đạt một nửa của $3R$ ở 100 K. Bậc của nó lớn bao nhiêu?
:::

::: figure fig:qui-check-curves {fig=p6-08-check-lead-or-diamond width=1}
Bốn chất rắn, mỗi chất tính với một bậc. Tên thì để trống.
:::
