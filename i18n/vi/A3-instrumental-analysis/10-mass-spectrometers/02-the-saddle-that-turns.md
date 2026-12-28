---
title: Cái yên ngựa biết quay
source: content/A3-instrumental-analysis/10-mass-spectrometers/02-the-saddle-that-turns.md
source_hash: cefb1ae7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một viên bi không đứng yên được {#sec:msp-saddle}

Đặt một viên bi nhỏ lên giữa một cái yên ngựa. Nó lăn xuống bên trái hoặc bên phải. Nếu chỉ xét theo chiều dọc lưng ngựa thì nó ở lại được, vì ở đó mặt yên dốc lên cả hai phía. Theo chiều ngang lưng ngựa thì mặt yên dốc xuống.

Bây giờ hãy quay cái yên, lúc đầu thật chậm. Viên bi vẫn lăn xuống. Quay nhanh hơn. Ở đúng tốc độ, một điều lạ xảy ra: viên bi ở lại. Nó rung rung quanh chỗ giữa và không rơi.

::: figure fig:msp-turning-saddle {fig=a3-10-turning-saddle width=1}
Một viên bi trên yên ngựa. Khi yên đứng yên, viên bi lăn xuống. Khi yên quay đúng tốc độ, sau mỗi cú đẩy ra là một cú đẩy vào, trước khi viên bi kịp đi mất.
:::

Wolfgang Paul đã mang theo một cái đĩa như thế khi đọc bài diễn từ Nobel năm 1989. Chỉ vài vòng quay trong một giây là đủ cho một viên bi thép [@paul1989]. Đáng để hỏi vì sao. Trong lúc viên bi bắt đầu lăn xuống, mặt yên bên dưới nó thay đổi. Một lát sau, chỗ nó đang đứng lại dốc lên về phía ngoài, và viên bi quay về. Nó chưa kịp đi xa về phía này thì mặt yên lại đổi.

Có hai điều quyết định: yên quay nhanh đến đâu, và viên bi bỏ đi nhanh đến đâu. Trong một điện trường, ion nặng cần nhiều thời gian hơn để bắt đầu chuyển động, vì nó phản ứng chậm. Ion nhẹ thì đi mất ngay. Vì thế cùng một nhịp đổi chiều có thể giữ ion này và để mất ion kia. Đó là toàn bộ ý tưởng của bốn thanh.

## Bốn thanh và hai điện áp {#sec:msp-rods}

Hãy nhìn dọc theo ống, sao cho bạn thấy đầu của bốn thanh. Hai thanh đối diện nhau được nối với nhau. Cặp trái và phải nhận một điện áp, còn cặp trên và dưới nhận đúng điện áp ấy với dấu ngược lại.

Với một ion dương ở giữa, cặp dương đẩy nó lại từ cả hai bên: theo hướng này nó nằm trong một thung lũng. Cặp âm thì kéo: theo hướng kia nó nằm trên một sống núi. Gộp lại, đó là một cái yên ngựa. Nếu các điện áp giữ nguyên, chẳng mấy chốc ion đập vào một trong hai thanh âm.

::: figure fig:msp-rods-at-four-moments {fig=a3-10-rods-at-four-moments width=1}
Bốn thời điểm của một dao động, nhìn dọc theo ống. Các mũi tên cho thấy lực tác dụng lên một ion dương: hướng vào trong từ các thanh dấu cộng, hướng ra ngoài về các thanh dấu trừ. Sau nửa dao động, hai cặp đã đổi vai cho nhau.
:::

Vì thế thiết bị cho hai cặp đổi vai, 1,5 triệu lần trong một giây với các con số của chương này. Ion bay qua ống dọc theo các thanh, đủ chậm để trải qua hơn một trăm dao động như thế, và nó rung quanh chỗ giữa.

::: definition def:msp-quadrupole (Bộ lọc tứ cực) {lean="none: tên của một bộ phận"}
**Bộ lọc tứ cực** là một bộ bốn thanh nằm cạnh nhau. Hai thanh đối diện có cùng điện áp, và hai cặp có điện áp ngược dấu. Trong đó, một điện áp không đổi $U$ được cộng với một điện áp dao động có biên độ $V$.
:::

Điện áp không đổi dùng để làm gì? Trước hết xét cặp trái và phải. Ở đó $U$ dương. Nó đẩy ion trở lại chỗ giữa, và chỉ dao động mới đẩy được ion ra. Ion nhẹ đi theo dao động bằng những bước dài và đập vào hai thanh này. Vậy cặp này loại bỏ những gì *quá nhẹ*.

Bây giờ xét cặp trên và dưới. Ở đó điện áp không đổi là âm, và nó kéo ion ra ngoài suốt cả thời gian. Chỉ dao động mới đưa được ion trở lại. Ion nặng đi theo dao động bằng những bước ngắn, và những bước ấy quá yếu để giữ nó. Vậy cặp này bắt lấy những gì *quá nặng*.

Giữa hai bên còn một khe hẹp cho đúng một loại.

::: figure fig:msp-three-ions-three-paths {fig=a3-10-three-ions-three-paths width=1 interactive=ramp-both-voltages}
Ba ion giữa cùng những thanh ấy, do máy tính tính ra. Phía trên là khoảng cách sang trái hay phải. Phía dưới là khoảng cách lên hay xuống. Ion nhẹ nhất đập vào một thanh ở bên cạnh sau hai dao động. Ion nặng nhất đập vào thanh trên hoặc thanh dưới. Ion của caffeine ở lại. Trên màn hình, bạn tăng cả hai điện áp cùng lúc, và một ion khác đi qua.
:::

## Cái đỉnh của một tam giác {#sec:msp-tip}

Ion nào ở lại thì chỉ cần tính một lần cho mọi trường hợp. Hai con số là đủ. Số thứ nhất tỉ lệ với điện áp không đổi, số thứ hai tỉ lệ với điện áp dao động:

$$ a = \frac{8zeU}{m\,r_0^2\,\Omega^2} , \qquad q = \frac{4zeV}{m\,r_0^2\,\Omega^2} . $$ {#eq:msp-a-and-q}

Ở đây $r_0$ là khoảng cách từ chỗ giữa đến một thanh, và $\Omega$ là $2\pi$ nhân với số dao động trong một giây. Mọi ion có cùng $a$ và $q$ đều chuyển động theo cùng một kiểu, dù cái máy trông thế nào.

Một máy tính cho các ion với đủ mọi giá trị $a$ và $q$ bay thử. Những ion ở lại nằm trong một hình có ba góc (@fig:msp-tip-of-the-triangle). Cạnh trái của hình thuộc về cặp trên và dưới, cạnh phải thuộc về cặp hai bên. Hai cạnh gặp nhau ở một cái đỉnh.

::: figure fig:msp-tip-of-the-triangle {fig=a3-10-tip-of-the-triangle width=1}
Vùng mà các ion ở lại giữa các thanh, do chúng tôi tính. Mỗi ion là một điểm. Khi tỉ số của hai điện áp cố định, mọi điểm nằm trên một đường thẳng đi qua góc ở 0, ion nhẹ ở xa và ion nặng ở gần 0.
:::

::: law law:msp-quadrupole-tip (Chỉ cái đỉnh cho đi qua) {lean="none: các cạnh do máy tính tính ra"}
Giữ cố định tỉ số của hai điện áp. Khi ấy điểm của mọi ion nằm trên một đường thẳng đi qua 0, $a/q = 2U/V$. Nếu đường này chạy sát ngay dưới cái đỉnh ở $a = 0{,}237$ và $q = 0{,}706$, thì chỉ những ion có điểm nằm ở đỉnh mới đi qua:
$$ \frac{m}{z} = \frac{4eV}{\qty{0.706}{}\;r_0^2\,\Omega^2\,u} . $$
Ở đây $u$ là đơn vị khối lượng nguyên tử tính bằng kilôgam. Giá trị $m/z$ đi qua tỉ lệ với điện áp $V$, từng đơn vị một.
:::

Khi không có điện áp không đổi, tức là $a = 0$, tam giác kết thúc ở đâu? Ở $q = 0{,}908$ theo phép tính của chúng tôi. Bài diễn từ của Paul in 0,92 cho cùng điểm ấy [@paul1989]. Chúng tôi đã tính cạnh này hai lần với những bước tính khác nhau, và chúng tôi giữ 0,908. Mọi thứ có $q$ nhỏ hơn đều đi qua, nghĩa là mọi ion đủ nặng. Các thanh không có điện áp không đổi là một cái ống dẫn ion và hầu như không phân loại. Bạn sẽ cần điều này ở @sec:msp-three-sets.

::: example ex:msp-voltages-for-caffeine (Hai điện áp cho một ion)
Các thanh cách chỗ giữa 4,0 mm, và điện áp dao động 1,5 triệu lần trong một giây. Những điện áp nào cho $m/z = 195{,}0877$ đi qua?

$\Omega = 2\pi \times \qty{1.5e6}{1/s} = \qty{9.425e6}{1/s}$. Khối lượng là $195{,}0877 \times \qty{1.6605e-27}{kg} = \qty{3.239e-25}{kg}$. Từ $q = 0{,}706$ suy ra
$$ V = \frac{\qty{0.706}{} \times \qty{3.239e-25}{} \times (\qty{4.0e-3}{})^2 \times (\qty{9.425e6}{})^2}{4 \times \qty{1.602e-19}{}} = \qty{507}{V} . $$
Từ $a = 0{,}237$, cũng cách tính ấy cho $U = \qty{85}{V}$. Tỉ số $U/V$ là 0,168.

Với $m/z = 138{,}0662$, mọi thứ nhỏ đi theo tỉ lệ $138{,}07/195{,}09$: 359 V và 60 V. Cứ thêm một đơn vị $m/z$, bạn cần thêm 2,6 V.
:::

## Vặn cả hai núm {#sec:msp-scan}

Bây giờ bạn đọc được thiết bị làm gì trong một lượt quét. Nó tăng cả hai điện áp cùng lúc và giữ nguyên tỉ số của chúng. Ở mỗi thời điểm chỉ có một loại ion đi qua, trước hết là các ion nhẹ, rồi đến các ion nặng hơn. Đầu dò đếm những gì đến nơi. Một vạch trên màn hình ở 195 có nghĩa là: "khi các điện áp là 507 V và 85 V, có ion đi qua."

::: figure fig:msp-ramp-both-voltages {fig=a3-10-ramp-both-voltages width=1}
Một lượt quét trên giấy. Biên độ dao động lớn dần từ trái sang phải, và điện áp không đổi tăng theo. Phía trên mỗi điện áp là ion đi qua. Ba vạch đứng là của ba ion caffeine ở một năng lượng va chạm trung bình.
:::

Chuyện gì xảy ra ở một $m/z$ mà bạn không có ion nào? Không có gì đi qua, và đầu dò im lặng. Nó vẫn đếm được chút ít, vài xung từ nhiễu của chính nó. Đó là nền của phổ.

Muốn nhìn hết tất cả thì phải trả giá gì? Ở mỗi thời điểm các thanh chỉ cho một loại đi qua, còn mọi ion khác đập vào các thanh và mất đi. Nếu bạn quét từ 50 đến 550, mỗi loại được 1/500 thời gian. Nếu bạn dừng ở một khối lượng, nó được toàn bộ thời gian. Vì thế một ion được đo tốt hơn nhiều khi bạn không đòi cả phổ. Cách chọn này gọi là *theo dõi một ion*, và @sec:msp-pair biến nó thành một công cụ mạnh.

Sự lựa chọn sắc nét đến đâu? Đường thẳng chạy càng sát cái đỉnh thì khe càng hẹp. Với $U/V = 0{,}160$, các thanh của ta cho mọi thứ từ 193 đến 206 đi qua cùng với caffeine. Với 0,167 thì là từ 194,8 đến 196,1. Cái giá phải trả là ion đúng loại cũng bị mất, vì đường bay của chúng đến gần các thanh. Và các ion phải trải qua đủ số dao động. Một ion bay nhanh đã đi hết ống trước khi các thanh kịp quyết định.

::: check chk:msp-which-passes
Dùng @fig:msp-check-which-ion-passes. Đường thẳng có tỉ số của ví dụ trên.

1. Trong ba ion, ion nào đi qua, và hai ion kia thì sao?
2. Bạn tăng cả hai điện áp thêm một phần mười. Ba điểm dời đi đâu, và bây giờ ion nào có thể đi qua?
3. Bạn chỉ tăng riêng điện áp không đổi. Đầu dò thấy gì?
:::

::: figure fig:msp-check-which-ion-passes {fig=a3-10-check-which-ion-passes width=1}
Dùng cho @chk:msp-which-passes. Ba ion là ba điểm ở gần cái đỉnh.
:::

**Nếu không có chất ấy.** Bạn theo dõi $m/z = 195$, và đầu dò đếm được 4000 xung trong một giây. Không có caffeine thì nó đếm được bao nhiêu? Chưa nhìn thì bạn chưa biết. Một phân tử khác có thể có cùng khối lượng. Mẫu lần trước có thể còn đọng trong kim. Vì thế người ta chạy một mẫu trắng *sau* một mẫu đậm, và mẫu trắng ấy là một phần của con số.
