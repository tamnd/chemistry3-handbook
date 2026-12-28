---
title: Hết chưa hẳn là hết
source: content/T3-green-chemistry/08-designed-to-disappear/03-gone-is-not-gone.md
source_hash: ce98fd32
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người thả một gam chất nào đó vào một cái ao. Một tuần sau, một nhà hoá học lấy một cốc nước ao, và máy đo không thấy gì. "Nó hết rồi," tờ báo viết. Có thật không?

## Bốn cách vắng mặt {#sec:dgr-four-ways}

::: figure fig:dgr-four-jars {fig=t3-08-stuck-thinned-changed-gone width=1}
Bốn cái lọ. Trong cả bốn, máy đo không tìm thấy gì trong nước, hoặc gần như không. Chỉ ở lọ cuối cùng, carbon mới ra đi dưới dạng carbon dioxide.
:::

- *Bám lại.* Phân tử nằm trên bùn, còn nguyên vẹn. Khi bùn bị khuấy lên, hoặc một con vật ăn nó, thì nó trở lại.
- *Loãng ra.* Cái ao rộng, hoặc gió đã cuốn chất ấy đi. Mỗi lít có ít hơn mức mà máy đo thấy được. Một gam vẫn là một gam.
- *Biến đổi.* Phân tử đã mất một mảnh và nay mang tên khác. Máy đo tìm tên cũ thì không thấy gì.
- *Hết thật.* Carbon đã thành carbon dioxide hoặc một phần của tế bào sống. Hydrogen đã thành nước. Không còn mảnh nào mà ai đó phải bận tâm.

E2 đã hỏi một câu ngắn hơn, "bị tháo rời, hay chỉ đi nơi khác?" (@sec:mvl-range). Với một người thiết kế, trường hợp thứ ba quan trọng không kém.

Những người làm ra phép thử biết cái bẫy này. Luật về các chất giặt rửa có một ghi chú về phương pháp đo carbon hoà tan. Phương pháp ấy có thể cho biết phần *bị loại đi*, chứ không cho biết sự phân huỷ đến cùng [@eudetergents2004]. Một bài tổng quan về các nghiên cứu trên phân tử giặt rửa cũng đi đến điểm này. Trong nhiều bài báo, không thể nói được tín hiệu giảm là vì phân tử bị phân huỷ hay vì nó bám vào vi sinh vật [@cierniak2020].

Lối ra là một bảng cân đối, như mọi khi trong tập này. Hãy ghi ra từng nguyên tử carbon đang ở đâu:
$$ \text{đưa vào} = \text{khí} + \text{tế bào mới} + \text{bám lại} + \text{các mảnh} + \text{chưa đổi} + \text{không tìm thấy}. $$ {#eq:dgr-carbon-balance}
Số hạng cuối cùng là số hạng thành thật. Nếu một báo cáo không có dòng "không tìm thấy", hãy hỏi.

"Loại được chín mươi lăm phần trăm" là một câu nói về nước. Một nhà máy xử lí nước thải có hai lối ra, dòng sông và bùn, và thứ gì bám lại thì ra đi cùng với bùn. Bùn ra đồng thì chất ấy cũng ra đồng.

## Nơi chốn và nhiệt độ {#sec:dgr-place}

::: remark rem:dgr-place-belongs-to-it (Nơi chốn là một phần của con số)
Một chu kì bán huỷ không kèm nơi chốn và nhiệt độ chỉ là một nửa con số. "Năm ngày" không có nghĩa gì. "Năm ngày trong nước sông ở 20 °C, có không khí" là một kết quả.
:::

Với cái đuôi thẳng, một báo cáo ghi các chu kì bán huỷ từ 3,4 đến 13,8 ngày trong những mẫu nước biển lấy ở bờ biển Tây Ban Nha [@oecdlas2005]. Một phân tử, một vùng biển, và chênh nhau bốn lần.

::: example ex:dgr-five-days-of-river (Năm ngày trôi theo sông)
Một con sông cần năm ngày để chảy từ một thành phố ra biển. Bốn chất trôi theo nó. Trong nước này, chu kì bán huỷ của chúng là 1; 5; 28 và 180 ngày. Mỗi chất ra tới biển bao nhiêu?

Trước hết hãy đoán: chất có 28 ngày có chu kì bán huỷ dài hơn nhiều so với chuyến đi. Vậy phần lớn nó ra tới biển?

Phần còn lại sau thời gian $t$ là $(1/2)^{t/t_{1/2}}$ (@sec:fas-first-order).

| Chu kì bán huỷ | $t/t_{1/2}$ | Còn lại sau năm ngày |
| ---: | ---: | ---: |
| 1 ngày | 5 | 3 phần trăm |
| 5 ngày | 1 | 50 phần trăm |
| 28 ngày | 0,179 | 88 phần trăm |
| 180 ngày | 0,028 | 98 phần trăm |

*Nhìn lại.* Chu kì bán huỷ 28 ngày nghe thì ngắn khi đặt bên một năm. Với con sông này, nó gần như là "ở lại". Điều đáng kể không phải là chu kì bán huỷ. Đó là chu kì bán huỷ *đặt bên thời gian của chuyến đi*.
:::

::: figure fig:dgr-river {fig=t3-08-dgr-river-after-five-days width=1 interactive=dgr-river-after-five-days}
Phần còn lại trên chặng xuôi dòng, với bốn chu kì bán huỷ của @ex:dgr-five-days-of-river. Trong hình động, bạn chọn chu kì bán huỷ ở 20 °C và nhiệt độ của nước.
:::

::: example ex:dgr-cold-river (Con sông ấy vào mùa đông)
Ở 20 °C, một chất có chu kì bán huỷ 5 ngày. Mùa thu nước sông 10 °C, mùa đông 5 °C. Khi ấy nó tồn tại bao lâu, và sau năm ngày bao nhiêu ra tới biển?

Hãy lấy quy tắc kinh nghiệm: cứ thêm mười độ thì tốc độ gấp đôi. Khi ấy
$$ t_{1/2}(\theta) = t_{1/2}(20\ °\mathrm{C}) \times 2^{(20\,-\,\theta)/10}, $$ {#eq:dgr-cold}
trong đó $\theta$ là nhiệt độ tính bằng °C. Ta được 10 ngày ở 10 °C, và $5 \times 2^{1{,}5} = 14$ ngày ở 5 °C. Sau năm ngày còn lại 50; 71 và 78 phần trăm.

*Nhìn lại.* Con số mùa hè là một nửa, con số mùa đông là hơn ba phần tư. Gần điểm đóng băng thì quy tắc này kém đi, vì một số vi sinh vật ngừng làm việc. Vậy con số thật của mùa đông có thể còn cao hơn.
:::

Điều này cũng đúng với những món đồ cầm được trong tay. Một nghiên cứu đã treo các túi ngoài không khí, chôn chúng trong đất và dìm chúng xuống biển [@napper2019]. Tập E2 kể chuyện ấy (@sec:pop-same-bag). Với một người thiết kế, đó là một lời cảnh báo. Cái túi có một chỗ yếu trong mạch. Ở nơi này có kẻ mang đúng dụng cụ, ở nơi khác thì không.

::: figure fig:dgr-one-bag {fig=t3-08-one-bag-four-places width=1}
Một loại túi, loại ủ thành phân được, và bốn cái đồng hồ. Ba cái trong số đó đã được đo. Nơi thứ tư là nơi mà cái túi được làm ra để đến, và cái đồng hồ ở đó cho biết quy định của châu Âu đòi hỏi gì [@wikipediabiodegradation2026].
:::

## Chất con ở lại {#sec:dgr-daughter}

"Biến đổi" có thể tốt hơn hoặc tệ hơn trước. Khi cái đuôi thẳng bị ăn, có một thời gian còn lại những acid ngắn mang một cái vòng, rồi cái vòng cũng bị mở ra [@oecdlas2005]. Đó là một kết thúc tốt. Nhưng giả sử bước đầu nhanh và bước thứ hai chậm.

::: figure fig:dgr-daughter {fig=t3-08-daughter-that-stays width=1}
Một chất mẹ có chu kì bán huỷ 5 ngày biến thành một chất con có chu kì bán huỷ 200 ngày. Tính ra cho một mol lúc đầu. Máy đo đi tìm chất mẹ chỉ thấy đường cong đi xuống.
:::

Sau 30 ngày, chất mẹ trong @fig:dgr-daughter gần như không còn gì, và chín phần mười số phân tử vẫn ở đó dưới một cái tên khác. Vậy người thiết kế phải theo dõi bước *chậm nhất*. "Phân tử có một chỗ yếu" chỉ đáng giá khi các mảnh cũng có.

## Một cái kho với dòng vào đều đặn {#sec:dgr-store}

Từ đầu đến giờ, ta chỉ bỏ vào một lần. Một thành phố thì ngày nào cũng giặt. Khi ấy chuyện gì xảy ra?

Hãy nghĩ đến một cái bồn có lỗ. Mỗi ngày một lượng như nhau chảy vào. Trong bồn càng nhiều thì chảy ra càng nhiều. Cuối cùng chảy ra bằng chảy vào, và mực nước đứng yên. Chương 1 đã làm phép tính này theo từng năm, trong @eq:www-store, và E2 đã nói bằng lời điều gì xảy ra với một chất ở lại (@sec:pop-goes-on). Với chu kì bán huỷ, nó trở thành một công thức ngắn.

::: theorem thm:dgr-store-at-the-end (Cái kho lúc cuối cùng) {lean="none: một bảng cân đối cho một cái hộp; giới hạn là một phép tính ngắn"}
Một chất đi vào một nơi với tốc độ đều $a$, và ở nơi này nó có chu kì bán huỷ $t_{1/2}$. Khi ấy lượng tồn trong kho tiến đến
$$ S_\infty = \frac{a\, t_{1/2}}{\ln 2} \approx \qty{1.44}{}\, a\, t_{1/2}, $$ {#eq:dgr-store-end}
dù lúc đầu ở đó có bao nhiêu. Sau $n$ chu kì bán huỷ, một cái kho lúc đầu trống đã đầy đến phần $1 - (1/2)^n$.
:::

*Vì sao điều này đúng.* Hằng số tốc độ là $k = \ln 2 / t_{1/2}$, và mỗi ngày phần $kS$ ra đi. Kho đứng yên khi $kS = a$. Từ đó có $S_\infty = a/k$. Bây giờ hãy nhìn khoảng cách tới đích, $D = S_\infty - S$. Mỗi ngày nó thay đổi $-kD$, nên cứ mỗi chu kì bán huỷ nó còn một nửa, như mọi lượng khác đang phân rã. Các bước đầy đủ nằm ở @exr:dgr-derive-the-store.

::: example ex:dgr-store (Mỗi ngày một kilôgam)
Một thành phố thả 1 kg một chất vào hồ mỗi ngày. Cuối cùng trong hồ có bao nhiêu?

| Chu kì bán huỷ | Kho lúc cuối cùng | Đạt chín phần mười sau |
| ---: | ---: | ---: |
| 5 ngày | 7,2 kg | 17 ngày |
| 28 ngày | 40 kg | 93 ngày |
| 180 ngày | 260 kg | 1,6 năm |
| 10 năm | 5270 kg | 33 năm |

*Nhìn lại.* Dòng vào như nhau trong cả bốn hàng. Hàng cuối có một mặt xấu thứ hai, và rất dễ bỏ sót. Trong những năm đầu, kho của nó lớn lên giống như kho của một chất không bao giờ hết. Ai nhìn vào sau hai năm thì thấy một con số nhỏ và nói: "Không có vấn đề gì." Và nếu thành phố ngừng thả, thì mười năm nữa vẫn còn một nửa.
:::

::: figure fig:dgr-store {fig=t3-08-dgr-store-that-grows width=1 interactive=dgr-store-that-grows}
Cái kho khi mỗi ngày thêm 1 kg, trong hai năm, với ba chu kì bán huỷ. Trong hình động, bạn chọn chu kì bán huỷ và ngày ngừng thải.
:::

Thuốc chữa bệnh là một trường hợp mà việc thiết kế gặp một giới hạn. Một loại thuốc phải ở trong cơ thể vài giờ, nếu không nó không làm được việc (@sec:pil-share). Một phần của nó rời cơ thể mà không đổi, rồi ra đến sông. Ngày nào con sông cũng nhận nó, nên @eq:dgr-store-end đúng cho nó. Một phân tử có làm được cả hai việc, giữ vững trong vài giờ và hết trong vài ngày, hay không, là một câu hỏi hay và còn mở, và chỉ lúc thiết kế người ta mới hỏi được.

::: check chk:dgr-which-jar
Hãy so sánh bảng cân đối carbon của ba chất sau 28 ngày trong @fig:dgr-which-jar.

1. Nước ở lọ nào sạch nhất?
2. Ở lọ nào, phần bị tháo rời đến cùng là nhiều nhất?
3. Một tờ quảng cáo về chất B viết "loại được 97 phần trăm khỏi nước". Có đúng không? Nó giấu điều gì?
:::

::: figure fig:dgr-which-jar {fig=t3-08-check-which-jar width=1}
100 nguyên tử carbon của ba chất tự nghĩ ra nằm ở đâu sau 28 ngày.
:::
