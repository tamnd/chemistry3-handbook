---
title: Một ngón tay trên mặt kính
source: content/M3-materials-chemistry/07-materials-that-answer-to-a-field/05-a-finger-on-the-glass.md
source_hash: 5105306d
translator: agent:vi-2026-12
reviewed_by: ""
---
Khi bạn vẽ trên điện thoại, không có gì chuyển động. Mặt kính không nhường, không công tắc nào đóng lại, và không chi tiết nào hỏi đến hơi ấm. Vậy mà nét vẽ đi theo ngón tay bạn. Mặt kính cảm thấy gì?

## Bạn là tấm thứ hai {#sec:fie-other-plate}

::: figure fig:fie-finger-steals {fig=m3-07-finger-steals-a-field width=1}
Lát cắt qua mặt kính của một màn hình. Bên dưới có hai dải, và các đường sức điện trường đi từ dải này sang dải kia. Ở bên phải, một ngón tay lấy đi vài đường. Hình vẽ, không theo tỉ lệ.
:::

Dưới mặt kính là một lưới gồm những dải mỏng, theo hàng và theo cột, làm từ một chất rắn dẫn điện mà cho ánh sáng đi qua [@wikipediatouchscreen2026]. Chỗ một hàng cắt một cột, hai dải làm thành một tụ điện nhỏ. Màn hình có 12 hàng và 16 cột thì có 192 tụ như thế [@wikipediacapacitivesensing2026]. Một phần điện trường giữa hàng và cột đi đường vòng: lên qua mặt kính, ra ngoài không khí rồi quay về.

Bây giờ một ngón tay đến. Trong người bạn có nhiều nước mặn, và nước mặn dẫn điện. Vì thế một phần điện trường đáng lẽ quay về thì lại kết thúc trên da bạn. Dải kia mất phần ấy. Điện dung giữa hàng và cột nhỏ đi, và một con chip lần lượt hỏi mọi chỗ cắt nhau sẽ thấy chuyện xảy ra ở đâu.

Còn một câu hỏi. Tụ điện cần một đường về cho điện tích, mà bạn thì không cầm sợi dây kia. Làm sao bạn là một tấm được?

Bạn lớn. Hãy lấy một quả cầu bán kính nửa mét, ở xa mọi thứ, làm mô hình thô của cơ thể. Quả cầu ấy có điện dung $4\pi\varepsilon_0 r = 56$ pF. Vết chạm dưới đầu ngón tay có khoảng 4 pF, như ví dụ sau cho thấy. Vậy cơ thể bạn nhận được số điện tích ít ỏi mà ngón tay cần, và điện áp của nó hầu như không đổi. Nó là tấm lớn lúc nào cũng có sẵn.

## Kính, giấy, vải {#sec:fie-stack}

::: example ex:fie-finger (Đầu ngón tay trên mặt kính)
*Câu hỏi.* Một đầu ngón tay áp phẳng lên mặt kính dày 0,70 mm. Vết chạm rộng 50 mm². Điện dung giữa ngón tay và các dải dưới kính là bao nhiêu? Các kích thước là số tự chọn, và thuỷ tinh được cho $\varepsilon_\mathrm{r} = 7$, cũng là số tự chọn.

*Con số.* Theo @eq:fie-capacitor

$$ C = \frac{\qty{8.85e-12}{} \times 7 \times 50 \times 10^{-6}}{\qty{0.70e-3}{}} = \qty{4.4e-12}{}\ \mathrm{F} = \qty{4.4}{}\ \mathrm{pF} . $$

*Nhìn lại.* Nếu thay kính bằng không khí thì chỉ có 0,63 pF. Kính phải ở đó để không ai chạm vào các dải. Nó phải mỏng, và việc thuỷ tinh biết ngả cũng có ích. Ở đây một chi tiết làm ba công việc.
:::

Bây giờ hãy đặt một tờ giấy lên mặt kính. Điện trường phải đi qua giấy và kính, lần lượt từng lớp.

::: derivation der:fie-stack (Các lớp cộng lại) {lean="none: hai dòng tính về điện áp, viết ngay ở đây"}
1. Cùng những đường sức ấy đi qua mọi lớp. Vì thế độ phân cực và điện trường tự sắp xếp sao cho $\varepsilon_\mathrm{r}\mathcal{E}$ như nhau trong mọi lớp. Gọi $q$ là điện tích trên một mét vuông của tấm. Trong mỗi lớp, $\mathcal{E}_i = q/(\varepsilon_0\varepsilon_i)$.

2. Điện áp qua một lớp là $\mathcal{E}_i d_i$. Các điện áp cộng lại:

$$ U = \frac{q}{\varepsilon_0}\left(\frac{d_1}{\varepsilon_1} + \frac{d_2}{\varepsilon_2} + \dots\right) . $$

3. Điện dung là điện tích $qA$ chia cho điện áp:

$$ C = \frac{\varepsilon_0 A}{d_1/\varepsilon_1 + d_2/\varepsilon_2 + \dots} . $$ {#eq:fie-stack}

*Đọc nó.* Điều đáng kể là bề dày *chia cho* hằng số điện môi. Một lớp có $\varepsilon_\mathrm{r}$ nhỏ thì cản nhiều hơn bề dày của nó cho thấy.
:::

Kính dày 0,70 mm được tính như $0{,}70/7 = 0{,}10$ mm khoảng không. Một tờ giấy văn phòng chỉ dày 0,1 mm, nhưng hằng số điện môi của nó khoảng 1,4 [@wikipediapermittivity2026], nên nó được tính như 0,07 mm. *Một tờ giấy mỏng cản gần bằng cả lớp kính.* Nếu chỉ nhìn bề dày thì dễ bỏ sót điều đó.

| Số tờ giấy | Tính như, mm | Điện dung, pF | So với kính để trần |
| --: | --: | --: | --: |
| 0 | 0,10 | 4,43 | 100 % |
| 1 | 0,17 | 2,58 | 58 % |
| 2 | 0,24 | 1,82 | 41 % |
| 3 | 0,31 | 1,41 | 32 % |
| 5 | 0,46 | 0,97 | 22 % |
| 10 | 0,81 | 0,54 | 12 % |

*Table: Ngón tay, giấy và kính, tính bằng @eq:fie-stack và các kích thước của @ex:fie-finger. Dưới giấy thật bao giờ cũng có một chút không khí, nên các con số thật nhỏ hơn.*

::: figure fig:fie-sheets {fig=m3-07-sheets-of-paper width=1}
Điện dung của một ngón tay qua các tờ giấy, tính ra. Những tờ đầu tiên lấy đi nhiều nhất.
:::

Đến tờ thứ mấy thì điện thoại không nhận ra nữa? Bảng không nói được. Điều đó tuỳ vào độ nhiễu trong điện thoại và vào chương trình của nó, vì chương trình quyết định khi nào một thay đổi nhỏ được coi là ngón tay. Có những điện thoại chỉnh được cho nhạy hơn, dành cho người đeo găng. Khi ấy chúng cũng cảm thấy cả những thứ không có thật [@wikipediatouchscreen2026]. Ở @lab:fie-what-does-the-glass-feel bạn sẽ thử. Hãy viết điều bạn đoán ra trước.

## Cái nào được, cái nào không {#sec:fie-who-works}

::: figure fig:fie-pencil {fig=m3-07-pencil-foil-finger width=1}
Năm thứ ở trên màn hình, và vì sao mỗi thứ được hay không được. Đây là cách hiểu của chúng tôi, không phải một phép thử.
:::

Lá nhôm chỉ có trong hình vẽ: đừng đặt kim loại nào lên màn hình của bạn, vì nó có thể làm xước kính.

Một vật phải có gì để được nhận ra? Hai tính chất, và cần cả hai. Nó phải *dẫn điện*, để điện tích đến được chỗ chạm. Và nó phải nối với *một thứ lớn*, để có điện tích mà đến. Ngón tay có cả hai. Đuôi gỗ của cây bút chì không có điều nào. Gỗ có ngả một chút trong điện trường, nhưng không điện tích nào đi qua nó. Bút dùng cho màn hình có ngòi và thân dẫn điện, và qua chúng, bàn tay bạn cùng tham gia [@wikipediacapacitivesensing2026].

Miếng vải hay chiếc găng là thêm một lớp, có hằng số điện môi không xa 1, vì nó đầy không khí. Lớp mỏng lấy đi một nửa, lớp dày lấy đi gần hết. Có những chiếc găng có sợi dẫn điện ở đầu ngón tay [@wikipediatouchscreen2026]. Khi ấy ngón tay kết thúc ở bên ngoài chiếc găng.

Một giọt nước trên mặt kính thì gây rắc rối. Nước dẫn điện một chút và ngả rất nhiều, nên nó cũng làm điện trường thay đổi. Chỉ một ít nước đã đủ làm vài loại màn hình không chạy đúng nữa [@wikipediacapacitivesensing2026]. Đó là thêm một lí do để mặt kính của điện thoại phải khô trong bài thực hành.

Còn ấn mạnh thì sao? Kính cứng vững và không nhận ra. Nhưng đầu ngón tay thì mềm, và khi bị ấn, vết chạm của nó rộng ra. Diện tích lớn hơn thì điện dung lớn hơn. Vì thế điện thoại đoán được là bạn đang ấn, mà không hề cảm thấy lực nào.

*Ý tưởng này lâu đời hơn bạn nghĩ.* Năm 1965, Eric Johnson ở Anh đã mô tả một màn hình như thế cho những người chỉ đường cho máy bay. Bent Stumpe và Frank Beck làm ra những màn hình trong suốt ở CERN, mỗi loại một chiếc, vào năm 1972 và năm 1977 [@wikipediatouchscreen2026]. Chiếc điện thoại đầu tiên có màn hình như thế được bán năm 2007.

::: figure fig:fie-check-glove {fig=m3-07-check-with-a-glove width=1}
Dành cho phần tự kiểm tra. Một ngón tay trên mặt kính, và một ngón tay trong chiếc găng dày 1 mm có hằng số điện môi 1,6, cả hai đều do chúng tôi nghĩ ra.
:::

::: check chk:fie-a-finger-on-the-glass
1. Dùng @fig:fie-check-glove. Kính được tính như 0,10 mm khoảng không. Chiếc găng được tính như bao nhiêu, và điện dung còn lại mấy phần?
2. Một nhà sản xuất muốn có điện thoại dùng được khi đeo găng. Bạn sẽ làm kính mỏng hơn, hay chọn loại kính ngả nhiều hơn? Công việc nào khác của mặt kính lên tiếng phản đối bạn?
3. Giả sử có người cầm một đầu của chiếc xúc xích nguội và dùng đầu kia vẽ một nét. Có vẽ được không? Nếu được thì ý nghĩ nào về màn hình là sai?
:::
