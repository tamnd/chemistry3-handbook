---
title: Đếm số mảnh
source: content/P3-chemical-thermodynamics/11-salt-on-the-road/02-count-the-pieces.md
source_hash: 96d32807
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật ở mục trước cần một phép đếm hạt. Trong ô *Dự đoán*, bạn đã so 30 g muối với 30 g đường trong 500 g nước. Bây giờ hãy đếm.

## Muối đấu với đường {#sec:osm-pieces}

Một mol đường, $\ce{C12H22O11}$, là 342 g. Các phân tử của nó rời tinh thể từng cái một và vẫn nguyên vẹn. Một mol muối ăn, $\ce{NaCl}$, là 58,4 g. Nó rã thành ion, và mỗi mol cho hai mol hạt.

| 30 g trong 500 g nước | đường | muối |
| --- | --- | --- |
| số mol | 0,0876 | 0,513 |
| nồng độ molan, mol/kg | 0,175 | 1,027 |
| số hạt, mol/kg | 0,175 | 2,05 |
| độ hạ theo @eq:osm-freezing, K | 0,33 | 3,8 |

Muối thắng với hệ số 11,7. Hệ số 5,9 đến từ đơn vị nhẹ hơn, và hệ số 2 đến từ hai ion. Con số bạn đoán có nhỏ hơn không? Hầu hết mọi người nghĩ đến khối lượng, còn điểm đông đặc thì đếm số mảnh.

@fig:osm-pieces cho phép đếm ấy với ba chất tan, và trong hình động, bạn đổi được chất tan và số đơn vị. Với một muối, ta viết một hệ số ở trước nồng độ molan:

$$ \Delta T = i\,K_\mathrm{f}\,b. $$ {#eq:osm-i}

Ở đây $b$ đếm số đơn vị mà bạn đã cân, còn $i$ là số hạt mà mỗi đơn vị cho ra. Nếu mọi ion đều tự do và không để ý đến nhau thì $i$ bằng 1 với đường, 2 với $\ce{NaCl}$ và 3 với $\ce{CaCl2}$.

::: figure fig:osm-pieces {fig=p3-11-count-the-pieces width=1 interactive=p3-count-the-pieces}
Sáu đơn vị của ba chất tan trong cùng một lượng nước. Đường cho 6 hạt, muối ăn 12 và calcium chloride 18. Nước thì không được vẽ.
:::

## Nhỏ hơn hai một chút {#sec:osm-not-quite-two}

Bây giờ hãy quay ngược định luật lại. Đo $\Delta T$ thì có $i$. Đó là số mà cái nhiệt kế đếm được.

| $b$, mol/kg | 0,01 | 0,1 | 0,5 | 1 |
| --- | --- | --- | --- | --- |
| đường | 1,00 | 1,01 | 1,05 | 1,11 |
| $\ce{NaCl}$ | 1,94 | 1,87 | 1,81 | 1,81 |
| $\ce{CaCl2}$ | 2,75 | 2,60 | 2,68 | 3,15 |
| $\ce{MgSO4}$ | 1,53 | 1,21 | 1,07 | 1,09 |

Mọi con số đều lấy từ những điểm đông đặc được sưu tập năm 1928 [@hall1928]. @fig:osm-lowering-of-four vẽ các độ hạ.

::: figure fig:osm-lowering-of-four {fig=p3-11-lowering-of-four width=0.95}
Bốn chất tan làm điểm đông đặc của nước hạ xuống bao nhiêu. Các đường mảnh là quy tắc lí tưởng cho một, hai và ba hạt. Dữ liệu: [@hall1928].
:::

Muối ăn bắt đầu ở gần 2 rồi mất đi một ít. Vì sao? Mỗi ion mang điện, và quanh mỗi ion sodium, tính trung bình, có nhiều ion chloride hơn ở nơi khác một chút. Một ion như thế không hoàn toàn tự do. Nó không hành xử như một hạt trọn vẹn. Dung dịch càng loãng thì các ion càng xa nhau, và $i$ càng gần 2. Chương 6 của A1 nhìn vào đám mây ion này (@sec:act-cloud).

Hãy nhìn hàng cuối. Muối Epsom là magnesium sulfate, $\ce{MgSO4.7H2O}$, và một đơn vị cho hai ion. Nhưng mỗi ion mang hai điện tích, nên lực kéo giữa chúng mạnh gấp bốn. Ngay ở 0,01 mol/kg, số đếm được chỉ là 1,5. Ở 1 mol/kg, nó là 1,1, như thể muối này không cho nhiều mảnh hơn đường. Nhiều ion ở lại với nhau thành cặp (@fig:osm-epsom-pairs). Đừng coi hình ấy là ảnh chụp: nhiệt kế chỉ đếm, nó không thấy ion nào ở gần ion nào.

::: figure fig:osm-epsom-pairs {fig=p3-11-epsom-pairs width=0.95}
Cùng một số ion, bên mang một điện tích và bên mang hai điện tích. Các cặp là hình vẽ của điều mà phép đếm cho biết: khi có hai điện tích, nhiều ion không hành xử như ion tự do.
:::

Còn hàng đầu tiên? Đường đi về phía kia, lên trên 1. Calcium chloride ở 1 mol/kg cũng vậy, nó "cho ra" hơn ba mảnh. Ở đó không có gì vỡ thêm. Các hạt giữ nước ở sát mình, và chỗ nước này không còn tự do để làm dung môi. Trong một dung dịch đặc, số nước còn lại ít hơn số nước bạn đã cân vào. Vậy $i$ không chỉ là một phép đếm. Nó chứa mọi thứ mà quy tắc lí tưởng đã bỏ qua.

Với các muối, có một cách thứ hai để viết cùng điều ấy, và các bảng về nước muối dùng cách này. Lấy ảnh hưởng thật lên $\mu$ chia cho ảnh hưởng lí tưởng của những ion trọn vẹn. Thương số ấy là *hệ số thẩm thấu* $\varphi$:

$$ -\ln a_\mathrm{w} = \varphi\,\nu\,M_\mathrm{w}\,b, $$ {#eq:osm-phi}

với $\nu = 2$ cho $\ce{NaCl}$. Nếu không có gì lệch thì $\varphi$ bằng 1. @fig:osm-phi vẽ nó cho muối ăn ở 25 °C, từ nước rất loãng đến nước muối đặc nhất. Nó giảm xuống 0,92, nơi các ion giữ nhau. Rồi nó tăng, đi qua 1 ở khoảng 2,3 mol/kg và đạt 1,27 ở 6 mol/kg, nơi các ion giữ nước.

::: figure fig:osm-phi {fig=p3-11-osmotic-coefficient-of-salt width=0.9}
Hệ số thẩm thấu của muối ăn ở 25 °C. Dưới 1, nước muối làm $\mu$ của nước giảm ít hơn mức các ion tự do sẽ làm, trên 1 thì giảm nhiều hơn. Dữ liệu: [@pitzer1984].
:::

::: example ex:osm-five-brines (Bốn cốc nước muối)
Bạn hoà 10, 20, 30 và 50 g muối, mỗi phần vào 500 g nước. Chúng bắt đầu đông khi nào?

Cốc đầu có $10/58{,}44 = 0{,}171$ mol trong 0,5 kg, nên $b = 0{,}342$ mol/kg. Mỗi đơn vị cho hai hạt, vậy $\Delta T = 2 \times 1{,}86 \times 0{,}342 = 1{,}27$ K.

| muối trong 500 g nước | 10 g | 20 g | 30 g | 50 g |
| --- | --- | --- | --- | --- |
| $b$, mol/kg | 0,342 | 0,684 | 1,027 | 1,711 |
| quy tắc lí tưởng, °C | −1,27 | −2,55 | −3,82 | −6,37 |
| đo được, °C | −1,16 | −2,30 | −3,46 | −5,86 |

Hàng cuối đọc từ bảng của Hall và Sherrill [@hall1928]. Quy tắc cho số lớn hơn từ 8 đến 11 phần trăm. *Điều này cho bạn biết gì?* Với $i = 1{,}82$ thay cho 2, quy tắc khớp với cả bốn cốc, lệch không quá 2 phần trăm. Một con số lấy từ một cốc chữa được cả hàng. Trong @lab:osm-freezing, bạn có thể tự đi tìm con số ấy.
:::

## Cân một phân tử bằng nhiệt kế {#sec:osm-molar-mass}

Bây giờ hãy dùng phép đếm cho việc khác. Một nhà hoá học có một thứ bột trắng và không biết khối lượng phân tử của nó. Cô hoà 10 g vào 100 g nước rồi xem khi nào nó đông. Độ hạ cho số mol, còn số gam thì cô biết. Vậy một mol có khối lượng

$$ M = \frac{K_\mathrm{f} \times \qty{100}{g/kg}}{\Delta T}. $$

::: figure fig:osm-molar-mass {fig=p3-11-molar-mass-from-ice width=0.95}
10 g của một chất trong 100 g nước làm gì với điểm đông đặc. Đường cong là quy tắc lí tưởng cho những phân tử nguyên vẹn. Các chấm là số đo được. Đường mía, glucose, glycerol và ethanol nằm gần đường cong. Muối ăn và calcium chloride nằm ở trên nó rất xa. Dữ liệu: [@hall1928].
:::

@fig:osm-molar-mass có sáu chất. Glucose làm hạ 1,05 K, và từ đó có 177 g/mol. Công thức hoá học nói 180. Đường mía cho 332 chứ không phải 342, vì 10 phần trăm thì không còn là dung dịch loãng. Với muối, bạn được 32 g/mol. Không có đơn vị $\ce{NaCl}$ nào nhẹ như thế! Số ấy lớn hơn một nửa của 58,4 một chút. Cái nhiệt kế đã cho bạn biết rằng đơn vị ấy nằm thành hai mảnh.

Vào những năm 1880, đây là tin mới. François-Marie Raoult hoà hết chất này đến chất khác vào nước rồi đo xem nước đá xuất hiện ở đâu. Các chất hữu cơ cho gần như cùng một độ hạ với mỗi mol. Các muối của natri và kali cho gấp đôi [@raoult1884]. Svante Arrhenius rút ra kết luận năm 1887: trong nước, một muối như thế nằm thành từng mảnh. Ông đếm số mảnh theo một cách thứ hai, từ dòng điện mà dung dịch dẫn được. Với muối ăn, nước đá cho ông $i = 1{,}90$ và dòng điện cho 1,82 [@arrhenius1887]. @sec:osm-history kể hai cách ấy đã gặp nhau thế nào.

::: check chk:osm-pieces
@fig:osm-check-pieces cho bốn cái cốc có cùng một lượng nước. Mỗi đơn vị cho vào thuộc một trong ba loại: phân tử giữ nguyên vẹn, muối có hai ion, hoặc muối có ba ion.

1. Trong mỗi cốc có bao nhiêu hạt tự do?
2. Xếp các cốc theo điểm đông đặc, thấp nhất đứng đầu.
3. Theo quy tắc lí tưởng, hai cốc nào đông đặc ở cùng một nhiệt độ?
4. Trong cốc D, mỗi ion mang hai điện tích. Điểm đông đặc đo được sẽ cao hơn hay thấp hơn điều quy tắc lí tưởng nói?
:::

::: figure fig:osm-check-pieces {fig=p3-11-check-pieces width=1}
Dùng cho @chk:osm-pieces. Bốn cái cốc, nước không được vẽ.
:::
