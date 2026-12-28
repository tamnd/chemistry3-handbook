---
title: Kẻ chậm và kẻ nhanh
source: content/P5-molecular-spectroscopy/08-frozen-nuclei/01-the-slow-and-the-fast.md
source_hash: 1e211fab
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong chương này có hai cái đồng hồ. Một cái thuộc về ánh sáng, một cái thuộc về các hạt nhân. Chúng ta đọc cả hai, rồi sẽ biết phải vẽ mũi tên thế nào.

## Hai cái đồng hồ {#sec:fcp-two-clocks}

::: example ex:fcp-two-clocks (Ánh sáng lục và iodine)
Ánh sáng 540 nm có màu lục. *Một sóng của nó kéo dài bao lâu?* Ánh sáng đi $2{,}998 \times 10^{8}$ m trong một giây, nên một sóng đi qua trong
$$ t = \frac{\lambda}{c} = \frac{540\times10^{-9}\;\mathrm m}{\qty{2.998e8}{}\;\mathrm{m\,s^{-1}}} = \qty{1.80e-15}{s} = \qty{1.80}{fs}. $$

*Liên kết của $\ce{I2}$ cần bao lâu cho một lượt đung đưa, ra rồi về?* Bậc dao động đầu tiên của nó là 213,27 cm⁻¹, từ các hằng số trong bảng [@huberherzberg2026]. Thời gian của một lượt đung đưa là
$$ t = \frac{1}{c\tilde\nu} = \frac{1}{\qty{2.998e10}{}\;\mathrm{cm\,s^{-1}} \times \qty{213.27}{cm^{-1}}} = \qty{156}{fs}. $$

*Nhìn lại.* Trong lúc liên kết đi ra và về một lần, 87 sóng của ánh sáng lục đi qua (@fig:fcp-two-clocks). Đối với ánh sáng, các hạt nhân hầu như không nhúc nhích.
:::

::: figure fig:fcp-two-clocks {fig=p5-08-two-clocks width=1}
Một lượt đung đưa của liên kết iodine và ánh sáng lục, trên cùng một thang thời gian. Dải ở dưới cho thấy một phần mười đầu tiên của lượt đung đưa, phóng to mười lần. Tính ra.
:::

Trong lúc một sóng đi qua, các hạt nhân đi được bao xa? Ở trạng thái thấp nhất, liên kết của iodine dao động khoảng 5 pm về mỗi bên. Ở chỗ nhanh nhất, nó đổi 0,2 pm trong một femtô giây. Trong 1,80 fs thì chưa đến 0,4 pm. Liên kết dài 267 pm. Sự thay đổi là một phần bảy trăm.

Iodine nặng và liên kết của nó mềm, nên nó là một phân tử chậm. Nhưng điều ấy cũng đúng với những phân tử nhanh hơn. $\ce{N2}$ cần 14 fs cho một lượt đung đưa. Ngay cả $\ce{H2}$, phân tử nhanh nhất, cũng cần 8 fs, trong khi ánh sáng tử ngoại nâng electron của nó cần chưa đến nửa femtô giây.

## Electron để lại gì {#sec:fcp-left-behind}

Quyển Q1 đã tách hai loại chuyển động. Các electron nhẹ và nhanh. Với mỗi khoảng cách $R$ giữa hai hạt nhân, chúng lập tức ổn định vào một trạng thái, và năng lượng của trạng thái ấy, vẽ theo $R$, là một đường cong (@def:ion-born-oppenheimer). Với trạng thái thấp nhất của các electron, đường cong là một thung lũng. Điểm thấp nhất của nó là độ dài liên kết.

Một trạng thái khác của các electron có một đường cong khác. Trong iodine, ánh sáng đưa một electron từ một orbital làm liên kết yếu đi một chút sang một orbital làm nó yếu đi nhiều. Vì vậy trạng thái trên vẫn giữ phân tử lại với nhau, nhưng ít hơn, và thung lũng của nó nông hơn và nằm xa hơn. Các bảng có những con số [@huberherzberg2026]. Liên kết dài 266,6 pm ở trạng thái dưới và 302,5 pm ở trạng thái trên. Tức là dài hơn 36 pm.

Và bây giờ electron nhảy. Thung lũng mới gọi các hạt nhân đến 302,5 pm. Nhưng chúng vẫn đứng gần 266,6 pm, và chúng đứng yên, hoặc gần như thế. Ánh sáng có mang chúng theo được không? Một photon có động lượng, nhưng không nhiều. Toàn bộ cú đẩy của một photon lục sẽ cho một phân tử iodine vận tốc 3 mm/s. Trong hơi ấm, nó bay với hơn một trăm mét mỗi giây.

::: model mod:fcp-straight-up (Thẳng đứng lên) {lean="none: hình ảnh của một chuyển động, được định luật xen phủ ở mục sau nói cho chính xác"}
Trong bước nhảy của một electron, các hạt nhân giữ nguyên chỗ và giữ nguyên vận tốc. Trong một hình vẽ có năng lượng hướng lên trên và khoảng cách giữa các hạt nhân hướng sang phải, mũi tên đi thẳng đứng lên.

Đây là hình ảnh đứng sau **nguyên lí Franck-Condon**. James Franck đưa ra ý tưởng năm 1926, và ngay trong năm đó Edward Condon rút từ nó ra một quy tắc cho độ mạnh của các dải [@franck1926; @condon1926].
:::

::: figure fig:fcp-straight-up {fig=p5-08-arrow-straight-up width=1}
Một bước nhảy nhìn theo ba cách. Trái: sự hấp thụ đo được của hơi iodine. Giữa: phân tử trước bước nhảy và ngay sau đó, với các hạt nhân ở cùng những chỗ ấy. Phải: hai thung lũng và mũi tên. Các đường cong được vẽ từ các hằng số trong bảng.
:::

## Mũi tên đáp xuống đâu {#sec:fcp-lands}

Hãy theo mũi tên trong @fig:fcp-lands. Nó bắt đầu ở trạng thái thấp nhất, phía trên điểm thấp nhất của thung lũng dưới. Nó kết thúc ở chính khoảng cách ấy, và ở đó đường cong trên nằm cao hơn đáy của mình rất nhiều. Mũi tên đáp xuống bức tường phía trong.

::: figure fig:fcp-lands {fig=p5-08-where-the-arrow-lands width=1}
Thung lũng trên của iodine với vài mức dao động của nó. Mũi tên từ dưới lên ở 267 pm và đáp xuống khoảng 3300 cm⁻¹ phía trên đáy, gần mức mang số 30. Đường cong được tính từ các mức đã đo.
:::

Chúng ta nói được nó đáp xuống cao đến đâu. Đường cong trên tính được từ các mức dao động và mức quay đã đo. Ở 267 pm, nó cao hơn đáy của mình khoảng 3300 cm⁻¹. Ở đó các bậc nhỏ, và một phân tử có năng lượng này ở gần mức $v' = 30$. (Một dấu phẩy chỉ trạng thái trên, hai dấu phẩy chỉ trạng thái dưới. Vậy $v'$ đếm các bậc dao động ở trên kia, còn $v''$ đếm các bậc ở dưới này.)

Như vậy ánh sáng đã cho phân tử hai thứ trong một bước nhảy. Nó nâng một electron, và nó để lại liên kết trong tình trạng *bị ép ngắn*, như một lò xo mà ai đó giữ giữa hai ngón tay. Rồi hai ngón tay biến mất. Các hạt nhân bay ra xa nhau, quay đầu ở tít ngoài kia, và trở về. Phân tử dao động với ba mươi bậc, dù ánh sáng chưa hề chạm đến các hạt nhân của nó.

*Trong một dòng:* ánh sáng làm electron chuyển động, và sau đó thung lũng mới làm các hạt nhân chuyển động.

Hãy so điều này với Chương 4. Ở đó, ánh sáng hồng ngoại bám vào sự đung đưa của một điện tích và cho *một* bậc dao động, hoạ hoằn mới cho hai. Ở đây ba mươi bậc đến cùng một lúc, và quy tắc một bậc không còn đúng. Quy tắc ấy được làm ra cho một bước nhảy bên trong một thung lũng. Đây là một bước nhảy sang một thung lũng khác.

## Một bước nhảy kéo dài bao lâu? {#sec:fcp-how-long}

Một bạn đọc cẩn thận sẽ phản đối. Cái đèn sáng hàng giờ. Không ai biết khi nào photon đến, và không ai biết bước nhảy cần một sóng hay một nghìn sóng. Làm sao chúng ta so nó với một lượt đung đưa được?

Lời phản đối ấy đúng, và hai cái đồng hồ là một hình ảnh, không phải một chứng minh. Điều chúng cho thấy là: trong bước nhảy, không có gì *yêu cầu* các hạt nhân phải chuyển động. Lực của ánh sáng tác dụng lên các electron, còn các hạt nhân quá nặng nên không theo kịp. Mục sau nói đúng điều này mà không cần đồng hồ. Ở đó, trước bước nhảy các hạt nhân có một đám mây các vị trí, và bước nhảy không làm đám mây ấy thay đổi. Khi ấy chúng ta không cần câu chuyện nào về thời gian.

::: check chk:fcp-draw-the-arrow
@fig:fcp-check-arrow có hai thung lũng và ba mũi tên.

1. Mũi tên nào đúng với một phân tử bắt đầu ở trạng thái thấp nhất của nó?
2. Với mỗi mũi tên trong hai mũi tên kia, các hạt nhân phải làm gì trong lúc nhảy?
3. Thung lũng trên đứng ngay phía trên thung lũng dưới. Bây giờ mũi tên đáp xuống đâu?
:::

::: figure fig:fcp-check-arrow {fig=p5-08-check-draw-the-arrow width=0.9}
Dành cho câu hỏi. Hai thung lũng là do chúng tôi tự nghĩ ra.
:::
