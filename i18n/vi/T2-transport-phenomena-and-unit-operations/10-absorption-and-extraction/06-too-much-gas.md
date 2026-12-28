---
title: Quá nhiều khí
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/06-too-much-gas.md
source_hash: 211c96ce
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến giờ, mọi thứ đều nói về chiều cao. Vậy cái gì định ra *bề ngang*? Bạn có thể thổi khí thật nhanh qua một cái tháp hẹp, và đỡ tốn thép. Hãy thử trong đầu, và vặn khí lên.

## Nước không xuống được nữa {#sec:abx-flooding}

Nước đi xuống vì nó nặng. Khí đi lên vì có quạt đẩy, và nó cọ vào mọi cái vòng ướt trên đường. Khi khí chậm, nước hầu như không thấy gì. Khi khí nhanh hơn, nó níu nước lại, và lớp nước dày lên. Bây giờ khí có ít chỗ hơn, nên nó đi còn nhanh hơn và níu nước lại còn mạnh hơn. Bạn thấy chuyện này dẫn đến đâu rồi đấy (@fig:abx-flooding-four-steps).

::: figure fig:abx-flooding-four-steps {fig=t2-10-flooding-four-steps width=1}
Bốn cái tháp với cùng một lượng nước và ngày càng nhiều khí. Ở tháp thứ nhất, nước chảy. Ở tháp thứ hai, lớp nước dày lên. Ở tháp thứ ba, nước đứng lại giữa các vòng. Ở tháp thứ tư, nước dâng lên, và khí sủi bọt qua một cái tháp đầy. Hình vẽ, không tính ra.
:::

::: definition def:abx-flooding (Sự sặc) {lean="none: một định nghĩa"}
Một cái tháp có khí và chất lỏng chảy ngược chiều đến giới hạn **sặc** khi khí níu lại nhiều chất lỏng đến mức chất lỏng không chảy xuống kịp với lượng đi vào nữa. Chất lỏng lấp đầy chỗ trống giữa các vật đệm, và độ giảm áp suất vọt lên.
:::

Để tính độ giảm áp suất, hãy lấy *mô hình* tầng hạt ở Chương 6 và cho một lớp nước chảy xuống trên vật đệm. Khí cọ vào lớp nước, và lớp nước chiếm chỗ của khí. @fig:abx-pressure-before-flooding cho thấy kết quả. Trong tháp khô, độ giảm áp suất tăng gần như theo bình phương của tốc độ. Trong tháp ướt, đường cong chạy phía trên đường của tháp khô một chút. Rồi nó uốn lên, và ở 3,0 m/s thì mô hình của chúng tôi không còn lời giải nào cho trạng thái dừng nữa. Đó là lúc tháp bị sặc.

::: figure fig:abx-pressure-before-flooding {fig=t2-10-pressure-before-flooding width=1}
Độ giảm áp suất trên mỗi mét tháp theo tốc độ của khí, khi khô và khi có nước. Mô hình của chính chúng tôi, cho một lớp đệm có 200 m² trong mỗi mét khối. Cả hai thang đo đều đi theo từng nấc mười lần. Với các vật đệm thật thì người ta đo, và đường cong của chúng có cùng dáng. Do tính ra.
:::

Từ mô hình này, hãy lấy cái dáng, đừng lấy các con số. Với vật đệm thật, người ta đo giới hạn ấy, và một bài báo về các tốc độ gây sặc đã đăng trên một tạp chí vào năm 1938 [@sherwood1938].

## Bề ngang của một cái tháp {#sec:abx-width}

Bây giờ thì bề ngang dễ tính. Nhà máy giữ khoảng cách với lúc sặc, chẳng hạn chạy ở 70 phần trăm của giới hạn. Đó là số tròn của chúng tôi. Trong mô hình, nó là 2,1 m/s. Lưu lượng khí $\dot V$ đã cho sẵn, và diện tích của tháp là $\dot V/u$.

::: example ex:abx-width (Khí nhiều gấp đôi)
Một dòng khí 1 m³/s đi qua tháp với tốc độ 2,1 m/s. Tháp rộng bao nhiêu, và rộng bao nhiêu với 2 và 4 m³/s?

*Diện tích* là $1/2{,}1 = 0{,}48$ m². Hình tròn có diện tích ấy có đường kính $\sqrt{4\times0{,}48/\pi} = 0{,}78$ m.

*Khí gấp đôi* cần diện tích gấp đôi, nên đường kính tăng $\sqrt2$ lần, thành 1,10 m. *Khí gấp bốn* cho 1,56 m.

*Nhìn lại.* Chiều cao không đổi, chừng nào tốc độ, vật đệm và độ tinh khiết còn như cũ. Vậy *lượng khí định ra bề ngang, còn độ tinh khiết định ra chiều cao.*
:::

Tốc độ làm gì với chiều cao? Theo @eq:abx-unit-height, một đơn vị là $u/(k_\mathrm{o}a_\mathrm{p})$. Với tốc độ bằng một nửa, tháp thấp đi một nửa và có diện tích gấp đôi, nên thể tích của nó vẫn thế, nếu $k_\mathrm{o}$ không đổi. Tháp rộng và thấp thì quạt đẩy nhẹ hơn. Tháp hẹp và cao thì tốn ít đất hơn và cần cái mái nhỏ hơn. Gần lúc sặc thì quạt phải làm việc nặng nhất.

Còn vì sao không dùng cát? Vật đệm nhỏ hơn thì có nhiều bề mặt hơn, nên đơn vị của nó thấp hơn. Nhưng các khe của nó hẹp, và nước bịt chúng lại sớm hơn. Trong mô hình của chúng tôi, vật đệm 100 m²/m³ bị sặc ở 4,3 m/s, loại 200 ở 3,0 và loại 400 ở 2,1. Bề mặt gấp bốn thì phải trả bằng một nửa tốc độ. Cát thì sẽ sặc ngay lập tức.

Vậy lại một lần nữa, cái tháp có hai núm kéo về hai phía ngược nhau. Bạn đã thấy điều này ở hồi lưu, ở lượng nước ít nhất và ở các giọt trong bình trộn. *Cái máy nào nhỏ hết mức có thể thì cũng làm việc sát giới hạn của chính nó.*

::: check chk:too-much-gas
1. Một cái tháp bị sặc. Hãy nêu hai việc mà người đứng ở quạt và ở vòi có thể làm ngay.
2. Lưu lượng khí của một nhà máy tăng 44 phần trăm. Người ta xây một cái tháp thứ hai cho toàn bộ khí ấy, với cùng tốc độ. Nó rộng hơn bao nhiêu, và cao hơn bao nhiêu?
3. Độ giảm áp suất của một cái tháp ướt tăng gấp đôi, trong khi lưu lượng khí chỉ tăng năm phần trăm. Điều này cho bạn biết gì?
:::
