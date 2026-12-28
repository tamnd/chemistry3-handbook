---
title: Khi mọi khay đều đầy
source: content/B2-metabolism-and-bioenergetics/06-fermentation/01-when-all-trays-are-full.md
source_hash: d394c902
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một nhà ăn, thức ăn còn đủ, người nấu vẫn đứng bếp, và khách đang xếp hàng. Vậy mà không có gì nhúc nhích. Mọi cái khay bẩn đều nằm trên bàn, và chẳng ai mang chúng về.

## Một kho nhỏ quay vòng {#sec:fer-small-stock}

Tế bào có ít NAD⁺. Nó không phải thức ăn, cũng không phải nhiên liệu. Nó là một cái khay quay vòng (@fig:fer-round). Bước 6 của đường phân đặt lên khay hai electron, và khay thành NADH. Rồi phải có ai đó dỡ khay ra, để nó về lại bước 6.

::: figure fig:fer-round {fig=b2-06-trays-come-round width=1}
Các khay quay vòng. Ở trên, với mỗi glucose, bước 6 làm đầy hai khay. Ở dưới, một bước cuối lại lấy các electron ra. Bước cuối làm ra gì từ chúng là chuyện của chương này.
:::

Một glucose làm đầy hai khay, nên phải làm rỗng khay nhanh bằng tốc độ làm đầy. Nếu thiếu bước cuối, đường phân còn chạy thêm một lúc bằng số khay rỗng trong kho. "Một lúc" là bao lâu?

::: example ex:fer-tray-stock (Số khay ấy đủ dùng bao lâu?)
Một cơ, tự đặt ra cho trang này, có 0,5 mmol NAD⁺ rỗng trong mỗi kilôgam. Khi làm việc nặng, mỗi giây nó đưa 1 mmol glucose cho mỗi kilôgam qua đường phân. *Không còn khay nào được làm rỗng nữa. Khi nào đường phân dừng?*

*Lời giải.* Mỗi glucose làm đầy hai khay, vậy mỗi giây có 2 mmol khay trong một kilôgam bị làm đầy. Kho khay đủ cho
$$ t = \frac{\qty{0.5}{}\ \text{mmol/kg}}{2\ \text{mmol/(kg s)}} = \qty{0.25}{s}. $$

*Kiểm tra.* Trong thời gian này, chỉ có $0{,}25 \times 1 = 0{,}25$ mmol glucose cho mỗi kilôgam đi qua. Nó đã làm đầy $2 \times 0{,}25 = 0{,}5$ mmol khay, và đó là cả kho.
:::

Một phần tư giây! Bước lên một bậc cầu thang còn lâu hơn. Các con số của cơ này là tự đặt ra, nhưng điều cần thấy không phụ thuộc vào chúng. Kho thì nhỏ, còn dòng chảy qua nó thì lớn.

Thật ra con đường sẽ chậm lại trước khi khay rỗng cuối cùng hết. Bước 6 ở gần chỗ nghỉ của mình, như bạn biết từ @ex:gly-step-six. Trong hồng cầu có khoảng một nghìn khay rỗng cho mỗi khay đầy, và dưới khoảng 600 thì bước này đứng yên. Hãy giữ các con số khác của tế bào ấy, rồi làm đầy một khay trong mười: bước này đã quay ngược chiều. Vậy tế bào không chỉ cần *vài* khay rỗng. Nó cần gần như tất cả các khay đều rỗng, và lúc nào cũng vậy.

::: figure fig:fer-run-out {fig=b2-06-trays-run-out interactive=trays-run-out width=1}
Mô hình của @ex:fer-tray-stock. Mỗi đường là một cơ. Một phần số khay đầy được làm rỗng trở lại, từ không khay nào đến 90 phần trăm. Càng nhiều khay trở về, kho càng đủ dùng lâu. Chỉ khi tất cả đều trở về thì đường mới nằm ngang. Một mô hình tính ra với các con số tự đặt ra.
:::

Hãy nhìn đường 90 phần trăm trong @fig:fer-run-out. Cứ mười khay thì chín khay trở về, vậy mà con đường vẫn dừng, sau 2,5 s. *Gần* cân bằng không phải là cân bằng.

## Phải có ai đó nhận các electron {#sec:fer-somebody}

Các electron đi đâu được? Trong tế bào có oxygen, chúng đến ti thể và cuối cùng đến O₂, và Chương 10 đi theo chúng. Một tế bào nấm men nằm trong khối bột nhào thì không có oxygen. Hồng cầu không có ti thể. Cơ khi chạy nước rút làm ra NADH nhanh hơn tốc độ ti thể nhận nó. Cả ba có cùng một nhu cầu, và không tế bào nào đợi được.

Tế bào phải tìm chỗ nhận ở ngay trong nước của mình. Đó phải là một chất lúc nào cũng có đủ, và phải được làm ra nhanh bằng tốc độ làm đầy khay. Có một chất như thế: pyruvate mà đường phân vừa làm ra. Mỗi glucose cho hai pyruvate, và cũng cho hai khay đầy. *Những gì đường phân để lại vừa khớp với nhau, hai và hai.*

::: definition def:fer-redox-balance (Cân bằng oxi hoá khử) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
Một con đường ở trạng thái **cân bằng oxi hoá khử** nếu nó làm rỗng bao nhiêu chất mang electron thì cũng làm đầy bấy nhiêu. Khi ấy, còn thức ăn thì nó còn chạy được, và trong phương trình tổng của nó không có chất mang nào.
:::

Hãy nhìn lại @eq:gly-net với từ này trong đầu. NAD⁺ đứng ở bên trái và NADH ở bên phải, vậy riêng đường phân thì không cân bằng. Không tế bào nào sống được chỉ nhờ @eq:gly-net.

Trong chuyện này có một định luật, và nó nghiêm ngặt. Bạn tìm ra nó nếu đếm electron như đếm nguyên tử. Chương 4 đã cho bạn số electron mà một phân tử cho được trên đường đến CO₂: 24 với glucose, 10 với pyruvate, 12 với lactate, 12 với ethanol và 0 với CO₂.

::: law law:fer-books-close (Sự lên men giữ lại các electron của mình) {evidence=lab:fer-four-cups lean="none: một phát biểu về những tế bào không nhận electron từ ngoài và cũng không cho đi electron nào"}
Trong một sự lên men có cân bằng oxi hoá khử, các sản phẩm đến từ đường giữ đúng số electron mà đường đã có. Với glucose, con số này là 24.
:::

*Vì sao?* Các electron rời phân tử đường trên những cái khay. Khi có cân bằng, mỗi khay trả chúng lại cho một mảnh của chính phân tử đường ấy. Không electron nào đến với oxygen, và không electron nào từ nơi khác tới. Vậy các sản phẩm phải có đủ tất cả. Định luật này chỉ đúng cho những gì đi ra từ đường. Nếu tế bào còn xây chính mình từ đường, thì phần vật chất mới của tế bào cũng là sản phẩm, và phải tính cả nó.

Định luật này là một dụng cụ sắc bén. Một người bạn kể rằng anh biết một loài vi sinh vật biến đường thành toàn CO₂ mà không cần chất nhận nào từ ngoài. Bạn không cần phòng thí nghiệm để trả lời. CO₂ không giữ electron nào. Vậy 24 electron kia đi đâu?

::: check chk:fer-full-trays
@fig:fer-check-trays cho thấy bốn tế bào cùng các khay của chúng. Không tế bào nào có oxygen.

1. Tế bào nào chạy tiếp được? Các tế bào kia dừng lại theo thứ tự nào?
2. Có người rót thêm glucose vào tế bào C. Làm thế có giúp gì không?
3. Tế bào D đã mất enzyme của bước cuối. Hãy kể hai thứ dồn lại.
4. Một tế bào sẽ mất gì nếu nó bỏ các khay đầy đi, ném NADH ra ngoài qua vách?
:::

::: figure fig:fer-check-trays {fig=b2-06-check-full-trays width=1}
Cho @chk:fer-full-trays. Mỗi tế bào có một kho mười khay, cùng với những gì vào và ra trong một giây. Cả bốn đều là tự đặt ra.
:::
