---
title: Ép một cái, có điện áp
source: content/M3-materials-chemistry/07-materials-that-answer-to-a-field/03-push-and-get-a-voltage.md
source_hash: 66d24c94
translator: agent:vi-2026-12
reviewed_by: ""
---
Một chiếc đồng hồ thạch anh kêu bíp. Trong loa của nó không có nam châm, cũng không có cuộn dây. Chỉ có một đĩa mỏng màu trắng dán vào một đĩa kim loại mỏng. Cùng loại gốm trắng ấy tạo tia lửa trong chiếc bật lửa dùng cho bếp. Ở bật lửa, lực ép đi vào và điện áp đi ra. Ở đồng hồ, điện áp đi vào và lực đẩy đi ra. *Có phải là cùng một chuyện, chỉ chạy ngược lại?*

## Một con số dùng hai lần {#sec:fie-same-number}

Vì sao có tinh thể làm được điều này còn tinh thể khác thì không? Đó là một câu hỏi về đối xứng (@sec:fbd-push). Tinh thể có tâm đối xứng thì bị loại. Trong tinh thể không có tâm, lực ép làm điện tích dương và điện tích âm dịch đi những khoảng khác nhau, và còn dư lại một moment.

::: figure fig:fie-press {fig=m3-07-press-a-triangle width=1}
Ba điện tích âm quanh một điện tích dương, lúc nghỉ và khi bị ép từ trên xuống. Lúc nghỉ, điện tích dương nằm chính giữa ba điện tích kia. Khi bị ép thì không. Hình vẽ, phóng đại hơn thật rất nhiều.
:::

Ở đây chúng ta muốn biết một điều khác: bao nhiêu, và cho công việc nào. Thước đo là một con số, $d_{33}$. Hai chữ số ba nhỏ nói rằng lực ép và điện tích cùng đi theo một hướng riêng của chất rắn. Hãy ép với một niutơn, và $d_{33}$ là điện tích đi đến hai tấm. Thạch anh cho 2,31 pC, còn một loại gốm PZT cho 466 pC [@aktas2021]. (Ở thạch anh, hướng riêng mang một số khác trong các bảng, và ở đó 2,31 được gọi là $d_{11}$. Chúng tôi giữ một kí hiệu cho cả hai.) PZT là một oxide hỗn hợp của chì, zirconium và titanium có cấu trúc perovskite.

Bây giờ đi theo chiều kia. Hai anh em nhà Curie tìm ra điện tích do lực ép năm 1880. Họ không nghĩ đến chiều ngược lại. Một năm sau, Gabriel Lippmann suy ra nó từ các định luật về năng lượng, và hai anh em nhà Curie thấy ngay điều đó ở các tinh thể của mình [@wikipediapiezoelectricity2026]. Một điện trường $\mathcal{E}$ dọc theo hướng riêng làm chất rắn dài ra hoặc ngắn lại, với biến dạng tương đối
$$ \varepsilon = d_{33}\, \mathcal{E} , $$ {#eq:fie-strain}
và đó là *cùng* con số $d_{33}$. Đơn vị cho thấy điều này có thể đúng. Culông trên niutơn là culông mét trên jun. Jun trên culông là vôn. Vậy C/N là m/V, và 466 pC/N cũng là 466 pm/V.

Hãy cẩn thận với một kí hiệu ở đây. Chữ $\varepsilon$ không có chỉ số là biến dạng tương đối, như ở Chương 4. Chữ $\varepsilon_\mathrm{r}$ có chỉ số là hằng số điện môi.

::: example ex:fie-stretch (Dài thêm bao nhiêu?)
*Câu hỏi.* Một khối cao 1 mm nằm trong điện trường 1 MV/m dọc theo hướng riêng của nó. Nó dài thêm bao nhiêu nếu là thạch anh, và bao nhiêu nếu là loại gốm có 400 pm/V (một số tròn do chúng tôi tự chọn)?

*Thạch anh.* Biến dạng tương đối là $2{,}31 \times 10^{-12} \times 10^6 = 2{,}3 \times 10^{-6}$. Với 1 mm thì đó là 2,3 nm.

*Gốm.* $400 \times 10^{-12} \times 10^6 = 4 \times 10^{-4}$, và với 1 mm thì đó là 0,4 µm.

*Nhìn lại.* Cả con số thứ hai cũng chưa bằng một phần trăm sợi tóc. Điều trông như một điểm yếu lại là tính chất tốt cho vài công việc. Nếu thêm hay bớt một vôn chỉ làm đầu kim dịch đi ít hơn bề rộng của một nguyên tử, bạn có thể đặt đầu kim vào đúng chỗ mình muốn. Những kính hiển vi cảm nhận được từng nguyên tử di chuyển mũi kim của chúng theo cách này [@wikipediapiezoelectricity2026].
:::

::: figure fig:fie-longer {fig=m3-07-voltage-makes-longer width=1}
Độ dãn của một khối theo điện áp đặt lên nó, tính bằng @eq:fie-strain từ các con số đo được của thạch anh và của một loại PZT. Cả hai trục đi theo luỹ thừa của mười. Chiều cao của khối không quan trọng.
:::

Vì sao chiều cao không quan trọng trong @fig:fie-longer? Khối cao gấp đôi thì có chiều dài gấp đôi để dãn. Nhưng ở cùng điện áp, điện trường trong nó chỉ còn một nửa. Hai điều ấy bù nhau, và độ dãn là $d_{33}U$. Từ đó có một mẹo. Để được 0,4 µm bạn cần 1000 V, mà không ai muốn có 1000 V trong một thiết bị nhỏ. Vì thế người ta lấy một trăm lớp mỏng có kim loại ở giữa, thay cho một khối dày. Mỗi lớp nhận 10 V và dài thêm 4 nm. Cả trăm lớp cộng lại vẫn dài thêm 0,4 µm. Bạn đã gặp chồng lớp này ở @ex:fie-tiny-capacitor. Ở đó nó gom điện tích, ở đây nó gom độ dãn.

## Chiếc đĩa biết cong {#sec:fie-bends}

Loa phải đẩy không khí, mà nửa micrômét thì không đẩy được bao nhiêu. Đồng hồ làm cách nào?

::: figure fig:fie-speaker {fig=m3-07-a-speaker-that-bends width=1}
Hai lớp dán vào nhau. Trong điện trường, một lớp dài ra, lớp kia thì không. Đã dán vào nhau, chúng chỉ làm được một điều: cong đi. Đảo chiều điện trường, và chúng cong về phía kia.
:::

Đĩa trắng được dán vào một đĩa kim loại. Trong điện trường, gốm rộng ra hoặc hẹp lại một chút, còn kim loại thì không. Vậy cả cặp phải cong đi, giống như dải hai kim loại xoay theo nhiệt trong bộ điều nhiệt kiểu cũ. Một chênh lệch nhỏ về chiều dài trở thành một chuyển động lớn ở chính giữa.

*Lớn bao nhiêu?* Cho hai lớp dày 0,1 mm nằm lên nhau, và cho một lớp dài thêm một phần 10 000 (số tự chọn). Khi ấy một dải 20 mm dài thêm 2 µm. Bây giờ hãy để nó cong. Mặt giữa của hai lớp cách nhau 0,1 mm, và chiều dài của chúng khác nhau $10^{-4}$. Nếu mỗi lớp giữ chiều dài của mình thì chúng nằm trên những đường tròn có bán kính $0{,}1\ \mathrm{mm}/10^{-4} = 1$ m. Chính giữa dải nhô lên $L^2/8R = 50$ µm. Thật ra mỗi lớp ghìm lớp kia lại một chút. Phép tính đầy đủ, mà chúng tôi không trình bày, cho ba phần tư số ấy, tức là 38 µm. Thế là gần hai mươi lần độ dài thêm.

Đĩa được lợi về đường đi thì thiệt về lực. Với một tiếng bíp thì điều đó hợp. Một chiếc đĩa loại này làm việc tốt nhất ở khoảng từ 1 đến 5 kHz, và vì thế đồng hồ, lò nướng và đèn báo cho người qua đường nghe rất giống nhau [@wikipediapiezospeaker2026]. Với những nốt trầm của đàn cello thì đây là vật liệu không hợp, hay nói đúng hơn, hình dạng không hợp.

## Rung ở một nốt duy nhất {#sec:fie-one-note}

Có một công việc mà một con số *nhỏ* không gây hại gì: giữ thời gian. Trong đồng hồ còn có một chiếc âm thoa tí hon bằng thạch anh. Điện áp làm hai nhánh của nó cong đi, và khi chúng bật về thì chúng lại tạo ra điện áp. Nó dao động 32 768 lần trong một giây (@ex:flp-watch).

PZT sẽ đáp lại mạnh hơn hai trăm lần. Không ai dùng nó cho đồng hồ. Ở đây, câu trả lời to hay nhỏ không quan trọng. Điều đáng kể là âm thoa dao động với cùng một nhịp hôm nay và một năm sau, trong trời lạnh và trên cổ tay ấm. Thạch anh cứng, hầu như không mất năng lượng, và người ta cắt được nó sao cho ở gần 25 °C, nhịp của nó gần như không đổi theo nhiệt độ [@wikipediaquartzclock2026].

| Công việc | Cái gì phải lớn hoặc phải ổn định | Lựa chọn |
| --- | --- | --- |
| tia lửa cho bếp | điện tích trên mỗi niutơn | PZT |
| tiếng bíp của đồng hồ | độ cong trên mỗi vôn | PZT trên kim loại |
| mũi kim của kính hiển vi | một bước nhỏ lặp lại được | PZT thành nhiều lớp mỏng |
| nhịp của đồng hồ | một nhịp không thay đổi | thạch anh |

PZT chứa chì, và chì làm hại não, nhất là não của trẻ em [@atsdrlead2020]. Trong một chi tiết còn nguyên, chì bị khoá trong gốm. Khi những thứ như thế bị mài, bị đốt hoặc bị vứt đi thì không còn như vậy nữa. Vì thế chúng phải đến nơi thu gom thiết bị cũ và không bao giờ được cho vào lửa, và người ta đang tìm những chất rắn không có chì làm được cùng công việc. Chưa có chất nào thay được PZT ở mọi nơi.

::: figure fig:fie-check-back {fig=m3-07-check-forwards-backwards width=1}
Dành cho phần tự kiểm tra. Bốn vật trong đó một chất rắn đáp lại lực ép hoặc điện áp.
:::

::: check chk:fie-push-and-get-a-voltage
1. Hãy nhìn bốn vật trong @fig:fie-check-back. Cái gì đi vào, và cái gì đi ra?
2. Bạn ép lên thạch anh với 5 N. Bao nhiêu điện tích đi đến hai tấm? Với loại PZT trong bài thì bao nhiêu?
3. Một khối 2 mm và một khối 1 mm bằng cùng loại gốm đều nhận 100 V. Khối nào dài thêm nhiều hơn?
4. Có người muốn làm âm thoa của đồng hồ từ PZT, "vì nó tốt hơn 200 lần". Bạn trả lời thế nào?
:::
