---
title: Bài tập
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/exercises.md
source_hash: 3da9066d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Hãy viết đơn vị của mỗi con số, và cạnh mỗi phần trăm hãy viết "của cái gì". Các con số là số tròn của chúng tôi, trừ khi bên cạnh có ghi nguồn.

## Những bước đầu tiên

::: exercise exr:ucf-tap-to-tonnes {level=1 kind=computation}
Một vòi nước ngoài vườn làm đầy một bình tưới 10 L trong 50 s. Một lít nước nặng 0,998 kg.

- *(a)* Lưu lượng là bao nhiêu lít mỗi phút?
- *(b)* Có người quên khoá vòi và đi vắng một ngày. Bao nhiêu tấn nước chảy ra?
- *(c)* Vòi ấy mất bao lâu để đầy một bể bơi trẻ em 6000 L?
- *(d)* Lưu lượng mol là bao nhiêu mol/s?
:::

::: exercise exr:ucf-air-by-mass {level=1 kind=computation}
Một phòng học có 50 m³ không khí ở 25 °C và 1,00 bar.

- *(a)* Đoán trước đã: không khí này nặng khoảng 0,6 kg, 6 kg hay 60 kg?
- *(b)* Trong phòng có bao nhiêu mol không khí? Một mol chiếm 24,8 L.
- *(c)* Không khí ấy nặng bao nhiêu? Hãy dùng con số 28,97 g của @ex:ucf-air.
- *(d)* Trong phòng có bao nhiêu kilôgam oxygen? Hãy tìm bằng hai cách: theo phần mol, và theo phần khối lượng. Hai cách có khớp nhau không?
:::

::: exercise exr:ucf-which-instrument {level=1 kind=context}
Mỗi thứ sau cho biết điều gì, một lượng hay một lưu lượng?

- *(a)* con số trên đồng hồ nước dưới tầng hầm, tính bằng m³
- *(b)* cái bánh xe nhỏ trong chính đồng hồ ấy, khi quay nhanh khi quay chậm
- *(c)* một ống đo mưa trong vườn, tính bằng mm
- *(d)* một bản tin thời tiết nói "20 mm mỗi giờ"
- *(e)* một cái cân đặt dưới băng tải đang chạy, chỉ 300 t/h
- *(f)* một trạm cân xe tải ở cổng nhà máy
- *(g)* "tôi thở 6 lít mỗi phút"

Đồng hồ nước chỉ 412,6 m³ lúc 8 giờ thứ hai và 415,1 m³ lúc 8 giờ thứ sáu.

- *(h)* Lưu lượng trung bình là bao nhiêu, tính bằng lít mỗi ngày và bằng lít mỗi phút? Vì sao trong nhà không ai từng thấy lưu lượng này ở vòi nào?
:::

::: exercise exr:ucf-hay {level=1 kind=data}
Một nông dân cân một xe cỏ mới cắt trong bốn ngày. Nắng lấy nước ra khỏi cỏ, và không có gì khác rời đi. Lúc đầu cỏ có 75 phần trăm nước, tính trên cả xe cỏ.

| Ngày | Khối lượng của xe cỏ, kg |
| --- | ---: |
| 0 | 1000 |
| 1 | 500 |
| 2 | 357 |
| 3 | 294 |

- *(a)* Trong xe cỏ có bao nhiêu chất khô? Ngày nào thì ít đi?
- *(b)* Mỗi ngày, bao nhiêu phần trăm của xe cỏ là nước?
- *(c)* Hãy ghi lượng nước cho mỗi kilôgam chất khô, cho cả bốn ngày.
- *(d)* Từ ngày 0 đến ngày 1, phần trăm giảm từ 75 xuống 50. Có người nói: "Một phần tư số nước đã đi mất." Nói thế nào mới đúng?
:::

::: exercise exr:ucf-parts-in-a-pool {level=1 kind=computation}
Tấm bảng ở một bể bơi công cộng ghi: "Chlorine hôm nay: 0,6 mg trong một lít". Một lít nước nặng 1,0 kg.

- *(a)* Hãy viết con số này theo ppm, và nói rõ là phần của cái gì.
- *(b)* Hãy viết nó theo phần trăm.
- *(c)* Một mol chlorine, \ce{Cl2}, nặng 70,9 g, và một mol nước nặng 18,0 g. Cứ bao nhiêu triệu phân tử nước thì có một phân tử chlorine? Ta coi tất cả là \ce{Cl2}, đúng như tấm bảng.
- *(d)* 0,6 ppm là một phần trong 1,7 triệu. Vì sao con số của bạn ở câu (c) lớn hơn nhiều như vậy?
:::

## Hai ý cùng một lúc

::: exercise exr:ucf-two-jugs {level=2 kind=data views=true}
Hai cái bình lớn đứng dưới hai vòi nước. @fig:ucf-problem-two-taps cho biết trong mỗi bình có bao nhiêu nước.

::: figure fig:ucf-problem-two-taps {fig=t1-02-problem-two-taps width=1}
Dành cho @exr:ucf-two-jugs. Nước trong hai bình theo thời gian.
:::

- *(a)* Sau 20 s, bình nào có nhiều nước hơn? Lúc ấy, vòi nào có lưu lượng lớn hơn?
- *(b)* Đọc cả hai lưu lượng từ hình, tính bằng L/min.
- *(c)* Chuyện gì xảy ra ở chỗ hai đường cắt nhau? Một người bạn nói "ở đó hai vòi chảy nhanh như nhau". Có đúng không?
- *(d)* Chuyện gì đã xảy ra với B sau 80 s?
- *(e)* Hãy vẽ hình thứ ba: hai *lưu lượng* theo thời gian.
:::

::: exercise exr:ucf-label-of-a-juice {level=2 kind=data}
@fig:ucf-problem-label-of-a-juice là mặt sau của một chai nước. Chúng tôi tự nghĩ ra cái nhãn này, và trong đó có hai chỗ sai.

::: figure fig:ucf-problem-label-of-a-juice {fig=t1-02-problem-label-of-a-juice width=0.85}
Dành cho @exr:ucf-label-of-a-juice. Một cái nhãn với những con số cần kiểm tra.
:::

- *(a)* Hãy đối chiếu dòng về một cốc với dòng về 100 mL.
- *(b)* Hãy đối chiếu dòng về cả chai với dòng về 100 mL.
- *(c)* Một lít đồ uống này nặng 1,04 kg. Bao nhiêu phần trăm *khối lượng* là đường?
- *(d)* Dòng về nước có thể đúng không?
- *(e)* Bạn sẽ hỏi câu gì về "60 phần trăm trái cây"?
:::

::: exercise exr:ucf-hose {level=2 kind=computation}
Một ống tưới vườn có đường kính trong 19 mm và dài 20 m. Nó dẫn 15 L nước mỗi phút.

- *(a)* Nước trong ống chảy nhanh bao nhiêu?
- *(b)* Đầu phun ở cuối ống có lỗ 6 mm. Ở đó nước chảy nhanh bao nhiêu? Hãy tính một lần bằng diện tích và một lần bằng @thm:ucf-continuity.
- *(c)* Ống đã nằm phơi nắng, và nước trong ống nóng đến mức làm bỏng da. Phải mất bao nhiêu giây thì nước mát mới chảy ra?
- *(d)* Bây giờ đến đường ống dẫn dầu của @sec:ucf-narrow-and-wide. Nó dài 1288 km và có đường kính 1,22 m. Năm 1988, có ngày nó chuyển tới 323 000 m³ dầu. Dầu đi mất bao nhiêu ngày? Nguồn ghi là bốn ngày rưỡi [@wikipediatransalaska2026].
:::

::: exercise exr:ucf-natural-gas {level=2 kind=computation}
Một loại khí thiên nhiên có, theo số mol, 90 phần trăm methane \ce{CH4}, 5 phần trăm ethane \ce{C2H6}, 2 phần trăm propane \ce{C3H8} và 3 phần trăm nitơ. Các khối lượng mol là 16,04; 30,07; 44,10 và 28,01 g/mol.

- *(a)* Bạn chọn cơ sở nào? Hãy viết bảng và tìm khối lượng mol trung bình.
- *(b)* Bao nhiêu phần trăm khối lượng là methane? Trước khi tính: nhiều hơn hay ít hơn 90?
- *(c)* Một lít khí này nặng bao nhiêu ở 0 °C và 1,00 bar?
- *(d)* Ở đó một lít không khí nặng bao nhiêu? Trong không khí, khí này bay lên hay chìm xuống?
:::

::: exercise exr:ucf-river-with-a-leaf {level=2 kind=estimation}
Từ một cây cầu, bạn thấy một chiếc lá trên sông. Nó trôi đến cây cầu tiếp theo, cách đó 500 m, trong 10 phút. Bản đồ ghi con sông rộng 60 m, và một tấm biển ghi rằng sông sâu trung bình 2 m.

- *(a)* Chiếc lá trôi nhanh bao nhiêu?
- *(b)* Nước ở đáy và ở hai bờ chảy chậm hơn nước ở trên mặt. Hãy lấy bốn phần năm tốc độ của chiếc lá làm giá trị trung bình. Lưu lượng của con sông là bao nhiêu?
- *(c)* Một thị trấn 50 000 người lấy nước từ con sông này, mỗi người 310 L mỗi ngày. Đó là phần nào của con sông?
- *(d)* Con số nào của bạn yếu nhất? Đáp số có thể lệch đến đâu?
:::

::: exercise exr:ucf-oxygen-wet-and-dry {level=2 kind=computation}
Một máy đo ở nồi hơi làm khô khí của ống khói rồi tìm thấy 4,0 phần trăm oxygen. Khí trong ống khói có 16 phần trăm hơi nước. Mọi phần đều tính theo số mol.

- *(a)* Hãy chọn một cơ sở. Có bao nhiêu oxygen trong 100 mol khí *ướt*?
- *(b)* Quy định cho nồi hơi này ghi "nhiều nhất 3,5 phần trăm oxygen trong khí ướt". Nó có đạt không?
- *(c)* Hãy viết một công thức đổi phần khô $y_\mathrm{dry}$ thành phần ướt, với phần hơi nước là $y_\mathrm{w}$.
- *(d)* Một nồi hơi thứ hai cũng có 4,0 phần trăm trong khí khô, nhưng chỉ có 10 phần trăm hơi nước. Nó có đạt không?
:::

::: exercise exr:ucf-bars-by-mass {level=2 kind=data views=true}
Ba hỗn hợp được vẽ thành ba thanh trong @fig:ucf-problem-bars-by-mass. Mỗi thanh cho biết các phần theo *khối lượng*.

::: figure fig:ucf-problem-bars-by-mass {fig=t1-02-problem-bars-by-mass width=1}
Dành cho @exr:ucf-bars-by-mass. Ba hỗn hợp theo khối lượng, với khối lượng mol của mỗi chất tính bằng g/mol.
:::

- *(a)* Không tính gì cả: ở hỗn hợp nào thì phần bên trái rộng ra khi bạn đếm phân tử?
- *(b)* Hãy vẽ lại ba thanh theo số mol.
- *(c)* Thanh của hỗn hợp nào thay đổi nhiều nhất? Vì sao lại là nó?
- *(d)* Hỗn hợp thứ ba là một thứ si-rô đường. Một người bạn nói "nó chủ yếu là đường". Câu ấy đúng với ai, với cái cân hay với người đếm phân tử?
:::

## Cho một buổi tối dài

::: exercise exr:ucf-mean-from-both-sides {level=3 kind=derivation}
Một hỗn hợp có các chất 1, 2 và tiếp nữa, với các khối lượng mol $M_1$, $M_2$ và tiếp nữa. Khối lượng mol trung bình $\bar M$ là toàn bộ khối lượng chia cho toàn bộ lượng chất.

- *(a)* Đã biết các phần mol $y_1, y_2, \dots$ Với cơ sở 1 mol, hãy chứng tỏ rằng $\bar M = y_1M_1 + y_2M_2 + \dots$
- *(b)* Bây giờ đã biết các phần khối lượng $w_1, w_2, \dots$ Hãy chọn một cơ sở thích hợp và tìm quy tắc cho $\bar M$.
- *(c)* Hãy thử cả hai quy tắc với không khí của @ex:ucf-air.
- *(d)* Một người bạn dùng quy tắc thứ nhất với các phần khối lượng của không khí. Kết quả là bao nhiêu, và nó quá lớn hay quá nhỏ? Với hỗn hợp nào cũng thế chăng?
:::

::: exercise exr:ucf-heavier-than-the-mean {level=3 kind=derivation}
Trong không khí, phần khối lượng của oxygen lớn hơn phần số phân tử của nó.

- *(a)* Hãy chứng tỏ rằng với mỗi chất trong một hỗn hợp, $w_i = y_i\,M_i/\bar M$.
- *(b)* Khi nào phần khối lượng lớn hơn, khi nào nhỏ hơn, và khi nào bằng nhau?
- *(c)* Có thể nào *mọi* chất của một hỗn hợp đều có phần khối lượng lớn hơn phần mol không? Hãy nêu một lí do bằng lời và một lí do bằng công thức.
- *(d)* Bạn thêm một khí nặng vào không khí. Trước đó argon nặng hơn mức trung bình. Nó có thể trở thành nhẹ hơn mức trung bình không, dù chẳng nguyên tử argon nào thay đổi?
:::

::: exercise exr:ucf-water-of-a-day {level=3 kind=estimation}
Hãy nghĩ đến chỗ nước mà mỗi ngày bạn uống, dùng để tắm rửa và xả trong nhà vệ sinh.

- *(a)* Ước lượng từng thứ trong ba thứ ấy, tính bằng lít. Thứ nào nhỏ nhất, nhỏ hơn hẳn?
- *(b)* Cộng chúng lại, rồi chia cho số phút của một ngày. Lưu lượng trung bình của bạn là bao nhiêu L/min?
- *(c)* So nó với một vòi đang mở, 7,5 L/min. "Cái vòi của bạn" mở bao nhiêu phút trong một ngày?
- *(d)* Một thành phố có 100 000 người như bạn. Lưu lượng trung bình của nó là bao nhiêu m³ mỗi giờ?
- *(e)* Bảy giờ sáng, mọi người cùng thức dậy. Vì sao thành phố có một tháp nước, và nếu không có tháp thì nó cần gì?
:::

::: exercise exr:ucf-five-litres-of-filter {level=3 kind=context}
*Có thể đúng được không?* Đây là một mẩu quảng cáo do chúng tôi viết cho cuốn sách này. "Bộ lọc mới của chúng tôi cho 5 lít đi qua. Bộ lọc cũ chỉ được 3. Và nó lấy ra 99 phần trăm!"

- *(a)* Câu thứ nhất thiếu những chữ nào? Hãy nêu hai cách bổ sung cho ra hai nghĩa khác nhau.
- *(b)* Bộ lọc mới có thể *chậm hơn* bộ lọc cũ không, dù cả hai con số đều đúng?
- *(c)* "99 phần trăm" của cái gì? Hãy tìm ba cách hiểu.
- *(d)* Trước bộ lọc, một cốc nước có 50 ppm một chất nào đó. Sau bộ lọc còn bao nhiêu, nếu ta hiểu lời quảng cáo theo cách có lợi nhất cho nó?
- *(e)* Hãy viết lại mẩu quảng cáo sao cho người khác kiểm tra được.
:::

::: exercise exr:ucf-three-wholes {level=3 kind=data}
*Hãy phá nó.* Một bản báo cáo về bánh mì có bảng này. Chúng tôi tự nghĩ ra nó.

| Bánh mì bị mất ở đâu | Mất, phần trăm |
| ------------------------------------ | ---: |
| Trong kho: của lúa mì | 10 |
| Ở lò bánh: của bột mì đưa đến | 20 |
| Ở nhà: của bánh mì mang về | 30 |
| *Mất tất cả* | *60* |

Bản báo cáo kết thúc bằng câu "chỉ có 40 phần trăm được ăn". Ta tính như thể toàn bộ lúa mì thành bột và toàn bộ bột thành bánh.

- *(a)* Phép cộng ấy sai ở đâu?
- *(b)* Hãy lấy 1000 kg lúa mì làm cơ sở. Mỗi bước mất bao nhiêu, và bao nhiêu được ăn?
- *(c)* Hãy làm một bảng mới, trong đó các phần được phép cộng với nhau.
- *(d)* Bạn có thể giảm một nửa *một* trong ba chỗ mất. Bạn chọn chỗ nào?
- *(e)* Hãy phá hẳn quy tắc của bản báo cáo: tìm ba chỗ mất kiểu này mà tổng vượt quá 100 phần trăm, dù vẫn còn bánh để ăn.
:::
