---
title: Phần lạnh
source: content/T4-industrial-chemistry/09-cracking/05-the-cold-end.md
source_hash: 9cfe19c6
translator: agent:vi-2026-12
reviewed_by: ""
---

Sau chỗ làm lạnh đột ngột, nhà máy có một hỗn hợp hơn mười chất khí. Không ai bán được một hỗn hợp. Nhà máy làm nhựa từ ethene (etilen) muốn nó gần như tinh khiết. Vì thế bây giờ đến nửa thứ hai của nhà máy, và nửa thứ nhất nóng bao nhiêu thì nửa này lạnh bấy nhiêu.

## Cái thang của độ lạnh {#sec:crk-ladder}

Làm sao tách ethene ra khỏi methane (metan)? Trong Tập T2, câu trả lời là một cái tháp, đáy nóng và đỉnh lạnh. Cách ấy cũng dùng được cho khí, nếu khí đủ lạnh để thành lỏng. @fig:crk-ladder-of-boiling-points cho biết phải lạnh đến đâu.

::: figure fig:crk-ladder-of-boiling-points {fig=t4-09-ladder-of-boiling-points width=1}
Nhiệt độ sôi ở áp suất của không khí. Số liệu: [@rossini1952] cho methane, ethane, propane và butane; [@linstrom2026] cho propene; [@wikipediaethylene2026] cho ethene; [@pubchem2026] cho hydrogen.
:::

Hãy nhìn các khoảng cách. Giữa methane và ethene có 58 độ, nên lát cắt này dễ, một khi đã đủ lạnh. Giữa ethene và ethane (etan) chỉ có 15 độ, và giữa propene (propilen) và propane (propan) là 5,5 độ. Hai chất sôi gần nhau như thế cần một cái tháp cao và nhiều chất lỏng chảy ngược xuống (@sec:dst-close).

Lạnh thì đắt, và rất lạnh thì càng đắt. Nhà máy có hai mẹo. Trước hết nó *nén* khí, vì dưới áp suất thì thứ gì cũng sôi ở nhiệt độ cao hơn. Và nó tạo độ lạnh theo từng bậc: nước làm mát propene, propene lạnh làm mát ethene, và ethene làm mát phần còn lại [@doeethylene2000]. Vậy chính các sản phẩm của nhà máy làm chất lỏng cho những cái tủ lạnh của nó.

Việc này tốn công. Ở một nhà máy làm 680 000 t ethene mỗi năm, ba máy nén lớn dùng 34, 22 và 11 MW [@wikipediasteamcracking2026]. Một báo cáo của chính phủ cho rằng việc nén và làm lạnh chiếm 30 đến 40 phần trăm năng lượng mà nhà máy dùng [@doeethylene2000].

## Một đoàn tháp {#sec:crk-train}

Một cái tháp cho một lát cắt. Vậy với mỗi lát cắt, nhà máy cần thêm một tháp. @fig:crk-cold-train xếp chúng theo một thứ tự thường gặp [@wikipediasteamcracking2026].

::: figure fig:crk-cold-train {fig=t4-09-cold-train width=1}
Sáu tháp nối nhau thành hàng. Ở mỗi tháp, phần nhẹ hơn ra ở đỉnh và phần nặng hơn ra ở đáy.
:::

1. Tháp thứ nhất đưa hydrogen (hiđro) và methane lên đỉnh. Tất cả phần còn lại đi tiếp.
2. Tháp thứ hai đưa các phân tử có hai nguyên tử carbon lên đỉnh.
3. Một tháp nhánh tách chúng ra: ethene ở đỉnh, ethane ở đáy.
4. Tháp kế tiếp đưa các phân tử có ba nguyên tử carbon lên đỉnh.
5. Một tháp nhánh tách chúng thành propene và propane.
6. Tháp cuối cùng tách các phân tử có bốn nguyên tử carbon khỏi phần lỏng có từ năm nguyên tử carbon trở lên.

> **Trước hết theo cỡ, rồi mới theo loại.** Các tháp chính phân loại theo *số* nguyên tử carbon. Việc ấy dễ, vì thêm một nguyên tử carbon thì nhiệt độ sôi dời đi chừng 40 độ hoặc hơn. Các tháp nhánh tách alkene (anken) khỏi alkane (ankan) có cùng số carbon. Việc ấy khó, nên chúng chỉ nhận dòng nhỏ nào cần đến nó.

Một chút ethyne (axetilen) đi theo ethene, và không cái tháp nào có chiều cao hợp lí lấy nó ra được. Nhà máy cho thêm một ít hydrogen, và hydrogen biến ethyne thành thêm ethene.

## Trở lại ngọn lửa {#sec:crk-goes-back}

Ở đáy tháp thứ ba có phần ethane đã đi qua lò mà không đổi. Số phận của nó đơn giản. Nó trở về chỗ bắt đầu (@fig:crk-ethane-goes-back).

::: figure fig:crk-ethane-goes-back {fig=t4-09-ethane-goes-back width=1}
Dòng đi vòng quanh, tính cho một tấn ethene. Trong một lượt, 65 phần trăm ethane phản ứng, và 80 phần trăm của phần phản ứng thành ethene. Cả hai con số là tự nghĩ ra, nhưng giống với các con số của một nhà máy thật.
:::

::: example ex:crk-recycle (Đi thêm vòng thì được lợi bao nhiêu)
*Câu hỏi.* Trong một lượt, 65 phần trăm ethane phản ứng, với độ chọn lọc 80 phần trăm. Từ một tấn ethane mới thì được bao nhiêu ethene, khi không có dòng tuần hoàn và khi có?

*Kế hoạch.* Độ chọn lọc đếm số mol ethane (@def:rxb-selectivity). Một mol ethane, 30,07 g, có thể cho một mol ethene, 28,05 g.

*Một lượt.* $0{,}65\times0{,}80 = 0{,}52$ số mol thành ethene. Đó là $0{,}52\times28{,}05/30{,}07 = 0{,}49$ t.

*Có dòng tuần hoàn.* Không chút ethane nào rời khỏi vòng, nên cuối cùng tất cả đều phản ứng. Khi ấy có $0{,}80\times28{,}05/30{,}07 = 0{,}75$ t ethene đi ra.

*Bao nhiêu đi vòng quanh?* Với mỗi tấn ethane mới, lò phải nhận vào $1/0{,}65 = 1{,}54$ t. Vậy có 0,54 t quay lại.

*Nhìn lại.* Lò làm việc nhiều hơn một nửa, và lượng ethene cũng tăng một nửa. Và nhà máy được tự do dừng lò sớm, vì phần chưa phản ứng không mất đi. Đỉnh đồi trong @fig:crk-stop-in-time không còn là chỗ dừng tốt nhất nữa.
:::

Báo cáo của Hoa Kỳ cho biết với ethane, có dòng tuần hoàn, thì được 76 phần trăm ethene theo khối lượng. Con số 75 của chúng ta sát với nó, vì chúng tôi đã chọn độ chọn lọc cho ra như thế.

::: check chk:the-cold-end
1. Một chất khí có methane, ethene và propane. Bạn làm lạnh nó từ từ ở áp suất của không khí. Chất nào hoá lỏng trước?
2. Vì sao nhà máy không đặt lát cắt khó giữa ethene và ethane ở ngay đầu?
3. Trong một lượt, 50 phần trăm ethane phản ứng. Với mỗi tấn ethane mới thì bao nhiêu ethane đi vòng quanh?
4. Tháp tách propene và propane là một trong những tháp cao nhất của nhà máy. Hai con số nào trên cái thang cho bạn biết vì sao?
:::
