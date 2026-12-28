---
title: Đường dài xuyên qua sản phẩm
source: content/M2-solid-state-chemistry/12-making-solids/02-the-long-way-through-the-product.md
source_hash: 0d6d4bfb
translator: agent:vi-2026-12
reviewed_by: ""
---

Lớp spinel đầu tiên nằm giữa hai hạt và ngăn chúng lại. Nếu không có gì đi qua nó, phản ứng đến đây là hết, với một lớp vỏ dày vài ô mạng. Nhưng lớp vỏ vẫn dày lên. Trong một loại đá núi lửa ở Đức, người ta đã tìm thấy một tinh thể aluminium oxide có cả một lớp áo spinel bọc quanh [@schuster2023]. Vậy có cái gì đó đi xuyên qua bức tường. Ai đi?

## Ai đi? {#sec:mks-who-walks}

Hai oxide có ba loại ion: $\ce{Mg^2+}$, $\ce{Al^3+}$ và $\ce{O^2-}$. Các ion oxide lớn nhất, và chúng làm nên bộ khung của cả ba tinh thể. Chúng ở lại. Chỉ ở phía aluminium oxide, các lớp của chúng trượt sang một cách xếp khác [@li2018spinel]. Các ion kim loại nhỏ thì đi, từ chỗ trống này sang chỗ trống kế tiếp (@def:vac-vacancy).

Chúng đi *ngược chiều* nhau. Ion magnesium đi về phía aluminium oxide, còn ion nhôm đi về phía magnesium oxide [@li2018spinel]. Và chúng phải giữ cho một bảng cân đối luôn đúng. Ion magnesium mang hai điện tích, ion nhôm mang ba. Nếu mỗi loại đi một ion, thì sau mỗi lượt, một bên thừa một điện tích. Chỉ vài lượt như thế là điện trường giữ tất cả lại. Vậy ba ion magnesium đi về một phía trong khi hai ion nhôm đi về phía kia. Như thế mỗi chiều có sáu điện tích (@fig:mks-pass).

::: figure fig:mks-pass {fig=m2-12-ions-pass-each-other width=1}
Ba ion sang phải, hai ion sang trái, và mỗi chiều có sáu điện tích. Các ion oxide của bộ khung không được vẽ.
:::

Ở hai đầu, chuyện gì xảy ra? Hãy viết cả hai phương trình và kiểm tra chúng.
$$ \ce{2 Al^3+ + 4 MgO -> MgAl2O4 + 3 Mg^2+} $$ {#eq:mks-left}
$$ \ce{3 Mg^2+ + 4 Al2O3 -> 3 MgAl2O4 + 2 Al^3+} $$ {#eq:mks-right}

Ở phía magnesium oxide có một phần spinel sinh ra, ở phía aluminium oxide có ba. Những ion rời bên này đúng là những ion bên kia cần. Cộng hai phương trình lại thì mọi ion triệt tiêu. Còn lại bốn lần @eq:mks-spinel.

Điều này nói trước một thứ mà người ta có thể đi tìm. Ranh giới cũ giữa hai hạt không nằm ở chính giữa lớp mới. Một phần tư spinel nằm ở bên này ranh giới, ba phần tư ở bên kia. Nó suy ra từ việc đếm điện tích, và người ta đã thấy nó dưới kính hiển vi. Trong những lớp dày hơn 10 µm, phần ở phía magnesium oxide chiếm khoảng 25 phần trăm cả lớp, phần kia khoảng 75 phần trăm [@li2018spinel].

## Mỗi bước một chậm hơn {#sec:mks-root}

Đi xuyên qua một bức tường mỏng thì nhanh, qua một bức tường dày thì chậm. Nhưng bức tường làm bằng sản phẩm. Vậy có càng nhiều sản phẩm thì mọi thứ càng chậm. Chậm đi chính xác thế nào?

::: derivation der:mks-root-of-time (Căn bậc hai của thời gian) {lean="none: một mô hình với một hằng số, lấy tích phân một lần"}
*Mô hình.* Một lớp sản phẩm phẳng có bề dày $\ell$. Ở hai mặt của nó, các chất rắn cân bằng với hàng xóm của mình, nên sự chênh lệch đẩy các ion từ mặt này sang mặt kia là cố định. Chuyến đi thì chậm, còn phản ứng ở hai mặt thì nhanh.

*Bước 1.* Theo định luật Fick, mật độ dòng tỉ lệ với độ dốc (@law:stw-fick). Một chênh lệch cố định trên bề dày $\ell$ có độ dốc tỉ lệ với $1/\ell$.

*Bước 2.* Mỗi ion đi đến nơi làm ra cùng một mẩu lớp mới. Vậy lớp dày lên nhanh đúng như các ion đi đến:
$$ \frac{\mathrm{d}\ell}{\mathrm{d}t} = \frac{D_\mathrm{eff}}{\ell} . $$ {#eq:mks-rate}
Mọi thứ không đổi đã nằm trong $D_\mathrm{eff}$: các hệ số khuếch tán, sự chênh lệch, và thể tích chất rắn mới cho mỗi ion. Đơn vị của nó là m²/s.

*Bước 3.* Chuyển $\ell$ sang vế trái và cộng dồn từ lúc bắt đầu, khi $\ell = 0$:
$$ \int_0^{\ell} \ell'\,\mathrm{d}\ell' = \int_0^t D_\mathrm{eff}\,\mathrm{d}t' , \qquad \frac{\ell^2}{2} = D_\mathrm{eff}\,t . $$
$$ \ell^2 = 2 D_\mathrm{eff}\, t $$ {#eq:mks-root}

*Nhìn lại.* Đây là chiếc đồng hồ của @eq:stw-clock, với lớp sản phẩm ở chỗ của quãng đường. Trong chương ấy, một đám đông toả ra một cách ngẫu nhiên. Ở đây, một bức tường dày lên và làm chậm chính những người xây nó. Cả hai đều cho căn bậc hai, vì trong cả hai, đường đi gồm những chuyến mà phần lớn các bước triệt tiêu nhau.
:::

::: figure fig:mks-wall {fig=m2-12-product-is-the-wall width=1 interactive=product-is-the-wall}
Sản phẩm là bức tường. Sau thời gian gấp bốn, nó dày gấp đôi. Trên màn hình, bạn dời thời gian và thấy lớp này cùng tốc độ của nó thay đổi ra sao. Một mô hình với $D_\mathrm{eff} = \qty{1e-15}{m^2/s}$.
:::

::: example ex:mks-twice-as-thick (Dày gấp đôi)
Sau một giờ, một lớp dày 2 µm. Khi nào nó dày 4 µm, và khi nào 20 µm?

Theo @eq:mks-root, thời gian tỉ lệ với bình phương của bề dày. Dày gấp đôi cần $2^2 = 4$ giờ. Dày gấp mười cần $10^2 = 100$ giờ, tức bốn ngày.

*Nhìn lại.* 2 µm đầu tiên mất một giờ. 2 µm *tiếp theo* mất ba giờ. Đoạn từ 18 đến 20 µm mất 19 giờ, vì $10^2 - 9^2 = 19$. Mà đoạn nào trong số ấy cũng thêm vào cùng một lượng chất rắn.
:::

Làm sao thấy được định luật này trong một dãy điểm đo? Một đường cong thoải dần có thể là nhiều thứ. Vậy hãy vẽ bề dày theo $\sqrt t$. Nếu định luật đúng, các điểm nằm trên một đường thẳng đi qua số 0 (@fig:mks-root).

::: figure fig:mks-root {fig=m2-12-root-of-time width=1}
Cùng một lớp, vẽ hai lần: theo thời gian, và theo căn bậc hai của thời gian. Ở bên phải, định luật là một đường thẳng, và mắt người kiểm tra được một đường thẳng.
:::

## Chiếc đồng hồ của một hạt {#sec:mks-clock}

Bây giờ hãy đặt số vào. Lấy $D_\mathrm{eff}$ nào? Trong chất rắn, nó có thể gần như bằng bất cứ giá trị nào (@sec:stw-solid), và nó tăng nhanh theo nhiệt độ. Chúng tôi chọn $\qty{1e-15}{m^2/s}$. Đây là *một giá trị mô hình của chúng tôi*, không phải giá trị của spinel. Chúng tôi lấy nó vì nó cho ra những khoảng thời gian mà người ta hình dung được.

::: example ex:mks-grains (Ba cỡ hạt và một công thức)
Bao lâu thì lớp sản phẩm dày bằng một hạt?
$$ t = \frac{\ell^2}{2D_\mathrm{eff}} $$ {#eq:mks-time}

| Hạt | Thời gian theo giây | Thời gian dễ hình dung |
| --- | ---: | --- |
| 1 µm | $5 \times 10^2$ | 8 phút |
| 10 µm | $5 \times 10^4$ | 14 giờ |
| 1 cm | $5 \times 10^{10}$ | 1600 năm |

*Nhìn lại.* Cùng một chất, cùng một nhiệt độ và cùng một $D_\mathrm{eff}$. Chỉ có khoảng cách thay đổi, và câu trả lời đi từ một lần nghỉ uống trà đến quãng thời gian từ khi Đế quốc La Mã kết thúc.
:::

::: figure fig:mks-time {fig=m2-12-time-against-grain width=1 interactive=time-against-grain}
Thời gian theo cỡ hạt, trên giấy có luỹ thừa của mười ở cả hai trục. Sang trái một nấc là hạt nhỏ hơn mười lần, và thời gian xuống hai nấc. Trên màn hình, bạn dời cỡ hạt và hệ số khuếch tán. Giá trị $\qty{1e-15}{m^2/s}$ là một mô hình.
:::

*Dự đoán của bạn.* Hạt nhỏ hơn mười lần thì xong sớm hơn một trăm lần. Nếu bạn nói mười lần, bạn đã nghĩ đến một người đi đều bước. Nếu bạn nói một nghìn lần, bạn đã đếm số hạt. Đúng là số hạt nhiều gấp một nghìn, nhưng tất cả phản ứng cùng một lúc, cạnh nhau. Nếu bạn nói "vẫn lâu như trước", bạn đã nghĩ đến lượng chất, mà lượng chất chỉ cho biết được lợi bao nhiêu.

Hạt nhỏ còn cho ta món quà thứ hai. Phần bề mặt của nó lớn hơn.

::: example ex:mks-faces (Các mặt của một gam)
Một gam MgO được cắt thành những khối lập phương cạnh $a$. Tất cả các mặt cộng lại rộng bao nhiêu?

Một khối có thể tích $a^3$ và các mặt $6a^2$. Tính cho mỗi đơn vị thể tích là $6/a$. Khối lượng riêng là $40{,}304/11{,}25 = \qty{3.58}{g/cm^3}$, hay $\qty{3.58e6}{g/m^3}$. Vậy một gam có
$$ \frac{6}{\rho a} = \frac{6}{\qty{3.58e6}{g/m^3} \times \qty{10e-6}{m}} = \qty{0.17}{m^2/g} . $$
Với khối 1 µm, đó là 1,7 m². Với một khối duy nhất nặng một gam, đó là 0,0003 m², hay 3 cm².

*Nhìn lại.* Nhỏ hơn mười lần thì các mặt rộng gấp mười. Các mặt chỉ tăng mười lần, còn thời gian giảm một trăm lần. Vậy điều quan trọng hơn là *đường đi*, không phải bề mặt. Khi ai đó nói bột mịn phản ứng nhanh hơn "vì bề mặt lớn", đó mới là một nửa câu chuyện.
:::

## Nơi định luật dừng lại {#sec:mks-law-ends}

Có ba điều không nằm trong mô hình.

*Lớp mỏng lúc bắt đầu.* Khi bức tường còn mỏng, chuyến đi nhanh, và phản ứng ở hai mặt trở thành phần chậm. Khi ấy lớp dày lên đều đặn. Người ta đã theo dõi được điều này ở spinel: những lớp từ 20 đến 400 nm dày lên theo đường thẳng đối với thời gian, còn những lớp từ 10 đến 100 µm theo căn bậc hai [@li2018spinel].

*Hạt tròn.* Trên một hạt tròn, lớp này nhỏ dần khi nó tiến vào trong, và cuối cùng hai phía gặp nhau. Vậy câu "một hạt cần $\ell^2/2D$" chỉ đúng trong phạm vi vài lần. So với chênh lệch giữa một lần nghỉ uống trà và một đế quốc thì điều đó không đáng kể.

*Nhiệt độ.* Nó ẩn trong $D_\mathrm{eff}$. Mỗi bước của ion phải vượt một ngọn đồi nhỏ, nên $D_\mathrm{eff}$ tăng khi nóng lên, như mọi tốc độ (@eq:bol-factor). Vì thế người ta làm những chất rắn này ở nhiệt độ cao. Nhưng nhiệt thì tốn kém, và có những chất rắn không chịu được nó, như bạn sẽ thấy ở @sec:mks-heat-destroys.

::: figure fig:mks-check-half {fig=m2-12-check-half-the-grain width=0.75}
Cỡ hạt và thời gian của một chất bột. Ta biết một điểm.
:::

::: check chk:mks-half-grain
1. Trong @fig:mks-check-half, một chất bột có hạt 10 µm cần 14 giờ. Trong các dấu a, b và c, dấu nào ứng với hạt 5 µm?
2. Một lớp dày lên đến 3,0 µm sau 9 giờ. Sau 1 giờ nó dày bao nhiêu, và sau 36 giờ nó sẽ dày bao nhiêu?
3. Có người dừng phản ứng ở giữa chừng, nghiền lại bột rồi làm tiếp. Vì sao việc ấy có ích, dù không hạt nào nhỏ đi nhiều?
4. Một phòng thí nghiệm muốn cùng phản ứng ấy xong sớm hơn mười lần, và chỉ được đổi cỡ hạt. Hạt phải mịn đến đâu?
:::
