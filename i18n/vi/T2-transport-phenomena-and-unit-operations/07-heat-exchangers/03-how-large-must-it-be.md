---
title: Nó phải lớn bao nhiêu?
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/03-how-large-must-it-be.md
source_hash: c43a0015
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiệt đi qua một bức vách bằng $U$ nhân diện tích nhân độ chênh. Nhưng độ chênh thay đổi dọc theo vách. Vậy bạn đặt độ chênh nào vào công thức?

## Giá trị trung bình của một độ chênh đang tắt dần {#sec:hxr-log}

Trước hết hãy thử lấy mức giữa. Trong một thiết bị, độ chênh là 70 K ở một đầu và 10 K ở đầu kia. Mức giữa của hai số là 40 K. Đó có phải là trung bình công bằng không?

Hãy nhìn @fig:hxr-why-a-log. Độ chênh không giảm theo đường thẳng. Nó giảm nhanh ở chỗ nó lớn, vì ở đó nhiều nhiệt đi qua. Nó giảm chậm ở chỗ nó nhỏ. Vì thế phần lớn bức vách có độ chênh nhỏ, và trung bình công bằng phải nhỏ hơn 40 K.

::: figure fig:hxr-why-a-log {fig=t2-07-why-a-log width=1}
Một độ chênh giảm từ 70 xuống 10 K dọc theo vách. Cứ mỗi mẩu vách bằng nhau lại lấy đi cùng một phần của những gì còn lại. Mức giữa của hai đầu, 40 K, là quá cao. Trung bình công bằng là 30,8 K. Do tính ra.
:::

::: theorem thm:hxr-log-mean (Trung bình của độ chênh) {lean="none: một định lí về mô hình của một cỗ máy, có chứng minh bằng lời và một dòng giải tích"}
Hai dòng chảy dọc hai mặt của một bức vách có diện tích $A$, cùng chiều hoặc ngược chiều. Giả sử $U$ và hai nhiệt dung ở đâu cũng như nhau, và không có nhiệt nào ra phòng. Gọi $\Delta T_1$ và $\Delta T_2$ là độ chênh ở hai đầu. Khi ấy
$$ \dot Q = U A\,\Delta T_\text{lm}, \qquad \Delta T_\text{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)} . $$ {#eq:hxr-log-mean}
Nếu $\Delta T_1 = \Delta T_2$ thì trung bình chính là độ chênh ấy.
:::

::: proof
Hãy đi dọc theo vách từ đầu 1, và đếm lượng nhiệt $q$ đã đi qua cho đến lúc này. Nhiệt độ của mỗi dòng thay đổi tỉ lệ với $q$. Vì thế độ chênh cũng thay đổi tỉ lệ với $q$, và nó đi từ $\Delta T_1$ đến $\Delta T_2$ trong khi $q$ đi từ 0 đến $\dot Q$. Với một mẩu vách nhỏ $\mathrm dA$, điều này nói rằng
$$ \mathrm d(\Delta T) = \frac{\Delta T_2 - \Delta T_1}{\dot Q}\,\mathrm dq, \qquad \mathrm dq = U\,\Delta T\,\mathrm dA . $$
Thay công thức thứ hai vào công thức thứ nhất. Khi ấy độ chênh thay đổi một lượng bằng một số cố định nhân với chính nó:
$$ \frac{\mathrm d(\Delta T)}{\Delta T} = \frac{\Delta T_2 - \Delta T_1}{\dot Q}\,U\,\mathrm dA . $$
Một đại lượng như thế thay đổi cùng một phần trong mỗi mẩu vách bằng nhau. Hãy cộng mọi mẩu lại. Bên trái bạn được $\ln(\Delta T_2/\Delta T_1)$, bên phải là $(\Delta T_2-\Delta T_1)UA/\dot Q$. Giải ra $\dot Q$ là có công thức.
:::

Số $\Delta T_\text{lm}$ là **hiệu nhiệt độ trung bình logarit**. Nó nằm dưới mức giữa của hai đầu và trên số nhỏ hơn. Nếu hai đầu hơn kém nhau chưa đến hai lần thì mức giữa sai chưa đến 4 % (@fig:hxr-three-means). Vậy khi đoán nhanh, ở đó bạn cứ dùng mức giữa. Nếu một đầu gần bằng 0 thì mức giữa sai rất nhiều.

::: figure fig:hxr-three-means {fig=t2-07-three-means width=1}
Ba cách lấy trung bình của hai độ chênh. Một đầu giữ ở 40 K, đầu kia giảm dần. Trung bình logarit nằm giữa mức giữa và trung bình nhân. Do tính ra.
:::

::: example ex:hxr-two-directions (Một công việc, hai chiều chảy)
Một nhà máy muốn làm nguội 1,0 kg/s nước từ 90 xuống 50 °C, bằng 2,0 kg/s nước 20 °C. Vách có $U = 1500$ W/(m² K). Khi cùng chiều nó phải lớn bao nhiêu, và khi ngược chiều thì bao nhiêu?

*Nhiệt.* Nước nóng cho $\dot Q = 1{,}0\times4{,}18\times40 = 167$ kW.

*Nhiệt độ thứ tư.* Dòng lạnh lớn gấp đôi, nên nó chỉ ấm lên một nửa, tức là 20 K. Nó đi ra với 40 °C.

*Ngược chiều.* Ở một đầu, 90 gặp 40 °C, và độ chênh là 50 K. Ở đầu kia, 50 gặp 20 °C, và độ chênh là 30 K. Trung bình là $(50-30)/\ln(50/30) = 39{,}2$ K. Diện tích là $167\,000/(1500\times39{,}2) = 2{,}85$ m².

*Cùng chiều.* Ở một đầu, 90 gặp 20 °C, vậy là 70 K. Ở đầu kia, 50 gặp 40 °C, vậy là 10 K. Trung bình là $(70-10)/\ln7 = 30{,}8$ K. Diện tích là 3,62 m².

*Nhìn lại.* Cùng lượng nhiệt, cùng các dòng, cùng loại vách, nhưng dòng cùng chiều cần nhiều vách hơn 27 %. Nếu nhà máy muốn nước nóng xuống đến 38 °C thì dòng cùng chiều không làm nổi với bất cứ diện tích nào. Dòng ngược chiều thì làm được.
:::

## Diện tích dưới một đường cong {#sec:hxr-area}

Có cách thứ hai để nhìn thấy diện tích. Nó dùng được cả khi $U$ không như nhau ở mọi chỗ, và chúng tôi sẽ dùng nó cho cả nhà máy ở @sec:hxr-pinch.

Muốn cho thêm một kilôoát đi qua, bạn cần một mẩu vách, và mẩu ấy bằng $1/(U\Delta T)$. Độ chênh nhỏ thì mẩu vách lớn. Hãy vẽ $1/(U\Delta T)$ theo lượng nhiệt đã đi qua. Diện tích dưới đường cong này chính là diện tích của vách (@fig:hxr-area-under-a-chance).

::: figure fig:hxr-area-under-a-chance {fig=t2-07-area-under-a-chance width=1}
Mỗi kilôoát cần dải vách của mình, và dải ấy rộng ở chỗ độ chênh nhỏ. Diện tích dưới đường cong là diện tích của thiết bị. Đây là trường hợp cùng chiều của @ex:hxr-two-directions.
:::

Những kilôoát cuối cùng trong hình cần nhiều vách nhất. Trong một thiết bị thật, bạn nhìn thấy được điều đó. Đầu nào có hai nhiệt độ đến gần nhau thì ở đầu ấy có nhiều thép nhất.

## Đơn vị truyền {#sec:hxr-units}

Với trung bình logarit, bạn tìm diện tích từ bốn nhiệt độ. Thường thì câu hỏi lại đi ngược lại. Thiết bị đã có sẵn, và bạn muốn biết nhiệt độ ở các cửa ra. Khi ấy thiếu hai trong bốn số, và không lập được trung bình.

Vậy hãy hỏi cách khác. So với cỡ của mình, một dòng có bao nhiêu vách?

::: definition def:hxr-transfer-unit (Đơn vị truyền) {lean="none: một định nghĩa"}
Một thiết bị trao đổi nhiệt có diện tích $A$ và hệ số truyền nhiệt tổng $U$. Gọi $C_\text{min}$ là số nhỏ hơn trong hai tích $\dot mc_p$. Số **đơn vị truyền** của nó là
$$ N_\text{tu} = \frac{UA}{C_\text{min}} . $$ {#eq:hxr-transfer-unit}
Nó không có đơn vị đo.
:::

Con số này biết kể chuyện. Hãy lấy một mẩu vách có một đơn vị truyền. Nhiệt đi qua nó là $UA$ nhân độ chênh, tức là $C_\text{min}$ nhân độ chênh. Vậy dòng nhỏ thay đổi đúng bằng độ chênh. *Một đơn vị truyền là mẩu vách làm cho một dòng dời đi một độ chênh.* Chín đơn vị làm nó dời đi chín độ chênh.

Số thứ hai nói thiết bị đã đi được bao xa. Điều lớn nhất có thể xảy ra là dòng nhỏ đi hết quãng, đến tận nhiệt độ vào của dòng kia. *Độ hiệu quả* $E$ là phần của quãng ấy mà nó đi được.

::: theorem thm:hxr-effectiveness (Từ số đơn vị đến các cửa ra) {lean="none: một định lí về mô hình của một cỗ máy, có chứng minh trong bài"}
Trong các điều kiện của @thm:hxr-log-mean, đặt $r = C_\text{min}/C_\text{max}$ và viết $N$ thay cho $N_\text{tu}$. Khi ấy, nếu ngược chiều thì
$$ E = \frac{1-e^{-N(1-r)}}{1-r\,e^{-N(1-r)}} \quad\text{khi } r<1, \qquad E = \frac{N}{1+N} \quad\text{khi } r=1, $$ {#eq:hxr-effectiveness}
còn nếu cùng chiều thì
$$ E = \frac{1-e^{-N(1+r)}}{1+r} . $$ {#eq:hxr-effectiveness-co}
:::

::: proof
Gọi $D$ là độ chênh giữa hai nhiệt độ vào. Dòng nhỏ dời đi $ED$, dòng lớn dời đi $rED$.

*Hai dòng bằng nhau, ngược chiều.* Độ chênh ở đâu cũng như nhau, gọi nó là $s$. Dòng lạnh được thêm $N$ độ chênh, và ở cửa ra nó còn thiếu một độ chênh nữa mới đến nhiệt độ vào của dòng nóng. Vậy $D = Ns + s$, và phần đi được là $E = Ns/(Ns+s)$.

*Hai dòng không bằng nhau, ngược chiều.* Ở đầu mà dòng nhỏ đi vào, dòng kia đã dời đi $rED$, và độ chênh là $D-rED$. Ở đầu còn lại, nó là $D-ED$. Trong chứng minh của @thm:hxr-log-mean, logarit của tỉ số hai độ chênh là $UA(\Delta T_1-\Delta T_2)/\dot Q$. Ở đây nó bằng $UA\,(1-r)ED/(C_\text{min}ED) = N(1-r)$. Vậy $(1-rE)/(1-E) = e^{N(1-r)}$. Giải ra $E$.

*Cùng chiều.* Độ chênh bắt đầu ở $D$ và kết thúc ở $D-ED-rED$. Vẫn logarit ấy cho $1-(1+r)E = e^{-N(1+r)}$.
:::

::: figure fig:hxr-effectiveness-curves {fig=t2-07-effectiveness-curves width=1}
Phần $E$ theo số đơn vị truyền, cho hai dòng bằng nhau và cho hai dòng có tỉ số 1 trên 2. Khi ngược chiều, các đường cong leo đến 1. Khi cùng chiều, chúng dừng ở $1/(1+r)$. Do tính ra.
:::

Với hai dòng bằng nhau, công thức đủ ngắn để giữ trong đầu. Một đơn vị cho một nửa, ba đơn vị cho ba phần tư, và chín đơn vị cho chín phần mười (@fig:hxr-effectiveness-curves). Bây giờ ta trả lời nốt được câu hỏi ở trang đầu. Nước 20 °C lên đến 40 °C với một đơn vị, 50 °C với ba, 56 °C với chín, và 58 °C với 19.

::: example ex:hxr-units (Các tấm của nhà máy sữa)
Thiết bị ở @ex:hxr-dairy, cái cho 90 % quay về, lớn bao nhiêu nếu $U = 5000$ W/(m² K)? Và điều gì xảy ra nếu dòng lạnh lớn gấp đôi mà vẫn những tấm ấy?

*Cỡ của nó.* Từ $E = N/(1+N) = 0{,}90$ bạn được $N = 9$. Vậy $A = NC/U = 9\times3900/5000 = 7{,}0$ m². Đó là bằng bốn mặt của một cái tủ quần áo lớn, gấp lại thành một chồng tấm.

*Dòng lạnh lớn hơn.* Bây giờ $C_\text{min} = 3{,}9$ kW/K là của sữa nóng, và $r = 0{,}5$. Ta giữ nguyên $U$, tuy thật ra nó sẽ tăng một chút. Khi ấy $N$ vẫn là 9, và $e^{-4{,}5} = 0{,}0111$. Vậy $E = (1-0{,}0111)/(1-0{,}0056) = 0{,}994$. Sữa nóng nguội từ 74 xuống 4,4 °C. Sữa lạnh nhận cùng lượng nhiệt với khối lượng gấp đôi, nên chỉ lên đến 38,8 °C.

*Nhìn lại.* Dòng nhỏ đi gần hết quãng, còn dòng lớn thì không thể. Muốn làm lạnh một thứ thật kĩ, hãy cho nó một dòng lạnh lớn. Muốn lấy lại nhiệt ở nhiệt độ cao thì hai dòng nên bằng nhau.
:::

## Cái giá của kelvin cuối cùng {#sec:hxr-last-kelvin}

Hãy lật công thức ngắn lại: $N = E/(1-E)$. Muốn lấy lại 80 % cần 4 đơn vị, 90 % cần 9, và 95 % cần 19. Với 97 % là 32. Trong nhà máy sữa, đó là 3,1; 7,0; 14,8 và 25 m² tấm (@fig:hxr-price-of-the-last-kelvin).

::: figure fig:hxr-price-of-the-last-kelvin {fig=t2-07-price-of-the-last-kelvin width=1}
Diện tích các tấm trong nhà máy sữa theo độ chênh còn lại. Mỗi lần độ chênh giảm một nửa thì diện tích tăng gấp đôi, cộng thêm một chút nữa. Tính cho 5000 W/(m² K).
:::

Vậy những phần trăm cuối đắt hơn cả tám mươi phần trăm đầu. Có một điểm mà thêm một mét vuông nữa thì tốn hơn lượng nhiệt nó tiết kiệm được. Điểm ấy ở đâu là tuỳ giá thép và giá nhiệt, và một bài tập sẽ tìm nó. Trong các nhà máy sữa, nó nằm gần 94 đến 95 % [@tetrapakheat2026]. Trong một bộ thông gió nhỏ cho căn hộ thì nó thấp hơn. Có một bộ đã được đo ở @sec:hxr-lab-steps.

::: figure fig:hxr-check-units {fig=t2-07-check-units width=1}
Đường cong của hai dòng bằng nhau khi ngược chiều, và đường khi cùng chiều. Bốn thiết bị được đánh dấu bằng chữ cái.
:::

::: check chk:how-large-must-it-be
1. Hãy nhìn @fig:hxr-check-units. Trong các thiết bị A, B, C và D, cái nào chạy cùng chiều? Thiết bị cho 75 % có bao nhiêu đơn vị?
2. Độ chênh là 20 K ở một đầu và 5 K ở đầu kia. Trung bình logarit là bao nhiêu? Mức giữa của hai số cao quá bao nhiêu phần trăm?
3. Một thiết bị cho hai dòng bằng nhau trả lại 80 %. Có người tăng diện tích của nó lên gấp đôi. Bây giờ bao nhiêu phần quay về?
:::
