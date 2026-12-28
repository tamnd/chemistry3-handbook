---
title: Một ngọn núi trong một mạch nước
source: content/E4-geochemistry/09-weathering/04-a-mountain-in-a-spring.md
source_hash: c132d716
translator: agent:vi-2026-12
reviewed_by: ""
---

Bên một dải tuyết đang tan ở dãy Sierra Nevada, một ít nước chảy ra từ lòng đất. Vài tuần nữa mạch nước này sẽ cạn. Thấp hơn một chút có một mạch khác, chảy quanh năm. Tuyết, mạch thứ nhất, mạch thứ hai: ba mẫu nước, và ở giữa chúng chỉ có granite. Đá đã cho thêm gì vào nước?

## Tuyết và các mạch nước {#sec:wea-snow-and-springs}

Đầu những năm 1960, ba nhà địa hoá học của cơ quan khảo sát địa chất Hoa Kỳ đã lấy những mẫu như thế ở nhiều nơi trong dãy núi này: tuyết, 15 mạch nước chỉ chảy khi tuyết tan, và 56 mạch chảy quanh năm [@feth1964]. Hình và bảng cho thấy các giá trị trung bình. Chúng tôi đã đổi miligam ra micromol, vì một phép cân đối giữa các khoáng vật phải đếm nguyên tử.

::: figure fig:wea-snow-spring {fig=e4-09-snow-spring-spring width=1}
Sáu chất hoà tan trong tuyết, trong các mạch theo mùa và trong các mạch quanh năm. Trung bình của các mẫu nước đã đo, số liệu lấy từ [@feth1964].
:::

| µmol trong một lít | $\ce{SiO2}$ | $\ce{Ca^2+}$ | $\ce{Mg^2+}$ | $\ce{Na+}$ | $\ce{K+}$ | $\ce{HCO3-}$ | $\ce{SO4^2-}$ | $\ce{Cl-}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tuyết | 2,7 | 10,0 | 7,0 | 20,0 | 8,2 | 47,2 | 9,9 | 14,1 |
| Mạch theo mùa | 273,0 | 77,6 | 28,8 | 131,8 | 27,9 | 327,8 | 10,4 | 14,1 |
| Mạch quanh năm | 409,4 | 259,5 | 69,9 | 258,8 | 40,2 | 894,8 | 24,8 | 29,9 |

Table: Nước trung bình của dãy Sierra Nevada, tính từ số miligam trong [@feth1964]. Silica được viết là $\ce{SiO2}$, như trong nguồn. Trong nước nó là $\ce{H4SiO4}$, mol đổi mol thì như nhau.

Hãy đọc các cột trước khi tính. Tuyết hầu như không có silica, còn mạch thứ nhất có nhiều gấp một trăm lần. Vậy silica đến từ đá. Chloride thì ngược lại: mạch thứ nhất có đúng bằng tuyết. Granite hầu như không cho chút nào. Nếu chloride chỉ đi cùng dòng nước, nó còn cho biết bao nhiêu nước đã bay hơi, vì bay hơi làm nó đậm lên. Một người khách như thế gọi là *chất chỉ thị dòng*. Nhưng ở đây các tác giả nhắc ta phải cẩn thận. Đất sét trong nước hơi chua có thể giữ chloride lại. Ở 35 trong 56 mạch quanh năm, nước không có nhiều chloride hơn tuyết trung bình, dù không khí vùng núi này có thể làm bay hơi nhiều nước. Vì thế họ không nói được bao nhiêu nước đã mất [@feth1964].

::: figure fig:wea-snow-goes {fig=e4-09-where-the-snow-goes width=1}
Hai lối đi của cùng thứ tuyết đã tan. Lối ngắn đi qua đất và lớp đá đã mục, lối dài đi qua các khe nứt của granite. Hình vẽ, không theo tỉ lệ.
:::

Nước của nhóm thứ nhất chỉ đi chừng mười đến một trăm mét, mất từ chưa đầy một giờ đến khoảng một ngày. Làm sao nó nhận được nhiều silica như thế trong một ngày? Nó không làm thế. Đất ẩm suốt hai hay ba tháng. Trong suốt thời gian ấy, những màng nước mỏng nằm trên các hạt và đậm dần, rồi tuyết tan đẩy chúng ra [@feth1964]. Mạch nước cho bạn thứ nước cũ.

## Phép cân đối {#sec:wea-balance}

Bây giờ hãy đọc mạch nước theo chiều ngược lại. Trong đá có bốn khoáng vật đáng kể: thạch anh, một plagioclase nằm giữa oligoclase và andesine, feldspar kali và biotite. Lần thử đầu, hãy bỏ thạch anh ra, vì nó chậm. Hãy cho ba khoáng vật kia biến hết thành kaolinite.

Với biotite, ta dùng dạng magnesium của nó, $\ce{KMg3AlSi3O10(OH)2}$. Sắt của nó ở lại thành gỉ, nên nước không nói gì về sắt:
$$ \ce{2 KMg3AlSi3O10(OH)2 + 14 H+ + H2O -> Al2Si2O5(OH)4 + 2 K+ + 6 Mg^2+ + 4 H4SiO4} . $$ {#eq:wea-biotite}
14 ion hydrogen đến từ 14 phân tử carbon dioxide, và 14 ion hydrogencarbonate ở lại trong nước. Vậy là bảy cho mỗi biotite.

::: example ex:wea-snow-to-spring (Từ tuyết đến mạch thứ nhất)
*Câu hỏi.* Bao nhiêu plagioclase, biotite và feldspar kali đã phản ứng để có một lít nước của mạch theo mùa? Và lượng silica có khớp không?

*Lời giải.* Trước hết trừ phần của tuyết. Một lít nước đã nhận thêm, tính bằng µmol: natri 111,8, calcium 67,6, magnesium 21,8, kali 19,7.

Natri và calcium đến từ plagioclase. Như vậy có $111{,}8+67{,}6 = \qty{179.4}{\micro mol}$ plagioclase, và phần calcium là $67{,}6/179{,}4 = 0{,}38$. Khoáng vật này là An38.

Magnesium đến từ biotite, ba cho mỗi công thức: $21{,}8/3 = \qty{7.3}{\micro mol}$. Biotite mang theo 7,3 kali. Phần kali còn lại, 12,4, đến từ feldspar kali.

Bây giờ đến silica. Ở phần natri của plagioclase, cứ mỗi natri có hai silica đi vào nước (@eq:wea-albite), còn ở phần calcium thì không có (@eq:wea-anorthite). Biotite và feldspar kali cho hai với mỗi công thức:
$$ 2\times\qty{111.8}{} + 2\times\qty{7.3}{} + 2\times\qty{12.4}{} = 263 . $$

*Kiểm tra.* Ta không dùng silica để tìm ba lượng kia. Vì vậy nó được tự do không khớp. Một lít nước đã nhận thêm 270,3 µmol silica, còn phép tính cho 263. Hai số lệch nhau 3 phần trăm.

*Điều này có nghĩa là:* ba khoáng vật và một loại đất sét là đủ để giải thích mạch thứ nhất. Và thứ plagioclase mà nước đòi hỏi, An38, có thật: dưới kính hiển vi, các mẫu đá có từ An26 đến An40 [@feth1964].
:::

::: figure fig:wea-balance {fig=e4-09-balance-of-a-spring width=1}
Phép cân đối cho một lít nước, tính bằng µmol. Mỗi khoáng vật cho đúng những gì phương trình của nó nói. Các hàng cuối so tổng với phần nhận thêm đã đo. Silica không được dùng để tìm các lượng.
:::

## Feldspar làm phần việc chính {#sec:wea-feldspar-works}

Trong 263 µmol silica, 224 đến từ plagioclase. Đó là 85 phần trăm. Thạch anh không có mặt trong phép cân đối, dù một số khối đá ở đây có tới 40 phần trăm thạch anh.

::: figure fig:wea-feldspar-works {fig=e4-09-feldspar-does-the-work width=1}
Silica của mạch thứ nhất đến từ đâu, theo phép cân đối của chúng ta. Thạch anh có nhiều silica nhất và cho ra ít nhất.
:::

Bạn đã có thể đoán được điều này từ @fig:wea-ladder. Trong cốc, plagioclase của những khối đá này tồn tại vài chục nghìn năm, feldspar kali vài trăm nghìn năm, thạch anh hàng chục triệu năm. Nước mang theo thứ *nhanh*, chứ không phải thứ có nhiều.

Bây giờ hãy nhìn acid. Cứ mỗi điện tích dương thì phải có một hydrogencarbonate đi vào nước, và mỗi hydrogencarbonate ấy cần một carbon dioxide.

::: example ex:wea-carbon-in-a-litre (Carbon dioxide trong một lít)
*Câu hỏi.* Tính cho mỗi lít, mạch thứ nhất đã nhận bao nhiêu carbon dioxide khi ở trong đá?

*Lời giải.* Phần điện tích dương nhận thêm là
$$ \qty{111.8}{} + \qty{19.7}{} + 2\times\qty{67.6}{} + 2\times\qty{21.8}{} = \qty{310}{\micro mol} , $$
tức là 310 µmol carbon dioxide. Với 44,0 g/mol, đó là 13,7 mg.

*Kiểm tra.* Phần hydrogencarbonate nhận thêm đo được là 281 µmol, ít hơn mười phần trăm. Bản phân tích tuyết có điện tích âm nhiều hơn điện tích dương 20 µmol, và các tác giả nói rằng hydrogencarbonate của tuyết khó đo. Chỗ hụt này có độ lớn và dấu hợp lí.

*Điều này có nghĩa là:* mưa sạch mang theo 17 µmol carbon dioxide trong một lít (@ex:wea-one-litre). Mạch nước đã dùng hết gấp 18 lần. Tuyết không thể mang đến chừng ấy. Nó đến từ không khí trong đất, tức là từ rễ cây và các sinh vật nhỏ. Các nhà địa hoá học nói điều đó trong một câu: "Đất phải là nguồn của hầu như toàn bộ carbon dioxide" [@feth1964]. Không có sự sống ở phía trên, granite sẽ phong hoá chậm hơn.
:::

## Đường dài cho thêm gì {#sec:wea-the-long-way}

Các mạch quanh năm có hydrogencarbonate gấp ba các mạch theo mùa, nhưng silica chỉ gấp một lần rưỡi. Nếu cùng những khoáng vật ấy cứ tiếp tục cho ra cùng một thứ đất sét thì cả hai phải tăng khoảng cùng một hệ số. Vậy trên đường dài đã có điều gì đó thay đổi.

Giá trị trung bình của chloride cũng tăng gấp đôi. Trông như nước đã bay hơi, nhưng chính các giá trị cao của vài mạch nước tạo ra con số trung bình này. Hãy xếp các mạch thành hàng theo chloride: mạch đứng giữa hàng có 0,45 mg trong một lít, còn mẫu tuyết đứng giữa hàng của nó có 0,4. Nguồn tìm thấy gần như mọi giá trị cao ở nơi đá có đứt gãy. Ở đó, theo nguồn, dường như có nước từ dưới sâu nhiều chloride hơn trộn vào [@feth1964].

Về acid và silica, nguồn nêu hai điều. Nước trong các khe nứt sâu không nhận thêm carbon dioxide mới, nên acid của nó cạn dần. Và silica ngừng tăng khi đạt khoảng 25 mg trong một lít. Một số thứ đất sét gần các mạch này không phải kaolinite mà là những loại giữ lại nhiều silica hơn. Trong một bài tập của chương, bạn tự hỏi mạch thứ hai bằng đúng ba bước ấy, và tìm thấy hai chỗ mà phép cân đối đơn giản không còn khớp.

Một phép cân đối nói ít hơn ta tưởng. Nó nói "ba khoáng vật này *có thể* cho ra thứ nước này". Hornblende, một khoáng vật sẫm màu khác của đá ở đây, cũng có calcium và magnesium. Chỉ một vết calcite trong khe nứt cũng cho nhiều calcium trong thời gian ngắn. Phép cân đối là một câu hỏi đặt cho đá, và kính hiển vi cùng tia X phải trả lời câu hỏi ấy.

::: figure fig:wea-check-rock {fig=e4-09-check-which-rock-is-above width=1}
Hai mạch nước do chúng tôi tự nghĩ ra. Mạch nào đến từ đá vôi, mạch nào đến từ granite?
:::

::: check chk:wea-a-mountain-in-a-spring
1. Mạch nào trong hai mạch của @fig:wea-check-rock đến từ granite? Hãy nêu hai dấu hiệu.
2. Trong một mạch nước bạn thấy chloride nhiều gấp đôi trong tuyết, mà gần đó không có đá nào chứa chloride. Hãy nêu hai điều có thể đã xảy ra với nước trên đường đi.
3. Một plagioclase chỉ có calcium biến thành kaolinite. Bao nhiêu silica đi vào nước? Mạch thứ nhất sẽ trông thế nào nếu mọi plagioclase của nó đều thuộc loại này?
4. Thạch anh chiếm một phần ba khối granite mà hầu như không cho mạch nước chút silica nào. Hãy nói trong một câu vì sao điều này không mâu thuẫn.
:::
